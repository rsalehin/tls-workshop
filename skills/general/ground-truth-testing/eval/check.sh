#!/usr/bin/env bash
# Automated part of the acceptance check for this skill.
# Usage, from the repository root:
#   bash skills/general/ground-truth-testing/eval/check.sh path/to/candidate_tests.py
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
python "$HERE/../scripts/mutation_check.py" \
    --module rmpipe/rmsynth.py \
    --mutations "$HERE/mutations.json" \
    --tests "$1"
