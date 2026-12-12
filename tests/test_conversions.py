"""Unit tests: small, exact checks of single functions."""

import numpy as np
import astropy.units as u
import pytest
from rmpipe import freq_to_lambda_sq, polarization_angle


def test_lambda_sq_at_1ghz():
    # Expected value computed by hand, not by the function: c = 299792458 m/s,
    # lambda(1 GHz) = 0.299792458 m, lambda^2 = 0.0898755178... m^2.
    l2 = freq_to_lambda_sq(1.0 * u.GHz)
    assert l2.unit == u.m**2
    assert l2.value == pytest.approx(0.299792458**2, rel=1e-12)


def test_units_are_interchangeable():
    # The same frequency in different units must give the same lambda^2.
    assert freq_to_lambda_sq(1400 * u.MHz).value == pytest.approx(
        freq_to_lambda_sq(1.4e9 * u.Hz).value, rel=1e-12
    )


def test_unitless_input_is_rejected():
    with pytest.raises(TypeError):
        freq_to_lambda_sq(np.array([1.4e9]))


def test_wrong_unit_is_rejected():
    with pytest.raises(u.UnitConversionError):
        freq_to_lambda_sq(21 * u.cm)


def test_nonpositive_frequency_is_rejected():
    with pytest.raises(ValueError):
        freq_to_lambda_sq(np.array([0.0, 1e9]) * u.Hz)


@pytest.mark.parametrize(
    "q, u_, expected",
    [
        (1, 0, 0.0),  # pure +Q: angle 0
        (0, 1, np.pi / 4),  # pure +U: 45 deg
        (-1, 0, np.pi / 2),  # pure -Q: 90 deg (arctan(U/Q) would give 0)
        (0, -1, -np.pi / 4),  # pure -U: -45 deg
    ],
)
def test_polarization_angle_quadrants(q, u_, expected):
    assert polarization_angle(q, u_) == pytest.approx(expected)


def test_intrinsic_angle_wraps_into_half_open_interval():
    # Convention: angles lie in (-pi/2, pi/2]. A source with chi0 = pi/2
    # must come back as +pi/2, not -pi/2 (the two are the same angle).
    import astropy.units as u
    from rmpipe import intrinsic_angle, simulate_faraday_thin

    freq = np.linspace(1e9, 2e9, 50) * u.Hz
    l2 = (freq.to(u.m, equivalencies=u.spectral()) ** 2).value
    q, u_ = simulate_faraday_thin(freq, 1.0, np.pi / 2, 0.0)
    chi = intrinsic_angle(q, u_, l2, 0.0, l2.mean())
    assert chi == pytest.approx(np.pi / 2, abs=1e-9)
