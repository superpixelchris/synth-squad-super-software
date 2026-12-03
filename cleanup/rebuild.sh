# Quick build: writes ONLY the test build (tests/browser/new_test.html and new_ws.html). The delivered tool is written only by release.py.
set -e; ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"; B=$(mktemp "${TMPDIR:-/tmp}/ssss_build_XXXXXX.html"); trap 'rm -f "$B"' EXIT
python3 build2.py >/dev/null && python3 post.py >/dev/null && python3 gen3.py "$B" >/dev/null && python3 tools/mktest.py "$B"
