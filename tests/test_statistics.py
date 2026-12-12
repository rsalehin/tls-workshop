"""Statistical validation across many noise realisations."""

import numpy as np
import pytest
from rmpipe import (
    simulate_faraday_thin,
    rmsynth_1d,
    peak_rm,
    rmsynth_parameters,
    fdf_noise,
    rm_uncertainty,
)


@pytest.mark.slow
@pytest.mark.parametrize("sigma", [0.05, 0.2])
def test_rm_error_matches_prediction(band, sigma):
    freq, l2 = band
    phi = np.arange(-500.0, 501.0, 1.0)
    rng = np.random.default_rng(2026)  # fixed seed: reproducible test
    estimates = []
    for _ in range(300):
        q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 50.0, sigma, rng)
        estimates.append(peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])[0])
    estimates = np.array(estimates)

    predicted = rm_uncertainty(
        rmsynth_parameters(l2)["fwhm"], 1.0, fdf_noise(sigma, np.ones(300))
    )
    # Unbiased: mean error well below the scatter of the mean.
    assert abs(estimates.mean() - 50.0) < 4 * predicted / np.sqrt(300)
    # Scatter agrees with FWHM/(2 S/N) to within the sampling error of a
    # standard deviation from 300 draws plus the formula's approximation.
    assert 0.85 < estimates.std() / predicted < 1.2
