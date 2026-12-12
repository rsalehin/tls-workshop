"""Section 5.9: measured RM scatter against two predictions.

For many noise realisations of one Faraday-thin source, compare the
standard deviation of the recovered RM with
  (a) the textbook estimate  sigma_RM = FWHM / (2 S/N),
      FWHM = 2 sqrt(3) / Delta(lambda^2)          (Brentjens & de Bruyn 2005)
  (b) the least-squares estimate  sigma_RM = 1 / (2 S/N std(lambda^2)),
      the error of a straight-line fit of chi against lambda^2.
The two agree for a coverage uniform in lambda^2 (std = Delta / sqrt(12)).
"""

import sys, pathlib
import numpy as np
import astropy.units as u

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from rmpipe import (  # noqa: E402
    freq_to_lambda_sq,
    simulate_faraday_thin,
    rmsynth_1d,
    peak_rm,
    rmsynth_parameters,
    fdf_noise,
)

freq = np.linspace(1.0e9, 2.0e9, 300) * u.Hz  # (300,) reference band
l2 = freq_to_lambda_sq(freq).to_value(u.m**2)  # (300,) m^2
phi = np.arange(-500.0, 501.0, 1.0)  # (1001,) rad m^-2
n_real = 2000  # noise realisations per S/N

fwhm = rmsynth_parameters(l2)["fwhm"]  # rad m^-2, textbook width
std_l2 = np.std(l2)  # m^2, spread of the lambda^2 coverage

print(" S/N   measured   textbook (ratio)   least-squares (ratio)")
for snr in (10.0, 40.0, 200.0):
    sigma_f = 1.0 / snr  # noise in Re F and Im F for p0 = 1
    sigma = sigma_f * np.sqrt(l2.size)  # per-channel noise giving that S/N
    assert np.isclose(fdf_noise(sigma, np.ones(l2.size)), sigma_f)
    rng = np.random.default_rng(2026)  # fixed seed: reproducible numbers
    rm_hat = np.empty(n_real)
    for k in range(n_real):
        q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 50.0, sigma, rng)
        rm_hat[k] = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])[0]
    measured = rm_hat.std()
    textbook = fwhm / (2 * snr)
    lsq = 1.0 / (2 * snr * std_l2)
    print(
        f"{snr:4.0f}   {measured:8.3f}   {textbook:8.3f}"
        f" ({measured / textbook:4.2f})"
        f"      {lsq:8.3f} ({measured / lsq:4.2f})"
    )
