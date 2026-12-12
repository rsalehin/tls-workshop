"""Regenerate tests/data/reference_fdf.npz.

Run this ONLY after a deliberate, reviewed change of behaviour, and commit
the new file together with an explanation. Never let an AI agent run it
to make a failing regression test pass.
"""

import sys, pathlib
import numpy as np
import astropy.units as u

root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
sys.path.insert(0, str(root / "tests"))
from rmpipe import freq_to_lambda_sq  # noqa: E402
from test_regression import compute_reference_case, REF  # noqa: E402

freq = np.linspace(1.0e9, 2.0e9, 300) * u.Hz
phi = np.arange(-1000.0, 1001.0, 1.0)
np.savez(REF, fdf=compute_reference_case(freq, freq_to_lambda_sq(freq), phi))
print("wrote", REF)
