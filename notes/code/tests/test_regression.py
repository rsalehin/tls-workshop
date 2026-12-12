"""Regression test: results must not change silently after refactoring."""

import pathlib
import numpy as np
from rmpipe import simulate_faraday_thin, rmsynth_1d

REF = pathlib.Path(__file__).parent / "data" / "reference_fdf.npz"


def compute_reference_case(freq, l2, phi):
    # Noisy two-component source: more sensitive to changes than one peak.
    rng = np.random.default_rng(7)
    q1, u1 = simulate_faraday_thin(freq, 1.0, 0.3, -45.0, 0.05, rng)
    q2, u2 = simulate_faraday_thin(freq, 0.5, -0.8, 210.0)
    return rmsynth_1d(q1 + q2, u1 + u2, l2, phi)[0]


def test_fdf_unchanged(band, phi):
    freq, l2 = band
    fdf = compute_reference_case(freq, l2, phi)
    ref = np.load(REF)["fdf"]
    # Tolerance allows for floating-point reordering, not for behaviour change.
    assert np.allclose(fdf, ref, rtol=1e-10, atol=1e-12)
