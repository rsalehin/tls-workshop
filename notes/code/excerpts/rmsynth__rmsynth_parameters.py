def rmsynth_parameters(lambda_sq):
    """Theoretical resolution and limits of an RM-synthesis setup.

    Returns a dict with (all in rad m^-2 unless noted):

    ``fwhm``       RMSF width, 2*sqrt(3)/Delta(lambda^2). This is the
                   approximation of Brentjens & de Bruyn; the exact value
                   depends on the lambda^2 coverage (see Section 5).
    ``max_scale``  largest Faraday-depth scale detectable, pi/lambda^2_min.
    ``phi_max``    |phi| beyond which sensitivity drops because of the
                   finite channel width, sqrt(3)/delta(lambda^2). We use the
                   widest channel in lambda^2 (the conservative choice).
    """
    l2 = np.sort(_as_m2(lambda_sq)[np.isfinite(_as_m2(lambda_sq))])
    span = l2[-1] - l2[0]  # Delta(lambda^2), total coverage
    widest = np.max(np.diff(l2))  # widest channel spacing in lambda^2
    return {
        "fwhm": 2.0 * np.sqrt(3.0) / span,
        "max_scale": np.pi / l2[0],
        "phi_max": np.sqrt(3.0) / widest,
    }
