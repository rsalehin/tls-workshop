# Property-based tests

**Lecture notes:** Section 5.7

## Purpose

State properties that must hold for every input in a range, and let the `hypothesis` library search for counterexamples. A property-based test replaces a handful of hand-picked inputs by hundreds of generated ones. When it fails, it reports the simplest failing input it can find.

## When to use

- When a function has a physical or mathematical property that holds over a whole parameter range (recovery of a parameter, linearity, symmetry, invariance).

## Template

```text
Write property-based tests with the hypothesis library for the function
below.

Function (do not modify it): {function or path}

Properties that must hold:
1. {property}, for {parameter} in [{min}, {max}] (state why the range is
   valid, e.g. "well inside the unambiguous range")
2. {property}
...

Requirements:
- Use hypothesis strategies with explicit bounds; exclude NaN and infinity
  unless the property covers them.
- Derive every tolerance from the expected numerical error and state it in a
  comment.
- Set max_examples explicitly and deadline=None for numerical code.
- Explain any input you exclude with assume() or filtering.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The ranges are justified physically, not chosen so that the test passes. | A range narrowed to avoid failures hides the function's limits. |
| Tolerances are derived. | Generated inputs reach corners where loose tolerances hide errors. |
| Exclusions (`assume`, filters) are explained and few. | Heavy filtering tests a different function than intended. |
| Introduce a deliberate error and confirm that hypothesis finds and shrinks a counterexample. | Shows that the property has discriminating power. |

## Worked example

```text
Write property-based tests with the hypothesis library for the function
below.

Function (do not modify it): rmpipe.rmsynth.rmsynth_1d followed by
rmpipe.rmsynth.peak_rm

Properties that must hold:
1. For a noise-free Faraday-thin source with RM in [-500, 500] rad m^-2,
   chi0 in [-pi/2, pi/2] and p0 in [0.01, 100], the recovered RM is within
   0.1 rad m^-2 of the input and the peak amplitude within 0.1 % of p0
   (for 300 channels across 1-2 GHz, |RM| <= 500 is far inside
   phi_max ~ 2900 rad m^-2).
2. RM synthesis is linear: scaling Q and U by s scales F by s, for s in
   [1e-3, 1e3].

(requirements as in the template)
```

The reference tests are in `tests/test_properties.py`.
