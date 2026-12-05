#!/bin/bash
# Renders the cast (both bodies, 4 views) and 100 random looks (both bodies, 4 views) of one build: bash render.sh <build.html> <outdir>
set -e; T="$(cd "$(dirname "$0")" && pwd)"; R="$(cd "$T/../../.." && pwd)"; H="$(realpath "$1")"; O="$2"; mkdir -p "$O/cast" "$O/rnd"
(cd "$O/cast" && HTML="file://$H" node "$R/tests/browser/lg/run.js" "$R/wip/cast-5g/tools/cast.js" > info.txt)
(cd "$O/rnd" && HTML="file://$H" node "$R/tests/browser/lg/run.js" "$T/rnd100.js" > info.txt)
echo done "$O" $(ls "$O/cast" | wc -l) $(ls "$O/rnd" | wc -l)
