# Traceback diagnosis

**Lecture notes:** Section 4.3

## Purpose

Diagnose a runtime error (a loud error) from a reduced, runnable example and its full traceback, and obtain an explanation before any change to the code. Several changes can make an error disappear, and they do not all compute the same thing.

## When to use

- A program stops with an exception whose cause is not immediately clear.

## Template

```text
I get the following error when running a minimal example. Do not rewrite the
code yet.

Code (complete and runnable):
{reduced example, a few lines}

Full traceback:
{the complete traceback, not only the last line}

Environment: Python {version}, {library} {version}, ...

1. Explain what the error message means for these specific arrays or
   objects, stating the shape, type or value of each one involved.
2. List the possible causes, most likely first.
3. For the most likely cause, propose the smallest change and state what the
   corrected expression computes, {axis by axis | step by step}.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The explanation names the concrete shapes or values from your example. | A generic explanation of the exception type does not diagnose this error. |
| The proposed change is small and its result is stated precisely. | A change that removes the error can compute something else (Section 4.3). |
| Run the corrected example, and check the output against the stated result. | The explanation is a claim; the run is the evidence. |

## Worked example

```text
I get the following error when running a minimal example. Do not rewrite the
code yet.

Code (complete and runnable):
{contents of examples/buggy/broadcast_error.py}

Full traceback:
{output of: python examples/buggy/broadcast_error.py}

Environment: Python 3.13, NumPy 2.5.

1. Explain what the error message means for these specific arrays, stating
   the shape of each array involved.
2. List the possible causes, most likely first.
3. For the most likely cause, propose the smallest change and state what the
   corrected expression computes, axis by axis.
```

A good answer identifies that `lambda_sq` of shape `(300,)` is aligned with the last axis of `rm_map`, of shape `(32, 64)`. It then proposes `lambda_sq[:, None, None]`, so that the product has shape `(300, 32, 64)` with frequency first. If it instead proposes `rm_map[..., None]`, the result has shape `(32, 64, 300)`, with the frequency axis last.
