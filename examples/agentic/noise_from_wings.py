"""Section 7, Further detail: noise estimated from the FDF wings.

An agent asked for an RM uncertainty map needs the noise sigma_F. A common
shortcut estimates it from |F(phi)| far from the peak. This script compares
that estimate with the true sigma_F for sources of increasing brightness.
"""

import sys, pathlib
import numpy as np
import astropy.units as u

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from rmpipe import (  # noqa: E402
    freq_to_lambda_sq,
    simulate_faraday_thin,
    rmsynth_1d,
    fdf_noise,
)

freq = np.linspace(1.0e9, 2.0e9, 300) * u.Hz  # (300,) reference band
l2 = freq_to_lambda_sq(freq)  # (300,) m^2
phi = np.arange(-1000.0, 1001.0, 1.0)  # (2001,) rad m^-2
sigma = 0.05  # per-channel noise in Q and U
sigma_f = fdf_noise(sigma, np.ones(300))  # true noise in Re F and Im F
wing = np.abs(phi - 50.0) > 500  # samples more than 500 rad m^-2 from peak

print("  p0     S/N   wing estimate / true sigma_F")
rng = np.random.default_rng(5)  # fixed seed: reproducible numbers
for p0 in (0.01, 0.1, 1.0):
    q, u_ = simulate_faraday_thin(freq, p0, 0.3, 50.0, sigma, rng)
    fdf, _ = rmsynth_1d(q, u_, l2, phi)  # (2001,) complex
    parts = np.concatenate([fdf.real[wing], fdf.imag[wing]])
    est = np.sqrt(np.mean(parts**2))  # rms of Re F and Im F in the wings
    print(f"{p0:5.2f}  {p0 / sigma_f:6.1f}   {est / sigma_f:5.2f}")
