"""RM detection with uncertainty, built on rmpipe (reference solution)."""

import numpy as np

from rmpipe.rmsynth import (
    intrinsic_angle,
    peak_rm,
    rm_uncertainty,
    rmsynth_1d,
    rmsynth_parameters,
)


def detect(q, u, lambda_sq, phi, sigma_qu, snr_min=6.0):
    """Peak RM (rad m^-2), |F|, S/N, RM error (rad m^-2) and chi0 (rad).

    sigma_qu: noise per channel in Q and in U (same unit as q, u). Values
    are NaN when no channel is valid or S/N < snr_min.
    """
    q = np.asarray(q, np.float64)
    u = np.asarray(u, np.float64)
    l2 = np.asarray(lambda_sq, np.float64)
    nan = dict(rm=np.nan, amp=np.nan, snr=np.nan, rm_err=np.nan, chi0=np.nan)
    valid = np.isfinite(q) & np.isfinite(u) & np.isfinite(l2)
    if not valid.any():
        return nan
    fdf, l0 = rmsynth_1d(q, u, l2, phi)  # flagged channels excluded
    rm, amp = peak_rm(phi, fdf)
    # Noise estimated from the outer FDF (|phi - rm| > 0.5 * phi range).
    wing = np.abs(phi - rm) > 0.5 * np.ptp(phi)
    re = fdf.real[wing]
    sigma_f = 1.4826 * np.median(np.abs(re - np.median(re)))
    snr = amp / sigma_f
    if not snr >= snr_min:
        return dict(nan, snr=snr)
    fwhm = rmsynth_parameters(l2[valid])["fwhm"]
    return dict(
        rm=rm,
        amp=amp,
        snr=snr,
        rm_err=rm_uncertainty(fwhm, amp, sigma_f),
        chi0=float(intrinsic_angle(q, u, l2, rm, l0)),
    )
