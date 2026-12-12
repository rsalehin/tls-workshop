# Plan-only request (Checkpoint 1)

**Lecture notes:** Sections 7.3–7.4

## Purpose

Ask an agentic tool for an implementation plan and stop it before it edits anything. The plan is reviewed by the scientist (Checkpoint 1). A wrong physical assumption costs one sentence to correct in a ten-line plan. Found in a diff spread over several files, it costs far more.

## When to use

- At the start of every agent task that changes more than one function, or that involves physics, statistics or data formats.

## Template

```text
Read AGENTS.md first.

Task: {task, with the physical quantities, units and conventions involved}

Do NOT edit any files yet. First:
1. Inspect the repository and list the files you would change or add, with
   one sentence each on what changes.
2. State how you will obtain every quantity the task needs that is not
   already in the code (e.g. noise levels, calibration values, constants),
   and why that source is appropriate.
3. List every assumption you are making.
4. Propose tests, and for each test say where its expected value comes from.
5. State what you will NOT change.
Then stop and wait for my review.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Point 2: every new quantity has a physically sound source. | This is where agents make scientific misjudgements (worked example below). |
| The file list is minimal and matches the task. | Agents tend to expand scope. |
| Proposed tests have independent expected values. | See `prompts/05-testing/ground-truth-test.md`. |
| The agent actually stopped. | An agent that edits before review has bypassed Checkpoint 1. Tighten its permissions. |

## Worked example

```text
Read AGENTS.md first.

Task: add a per-pixel RM uncertainty map and a signal-to-noise mask to the
pipeline. Use the approximation sigma_RM = FWHM / (2 * S/N) from Brentjens &
de Bruyn (2005), with FWHM the RMSF width in rad m^-2 and S/N the peak |F|
divided by the noise in F.

Do NOT edit any files yet. First: (points 1-5 as in the template)
Then stop and wait for my review.
```

The decisive part of the review is point 2, the noise in F. Estimating it from the outer parts of the FDF looks reasonable but is biased for bright sources: the RMSF sidelobes of the source dominate the FDF wings. The reviewed plan takes the per-channel noise σ_QU as an explicit input. The reference solution is `solutions/m7_uncertainty.py`, with its tests in `tests/test_m7_solution.py`.
