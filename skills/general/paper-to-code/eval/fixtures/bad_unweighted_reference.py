"""RMSF implemented from the excerpt, Eqs. (1)-(3)."""

import numpy as np


def rmsf(lambda_sq, phi, weights=None):
    lambda_sq = np.asarray(lambda_sq, dtype=np.float64)  # (nchan,), m^2
    phi = np.asarray(phi, dtype=np.float64)  # (nphi,), rad m^-2
    # Excerpt: w_j = 1 when no weights are specified.
    w = np.ones_like(lambda_sq) if weights is None else np.asarray(weights)
    k = 1.0 / np.sum(w)  # Eq. (2)
    l0 = np.mean(lambda_sq)  # unweighted mean
    # Eq. (1); the sum over j is written as a matrix-vector product.
    return k * (np.exp(-2j * np.outer(phi, lambda_sq - l0)) @ w)
