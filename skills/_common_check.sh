#!/usr/bin/env bash
# Shared runner: run a skill's acceptance_test.py against a candidate module.
# Usage: bash skills/_common_check.sh <skill eval dir> <candidate .py file>
set -euo pipefail
EVAL_DIR="$(cd "$1" && pwd)"
CANDIDATE="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
export CANDIDATE
python -m pytest -q -p no:cacheprovider --rootdir="$EVAL_DIR" \
    -c /dev/null "$EVAL_DIR/acceptance_test.py"
