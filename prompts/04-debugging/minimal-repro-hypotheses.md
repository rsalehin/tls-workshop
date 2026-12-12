# Minimal reproduction and ranked hypotheses

**Lecture notes:** Section 4.2

## Purpose

Investigate a silent error: code that runs and returns a wrong value. The AI tool receives a reduced example, the observed and expected values and the conventions, and is asked for ranked causes with experiments that confirm or exclude each one, not for a fix. A request for a fix invites a change that hides the symptom.

## When to use

- A result disagrees with an expectation (a simulation, a known source, a previous version) and the cause is not clear.

## Template

```text
The function below runs without error but returns a wrong value.

Function:
{function}

Input: {exact input, including the random seed if any}
Observed: {value}
Expected: {value}, because {source of the expectation: simulation
parameters, analytical result, earlier validated version}

Conventions: {conventions block}

List the possible causes of this discrepancy, most likely first. For each,
describe one experiment that would confirm or exclude it, and what result
each outcome would give. Do not propose a fix yet.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Each hypothesis comes with a concrete experiment and the expected outcomes. | Without an experiment, a hypothesis cannot be tested, only believed. |
| The list includes conventions (signs, references, units), not only programming errors. | Silent scientific errors are usually convention errors (Section 4.8). |
| No fix is proposed. | The cause is not yet known. |
| You run the experiments yourself, one at a time. | The method's value comes from the test step (Figure 4.1). |

## Worked example

```text
The function below runs without error but returns a wrong value.

Function:
{rmsynth_bug_sign from examples/buggy/bugs.py, without the BUG comment}

Input: a simulated Faraday-thin source, P = p0 exp[2i(chi0 + phi lambda^2)],
with p0 = 1, chi0 = 0.3 rad, RM = +123.4 rad m^-2, 300 channels between 1 and
2 GHz, no noise; phi grid -1000 ... 1000 rad m^-2 in steps of 1.
Observed: the FDF peaks at phi = -123.4 rad m^-2.
Expected: a peak at phi = +123.4 rad m^-2, because that is the simulated RM.

Conventions: P = Q + iU; the FDF kernel is exp[-2i phi (lambda^2 - lambda0^2)].

List the possible causes of this discrepancy, most likely first. For each,
describe one experiment that would confirm or exclude it, and what result
each outcome would give. Do not propose a fix yet.
```

A good first hypothesis is the sign of the kernel exponent. The experiment: simulate RM = −50 and check whether the peak appears at +50, which confirms a sign inversion. Other hypotheses worth listing: Q and U swapped, or U negated (P = Q − iU).
