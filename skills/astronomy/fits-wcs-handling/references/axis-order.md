# Axis order between FITS, WCS and NumPy

## The mapping

A FITS file with NAXIS axes numbers them 1 … NAXIS, with axis 1 varying fastest in the file. astropy's `WCS` keeps this order, 0-based: WCS axis 0 is FITS axis 1. NumPy reverses it, so NumPy axis 0 is FITS axis NAXIS.

| Cube written as | FITS axes 1, 2, 3, 4 | WCS order | NumPy shape |
|---|---|---|---|
| typical 3-D cube | RA, DEC, FREQ | (RA, DEC, FREQ) | (nfreq, ndec, nra) |
| image written by CASA | RA, DEC, STOKES, FREQ | (RA, DEC, STOKES, FREQ) | (nfreq, nstokes, ndec, nra) |
| alternative 4-D cube | RA, DEC, FREQ, STOKES | (RA, DEC, FREQ, STOKES) | (nstokes, nfreq, ndec, nra) |

FITS axis n is NumPy axis `NAXIS - n`.

## Pixel to world

```python
from astropy.wcs import WCS
import numpy as np

wcs = WCS(header)
spec = wcs.spectral                    # 1-D spectral sub-WCS, any position
n_spec = header[f"NAXIS{wcs.wcs.spec + 1}"]
freq = spec.pixel_to_world(np.arange(n_spec))   # 0-based pixel indices
freq_hz = freq.to(u.Hz)                # CUNIT may be MHz or GHz
```

By the FITS standard, the world coordinate of 1-based pixel p on a linear axis is CRVAL + (p − CRPIX) × CDELT. For the 0-based index i = p − 1, this is CRVAL + (i + 1 − CRPIX) × CDELT, in the unit CUNIT. This formula is for *checking* the WCS in tests; the code uses the WCS.

## Header check script

```python
from astropy.io import fits
h = fits.getheader("cube.fits")
for n in range(1, h["NAXIS"] + 1):
    print(n, h.get(f"CTYPE{n}"), h.get(f"CUNIT{n}"), h.get(f"CRPIX{n}"),
          h.get(f"CDELT{n}"), h[f"NAXIS{n}"])
```
