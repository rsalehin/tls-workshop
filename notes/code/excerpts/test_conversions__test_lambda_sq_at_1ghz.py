def test_lambda_sq_at_1ghz():
    # Expected value computed by hand, not by the function: c = 299792458 m/s,
    # lambda(1 GHz) = 0.299792458 m, lambda^2 = 0.0898755178... m^2.
    l2 = freq_to_lambda_sq(1.0 * u.GHz)
    assert l2.unit == u.m**2
    assert l2.value == pytest.approx(0.299792458**2, rel=1e-12)
