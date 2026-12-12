# Docstrings with units and shapes

**Lecture notes:** Section 6.6

## Purpose

Add documentation that states, for every argument and return value, its meaning, physical unit, type and array shape. A model writing documentation tends to describe what the code appears to do, using the most common unit for a quantity. "Frequency in MHz" is the typical result for code that expects hertz. This template asks the model to derive units from the code and to flag every case it could not determine.

## When to use

- After the code and its tests are final (documentation of changing code goes stale).
- When inheriting undocumented scientific code.

## Template

```text
Write NumPy-style docstrings for the functions below. Do not change any code.

Code: {functions}
Conventions: {conventions block}

For every parameter and return value give: meaning, unit, type and array
shape (with named axes such as (nchan, ny, nx)).

Determine each unit from the code itself (conversions, constants, how the
value is used), not from what is usual for the quantity. Where the code does
not determine a unit, write "UNIT UNDETERMINED" and list it at the end,
together with the line that would need to be checked.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Each stated unit agrees with the code (spot-check the conversions). | Documentation with the wrong unit causes the unit errors of Section 4.5. |
| "UNIT UNDETERMINED" appears where the code is genuinely ambiguous. | Its absence in ambiguous code means a unit was guessed. |
| No code was changed (`git diff` shows docstrings only). | Documentation tasks must not alter behaviour. |

## Worked example

```text
Write NumPy-style docstrings for the functions below. Do not change any code.

Code: {examples/buggy/bugs.py, function lambda_sq_bug, with the BUG comment
removed}
Conventions: (conventions block)

(requirements as in the template)
```

For this function the correct answer is "UNIT UNDETERMINED" for the input. The code divides the speed of light in m s⁻¹ by the input, so a correct result requires hertz. The parameter is named `freq_mhz`, however, and that contradiction must be reported, not resolved silently in either direction.
