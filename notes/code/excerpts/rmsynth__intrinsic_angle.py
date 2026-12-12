def intrinsic_angle(q, u_, lambda_sq, rm, lambda0_sq, weights=None):
    """De-rotated (intrinsic) polarisation angle chi0 for one line of sight.

    F(rm) has phase 2*(chi0 + rm * lambda0_sq), so
    chi0 = 0.5 * arg F(rm) - rm * lambda0_sq, wrapped to (-pi/2, pi/2].
    ``lambda0_sq`` must be the same reference used to compute the FDF.
    """
    q = np.asarray(q, dtype=np.float64)
    u_ = np.asarray(u_, dtype=np.float64)
    l2 = _as_m2(lambda_sq)
    w = (
        np.ones_like(l2)
        if weights is None
        else np.asarray(weights, dtype=np.float64)
    )
    valid = np.isfinite(q) & np.isfinite(u_)
    p = q[valid] + 1j * u_[valid]
    f = np.sum(
        w[valid] * p * np.exp(-2j * rm * (l2[valid] - lambda0_sq))
    ) / np.sum(w[valid])
    chi0 = 0.5 * np.angle(f) - rm * lambda0_sq
    # Angles are defined modulo pi: wrap into (-pi/2, pi/2].
    return np.pi / 2 - np.mod(np.pi / 2 - chi0, np.pi)
