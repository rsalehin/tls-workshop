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
