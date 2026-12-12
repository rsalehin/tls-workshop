"""WCS-based, but assumes the spectral axis is FITS axis 3."""

import astropy.units as u
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS


def channel_frequencies(header):
    wcs = WCS(header).sub([3])  # assumes the spectral axis is FITS axis 3
    n = header["NAXIS3"]
    freq = wcs.pixel_to_world_values(np.arange(n))  # SI values (Hz)
    return np.asarray(freq) * u.Hz


def write_map(path, data, header):
    """Write a 2-D map with only the cube's celestial WCS."""
    h = WCS(header).celestial.to_header()
    fits.PrimaryHDU(np.asarray(data, np.float32), header=h).writeto(
        path, overwrite=True
    )
