"""Translation check: the legacy port must agree with the reference code.

Ideally, also compare against output saved from the ORIGINAL IDL run
(e.g. a text file with F(phi) for a fixed input); agreement between two
Python versions alone cannot detect a shared misunderstanding.
"""

import sys, pathlib
import numpy as np
import astropy.units as u

sys.path.insert(
    0, str(pathlib.Path(__file__).resolve().parents[1] / "examples" / "legacy")
)
from translated import rmsynth_1d_legacy  # noqa: E402
from rmpipe import simulate_faraday_thin, rmsynth_1d  # noqa: E402


def test_legacy_port_matches_rmpipe(band, phi):
    freq, l2 = band
    q, u_ = simulate_faraday_thin(
        freq, 1.0, 0.3, 77.0, 0.1, np.random.default_rng(3)
    )
    f_legacy = rmsynth_1d_legacy(q, u_, freq.to_value(u.Hz), phi)
    f_new, _ = rmsynth_1d(q, u_, l2, phi)
    assert np.allclose(f_legacy, f_new, rtol=1e-10, atol=1e-12)
