---
name: paper-to-code
description: Implement a method from a scientific publication using only the equations and statements supplied from that publication, citing each equation in the code, stating convention differences, and listing missing information instead of filling it from memory. Use when asked to implement an algorithm "from a paper" or to check code against the paper it cites.
---

# Implementing a method from a paper

A model asked to implement "the method of Author (Year)" draws on whatever it has seen about that method. That may be a later variant, a different convention, or an equation with the wrong number. This skill restricts the implementation to the text supplied, and makes the correspondence between equations and code checkable line by line.

## Rules

1. **Supplied text only.** Use only equations and statements from the excerpt supplied by the user. Never complete an equation, a definition or a default from memory.
2. **Ask for missing text.** If the excerpt is not supplied, ask for it. Do not proceed with a recalled version of the paper.
3. **Missing information.** If something needed for the implementation is not in the excerpt (a default value, a normalisation, the treatment of an edge case), list it under *Missing information*. Then either stop, or proceed with an assumption that is explicitly marked as such in the code and the report.
4. **Cite every equation.** Each line that implements an equation carries a comment with the equation number from the excerpt, e.g. `# Eq. (3)`.
5. **Compare conventions.** Compare the paper's conventions (signs, angle definitions, units, normalisation, Fourier sign) with the project's conventions (`AGENTS.md` or the conventions block). State every difference and how the implementation handles it.
6. **No unrequested simplification.** Implement equations as written. A change of form, such as a sum written as a matrix product, is allowed, but it must be stated in the report and must not change the result.

## Workflow

1. Read the excerpt and list its equations with their numbers.
2. Read the project's conventions. Write the convention comparison (rule 5).
3. List missing information (rule 3). If any item would change the result, stop and ask.
4. Implement, citing equations (rule 4).
5. Verify against an independent result: a numerical value or figure in the paper, an analytical special case, or a direct evaluation of the equation on a small input.
6. Report:
   - a table of equation, implementing lines and any change of form
   - the convention comparison
   - missing information and the assumptions made
   - the verification and its result

## Files

- `references/checklist.md`: the conventions that most often differ between papers and codes in radio polarimetry and related fields.
- `eval/`: acceptance task, excerpt and automated check.
