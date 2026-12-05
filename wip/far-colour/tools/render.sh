#!/bin/bash
# Cast (both bodies, 4 views) and 100 random looks (both bodies, 4 views) of one build, auto-blink off.
# Usage: bash wip/far-colour/tools/render.sh /path/to/build.html OUT_DIR     (writes OUT_DIR/cast and OUT_DIR/rnd)
set -e; ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; H="$1"; O="$2"; mkdir -p "$O/cast" "$O/rnd"
(cd "$O/cast" && HTML="file://$H" node "$ROOT/tests/browser/lg/run.js" "$ROOT/wip/cast-5g/tools/cast.js" > log.txt)
(cd "$O/rnd" && HTML="file://$H" node "$ROOT/tests/browser/lg/run.js" "$ROOT/wip/far-colour/tools/rnd100.js" > log.txt)
