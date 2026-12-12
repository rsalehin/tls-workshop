"""End-to-end pipeline: Q/U FITS cubes -> peak RM, |F| and chi0 maps.

The cube is processed in blocks of image rows so that the full Faraday
cube (nphi x ny x nx complex numbers) never has to exist in memory.
"""

import argparse
import numpy as np
import astropy.units as u

from .conversions import freq_to_lambda_sq
from .io import open_qu, read_frequencies, write_map
from .rmsynth import rmsynth_cube, peak_rm, rmsynth_parameters


def process_cube(q, u_, lambda_sq, phi, rows_per_block=16):
    """Peak RM, peak |F| and intrinsic angle for every pixel of a cube."""
    nchan, ny, nx = q.shape
    l2 = (
        lambda_sq.to_value(u.m**2)
        if isinstance(lambda_sq, u.Quantity)
        else lambda_sq
    )
    rm_map = np.full((ny, nx), np.nan)
    amp_map = np.full((ny, nx), np.nan)
    chi_map = np.full((ny, nx), np.nan)

    for y0 in range(0, ny, rows_per_block):
        y1 = min(y0 + rows_per_block, ny)
        # Slicing a memmap reads only these rows from disk.
        qb = np.asarray(q[:, y0:y1, :], dtype=np.float64)
        ub = np.asarray(u_[:, y0:y1, :], dtype=np.float64)

        fdf, l0 = rmsynth_cube(qb, ub, l2, phi)  # (nphi, rows, nx)
        rm, amp = peak_rm(phi, fdf)  # (rows, nx) each

        # Intrinsic angle, vectorised: evaluate F at each pixel's own RM.
        valid = np.isfinite(qb) & np.isfinite(ub)
        p = np.where(valid, qb + 1j * ub, 0.0)
        phase = np.exp(-2j * rm[None] * (l2[:, None, None] - l0))
        with np.errstate(invalid="ignore", divide="ignore"):
            f_at_rm = (p * phase).sum(axis=0) / valid.sum(axis=0)
        chi = 0.5 * np.angle(f_at_rm) - rm * l0
        chi = np.pi / 2 - np.mod(np.pi / 2 - chi, np.pi)

        rm_map[y0:y1], amp_map[y0:y1], chi_map[y0:y1] = rm, amp, chi
    return rm_map, amp_map, chi_map


def main(argv=None):
    ap = argparse.ArgumentParser(description="RM synthesis on Q/U FITS cubes")
    ap.add_argument("q_fits")
    ap.add_argument("u_fits")
    ap.add_argument("out_prefix")
    ap.add_argument("--phi-max", type=float, default=1000.0, help="rad m^-2")
    ap.add_argument("--dphi", type=float, default=1.0, help="rad m^-2")
    ap.add_argument("--rows-per-block", type=int, default=16)
    args = ap.parse_args(argv)

    q, u_, hdr = open_qu(args.q_fits, args.u_fits)
    l2 = freq_to_lambda_sq(read_frequencies(hdr))
    phi = np.arange(-args.phi_max, args.phi_max + args.dphi, args.dphi)

    pars = rmsynth_parameters(l2)
    print(
        f"RMSF FWHM ~ {pars['fwhm']:.1f} rad/m^2, "
        f"max scale ~ {pars['max_scale']:.1f}, "
        f"|phi|max ~ {pars['phi_max']:.0f}"
    )
    if args.phi_max > pars["phi_max"]:
        print("warning: phi range exceeds the channel-width sensitivity limit")

    rm, amp, chi = process_cube(q, u_, l2, phi, args.rows_per_block)
    write_map(
        f"{args.out_prefix}_rm.fits", rm, hdr, "rad/m^2", "Faraday depth"
    )
    write_map(
        f"{args.out_prefix}_amp.fits",
        amp,
        hdr,
        hdr.get("BUNIT", ""),
        "Peak |F|",
    )
    write_map(
        f"{args.out_prefix}_chi0.fits", chi, hdr, "rad", "Intrinsic angle"
    )


if __name__ == "__main__":
    main()
