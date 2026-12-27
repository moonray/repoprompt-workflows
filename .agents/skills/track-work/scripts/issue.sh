#!/bin/sh
# File-based issue backend for the track-work skill.
# POSIX sh + awk/sed. Mutations are serialized and atomically replace files.
# Every mutation commits the item and its synced index together - both or
# neither (#40): a commit failure restores the pre-mutation files and fails
# loudly, and a ledger that is already dirty/untracked refuses loudly
# instead of sweeping raw edits into the engine's commit.
#
# Usage:
#   issue.sh new     "<title>" [--type bug|feature|enhancement|decision] [--priority p0|p1|p2|p3] [--label a,b] [--body-file <path>]
#   issue.sh list    [--status open|closed|draft|backlog|in-progress|review|blocked]
#   issue.sh show    <ID>
#   issue.sh status  <ID> <draft|backlog|in-progress|review|blocked|closed>
#   issue.sh block   <ID>
#   issue.sh unblock <ID> [draft|backlog|in-progress|review]
#   issue.sh close   <ID>
#   issue.sh reopen  <ID> [draft|backlog|in-progress|review]
#
# Env: TW_ISSUES_DIR (default .agents/issues; repo-relative, no symlinks)
set -eu

DIR="${TW_ISSUES_DIR:-.agents/issues}"
LOCK=""
snap_item=""; snap_index=""; snap_item_path=""; snap_index_path=""
snap_item_exists=0; snap_index_exists=0
git_err=""
ledger_phase=""

fail() { printf '%s\n' "$*" >&2; exit 1; }

case "$DIR" in
  ""|/*|*..*) fail "TW_ISSUES_DIR must be a repo-relative path without '..': $DIR" ;;
esac

repo_root=$(git rev-parse --show-toplevel 2>/dev/null) || fail "issue.sh must run inside a git repository"
case "$DIR" in ./*) DIR=${DIR#./};; esac
DIR="$repo_root/$DIR"
DIR_REL=${DIR#"$repo_root"/}

validate_id() {
  case "${1:-}" in
    ISSUE-[0-9][0-9][0-9]*) suffix=${1#ISSUE-}; case "$suffix" in *[!0-9]*) fail "invalid issue ID: $1";; esac;;
    *) fail "invalid issue ID: ${1:-}";;
  esac
}
validate_status() { case "${1:-}" in draft|backlog|in-progress|review|blocked|closed) :;; *) fail "invalid status: ${1:-}";; esac; }
validate_reopen_status() { case "${1:-}" in draft|backlog|in-progress|review) :;; *) fail "invalid reopen status: ${1:-}";; esac; }
validate_type() { case "${1:-}" in bug|feature|enhancement|decision) :;; *) fail "invalid type: ${1:-}";; esac; }
validate_priority() { case "${1:-}" in p0|p1|p2|p3) :;; *) fail "invalid priority: ${1:-}";; esac; }
validate_scalar() {
  value=$1; name=$2
  [ -n "$value" ] || fail "$name must not be empty"
  case "$value" in *'
'*|*'
'*|*'"'*) fail "$name contains an unsupported quote or newline";; esac
}
validate_labels() {
  case "$1" in *'
'*|*'
'*|*'['*|*']'*) fail "labels contain unsupported characters";; esac
}

ensure_dir() {
  current="$repo_root"
  old_ifs=$IFS; IFS=/
  set -- ${DIR#"$repo_root"/}
  IFS=$old_ifs
  for part in "$@"; do
    [ -n "$part" ] || continue
    current="$current/$part"
    if [ -L "$current" ]; then fail "issues path must not contain symlinks: $current"; fi
    if [ -e "$current" ] && [ ! -d "$current" ]; then fail "issues path component is not a directory: $current"; fi
    [ -d "$current" ] || mkdir -p "$current"
  done
  [ ! -L "$DIR/README.md" ] || fail "refusing symlink index: $DIR/README.md"
}

issue_path() {
  validate_id "$1"
  path="$DIR/$1.md"
  [ ! -L "$path" ] || fail "refusing symlink issue: $path"
  printf '%s\n' "$path"
}

getf() {
  awk -v k="$1" 'BEGIN{f=0} /^---$/{c++} c==1 && $0 ~ "^"k":" && !f { sub("^"k": *",""); gsub(/^"|"$/,""); print; f=1 }' "$2"
}

md_escape() { printf '%s' "$1" | sed 's/|/\\|/g'; }

check_id() {
  # validate_id's return-style twin: usable mid-mutation, where a bare exit
  # would strand a mutated item (both-or-neither, #40).
  case "${1:-}" in
    ISSUE-[0-9][0-9][0-9]*) suffix=${1#ISSUE-}; case "$suffix" in *[!0-9]*) return 1;; esac; return 0;;
    *) return 1;;
  esac
}

write_index() {
  for f in "$DIR"/ISSUE-*.md; do
    [ -f "$f" ] && [ ! -L "$f" ] || continue
    id=$(getf id "$f")
    check_id "$id" || { printf '%s\n' "invalid issue ID in ledger file: $f" >&2; return 1; }
  done
  tmp=$(mktemp "$DIR/.README.XXXXXX") || { printf '%s\n' "could not create index temp file" >&2; return 1; }
  {
    printf '%s\n\n' "# Issues"
    printf '%s\n\n' "Shared team backlog - committed. Managed by the \`track-work\` skill (\`issue.sh\`)."
    printf '%s\n' "| ID | Status | Type | Priority | Title |"
    printf '%s\n' "|----|--------|------|----------|-------|"
    for f in "$DIR"/ISSUE-*.md; do
      [ -f "$f" ] && [ ! -L "$f" ] || continue
      id=$(getf id "$f")
      printf '| [%s](%s) | %s | %s | %s | %s |\n' \
        "$id" "$(basename "$f")" "$(getf status "$f")" "$(getf type "$f")" "$(getf priority "$f")" "$(md_escape "$(getf title "$f")")"
    done
  } > "$tmp" || { rm -f "$tmp"; printf '%s\n' "could not write index" >&2; return 1; }
  mv "$tmp" "$DIR/README.md" || { rm -f "$tmp"; printf '%s\n' "could not replace index" >&2; return 1; }
}

cleanup() {
  # A signal landing mid-mutation (between snapshot and commit) rolls the
  # ledger back too - both or neither holds under interrupts (#40).
  if [ "$ledger_phase" = mutating ]; then
    ledger_restore || :
  fi
  [ -n "$LOCK" ] && rmdir "$LOCK" 2>/dev/null || :
  rm -f "$snap_item" "$snap_index" "$git_err" 2>/dev/null
}

acquire_lock() {
  ensure_dir
  LOCK="$DIR/.track-work.lock"
  mkdir "$LOCK" 2>/dev/null || fail "another track-work mutation is in progress: $LOCK"
  trap 'cleanup' EXIT HUP INT TERM
}

ledger_clean() {
  # Both-or-neither precondition (#40): refuse loudly when the ledger carries
  # uncommitted changes (a raw edit masquerading as an engine mutation, or a
  # stale temp) instead of sweeping it into the engine's own commit.
  if ! st=$(git -C "$repo_root" status --porcelain -- "$DIR_REL"); then
    fail "ledger check failed: git status could not run"
  fi
  [ -n "$st" ] || return 0
  st=$(printf '%s\n' "$st" | grep -v '\.track-work\.lock' || true)
  [ -z "$st" ] || fail "ledger dirty: uncommitted changes under $DIR_REL - commit or stash them before mutating the ledger"
}

ledger_snapshot() {
  # $1 item path, $2 index path - capture pre-mutation state for rollback.
  snap_item_path="$1"; snap_index_path="$2"
  snap_item_exists=0; snap_index_exists=0
  ledger_phase=mutating
  if [ -e "$1" ]; then
    snap_item=$(mktemp "${TMPDIR:-/tmp}/tw-snap.XXXXXX") || fail "could not snapshot item"
    cp "$1" "$snap_item" || fail "could not snapshot item"
    snap_item_exists=1
  fi
  if [ -e "$2" ]; then
    snap_index=$(mktemp "${TMPDIR:-/tmp}/tw-snap.XXXXXX") || fail "could not snapshot index"
    cp "$2" "$snap_index" || fail "could not snapshot index"
    snap_index_exists=1
  fi
}

ledger_restore() {
  # Both-or-neither rollback (#40): put item and index back exactly as they were.
  restore_failed=0
  if [ "$snap_item_exists" = 1 ]; then
    cp "$snap_item" "$snap_item_path" 2>/dev/null || restore_failed=1
  else
    rm -f "$snap_item_path" 2>/dev/null || restore_failed=1
  fi
  if [ "$snap_index_exists" = 1 ]; then
    cp "$snap_index" "$snap_index_path" 2>/dev/null || restore_failed=1
  else
    rm -f "$snap_index_path" 2>/dev/null || restore_failed=1
  fi
  # Drop the staged copies too (git add ran before the failed commit) - leaving
  # them would keep the pair staged-modified against HEAD.
  item_rel="${snap_item_path#"$repo_root"/}"
  index_rel="$DIR_REL/README.md"
  if git -C "$repo_root" rev-parse -q --verify HEAD >/dev/null 2>&1; then
    git -C "$repo_root" reset -q HEAD -- "$item_rel" "$index_rel" 2>/dev/null || restore_failed=1
  else
    git -C "$repo_root" rm --cached -q -- "$item_rel" "$index_rel" 2>/dev/null || :
  fi
  [ "$restore_failed" = 0 ] || {
    ledger_phase=""        # keep the snapshots: cleanup must not delete them
    fail "ledger restore failed: $DIR was not fully rolled back - pre-mutation snapshots kept at $snap_item and $snap_index"
  }
  ledger_phase=""
}

ledger_commit() {
  # $1 commit message. Commits item and index together - both or neither
  # (#40): on failure the pre-mutation files are restored and the engine
  # fails loudly; a no-content change (idempotent flip) commits nothing.
  item_rel="${snap_item_path#"$repo_root"/}"
  index_rel="$DIR_REL/README.md"
  git_err=$(mktemp "${TMPDIR:-/tmp}/tw-git.XXXXXX") || fail "could not create git-error temp"
  if ! git -C "$repo_root" add -- "$item_rel" "$index_rel" 2>"$git_err"; then
    detail=$(tail -n 1 "$git_err" 2>/dev/null)
    [ -n "$detail" ] || detail="no message from git"
    ledger_restore
    fail "ledger commit failed: git add rejected the ledger ($detail)"
  fi
  if git -C "$repo_root" diff --cached --quiet -- "$item_rel" "$index_rel" 2>/dev/null; then
    ledger_phase=""
    return 0
  fi
  if ! git -C "$repo_root" commit -m "$1" -- "$item_rel" "$index_rel" 2>"$git_err"; then
    detail=$(tail -n 1 "$git_err" 2>/dev/null)
    [ -n "$detail" ] || detail="git commit exited nonzero without a message"
    ledger_restore
    fail "ledger commit failed: $detail"
  fi
  ledger_phase=""
}

next_id() {
  max=0
  for f in "$DIR"/ISSUE-*.md; do
    [ -f "$f" ] && [ ! -L "$f" ] || continue
    base=$(basename "$f")
    case "$base" in ISSUE-[0-9]*.md) n=${base#ISSUE-}; n=${n%.md};; *) continue;; esac
    n=$(expr "$n" + 0 2>/dev/null || printf '0')
    [ "$n" -gt "$max" ] && max=$n
  done
  printf 'ISSUE-%03d' $((max + 1))
}

cmd_new() {
  [ $# -ge 1 ] || fail "usage: issue.sh new <title> [--type ..] [--priority ..] [--label ..] [--body-file ..]"
  title=$1; shift; type=bug; priority=p2; labels=""; body=""
  validate_scalar "$title" title
  while [ $# -gt 0 ]; do
    case "$1" in
      --type|--priority|--label|--body-file) [ $# -ge 2 ] || fail "missing value for $1";;
      *) fail "unknown argument: $1";;
    esac
    case "$1" in --type) type=$2;; --priority) priority=$2;; --label) labels=$2;; --body-file) body=$2;; esac
    shift 2
  done
  validate_type "$type"; validate_priority "$priority"; validate_labels "$labels"
  if [ -n "$body" ]; then
    [ -f "$body" ] || fail "body file not found: $body"
    [ ! -L "$body" ] || fail "refusing symlink body: $body"
  fi
  acquire_lock
  id=$(next_id); f=$(issue_path "$id")
  [ ! -e "$f" ] || fail "issue already exists: $f"
  ledger_clean
  ledger_snapshot "$f" "$DIR/README.md"
  tmp=$(mktemp "$DIR/.$id.XXXXXX") || fail "could not create issue temp file"
  if [ -n "$body" ]; then
    # Caller-supplied body replaces the template wholesale (redaction is the
    # caller's duty — the engine only writes, locks, and swaps atomically).
    {
      cat <<EOF
---
id: $id
title: "$title"
status: draft
previous_status: draft
type: $type
priority: $priority
labels: [$labels]
created: $(date +%Y-%m-%d)
---

EOF
      cat "$body"
    } > "$tmp" || { rm -f "$tmp"; fail "could not write issue"; }
  else
    cat > "$tmp" <<EOF
---
id: $id
title: "$title"
status: draft
previous_status: draft
type: $type
priority: $priority
labels: [$labels]
created: $(date +%Y-%m-%d)
---

## What
$title

## Repro / context
<!-- bugs: steps, expected vs actual -->

## Acceptance criteria
- [ ] 

## Detail / links
<!-- spec / plan / loop / test paths (repo-relative) -->
EOF
  fi
  mv "$tmp" "$f" || fail "could not install issue"
  write_index || { ledger_restore; fail "index sync failed for $id"; }
  ledger_commit "track-work: new $id"
  printf '%s  (%s)\n' "$f" "$id"
}

cmd_list() {
  ensure_dir; st=""
  while [ $# -gt 0 ]; do
    case "$1" in --status) [ $# -ge 2 ] || fail "missing value for --status"; st=$2; shift 2;; *) fail "unknown argument: $1";; esac
  done
  [ -z "$st" ] || [ "$st" = open ] || validate_status "$st"
  for f in "$DIR"/ISSUE-*.md; do
    [ -f "$f" ] && [ ! -L "$f" ] || continue
    status=$(getf status "$f")
    if [ "$st" = open ]; then [ "$status" != closed ] || continue
    elif [ -n "$st" ] && [ "$status" != "$st" ]; then continue; fi
    printf '%s\t%s\t%s\n' "$(getf id "$f")" "$status" "$(getf title "$f")"
  done
}

cmd_show() {
  [ $# -eq 1 ] || fail "usage: issue.sh show <ID>"
  f=$(issue_path "$1"); [ -f "$f" ] || fail "not found: $f"; cat "$f"
}

set_field() {
  f=$(issue_path "$1"); key=$2; value=$3
  [ -f "$f" ] || fail "not found: $f"
  tmp=$(mktemp "$DIR/.$1.XXXXXX") || fail "could not create issue temp file"
  awk -v k="$key" -v v="$value" 'BEGIN{done=0} /^---$/{c++} c==1 && $0 ~ "^"k":" && !done {print k": "v; done=1; next} {print} END{if(!done) exit 42}' "$f" > "$tmp" || { rm -f "$tmp"; fail "missing frontmatter field '$key' in $1"; }
  mv "$tmp" "$f"
}

cmd_status() {
  [ $# -eq 2 ] || fail "usage: issue.sh status <ID> <state>"
  validate_status "$2"; acquire_lock
  f=$(issue_path "$1")
  current=$(getf status "$f")
  ledger_clean
  ledger_snapshot "$f" "$DIR/README.md"
  [ "$2" = blocked ] || set_field "$1" previous_status "$2"
  [ "$2" != blocked ] || [ "$current" = blocked ] || set_field "$1" previous_status "$current"
  set_field "$1" status "$2"
  write_index || { ledger_restore; fail "index sync failed for $1"; }
  ledger_commit "track-work: $1 -> $2"
  printf '%s -> %s\n' "$1" "$2"
}
cmd_block() { [ $# -eq 1 ] || fail "usage: issue.sh block <ID>"; cmd_status "$1" blocked; }
cmd_unblock() {
  [ $# -ge 1 ] && [ $# -le 2 ] || fail "usage: issue.sh unblock <ID> [state]"
  f=$(issue_path "$1"); target=${2:-$(getf previous_status "$f")}; validate_reopen_status "$target"; cmd_status "$1" "$target"
}
cmd_close() { [ $# -eq 1 ] || fail "usage: issue.sh close <ID>"; cmd_status "$1" closed; }
cmd_reopen() {
  [ $# -ge 1 ] && [ $# -le 2 ] || fail "usage: issue.sh reopen <ID> [state]"
  target=${2:-backlog}; validate_reopen_status "$target"; cmd_status "$1" "$target"
}

case "${1:-}" in
  new|list|show|status|block|unblock|close|reopen) cmd=$1; shift; "cmd_$cmd" "$@";;
  *) fail "usage: issue.sh {new|list|show|status|block|unblock|close|reopen} ...";;
esac
