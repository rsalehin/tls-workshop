"""Reference solution for the Section 7 agent exercise.

Feature: per-pixel RM uncertainty and an S/N mask, given the per-channel
noise sigma_QU (Jy/beam) supplied by the user.

Why sigma_QU is an INPUT rather than estimated from the FDF: the far wings
of |F(phi)| contain RMSF sidelobes of the source (about 5% of the peak at
several hundred rad m^-2 for L-band), which are an order of magnitude above
the noise for bright sources. An estimate from the FDF wings is therefore
biased high. This is exactly the kind of assumption to catch at
Checkpoint 1 (plan review).
"""

import numpy as np


def rm_error_and_mask(amp_map, n_valid_map, sigma_qu, fwhm, snr_min=6.0):
    """Return (drm_map, snr_map, mask) for uniform channel weights.

    amp_map      peak |F| per pixel (Jy/beam)
    n_valid_map  number of unflagged channels per pixel
    sigma_qu     noise per channel in Q and in U (Jy/beam)
    fwhm         RMSF FWHM (rad m^-2)
    snr_min      pixels below this S/N are masked (True = keep)
    """
    with np.errstate(divide="ignore", invalid="ignore"):
        sigma_f = sigma_qu / np.sqrt(n_valid_map)  # noise in Re/Im of F
        snr = amp_map / sigma_f
        drm = fwhm / (2.0 * snr)  # Brentjens & de Bruyn
    mask = np.isfinite(snr) & (snr >= snr_min)
    return drm, snr, mask
