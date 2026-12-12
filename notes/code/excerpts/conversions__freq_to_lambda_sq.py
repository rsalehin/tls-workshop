def freq_to_lambda_sq(freq):
    """Convert observing frequency to wavelength squared.

    Parameters
    ----------
    freq : astropy.units.Quantity, any shape
        Channel frequencies with a frequency unit (Hz, MHz, GHz, ...),
        real-valued and strictly positive. NaN is rejected, because it is
        not a positive frequency.
        A bare float array is rejected on purpose: "1400" could be MHz
        or Hz, and guessing wrong changes lambda^2 by a factor of 10^12.

    Returns
    -------
    astropy.units.Quantity
        Wavelength squared in m^2, same shape as ``freq``.

    Raises
    ------
    TypeError
        If ``freq`` is not an astropy Quantity (no unit), or is complex.
    astropy.units.UnitConversionError
        If the unit of ``freq`` is not a frequency unit (e.g. a length,
        or dimensionless).
    ValueError
        If any element of ``freq`` is zero, negative or NaN.
    """
    # --- Validation: all checks here, before any computation. -----------
    # Refuse unitless input: this turns a silent unit bug into a loud error.
    if not isinstance(freq, u.Quantity):
        raise TypeError(
            "freq must be an astropy Quantity with a frequency unit, "
            f"e.g. freq * u.Hz; got {type(freq).__name__} without a unit"
        )
    # A complex "frequency" would silently give a complex lambda^2.
    if not np.isrealobj(freq.value):
        raise TypeError(f"freq must be real-valued; got dtype {freq.dtype}")
    # Only a frequency unit is accepted (no spectral equivalencies, so a
    # wavelength such as 21 cm is rejected rather than converted).
    if not freq.unit.is_equivalent(u.Hz):
        raise u.UnitConversionError(
            "freq must have a frequency unit (e.g. Hz, MHz, GHz); "
            f"got unit '{freq.unit}' ({freq.unit.physical_type})"
        )
    freq_hz = freq.to(u.Hz)
    # Physical sanity check: zero or negative frequencies have no wavelength.
    # "not > 0" also catches NaN, which "<= 0" would let through.
    bad = ~(freq_hz.value > 0)
    if np.any(bad):
        raise ValueError(
            "freq must be strictly positive (and not NaN); "
            f"{np.count_nonzero(bad)} of {bad.size} value(s) are not, "
            f"e.g. {freq.ravel()[np.argmax(bad.ravel())]}"
        )

    # --- Computation (unchanged). ---------------------------------------
    # lambda = c / nu, so lambda^2 = (c / nu)^2; convert to m^2 explicitly.
    return ((c / freq_hz) ** 2).to(u.m**2)
