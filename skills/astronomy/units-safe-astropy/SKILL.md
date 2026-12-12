---
name: units-safe-astropy
description: Make scientific Python code unit-safe with astropy.units. Require Quantities at public function boundaries, convert explicitly once to SI, reject unitless or incompatible input with clear errors, and return Quantities with stated units. Use when writing or porting functions that take or return physical quantities such as frequencies, wavelengths, flux densities or angles.
---

# Unit-safe code with astropy.units

A number carries no unit. A function that receives `1400` cannot know whether it means hertz or megahertz, and a wrong guess changes λ² by a factor of 10¹² without any error (lecture notes, Section 4.5). Requiring astropy Quantities at the boundary of a module turns this silent error into an immediate, explained one.

## Rules

1. **Quantities at the boundary.** Every public function that takes a physical quantity requires an `astropy.units.Quantity`. Plain numbers and arrays are rejected with `TypeError`. Never assume a unit for them.
2. **Explicit conversion, once.** Convert each input to the unit used internally with `.to(unit)` or `.to_value(unit)` at the start of the function. Inside, compute with plain floats for speed.
3. **Physical compatibility.** Let astropy raise `UnitConversionError` for incompatible units (a length passed as a frequency). Use equivalencies (`u.spectral()`) only when the function is documented to accept both.
4. **Value checks.** Reject physically impossible values (non-positive frequencies, negative widths) with `ValueError`, naming the argument.
5. **Quantities out.** Return Quantities in a documented unit, e.g. `.to(u.m**2)`. Never return a bare number for a physical quantity from a public function.
6. **Constants from astropy.** Use `astropy.constants` (e.g. `c`) rather than typed-in values. Do not mix unit-carrying constants with plain floats.
7. **Results unchanged.** When porting unitless code, the numerical results in SI must stay the same. Test this against the original.
8. **Document units.** Every parameter and return value in the docstring states its unit or unit type.

## Workflow

1. List every physical argument and return value, with its intended unit type.
2. Add the boundary checks (rules 1, 3, 4) and the conversions (rule 2).
3. Return Quantities (rule 5).
4. Write tests:
   - agreement with the original for input in several units (e.g. Hz, MHz, GHz)
   - rejection of plain numbers
   - rejection of incompatible units
   - rejection of impossible values
   - the unit of the output

## Files

- `references/patterns.md`: boundary patterns, common errors with Quantities, and performance notes.
- `eval/`: acceptance task, the unitless legacy function and the automated check.
