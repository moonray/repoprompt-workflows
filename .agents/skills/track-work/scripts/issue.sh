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
keep_snapshots=0
ledger_tmp=""
commit_head=""
lock_created=0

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
  set -f                                # components are literal, not glob patterns
  set -- ${DIR#"$repo_root"/}
  set +f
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
  # Loop vars are wid/wf: the engine's own $id/$f stay intact for the caller's
  # commit subject and result line. Rows are built in ONE pass from captured,
  # validated fields - an unreadable or incomplete item refuses the sync
  # loudly instead of committing a malformed index row (#40 review: such a
  # row is content-clean, so no later ledger_clean would ever flag it).
  rows=""
  for wf in "$DIR"/ISSUE-*.md; do
    [ -f "$wf" ] && [ ! -L "$wf" ] || continue
    wid=$(getf id "$wf"); wst=$(getf status "$wf"); wty=$(getf type "$wf")
    wpr=$(getf priority "$wf"); wti=$(getf title "$wf")
    check_id "$wid" || { printf '%s\n' "invalid issue ID in ledger file: $wf" >&2; return 1; }
    if [ -z "$wst" ] || [ -z "$wty" ] || [ -z "$wpr" ] || [ -z "$wti" ]; then
      printf '%s\n' "unreadable or incomplete ledger item: $wf" >&2; return 1
    fi
    # NB: $(...) strips the row's trailing newline, so the assignment
    # closes on the next line with a literal quoted newline - one row per line.
    wtie=$(md_escape "$wti")
    [ -n "$wtie" ] || { printf '%s\n' "could not render ledger item title: $wf" >&2; return 1; }
    rows="$rows$(printf '| [%s](%s) | %s | %s | %s | %s |\n' \
      "$wid" "$(basename "$wf")" "$wst" "$wty" "$wpr" "$wtie")
"
  done
  tmp=$(mktemp "$DIR/.README.XXXXXX") || { printf '%s\n' "could not create index temp file" >&2; return 1; }
  ledger_tmp="$tmp"
  {
    printf '%s\n\n' "# Issues"
    printf '%s\n\n' "Shared team backlog - committed. Managed by the \`track-work\` skill (\`issue.sh\`)."
    printf '%s\n' "| ID | Status | Type | Priority | Title |"
    printf '%s\n' "|----|--------|------|----------|-------|"
    printf '%s' "$rows"
  } > "$tmp" || { rm -f "$tmp"; ledger_tmp=""; printf '%s\n' "could not write index" >&2; return 1; }
  mv "$tmp" "$DIR/README.md" || { rm -f "$tmp"; ledger_tmp=""; printf '%s\n' "could not replace index" >&2; return 1; }
  ledger_tmp=""
}

_pair_rel() {
  # Canonical single-slash repo-relative paths: a configured trailing slash or
  # doubled separator must never make a valid commit read as unexpected
  # (#40 review: git reports canonical paths; compare like with like).
  item_rel=$(printf '%s' "${snap_item_path#"$repo_root"/}" | sed -e 's|//*|/|g' -e 's|^\./||')
  index_rel=$(printf '%s' "$DIR_REL/README.md" | sed -e 's|//*|/|g' -e 's|^\./||')
}

cleanup() {
  # EXIT-time reconciliation (#40): mid-mutation exits roll the pair back;
  # once the commit is in flight, whether HEAD advanced decides - a commit
  # git completed is never rolled back (hook residue stays visible instead of
  # being restored over), an unfinished one is. Best-effort and non-exiting:
  # this runs from a trap and must release the lock no matter what, and a
  # failed restore keeps the snapshots and says so.
  if [ "$ledger_phase" = mutating ]; then
    _restore_files || {
      keep_snapshots=1
      printf '%s\n' "ledger restore failed at exit: pre-mutation snapshots kept at $snap_item and $snap_index - inspect $DIR" >&2
    }
    _unstage_pair || {
      _pair_rel
      post=$(git --literal-pathspecs -C "$repo_root" status --porcelain --untracked-files=all -- "$item_rel" "$index_rel" 2>/dev/null || echo dirty)
      if [ -n "$post" ]; then
        keep_snapshots=1
        printf '%s\n' "ledger unstaging failed at exit: the pair may remain staged - snapshots kept at $snap_item and $snap_index - inspect $DIR" >&2
      fi
    }
  elif [ "$ledger_phase" = committing ]; then
    now_head=$(git -C "$repo_root" rev-parse -q --verify HEAD 2>/dev/null || :)
    if [ "$now_head" = "$commit_head" ]; then
      # the commit never landed - roll the pair back
      _pair_rel
      post=$(git --literal-pathspecs -C "$repo_root" status --porcelain --untracked-files=all -- "$item_rel" "$index_rel" 2>/dev/null || echo dirty)
      if [ -n "$post" ]; then
        _restore_files || {
          keep_snapshots=1
          printf '%s\n' "ledger restore failed at exit: pre-mutation snapshots kept at $snap_item and $snap_index - inspect $DIR" >&2
        }
        _unstage_pair || {
          keep_snapshots=1
          printf '%s\n' "ledger unstaging failed at exit: the pair may remain staged - snapshots kept at $snap_item and $snap_index - inspect $DIR" >&2
        }
      fi
    fi
  fi
  # Only a lock this process created is removed: a failed acquisition
  # attempt must never rmdir the winning mutation's live lock (lock theft).
  [ "$lock_created" = 1 ] && rmdir "$LOCK" 2>/dev/null || :
  [ "$keep_snapshots" = 1 ] || rm -f "$snap_item" "$snap_index" "$git_err" 2>/dev/null
  rm -f "$ledger_tmp" 2>/dev/null
}

acquire_lock() {
  ensure_dir
  LOCK="$DIR/.track-work.lock"
  # Traps are installed BEFORE the lock exists: a signal in the window
  # between mkdir and trap installation would strand the lock dir forever.
  # POSIX signal traps RESUME the script unless they exit - a trap that only
  # cleaned up would leave the mutation running without its lock (#40 review).
  # Exiting here runs the EXIT trap, which reconciles the ledger.
  trap 'cleanup' EXIT
  trap 'exit 129' HUP
  trap 'exit 130' INT
  trap 'exit 143' TERM
  mkdir "$LOCK" 2>/dev/null || fail "another track-work mutation is in progress: $LOCK"
  lock_created=1
}

ledger_clean() {
  # Both-or-neither precondition (#40): refuse loudly when the ledger carries
  # uncommitted changes (a raw edit masquerading as an engine mutation, or a
  # stale temp) instead of sweeping it into the engine's own commit.
  # --untracked-files=all overrides status.showUntrackedFiles=no hiding raw
  # files; --literal-pathspecs keeps a configured dir with wildcard
  # characters from selecting other paths. The lock dir is empty and git
  # never lists empty directories, so it needs no exclusion.
  if ! st=$(git --literal-pathspecs -C "$repo_root" status --porcelain --untracked-files=all -- "$DIR_REL"); then
    fail "ledger check failed: git status could not run"
  fi
  [ -z "$st" ] || fail "ledger dirty: uncommitted changes under $DIR_REL - commit or stash them before mutating the ledger"
}

ledger_snapshot() {
  # $1 item path, $2 index path - capture pre-mutation state for rollback.
  # The rollback phase arms only AFTER both snapshots are durable: a failed
  # snapshot must never arm the trap's restore, which reads a missing
  # snapshot as "file was absent" and would delete live ledger files (#40
  # review).
  snap_item_path="$1"; snap_index_path="$2"
  snap_item_exists=0; snap_index_exists=0
  if [ -e "$1" ]; then
    snap_item=$(mktemp "${TMPDIR:-/tmp}/tw-snap.XXXXXX") || fail "could not snapshot item"
    cp "$1" "$snap_item" || { rm -f "$snap_item"; fail "could not snapshot item"; }
    snap_item_exists=1
  fi
  if [ -e "$2" ]; then
    snap_index=$(mktemp "${TMPDIR:-/tmp}/tw-snap.XXXXXX") || fail "could not snapshot index"
    cp "$2" "$snap_index" || { rm -f "$snap_index"; fail "could not snapshot index"; }
    snap_index_exists=1
  fi
  ledger_phase=mutating
}

_restore_files() {
  # Pre-mutation bytes back in place (both-or-neither rollback, #40).
  if [ "$snap_item_exists" = 1 ]; then
    cp "$snap_item" "$snap_item_path" 2>/dev/null || return 1
  else
    rm -f "$snap_item_path" 2>/dev/null || return 1
  fi
  if [ "$snap_index_exists" = 1 ]; then
    cp "$snap_index" "$snap_index_path" 2>/dev/null || return 1
  else
    rm -f "$snap_index_path" 2>/dev/null || return 1
  fi
  return 0
}

_unstage_pair() {
  # Drop the staged copies (git add ran before the failed commit) - leaving
  # them would keep the pair staged-modified against HEAD. On unborn HEAD
  # there is no HEAD to reset to; --ignore-unmatch makes absent entries
  # harmless while real removal failures still propagate.
  _pair_rel
  if git -C "$repo_root" rev-parse -q --verify HEAD >/dev/null 2>&1; then
    git --literal-pathspecs -C "$repo_root" reset -q HEAD -- "$item_rel" "$index_rel" 2>/dev/null || return 1
  else
    git --literal-pathspecs -C "$repo_root" rm --cached -q --ignore-unmatch -- "$item_rel" "$index_rel" 2>/dev/null || return 1
  fi
  return 0
}

ledger_restore() {
  # Both-or-neither rollback (#40): put item and index back exactly as they
  # were, unstaged and all. A failed unstage is judged by the resulting state
  # (a transient index.lock failure with nothing left staged is converged);
  # genuine residue is loud and PRESERVES the snapshots for recovery.
  restore_failed=0
  _restore_files || restore_failed=1
  _unstage_pair || {
    post=$(git --literal-pathspecs -C "$repo_root" status --porcelain --untracked-files=all -- "$item_rel" "$index_rel" 2>/dev/null || echo dirty)
    [ -z "$post" ] || restore_failed=1
  }
  if [ "$restore_failed" = 1 ]; then
    keep_snapshots=1
    ledger_phase=""
    fail "ledger restore failed: $DIR was not fully rolled back - pre-mutation snapshots kept at $snap_item and $snap_index"
  fi
  ledger_phase=""
}

ledger_commit() {
  # $1 commit message. Commits item and index together - both or neither
  # (#40): on failure the pre-mutation files are restored and the engine
  # fails loudly; a no-content change (idempotent flip) commits nothing.
  # -q keeps git's branch/summary line off stdout (the engine's stdout is a
  # machine-consumed result line); --literal-pathspecs keeps configured dir
  # names with wildcard characters from selecting other paths.
  _pair_rel
  git_err=$(mktemp "${TMPDIR:-/tmp}/tw-git.XXXXXX") || fail "could not create git-error temp"
  if ! git --literal-pathspecs -C "$repo_root" add -- "$item_rel" "$index_rel" 2>"$git_err"; then
    detail=$(tail -n 1 "$git_err" 2>/dev/null)
    [ -n "$detail" ] || detail="no message from git"
    ledger_restore
    fail "ledger commit failed: git add rejected the ledger ($detail)"
  fi
  if git --literal-pathspecs -C "$repo_root" diff --cached --quiet -- "$item_rel" "$index_rel" 2>/dev/null; then
    ledger_phase=""
    return 0
  fi
  # The commit itself is the atomicity point. The baseline is captured
  # BEFORE the phase flips, so an interrupt never compares against an unset
  # baseline, and cleanup reconciles against whether HEAD advanced instead
  # of restoring over a commit git completed.
  commit_head=$(git -C "$repo_root" rev-parse -q --verify HEAD 2>/dev/null || :)
  ledger_phase=committing
  if ! git --literal-pathspecs -C "$repo_root" commit -q -m "$1" -- "$item_rel" "$index_rel" 2>"$git_err"; then
    detail=$(tail -n 1 "$git_err" 2>/dev/null)
    [ -n "$detail" ] || detail="git commit exited nonzero without a message"
    # A nonzero exit does not prove the ref never moved (git can die after
    # updating HEAD): reconcile before restoring.
    now_head=$(git -C "$repo_root" rev-parse -q --verify HEAD 2>/dev/null || :)
    if [ "$now_head" != "$commit_head" ]; then
      ledger_phase=""
      fail "ledger commit failed but HEAD advanced - inspect the committed result before retrying: $detail"
    fi
    ledger_restore
    fail "ledger commit failed: $detail"
  fi
  # Confinement: the landed commit must carry only the item and its
  # index - no extras. A pre-commit hook CAN stage extra
  # paths into a pathspec commit (verified empirically) - git's mechanics,
  # not ours - so a widened or partial commit is reported loudly instead of
  # certified as success. core.quotePath=false keeps non-ASCII ledger
  # paths unquoted so names compare like with like (NUL output cannot be
  # used here: POSIX command substitution drops NUL bytes).
  cnames=$(git -c core.quotePath=false --literal-pathspecs -C "$repo_root" show --no-renames --name-only --format= HEAD)
  n_cnames=$(printf '%s\n' "$cnames" | grep -c .)
  bad=$(printf '%s\n' "$cnames" | grep -v -x -F -e "$item_rel" -e "$index_rel" || true)
  # Engine success means a clean ledger - the whole ledger, same scope as the
  # pre-mutation check, minus the engine's own snapshot/error temps.
  post=$(git --literal-pathspecs -C "$repo_root" status --porcelain --untracked-files=all -- "$DIR_REL" 2>/dev/null || echo dirty)
  post=$(printf '%s\n' "$post" | grep -v 'tw-snap\.\|tw-git\.' || true)
  ledger_phase=""
  [ -z "$bad" ] || fail "ledger commit includes unexpected paths (hook?): $(printf '%s' "$bad" | tr '\n' ' ')"
  # git reports DELTAS: a legacy index committed ahead of its item (drift)
  # yields a legitimate one-path pair commit; with no extra names, at least
  # one pair member must have landed.
  [ "$n_cnames" -ge 1 ] || fail "ledger commit is incomplete (hook?): expected the item and its index, got none"
  [ -z "$post" ] || fail "ledger not clean after commit: $(printf '%s' "$post" | tr '\n' ' ')"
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
  ledger_tmp="$tmp"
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
  ledger_tmp=""
  write_index || { ledger_restore; fail "could not write index for $id"; }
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
  ledger_tmp="$tmp"
  awk -v k="$key" -v v="$value" 'BEGIN{done=0} /^---$/{c++} c==1 && $0 ~ "^"k":" && !done {print k": "v; done=1; next} {print} END{if(!done) exit 42}' "$f" > "$tmp" || { rm -f "$tmp"; ledger_tmp=""; fail "missing frontmatter field '$key' in $1"; }
  mv "$tmp" "$f"
  ledger_tmp=""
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
  write_index || { ledger_restore; fail "could not write index for $1"; }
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
