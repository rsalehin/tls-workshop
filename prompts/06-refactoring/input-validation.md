# Input validation

**Lecture notes:** Sections 4.5 and 6.7 · **Related skill:** `skills/astronomy/units-safe-astropy`

## Purpose

Validate inputs at the boundary of a module, where data enter the code, so that wrong input fails immediately with a clear message. Without validation, a wrong value propagates silently into a NaN or an implausible result several functions later.

## When to use

- For every public function that receives data from files, users or other packages.

## Template

```text
Add input validation to the function below. Do not change what it computes
for valid input.

Function: {function}

Valid input:
- {argument}: {type}; {unit, if physical}; {shape}; {value range}; {meaning
  of special values such as NaN}
- ...

Requirements:
- Reject invalid input with TypeError (wrong type or missing unit),
  astropy.units.UnitConversionError (incompatible unit) or ValueError (wrong
  shape or value), each with a message that names the argument and states
  what was expected.
- Validate once, at the start; do not scatter checks through the
  computation.
- Write one test per rejected case with pytest.raises(..., match=...).
- Confirm that all existing tests still pass.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every rejected case has a test that checks the message. | Untested validation tends to break unnoticed. |
| Valid input gives exactly the previous results. | Validation must not alter the computation. |
| Physical inputs require units; plain numbers are rejected, not assumed to be in some unit. | Assuming a unit re-creates the silent error. |

## Worked example

```text
Add input validation to the function below. Do not change what it computes
for valid input.

Function: freq_to_lambda_sq (accepts plain floats and assumes Hz)

Valid input:
- freq: astropy Quantity with a frequency unit; any shape; strictly
  positive values.

(requirements as in the template)
```

The reference is `freq_to_lambda_sq` in `rmpipe/conversions.py`, with its tests in `tests/test_conversions.py`. `examples/buggy/unit_errors.py` shows the resulting error messages.
