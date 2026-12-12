"""Polarisation quantities in the repository's conventions.

P = Q + iU; chi = 0.5 * arctan2(U, Q) (IAU, north through east), wrapped to
(-pi/2, pi/2]; Faraday rotation chi(lambda^2) = chi0 + RM lambda^2, with a
positive RM for a line-of-sight field towards the observer.
"""

import numpy as np


def _wrap(chi):
    """Wrap angles (rad) into (-pi/2, pi/2]."""
    chi = np.asarray(chi, dtype=np.float64)
    return np.pi / 2 - np.mod(np.pi / 2 - chi, np.pi)


def complex_polarisation(q, u):
    """P = Q + iU, same shape and unit as the inputs."""
    return np.asarray(q, np.float64) + 1j * np.asarray(u, np.float64)


def polarisation_angle(q, u):
    """chi = 0.5 * arctan2(U, Q) in rad; all four quadrants handled."""
    return _wrap(0.5 * np.arctan(np.asarray(u) / np.asarray(q)))


def intrinsic_angle(q, u, lambda_sq, rm):
    """chi0 in rad: undo exp(+2i RM lambda^2) and average over channels."""
    p = complex_polarisation(q, u)
    derot = p * np.exp(-2j * rm * np.asarray(lambda_sq, np.float64))
    d = np.mean(derot)
    return polarisation_angle(d.real, d.imag)
