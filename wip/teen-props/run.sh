#!/bin/bash
# Run one of this folder's browser scripts against a build. From the repository root:
#   bash wip/teen-props/run.sh <script.js> [build.html] [output dir for pictures]
# Default build: tests/browser/new_test.html. Pictures the script returns are written into the output dir (default: the current one).
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
S="$ROOT/wip/teen-props/$1"; B="${2:-$ROOT/tests/browser/new_test.html}"; O="${3:-.}"
mkdir -p "$O"; cd "$O" && HTML="file://$B" node "$ROOT/tests/browser/lg/run.js" "$S"
