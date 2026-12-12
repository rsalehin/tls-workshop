"""Edge cases: zero signal, flagged channels, grid edges."""

import numpy as np
import pytest
from rmpipe import rmsynth_1d, rmsynth_cube, peak_rm, simulate_faraday_thin


def test_zero_polarization_gives_zero_fdf(band, phi):
    freq, l2 = band
    fdf, _ = rmsynth_1d(np.zeros(300), np.zeros(300), l2, phi)
    assert np.all(np.abs(fdf) == 0.0)


def test_flagged_channels_equal_removed_channels(band, phi):
    # Setting channels to NaN must be identical to deleting them.
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 60.0)
    bad = np.zeros(300, bool)
    bad[40:90] = True  # e.g. an RFI-flagged sub-band
    qn, un = q.copy(), u_.copy()
    qn[bad] = np.nan
    un[bad] = np.nan
    f_nan, l0_nan = rmsynth_1d(qn, un, l2, phi)
    f_del, l0_del = rmsynth_1d(q[~bad], u_[~bad], l2[~bad], phi)
    assert np.allclose(f_nan, f_del)
    assert l0_nan == pytest.approx(l0_del)


def test_fully_flagged_spectrum_returns_nan(band, phi):
    freq, l2 = band
    fdf, l0 = rmsynth_1d(np.full(300, np.nan), np.full(300, np.nan), l2, phi)
    assert np.all(np.isnan(fdf)) and np.isnan(l0)
    rm, amp = peak_rm(phi, fdf)
    assert np.isnan(rm) and np.isnan(amp)


def test_cube_amplitude_matches_1d_with_per_pixel_flags(band, phi):
    # The cube uses one global lambda0^2; |F| must still match the 1-D result.
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 60.0)
    qc = np.repeat(q[:, None, None], 2, axis=2)  # (300, 1, 2)
    uc = np.repeat(u_[:, None, None], 2, axis=2)
    qc[100:150, 0, 1] = np.nan  # flag only pixel (0, 1)
    uc[100:150, 0, 1] = np.nan
    fdf_cube, _ = rmsynth_cube(qc, uc, l2, phi)
    fdf_1d, _ = rmsynth_1d(qc[:, 0, 1], uc[:, 0, 1], l2, phi)
    assert np.allclose(np.abs(fdf_cube[:, 0, 1]), np.abs(fdf_1d))


def test_peak_on_grid_edge_is_not_extrapolated():
    phi = np.arange(0.0, 10.0)
    fdf = np.linspace(0.0, 1.0, 10)  # maximum at the last sample
    rm, amp = peak_rm(phi, fdf)
    assert rm == 9.0 and amp == 1.0


def test_nan_next_to_peak_returns_grid_sample():
    # A NaN neighbour makes the parabola undefined; the function must return
    # the peak sample itself (found by an agent test of the skills library).
    phi = np.arange(10.0)
    amp = 1.0 - (phi - 4.3) ** 2 / 100.0
    amp[5] = np.nan
    rm, peak = peak_rm(phi, amp)
    assert rm == 4.0 and peak == pytest.approx(amp[4])


def test_noise_without_seeded_generator_is_refused(band):
    # Reproducibility: noise from an unseeded generator cannot be repeated.
    freq, _ = band
    with pytest.raises(ValueError, match="rng"):
        simulate_faraday_thin(freq, 1.0, 0.3, 50.0, sigma=0.01)
