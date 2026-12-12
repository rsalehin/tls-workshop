# Instructions for AI coding agents working in this repository

(Copy or symlink this file to the name your tool reads, e.g. CLAUDE.md.)

## What this project is
A teaching-sized RM-synthesis pipeline: Stokes Q/U FITS cubes ->
lambda^2 -> Faraday dispersion function -> peak RM, |F| and chi0 maps.

## Physical conventions (never change these without being asked)
- P = Q + iU; chi = 0.5 * arctan2(U, Q) (IAU: angle from north through east).
- Faraday-thin model: P = p0 * exp(2i (chi0 + phi * lambda^2)).
- FDF kernel: exp(-2i phi (lambda^2 - lambda0^2)), lambda0^2 = weighted mean.
- Units: frequency as astropy Quantity; lambda^2 in m^2; phi in rad m^-2.
- Array order: cubes are (nchan, ny, nx) as numpy reads FITS.

## Commands
- Run tests:            python -m pytest -q
- Fast tests only:      python -m pytest -q -m "not slow"
- Run pipeline:         python -m rmpipe.pipeline Q.fits U.fits out/prefix

## Rules
- Work on a git branch; never commit to main.
- Before editing code, write a short plan and stop for human review.
- Never edit, delete, skip or loosen an existing test to make it pass.
  If a test looks wrong, explain why and stop.
- Never regenerate tests/data/reference_fdf.npz.
- Do not add dependencies without asking.
- Do not read or write outside this repository; never touch ~/.ssh,
  credentials, or files under data/proprietary/.
- On the cluster: never run heavy computation on the login node; write a
  Slurm script instead and let the human submit it.
- Every new function needs a docstring with units and a test with an
  independently derived expected value.
