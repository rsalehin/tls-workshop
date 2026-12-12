---
name: rm-synthesis
description: Implement, extend or review RM synthesis (Brentjens & de Bruyn 2005) for radio polarisation data. Covers the weighted reference wavelength, flagged channels, the RMSF and its parameters, sub-grid peak finding, de-rotation to the intrinsic angle, noise and uncertainty, and the limits set by channel width. Every step is validated against simulated sources. Use when writing or modifying code that computes Faraday dispersion functions, rotation measures or their uncertainties.
---

# RM synthesis

RM synthesis turns Q and U spectra into a Faraday dispersion function F(φ), whose peaks give rotation measures. Each step has a characteristic failure that produces plausible numbers (lecture notes, Chapters 4 and 5). This skill fixes the correct form of each step and the test that guards it.

## Definitions (conventions of this repository)

- P = Q + iU; Faraday-thin source P = p₀ exp[2i(χ₀ + φλ²)].
- F(φ) = K Σⱼ wⱼ Pⱼ exp[−2iφ(λ²ⱼ − λ²₀)], K = 1/Σⱼ wⱼ, λ²₀ = K Σⱼ wⱼ λ²ⱼ over the *valid* channels.
- RMSF R(φ): the same sum with Pⱼ = 1.
- Noise in Re F and Im F: σ_F = √(Σ wⱼ² σⱼ²) / Σ wⱼ, i.e. σ/√N for uniform weights.
- Uncertainty: σ_RM ≈ FWHM / (2 S/N), with S/N = |F(peak)| / σ_F.
- Intrinsic angle: χ₀ = ½ arg F(RM) − RM λ²₀.

## Rules

1. **Valid channels.** Exclude flagged channels (NaN in Q, U or λ², or zero weight) from every sum and from λ²₀. A fully flagged spectrum returns NaN, never zero.
2. **Reference wavelength.** Compute λ²₀ from the same channels and weights as F. Use that λ²₀ for de-rotation.
3. **Vectorise.** Build the kernel as an `(nphi, nchan)` array and use a matrix product; write the shape of every array in a comment.
4. **Peak finding.** Interpolate a parabola through the peak sample and its neighbours. Do not interpolate at the edges of the φ grid. Return NaN for all-NaN input.
5. **Noise from the input, not from the FDF wings.** Take σ_QU as an input, or estimate it from the Q/U spectra or from off-source pixels. Do not estimate it from the outer FDF of the same pixel: the RMSF sidelobes of a bright source dominate there, and the noise and the RM uncertainty are then overestimated.
6. **Parameters with their limits.** The FWHM ≈ 2√3/Δλ², the largest scale ≈ π/λ²_min and |φ|_max ≈ √3/δλ² are approximations. The measured RMSF is wider for realistic coverage: 9–23% for the set-ups in this repository. Report them as approximations.
7. **Channel width.** Near |φ|_max, channels depolarise. Validate with a channel-averaged simulation (`simulate_faraday_thin(..., channel_width=...)`), not only with the point-frequency model.
8. **Tests.** Every new function gets a ground-truth test with a simulated source of known RM (both signs) and χ₀, and an edge-case test for flagged data (see `skills/general/ground-truth-testing`).

## Workflow

1. Restate the task in terms of the definitions above, and list what is not covered by them.
2. Implement using the existing functions in `rmpipe/rmsynth.py` where possible: `rmsynth_1d`, `rmsynth_cube`, `peak_rm`, `intrinsic_angle`, `rmsynth_parameters`, `fdf_noise`, `rm_uncertainty`.
3. Test against simulation (rule 8), including at least one statistical test of the uncertainty over many noise realisations.
4. Run the full test suite; do not modify existing tests.

## Files

- `references/parameters.md`: the RM-synthesis parameters, their approximations, and the values measured in this repository.
- `eval/`: acceptance task and automated check.
