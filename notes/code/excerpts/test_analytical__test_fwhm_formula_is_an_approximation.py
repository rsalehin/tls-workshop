def test_fwhm_formula_is_an_approximation():
    # Measure the FWHM on a fine grid; compare with 2*sqrt(3)/Delta(lambda^2).
    l2 = np.linspace(0.0225, 0.09, 300)
    phi = np.linspace(-150, 150, 300001)
    amp = np.abs(rmsf(l2, phi))
    measured = np.ptp(phi[amp >= 0.5])
    predicted = rmsynth_parameters(l2)["fwhm"]
    # The approximation underestimates the true width by about 9% here.
    assert 1.05 < measured / predicted < 1.15
