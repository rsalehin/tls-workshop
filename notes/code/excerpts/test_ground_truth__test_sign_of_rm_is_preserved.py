def test_sign_of_rm_is_preserved(band, phi):
    # Catches a flipped kernel sign: -RM must come back as -RM, not +RM.
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.0, rm=-80.0)
    rm, _ = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])
    assert rm == pytest.approx(-80.0, abs=0.05)
