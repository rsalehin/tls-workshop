"""Input validation of freq_to_lambda_sq: one test per rejected case."""

import numpy as np
import astropy.units as u
import pytest

from rmpipe import freq_to_lambda_sq

# --- TypeError: wrong type or missing unit ------------------------------


def test_plain_float_is_rejected():
    with pytest.raises(TypeError, match=r"freq must be an astropy Quantity"):
        freq_to_lambda_sq(1.4e9)


def test_plain_array_is_rejected():
    with pytest.raises(TypeError, match=r"freq must be .*got ndarray"):
        freq_to_lambda_sq(np.array([1.0e9, 1.4e9]))


def test_list_is_rejected():
    with pytest.raises(TypeError, match=r"freq must be .*got list"):
        freq_to_lambda_sq([1.0e9, 1.4e9])


def test_complex_quantity_is_rejected():
    with pytest.raises(TypeError, match=r"freq must be real-valued"):
        freq_to_lambda_sq(np.array([1.0 + 0.5j]) * u.GHz)


# --- UnitConversionError: incompatible unit -----------------------------


def test_length_unit_is_rejected():
    # A wavelength is not converted, even though it could be (spectral
    # equivalency): the caller must say what they mean.
    with pytest.raises(
        u.UnitConversionError, match=r"freq must have a frequency unit.*cm"
    ):
        freq_to_lambda_sq(21 * u.cm)


def test_dimensionless_quantity_is_rejected():
    with pytest.raises(
        u.UnitConversionError, match=r"freq must have a frequency unit"
    ):
        freq_to_lambda_sq(np.array([1.4e9]) * u.dimensionless_unscaled)


# --- ValueError: wrong value --------------------------------------------
# UnitConversionError is a subclass of ValueError, so the messages are
# matched to make sure the value check, not the unit check, fired.


def test_zero_frequency_is_rejected():
    with pytest.raises(ValueError, match=r"freq must be strictly positive"):
        freq_to_lambda_sq(np.array([0.0, 1.0]) * u.GHz)


def test_negative_frequency_is_rejected():
    with pytest.raises(
        ValueError, match=r"strictly positive.*1 of 3 value\(s\).*-1400"
    ):
        freq_to_lambda_sq(np.array([1000.0, -1400.0, 2000.0]) * u.MHz)


def test_nan_frequency_is_rejected():
    # NaN <= 0 is False, so the old check let NaN through as NaN lambda^2.
    with pytest.raises(ValueError, match=r"strictly positive \(and not NaN"):
        freq_to_lambda_sq(np.array([1.0e9, np.nan]) * u.Hz)


# --- Valid input of any shape is still accepted -------------------------


def test_any_shape_is_accepted():
    # Expected value by hand: lambda(1 GHz) = 0.299792458 m.
    freq = np.full((2, 3), 1.0) * u.GHz
    l2 = freq_to_lambda_sq(freq)
    assert l2.shape == (2, 3) and l2.unit == u.m**2
    assert np.allclose(l2.value, 0.299792458**2, rtol=1e-12)
    assert freq_to_lambda_sq(np.array([]) * u.Hz).shape == (0,)
