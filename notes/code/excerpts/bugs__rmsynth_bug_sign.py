# B5 - convention: kernel sign flipped.
def rmsynth_bug_sign(q, u_, lambda_sq, phi):
    l0 = np.mean(lambda_sq)
    # BUG: exp(+2i ...) finds the peak at -RM.
    k = np.exp(+2j * np.outer(phi, lambda_sq - l0))
    return k @ (q + 1j * u_) / q.size
