#!/bin/sh
# sh studio/outbox.sh outbox-w3 "studio/out/Night 33 - Name.mp4" night-033.mp4 "Night 33: video"
# Adds one file to an outbox branch and keeps what is there, without downloading the other videos (they are 30 to 95 MB each) and without checking anything out. The last word may be a whole commit message.
# Prints the commit; the public address is https://raw.githubusercontent.com/evanesaias/make-it-to-morning/<commit>/<name>. A branch that is not there yet starts empty.
set -e
cd "$(dirname "$0")/.."; BR="$1"; F="$2"; N="$3"; M="$4"
[ "$(stat -c %s "$F")" -lt 95000000 ] || { echo "too big: under 95 MB, please"; exit 1; }
for i in 1 2 3; do
  if git fetch -q --depth 1 origin "$BR" 2>/dev/null; then S=$(git rev-parse FETCH_HEAD); else S=""; fi
  export GIT_INDEX_FILE="$(mktemp -u)"; if [ -n "$S" ]; then git read-tree "$S"; else git read-tree --empty; fi
  git update-index --add --cacheinfo "100644,$(git hash-object -w "$F"),$N"; T=$(git write-tree); C=$(printf '%s\n' "$M" | git commit-tree "$T" ${S:+-p "$S"}); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
  if git push -q origin "$C:refs/heads/$BR"; then echo "$C"; git ls-tree -l "$C"; exit 0; fi
  sleep 3
done
echo "push refused three times"; exit 1
