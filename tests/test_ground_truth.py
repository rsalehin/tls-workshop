"""Ground-truth tests: recover parameters of a simulated source."""

import numpy as np
import pytest
from rmpipe import simulate_faraday_thin, rmsynth_1d, peak_rm, intrinsic_angle
from rmpipe.simulate import make_test_cube
from rmpipe.io import open_qu, read_frequencies
from rmpipe.pipeline import process_cube
from rmpipe import freq_to_lambda_sq


def test_recover_known_rm_noise_free(band, phi):
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, p0=1.0, chi0=0.3, rm=123.4)
    fdf, l0 = rmsynth_1d(q, u_, l2, phi)
    rm, amp = peak_rm(phi, fdf)
    assert rm == pytest.approx(123.4, abs=0.05)  # sub-grid accuracy
    assert amp == pytest.approx(1.0, rel=1e-3)  # no depolarization
    assert intrinsic_angle(q, u_, l2, rm, l0) == pytest.approx(0.3, abs=1e-3)


def test_sign_of_rm_is_preserved(band, phi):
    # Catches a flipped kernel sign: -RM must come back as -RM, not +RM.
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.0, rm=-80.0)
    rm, _ = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])
    assert rm == pytest.approx(-80.0, abs=0.05)


def test_cube_pipeline_recovers_rm_gradient(tmp_path, phi):
    rm_true = make_test_cube(str(tmp_path / "sim"), sigma=0.05)
    q, u_, hdr = open_qu(tmp_path / "sim_Q.fits", tmp_path / "sim_U.fits")
    l2 = freq_to_lambda_sq(read_frequencies(hdr))
    rm, amp, chi = process_cube(
        q, u_, l2, phi, rows_per_block=7
    )  # uneven blocks on purpose
    # With S/N ~ 1/(0.05/sqrt(128)) ~ 226 the expected error is ~0.1 rad m^-2.
    assert np.max(np.abs(rm - rm_true)) < 1.0
    # chi0 = chi(lambda0^2) - RM * lambda0^2, so its error is dominated by
    # sigma_RM * lambda0^2 ~ 0.1 * 0.045 ~ 0.005 rad. Over 1024 pixels the
    # largest deviation reaches ~4 sigma; 0.03 rad is a 6-sigma bound.
    assert np.allclose(chi, 0.3, atol=0.03)


def test_peak_interpolation_exact_for_parabola():
    # Hand calculation: |F| sampled from a(phi) = 1 - (phi - 2.3)^2 / 100.
    # Three-point parabolic interpolation is exact for a parabola, so the
    # vertex (2.3, 1) is recovered to rounding precision.
    phi = np.arange(10.0)
    rm, amp = peak_rm(phi, 1.0 - (phi - 2.3) ** 2 / 100.0)
    assert rm == pytest.approx(2.3, abs=1e-12)
    assert amp == pytest.approx(1.0, abs=1e-12)


def test_peak_interpolation_on_non_unit_grid():
    # Hand calculation: exact parabola with vertex at -13.3 on a grid of
    # step 2.5 that does not start at zero. The interpolation offset is in
    # grid cells and must be scaled by the step (gap found by an agent's
    # mutation check: no earlier test used a step other than 1).
    phi = -40.0 + 2.5 * np.arange(30)
    amp = 2.5 - (phi + 13.3) ** 2 / 4000.0  # positive over the grid
    rm, peak = peak_rm(phi, amp)
    assert rm == pytest.approx(-13.3, abs=1e-10)
    assert peak == pytest.approx(2.5, abs=1e-10)
