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
    ("rmpipe/rmsynth.py", "rmsynth_1d"),
    ("rmpipe/rmsynth.py", "intrinsic_angle"),
    ("rmpipe/rmsynth.py", "rmsf"),
    ("rmpipe/rmsynth.py", "rmsynth_parameters"),
]

# Program output quoted in the notes: (name, command run from the repo root).
OUTPUTS = [
    ("demo_symptoms", [sys.executable, "examples/buggy/demo_symptoms.py"]),
    ("broadcast_error", [sys.executable, "examples/buggy/broadcast_error.py"]),
    ("unit_errors", [sys.executable, "examples/buggy/unit_errors.py"]),
    ("plot_results", [sys.executable, "scripts/plot_results.py"]),
]

# Images written by the commands above and shown in the notes.
IMAGES = ["output/fdf.png", "output/rm_map.png"]


def extract_function(path: pathlib.Path, name: str) -> str:
    """Return the exact source text of one top-level function."""
    source = path.read_text()
    for node in ast.parse(source).body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            lines = source.splitlines()
            # Include the comment lines directly above the function.
            start = node.lineno - 1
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
    for name, cmd in OUTPUTS:
        res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        text = (res.stdout + res.stderr).replace(str(ROOT) + "/", "")
        (out_dir / f"{name}.txt").write_text(text.rstrip("\n") + "\n")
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
