# Shared fixtures: one fixed observing setup used by every test.
import os, sys, pathlib
import numpy as np
import astropy.units as u
import pytest
from hypothesis import settings

# In CI, Hypothesis draws the same examples on every run, so a failure there
# can be reproduced exactly; locally it explores new examples each run.
settings.register_profile("ci", derandomize=True)
if os.environ.get("CI"):
    settings.load_profile("ci")

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from rmpipe import freq_to_lambda_sq  # noqa: E402


@pytest.fixture
def band():
    """L-band, 1-2 GHz, 300 channels: lambda^2 from 0.0225 to 0.0899 m^2."""
    freq = np.linspace(1.0e9, 2.0e9, 300) * u.Hz
    return freq, freq_to_lambda_sq(freq)


@pytest.fixture
def phi():
    """Faraday-depth grid, 1 rad m^-2 spacing, well inside phi_max."""
    return np.arange(-1000.0, 1001.0, 1.0)


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "slow: statistical tests with many realisations"
    )
