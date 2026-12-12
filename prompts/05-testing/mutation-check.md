# Mutation check

**Lecture notes:** Section 5.10 · **Related skill:** `skills/general/ground-truth-testing` (script `scripts/mutation_check.py`)

## Purpose

Show that a test suite can fail. A mutation is a small, plausible error deliberately introduced into the code, such as a flipped sign, a removed term or an index changed by one. If no test fails for a mutation, the suite cannot detect that kind of error.

## When to use

- After writing or receiving a test suite, before relying on it.
- When a review (`review-ai-written-tests.md`) suggests that tests may be weak.

## Template

```text
Propose mutations for the function below, to test the test suite.

Function: {function}
Conventions: {conventions block}

For each mutation give:
1. the exact original text and the exact replacement (one line each, so that
   they can be applied by search and replace);
2. the kind of error it represents (sign/convention, missing term, index,
   unit, missing-value handling, numerical);
3. the physical consequence (e.g. "every RM has the wrong sign").

Propose {five} mutations, covering at least three different kinds. Each
mutation must still produce runnable code.
```

Then apply the mutations and run the tests. The script in the related skill does this automatically:

```bash
python skills/general/ground-truth-testing/scripts/mutation_check.py \
    --module {module path} --mutations {mutations.json} --tests {test file}
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Each mutation is plausible: a mistake a person or a model could make. | Implausible mutations give false confidence. |
| The original text occurs exactly once in the module. | Otherwise the replacement is ambiguous; the script refuses it. |
| Mutations that survive (no test fails) are followed by a new test. | A surviving mutation marks a gap in the test suite. |

## Worked example

```text
Propose mutations for the function below, to test the test suite.

Function: {peak_rm from rmpipe/rmsynth.py}
Conventions: phi in rad m^-2 on a uniform grid; parabolic interpolation
through the peak and its two neighbours; no extrapolation at the grid edges.

(items 1-3 as in the template)

Propose five mutations, covering at least three different kinds.
```

Two of the mutations used in the workshop are in `skills/general/ground-truth-testing/eval/mutations.json`: removing the interpolation, and reversing the sign of the interpolation offset. Flipping the kernel sign in `rmsynth_1d` (the mutation shown in the notes) makes seven of the repository's fast tests fail.
