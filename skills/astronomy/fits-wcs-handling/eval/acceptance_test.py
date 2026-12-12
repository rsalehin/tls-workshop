"""Acceptance test for the fits-wcs-handling skill."""

import pathlib
import sys

import astropy.units as u
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from _candidate import load  # noqa: E402

cand = load()
NX, NY, NF = 10, 12, 16


def celestial(h):
    h["CTYPE1"], h["CRVAL1"], h["CDELT1"], h["CRPIX1"] = (
        "RA---SIN",
        150.0,
        -1 / 3600,
        5.0,
    )
    h["CTYPE2"], h["CRVAL2"], h["CDELT2"], h["CRPIX2"] = (
        "DEC--SIN",
        2.0,
        1 / 3600,
        6.0,
    )


def expected(crval, cdelt, crpix, unit):
    # FITS standard: world = CRVAL + (p - CRPIX) * CDELT with 1-based p.
    i = np.arange(NF)
    return ((crval + (i + 1 - crpix) * cdelt) * unit).to_value(u.Hz)


def header_3d():
    h = fits.Header()
    h["NAXIS"], h["NAXIS1"], h["NAXIS2"], h["NAXIS3"] = 3, NX, NY, NF
    celestial(h)
    h["CTYPE3"], h["CUNIT3"] = "FREQ", "MHz"
    h["CRVAL3"], h["CDELT3"], h["CRPIX3"] = 1400.0, 2.5, 8.5
    return h


def header_casa():
    h = fits.Header()
    h["NAXIS"] = 4
    h["NAXIS1"], h["NAXIS2"], h["NAXIS3"], h["NAXIS4"] = NX, NY, 1, NF
    celestial(h)
    h["CTYPE3"], h["CRVAL3"], h["CDELT3"], h["CRPIX3"] = (
        "STOKES",
        2.0,
        1.0,
        1.0,
    )
    h["CTYPE4"], h["CUNIT4"] = "FREQ", "Hz"
    h["CRVAL4"], h["CDELT4"], h["CRPIX4"] = 1.0e9, 4.0e6, 3.0
    return h


def test_frequencies_with_crpix_and_mhz():
    f = u.Quantity(cand.channel_frequencies(header_3d()))
    assert f.unit.is_equivalent(u.Hz)
    assert np.allclose(f.to_value(u.Hz), expected(1400.0, 2.5, 8.5, u.MHz))


def test_frequencies_on_fourth_axis():
    f = u.Quantity(cand.channel_frequencies(header_casa()))
    assert np.allclose(f.to_value(u.Hz), expected(1.0e9, 4.0e6, 3.0, u.Hz))


def test_written_map_has_cube_sky_coordinates(tmp_path):
    for k, hdr in enumerate((header_3d(), header_casa())):
        path = tmp_path / f"map{k}.fits"  # new file: no overwrite needed
        cand.write_map(path, np.zeros((NY, NX)), hdr)
        with fits.open(path) as hdul:
            h = hdul[0].header
            assert hdul[0].data.shape == (NY, NX)
        assert h["NAXIS"] == 2
        assert all(f"CTYPE{n}" not in h for n in (3, 4))
        ref = WCS(hdr).celestial.pixel_to_world_values(3, 7)
        got = WCS(h).pixel_to_world_values(3, 7)
        assert np.allclose(ref, got)
