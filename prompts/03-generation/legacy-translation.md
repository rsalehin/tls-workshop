# Legacy translation

**Lecture notes:** Section 3.7

## Purpose

Translate code from IDL, Fortran or MATLAB to Python, and verify the translation numerically against the original program. The original is a reference implementation the group already trusts, which makes translation one of the best-verifiable uses of AI tools. The usual traps are index order, numerical precision, integer division and 1-based indexing.

## When to use

- Porting an inherited routine whose results the group relies on.

## Template

```text
Translate the following {IDL | Fortran | MATLAB} routine into Python with
NumPy.

Original:
{paste the routine}

Requirements:
1. Preserve the numerical results. Before translating, list every place where
   the languages differ in a way that could change a result, in particular:
   array index order (row- vs column-major), 0- vs 1-based indexing,
   inclusive vs exclusive loop bounds, default floating-point precision of
   literals and arrays, integer division, and functions with different
   argument order (e.g. two-argument arctangent).
2. For each item, state how the translation handles it.
3. Vectorise loops only where the result is unchanged; mark such lines.
4. Write a test that compares the translation with output saved from the
   original program for a fixed input: {describe the saved output file or
   numbers}.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The list in point 1 covers index order and precision. | These two account for most translation errors. |
| The test compares with output of the original program, not with another Python version. | Two Python versions can share a misunderstanding (Section 3.7). |
| Agreement is within the precision of the original (e.g. single precision if the original used `2.0` rather than `2d` in IDL). | Decide which version is the reference before judging agreement. |

## Worked example

```text
Translate the following IDL routine into Python with NumPy.

Original:
{paste examples/legacy/rmsynth.pro}

Requirements: (as in the template), with the comparison in point 4 made
against rmpipe.rmsynth_1d, because no output of the original IDL run is
available in this example.
```

The reference translation is `examples/legacy/translated.py`, and its test is `tests/test_legacy_translation.py`. The test's docstring explains why comparing two Python implementations is weaker than comparing with the original program.
