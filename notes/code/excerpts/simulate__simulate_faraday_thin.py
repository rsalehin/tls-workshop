def simulate_faraday_thin(
    freq, p0, chi0, rm, sigma=0.0, rng=None, channel_width=None, n_sub=64
):
    """Stokes Q and U of a single Faraday-thin source.

    Model (conventions of AGENTS.md): P = Q + iU = p0 exp[2i (chi0 + rm
    lambda^2)], evaluated at each channel frequency or averaged over it.

    Parameters
    ----------
    freq : Quantity, shape (nchan,)
        Channel centre frequencies.
    p0 : float
        Polarised intensity (e.g. Jy/beam).
    chi0 : float
        Intrinsic polarisation angle, radians.
    rm : float
        Faraday depth, rad m^-2.
    sigma : float
        Standard deviation of Gaussian noise added independently to Q and
        U in every channel; same unit as p0.
    rng : numpy.random.Generator, optional
        Seeded generator for the noise; required when ``sigma > 0``.
    channel_width : Quantity, scalar or shape (nchan,), optional
        If given, each channel averages the signal over a rectangular
        band of this width centred on its frequency, which produces
        bandwidth depolarisation. If None, every channel is evaluated at
        its centre frequency only (no bandwidth depolarisation).
    n_sub : int
        Number of sub-frequencies per channel for the average (midpoint
        rule; the error falls as 1 / n_sub**2).

    Returns
    -------
    q, u_ : ndarray of float, shape (nchan,)
        Stokes Q and U, in the unit of p0.
    """
    if channel_width is None:
        l2 = freq_to_lambda_sq(freq).to_value(u.m**2)  # (nchan,)
        # The model itself: the angle rotates linearly in lambda^2.
        p = p0 * np.exp(2j * (chi0 + rm * l2))
    else:
        nu = freq.to_value(u.Hz)  # (nchan,)
        dnu = np.broadcast_to(channel_width.to_value(u.Hz), nu.shape)
        # Midpoints of n_sub equal sub-bands across each channel.
        frac = (np.arange(n_sub) + 0.5) / n_sub - 0.5  # (n_sub,)
        sub = nu[:, None] + frac[None, :] * dnu[:, None]  # (nchan, n_sub)
        l2 = freq_to_lambda_sq(sub * u.Hz).to_value(u.m**2)
        # Average the complex polarisation over each channel.
        p = p0 * np.exp(2j * (chi0 + rm * l2)).mean(axis=1)
    q, u_ = p.real.copy(), p.imag.copy()
    if sigma > 0:
        # Noise must come from a generator the caller seeded: an unseeded
        # fallback would make the result impossible to reproduce.
        if rng is None:
            raise ValueError("sigma > 0 needs rng=np.random.default_rng(seed)")
        q += rng.normal(0.0, sigma, q.shape)
        u_ += rng.normal(0.0, sigma, u_.shape)
    return q, u_
