def open_qu(path_q, path_u):
    """Open Q and U cubes memory-mapped, without reading them into RAM.

    Returns (q_data, u_data, header). The arrays are numpy memmaps in FITS
    byte order (big-endian float32), with shape (nchan, ny, nx); slicing
    them reads only that slice. A length-1 STOKES axis is removed.
    """
    hq = fits.open(path_q, memmap=True)
    hu = fits.open(path_u, memmap=True)
    q = _drop_stokes_axis(hq[0].data, hq[0].header)
    u_ = _drop_stokes_axis(hu[0].data, hu[0].header)
    if q.shape != u_.shape:
        raise ValueError(f"Q {q.shape} and U {u_.shape} cubes differ in shape")
    if q.ndim != 3:
        raise ValueError(f"expected a cube (nchan, ny, nx), got {q.shape}")
    return q, u_, hq[0].header
