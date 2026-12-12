"""Channel-averaged simulation: bandwidth depolarisation (notes, 4.9)."""

import numpy as np
import astropy.units as u
import pytest

from rmpipe import (
    freq_to_lambda_sq,
    peak_rm,
    rmsynth_1d,
    rmsynth_parameters,
    simulate_faraday_thin,
)


def test_zero_width_limit_equals_point_model():
    # Ground truth: as the channel width tends to zero, the channel average
    # must reduce to the value at the channel centre.
    freq = np.linspace(1e9, 2e9, 50) * u.Hz
    q0, u0 = simulate_faraday_thin(freq, 1.0, 0.3, 400.0)
    q1, u1 = simulate_faraday_thin(
        freq, 1.0, 0.3, 400.0, channel_width=1.0 * u.Hz
    )
    assert np.allclose(q1, q0, atol=1e-9) and np.allclose(u1, u0, atol=1e-9)


def test_no_depolarisation_at_zero_faraday_depth():
    # Ground truth: with phi = 0 the angle does not rotate within a channel,
    # so averaging cannot reduce the amplitude.
    freq = np.linspace(1e9, 2e9, 10) * u.Hz
    q, u_ = simulate_faraday_thin(
        freq, 1.0, 0.3, 0.0, channel_width=50 * u.MHz
    )
    assert np.allclose(np.hypot(q, u_), 1.0, atol=1e-12)


@pytest.mark.parametrize("x", [0.5, 1.0, np.sqrt(3.0), 2.5])
def test_amplitude_follows_sinc(x):
    # Analytical approximation: for a channel of width d(lambda^2), the
    # amplitude is |sin(x)/x| with x = phi * d(lambda^2), treating lambda^2 as
    # linear in frequency across the channel. For a 1 MHz channel at 1 GHz
    # that linearisation is accurate to ~1e-3 relative, so 2e-3 is the bound.
    nu, dnu = 1.0e9, 1.0e6
    l2_lo, l2_hi = freq_to_lambda_sq([nu + dnu / 2, nu - dnu / 2] * u.Hz).value
    phi = x / (l2_hi - l2_lo)
    q, u_ = simulate_faraday_thin(
        [nu] * u.Hz, 1.0, 0.0, phi, channel_width=dnu * u.Hz, n_sub=512
    )
    assert np.hypot(q, u_)[0] == pytest.approx(abs(np.sin(x) / x), abs=2e-3)


def test_rm_synthesis_amplitude_drops_near_phi_max():
    # End to end: 300 channels across 1-2 GHz. At |phi| = phi_max the widest
    # (lowest-frequency) channels lose ~43 % of their signal and narrower
    # ones less, so the recovered peak must lie clearly below p0 = 1 but
    # above the worst-channel factor sin(sqrt 3)/sqrt 3 = 0.57. The RM itself
    # must still be recovered.
    freq = np.linspace(1e9, 2e9, 300) * u.Hz
    width = (freq[1] - freq[0]).to(u.Hz)
    l2 = freq_to_lambda_sq(freq)
    phi_max = rmsynth_parameters(l2)["phi_max"]
    rm = round(phi_max)
    phi = np.arange(rm - 200.0, rm + 201.0, 0.5)
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.0, rm, channel_width=width)
    rm_hat, amp = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])
    assert 0.57 < amp < 0.95
    assert rm_hat == pytest.approx(rm, abs=0.5)
