"""FITS input/output and the command-line pipeline, end to end."""

import numpy as np
import pytest
from astropy.io import fits
from astropy.wcs import WCS

from rmpipe import freq_to_lambda_sq, rmsynth_cube
from rmpipe.io import open_qu, read_frequencies, write_map
from rmpipe.pipeline import main, process_cube
from rmpipe.simulate import make_test_cube

# Small cube with a different length on every axis: (nchan, ny, nx).
NCHAN, NY, NX = 64, 12, 10


@pytest.fixture
def cube(tmp_path):
    """Simulated Q/U cubes on disk and the true RM map used to make them."""
    prefix = tmp_path / "sim"
    rm_true = make_test_cube(str(prefix), nchan=NCHAN, ny=NY, nx=NX)
    return prefix, rm_true


def test_read_frequencies_matches_simulation(cube):
    # Ground truth: make_test_cube writes channels np.linspace(1e9, 2e9, 64).
    prefix, _ = cube
    _, _, hdr = open_qu(f"{prefix}_Q.fits", f"{prefix}_U.fits")
    freq = read_frequencies(hdr).value
    assert np.allclose(freq, np.linspace(1.0e9, 2.0e9, NCHAN), rtol=1e-12)


def test_cli_writes_three_maps(cube, capsys):
    prefix, rm_true = cube
    out = prefix.parent / "out"
    main(
        [
            f"{prefix}_Q.fits",
            f"{prefix}_U.fits",
            str(out),
            "--phi-max",
            "500",
            "--rows-per-block",
            "5",  # does not divide ny = 12: the last block is shorter
        ]
    )
    printed = capsys.readouterr().out
    assert "RMSF FWHM" in printed
    for suffix, unit in [
        ("rm", "rad/m^2"),
        ("amp", "Jy/beam"),
        ("chi0", "rad"),
    ]:
        with fits.open(f"{out}_{suffix}.fits") as hdul:
            assert hdul[0].data.shape == (NY, NX)
            assert hdul[0].header["BUNIT"] == unit
    with fits.open(f"{out}_rm.fits") as hdul:
        rm = hdul[0].data
    # Noise 0.05 per channel, 64 channels: sigma_RM ~ 0.2 rad m^-2 here, so a
    # 2 rad m^-2 bound is far outside the noise but far below any real error.
    assert np.max(np.abs(rm - rm_true)) < 2.0


def test_cli_warns_beyond_channel_width_limit(cube, capsys):
    # For 64 channels across 1-2 GHz, sqrt(3)/max(delta lambda^2) ~ 600
    # rad m^-2, so a range of +-1000 rad m^-2 must trigger the warning.
    prefix, _ = cube
    out = prefix.parent / "out"
    main([f"{prefix}_Q.fits", f"{prefix}_U.fits", str(out), "--dphi", "4"])
    assert "warning" in capsys.readouterr().out


def test_cli_maps_equal_direct_processing(cube):
    # Consistency: the CLI must write exactly what process_cube computes
    # (up to the float32 storage of the output files).
    prefix, _ = cube
    out = prefix.parent / "out"
    main(
        [f"{prefix}_Q.fits", f"{prefix}_U.fits", str(out), "--phi-max", "500"]
    )
    q, u_, hdr = open_qu(f"{prefix}_Q.fits", f"{prefix}_U.fits")
    l2 = freq_to_lambda_sq(read_frequencies(hdr))
    rm, _, _ = process_cube(q, u_, l2, np.arange(-500.0, 501.0, 1.0))
    with fits.open(f"{out}_rm.fits") as hdul:
        assert np.allclose(hdul[0].data, rm.astype(np.float32))


def test_written_map_keeps_celestial_wcs_only(cube, tmp_path):
    prefix, _ = cube
    _, _, hdr = open_qu(f"{prefix}_Q.fits", f"{prefix}_U.fits")
    path = tmp_path / "map.fits"
    write_map(path, np.zeros((NY, NX)), hdr, "rad/m^2", "Faraday depth")
    with fits.open(path) as hdul:
        h = hdul[0].header
    assert h["NAXIS"] == 2 and "CTYPE3" not in h
    # The sky position of a pixel must be the same in the cube and the map.
    w_cube, w_map = WCS(hdr).celestial, WCS(h)
    assert np.allclose(
        w_cube.pixel_to_world_values(3, 7), w_map.pixel_to_world_values(3, 7)
    )


def test_stokes_axis_of_length_one_is_removed(cube, tmp_path):
    # Many radio cubes are 4-D: (stokes, nchan, ny, nx) in NumPy order.
    prefix, _ = cube
    paths = []
    for name in ("Q", "U"):
        with fits.open(f"{prefix}_{name}.fits") as hdul:
            data, hdr = hdul[0].data, hdul[0].header.copy()
        hdr["CTYPE4"], hdr["CRVAL4"] = "STOKES", 2.0 if name == "Q" else 3.0
        hdr["CDELT4"], hdr["CRPIX4"] = 1.0, 1.0
        path = tmp_path / f"cube4d_{name}.fits"
        fits.PrimaryHDU(data[None], header=hdr).writeto(path)
        paths.append(path)
    q, u_, hdr = open_qu(*paths)
    assert q.shape == u_.shape == (NCHAN, NY, NX)
    assert len(read_frequencies(hdr)) == NCHAN


def test_several_stokes_planes_are_rejected(cube, tmp_path):
    prefix, _ = cube
    with fits.open(f"{prefix}_Q.fits") as hdul:
        data, hdr = hdul[0].data, hdul[0].header.copy()
    hdr["CTYPE4"], hdr["CRVAL4"], hdr["CDELT4"], hdr["CRPIX4"] = (
        "STOKES",
        1.0,
        1.0,
        1.0,
    )
    path = tmp_path / "iquv.fits"
    fits.PrimaryHDU(np.stack([data] * 4), header=hdr).writeto(path)
    with pytest.raises(ValueError, match="more than one Stokes"):
        open_qu(path, path)


def test_mismatched_q_and_u_are_rejected(tmp_path):
    for name, shape in [("q", (8, 4, 3)), ("u", (8, 4, 5))]:
        fits.PrimaryHDU(np.zeros(shape, np.float32)).writeto(
            tmp_path / f"{name}.fits"
        )
    with pytest.raises(ValueError, match="differ in shape"):
        open_qu(tmp_path / "q.fits", tmp_path / "u.fits")


def test_rmsynth_cube_rejects_wrong_lambda_sq_length():
    q = np.zeros((8, 4, 3))
    with pytest.raises(ValueError, match="expected"):
        rmsynth_cube(q, q, np.linspace(0.02, 0.09, 7), np.arange(-5.0, 6.0))


def test_two_dimensional_input_is_rejected(tmp_path):
    for name in ("q", "u"):
        fits.PrimaryHDU(np.zeros((4, 3), np.float32)).writeto(
            tmp_path / f"{name}.fits"
        )
    with pytest.raises(ValueError, match="expected a cube"):
        open_qu(tmp_path / "q.fits", tmp_path / "u.fits")
