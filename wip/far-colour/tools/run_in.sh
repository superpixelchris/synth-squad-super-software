#!/bin/bash
# Run one render script against a build, writing its pictures into a folder.
# Usage: bash wip/far-colour/tools/run_in.sh /path/to/build.html OUT_DIR script.js
set -e; ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"; mkdir -p "$2"; J="$(cd "$(dirname "$3")" && pwd)/$(basename "$3")"
cd "$2" && HTML="file://$1" node "$ROOT/tests/browser/lg/run.js" "$J" > "log_$(basename "$3").txt"
