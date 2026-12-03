#!/bin/bash
# The gate moved in stage 4f: regular height is checked against the previous stage, field by field.
cd "$(dirname "$0")" && python3 pack.py > /dev/null && python3 checks/gate.py "$@"
