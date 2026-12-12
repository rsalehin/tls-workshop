"""Load the candidate module named by the CANDIDATE environment variable."""

import importlib.util
import os
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # make rmpipe importable for candidates


def load():
    path = pathlib.Path(os.environ["CANDIDATE"])
    spec = importlib.util.spec_from_file_location("candidate", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
