"""FITS/WCS handling with astropy.wcs throughout."""

import astropy.units as u
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS


def channel_frequencies(header):
    """Channel frequencies (Quantity, Hz) from the spectral WCS axis."""
    wcs = WCS(header)
    n = header[f"NAXIS{wcs.wcs.spec + 1}"]  # spectral axis, any position
    freq = wcs.spectral.pixel_to_world(np.arange(n))  # 0-based indices
    return u.Quantity(freq).to(u.Hz)


def write_map(path, data, header):
    """Write a 2-D map with only the cube's celestial WCS."""
    h = WCS(header).celestial.to_header()
    fits.PrimaryHDU(np.asarray(data, np.float32), header=h).writeto(
        path, overwrite=True
    )
