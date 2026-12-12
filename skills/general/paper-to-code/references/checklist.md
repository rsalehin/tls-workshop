# Conventions that differ between papers and codes

Check each item against the excerpt and against the project's conventions before implementing.

| Item | Typical variants | Consequence of a mismatch |
|---|---|---|
| Sign of the Fourier kernel | exp(−2iφλ²) vs exp(+2iφλ²) | Sign of every recovered Faraday depth reversed |
| Definition of the complex quantity | P = Q + iU vs P = Q − iU | Same as above |
| Angle convention | IAU (north through east) vs the convention used in some cosmology software (sign of U reversed) | Angles mirrored |
| Reference value | λ²₀ = weighted mean, unweighted mean, or 0 | Phase of F and derived angles shifted |
| Normalisation | K = 1/Σw vs 1/N vs none | Amplitudes scaled |
| Units | rad m⁻² vs rad cm⁻²; Hz vs MHz; Jy vs mJy | Results wrong by powers of ten |
| Factor of 2 | χ vs 2χ in exponents | Angles or depths off by a factor 2 |
| Approximations | Formulas valid only in a limit (high S/N, narrow channels, thin source) | Results biased outside that limit |
| Equation numbering | Numbers differ between preprint and journal versions | Citations in code point to the wrong equation |

When an excerpt does not settle an item, it belongs under *Missing information*.
