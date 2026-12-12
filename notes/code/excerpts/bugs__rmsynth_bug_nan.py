# B4 - missing values: NaN-flagged channels summed directly.
def rmsynth_bug_nan(q, u_, lambda_sq, phi):
    l0 = np.mean(lambda_sq)
    k = np.exp(-2j * np.outer(phi, lambda_sq - l0))
    # BUG: one NaN channel turns every FDF value into NaN.
    return k @ (q + 1j * u_) / q.size
