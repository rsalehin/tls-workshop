"""Run every seeded bug and print the symptom a participant would see."""

import sys, pathlib
import numpy as np
import astropy.units as u

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from rmpipe import (
    simulate_faraday_thin,
    freq_to_lambda_sq,
    peak_rm,
    rmsynth_1d,
)
import bugs

freq = np.linspace(1e9, 2e9, 300) * u.Hz
l2 = freq_to_lambda_sq(freq).to_value(u.m**2)
phi = np.arange(-1000.0, 1001.0, 1.0)
q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 123.4)

print("B1 shape:")
try:
    bugs.derotate_cube_bug(
        np.ones((300, 32, 64), complex), np.zeros((32, 64)), l2
    )
except ValueError as e:
    print("   ValueError:", e)
out = bugs.derotate_cube_bug(
    np.ones((300, 32, 300), complex), np.zeros((32, 300)), l2
)
print("   with nx == nchan it runs silently, output shape", out.shape)

print(
    "B2 units: lambda^2 at '1400' =",
    bugs.lambda_sq_bug(1400.0),
    "m^2 (expected ~0.0459)",
)

print(
    "B3 lambda vs lambda^2: peak RM =",
    round(peak_rm(phi, bugs.rmsynth_bug_lambda(q, u_, l2, phi))[0], 2),
    "(true 123.4)",
)

qn, un = q.copy(), u_.copy()
qn[50] = np.nan
un[50] = np.nan
f = bugs.rmsynth_bug_nan(qn, un, l2, phi)
print(
    "B4 NaN: all FDF NaN?",
    np.all(np.isnan(f)),
    "| np.argmax on it ->",
    phi[np.argmax(np.abs(f))],
)

print(
    "B5 sign: peak RM =",
    round(peak_rm(phi, bugs.rmsynth_bug_sign(q, u_, l2, phi))[0], 2),
    "(true 123.4)",
)

print(
    "B6 angle: Q=-1, U=+0.1 ->",
    round(float(bugs.angle_bug(-1.0, 0.1)), 3),
    "rad; correct",
    round(0.5 * np.arctan2(0.1, -1.0), 3),
)

fdf, l0 = rmsynth_1d(q, u_, l2, phi)
rm, _ = peak_rm(phi, fdf)
f_rm = np.mean((q + 1j * u_) * np.exp(-2j * rm * (l2 - l0)))
print(
    "B7 chi0 =",
    round(float(bugs.intrinsic_angle_bug(f_rm, rm, l0)), 3),
    "rad (true 0.3)",
)

rng = np.random.default_rng(0)
x = 1.0e4 + rng.normal(0, 1.0, 1_000_000)
print(
    "B8 sigma float32 one-pass =",
    bugs.noise_sigma_bug(x),
    "| np.std float64 =",
    round(np.std(x), 4),
)
