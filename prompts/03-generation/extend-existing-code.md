# Extend existing code

**Lecture notes:** Section 3.6

## Purpose

Add one capability to an existing function without changing its existing behaviour. AI tools asked to "add" something often also rename variables, reformat code, change defaults or fix things they consider wrong. Each of these is an unreviewed change.

## When to use

- Adding an argument, an output or an option to a function that already has tests.

## Template

```text
Extend the function below with exactly one new capability:
{description of the capability, with names, shapes and units}

Function (current version):
{paste the function}

Requirements:
- When the new capability is not used, the function must behave exactly as
  before: same results, same exceptions, same signature for existing
  arguments.
- Change only the lines needed for the new capability. Do not rename,
  reformat or reorder existing code.
- Return the complete new function, then a unified diff against the current
  version.
- Propose one test for the new capability, with an expected value that does
  not come from the function.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The diff touches only the lines needed. | Unrelated changes hide in large diffs. |
| The existing test suite passes unchanged. | This is the definition of "behaviour unchanged". |
| Defaults reproduce the old behaviour exactly. | A changed default changes every existing caller. |
| The new test has an independent expected value. | See `prompts/05-testing/ground-truth-test.md`. |

## Worked example

```text
Extend the function below with exactly one new capability:
an optional argument `rows_per_block` already exists; add an optional
argument `snr_min` (float, default None). When given, pixels whose peak |F|
divided by the FDF noise is below snr_min are set to NaN in all three output
maps. The FDF noise is supplied by an additional argument `sigma_fdf`
(float, Jy/beam), required only when snr_min is given.

Function (current version):
{paste process_cube from rmpipe/pipeline.py}

Requirements: (as in the template)
```

With `snr_min=None`, the existing tests in `tests/test_io_pipeline.py` and `tests/test_ground_truth.py` must pass without modification.
