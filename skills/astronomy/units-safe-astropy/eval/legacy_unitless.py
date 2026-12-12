"""Unitless legacy function to be ported (input to the acceptance task)."""

C = 299792458.0  # m/s


def channel_lambda_sq(freq_hz, width_hz):
    """Lambda^2 at the channel centres, and the lambda^2 width of each channel.

    freq_hz, width_hz: channel centre frequencies and widths, in Hz.
    Returns (lambda_sq, delta_lambda_sq), both in m^2.
    """
    lam2 = (C / freq_hz) ** 2
    lo = (C / (freq_hz + width_hz / 2)) ** 2
    hi = (C / (freq_hz - width_hz / 2)) ** 2
    return lam2, hi - lo
