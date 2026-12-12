"""Simulated data with known ground truth.

Ground truth must come from somewhere other than the code under test.
Here it comes from the physical model of a Faraday-thin source, written
directly from the definition P = p0 exp(2i (chi0 + phi0 lambda^2)).
"""

import numpy as np
import astropy.units as u
from astropy.io import fits

from .conversions import freq_to_lambda_sq


def simulate_faraday_thin(
    freq, p0, chi0, rm, sigma=0.0, rng=None, channel_width=None, n_sub=64
):
    """Stokes Q and U of a single Faraday-thin source.

    Model (conventions of AGENTS.md): P = Q + iU = p0 exp[2i (chi0 + rm
    lambda^2)], evaluated at each channel frequency or averaged over it.

    Parameters
    ----------
    freq : Quantity, shape (nchan,)
        Channel centre frequencies.
    p0 : float
        Polarised intensity (e.g. Jy/beam).
    chi0 : float
        Intrinsic polarisation angle, radians.
    rm : float
        Faraday depth, rad m^-2.
    sigma : float
        Standard deviation of Gaussian noise added independently to Q and
        U in every channel; same unit as p0.
    rng : numpy.random.Generator, optional
        Seeded generator for the noise; required when ``sigma > 0``.
    channel_width : Quantity, scalar or shape (nchan,), optional
        If given, each channel averages the signal over a rectangular
        band of this width centred on its frequency, which produces
        bandwidth depolarisation. If None, every channel is evaluated at
        its centre frequency only (no bandwidth depolarisation).
    n_sub : int
        Number of sub-frequencies per channel for the average (midpoint
        rule; the error falls as 1 / n_sub**2).

    Returns
    -------
    q, u_ : ndarray of float, shape (nchan,)
        Stokes Q and U, in the unit of p0.
    """
    if channel_width is None:
        l2 = freq_to_lambda_sq(freq).to_value(u.m**2)  # (nchan,)
        # The model itself: the angle rotates linearly in lambda^2.
        p = p0 * np.exp(2j * (chi0 + rm * l2))
    else:
        nu = freq.to_value(u.Hz)  # (nchan,)
        dnu = np.broadcast_to(channel_width.to_value(u.Hz), nu.shape)
        # Midpoints of n_sub equal sub-bands across each channel.
        frac = (np.arange(n_sub) + 0.5) / n_sub - 0.5  # (n_sub,)
        sub = nu[:, None] + frac[None, :] * dnu[:, None]  # (nchan, n_sub)
        l2 = freq_to_lambda_sq(sub * u.Hz).to_value(u.m**2)
        # Average the complex polarisation over each channel.
        p = p0 * np.exp(2j * (chi0 + rm * l2)).mean(axis=1)
    q, u_ = p.real.copy(), p.imag.copy()
    if sigma > 0:
        # Noise must come from a generator the caller seeded: an unseeded
        # fallback would make the result impossible to reproduce.
        if rng is None:
            raise ValueError("sigma > 0 needs rng=np.random.default_rng(seed)")
        q += rng.normal(0.0, sigma, q.shape)
        u_ += rng.normal(0.0, sigma, u_.shape)
    return q, u_


def make_test_cube(
    path_prefix,
    nchan=128,
    ny=32,
    nx=32,
    f_start=1.0e9,
    f_end=2.0e9,
    sigma=0.05,
    seed=42,
):
    """Write Q and U FITS cubes with an RM gradient across the field.

    The true RM map is RM(x) = -200 + 400 * x / (nx - 1) rad m^-2, so it
    runs from -200 to +200 across the image; p0 = 1, chi0 = 0.3 rad.
    Returns the true RM map so tests can compare against it.
    """
    rng = np.random.default_rng(seed)
    freq = np.linspace(f_start, f_end, nchan)  # Hz
    l2 = freq_to_lambda_sq(freq * u.Hz).to_value(u.m**2)  # (nchan,)

    x = np.arange(nx)
    rm_true = np.broadcast_to(-200.0 + 400.0 * x / (nx - 1), (ny, nx)).copy()
    # Broadcasting: (nchan, 1, 1) * (1, ny, nx) -> (nchan, ny, nx).
    p = np.exp(2j * (0.3 + rm_true[None, :, :] * l2[:, None, None]))
    q = p.real + rng.normal(0, sigma, p.shape)
    u_ = p.imag + rng.normal(0, sigma, p.shape)

    # Minimal celestial + spectral WCS. FITS axis 1 = RA, 2 = Dec, 3 = FREQ,
    # which numpy reads back as (FREQ, Dec, RA).
    hdr = fits.Header()
    hdr["CTYPE1"], hdr["CRVAL1"], hdr["CDELT1"], hdr["CRPIX1"] = (
        "RA---SIN",
        150.0,
        -1 / 3600,
        nx / 2,
    )
    hdr["CTYPE2"], hdr["CRVAL2"], hdr["CDELT2"], hdr["CRPIX2"] = (
        "DEC--SIN",
        2.0,
        1 / 3600,
        ny / 2,
    )
    hdr["CTYPE3"], hdr["CRVAL3"], hdr["CDELT3"], hdr["CRPIX3"] = (
        "FREQ",
        f_start,
        freq[1] - freq[0],
        1,
    )
    hdr["CUNIT3"] = "Hz"
    hdr["BUNIT"] = "Jy/beam"
    for name, data in (("Q", q), ("U", u_)):
        h = hdr.copy()
        h["STOKES"] = name
        # Real cubes are usually float32; FITS stores them big-endian.
        fits.PrimaryHDU(data.astype(np.float32), header=h).writeto(
            f"{path_prefix}_{name}.fits", overwrite=True
        )
    return rm_true
