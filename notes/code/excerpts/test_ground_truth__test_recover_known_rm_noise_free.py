def test_recover_known_rm_noise_free(band, phi):
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, p0=1.0, chi0=0.3, rm=123.4)
    fdf, l0 = rmsynth_1d(q, u_, l2, phi)
    rm, amp = peak_rm(phi, fdf)
    assert rm == pytest.approx(123.4, abs=0.05)  # sub-grid accuracy
    assert amp == pytest.approx(1.0, rel=1e-3)  # no depolarization
    assert intrinsic_angle(q, u_, l2, rm, l0) == pytest.approx(0.3, abs=1e-3)
