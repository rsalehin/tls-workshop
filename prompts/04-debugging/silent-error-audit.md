# Silent-error audit

**Lecture notes:** Section 4.8 · **Related skill:** `skills/radio-astronomy/polarisation-conventions`

## Purpose

Review a function line by line against stated conventions. Code that follows a different convention is correct code for a different problem. Neither a human reviewer nor an AI tool can recognise it unless the conventions are supplied. The tabular format forces every relevant line to be examined, instead of a general impression of correctness.

## When to use

- Before relying on AI-generated or inherited code that computes physical quantities.
- After a ground-truth test fails, to locate the line responsible.

## Template

```text
Check the function below line by line against the conventions listed. For
every line that involves a physical quantity, state the quantity, its unit,
its array shape, and whether the line agrees with the conventions. Report
disagreements only after the complete line-by-line table.

Conventions:
{conventions block}

Function:
{function to check}
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The table covers every line with a physical quantity. | Skipped lines are unreviewed lines. |
| Units and shapes in the table match your own reading. | A mismatch indicates either a code error or a misunderstanding by the model. |
| Each reported disagreement cites the convention it violates. | A disagreement without a convention is an opinion. |
| Confirm each disagreement with a ground-truth test. | An audit is not sufficient on its own (Section 4.8). |

## Worked example

```text
Check the function below line by line against the conventions listed. For
every line that involves a physical quantity, state the quantity, its unit,
its array shape, and whether the line agrees with the conventions. Report
disagreements only after the complete line-by-line table.

Conventions:
- P = Q + iU; polarisation angle chi = 0.5 * arctan2(U, Q), IAU convention
- Faraday-thin source: P = p0 * exp[2i (chi0 + phi * lambda^2)]
- FDF kernel: exp[-2i * phi * (lambda^2 - lambda0^2)], lambda0^2 = weighted
  mean of lambda^2
- frequencies in Hz, lambda^2 in m^2, phi in rad m^-2; cubes have shape
  (nchan, ny, nx)

Function:
{one of rmsynth_bug_lambda, rmsynth_bug_sign, angle_bug or
intrinsic_angle_bug from examples/buggy/bugs.py, with the BUG comments
removed}
```

With the conventions supplied, the audit should identify each of the four errors. The prompt's evaluation in `prompts/EVALUATION.md` records whether it did.
