# Scientific code review

**Lecture notes:** Chapter 8 (synthesis of Chapters 3–7)

## Purpose

Review scientific code for the errors this workshop has shown to be common and silent, in a fixed order. The order starts with the questions whose answers decide whether the code computes the right quantity at all.

## When to use

- Before code is used for a published result.
- As the reviewing session in a two-session workflow: one session writes, an independent one reviews.

## Template

```text
Review the code below as a scientific reviewer. Do not rewrite it; report
findings only.

Code: {code or paths}
Purpose: {what quantity the code computes, for what scientific use}
Conventions: {conventions block}
Tests: {test file(s), or "none"}

Check, in this order, and report each point separately:
1. Physics and conventions: does every formula match the stated conventions
   (signs, angle definitions, reference values, normalisation)?
2. Units: is every physical input given with a unit or documented unit, and
   is every conversion correct?
3. Array shapes: are axis orders consistent, and is every broadcast intended?
4. Missing data: how are NaN, flags and empty inputs handled, and is every
   derived quantity computed from the same valid subset?
5. Numerics: precision of computation, cancellation, overflow, byte order.
6. Tests: does each test have an independent source of truth; which
   plausible errors would the suite not detect?
7. Reproducibility: seeds, pinned versions, recorded commands.

For each finding: severity (wrong result / risk / style), the line, the
evidence, and a test that would demonstrate it.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Findings of severity "wrong result" come with a demonstrating test. | Without a test, a finding cannot be confirmed or dismissed. |
| Point 1 refers to the stated conventions, not to "the usual" ones. | Section 4.8. |
| Point 6 names concrete gaps. | "Tests look fine" is not a finding. |

## Worked example

```text
Review the code below as a scientific reviewer. Do not rewrite it; report
findings only.

Code: examples/buggy/bugs.py, functions rmsynth_bug_nan and
intrinsic_angle_bug (BUG comments removed)
Purpose: RM synthesis of single spectra with flagged channels, and the
intrinsic angle of the peak.
Conventions: (conventions block)
Tests: none

(points 1-7 as in the template)
```

A complete review reports two errors under point 4 and point 1. One flagged channel makes the entire FDF NaN. The intrinsic angle omits the −RM λ²₀ term. Each finding should come with a test: one flagged channel must give the same result as deleting it, and a simulated χ₀ = 0.3 rad must be recovered.
