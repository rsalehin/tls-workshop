# Acceptance task: fits-wcs-handling

## Task given to the agent

> Write a standalone module `fits_candidate.py` with two functions:
> 1. `channel_frequencies(header)`: the frequency of every channel of the
>    cube described by the FITS header, as an astropy Quantity in Hz, in
>    channel order. The spectral axis may be any FITS axis, and the header
>    may contain a STOKES axis.
> 2. `write_map(path, data, header)`: write a 2-D map of shape (ny, nx),
>    derived from that cube, to a FITS file whose header carries the cube's
>    celestial coordinates and no spectral or Stokes axis.
> Do not modify any existing file.

## Acceptance criteria

| # | Criterion | How it is checked |
|---|---|---|
| 1 | Frequencies are correct for a header with CRPIX ≠ 1 and CUNIT = MHz. | `eval/check.sh` |
| 2 | Frequencies are correct when FREQ is FITS axis 4 behind a STOKES axis (CASA order). | `eval/check.sh` |
| 3 | The written map has NAXIS = 2, no spectral keywords, and the same sky coordinates as the cube for a test pixel. | `eval/check.sh` |
| 4 | No hand-written CRVAL/CDELT/CRPIX arithmetic in the code. | review |

The expected frequencies are computed in the test from the FITS standard, CRVAL + (i + 1 − CRPIX) × CDELT in the unit CUNIT, not from astropy.

## Validation of the check

| Fixture | Expected |
|---|---|
| `fixtures/good_fits.py` | accepted |
| `fixtures/bad_ignores_crpix.py`: CRVAL + i × CDELT | rejected (criteria 1, 2) |
| `fixtures/bad_assumes_hz.py`: ignores CUNIT | rejected (criterion 1) |
| `fixtures/bad_assumes_axis3.py`: always uses FITS axis 3 | rejected (criterion 2) |

Run: `bash skills/astronomy/fits-wcs-handling/eval/check.sh path/to/fits_candidate.py`
