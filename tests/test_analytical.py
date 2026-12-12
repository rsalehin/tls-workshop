"""Numerical validation against an exact analytical result."""

import numpy as np
from rmpipe import rmsf, rmsynth_parameters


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


def test_fwhm_formula_is_an_approximation():
    # Measure the FWHM on a fine grid; compare with 2*sqrt(3)/Delta(lambda^2).
    l2 = np.linspace(0.0225, 0.09, 300)
    phi = np.linspace(-150, 150, 300001)
    amp = np.abs(rmsf(l2, phi))
    measured = np.ptp(phi[amp >= 0.5])
    predicted = rmsynth_parameters(l2)["fwhm"]
    # The approximation underestimates the true width by about 9% here.
    assert 1.05 < measured / predicted < 1.15
