def rmsf(lambda_sq, phi, weights=None):
    """Rotation measure spread function: the FDF of P = 1 in every channel."""
    l2 = _as_m2(lambda_sq)
    ones = np.ones_like(l2)
    # Q = 1, U = 0 gives P = 1, so the FDF is exactly the RMSF.
    r, _ = rmsynth_1d(ones, np.zeros_like(l2), l2, phi, weights)
    return r
