"""Hand-written spectral axis that ignores CRPIX (still uses the unit)."""

import astropy.units as u
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS


def channel_frequencies(header):
    for n in range(1, header["NAXIS"] + 1):
        if header[f"CTYPE{n}"].startswith("FREQ"):
            unit = u.Unit(header.get(f"CUNIT{n}", "Hz"))
            i = np.arange(header[f"NAXIS{n}"])
            f = header[f"CRVAL{n}"] + i * header[f"CDELT{n}"]  # no CRPIX
            return (f * unit).to(u.Hz)


def write_map(path, data, header):
    h = WCS(header).celestial.to_header()
    fits.PrimaryHDU(np.asarray(data, np.float32), header=h).writeto(
        path, overwrite=True
    )
