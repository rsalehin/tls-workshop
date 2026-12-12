@settings(max_examples=200, deadline=None)
@given(
    rm=st.floats(-500, 500),
    chi0=st.floats(-np.pi / 2, np.pi / 2),
    p0=st.floats(0.01, 100),
)
def test_any_rm_in_unambiguous_range_is_recovered(rm, chi0, p0):
    # |RM| <= 500 is far inside phi_max ~ 2900 rad m^-2 for this band, so
    # recovery must work for positive and negative values alike.
    q, u_ = simulate_faraday_thin(FREQ, p0, chi0, rm)
    rm_hat, amp = peak_rm(PHI, rmsynth_1d(q, u_, L2, PHI)[0])
    assert abs(rm_hat - rm) < 0.1
    assert abs(amp - p0) < 1e-3 * p0
