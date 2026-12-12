def test_flagged_channels_equal_removed_channels(band, phi):
    # Setting channels to NaN must be identical to deleting them.
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 60.0)
    bad = np.zeros(300, bool)
    bad[40:90] = True  # e.g. an RFI-flagged sub-band
    qn, un = q.copy(), u_.copy()
    qn[bad] = np.nan
    un[bad] = np.nan
    f_nan, l0_nan = rmsynth_1d(qn, un, l2, phi)
    f_del, l0_del = rmsynth_1d(q[~bad], u_[~bad], l2[~bad], phi)
    assert np.allclose(f_nan, f_del)
    assert l0_nan == pytest.approx(l0_del)
