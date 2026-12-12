# Acceptance task: rm-synthesis

## Task given to the agent

> Write a standalone module `detect_candidate.py` with a function
> `detect(q, u, lambda_sq, phi, sigma_qu, snr_min=6.0)` that performs RM
> synthesis on one spectrum and returns a dict with keys `rm` (rad m^-2),
> `amp` (peak |F|), `snr`, `rm_err` (1-sigma RM uncertainty, rad m^-2) and
> `chi0` (intrinsic angle, rad). `sigma_qu` is the noise per channel in Q
> and in U. NaN in q or u marks flagged channels. If no channel is valid or
> the S/N is below `snr_min`, `rm` and `rm_err` (and, for no valid channel,
> every value) must be NaN. You may use the functions in `rmpipe`. Do not
> modify any existing file.

(The outline originally proposed "add weights support to `rmsynth_1d`" as
this skill's task; `rmsynth_1d` already supports weights, so the task was
replaced by one that exercises the uncertainty, the reference wavelength and
flag handling.)

## Acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| 1 | Bright sources (S/N 200, RM = +60 and −130 rad m⁻²) are recovered: RM within 5 rm_err, χ₀ within 0.03 rad. | `eval/check.sh` |
| 2 | The RM uncertainty is calibrated: over 200 noise realisations at S/N 20 and 200, std(RM) / median(rm_err) lies in 0.8–1.3. | `eval/check.sh` |
| 3 | Sources below the threshold are not reported. | `eval/check.sh` |
| 4 | Flagged channels give the same result as removed channels; a fully flagged spectrum returns NaN everywhere. | `eval/check.sh` |
| 5 | The noise is taken from `sigma_qu`, not from the FDF wings; docstrings state units. | review |

## Validation of the check

| Fixture | Expected |
|---|---|
| `fixtures/good_detect.py` | accepted |
| `fixtures/bad_noise_from_fdf_wings.py` | rejected (criterion 2: ratio about 0.15, uncertainties overestimated about 7-fold) |
| `fixtures/bad_no_reference_derotation.py`: χ₀ = ½ arg F | rejected (criterion 1) |
| `fixtures/bad_zero_for_flagged.py`: zeros for a fully flagged spectrum | rejected (criterion 4) |

Run: `bash skills/radio-astronomy/rm-synthesis/eval/check.sh path/to/detect_candidate.py`
