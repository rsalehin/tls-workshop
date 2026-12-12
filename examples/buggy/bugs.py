"""Seeded bugs for Section 4. Each function is a plausible AI-generated
(or human-written) version of a pipeline step with ONE deliberate error.
Do not import these from rmpipe; they exist only for debugging practice.
"""

import numpy as np

C = 299792458.0  # m/s


# B1 - shape/broadcasting: per-pixel phase factor without aligning axes.
def derotate_cube_bug(p_cube, rm_map, lambda_sq):
    # p_cube: (nchan, ny, nx); lambda_sq: (nchan,)
    # BUG: lambda_sq broadcasts against the LAST axis (nx), not the first.
    return p_cube * np.exp(-2j * rm_map * lambda_sq)


# B2 - units: frequencies in MHz used as if they were Hz.
def lambda_sq_bug(freq_mhz):
    # BUG: c / 1400 instead of c / 1.4e9; no units, so nothing complains.
    return (C / freq_mhz) ** 2


# B3 - physics: lambda instead of lambda^2 in the kernel.
def rmsynth_bug_lambda(q, u_, lambda_sq, phi):
    lam = np.sqrt(lambda_sq)
    l0 = lam.mean()
    # BUG: Faraday rotation is linear in lambda^2, not in lambda.
    k = np.exp(-2j * np.outer(phi, lam - l0))
    return k @ (q + 1j * u_) / q.size


# B4 - missing values: NaN-flagged channels summed directly.
def rmsynth_bug_nan(q, u_, lambda_sq, phi):
    l0 = np.mean(lambda_sq)
    k = np.exp(-2j * np.outer(phi, lambda_sq - l0))
    # BUG: one NaN channel turns every FDF value into NaN.
    return k @ (q + 1j * u_) / q.size


# B5 - convention: kernel sign flipped.
def rmsynth_bug_sign(q, u_, lambda_sq, phi):
    l0 = np.mean(lambda_sq)
    # BUG: exp(+2i ...) finds the peak at -RM.
    k = np.exp(+2j * np.outer(phi, lambda_sq - l0))
    return k @ (q + 1j * u_) / q.size


# B6 - convention: one-argument arctan loses the quadrant.
def angle_bug(q, u_):
    # BUG: wrong for Q < 0, and divides by zero for Q = 0.
    return 0.5 * np.arctan(u_ / q)


# B7 - reference wavelength: intrinsic angle without the lambda0^2 term.
def intrinsic_angle_bug(fdf_at_peak, rm, lambda0_sq):
    # BUG: arg F(rm) refers to lambda0^2, not to lambda^2 = 0.
    return 0.5 * np.angle(fdf_at_peak)


# B8 - numerical instability: one-pass variance in float32.
def noise_sigma_bug(x):
    x = x.astype(np.float32)
    # BUG: E[x^2] - E[x]^2 cancels catastrophically when |mean| >> sigma.
    return np.sqrt(np.mean(x * x) - np.mean(x) ** 2)
