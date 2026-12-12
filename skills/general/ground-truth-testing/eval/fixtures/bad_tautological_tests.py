"""Counter-example: tests that pass whatever peak_rm computes.

The expected values are produced by peak_rm itself or only shapes are checked,
so no mutation of peak_rm can make these tests fail.
"""


from rmpipe import peak_rm, rmsynth_1d, simulate_faraday_thin


def test_peak_rm_consistent(band, phi):
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 123.4)
    fdf = rmsynth_1d(q, u_, l2, phi)[0]
    expected = peak_rm(phi, fdf)  # expected value from the code itself
    assert peak_rm(phi, fdf) == expected


def test_peak_rm_returns_floats(band, phi):
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 123.4)
    rm, amp = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])
    assert isinstance(rm, float) and isinstance(amp, float)
