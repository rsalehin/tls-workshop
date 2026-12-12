"""Section 3, 'data specification to visualisation': FDF and RM map figures."""

import sys, pathlib
import numpy as np
import astropy.units as u
import matplotlib

matplotlib.use("Agg")  # no display needed (cluster, CI)
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from rmpipe import (
    freq_to_lambda_sq,
    simulate_faraday_thin,
    rmsynth_1d,
    rmsf,
    peak_rm,
)
from rmpipe.simulate import make_test_cube
from rmpipe.pipeline import main as run_pipeline

out = pathlib.Path("output")
out.mkdir(exist_ok=True)

# --- Figure 1: |F(phi)| of a noisy source with the RMSF for comparison ----
freq = np.linspace(1e9, 2e9, 300) * u.Hz
l2 = freq_to_lambda_sq(freq)
phi = np.arange(-500.0, 501.0, 0.5)
q, u_ = simulate_faraday_thin(
    freq, 1.0, 0.3, 123.4, sigma=0.2, rng=np.random.default_rng(1)
)
fdf, _ = rmsynth_1d(q, u_, l2, phi)
rm, amp = peak_rm(phi, fdf)

fig, ax = plt.subplots(figsize=(7, 3.5))
ax.plot(phi, np.abs(rmsf(l2, phi)), color="0.6", lw=1, label="|RMSF|")
ax.plot(phi, np.abs(fdf), color="C0", lw=1.5, label=r"|F($\phi$)|")
ax.axvline(
    rm, color="C3", ls="--", lw=1, label=f"peak {rm:.1f} rad m$^{{-2}}$"
)
ax.set_xlabel(r"Faraday depth $\phi$ (rad m$^{-2}$)")  # units on every axis
ax.set_ylabel("Polarized intensity (Jy beam$^{-1}$ RMSF$^{-1}$)")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "fdf.png", dpi=150)

# --- Figure 2: RM map on sky coordinates ---------------------------------
make_test_cube(str(out / "sim"))
run_pipeline(
    [str(out / "sim_Q.fits"), str(out / "sim_U.fits"), str(out / "sim")]
)
hdu = fits.open(out / "sim_rm.fits")[0]
wcs = WCS(hdu.header)

fig = plt.figure(figsize=(5, 4.5))
ax = fig.add_subplot(projection=wcs)  # WCSAxes: RA/Dec tick labels
vmax = np.nanmax(np.abs(hdu.data))
im = ax.imshow(
    hdu.data,
    origin="lower",  # FITS convention: row 0 at bottom
    cmap="RdBu_r",
    vmin=-vmax,
    vmax=vmax,
)  # diverging, centred on 0
ax.set_xlabel("RA (J2000)")
ax.set_ylabel("Dec (J2000)")
fig.colorbar(im, ax=ax, label=r"RM (rad m$^{-2}$)")
fig.tight_layout()
fig.savefig(out / "rm_map.png", dpi=150)
print("wrote", out / "fdf.png", out / "rm_map.png")
