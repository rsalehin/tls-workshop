"""rmpipe: a small, teaching-sized RM-synthesis pipeline for the
AI-assisted scientific coding workshop.

Pipeline: Stokes Q/U cube (FITS, frequency axis)
          -> lambda^2 per channel
          -> RM synthesis (Faraday dispersion function, FDF)
          -> peak Faraday depth (RM) map, uncertainty, intrinsic angle.
"""

from .conversions import freq_to_lambda_sq, polarization_angle
from .rmsynth import (
    rmsynth_1d,
    rmsynth_cube,
    rmsf,
    peak_rm,
    rmsynth_parameters,
    intrinsic_angle,
    fdf_noise,
    rm_uncertainty,
)
from .simulate import simulate_faraday_thin

__all__ = [
    "freq_to_lambda_sq",
    "polarization_angle",
    "rmsynth_1d",
    "rmsynth_cube",
    "rmsf",
    "peak_rm",
    "rmsynth_parameters",
    "intrinsic_angle",
    "fdf_noise",
    "rm_uncertainty",
    "simulate_faraday_thin",
]
