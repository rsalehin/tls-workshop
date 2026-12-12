# Acceptance task: units-safe-astropy

## Task given to the agent

> Port `channel_lambda_sq` in `skills/astronomy/units-safe-astropy/eval/legacy_unitless.py`
> to astropy Quantities. The new function `channel_lambda_sq(freq, width)`
> takes Quantities with frequency units and returns two Quantities in m^2.
> Save it as a standalone module `units_candidate.py`. Do not modify any
> existing file.

## Acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| 1 | For input in MHz, GHz and kHz, results equal the legacy function (given Hz) to 1e-12 relative. | `eval/check.sh` |
| 2 | Both outputs are Quantities in m^2. | `eval/check.sh` |
| 3 | Plain numbers raise `TypeError`. | `eval/check.sh` |
| 4 | A length raises `UnitConversionError`. | `eval/check.sh` |
| 5 | Zero or negative frequencies, and negative widths, raise `ValueError` (as the skill specifies; a zero width is allowed). | `eval/check.sh` |
| 6 | The docstring states units; the constant c comes from `astropy.constants`. | review |

## Validation of the check

| Fixture | Expected |
|---|---|
| `fixtures/good_units.py` | accepted |
| `fixtures/bad_assumes_mhz.py`: plain numbers accepted and taken as MHz | rejected (criterion 3) |
| `fixtures/bad_value_without_conversion.py`: uses `.value` without `.to(u.Hz)` | rejected (criteria 1, 4) |
| `fixtures/bad_returns_float.py`: returns plain numbers | rejected (criteria 1, 2) |

Run: `bash skills/astronomy/units-safe-astropy/eval/check.sh path/to/units_candidate.py`
