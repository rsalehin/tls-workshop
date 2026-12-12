# B8 - numerical instability: one-pass variance in float32.
def noise_sigma_bug(x):
    x = x.astype(np.float32)
    # BUG: E[x^2] - E[x]^2 cancels catastrophically when |mean| >> sigma.
    return np.sqrt(np.mean(x * x) - np.mean(x) ** 2)
