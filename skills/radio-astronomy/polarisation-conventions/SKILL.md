---
name: polarisation-conventions
description: Write and review code for linear polarisation (Stokes Q and U, polarisation angle, Faraday rotation) so that it follows explicitly stated conventions. These cover P = Q + iU, the two-argument arctangent, the IAU angle convention, the sign of the rotation measure and the reference wavelength used for de-rotation. Every convention is stated in the docstring and checked against a simulated source. Use when code computes polarisation angles, complex polarisation, Faraday rotation or de-rotated angles, or when auditing such code.
---

# Polarisation conventions

Errors in polarisation code are mostly convention errors. The code runs, the numbers are plausible, and the result is correct for a different convention (lecture notes, Section 4.8). Reading the code does not reveal such errors unless the convention is known, so this skill states the conventions and tests them.

## Conventions (this repository; adapt only if the project states otherwise)

| Item | Convention |
|---|---|
| Complex polarisation | P = Q + iU |
| Polarisation angle | χ = ½ arctan2(U, Q), range (−π/2, π/2] |
| Angle zero point and direction | IAU: measured from north through east |
| Faraday rotation | χ(λ²) = χ₀ + RM λ²; P = p₀ exp[2i(χ₀ + φλ²)] |
| Sign of RM | positive RM: line-of-sight magnetic field towards the observer |
| RM-synthesis kernel | exp[−2iφ(λ² − λ²₀)] |
| De-rotation | χ₀ = ½ arg F(RM) − RM λ²₀, where λ²₀ is the reference value used in F |
| Angles modulo π | wrap results into (−π/2, π/2] |

## Rules

1. **Two-argument arctangent.** Always compute angles as `0.5 * np.arctan2(U, Q)`. Never use `np.arctan(U / Q)`: it loses the quadrant when Q < 0 and divides by zero when Q = 0.
2. **One definition of P.** Build complex polarisation only as `Q + 1j * U`, in one place, and reuse it.
3. **Signs in docstrings.** Every function that involves Faraday rotation states the sign of its exponent and the meaning of a positive RM.
4. **Reference wavelength.** Any angle derived from the phase of an FDF is referred back from λ²₀ to λ² = 0, using the same λ²₀ as the FDF.
5. **Wrapping.** Wrap angles into (−π/2, π/2] before returning or comparing them.
6. **Foreign data.** Data or code from other sources may use other conventions. Some cosmology software, for example, uses a U of opposite sign to the IAU convention. Identify the convention of every input, and convert once on input.
7. **Test with a known source.** Test with a simulated source of known χ₀ and both signs of RM, and with angles in all four quadrants of the (Q, U) plane.

## Workflow

1. State the conventions above, or the project's, in the module docstring.
2. Implement P, χ and the rotation in single, reused functions (rules 1–5).
3. Write the tests of rule 7.
4. When auditing existing code, use `prompts/04-debugging/silent-error-audit.md` with the table above. Confirm every finding with a simulated source.

## Files

- `references/conventions.md`: why conventions differ between communities, and how to convert.
- `eval/`: acceptance task and automated check.
