# Deriving tolerances

A tolerance states how far a result may deviate from its expected value without indicating an error. It must be derived from the expected size of that deviation. A tolerance that is too wide accepts wrong results; one that is too narrow makes the test fail at random.

## Deterministic computations

For a computation without noise, the deviation comes from floating-point rounding and from approximations in the algorithm.

- **Rounding.** float64 has a relative precision of about 2.2 × 10⁻¹⁶. A sum of N terms accumulates a relative error of order N × 2.2 × 10⁻¹⁶ in the worst case, and much less in typical cases. For a few hundred terms, `rtol=1e-12` is a safe and still demanding bound.
- **Approximations.** If the algorithm approximates, derive the error of the approximation. For example, three-point parabolic interpolation of a peak is exact for a parabola. For a smooth peak sampled with spacing Δ, its error is small compared with Δ. Measure it once for the set-up in question, and set the tolerance a factor of a few above the measured value, while keeping it below the error that a plausible bug would cause.

## Noisy computations

If the input contains noise of known standard deviation, derive the expected error σ of the result. Then choose the tolerance k σ, with k set by the number of comparisons:

| Number of independent comparisons | k for a false-failure probability below about 0.1 % per test run |
|---|---|
| 1 | 3.3 |
| 100 | 4.4 |
| 1 000 | 4.9 |
| 10 000 | 5.3 |

These are Gaussian quantiles for a two-sided bound with a total false-failure probability of 0.1 %, divided over the number of comparisons. A test that compares every pixel of a 32 × 32 map therefore needs about 5 σ, not 3 σ.

## Statistical tests

When a test compares a quantity estimated from N random draws with a prediction (a mean, a standard deviation), include the sampling error of the estimate:

- the standard error of a mean is σ / √N;
- the relative standard error of a standard deviation estimated from N draws is about 1 / √(2(N − 1)), i.e. 4 % for N = 300.

Add any known approximation in the prediction itself. Example from the workshop: the RM uncertainty formula FWHM / (2 S/N) is approximate, so a ratio of measured to predicted scatter between 0.85 and 1.2 is required. That band is not a tolerance of 1 %.

## Writing it down

Put the derivation next to the assertion:

```python
# chi0 = chi(lambda0^2) - RM * lambda0^2, so its error is dominated by
# sigma_RM * lambda0^2 ~ 0.1 * 0.045 ~ 0.005 rad. Over 1024 pixels the
# largest deviation reaches ~4 sigma; 0.03 rad is a 6-sigma bound.
assert np.allclose(chi, 0.3, atol=0.03)
```
