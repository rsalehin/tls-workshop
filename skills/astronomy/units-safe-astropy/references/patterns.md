# Patterns for unit-safe functions

## Boundary pattern

```python
import numpy as np
import astropy.units as u
from astropy.constants import c


def lambda_sq(freq):
    """Wavelength squared for frequencies `freq` (Quantity, frequency)."""
    if not isinstance(freq, u.Quantity):
        raise TypeError("freq must be an astropy Quantity, e.g. freq * u.Hz")
    nu = freq.to_value(u.Hz)  # raises UnitConversionError for non-frequency
    if np.any(nu <= 0):
        raise ValueError("freq must be strictly positive")
    return ((c.to_value(u.m / u.s) / nu) ** 2) * u.m**2
```

## Common errors

| Error | Example | Why it is wrong |
|---|---|---|
| Using `.value` without converting | `freq.value` when `freq` is in MHz | `.value` returns the number in whatever unit the Quantity has |
| Converting a unitless array | `(arr * u.Hz)` inside the function | This assumes the unit; the caller's MHz becomes Hz |
| Comparing Quantities with floats | `freq > 0` | Raises or behaves unexpectedly for some units; compare `freq.to_value(u.Hz) > 0` |
| Typed-in constants | `C = 3e8` | Imprecise, and loses the unit |
| Returning `.value` | `return l2.value` | The caller cannot know the unit |

## Performance

Quantity arithmetic is slower than plain NumPy arithmetic. Convert once at the boundary, compute with `float64` arrays inside, and attach the unit only to the result. For large arrays, `.to_value(unit)` avoids creating an intermediate Quantity.

## Equivalencies

`u.spectral()` converts between frequency, wavelength and energy. Accept it only when the function's documentation says so, for example `freq.to(u.Hz, equivalencies=u.spectral())` for a function that accepts frequencies or wavelengths. Otherwise a wavelength passed by mistake is converted silently.
