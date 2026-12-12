"""RM synthesis after Brentjens & de Bruyn (2005, A&A 441, 1217).

Conventions used everywhere in this package (state them in every prompt!):

* Complex polarisation  P = Q + iU.
* Polarisation angle    chi = 0.5 * arg(P).
* A Faraday-thin source P(lambda^2) = p0 * exp(2i * (chi0 + phi0 * lambda^2)),
  so a positive Faraday depth makes the angle increase with lambda^2.
* The FDF is F(phi) = K * sum_j w_j P_j exp(-2i phi (lambda^2_j - lambda^2_0)),
  K = 1 / sum_j w_j, lambda^2_0 = weighted mean of lambda^2.
* Faraday depth phi in rad m^-2, lambda^2 in m^2.
"""

import numpy as np
import astropy.units as u


def _as_m2(lambda_sq):
    """Accept lambda^2 as a Quantity or as a plain array already in m^2."""
    if isinstance(lambda_sq, u.Quantity):
        return lambda_sq.to_value(u.m**2)
    return np.asarray(lambda_sq, dtype=np.float64)


def rmsynth_parameters(lambda_sq):
    """Theoretical resolution and limits of an RM-synthesis setup.

    Returns a dict with (all in rad m^-2 unless noted):

    ``fwhm``       RMSF width, 2*sqrt(3)/Delta(lambda^2). This is the
                   approximation of Brentjens & de Bruyn; the exact value
                   depends on the lambda^2 coverage (see Section 5).
    ``max_scale``  largest Faraday-depth scale detectable, pi/lambda^2_min.
    ``phi_max``    |phi| beyond which sensitivity drops because of the
                   finite channel width, sqrt(3)/delta(lambda^2). We use the
                   widest channel in lambda^2 (the conservative choice).
    """
    l2 = np.sort(_as_m2(lambda_sq)[np.isfinite(_as_m2(lambda_sq))])
    span = l2[-1] - l2[0]  # Delta(lambda^2), total coverage
    widest = np.max(np.diff(l2))  # widest channel spacing in lambda^2
    return {
        "fwhm": 2.0 * np.sqrt(3.0) / span,
        "max_scale": np.pi / l2[0],
        "phi_max": np.sqrt(3.0) / widest,
    }


def rmsynth_1d(q, u_, lambda_sq, phi, weights=None):
    """RM synthesis for one line of sight.

    Parameters
    ----------
    q, u_ : array, shape (nchan,)
        Stokes Q and U per channel. NaN marks flagged channels.
    lambda_sq : array or Quantity, shape (nchan,)
        Wavelength squared per channel (m^2).
    phi : array, shape (nphi,)
        Faraday depths at which to evaluate the FDF (rad m^-2).
    weights : array, shape (nchan,), optional
        Channel weights, typically 1/sigma^2. Defaults to uniform.

    Returns
    -------
    fdf : complex array, shape (nphi,)
    lambda0_sq : float
        Reference lambda^2 (weighted mean over valid channels).
    """
    q = np.asarray(q, dtype=np.float64)
    u_ = np.asarray(u_, dtype=np.float64)
    l2 = _as_m2(lambda_sq)
    phi = np.asarray(phi, dtype=np.float64)
    w = (
        np.ones_like(l2)
        if weights is None
        else np.asarray(weights, dtype=np.float64)
    )

    # A channel is usable only if Q, U and lambda^2 are all finite.
    valid = np.isfinite(q) & np.isfinite(u_) & np.isfinite(l2) & (w > 0)
    if not np.any(valid):
        # Nothing to synthesize: return NaN rather than a misleading zero.
        return np.full(phi.shape, np.nan + 1j * np.nan), np.nan

    # Drop flagged channels entirely (equivalent to giving them weight 0).
    p = q[valid] + 1j * u_[valid]  # complex polarisation P = Q + iU
    l2v, wv = l2[valid], w[valid]

    k = 1.0 / np.sum(wv)  # normalisation K = 1 / sum(w)
    lambda0_sq = k * np.sum(wv * l2v)  # weighted mean lambda^2

    # Kernel matrix, shape (nphi, nchan_valid): exp(-2i phi (l2 - l2_0)).
    kernel = np.exp(-2j * np.outer(phi, l2v - lambda0_sq))
    # Matrix-vector product sums over channels for every phi at once.
    fdf = k * (kernel @ (wv * p))
    return fdf, lambda0_sq


def rmsf(lambda_sq, phi, weights=None):
    """Rotation measure spread function: the FDF of P = 1 in every channel."""
    l2 = _as_m2(lambda_sq)
    ones = np.ones_like(l2)
    # Q = 1, U = 0 gives P = 1, so the FDF is exactly the RMSF.
    r, _ = rmsynth_1d(ones, np.zeros_like(l2), l2, phi, weights)
    return r


def rmsynth_cube(q_cube, u_cube, lambda_sq, phi, weights=None):
    """Vectorised RM synthesis for a cube.

    Parameters
    ----------
    q_cube, u_cube : array, shape (nchan, ny, nx)
        FITS/numpy axis order: frequency first, then Dec (y), then RA (x).
        NaN marks flagged voxels; flags may differ from pixel to pixel.
    lambda_sq : array or Quantity, shape (nchan,)
    phi : array, shape (nphi,)
    weights : array, shape (nchan,), optional

    Returns
    -------
    fdf : complex array, shape (nphi, ny, nx)
    lambda0_sq : float
        One global reference lambda^2 for the whole cube. With per-pixel
        flags the "true" weighted mean differs slightly per pixel; this only
        changes the phase reference of F, never |F|. ``intrinsic_angle``
        uses the same global value, so chi0 remains correct.
    """
    l2 = _as_m2(lambda_sq)
    phi = np.asarray(phi, dtype=np.float64)
    nchan, ny, nx = q_cube.shape
    if l2.shape != (nchan,):
        raise ValueError(
            f"lambda_sq has shape {l2.shape}, expected ({nchan},)"
        )
    w = (
        np.ones(nchan)
        if weights is None
        else np.asarray(weights, dtype=np.float64)
    )

    # Flatten the two sky axes: (nchan, ny, nx) -> (nchan, npix).
    # float64 also converts big-endian FITS data to native byte order.
    q2 = np.asarray(q_cube, dtype=np.float64).reshape(nchan, -1)
    u2 = np.asarray(u_cube, dtype=np.float64).reshape(nchan, -1)

    valid = np.isfinite(q2) & np.isfinite(u2)  # (nchan, npix)
    w_eff = w[:, None] * valid  # per-voxel weights
    p = np.where(valid, q2 + 1j * u2, 0.0)  # zero-out flagged voxels

    lambda0_sq = np.sum(w * l2) / np.sum(w)  # global reference
    kernel = np.exp(-2j * np.outer(phi, l2 - lambda0_sq))  # (nphi, nchan)

    wsum = w_eff.sum(axis=0)  # (npix,)
    with np.errstate(invalid="ignore", divide="ignore"):
        # (nphi, nchan) @ (nchan, npix) -> (nphi, npix), then normalize.
        fdf = (kernel @ (w_eff * p)) / wsum
    fdf[:, wsum == 0] = np.nan  # fully flagged pixels
    return fdf.reshape(phi.size, ny, nx), lambda0_sq


def peak_rm(phi, fdf):
    """Faraday depth and amplitude of the FDF peak, with sub-grid accuracy.

    Works along axis 0, so ``fdf`` may be (nphi,) or (nphi, ny, nx).
    A parabola is fitted through |F| at the peak sample and its two
    neighbours; peaks on the grid edge, or next to a NaN sample, are
    returned without interpolation.
    """
    phi = np.asarray(phi, dtype=np.float64)
    amp = np.abs(fdf)
    all_nan = np.all(~np.isfinite(amp), axis=0)
    # nanargmax fails on all-NaN columns, so fill them before searching.
    i = np.argmax(np.where(np.isfinite(amp), amp, -np.inf), axis=0)

    n = phi.size
    i_in = np.clip(i, 1, n - 2)  # neighbours must exist
    a0 = np.take_along_axis(amp, np.expand_dims(i_in - 1, 0), 0)[0]
    a1 = np.take_along_axis(amp, np.expand_dims(i_in, 0), 0)[0]
    a2 = np.take_along_axis(amp, np.expand_dims(i_in + 1, 0), 0)[0]

    denom = a0 - 2.0 * a1 + a2  # curvature (< 0 at a maximum)
    with np.errstate(invalid="ignore", divide="ignore"):
        offset = np.where(denom != 0, 0.5 * (a0 - a2) / denom, 0.0)
    on_edge = (i == 0) | (i == n - 1)
    # A NaN neighbour (partially flagged FDF) makes the parabola undefined:
    # return the grid sample without interpolation, as at the grid edges.
    on_edge = on_edge | ~np.isfinite(a0) | ~np.isfinite(a2)
    offset = np.where(on_edge, 0.0, offset)

    dphi = phi[1] - phi[0]  # assumes a uniform phi grid
    rm = phi[i] + offset * dphi
    peak = np.where(
        on_edge,
        np.take_along_axis(amp, np.expand_dims(i, 0), 0)[0],
        a1 - 0.25 * (a0 - a2) * offset,
    )
    rm = np.where(all_nan, np.nan, rm)
    peak = np.where(all_nan, np.nan, peak)
    if np.ndim(rm) == 0:
        return float(rm), float(peak)
    return rm, peak


def intrinsic_angle(q, u_, lambda_sq, rm, lambda0_sq, weights=None):
    """De-rotated (intrinsic) polarisation angle chi0 for one line of sight.

    F(rm) has phase 2*(chi0 + rm * lambda0_sq), so
    chi0 = 0.5 * arg F(rm) - rm * lambda0_sq, wrapped to (-pi/2, pi/2].
    ``lambda0_sq`` must be the same reference used to compute the FDF.
    """
    q = np.asarray(q, dtype=np.float64)
    u_ = np.asarray(u_, dtype=np.float64)
    l2 = _as_m2(lambda_sq)
    w = (
        np.ones_like(l2)
        if weights is None
        else np.asarray(weights, dtype=np.float64)
    )
    valid = np.isfinite(q) & np.isfinite(u_)
    p = q[valid] + 1j * u_[valid]
    f = np.sum(
        w[valid] * p * np.exp(-2j * rm * (l2[valid] - lambda0_sq))
    ) / np.sum(w[valid])
    chi0 = 0.5 * np.angle(f) - rm * lambda0_sq
    # Angles are defined modulo pi: wrap into (-pi/2, pi/2].
    return np.pi / 2 - np.mod(np.pi / 2 - chi0, np.pi)


def fdf_noise(sigma_qu, weights):
    """Noise in Re(F) or Im(F) given per-channel noise sigma_qu in Q and U.

    For weights w_j and independent channel noise sigma_j:
    sigma_F = sqrt(sum w_j^2 sigma_j^2) / sum w_j.
    With uniform weights and equal noise this is sigma / sqrt(N).
    """
    w = np.asarray(weights, dtype=np.float64)
    s = np.broadcast_to(np.asarray(sigma_qu, dtype=np.float64), w.shape)
    return np.sqrt(np.sum(w**2 * s**2)) / np.sum(w)


def rm_uncertainty(fwhm, peak_amp, sigma_fdf):
    """Approximate 1-sigma RM error, FWHM / (2 S/N), Brentjens & de Bruyn."""
    return fwhm / (2.0 * peak_amp / sigma_fdf)
