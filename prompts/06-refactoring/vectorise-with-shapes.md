# Vectorise with shapes

**Lecture notes:** Section 6.3

## Purpose

Replace explicit Python loops by array operations, with the shape of every intermediate array written in a comment. Vectorisation commonly speeds up numerical Python by two or three orders of magnitude. The shape comments make the broadcasting decisions reviewable, which is where vectorised code goes wrong (Section 4.4).

## When to use

- After profiling has shown that a loop dominates the run time (Section 6.2).
- Only when a regression or ground-truth test exists for the function.

## Template

```text
Vectorise the function below with NumPy. The results must not change beyond
floating-point rounding.

Function (current, loop-based):
{function}

Array shapes of the inputs: {name: shape, ...}

Requirements:
- After every line that creates or reshapes an array, add a comment with its
  shape, using the axis names above, e.g. # (nphi, nchan).
- State the memory footprint of the largest intermediate array for
  {realistic sizes}, and say whether it fits in {memory limit}.
- Keep the function signature unchanged.
- Provide a short script that runs the old and the new version on the same
  random input (fixed seed) and prints the maximum absolute difference and
  both run times.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every shape comment matches the actual shape (print them once). | Wrong comments are worse than none. |
| The maximum difference is at rounding level (about 1e-15 relative). | Larger differences indicate a changed computation, not rounding. |
| The memory estimate is realistic. | Vectorisation trades loops for memory (Section 6.4). |
| The existing tests pass unchanged. | The refactoring must not change behaviour. |

## Worked example

```text
Vectorise the function below with NumPy. The results must not change beyond
floating-point rounding.

Function (current, loop-based):
{rmsynth_cube_loops from examples/profiling/loop_version.py}

Array shapes of the inputs: q_cube, u_cube: (nchan, ny, nx);
lambda_sq: (nchan,); phi: (nphi,)

Requirements: (as in the template), with realistic sizes nchan = 512,
ny = nx = 2048, nphi = 2001, and a memory limit of 32 GB.
```

The reference result is `rmsynth_cube` in `rmpipe/rmsynth.py`. The comparison script is `examples/profiling/benchmark.py`, which reports a difference of about 5e-16 and a speed-up of several hundred. The memory estimate shows that a full cube does not fit: the full FDF would need about 134 GB. This is the motivation for `block-processing.md`.
