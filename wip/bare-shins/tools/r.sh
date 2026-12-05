#!/bin/bash
# Run a render script against a build, writing its pictures into a folder: bash r.sh OUT_DIR BUILD.html SCRIPT.js
set -e; HERE="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$HERE/../../.." && pwd)"
mkdir -p "$1"; OUT="$(cd "$1" && pwd)"; B="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"; S="$(cd "$(dirname "$3")" && pwd)/$(basename "$3")"
cd "$OUT" && HTML="file://$B" node "$REPO/tests/browser/lg/run.js" "$S"
