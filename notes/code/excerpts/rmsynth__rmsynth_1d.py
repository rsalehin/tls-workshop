def rmsynth_1d(q, u_, lambda_sq, phi, weights=None):
    """RM synthesis for one line of sight.

    Parameters
    ----------
    q, u_ : array, shape (nchan,)
        Stokes Q and U per channel. NaN marks flagged channels.
    lambda_sq : array or Quantity, shape (nchan,)
        Wavelength squared per channel (m^2).
    phi : array, shape (nphi,)
        Faraday depths at which to evaluate the FDF (rad m^-2).
    weights : array, shape (nchan,), optional
        Channel weights, typically 1/sigma^2. Defaults to uniform.

    Returns
    -------
    fdf : complex array, shape (nphi,)
    lambda0_sq : float
        Reference lambda^2 (weighted mean over valid channels).
    """
    q = np.asarray(q, dtype=np.float64)
    u_ = np.asarray(u_, dtype=np.float64)
    l2 = _as_m2(lambda_sq)
    phi = np.asarray(phi, dtype=np.float64)
    w = (
        np.ones_like(l2)
        if weights is None
        else np.asarray(weights, dtype=np.float64)
    )

    # A channel is usable only if Q, U and lambda^2 are all finite.
    valid = np.isfinite(q) & np.isfinite(u_) & np.isfinite(l2) & (w > 0)
    if not np.any(valid):
        # Nothing to synthesize: return NaN rather than a misleading zero.
        return np.full(phi.shape, np.nan + 1j * np.nan), np.nan

    # Drop flagged channels entirely (equivalent to giving them weight 0).
    p = q[valid] + 1j * u_[valid]  # complex polarisation P = Q + iU
    l2v, wv = l2[valid], w[valid]

    k = 1.0 / np.sum(wv)  # normalisation K = 1 / sum(w)
    lambda0_sq = k * np.sum(wv * l2v)  # weighted mean lambda^2

    # Kernel matrix, shape (nphi, nchan_valid): exp(-2i phi (l2 - l2_0)).
    kernel = np.exp(-2j * np.outer(phi, l2v - lambda0_sq))
    # Matrix-vector product sums over channels for every phi at once.
    fdf = k * (kernel @ (wv * p))
    return fdf, lambda0_sq
