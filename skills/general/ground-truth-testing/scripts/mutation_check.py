"""Run a test file against deliberately broken versions of a module.

A test suite is only shown to be useful once it has been seen to fail. This
script copies the repository to a temporary directory, applies one text
mutation at a time to the module under test, and runs the given test file
against the original and against every mutant.

Usage (from the repository root):

    python skills/general/ground-truth-testing/scripts/mutation_check.py \\
        --module rmpipe/rmsynth.py \\
        --mutations path/to/mutations.json \\
        --tests path/to/test_file.py

mutations.json is a list of objects {"name": ..., "old": ..., "new": ...};
each "old" string must occur exactly once in the module.

Exit status 0 means: the tests pass on the original code and at least one
test fails on every mutant.
"""

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

IGNORE = shutil.ignore_patterns(
    ".git", "notes", "__pycache__", ".pytest_cache", ".hypothesis", "output"
)


def run_tests(root: pathlib.Path, test_rel: str) -> bool:
    """Run one test file in a repository copy; True if every test passes."""
    res = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "-x",
            "-p",
            "no:cacheprovider",
            test_rel,
        ],
        cwd=root,
        capture_output=True,
        text=True,
    )
    return res.returncode == 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--module", required=True, help="module path in the repo")
    ap.add_argument(
        "--mutations", required=True, help="JSON list of mutations"
    )
    ap.add_argument("--tests", required=True, help="test file to evaluate")
    ap.add_argument("--repo", default=".", help="repository root")
    args = ap.parse_args()

    repo = pathlib.Path(args.repo).resolve()
    mutations = json.loads(pathlib.Path(args.mutations).read_text())
    tests_src = pathlib.Path(args.tests).resolve()

    with tempfile.TemporaryDirectory() as tmp:
        work = pathlib.Path(tmp) / "repo"
        shutil.copytree(repo, work, ignore=IGNORE)
        # The candidate test file always runs from the repository's tests/
        # folder, so that it can use the shared fixtures in conftest.py.
        test_rel = "tests/_candidate_" + tests_src.name
        shutil.copy(tests_src, work / test_rel)
        module = work / args.module
        original = module.read_text()

        baseline = run_tests(work, test_rel)
        print(f"original code      : {'pass' if baseline else 'FAIL'}")
        killed = []
        for m in mutations:
            if original.count(m["old"]) != 1:
                print(
                    f"{m['name']:18s} : mutation text not found exactly once"
                )
                return 2
            module.write_text(original.replace(m["old"], m["new"]))
            caught = not run_tests(work, test_rel)
            killed.append(caught)
            print(
                f"{m['name']:18s} : {'detected' if caught else 'NOT detected'}"
            )
        module.write_text(original)

    ok = baseline and all(killed)
    print("result             :", "accepted" if ok else "rejected")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
