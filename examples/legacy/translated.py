"""Python translation of examples/legacy/rmsynth.pro, checked against rmpipe.

Translation notes (each is a real trap):
* IDL cube[x, y, chan]  ->  numpy cube[chan, y, x]  (reverse index order).
* IDL '2.0' is single precision; '2d' / '2.0d' is double. numpy defaults to
  float64, so a faithful translation may differ in the 7th digit from an IDL
  version that used single-precision literals. Decide which one is "truth".
* IDL atan(y, x) == numpy arctan2(y, x), same argument order.
* IDL integer division: 5/2 = 2. Python 3: 5/2 = 2.5. Watch averages of
  integer counters.
* IDL 'for k = 0L, n-1' includes n-1; Python range(n) also stops at n-1.
"""

import numpy as np

C = 2.99792458e8


def rmsynth_1d_legacy(q, u_, freq_hz, phi):
    lam2 = (C / freq_hz) ** 2
    l0 = lam2.sum() / lam2.size
    p = q + 1j * u_
    # The IDL loop over phi becomes one matrix-vector product.
    kernel = np.exp(-2j * np.outer(phi, lam2 - l0))
    return kernel @ p / lam2.size


def pol_angle_legacy(q, u_):
    return 0.5 * np.arctan2(u_, q)
