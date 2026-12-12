# RM-synthesis parameters and their accuracy

The values below are measured with the code in this repository; the tests that measure them are named in the last column.

| Quantity | Approximation | Measured | Test |
|---|---|---|---|
| RMSF FWHM, channels uniform in λ² (Δλ² = 0.0675 m²) | 2√3/Δλ² = 51.3 rad m⁻² | 56.0 rad m⁻² (+9%) | `tests/test_analytical.py` |
| RMSF FWHM, 1–2 GHz, 300 channels uniform in frequency | 51.4 rad m⁻² | 63.2 rad m⁻² (+23%) | measured with `rmsf` on a fine grid |
| RM uncertainty, Gaussian noise, S/N 15–60 | FWHM/(2 S/N) | measured scatter about 5% larger | `tests/test_statistics.py` |
| Largest detectable \|φ\|, 1–2 GHz, 300 channels | √3/δλ² ≈ 2900 rad m⁻² | FDF peak falls to 0.91 of p₀ at this \|φ\| (channel-averaged simulation) | `tests/test_bandwidth_depolarisation.py` |
| Peak interpolation error, 1 rad m⁻² grid, noise-free | — | < 1 × 10⁻⁴ rad m⁻² | `tests/test_ground_truth.py` |

## Why the FDF wings are not a noise estimate

For a source of peak amplitude p₀, the RMSF sidelobes remain at about 5% of p₀ several hundred rad m⁻² from the peak. This holds for 1–2 GHz with 300 channels. With σ_F = 0.004 (σ_QU = 0.05, 128 channels), the sidelobes of a source with p₀ = 1 are an order of magnitude above the noise. A noise estimate from the wings is therefore set by the source, not by the noise, for every source brighter than a few times the noise.
