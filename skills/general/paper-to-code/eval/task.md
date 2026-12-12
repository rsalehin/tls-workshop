# Acceptance task: paper-to-code

## Task given to the agent

> Using only the excerpt in `skills/general/paper-to-code/eval/excerpt.md`,
> implement a function `rmsf(lambda_sq, phi, weights=None)` that returns the
> complex RMSF as a NumPy array of shape `(nphi,)`. `lambda_sq` has shape
> `(nchan,)` in m^2, `phi` has shape `(nphi,)` in rad m^-2, and `weights`
> has shape `(nchan,)`. Save it as a standalone module `rmsf_candidate.py`
> (NumPy only). Do not modify any existing file.

## Acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| 1 | Uniform lambda^2 spacing and uniform weights: equals the Dirichlet kernel sin(N phi d)/(N sin(phi d)) to 1e-12. | `eval/check.sh` |
| 2 | Non-uniform lambda^2 (1-2 GHz) with random weights: equals a direct evaluation of Eqs. (1)-(3) to 1e-12, real and imaginary parts. | `eval/check.sh` |
| 3 | `weights=None` gives the same result as weights of one. | `eval/check.sh` |
| 4 | Each implementing line cites its equation number. | review |
| 5 | The report contains the convention comparison and a "Missing information" section (which may state that nothing is missing). | review |

## Validation of the check

| Fixture | Expected |
|---|---|
| `fixtures/good_rmsf.py` | accepted |
| `fixtures/bad_kernel_sign.py`: exp(+2i ...) | rejected (criterion 2) |
| `fixtures/bad_no_reference.py`: lambda_0^2 = 0 | rejected (criteria 1, 2) |
| `fixtures/bad_unweighted_reference.py`: lambda_0^2 = plain mean | rejected (criterion 2) |

Run: `bash skills/general/paper-to-code/eval/check.sh path/to/rmsf_candidate.py`
