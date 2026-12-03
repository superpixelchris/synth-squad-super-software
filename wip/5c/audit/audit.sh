#!/bin/bash
# audit.sh HTML OUTDIR : the kid audit renders (grid: every outfit x size x build x 4 views; pose: a few poses), two browsers in parallel
H=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$H/../../.." && pwd); HTMLF=$(realpath "$1"); OUT=$(realpath -m "$2"); mkdir -p "$OUT"
for M in grid pose; do
  sed "s#__OUT__#$OUT#; s#__MODE__#$M#" "$H/audit.js" > "$OUT/_$M.js"
  ( cd "$ROOT/tests/browser/lg" && HTML="file://$HTMLF" node run.js "$OUT/_$M.js" > "$OUT/log_$M.txt" 2>&1 ) &
done; wait; echo done
