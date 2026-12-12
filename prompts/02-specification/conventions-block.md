# Conventions block

**Lecture notes:** Sections 2.2 and 4.8 · **Related skill:** `skills/radio-astronomy/polarisation-conventions`

## Purpose

A reusable block of text that states a project's physical and numerical conventions. It is pasted at the top of any prompt that touches the project's physics, or kept in the instruction file (`AGENTS.md`), which agentic tools read automatically. Conventions stated once, in one place, cannot drift between prompts.

## When to use

- At the start of every session with a browser chat or IDE assistant that does not read the instruction file.
- In any review or audit prompt (`silent-error-audit.md`, `scientific-code-review.md`): a review can only check what it knows.

## Template

```text
Project conventions (apply to every line of code you write or review):

Physics
- {definition of the main complex or vector quantity}
- {angle definition and zero point, e.g. IAU: from north through east}
- {model of the signal, with the sign of every exponent}
- {sign meaning of key parameters, e.g. positive RM = field towards observer}
- {reference quantities, e.g. lambda0^2 = weighted mean of lambda^2}

Units
- {unit of each physical input and output, and where conversions happen}

Arrays
- {axis order of multi-dimensional data, e.g. (nchan, ny, nx)}
- {how missing or flagged data are represented}

Numerics
- {precision of computation, e.g. float64 internally}
- {random numbers: numpy.random.default_rng(seed)}
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Each convention is a single, testable statement. | "Use the usual convention" cannot be checked. |
| Every exponent and every sign is written out. | Sign conventions are the most frequent silent errors (Section 4.8). |
| The block agrees with `AGENTS.md` and the docstrings. | Two different statements of the same convention are worse than none. |

## Worked example

The conventions block of this repository:

```text
Project conventions (apply to every line of code you write or review):

Physics
- Complex polarisation P = Q + iU.
- Polarisation angle chi = 0.5 * arctan2(U, Q), IAU convention (measured from
  north through east).
- Faraday-thin source: P = p0 * exp(2i (chi0 + phi * lambda^2)); a positive
  Faraday depth makes the angle increase with lambda^2, and corresponds to a
  line-of-sight magnetic field pointing towards the observer.
- FDF kernel: exp(-2i * phi * (lambda^2 - lambda0^2)), lambda0^2 = weighted
  mean of lambda^2 over the channels actually used.

Units
- Frequencies enter as astropy Quantities; lambda^2 in m^2; phi in rad m^-2;
  flux densities in Jy/beam. Conversion to plain SI floats happens once, at
  the public function boundary.

Arrays
- Cubes have shape (nchan, ny, nx), as NumPy reads FITS files.
- Flagged values are NaN and are excluded explicitly, never summed.

Numerics
- Compute in float64; convert FITS data (float32, big-endian) on input.
- Random numbers from numpy.random.default_rng(seed) with a fixed seed.
```
