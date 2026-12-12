# Edge-case tests

**Lecture notes:** Section 5.5 · **Related skill:** `skills/general/ground-truth-testing`

## Purpose

Obtain tests for inputs at the boundary of what a function is designed for: no signal, missing data, all data missing, extreme values, the smallest valid input. Most silent failures in production pipelines occur at these boundaries, and they are rarely exercised by the typical inputs used during development.

## When to use

- After the ground-truth tests of a function exist and pass.
- When a function will process real data with flags, gaps or outliers.

## Template

```text
Write pytest tests for the edge cases of the function below.

Function (do not modify it): {function or path}
Intended behaviour at the boundaries:
- {e.g. zero signal -> zero output}
- {e.g. NaN marks flagged input; flagged values are excluded}
- {e.g. all input flagged -> NaN output, not zero}
- {e.g. values at the edge of a grid -> no extrapolation}

For each case:
1. state the case and the intended behaviour in the test's docstring;
2. take the expected value from the intended behaviour above or from an
   identity that must hold (e.g. "flagging a channel equals deleting it"),
   never from running the function;
3. use arrays whose axes all have different lengths.

Also list edge cases you considered but did not test, and why.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Each test states the intended behaviour, not just the call. | A test without a stated intention cannot be reviewed. |
| Identities are used where no independent value exists. | "Flagged equals deleted" needs no external truth, only consistency. |
| The list of untested cases is plausible. | It shows what the model understood the boundaries to be. |

## Worked example

```text
Write pytest tests for the edge cases of the function below.

Function (do not modify it): rmpipe.rmsynth.rmsynth_1d
Intended behaviour at the boundaries:
- Q = U = 0 in every channel -> F(phi) = 0 for every phi
- NaN in Q or U marks a flagged channel; the result equals that of deleting
  the channel, including lambda0^2
- every channel flagged -> F is NaN everywhere and lambda0^2 is NaN

(rules 1-3 and the closing request as in the template)
```

The reference tests are in `tests/test_edge_cases.py`.
