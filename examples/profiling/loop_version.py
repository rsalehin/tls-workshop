"""The 'notebook' version: correct, readable, and slow.

This is what a first implementation (human or AI) often looks like:
explicit Python loops over pixels, Faraday depths and channels.
"""

import numpy as np


def rmsynth_cube_loops(q_cube, u_cube, lambda_sq, phi):
    nchan, ny, nx = q_cube.shape
    l0 = np.mean(lambda_sq)
    fdf = np.zeros((phi.size, ny, nx), dtype=complex)
    for y in range(ny):  # every pixel row
        for x in range(nx):  # every pixel
            for k, ph in enumerate(phi):  # every Faraday depth
                acc = 0.0 + 0.0j
                for j in range(nchan):  # every channel: the hot loop
                    p = q_cube[j, y, x] + 1j * u_cube[j, y, x]
                    acc += p * np.exp(-2j * ph * (lambda_sq[j] - l0))
                fdf[k, y, x] = acc / nchan
    return fdf
