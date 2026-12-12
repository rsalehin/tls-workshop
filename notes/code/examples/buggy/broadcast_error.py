"""Minimal reproducing example for the broadcasting error (Section 4.4).

Reduced from derotate_cube_bug in bugs.py: no FITS file, no pipeline,
only the three arrays and the one expression that fails.
"""

import numpy as np

p_cube = np.ones((300, 32, 64), dtype=complex)  # (nchan, ny, nx)
rm_map = np.zeros((32, 64))  # (ny, nx)
lambda_sq = np.linspace(0.022, 0.090, 300)  # (nchan,)

# The same expression as in derotate_cube_bug.
out = p_cube * np.exp(-2j * rm_map * lambda_sq)
