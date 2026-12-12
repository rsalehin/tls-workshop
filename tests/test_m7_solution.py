"""Test for the Section 7 reference solution (ground truth from simulation)."""

import sys, pathlib
import numpy as np

sys.path.insert(
    0, str(pathlib.Path(__file__).resolve().parents[1] / "solutions")
)
from m7_uncertainty import rm_error_and_mask  # noqa: E402
from rmpipe.simulate import make_test_cube  # noqa: E402
from rmpipe.io import open_qu, read_frequencies  # noqa: E402
from rmpipe.pipeline import process_cube  # noqa: E402
from rmpipe import freq_to_lambda_sq, rmsynth_parameters  # noqa: E402


def test_predicted_error_matches_scatter(tmp_path, phi):
    sigma = 0.05
    rm_true = make_test_cube(str(tmp_path / "s"), sigma=sigma)
    q, u_, hdr = open_qu(tmp_path / "s_Q.fits", tmp_path / "s_U.fits")
    l2 = freq_to_lambda_sq(read_frequencies(hdr))
    rm, amp, _ = process_cube(q, u_, l2, phi)
    n_valid = np.full(rm.shape, q.shape[0])
    drm, snr, mask = rm_error_and_mask(
        amp, n_valid, sigma, rmsynth_parameters(l2)["fwhm"]
    )
    assert mask.all()  # S/N ~ 226 everywhere
    ratio = np.std(rm - rm_true) / np.median(drm)  # 1024 independent pixels
    assert 0.8 < ratio < 1.25


def test_low_snr_pixels_are_masked():
    amp = np.array([[1.0, 0.01]])
    drm, snr, mask = rm_error_and_mask(amp, np.full((1, 2), 100), 0.05, 50.0)
    assert mask.tolist() == [[True, False]]  # S/N 200 vs 2
