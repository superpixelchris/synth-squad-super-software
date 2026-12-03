#!/bin/bash
# Fit checks: random characters + every garment on every body. Usage: bash tests/fit_check.sh <built html> [count] [seed]
# The same seed gives the same characters every run; another seed tries a fresh set.
set -e; OUT=$(mktemp -d); cd "$(dirname "$0")/.."
node tests/fit_gen.js "$1" "$OUT" "${2:-300}" "${3:-12345}" > /dev/null && node tests/fit_bodies.js "$1" "$OUT" > /dev/null && python3 tests/fit_check.py "$OUT"
