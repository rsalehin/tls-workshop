# Review AI-written tests

**Lecture notes:** Section 5.10 · **Related skill:** `skills/general/ground-truth-testing`

## Purpose

Have tests reviewed for whether they can fail. AI tools write tests quickly, and many are useful. A typical share, however, check nothing: their expected values come from the code under test, they check only shapes and types, or their tolerances accept anything. This review classifies each test by the source of its expected value.

## When to use

- After an AI tool has written or modified tests.
- Before relying on an inherited test suite.

## Template

```text
Review the tests below. Do not rewrite them yet.

Code under test: {function(s) or path}
Tests: {paste the test file}

For each test, report in a table:
1. the source of its expected value: analytical result, simulation with
   known parameters, independent implementation, hand calculation,
   identity/consistency, the code under test itself, or none (shape/type
   check only);
2. whether the tolerance is derived or arbitrary, and if derived, whether
   the derivation is correct;
3. one plausible error in the code under test that this test would NOT
   detect.

Then list the tests that should be removed or rewritten, and why.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every test whose expected value comes from the code under test is flagged. | These tests are tautological. |
| The "would not detect" column is specific. | It reveals the gaps of the suite. |
| Confirm the review with a mutation check (`mutation-check.md`). | A review is an argument; a mutation is evidence. |

## Worked example

```text
Review the tests below. Do not rewrite them yet.

Code under test: rmpipe.rmsynth.peak_rm
Tests: {contents of
skills/general/ground-truth-testing/eval/fixtures/bad_tautological_tests.py}

(table and list as in the template)
```

A correct review classifies both tests in the fixture as checking nothing: one takes its expected value from `peak_rm` itself, the other checks only types. The mutation check in `skills/general/ground-truth-testing/eval/` confirms this: the fixture detects neither mutant.
