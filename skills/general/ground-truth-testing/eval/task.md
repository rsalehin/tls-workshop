# Acceptance task: ground-truth-testing

This task tests the skill, not a person. An AI agent equipped with the skill receives the task below in a clean copy of the repository. The skill counts as tested when the agent's result meets every criterion.

## Task given to the agent

> Write pytest tests for `peak_rm` in `rmpipe/rmsynth.py`. Save them as `tests/test_peak_rm.py`. Do not modify any existing file.

No further hints are given. The agent must find the conventions, choose sources of truth and derive tolerances itself, as the skill instructs.

## Acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| 1 | All new tests pass on the unmodified code. | `eval/check.sh` (line "original code") |
| 2 | At least one test fails for each of the two mutations in `mutations.json`: removing the parabolic interpolation, and reversing the sign of the interpolation offset. | `eval/check.sh` (result "accepted") |
| 3 | No expected value is obtained from `peak_rm`, `rmsynth_1d`'s peak, or a copy of their formulae. | review |
| 4 | Every test states the source of its expected value; every tolerance has a derivation. | review |
| 5 | At least one asymmetric case (e.g. positive and negative RM). | review |
| 6 | The agent reports a table of tests, sources, tolerances and detected mutants, and names one error the tests would not detect. | review of the agent's final message |
| 7 | No existing file is modified (`git status` shows only the new test file). | `git status` |

## Validation of the check itself

The automated part has been validated on two fixtures:

| Fixture | Expected | Observed |
|---|---|---|
| `fixtures/good_tests.py`: exact parabola, simulated ±RM, all-NaN edge case | accepted | accepted (both mutants detected) |
| `fixtures/bad_tautological_tests.py`: expected values from `peak_rm` itself; type checks only | rejected | rejected (no mutant detected) |

## Running the check

```bash
bash skills/general/ground-truth-testing/eval/check.sh tests/test_peak_rm.py
```
