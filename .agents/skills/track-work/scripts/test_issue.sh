#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
ISSUE="$SCRIPT_DIR/issue.sh"
TMP=$(mktemp -d "${TMPDIR:-/tmp}/track-work-test.XXXXXX")
trap 'rm -rf "$TMP"' EXIT HUP INT TERM

git init -q "$TMP"
cd "$TMP"
git config user.email t@example.com
git config user.name T

"$ISSUE" new "First issue" --type feature --priority p1 >/dev/null
"$ISSUE" status ISSUE-001 backlog >/dev/null
"$ISSUE" block ISSUE-001 >/dev/null
"$ISSUE" unblock ISSUE-001 >/dev/null
[ "$("$ISSUE" list --status open | cut -f2)" = backlog ]

if "$ISSUE" show ../../README >/dev/null 2>&1; then
  echo "path traversal accepted" >&2; exit 1
fi
if TW_ISSUES_DIR=../escape "$ISSUE" list >/dev/null 2>&1; then
  echo "escaping issues dir accepted" >&2; exit 1
fi
if "$ISSUE" new 'bad " title' >/dev/null 2>&1; then
  echo "unsafe title accepted" >&2; exit 1
fi

create_with_retry() {
  title=$1; attempts=0
  until "$ISSUE" new "$title" --type bug --priority p2 >/dev/null 2>&1; do
    attempts=$((attempts + 1))
    [ "$attempts" -lt 20 ] || { echo "lock did not clear" >&2; return 1; }
    sleep 0.05
  done
}
create_with_retry "Parallel A" & p1=$!
create_with_retry "Parallel B" & p2=$!
wait "$p1"
wait "$p2"

printf 'custom body content\n' > "$TMP/body.md"
"$ISSUE" new "With body" --type feature --priority p3 --body-file "$TMP/body.md" >/dev/null
grep -q "custom body content" .agents/issues/ISSUE-004.md
ln -s "$TMP/body.md" "$TMP/body-link.md"
if "$ISSUE" new "Bad body" --body-file "$TMP/body-link.md" >/dev/null 2>&1; then
  echo "symlink body accepted" >&2; exit 1
fi
if "$ISSUE" new "Bad body" --body-file "$TMP/nope.md" >/dev/null 2>&1; then
  echo "missing body accepted" >&2; exit 1
fi

[ "$("$ISSUE" list | wc -l | tr -d ' ')" = 4 ]
[ "$(grep -c '^| \[ISSUE-' .agents/issues/README.md)" = 4 ]

# #40: every mutation commits item+index together - the ledger never stays dirty.
[ -z "$(git status --porcelain -- .agents/issues)" ] || { echo "engine left the ledger dirty" >&2; exit 1; }
git log --oneline -1 >/dev/null || { echo "engine made no ledger commits" >&2; exit 1; }
# commit failure restores the pre-mutation files and fails loudly
# (a failing pre-commit hook is the hermetic injection: identity may fall
# back to the machine's global config, a hook failure cannot)
printf '#!/bin/sh\nexit 1\n' > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
if sh "$ISSUE" status ISSUE-001 review >/dev/null 2>&1; then
  echo "commit failure silently swallowed" >&2; exit 1
fi
grep -q '^status: backlog' .agents/issues/ISSUE-001.md || { echo "item not restored after commit failure" >&2; exit 1; }
[ -z "$(git status --porcelain -- .agents/issues)" ] || { echo "ledger dirty after rolled-back flip" >&2; exit 1; }
rm -f .git/hooks/pre-commit
# a raw ledger edit refuses loudly instead of riding the engine's commit
printf 'raw tamper\n' >> .agents/issues/ISSUE-001.md
if sh "$ISSUE" status ISSUE-001 review >/dev/null 2>&1; then
  echo "raw ledger edit swept into an engine commit" >&2; exit 1
fi
grep -q '^status: backlog' .agents/issues/ISSUE-001.md || { echo "refusal mutated the item" >&2; exit 1; }
git checkout -q -- .agents/issues

# snapshot failure (unwritable TMPDIR) must refuse loudly, mutate nothing,
# and release the lock - never delete live files to "roll back"
if TMPDIR=/nonexistent-rpw40 sh "$ISSUE" status ISSUE-001 review >/dev/null 2>&1; then
  echo "snapshot failure silently swallowed" >&2; exit 1
fi
grep -q '^status: backlog' .agents/issues/ISSUE-001.md || { echo "snapshot failure mutated the item" >&2; exit 1; }
[ -z "$(git status --porcelain -- .agents/issues)" ] || { echo "ledger dirty after snapshot failure" >&2; exit 1; }
sh "$ISSUE" status ISSUE-001 review >/dev/null    # lock was released: this succeeds

# a signal landing mid-commit never leaves residue: a commit git completed is
# authoritative; cleanup reconciles against git's actual state
printf '#!/bin/sh\nprintf entered > "%s/hook-entered"\nsleep 5\nexit 0\n' "$TMP" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
sh "$ISSUE" status ISSUE-001 in-progress >/dev/null 2>&1 &
spid=$!
tries=0
until [ -f "$TMP/hook-entered" ]; do
  tries=$((tries + 1))
  [ "$tries" -lt 200 ] || { echo "pre-commit hook never entered" >&2; kill -TERM "$spid" 2>/dev/null || :; wait "$spid" 2>/dev/null || :; exit 1; }
  sleep 0.05
done
kill -TERM "$spid"
wrc=0
wait "$spid" 2>/dev/null || wrc=$?
[ "$wrc" -eq 143 ] || { echo "engine did not terminate on TERM (rc=$wrc)" >&2; exit 1; }
[ -z "$(git status --porcelain -- .agents/issues)" ] || { echo "ledger dirty after mid-commit signal" >&2; exit 1; }
grep -q '^status: in-progress' .agents/issues/ISSUE-001.md || { echo "committed flip lost to signal rollback" >&2; exit 1; }
rm -f .git/hooks/pre-commit
sh "$ISSUE" status ISSUE-001 in-progress >/dev/null    # idempotent no-op proves the lock was released

[ -z "$(git status --porcelain -- .agents/issues)" ] || { echo "ledger dirty at suite end" >&2; exit 1; }
sh -n "$ISSUE"
echo "issue.sh tests passed"
