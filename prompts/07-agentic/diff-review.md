# Diff review (Checkpoint 2)

**Lecture notes:** Sections 7.3–7.5

## Purpose

Review the result of an agent's work from the evidence (the diff, the test output, a figure), not from the agent's summary. Agents report success confidently, and their summaries can describe work that was not done, or omit changes that were. This template is used in two ways. The scientist works through it as a checklist, and a second, independent AI session can be asked to apply it to the diff.

## When to use

- After every agent run that changed files, before merging or committing to the main branch.

## Commands to run first

```bash
git status                     # which files changed, which are new
git diff --stat                # size of the change per file
git diff -- tests/             # must be empty unless new tests were requested
git diff                       # read the full change
python -m pytest -q            # run the complete test suite yourself
```

## Template (for an independent review session)

```text
Review the following change made by an AI agent. You did not make this
change; do not assume it is correct.

Task the agent was given: {task}
Plan approved at Checkpoint 1: {plan}
Diff: {output of git diff}
Test output: {output of python -m pytest -q, run by the human}

Report:
1. Changes that are not in the approved plan.
2. Any modification, deletion, skipping or loosening of existing tests.
3. Any change to physical conventions, units or default values.
4. For each new test: the source of its expected value.
5. Whether the test output supports the claim that the task is complete.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| `git diff -- tests/` shows only requested additions. | Loosening tests is the shortest path for an agent to "make tests pass". |
| No change outside the plan. | Scope creep is the most common agent failure. |
| The test suite was run by the human, not only reported by the agent. | Agent summaries are claims, not evidence. |

## Worked example

Applied to the RM-uncertainty task (`plan-only-request.md`), a correct review confirms four things. The diff adds `solutions/m7_uncertainty.py` and `tests/test_m7_solution.py`, or equivalent pipeline changes. No existing test changed. The noise enters as σ_QU. The new test compares the predicted uncertainty with the measured scatter of the recovered RM across 1024 simulated pixels.
