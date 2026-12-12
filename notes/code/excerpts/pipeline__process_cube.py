def process_cube(q, u_, lambda_sq, phi, rows_per_block=16):
    """Peak RM, peak |F| and intrinsic angle for every pixel of a cube."""
    nchan, ny, nx = q.shape
    l2 = (
        lambda_sq.to_value(u.m**2)
        if isinstance(lambda_sq, u.Quantity)
        else lambda_sq
    )
    rm_map = np.full((ny, nx), np.nan)
    amp_map = np.full((ny, nx), np.nan)
    chi_map = np.full((ny, nx), np.nan)

    for y0 in range(0, ny, rows_per_block):
        y1 = min(y0 + rows_per_block, ny)
        # Slicing a memmap reads only these rows from disk.
        qb = np.asarray(q[:, y0:y1, :], dtype=np.float64)
        ub = np.asarray(u_[:, y0:y1, :], dtype=np.float64)

        fdf, l0 = rmsynth_cube(qb, ub, l2, phi)  # (nphi, rows, nx)
        rm, amp = peak_rm(phi, fdf)  # (rows, nx) each

        # Intrinsic angle, vectorised: evaluate F at each pixel's own RM.
        valid = np.isfinite(qb) & np.isfinite(ub)
        p = np.where(valid, qb + 1j * ub, 0.0)
        phase = np.exp(-2j * rm[None] * (l2[:, None, None] - l0))
        with np.errstate(invalid="ignore", divide="ignore"):
            f_at_rm = (p * phase).sum(axis=0) / valid.sum(axis=0)
        chi = 0.5 * np.angle(f_at_rm) - rm * l0
        chi = np.pi / 2 - np.mod(np.pi / 2 - chi, np.pi)

        rm_map[y0:y1], amp_map[y0:y1], chi_map[y0:y1] = rm, amp, chi
    return rm_map, amp_map, chi_map
