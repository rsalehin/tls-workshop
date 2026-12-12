"""Hand-written spectral axis that handles CRPIX but ignores CUNIT."""

import astropy.units as u
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS


def channel_frequencies(header):
    for n in range(1, header["NAXIS"] + 1):
        if header[f"CTYPE{n}"].startswith("FREQ"):
            i = np.arange(header[f"NAXIS{n}"])
            p = i + 1  # FITS pixels are 1-based
            f = (
                header[f"CRVAL{n}"]
                + (p - header[f"CRPIX{n}"]) * header[f"CDELT{n}"]
            )
            return f * u.Hz  # assumes the header unit is Hz


def write_map(path, data, header):
    """Write a 2-D map with only the cube's celestial WCS."""
    h = WCS(header).celestial.to_header()
    fits.PrimaryHDU(np.asarray(data, np.float32), header=h).writeto(
        path, overwrite=True
    )
