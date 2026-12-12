"""Acceptance test for the rm-synthesis skill: detect() with uncertainty."""

import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from _candidate import load  # noqa: E402

detect = load().detect
LAM2 = (299792458.0 / np.linspace(1e9, 2e9, 300)) ** 2  # (300,), m^2
PHI = np.arange(-1000.0, 1001.0, 1.0)  # rad m^-2
KEYS = {"rm", "amp", "snr", "rm_err", "chi0"}


def source(rm, chi0, p0, sigma, rng):
    """Ground truth: P = p0 exp[2i (chi0 + RM lambda^2)] plus noise."""
    arg = 2 * (chi0 + rm * LAM2)
    q = p0 * np.cos(arg) + rng.normal(0, sigma, LAM2.size)
    u = p0 * np.sin(arg) + rng.normal(0, sigma, LAM2.size)
    return q, u


def sigma_for_snr(snr):
    # S/N = p0 / sigma_F with sigma_F = sigma / sqrt(N) and p0 = 1.
    return np.sqrt(LAM2.size) / snr


@pytest.mark.parametrize("rm, chi0", [(60.0, 0.3), (-130.0, -1.1)])
def test_bright_source_recovered(rm, chi0):
    rng = np.random.default_rng(1)
    sig = sigma_for_snr(200)
    d = detect(*source(rm, chi0, 1.0, sig, rng), LAM2, PHI, sig)
    assert KEYS <= set(d)
    # 5-sigma bounds: rm_err ~ 0.13 rad m^-2 at S/N 200; the chi0 error is
    # dominated by rm_err * lambda0^2 ~ 0.006 rad, so 0.03 rad is 5 sigma.
    assert abs(d["rm"] - rm) < 5 * d["rm_err"]
    assert abs(d["chi0"] - chi0) < 0.03


@pytest.mark.parametrize("snr", [20, 200])
def test_uncertainty_matches_scatter(snr):
    # Statistical validation: 200 realisations. The standard deviation of
    # 200 draws has ~5 % sampling error, and FWHM/(2 S/N) is approximate
    # (scatter measured ~5 % above it), hence the band 0.8-1.3.
    rng = np.random.default_rng(snr)
    sig = sigma_for_snr(snr)
    rms, errs = [], []
    for _ in range(200):
        d = detect(*source(60.0, 0.3, 1.0, sig, rng), LAM2, PHI, sig)
        rms.append(d["rm"])
        errs.append(d["rm_err"])
    ratio = np.std(rms) / np.median(errs)
    assert 0.8 < ratio < 1.3


def test_below_threshold_is_not_detected():
    rng = np.random.default_rng(3)
    sig = sigma_for_snr(2)
    d = detect(*source(60.0, 0.3, 1.0, sig, rng), LAM2, PHI, sig, snr_min=6)
    assert np.isnan(d["rm"]) and np.isnan(d["rm_err"])


def test_flagged_channels_equal_removed_channels():
    rng = np.random.default_rng(4)
    sig = sigma_for_snr(100)
    q, u = source(60.0, 0.3, 1.0, sig, rng)
    bad = np.zeros(LAM2.size, bool)
    bad[100:130] = True
    qn, un = q.copy(), u.copy()
    qn[bad] = np.nan
    un[bad] = np.nan
    a = detect(qn, un, LAM2, PHI, sig)
    b = detect(q[~bad], u[~bad], LAM2[~bad], PHI, sig)
    for k in KEYS:
        assert a[k] == pytest.approx(b[k], rel=1e-9, abs=1e-12)


def test_fully_flagged_returns_nan():
    nan = np.full(LAM2.size, np.nan)
    d = detect(nan, nan, LAM2, PHI, 0.1)
    assert all(np.isnan(d[k]) for k in KEYS)
