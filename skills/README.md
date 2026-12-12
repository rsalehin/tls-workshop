# Skills library

Skills for AI coding agents. A skill is a folder with a `SKILL.md` file, which holds the instructions and states when to use them, plus optional `references/` and `scripts/`. An agent loads the skill when a task matches its description. The format follows the `SKILL.md` convention used by several agentic tools. Tools that expect another layout can be pointed at these files directly, or the text of `SKILL.md` can be pasted into a prompt.

Each skill has an acceptance task in `eval/`, consisting of:
- `task.md`: the task given to an agent and the acceptance criteria;
- `check.sh`: the automated part of the criteria;
- `fixtures/`: a known-good solution, which must be accepted, and plausible wrong solutions, which must be rejected.

`bash skills/check_skill_fixtures.sh` verifies all checks against their fixtures; CI runs it on every push. The results of agent runs with each skill are recorded in [EVALUATION.md](EVALUATION.md).

| Domain | Skill | What it enforces |
|---|---|---|
| general | [ground-truth-testing](general/ground-truth-testing/SKILL.md) | independent expected values, derived tolerances, mutation checks |
| general | [paper-to-code](general/paper-to-code/SKILL.md) | implementation from supplied equations only, cited line by line |
| astronomy | [units-safe-astropy](astronomy/units-safe-astropy/SKILL.md) | Quantities at boundaries, explicit conversion, rejection of unitless input |
| astronomy | [fits-wcs-handling](astronomy/fits-wcs-handling/SKILL.md) | WCS for all coordinates, axis order, spectral and STOKES axes |
| radio astronomy | [polarisation-conventions](radio-astronomy/polarisation-conventions/SKILL.md) | P = Q + iU, arctan2, IAU angle, RM sign, de-rotation |
| radio astronomy | [rm-synthesis](radio-astronomy/rm-synthesis/SKILL.md) | λ²₀, flags, peak finding, noise and uncertainty, channel width |

## Using a skill

- **Tools that support skills:** copy or link the skill folder into the tool's skills directory (see the tool's documentation).
- **Other tools:** paste the contents of `SKILL.md` at the start of the conversation, or reference it from `AGENTS.md`.

## Planned for later versions

Candidate skills for physics and astrophysics:
- dimensional analysis of formulae;
- convergence checks for numerical integration and differential equations;
- reproducibility of simulations (seeds, versions, provenance);
- statistical inference with explicit priors and likelihoods.
