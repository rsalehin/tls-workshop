# Decompose a task

**Lecture notes:** Section 2.6

## Purpose

Split a scientific task into steps that can each be generated and verified separately. A request for a complete pipeline in one prompt produces a large amount of code with many decisions, none of which can be checked in isolation. A sequence of small, verified steps produces the same code with every decision visible.

## When to use

- When a task would produce more than about fifty lines of code.
- When a pipeline has intermediate quantities that can be checked: a conversion, a transform, a peak search.

## Template

```text
I want to build {overall goal}. Do not write any code yet.

Break the task into steps such that:
- each step is a single function with defined inputs and outputs (names,
  shapes, units);
- each step can be tested on its own, with an expected value that does not
  come from the code (analytical, simulated or independently computed);
- the steps are ordered so that every step depends only on steps already
  verified.

For each step give: the function signature, a one-sentence description, the
test that would verify it, and the source of the test's expected value.

Conventions: {paste the conventions block}
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Each step has one responsibility and a testable output. | Steps that mix conversion, transform and peak search cannot be verified separately. |
| Each proposed test names an independent source of truth. | The decomposition is only as useful as its checks. |
| The order respects dependencies. | A step tested on top of an unverified step inherits its errors. |
| Interfaces (shapes, units) match between consecutive steps. | Mismatched interfaces are a common source of broadcasting and unit errors. |

## Worked example

```text
I want to build a pipeline that reads Stokes Q and U FITS cubes, performs RM
synthesis in every pixel, and writes maps of the peak Faraday depth, the peak
polarised intensity and the intrinsic polarisation angle. Do not write any
code yet.

Break the task into steps such that:
- each step is a single function with defined inputs and outputs (names,
  shapes, units);
- each step can be tested on its own, with an expected value that does not
  come from the code (analytical, simulated or independently computed);
- the steps are ordered so that every step depends only on steps already
  verified.

For each step give: the function signature, a one-sentence description, the
test that would verify it, and the source of the test's expected value.

Conventions: (conventions block from conventions-block.md)
```

The decomposition used in this repository has these steps, each with its own tests:

| Step | Function | Verified by |
|---|---|---|
| 1 | `freq_to_lambda_sq` | hand calculation at 1 GHz |
| 2 | `simulate_faraday_thin` | zero-width limit and zero-Faraday-depth limit |
| 3 | `rmsynth_1d` | Dirichlet kernel for the RMSF |
| 4 | `peak_rm` | exact parabola |
| 5 | `intrinsic_angle` | simulated χ₀ |
| 6 | `rmsynth_cube` | agreement with step 3 per pixel |
| 7 | FITS input/output | frequencies and WCS from a written header |
| 8 | `pipeline.main` | maps against simulated truth |
