def test_rmsf_matches_dirichlet_kernel():
    # For N channels equally spaced in lambda^2 (spacing d) with uniform
    # weights, the RMSF is exactly R(phi) = sin(N phi d) / (N sin(phi d)).
    n = 300
    l2 = np.linspace(0.0225, 0.09, n)
    d = l2[1] - l2[0]
    phi = np.linspace(-300.0, 300.0, 6001)
    phi = phi[np.abs(np.sin(phi * d)) > 1e-12]  # avoid 0/0 at phi = 0
    expected = np.sin(n * phi * d) / (n * np.sin(phi * d))
    r = rmsf(l2, phi)
    assert np.allclose(r.real, expected, atol=1e-12)
    assert np.allclose(
        r.imag, 0.0, atol=1e-12
    )  # symmetric coverage -> real RMSF
