# Prompt library

Prompt templates for AI-assisted scientific coding, organised by the sections of the lecture notes. Every template has five parts:
- **Purpose**
- **When to use**
- **Template**, with `{placeholders}`
- **What to check in the output**
- **Worked example**, applied to the RM-synthesis pipeline in this repository

The templates are tool-neutral. They work in a browser chat, an IDE assistant or an agentic tool. For an agentic tool, add "Read AGENTS.md first" at the top.

The evaluation of every worked example, run in a fresh AI session and scored against the template's checks, is recorded in [EVALUATION.md](EVALUATION.md).

| Section | Template | Use it to |
|---|---|---|
| 2 Specification | [scientific-function-spec](02-specification/scientific-function-spec.md) | specify a function completely before it is written |
| | [conventions-block](02-specification/conventions-block.md) | state a project's conventions once, for every prompt |
| | [assumptions-first](02-specification/assumptions-first.md) | obtain the model's assumptions before any code |
| | [decompose-task](02-specification/decompose-task.md) | split a pipeline into separately verifiable steps |
| 3 Generation | [equation-to-code](03-generation/equation-to-code.md) | implement a given equation with a term-by-term account |
| | [paper-to-code](03-generation/paper-to-code.md) | implement a method from a supplied excerpt, not from memory |
| | [pseudocode-to-code](03-generation/pseudocode-to-code.md) | translate pseudocode and mark every deviation |
| | [extend-existing-code](03-generation/extend-existing-code.md) | add one capability without changing existing behaviour |
| | [legacy-translation](03-generation/legacy-translation.md) | port IDL, Fortran or MATLAB and verify numerically |
| | [visualisation-spec](03-generation/visualisation-spec.md) | specify a figure by content, units and conventions |
| | [use-pasted-documentation](03-generation/use-pasted-documentation.md) | restrict a model to the documented API of the installed version |
| 4 Debugging | [traceback-diagnosis](04-debugging/traceback-diagnosis.md) | diagnose a runtime error before changing code |
| | [minimal-repro-hypotheses](04-debugging/minimal-repro-hypotheses.md) | obtain ranked causes and experiments for a silent error |
| | [silent-error-audit](04-debugging/silent-error-audit.md) | check code line by line against stated conventions |
| 5 Testing | [ground-truth-test](05-testing/ground-truth-test.md) | obtain tests with independent expected values |
| | [edge-case-tests](05-testing/edge-case-tests.md) | test zero signal, flags and other boundaries |
| | [property-based-tests](05-testing/property-based-tests.md) | state properties over a whole parameter range |
| | [review-ai-written-tests](05-testing/review-ai-written-tests.md) | find tests that cannot fail |
| | [mutation-check](05-testing/mutation-check.md) | show that a test suite detects plausible errors |
| 6 Refactoring | [vectorise-with-shapes](06-refactoring/vectorise-with-shapes.md) | replace loops by array operations, with shape comments |
| | [block-processing](06-refactoring/block-processing.md) | process data larger than memory |
| | [docstrings-with-units](06-refactoring/docstrings-with-units.md) | document units derived from the code, not guessed |
| | [input-validation](06-refactoring/input-validation.md) | reject wrong input at the module boundary |
| | [reproducibility-audit](06-refactoring/reproducibility-audit.md) | check seeds, versions, commands and provenance |
| 7 Agentic | [plan-only-request](07-agentic/plan-only-request.md) | obtain a plan and stop the agent (Checkpoint 1) |
| | [diff-review](07-agentic/diff-review.md) | review an agent's change from the evidence (Checkpoint 2) |
| | [hpc-batch-script](07-agentic/hpc-batch-script.md) | generate a Slurm script without invented cluster values |
| 8 Review | [scientific-code-review](08-review/scientific-code-review.md) | review physics, units, shapes, missing data, numerics, tests |
| | [assumption-audit](08-review/assumption-audit.md) | make mathematical and statistical assumptions explicit |
