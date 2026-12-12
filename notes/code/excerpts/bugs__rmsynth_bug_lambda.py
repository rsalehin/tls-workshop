# B3 - physics: lambda instead of lambda^2 in the kernel.
def rmsynth_bug_lambda(q, u_, lambda_sq, phi):
    lam = np.sqrt(lambda_sq)
    l0 = lam.mean()
    # BUG: Faraday rotation is linear in lambda^2, not in lambda.
    k = np.exp(-2j * np.outer(phi, lam - l0))
    return k @ (q + 1j * u_) / q.size
