"""Compare loop and vectorised RM synthesis and check they agree."""

import sys, pathlib, time, cProfile, pstats
import numpy as np
import astropy.units as u

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from rmpipe import freq_to_lambda_sq, rmsynth_cube
from loop_version import rmsynth_cube_loops

rng = np.random.default_rng(0)
nchan, ny, nx = 64, 8, 8
l2 = freq_to_lambda_sq(np.linspace(1e9, 2e9, nchan) * u.Hz).to_value(u.m**2)
phi = np.arange(-200.0, 201.0, 2.0)
q = rng.normal(size=(nchan, ny, nx))
u_ = rng.normal(size=(nchan, ny, nx))

# 1. Profile the slow version to see WHERE the time goes.
prof = cProfile.Profile()
prof.enable()
t0 = time.perf_counter()
f_loop = rmsynth_cube_loops(q, u_, l2, phi)
t_loop = time.perf_counter() - t0
prof.disable()
pstats.Stats(prof).sort_stats("tottime").print_stats(3)

# 2. Time the vectorised version.
t0 = time.perf_counter()
f_vec, _ = rmsynth_cube(q, u_, l2, phi)
t_vec = time.perf_counter() - t0

# 3. Optimization is only valid if the answer is unchanged.
print(
    f"loops: {t_loop:.2f} s   vectorised: {t_vec*1e3:.2f} ms   "
    f"speed-up: {t_loop/t_vec:.0f}x"
)
print("max |difference| =", np.max(np.abs(f_loop - f_vec)))
