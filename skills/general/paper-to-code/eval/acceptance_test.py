"""Acceptance test for the paper-to-code skill (RMSF from the excerpt)."""

import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from _candidate import load  # noqa: E402

rmsf = load().rmsf


def direct(lambda_sq, phi, w):
    # Independent evaluation of Eqs. (1)-(3), written with explicit loops.
    K = 1.0 / w.sum()  # Eq. (2)
    l0 = K * np.sum(w * lambda_sq)  # Eq. (3)
    out = np.zeros(phi.size, complex)
    for k, ph in enumerate(phi):  # Eq. (1)
        for lj, wj in zip(lambda_sq, w):
            out[k] += wj * np.exp(-2j * ph * (lj - l0))
    return K * out


def test_dirichlet_kernel_for_uniform_coverage():
    n = 200
    l2 = np.linspace(0.0225, 0.09, n)
    d = l2[1] - l2[0]
    phi = np.linspace(-300, 300, 1201)
    phi = phi[np.abs(np.sin(phi * d)) > 1e-9]
    expected = np.sin(n * phi * d) / (n * np.sin(phi * d))
    r = np.asarray(rmsf(l2, phi))
    assert r.shape == phi.shape
    assert np.allclose(r.real, expected, atol=1e-12)
    assert np.allclose(r.imag, 0.0, atol=1e-12)


def test_matches_direct_evaluation_with_weights():
    rng = np.random.default_rng(11)
    l2 = (299792458.0 / np.linspace(1e9, 2e9, 60)) ** 2  # non-uniform
    w = rng.uniform(0.2, 2.0, l2.size)
    phi = np.linspace(-400, 400, 161)
    r = np.asarray(rmsf(l2, phi, w))
    assert np.allclose(r, direct(l2, phi, w), atol=1e-12, rtol=0)


def test_default_weights_are_ones():
    l2 = (299792458.0 / np.linspace(1e9, 2e9, 40)) ** 2
    phi = np.linspace(-200, 200, 81)
    assert np.allclose(rmsf(l2, phi), rmsf(l2, phi, np.ones(l2.size)))
