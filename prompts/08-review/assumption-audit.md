# Assumption audit

**Lecture notes:** Section 8.3

## Purpose

Make explicit the mathematical and statistical assumptions on which code depends, and say for each whether it holds for the intended data. Code embodies assumptions that are rarely written down: Gaussian noise, independent channels, a thin source, an approximation that is valid only in a limit. AI-generated code inherits them from its training data, without the conditions under which they are valid.

## When to use

- Before applying code to data that differ from those it was developed for.
- When a result depends on an approximate formula (an uncertainty, a resolution, a detection threshold).

## Template

```text
List the mathematical and statistical assumptions on which the code below
depends. Do not change the code.

Code: {code or paths}
Intended data: {instrument, frequency range, number of channels, noise
properties, expected source structure}

For each assumption give:
1. the assumption, stated precisely;
2. where in the code it enters (line);
3. whether it holds for the intended data, and why;
4. the consequence if it does not hold (bias, underestimated error, ...);
5. a test or simulation that would show the size of the effect.

Include approximations taken from the literature, with their stated domain
of validity.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Approximations are identified as approximations, with their domain. | Formulas from papers are often quoted without their conditions. |
| Point 5 gives a concrete, runnable check for each important assumption. | It turns the audit into evidence. |
| Assumptions about the data (noise, structure) are separated from those about the code. | They are checked in different ways. |

## Worked example

```text
List the mathematical and statistical assumptions on which the code below
depends. Do not change the code.

Code: rmpipe/rmsynth.py, functions rmsynth_parameters and rm_uncertainty
Intended data: 1-2 GHz, 300 channels, Gaussian noise of equal variance in Q
and U, mostly Faraday-thin sources.

(points 1-5 as in the template)
```

Expected findings include the following:
- **FWHM approximation.** The formula 2√3/Δλ² is approximate. The tests measure an RMSF 9% wider for uniform λ² coverage, and 23% wider for this band.
- **Uncertainty formula.** FWHM/(2 S/N) assumes Gaussian noise, a Faraday-thin source and high S/N. The statistical test measures a scatter about 5% above it.
- **Channel-width limit.** φ_max = √3/δλ² uses the widest channel. The channel-averaged simulation shows the FDF peak falling to 0.91 at that limit.
