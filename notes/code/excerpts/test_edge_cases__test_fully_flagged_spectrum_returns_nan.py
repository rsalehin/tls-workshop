def test_fully_flagged_spectrum_returns_nan(band, phi):
    freq, l2 = band
    fdf, l0 = rmsynth_1d(np.full(300, np.nan), np.full(300, np.nan), l2, phi)
    assert np.all(np.isnan(fdf)) and np.isnan(l0)
    rm, amp = peak_rm(phi, fdf)
    assert np.isnan(rm) and np.isnan(amp)
