def rmsynth_cube(q_cube, u_cube, lambda_sq, phi, weights=None):
    """Vectorised RM synthesis for a cube.

    Parameters
    ----------
    q_cube, u_cube : array, shape (nchan, ny, nx)
        FITS/numpy axis order: frequency first, then Dec (y), then RA (x).
        NaN marks flagged voxels; flags may differ from pixel to pixel.
    lambda_sq : array or Quantity, shape (nchan,)
    phi : array, shape (nphi,)
    weights : array, shape (nchan,), optional

    Returns
    -------
    fdf : complex array, shape (nphi, ny, nx)
    lambda0_sq : float
        One global reference lambda^2 for the whole cube. With per-pixel
        flags the "true" weighted mean differs slightly per pixel; this only
        changes the phase reference of F, never |F|. ``intrinsic_angle``
        uses the same global value, so chi0 remains correct.
    """
    l2 = _as_m2(lambda_sq)
    phi = np.asarray(phi, dtype=np.float64)
    nchan, ny, nx = q_cube.shape
    if l2.shape != (nchan,):
        raise ValueError(
            f"lambda_sq has shape {l2.shape}, expected ({nchan},)"
        )
    w = (
        np.ones(nchan)
        if weights is None
        else np.asarray(weights, dtype=np.float64)
    )

    # Flatten the two sky axes: (nchan, ny, nx) -> (nchan, npix).
    # float64 also converts big-endian FITS data to native byte order.
    q2 = np.asarray(q_cube, dtype=np.float64).reshape(nchan, -1)
    u2 = np.asarray(u_cube, dtype=np.float64).reshape(nchan, -1)

    valid = np.isfinite(q2) & np.isfinite(u2)  # (nchan, npix)
    w_eff = w[:, None] * valid  # per-voxel weights
    p = np.where(valid, q2 + 1j * u2, 0.0)  # zero-out flagged voxels

    lambda0_sq = np.sum(w * l2) / np.sum(w)  # global reference
    kernel = np.exp(-2j * np.outer(phi, l2 - lambda0_sq))  # (nphi, nchan)

    wsum = w_eff.sum(axis=0)  # (npix,)
    with np.errstate(invalid="ignore", divide="ignore"):
        # (nphi, nchan) @ (nchan, npix) -> (nphi, npix), then normalize.
        fdf = (kernel @ (w_eff * p)) / wsum
    fdf[:, wsum == 0] = np.nan  # fully flagged pixels
    return fdf.reshape(phi.size, ny, nx), lambda0_sq
