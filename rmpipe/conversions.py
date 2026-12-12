"""Unit-safe conversions used throughout the pipeline."""

import numpy as np
import astropy.units as u
from astropy.constants import c


def freq_to_lambda_sq(freq):
    """Convert observing frequency to wavelength squared.

    Parameters
    ----------
    freq : astropy.units.Quantity
        Channel frequencies with a frequency unit (Hz, MHz, GHz, ...).
        A bare float array is rejected on purpose: "1400" could be MHz
        or Hz, and guessing wrong changes lambda^2 by a factor of 10^12.

    Returns
    -------
    astropy.units.Quantity
        Wavelength squared in m^2, same shape as ``freq``.
    """
    # Refuse unitless input: this turns a silent unit bug into a loud error.
    if not isinstance(freq, u.Quantity):
        raise TypeError("freq must be an astropy Quantity, e.g. freq * u.Hz")
    # .to(u.Hz) raises UnitConversionError if someone passes e.g. metres.
    freq_hz = freq.to(u.Hz)
    # Physical sanity check: zero or negative frequencies have no wavelength.
    if np.any(freq_hz.value <= 0):
        raise ValueError("frequencies must be strictly positive")
    # lambda = c / nu, so lambda^2 = (c / nu)^2; convert to m^2 explicitly.
    return ((c / freq_hz) ** 2).to(u.m**2)


def polarization_angle(q, u_):
    """Polarisation angle chi = 0.5 * arctan2(U, Q), in radians.

    Uses the two-argument arctan so that all four quadrants of the
    (Q, U) plane are handled; the result lies in (-pi/2, pi/2].
    The sign and zero-point follow the IAU convention only if the
    input Q and U follow it (angle measured from north through east).
    """
    # arctan(U/Q) would lose the quadrant and divide by zero when Q = 0.
    return 0.5 * np.arctan2(u_, q)
