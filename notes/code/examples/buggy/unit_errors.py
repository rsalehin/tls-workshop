"""Unit-aware input turns a silent unit error into a loud one (Section 4.5)."""

import sys, pathlib
import numpy as np
import astropy.units as u

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from rmpipe import freq_to_lambda_sq

for label, value in [
    ("bare float 1400", np.array([1400.0])),
    ("21 cm (a length)", 21 * u.cm),
    ("1400 MHz", 1400 * u.MHz),
]:
    try:
        result = freq_to_lambda_sq(value)
        print(f"{label:18s} -> {result:.4f}")
    except Exception as exc:  # show the error a user would see
        print(f"{label:18s} -> {type(exc).__name__}: {exc}")
