def polarization_angle(q, u_):
    """Polarisation angle chi = 0.5 * arctan2(U, Q), in radians.

    Uses the two-argument arctan so that all four quadrants of the
    (Q, U) plane are handled; the result lies in (-pi/2, pi/2].
    The sign and zero-point follow the IAU convention only if the
    input Q and U follow it (angle measured from north through east).
    """
    # arctan(U/Q) would lose the quadrant and divide by zero when Q = 0.
    return 0.5 * np.arctan2(u_, q)
