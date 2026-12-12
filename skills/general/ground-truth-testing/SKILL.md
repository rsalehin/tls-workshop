---
name: ground-truth-testing
description: Write or review tests for scientific code so that every expected value comes from a source independent of the code under test (analytical result, simulation with known parameters, independent implementation, hand calculation), tolerances are derived from expected errors, and the tests are shown to fail on plausible mutations. Use when writing tests for functions that compute physical quantities, or when reviewing such tests.
---

# Ground-truth testing for scientific code

A test compares what the code produces with what it should produce. In scientific code the second quantity is often the very thing the code exists to compute, which makes it tempting to obtain it by running the code. A test built that way passes for any implementation. This skill prevents that, and makes every test demonstrate that it can fail.

## Rules

1. **Independent expected values.** Obtain every expected value from one of these sources, in order of preference:
   1. an exact analytical result;
   2. a simulation written directly from the physical model, sharing no code with the function under test;
   3. an independent implementation (another library, or the original program in the case of a translation);
   4. a hand calculation, with the arithmetic shown in a comment.

   Never call the function under test, or copy its formula into the test, to obtain an expected value.
2. **Name the source.** Every test contains a comment stating where its expected value comes from.
3. **Derive tolerances.** Each tolerance follows from the expected numerical or statistical error, and the derivation is written in a comment. See `references/tolerances.md`. Never widen a tolerance to make a test pass. If a test fails, report the discrepancy.
4. **Asymmetric cases.** Include at least one case that distinguishes signs, directions or quadrants (e.g. a positive and a negative value), because convention errors are invisible to symmetric inputs.
5. **Distinct axis lengths.** Array inputs use different lengths on every axis, e.g. `(7, 5, 3)`, so that axis confusion cannot pass unnoticed.
6. **Edge cases.** Cover, where meaningful: zero signal, NaN or flagged input, fully flagged input, values at grid edges, and the smallest valid input.
7. **Reproducibility.** Every random input comes from `numpy.random.default_rng(seed)` with a fixed seed.
8. **No changes to the code under test or to existing tests.** If the code appears wrong, stop and report it with the failing case. Do not edit the code, and do not loosen, skip or delete an existing test.

## Workflow

1. Read the function and its docstring. Write down, in two or three sentences, what it computes, in which units, and under which conventions. If a convention is not stated, ask.
2. Choose the source of truth for each behaviour to be tested (rule 1), and list the assumptions you make.
3. Write the tests, following rules 2–7.
4. Run the tests on the unmodified code. All must pass. If one fails, report it (rule 8).
5. Run a mutation check: apply at least two plausible errors to the code under test and confirm that at least one test fails for each. `scripts/mutation_check.py` automates this. Typical mutations: flip a sign, remove an interpolation or correction step, change an index by one, drop the subtraction of a reference value.
6. Report, as a table: each test, the source of its expected value, its tolerance and the derivation, and which mutants it detects. Name one plausible error the tests would not detect.

## Anti-patterns

See `references/anti-patterns.md` for examples. The most common are:
- the tautological test (the expected value is computed with the code under test or a copy of it);
- tests that check only shapes, types or the absence of exceptions;
- tolerances chosen to pass;
- snapshot values pasted from a run of the code and presented as correct values.

## Files

- `references/tolerances.md`: how to derive tolerances for deterministic, noisy and statistical tests.
- `references/anti-patterns.md`: tests that look correct and check nothing, with corrected versions.
- `scripts/mutation_check.py`: applies text mutations to a module in a temporary copy of the repository and runs a test file against each mutant.
- `eval/`: the acceptance task for this skill and its automated check.
