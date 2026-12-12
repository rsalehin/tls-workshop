# Pseudocode to code

**Lecture notes:** Section 3.5

## Purpose

Translate pseudocode faithfully, and make every deviation from it visible. Models tend to "improve" pseudocode silently: they vectorise loops, reorder operations, or add handling the pseudocode did not contain. Some of these changes are welcome, but every one must be stated.

## When to use

- Implementing an algorithm written as pseudocode in a paper, a thesis or a design document.
- Porting a hand-written algorithm sketch into a package.

## Template

```text
Translate the pseudocode below into {language} as literally as possible.

Pseudocode:
{pseudocode}

Rules:
- Keep the structure: one block of code per block of pseudocode, in the same
  order.
- If you change anything (vectorise a loop, reorder operations, add input
  handling, change a data type), mark the line with the comment
  "# DEVIATION: <reason>", and list all deviations after the code.
- Do not add functionality that is not in the pseudocode.

Data: {names, shapes and units of the inputs and outputs}
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The list of deviations is complete (compare the structure block by block). | Unlisted changes are the risk this template addresses. |
| Each deviation preserves the result (test old and new form on the same input). | Vectorisation and reordering change numerics and axis order. |
| No unrequested functionality was added. | Extra handling, such as silent NaN removal, changes behaviour. |

## Worked example

```text
Translate the pseudocode below into Python (NumPy) as literally as possible.

Pseudocode:
  l0 <- mean(lambda_sq)
  for each phi_k in phi:
      F[k] <- 0
      for each channel j:
          F[k] <- F[k] + (q[j] + i u[j]) * exp(-2 i phi_k (lambda_sq[j] - l0))
      F[k] <- F[k] / nchan

Rules: (as in the template)

Data: q, u, lambda_sq: float arrays of shape (nchan,), Jy/beam and m^2;
phi: shape (nphi,), rad m^-2; F: complex, shape (nphi,).
```

A literal translation is `examples/profiling/loop_version.py`, in its per-pixel form. A response that vectorises the loops must mark that as a deviation. Run `examples/profiling/benchmark.py` to check that the two forms agree to rounding precision.
