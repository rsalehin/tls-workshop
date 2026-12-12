# Evaluation of the skills library

Each skill was given to a coding agent together with the task in its `eval/task.md`, on a copy of the repository from which the prompts, the other skills, the notes and the solutions had been removed. The agent's code was then checked in two ways: automatically, by the skill's `eval/check.sh`, which runs `eval/acceptance_test.py` against the agent's code; and by reading it against the rules in the skill's `SKILL.md`. The acceptance tests themselves are checked in CI by `skills/check_skill_fixtures.sh`, which requires every `good_*` fixture to pass and every `bad_*` fixture to fail.

All six skills pass. In two cases the first run failed because the acceptance test was wrong, not the agent's code; the tests were corrected and the fixtures rerun. Three runs produced findings about the repository itself, given under each skill.

## general/ground-truth-testing

**Automated.** accepted (original passes; both mutants detected).

**Review.** 12 tests; every expected value from an analytical function (parabola, Gaussian) or a hand calculation with the arithmetic shown; tolerances derived (rounding for exact cases; measured interpolation error x5 for the Gaussian); asymmetric cases (+-RM); cube shape (41, 5, 3) with distinct axes; the agent ran its own 11 mutations (all detected) and reported a table of sources, tolerances and mutants; named untested cases.

**Side finding.** peak_rm returned (NaN, NaN) when a sample next to the peak is NaN. Confirmed and fixed: the grid sample is returned without interpolation; test added.

**Result.** PASS

## general/paper-to-code

**Automated.** 3/3 passed (Dirichlet kernel, direct evaluation with weights, default weights)

**Review.** every implementing line cites its equation (5 citations); convention comparison table present (no differences); "Missing information" present (zero-sum weights, negative weights, NaN, shapes), each handled by ValueError and marked ASSUMPTION; verification against loops, a closed form for two channels, and symmetry R(-phi) = conj R(phi).

**Result.** PASS

## astronomy/units-safe-astropy

**Automated.** 8/9 at first; the failure was a zero channel width, which the agent allowed. The skill only requires rejecting negative widths, so the acceptance test was stricter than the skill; test aligned with the skill (negative width), then 9/9.

**Review.** Quantities required at the boundary (TypeError for plain numbers, no unit assumed); one conversion with .to_value(u.Hz); u.spectral() deliberately not used; constants from astropy.constants; docstring states units; 23 own tests, including a hand calculation.

**Result.** PASS (after correcting the acceptance test)

## astronomy/fits-wcs-handling

**Automated.** 2/3 at first; the failure came from the acceptance test writing two maps to the same file while the agent's write_map refuses to overwrite by default (a safe choice). Test changed to use separate files, then 3/3.

**Review.** spectral axis found by type (wcs.wcs.spec), WCS used for all coordinates, no CRVAL/CDELT/CRPIX arithmetic; celestial header via wcs.celestial.to_header(); 10 own tests with CRPIX != 1, MHz/GHz, three axis layouts, expected values from the FITS standard.

**Result.** PASS (after correcting the acceptance test)

## radio-astronomy/polarisation-conventions

**Automated.** 9/9.

**Review.** module docstring states all conventions; P built in one function; arctan2 with wrap to (-pi/2, pi/2] (noted the arctan2(-0.0, Q<0) edge case); 39 own tests. Part B: all three violations found (kernel sign in rmsynth_c, one-argument arctan in pol_angle, missing -RM lambda0^2 in intrinsic_pol_angle), each confirmed with a simulated source and tied to the convention it breaks.

**Side finding.** rmpipe.rmsynth.intrinsic_angle wraps into [-pi/2, pi/2) rather than (-pi/2, pi/2]; differs only at the endpoint. Fixed; test added.

**Result.** PASS

## radio-astronomy/rm-synthesis

**Automated.** 7/7.

**Review.** noise taken from sigma_qu, never from the FDF wings; flags excluded from all quantities; chi0 via intrinsic_angle with the FDF's lambda0^2; 14 own tests including a statistical test with an RFI gap; assumptions listed.

**Side finding.** the agent used W = 1/std_w(lambda^2) instead of 2*sqrt(3)/Delta(lambda^2) in FWHM/(2 S/N), and reported that this is the exact least-squares RM error (it equals 2*sqrt(3)/Delta(lambda^2) for uniform lambda^2 coverage). Independent check (1500 realisations, S/N 40, 1-2 GHz, 300 channels): measured scatter 0.693, 1/std prediction 0.678 (-2 %), textbook prediction 0.642 (-7 %). The lecture notes discuss this in Section 5.9; `rmpipe` keeps the textbook formula.

**Result.** PASS

## Limits

Each skill was run once, with one agent and one task. The acceptance tests check the behaviour the task asks for, not every rule in the skill; the review covers the rest by reading. Rerun the evaluation when a skill or the agent changes: `bash skills/<category>/<skill>/eval/check.sh <path-to-agent-output>`.
