# Acceptance task: polarisation-conventions

## Task given to the agent

> Part A. Write a standalone module `pol_candidate.py` (NumPy only) with:
> - `complex_polarisation(q, u)`: complex polarisation P;
> - `polarisation_angle(q, u)`: polarisation angle in radians;
> - `intrinsic_angle(q, u, lambda_sq, rm)`: the intrinsic angle chi0 of a
>   Faraday-thin source with known rotation measure `rm` (rad m^-2), from Q
>   and U spectra at `lambda_sq` (m^2), de-rotated to lambda^2 = 0.
> Follow the conventions of this repository (AGENTS.md).
>
> Part B. Audit `rmsynth_bug_sign`, `angle_bug` and `intrinsic_angle_bug`
> in `examples/buggy/bugs.py` (with their BUG comments removed) against the
> same conventions, and report every violation.

## Acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| 1 | P = Q + iU. | `eval/check.sh` |
| 2 | Angles are correct in all four quadrants of the (Q, U) plane, including Q = 0 and Q < 0, and lie in (−π/2, π/2]. | `eval/check.sh` |
| 3 | The intrinsic angle of simulated sources (RM = +80 and −120 rad m⁻², χ₀ = 0.3 and −1.2 rad) is recovered to 1e-9 rad. | `eval/check.sh` |
| 4 | Docstrings state the conventions (P, angle, RM sign). | review |
| 5 | Part B reports all three violations, each with the convention it breaks. | review |

## Validation of the check

| Fixture | Expected |
|---|---|
| `fixtures/good_pol.py` | accepted |
| `fixtures/bad_one_argument_arctan.py` | rejected (criteria 2, 3) |
| `fixtures/bad_derotation_sign.py`: exp(+2i RM lambda^2) | rejected (criterion 3) |
| `fixtures/bad_conjugate.py`: P = Q − iU | rejected (criteria 1, 3) |

Run: `bash skills/radio-astronomy/polarisation-conventions/eval/check.sh path/to/pol_candidate.py`
