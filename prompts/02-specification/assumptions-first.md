# Assumptions first

**Lecture notes:** Section 2.7

## Purpose

Ask an AI tool to state its understanding of a task, the assumptions it would make, and how the result could be verified, *before* it writes any code. A misunderstanding found in a list of assumptions costs a sentence to correct; the same misunderstanding found in finished code costs a review, a rewrite and a retest.

## When to use

- Before any non-trivial generation task, especially one involving physics, statistics or data formats.
- When the task description is long or was written for a human reader and may contain implicit knowledge.

## Template

```text
{task description}

Do not write code yet. First answer the following, briefly:
1. Restate the task in your own words, including the quantity computed and
   its unit.
2. List every assumption you would make (conventions, units, data layout,
   treatment of missing or invalid data, numerical precision, edge cases).
   Mark each one as "stated in the task" or "my assumption".
3. List the questions whose answers would change the implementation.
4. Describe how the result could be verified independently of the code:
   an analytical result, a simulation with known parameters, or an
   independent implementation.

I will confirm or correct these points before you write the code.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Items marked "my assumption" are correct, or you correct them. | These are exactly the decisions the model would otherwise make silently. |
| The questions in point 3 are answered before code is requested. | Unanswered questions become defaults. |
| The verification in point 4 is truly independent of the implementation. | A verification that reuses the implementation checks nothing. |
| The restatement uses your quantities and units. | A different unit in the restatement predicts a unit error in the code. |

## Worked example

Applied to the intrinsic polarisation angle (reference: `intrinsic_angle` in `rmpipe/rmsynth.py`):

```text
Write a function that returns the intrinsic polarisation angle chi0 of a
Faraday-thin source, given its Q and U spectra, the lambda^2 of each channel,
and the rotation measure found by RM synthesis.

Do not write code yet. First answer the following, briefly:
1. Restate the task in your own words, including the quantity computed and
   its unit.
2. List every assumption you would make (conventions, units, data layout,
   treatment of missing or invalid data, numerical precision, edge cases).
   Mark each one as "stated in the task" or "my assumption".
3. List the questions whose answers would change the implementation.
4. Describe how the result could be verified independently of the code:
   an analytical result, a simulation with known parameters, or an
   independent implementation.

I will confirm or correct these points before you write the code.
```

The decisive point is whether the answer notices that the phase of F at the peak refers to the reference value λ²₀ used in the FDF. It should then ask for that value or assume it, and so de-rotate with χ₀ = ½ arg F − RM λ²₀. An answer that does not mention λ²₀ would produce the error of bug B7 (Section 4.8).
