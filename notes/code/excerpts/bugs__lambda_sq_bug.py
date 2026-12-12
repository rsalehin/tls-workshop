# B2 - units: frequencies in MHz used as if they were Hz.
def lambda_sq_bug(freq_mhz):
    # BUG: c / 1400 instead of c / 1.4e9; no units, so nothing complains.
    return (C / freq_mhz) ** 2
