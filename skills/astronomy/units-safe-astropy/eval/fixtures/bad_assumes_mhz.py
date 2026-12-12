"""Unit-safe port of channel_lambda_sq."""

import astropy.units as u
import numpy as np
from astropy.constants import c


def channel_lambda_sq(freq, width):
    """Lambda^2 at channel centres and the lambda^2 width of each channel.

    freq, width : Quantity with frequency units, same shape.
    Returns (lambda_sq, delta_lambda_sq) as Quantities in m^2.
    """
    if not isinstance(freq, u.Quantity):
        freq = freq * u.MHz  # assumes MHz for plain numbers
    if not isinstance(width, u.Quantity):
        width = width * u.MHz
    nu = freq.to_value(u.Hz)  # UnitConversionError for non-frequencies
    dnu = width.to_value(u.Hz)
    if np.any(nu <= 0) or np.any(dnu <= 0):
        raise ValueError("freq and width must be strictly positive")
    cc = c.to_value(u.m / u.s)
    lam2 = (cc / nu) ** 2
    lo = (cc / (nu + dnu / 2)) ** 2
    hi = (cc / (nu - dnu / 2)) ** 2
    return lam2 * u.m**2, (hi - lo) * u.m**2
