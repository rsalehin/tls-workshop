# Scientific function specification

**Lecture notes:** Sections 2.2–2.8 · **Related skill:** `skills/radio-astronomy/rm-synthesis` (for the worked example)

## Purpose

Specify a function completely before asking an AI tool to write it. A prompt that leaves a decision open is completed with the most common choice in the model's training data. In scientific code, the open decisions are the ones that matter: conventions, units, array shapes and the treatment of missing data.

## When to use

- Whenever a new function computes a physical quantity.
- When a first, vague request produced code that runs but makes choices you did not intend.

## Template

```text
Context: {what the code is for, the method, and the reference (paper,
equation number or documentation) it follows}

Conventions (must be followed exactly):
- {sign conventions}
- {angle or coordinate definitions}
- {reference values, normalisations}

Inputs:
- {name}: {type}, shape {shape}, unit {unit}; {meaning of special values,
  e.g. NaN marks flagged data}
- ...

Outputs:
- {name}: {type}, shape {shape}, unit {unit}

Constraints:
- {allowed libraries; performance requirements, e.g. no Python loops over
  the largest axis}
- {behaviour for edge cases: empty input, all values flagged, ...}
- {documentation required: docstring style, units and shapes stated}

Before writing code: list every assumption you are making, and propose
{two} tests whose expected values do not come from this function.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The listed assumptions agree with your intent; none contradicts a convention. | Misunderstandings are cheapest to correct here, before any code exists. |
| Every convention in the prompt appears in the code exactly as stated (read the relevant lines). | Models sometimes revert to the more common convention despite the prompt. |
| Units and shapes are stated in the docstring. | They make the function reviewable and testable. |
| Edge cases behave as specified (run them). | Unspecified behaviour is usually the most common behaviour, not the correct one. |
| The proposed tests take expected values from outside the function. | Otherwise they are tautological (Section 5.10). |

## Worked example

The specification used in the workshop for one-dimensional RM synthesis. Its reference implementation is `rmpipe/rmsynth.py`, function `rmsynth_1d`.

```text
Context: I am implementing RM synthesis (Brentjens & de Bruyn 2005, A&A 441,
1217) for radio polarisation data in a Python package called rmpipe.

Conventions (must be followed exactly):
- Complex polarisation P = Q + iU; polarisation angle chi = 0.5*arctan2(U, Q).
- A Faraday-thin source is P = p0 * exp(2i (chi0 + phi * lambda^2)).
- FDF: F(phi) = K * sum_j w_j P_j exp(-2i phi (lambda^2_j - lambda0^2)),
  K = 1/sum_j w_j, lambda0^2 = weighted mean of lambda^2.

Inputs:
- q, u: float arrays, shape (nchan,), Jy/beam; NaN marks flagged channels.
- lambda_sq: shape (nchan,), in m^2 (may be an astropy Quantity).
- phi: shape (nphi,), rad m^-2, uniform grid.
- weights: optional, shape (nchan,), default uniform.

Outputs:
- complex FDF of shape (nphi,), and lambda0^2 (float, m^2).

Constraints:
- NumPy only; no Python loops over phi or channels (use a matrix product).
- Flagged channels are excluded from the sums AND from lambda0^2.
- If every channel is flagged, return NaN, not zero.
- NumPy-style docstring with units and shapes.

Before writing code: list every assumption you are making, and propose two
tests whose expected values do not come from this function.
```

A good answer excludes flagged channels before computing λ²₀. It builds an `(nphi, nchan)` kernel and returns NaN for a fully flagged spectrum. Its proposed tests recover a simulated rotation measure and compare the RMSF with an analytical result.
