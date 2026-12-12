"""FITS input/output for Q/U cubes and RM maps."""

import numpy as np
import astropy.units as u
from astropy.io import fits
from astropy.wcs import WCS


def read_frequencies(header):
    """Channel frequencies from the spectral WCS axis of a FITS header.

    Reading CRVAL/CDELT/CRPIX by hand is a classic source of off-by-one
    errors (FITS pixels are 1-based); astropy.wcs does it correctly.
    """
    wcs = WCS(header)
    spec = wcs.spectral  # 1-D spectral sub-WCS
    nchan = header[f"NAXIS{wcs.wcs.spec + 1}"]
    # pixel_to_world expects 0-based numpy pixel indices.
    freq = spec.pixel_to_world(np.arange(nchan))
    return u.Quantity(freq).to(u.Hz)


def _drop_stokes_axis(data, header):
    """Remove a length-1 STOKES axis, which many radio cubes carry.

    NumPy axis i corresponds to FITS axis NAXIS - i (the orders are
    reversed), so the STOKES axis found in the header is mapped back to
    its NumPy position before it is removed.
    """
    naxis = header["NAXIS"]
    for fits_axis in range(1, naxis + 1):
        if header.get(f"CTYPE{fits_axis}", "").strip().upper() == "STOKES":
            np_axis = naxis - fits_axis
            if data.shape[np_axis] != 1:
                raise ValueError(
                    "cube has more than one Stokes plane; supply separate "
                    "Q and U cubes"
                )
            return np.squeeze(data, axis=np_axis)
    return data


def open_qu(path_q, path_u):
    """Open Q and U cubes memory-mapped, without reading them into RAM.

    Returns (q_data, u_data, header). The arrays are numpy memmaps in FITS
    byte order (big-endian float32), with shape (nchan, ny, nx); slicing
    them reads only that slice. A length-1 STOKES axis is removed.
    """
    hq = fits.open(path_q, memmap=True)
    hu = fits.open(path_u, memmap=True)
    q = _drop_stokes_axis(hq[0].data, hq[0].header)
    u_ = _drop_stokes_axis(hu[0].data, hu[0].header)
    if q.shape != u_.shape:
        raise ValueError(f"Q {q.shape} and U {u_.shape} cubes differ in shape")
    if q.ndim != 3:
        raise ValueError(f"expected a cube (nchan, ny, nx), got {q.shape}")
    return q, u_, hq[0].header


def write_map(path, data, header, bunit, name):
    """Write a 2-D map, keeping only the celestial part of the input WCS."""
    wcs2d = WCS(header).celestial
    h = wcs2d.to_header()
    h["BUNIT"] = bunit
    h["BTYPE"] = name
    fits.PrimaryHDU(np.asarray(data, dtype=np.float32), header=h).writeto(
        path, overwrite=True
    )
