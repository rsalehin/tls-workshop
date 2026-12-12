"""Property-based tests: the property must hold for every allowed input."""

import numpy as np
import astropy.units as u
from hypothesis import given, settings, strategies as st
from rmpipe import (
    simulate_faraday_thin,
    rmsynth_1d,
    peak_rm,
    freq_to_lambda_sq,
)

FREQ = np.linspace(1.0e9, 2.0e9, 300) * u.Hz
L2 = freq_to_lambda_sq(FREQ)
PHI = np.arange(-1000.0, 1001.0, 1.0)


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


@settings(max_examples=100, deadline=None)
@given(scale=st.floats(1e-3, 1e3), rm=st.floats(-300, 300))
def test_fdf_is_linear_in_stokes_parameters(scale, rm):
    # RM synthesis is a linear transform: scaling Q and U scales F.
    q, u_ = simulate_faraday_thin(FREQ, 1.0, 0.0, rm)
    f1 = rmsynth_1d(q, u_, L2, PHI)[0]
    f2 = rmsynth_1d(scale * q, scale * u_, L2, PHI)[0]
    assert np.allclose(f2, scale * f1, rtol=1e-9, atol=1e-12)
