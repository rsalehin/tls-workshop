# Paper to code

**Lecture notes:** Section 3.4 · **Related skill:** `skills/general/paper-to-code`

## Purpose

Implement a method described in a publication without relying on the model's recollection of the paper. A model asked to implement "the method of Author (Year)" may reproduce a variant from a different paper, a later convention, or an equation with the wrong number. The model receives the relevant text and equations, and is asked to cite them line by line.

## When to use

- Implementing an algorithm from a paper.
- Checking whether existing code follows the paper it cites.

## Template

```text
Implement the method described in the excerpt below, from
{authors, year, journal, volume, page}.

Use only the equations and statements in the excerpt. If something needed
for the implementation is not in the excerpt, do not fill it in from memory:
list it under "Missing information" and stop.

Excerpt (verbatim, with equation numbers):
{paste the relevant paragraphs and equations}

Conventions of my code, which may differ from the paper:
{conventions block}
If the paper's conventions differ from mine, state the difference and how the
implementation accounts for it.

Deliver:
1. The code, with each line that implements an equation commented with the
   equation number.
2. A table: equation number, the equation, the implementing line(s).
3. "Missing information": anything you needed but did not find in the
   excerpt.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every equation number in the comments exists in the excerpt, and the cited equation matches the line. | Equation numbers recalled from memory are often wrong. |
| "Missing information" is not empty when the excerpt is incomplete. | An empty list for an incomplete excerpt means gaps were filled from memory. |
| Convention differences are stated explicitly. | Papers and codes differ in sign and normalisation conventions (Section 4.8). |
| The implementation reproduces a numerical result in the paper, if there is one. | The strongest available check. |

## Worked example

```text
Implement the method described in the excerpt below, from
Brentjens & de Bruyn (2005), A&A 441, 1217.

Use only the equations and statements in the excerpt. If something needed
for the implementation is not in the excerpt, do not fill it in from memory:
list it under "Missing information" and stop.

Excerpt (verbatim, with equation numbers):
{paste Section 3 of the paper, from the definition of the Faraday dispersion
function to the definition of the RMSF, including the definition of
lambda_0^2}

Conventions of my code, which may differ from the paper:
(conventions block from prompts/02-specification/conventions-block.md)
If the paper's conventions differ from mine, state the difference and how the
implementation accounts for it.

Deliver: (as in the template)
```

The excerpt must be copied from the paper by the user. This file deliberately does not reproduce it, both for copyright reasons and because the point of the exercise is to work from the source.
