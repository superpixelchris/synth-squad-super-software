#!/bin/bash
# One round: pack, compare with a reference pack, embed, quick build, syntax check, render the tiles.   bash wip/pregnant-belly/round.sh <reference pack.json> [tiles dir name]
set -e; ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$ROOT/mannequin"; python3 pack.py > /dev/null
cd "$ROOT"; python3 wip/pregnant-belly/cmp_pack.py "$1" mannequin/body_pack.json | tail -1
python3 wip/pregnant-belly/embed.py; bash cleanup/rebuild.sh; (cd tests/browser && node perr.js new_test.html)
D="$ROOT/wip/pregnant-belly/tiles/${2:-new}"; mkdir -p "$D"; cd "$D"; node "$ROOT/tests/browser/lg/run.js" "$ROOT/wip/pregnant-belly/render.js"
