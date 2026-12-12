"""Acceptance test for the units-safe-astropy skill."""

import pathlib
import sys

import astropy.units as u
import numpy as np
import pytest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE))
from _candidate import load  # noqa: E402
from legacy_unitless import channel_lambda_sq as legacy  # noqa: E402

new = load().channel_lambda_sq
FREQ_HZ = np.linspace(1.0e9, 2.0e9, 30)
WIDTH_HZ = np.full(30, 3.0e6)


@pytest.mark.parametrize("unit", [u.MHz, u.GHz, u.kHz])
def test_results_equal_legacy(unit):
    f = (FREQ_HZ * u.Hz).to(unit)
    w = (WIDTH_HZ * u.Hz).to(unit)
    l2, dl2 = new(f, w)
    l2_ref, dl2_ref = legacy(FREQ_HZ, WIDTH_HZ)
    assert np.allclose(u.Quantity(l2).to_value(u.m**2), l2_ref, rtol=1e-12)
    assert np.allclose(u.Quantity(dl2).to_value(u.m**2), dl2_ref, rtol=1e-9)


def test_outputs_are_quantities_in_square_metres():
    l2, dl2 = new(FREQ_HZ * u.Hz, WIDTH_HZ * u.Hz)
    for q in (l2, dl2):
        assert isinstance(q, u.Quantity)
        assert q.unit.is_equivalent(u.m**2)
        assert q.unit == u.m**2


def test_plain_numbers_are_rejected():
    with pytest.raises(TypeError):
        new(FREQ_HZ, WIDTH_HZ)


def test_lengths_are_rejected():
    with pytest.raises(u.UnitConversionError):
        new(21 * u.cm, 1 * u.cm)


@pytest.mark.parametrize("f, w", [(0.0, 1e6), (-1e9, 1e6), (1e9, -1e6)])
def test_impossible_values_are_rejected(f, w):
    with pytest.raises(ValueError):
        new(np.array([f]) * u.Hz, np.array([w]) * u.Hz)
