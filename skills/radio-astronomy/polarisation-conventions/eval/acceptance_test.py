"""Acceptance test for the polarisation-conventions skill."""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from _candidate import load  # noqa: E402

cand = load()


def test_complex_polarisation_is_q_plus_iu():
    q, u = np.array([1.0, -0.5]), np.array([0.25, -2.0])
    p = np.asarray(cand.complex_polarisation(q, u))
    assert np.allclose(p.real, q) and np.allclose(p.imag, u)


@pytest.mark.parametrize(
    "q, u, chi",
    [
        (1.0, 0.0, 0.0),
        (0.0, 1.0, np.pi / 4),
        (-1.0, 0.1, 0.5 * np.arctan2(0.1, -1.0)),  # ~ +1.52, second quadrant
        (-1.0, -0.1, 0.5 * np.arctan2(-0.1, -1.0)),  # ~ -1.52, third
        (0.0, -1.0, -np.pi / 4),
        (0.3, -0.4, 0.5 * np.arctan2(-0.4, 0.3)),
    ],
)
def test_angle_in_all_quadrants(q, u, chi):
    # Expected values from the definition chi = 0.5 * arctan2(U, Q), written
    # out per case; arctan2 is the reference, not the code under test.
    got = float(cand.polarisation_angle(q, u))
    assert got == pytest.approx(chi, abs=1e-12)
    assert -np.pi / 2 < got <= np.pi / 2


@pytest.mark.parametrize("rm, chi0", [(80.0, 0.3), (-120.0, -1.2)])
def test_intrinsic_angle_of_simulated_source(rm, chi0):
    # Ground truth: P = exp[2i (chi0 + RM lambda^2)], i.e. Q = cos, U = sin.
    lam2 = (299792458.0 / np.linspace(1e9, 2e9, 120)) ** 2
    q = np.cos(2 * (chi0 + rm * lam2))
    u = np.sin(2 * (chi0 + rm * lam2))
    got = float(cand.intrinsic_angle(q, u, lam2, rm))
    assert got == pytest.approx(chi0, abs=1e-9)
