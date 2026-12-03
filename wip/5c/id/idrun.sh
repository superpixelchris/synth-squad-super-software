#!/bin/bash
# idrun.sh TAG HTML OUTDIR : draws the identity set (cast 8 x today/new x regular/short x rest/pose x 4 views; 80 seeded random adult looks x 4 views
# on the new body, every 4th posed, and each in 2 views on today's body) from build HTML into OUTDIR, five browsers in parallel.
H=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$H/../../.." && pwd); TAG=$1; HTMLF=$(realpath "$2"); OUT=$(realpath -m "$3"); mkdir -p "$OUT"
for P in 0 1 2 3 4; do
  sed "s#__OUT__#$OUT#; s#__TAG__#$TAG#; s#__PART__#$P#" "$H/idshot.js" > "$OUT/_${TAG}_$P.js"
  ( cd "$ROOT/tests/browser/lg" && HTML="file://$HTMLF" node run.js "$OUT/_${TAG}_$P.js" > "$OUT/log_${TAG}_$P.txt" 2>&1 ) &
done; wait; echo "done $TAG"
