"""Reference solution: tests for peak_rm with independent ground truth."""

import numpy as np
import pytest

from rmpipe import peak_rm, rmsynth_1d, simulate_faraday_thin


def test_exact_parabola_vertex():
    # Hand calculation: |F| sampled from a(phi) = 1 - (phi - 2.3)^2 / 100.
    # Three-point parabolic interpolation is exact for a parabola, so the
    # vertex (2.3, 1) must be recovered to rounding precision (~1e-15).
    phi = np.arange(10.0)
    amp = 1.0 - (phi - 2.3) ** 2 / 100.0
    rm, peak = peak_rm(phi, amp)
    assert rm == pytest.approx(2.3, abs=1e-12)
    assert peak == pytest.approx(1.0, abs=1e-12)


@pytest.mark.parametrize("rm_true", [123.4, -80.0])
def test_simulated_source(band, phi, rm_true):
    # Simulation from the physical model, P = p0 exp[2i(chi0 + phi lambda^2)].
    # Positive and negative RM (asymmetric case). The measured interpolation
    # error for this set-up is < 1e-4 rad m^-2; removing the interpolation
    # would give errors up to 0.5 rad m^-2, so 0.05 separates the two.
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, rm_true)
    rm, _ = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])
    assert rm == pytest.approx(rm_true, abs=0.05)


def test_all_nan_column_returns_nan():
    # Edge case: a fully flagged spectrum has no peak.
    rm, peak = peak_rm(np.arange(5.0), np.full(5, np.nan))
    assert np.isnan(rm) and np.isnan(peak)
