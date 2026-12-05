#!/bin/bash
# The full test set, run against the test build tests/browser/new_test.html (make it first: bash cleanup/rebuild.sh).
# Takes about 30 to 40 minutes. Do not rebuild while it runs. Logs go to tests/browser/results/.
# Usage: bash tests/run_all.sh
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; B="$ROOT/tests/browser"; OUT="$B/results"; mkdir -p "$OUT"
[ -f "$B/new_test.html" ] || { echo "No test build: run  bash cleanup/rebuild.sh  first"; exit 2; }
cd "$B"
echo "1/5 browser suite (30 sections)...";  bash suite.sh > "$OUT/suite.log" 2>&1
echo "2/5 code round-trip...";              (cd au && node code_t.js | grep -c true) > "$OUT/code.txt" 2>&1
echo "3/5 version check...";                (cd gl/t && node ver_t.js | grep -c false) > "$OUT/ver.txt" 2>&1
echo "4/5 fit checks (300 characters)...";  bash "$ROOT/tests/fit_check.sh" "$B/new_test.html" 300 > "$OUT/fit.txt" 2>&1
echo "5/5 template draft check...";         node tpl_t.js > "$OUT/tpl.txt" 2>&1

ok=1; check() { if [ "$2" = "1" ]; then echo "  PASS  $1"; else echo "  FAIL  $1"; ok=0; fi; }
echo; echo "Results:"
n=$(grep -c '^===' "$OUT/suite.log"); f=$(grep -c 'FAIL' "$OUT/suite.log")
check "suite: $n of 30 sections ran, $f FAIL" "$([ "$n" = 30 ] && [ "$f" = 0 ] && echo 1)"
# A section that crashes prints "Node.js v..." at its end. Any crash is a failure. (card_t, shot_t and rim_t crashed from late
# November to 3 December, in pinholes() during a scene render; fixed on 3 December, so no crash is expected any more.)
crashed=$(awk '/^=== /{s=$2} /^Node.js v/{print s}' "$OUT/suite.log" | sort | tr '\n' ' ')
if [ -z "$crashed" ]; then check "no suite section crashed" 1
else check "suite sections crashed: $crashed" 0; fi
# The whole suite output against the reference (suite5.log: stage 5i, the new body as the default), with the known noise masked:
# timings, the camera position after 60 wheel notches and after a drag (cam_t), the fence piece name, package and scene file sizes, tpl_t's restDiff/poseDiff.
# (Until 5h this compared only lines containing "flags", which no section prints, so it compared nothing.)
norm() { sed -E -e "s/'[0-9]+ms'/'Nms'/g" -e 's/^60 notches out .*/60 notches out (noise)/' -e 's/chainlink_mid(_alt)?/chainlink_mid*/g' \
  -e 's/^after \{"id":"__edit".*\} \[/after (editor camera after a drag: noise) [/' -e 's/^package [0-9]+/package N/' -e 's/^scene file [0-9]+/scene file N/' -e 's/"restDiff":[0-9]+,"poseDiff":[0-9]+/"restDiff":N,"poseDiff":N/' "$1"; }
if diff <(norm "$B/reference/suite5.log") <(norm "$OUT/suite.log") > "$OUT/flags.diff"; then check "suite output identical to the reference" 1
else check "suite output identical to the reference (see results/flags.diff)" 0; fi
check "code round-trip: $(cat "$OUT/code.txt") true (need 37)" "$([ "$(cat "$OUT/code.txt")" = 37 ] && echo 1)"
check "version check: $(cat "$OUT/ver.txt") false (need 0)" "$([ "$(cat "$OUT/ver.txt")" = 0 ] && echo 1)"
check "fit checks: $(tail -1 "$OUT/fit.txt")" "$(grep -q 'fit checks: all passed' "$OUT/fit.txt" && echo 1)"
check "template draft check: $(grep -o 'errors.*' "$OUT/tpl.txt")" "$(grep -q 'errors \[\]' "$OUT/tpl.txt" && echo 1)"
echo; [ $ok = 1 ] && { echo "ALL PASSED"; exit 0; } || { echo "SOMETHING FAILED: read tests/browser/results/"; exit 1; }
