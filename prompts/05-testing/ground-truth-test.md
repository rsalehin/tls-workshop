# Ground-truth test

**Lecture notes:** Section 5.4 · **Related skill:** `skills/general/ground-truth-testing`

## Purpose

Obtain tests that compare a function's output with values known *independently* of that function: an analytical result, a simulation with known input parameters, an independent implementation, or a hand calculation. A test whose expected value comes from the code under test checks nothing. AI tools produce such tests when the source of the expected value is left open.

## When to use

- After generating or changing a function that computes a physical quantity.
- Before refactoring, so that the refactored version can be checked against known values (Section 6.1).
- When reviewing tests that someone else, or an AI tool, has written (see also `review-ai-written-tests.md`).

## Template

Replace every `{placeholder}`. Remove lines that do not apply.

```text
Write pytest tests for the function below. The tests must compare its output
with values that are known independently of the function.

Function under test (do not modify it):
{paste the function, or give its path in the repository}

What the function computes, in physical terms:
{one or two sentences, with units}

Conventions the function must follow:
{signs, angle definitions, reference values, units, array axis order}

Source of the expected values:
{choose and describe one or more:
 - an analytical result: {formula}
 - a simulation from the physical model: {model}, with parameters {values}
 - an independent implementation: {library or code}
 - a hand calculation: {inputs and result}}

Requirements:
1. Never obtain an expected value by calling the function under test or by
   copying its formula into the test.
2. State, in a comment in each test, where its expected value comes from.
3. Derive every tolerance from the expected numerical or statistical error and
   show the derivation in a comment. Do not choose a tolerance to make a test pass.
4. Include cases that distinguish signs and directions, e.g. {a positive and a
   negative value}, so that a convention error makes a test fail.
5. Use arrays whose axes all have different lengths.
6. Use a seeded numpy.random.Generator for every random input.

Before writing the tests, list the assumptions you are making. After the tests,
name two plausible errors in the function that these tests would detect, and
one plausible error they would not detect.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| No expected value is computed by the function under test, or by a copy of its formula. | Such a test passes for any implementation. |
| Each test names the source of its expected value. | You can judge whether the source is truly independent. |
| Tolerances are derived, not round numbers chosen to pass. | A tolerance that is too loose accepts wrong results; one that is too tight fails at random. |
| At least one case is asymmetric (a sign, a direction, a quadrant). | Convention errors are invisible to symmetric cases. |
| Run a mutation check (`mutation-check.md`): introduce a plausible error and confirm that a test fails. | A green test suite proves nothing until it has been seen to fail. |
| The model's list of errors the tests would *not* detect. | Tells you what still needs another test. |

## Worked example

Applied to `peak_rm` in `rmpipe/rmsynth.py`:

```text
Write pytest tests for the function below. The tests must compare its output
with values that are known independently of the function.

Function under test (do not modify it):
rmpipe/rmsynth.py, function peak_rm(phi, fdf)

What the function computes, in physical terms:
The Faraday depth (rad m^-2) and amplitude of the maximum of |F(phi)|, with
sub-grid accuracy from a parabola through the peak sample and its neighbours.
It works along axis 0, so fdf may have shape (nphi,) or (nphi, ny, nx).

Conventions the function must follow:
phi in rad m^-2 on a uniform grid; peaks on the first or last grid sample are
returned without interpolation; an all-NaN column returns NaN.

Source of the expected values:
- a simulation from the physical model: a Faraday-thin source
  P = p0 exp[2i (chi0 + phi0 lambda^2)], generated with
  rmpipe.simulate.simulate_faraday_thin and transformed with
  rmpipe.rmsynth.rmsynth_1d, for phi0 = +123.4 and -80.0 rad m^-2,
  300 channels between 1 and 2 GHz, no noise
- a hand calculation: |F| sampled from an exact parabola
  a(phi) = 1 - (phi - 2.3)^2 / 100 on the grid 0, 1, ..., 9, whose vertex
  lies at phi = 2.3 with height 1

Requirements:
(as in the template; asymmetric cases: phi0 = +123.4 and -80.0)
```

For an exact parabola, three-point parabolic interpolation is exact, so the hand-calculation test can use a tolerance of about 1e-12, the floating-point rounding level. For the simulated source, the residual interpolation error measured for this set-up is below 1 × 10⁻⁴ rad m⁻² on a 1 rad m⁻² grid. The bound of 0.05 rad m⁻² used in `tests/test_ground_truth.py` leaves a wide margin, and is still small enough to detect the removal of the interpolation, which would cause errors of up to 0.5 rad m⁻².
