# Polarisation conventions across communities

## Angle convention

The IAU convention measures the polarisation angle from north towards east. With Stokes parameters defined accordingly, χ = ½ arctan2(U, Q). Some cosmic-microwave-background software uses a convention in which U has the opposite sign. Data from such sources must be converted (U → −U) on input, or every angle is mirrored.

## Faraday rotation sign

The rotation measure RM = 0.812 ∫ nₑ B∥ dl rad m⁻² (nₑ in cm⁻³, B∥ in μG, dl in pc) is positive for a line-of-sight field component pointing towards the observer. With χ(λ²) = χ₀ + RM λ² and P = Q + iU, a positive RM makes P rotate anticlockwise in the (Q, U) plane as λ² increases. An RM-synthesis kernel exp[−2iφ(λ² − λ²₀)] then places the peak of the FDF at φ = +RM.

## Quick self-test

A convention check needs a few lines:

```python
import numpy as np
lam2 = np.linspace(0.02, 0.09, 200)
chi0, rm = 0.3, 50.0
p = np.exp(2j * (chi0 + rm * lam2))          # P = Q + iU of a known source
q, u = p.real, p.imag
assert np.isclose(0.5 * np.arctan2(u[0], q[0]), (chi0 + rm * lam2[0] + np.pi / 2) % np.pi - np.pi / 2)
# De-rotation to lambda^2 = 0 recovers chi0:
chi_est = 0.5 * np.angle(np.mean(p * np.exp(-2j * rm * lam2)))
assert np.isclose(chi_est, chi0)
```

## Quadrants

| Q | U | χ = ½ arctan2(U, Q) | ½ arctan(U/Q) |
|---|---|---|---|
| +1 | 0 | 0 | 0 |
| 0 | +1 | +π/4 | division by zero |
| −1 | +0.1 | ≈ +1.52 | ≈ −0.05 (wrong) |
| −1 | 0 | +π/2 | 0 (wrong) |
| 0 | −1 | −π/4 | division by zero |
