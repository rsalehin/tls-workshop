"""Copy code, excerpts, program output and figures into notes/.

The lecture notes never contain pasted code. Every listing is generated here
from the repository, so the notes always show the code of the release they
describe. Run this script before compiling (locally or before uploading the
notes/ folder to Overleaf):

    python notes/sync_code.py

Generated folders (do not edit by hand): notes/code/, notes/figures/.
"""

import ast
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
NOTES = ROOT / "notes"
CODE = NOTES / "code"

# Whole files shown in the notes.
FILES = [
    "examples/buggy/broadcast_error.py",
    "examples/buggy/unit_errors.py",
    "AGENTS.md",
    "examples/legacy/rmsynth.pro",
    "examples/legacy/translated.py",
    "scripts/plot_results.py",
    "tests/test_legacy_translation.py",
    "tests/conftest.py",
    "tests/test_regression.py",
    "examples/mutation/test_tautological.py",
    "examples/mutation/peak_rm_mutations.json",
    "examples/profiling/loop_version.py",
    "examples/agentic/agent_change.diff",
    "examples/agentic/test_output.txt",
    "scripts/run_rmsynth.slurm",
]

# Single functions shown in the notes: (file, function name).
EXCERPTS = [
    ("examples/buggy/bugs.py", "derotate_cube_bug"),
    ("examples/buggy/bugs.py", "lambda_sq_bug"),
    ("examples/buggy/bugs.py", "rmsynth_bug_lambda"),
    ("examples/buggy/bugs.py", "rmsynth_bug_nan"),
    ("examples/buggy/bugs.py", "rmsynth_bug_sign"),
    ("examples/buggy/bugs.py", "angle_bug"),
    ("examples/buggy/bugs.py", "intrinsic_angle_bug"),
    ("examples/buggy/bugs.py", "noise_sigma_bug"),
    ("rmpipe/conversions.py", "freq_to_lambda_sq"),
    ("rmpipe/conversions.py", "polarization_angle"),
    ("rmpipe/rmsynth.py", "rmsynth_cube"),
    ("rmpipe/pipeline.py", "process_cube"),
    ("rmpipe/io.py", "open_qu"),
    ("rmpipe/simulate.py", "simulate_faraday_thin"),
    ("rmpipe/rmsynth.py", "rmsynth_1d"),
    ("rmpipe/rmsynth.py", "intrinsic_angle"),
    ("rmpipe/rmsynth.py", "rmsf"),
    ("rmpipe/rmsynth.py", "rmsynth_parameters"),
    ("tests/test_conversions.py", "test_lambda_sq_at_1ghz"),
    ("tests/test_conversions.py", "test_polarization_angle_quadrants"),
    ("tests/test_ground_truth.py", "test_recover_known_rm_noise_free"),
    ("tests/test_ground_truth.py", "test_sign_of_rm_is_preserved"),
    (
        "tests/test_edge_cases.py",
        "test_flagged_channels_equal_removed_channels",
    ),
    ("tests/test_edge_cases.py", "test_fully_flagged_spectrum_returns_nan"),
    (
        "tests/test_properties.py",
        "test_any_rm_in_unambiguous_range_is_recovered",
    ),
    ("tests/test_analytical.py", "test_rmsf_matches_dirichlet_kernel"),
    ("tests/test_analytical.py", "test_fwhm_formula_is_an_approximation"),
    ("tests/test_statistics.py", "test_rm_error_matches_prediction"),
]

# Program output quoted in the notes: (name, command run from the repo root).
OUTPUTS = [
    ("demo_symptoms", [sys.executable, "examples/buggy/demo_symptoms.py"]),
    ("broadcast_error", [sys.executable, "examples/buggy/broadcast_error.py"]),
    ("unit_errors", [sys.executable, "examples/buggy/unit_errors.py"]),
    ("plot_results", [sys.executable, "scripts/plot_results.py"]),
    (
        "noise_from_wings",
        [sys.executable, "examples/agentic/noise_from_wings.py"],
    ),
    (
        "rm_error_check",
        [sys.executable, "examples/statistics/rm_error_check.py"],
    ),
] + [
    (
        f"mutation_{name}",
        [
            sys.executable,
            "skills/general/ground-truth-testing/scripts/mutation_check.py",
            "--module",
            "rmpipe/rmsynth.py",
            "--mutations",
            "examples/mutation/peak_rm_mutations.json",
            "--tests",
            test,
        ],
    )
    for name, test in (
        ("tautological", "examples/mutation/test_tautological.py"),
        ("ground_truth", "tests/test_ground_truth.py"),
        ("edge_cases", "tests/test_edge_cases.py"),
    )
]

# Output that contains measured run times. It differs from run to run, so it
# is written to code/timing/, which the CI consistency check does not compare.
TIMING = [
    ("benchmark", [sys.executable, "examples/profiling/benchmark.py"]),
]

# Images written by the commands above and shown in the notes.
IMAGES = ["output/fdf.png", "output/rm_map.png"]


def extract_function(path: pathlib.Path, name: str) -> str:
    """Return the exact source text of one top-level function."""
    source = path.read_text()
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            lines = source.splitlines()
            # Include decorators and the comment lines directly above.
            start = (
                min([node.lineno] + [d.lineno for d in node.decorator_list])
                - 1
            )
            while start > 0 and lines[start - 1].lstrip().startswith("#"):
                start -= 1
            return "\n".join(lines[start : node.end_lineno]) + "\n"
    raise KeyError(f"{name} not found in {path}")


def main() -> None:
    if CODE.exists():
        shutil.rmtree(CODE)
    for rel in FILES:
        dst = CODE / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, dst)
    for rel, func in EXCERPTS:
        dst = CODE / "excerpts" / f"{pathlib.Path(rel).stem}__{func}.py"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(extract_function(ROOT / rel, func))
    out_dir = CODE / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)
    timing_dir = CODE / "timing"
    timing_dir.mkdir(parents=True, exist_ok=True)
    jobs = [(out_dir, n, c) for n, c in OUTPUTS]
    jobs += [(timing_dir, n, c) for n, c in TIMING]
    for folder, name, cmd in jobs:
        res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        text = (res.stdout + res.stderr).replace(str(ROOT) + "/", "")
        (folder / f"{name}.txt").write_text(text.rstrip("\n") + "\n")
    fig_dst = NOTES / "figures"
    fig_dst.mkdir(exist_ok=True)
    for pdf in (ROOT / "figures").glob("*.pdf"):
        shutil.copy(pdf, fig_dst / pdf.name)
    for rel in IMAGES:
        shutil.copy(ROOT / rel, fig_dst / f"out-{pathlib.Path(rel).name}")
    print(
        f"synced {len(FILES)} files, {len(EXCERPTS)} excerpts, "
        f"{len(OUTPUTS)} outputs"
    )


if __name__ == "__main__":
    main()
