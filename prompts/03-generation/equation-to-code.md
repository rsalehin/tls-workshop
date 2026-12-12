# Equation to code

**Lecture notes:** Section 3.3

## Purpose

Translate a given equation into code exactly as written, and obtain a term-by-term account that makes the translation checkable. The equation is supplied in the prompt, not recalled by the model.

## When to use

- When the mathematics is settled and only its implementation is needed.
- When an implementation must be checked against an equation in a paper or in the notes.

## Template

```text
Implement the following equation exactly as written. Do not simplify,
rearrange or substitute a different form.

Equation:
{the equation, in LaTeX or plain text, with every symbol}

Symbols:
- {symbol}: {meaning}, {unit}, {array shape and corresponding argument name}
- ...

Function signature: {name(arguments in order, with defaults)}

Implementation constraints: {libraries, vectorisation, handling of invalid
values}

After the code, give a table with one row per factor or term of the
equation: the term, the line of code that implements it, and any change of
form (for example a sum written as a matrix product).
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every row of the table maps one term to one line, and nothing in the code is missing from the table. | Unmapped code is an unrequested change. |
| Signs, factors of 2 and of π, and reference values are present exactly once. | These are the elements most often lost or duplicated. |
| A change of form (sum → matrix product, loop → broadcast) is stated and has the same shape semantics. | Equivalent forms can still differ in axis order. |
| A known case gives the known value (run it). | The table shows intent; a run shows the result. |
| The signature is exactly the one requested. | Without a stated signature, models choose an argument order, often the order in which symbols were listed (observed in the evaluation). |

## Worked example

```text
Implement the following equation exactly as written. Do not simplify,
rearrange or substitute a different form.

Equation:
R(phi) = K * sum_j w_j * exp(-2i * phi * (lambda_j^2 - lambda_0^2)),
K = 1 / sum_j w_j,  lambda_0^2 = K * sum_j w_j * lambda_j^2

Symbols:
- phi: Faraday depth, rad m^-2, array of shape (nphi,), argument phi
- lambda_j^2: wavelength squared of channel j, m^2, shape (nchan,),
  argument lambda_sq
- w_j: channel weight, dimensionless, shape (nchan,), argument weights
  (default: all ones)
- R: rotation measure spread function, complex, shape (nphi,)

Function signature: rmsf(lambda_sq, phi, weights=None)

Implementation constraints: NumPy only; no Python loop over phi or channels.

After the code, give a table with one row per factor or term of the
equation: the term, the line of code that implements it, and any change of
form (for example a sum written as a matrix product).
```

Verification: for channels equally spaced in λ² with uniform weights, the result must equal sin(Nφd)/(N sin(φd)) to machine precision (`tests/test_analytical.py`). The repository implements R(φ) as `rmsf`, by passing P = 1 to `rmsynth_1d`.
