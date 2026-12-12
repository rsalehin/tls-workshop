#!/usr/bin/env bash
# Verify every skill's automated acceptance check on its fixtures:
# fixtures named good_* must be accepted, fixtures named bad_* rejected.
# Run from the repository root.
set -uo pipefail
status=0
for check in skills/*/*/eval/check.sh; do
  skill_dir="$(dirname "$(dirname "$check")")"
  for fixture in "$skill_dir"/eval/fixtures/*; do
    name="$(basename "$fixture")"
    if bash "$check" "$fixture" > /tmp/skill_check.log 2>&1; then
      result=accepted
    else
      result=rejected
    fi
    case "$name" in
      good_*) expected=accepted ;;
      bad_*)  expected=rejected ;;
      *)      continue ;;
    esac
    if [ "$result" = "$expected" ]; then mark=ok; else mark=FAIL; status=1; fi
    printf '%-4s %-30s %-34s %s\n' "$mark" "${skill_dir#skills/}" "$name" "$result"
  done
done
exit $status
