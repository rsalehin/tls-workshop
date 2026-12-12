# tls-workshop

Materials for the workshop **AI-assisted Coding in Scientific Software Development**.

The repository contains a small radio-astronomy pipeline, written to be read, broken, tested and extended. It performs RM synthesis on Stokes Q/U cubes. Alongside it are the lecture notes, a library of prompt templates and a library of skills for AI coding tools. Every code listing and every number in the lecture notes is generated from this repository.

## Contents

| Path | Content |
|---|---|
| `rmpipe/` | The pipeline: unit-safe conversions, simulation with known ground truth, RM synthesis, FITS input/output, command-line interface |
| `tests/` | Unit, ground-truth, edge-case, analytical, property-based, statistical, regression and end-to-end tests |
| `examples/buggy/` | Functions with planted errors, and scripts that show their symptoms (notes, Chapter 4) |
| `examples/legacy/` | An IDL routine and its Python translation (Chapter 3) |
| `examples/profiling/` | Loop and vectorised versions with a benchmark (Chapter 6) |
| `examples/statistics/` | Measured RM scatter against two predictions (Chapter 5) |
| `examples/mutation/` | Mutations of `peak_rm` and tests that check nothing (Chapter 5) |
| `examples/agentic/` | An agent's diff for review, and noise estimated from FDF wings (Chapter 7) |
| `solutions/` | Reference solution for the agent demonstration (Chapter 7) |
| `prompts/` | Prompt templates, organised by workshop section ([index](prompts/README.md)) |
| `skills/` | Skills for AI coding agents: general, astronomy, radio astronomy ([index](skills/README.md)) |
| `notes/` | LaTeX source of the lecture notes |
| `figures/` | The shared figure set (SVG and PDF) |
| `scripts/` | Data figures of the notes, FDF and RM-map figures, regression reference, example Slurm script |
| `AGENTS.md` | Instructions for AI coding agents working in this repository |

## Installation

Python 3.12 or later.

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt   # pinned versions used for the notes
```

Alternatively, `python -m pip install -e ".[test]"` installs the package with compatible, unpinned versions.

## Commands

```bash
python -m pytest -q                         # full test suite
python -m pytest -q -m "not slow"           # without the statistical tests
python examples/buggy/demo_symptoms.py      # the planted errors and their symptoms
python examples/profiling/benchmark.py      # loop vs vectorised RM synthesis
python scripts/make_figures.py              # data figures of the notes in figures/
python scripts/plot_results.py              # FDF figure and RM map in output/
python -m rmpipe.pipeline Q.fits U.fits out/prefix --phi-max 1000 --dphi 1
```

The pipeline writes three maps: `prefix_rm.fits` (peak Faraday depth), `prefix_amp.fits` (peak |F|) and `prefix_chi0.fits` (intrinsic polarisation angle). Input cubes may be 3-D `(nchan, ny, nx)`, or 4-D with a STOKES axis of length 1.

## Conventions

These conventions hold throughout the code, the tests and the notes. The physical ones are also stated in `AGENTS.md`.

- Complex polarisation P = Q + iU; polarisation angle χ = ½ arctan2(U, Q) (IAU convention).
- Faraday-thin source: P = p₀ exp[2i(χ₀ + φλ²)]; positive RM means a line-of-sight field towards the observer.
- FDF: F(φ) = K Σⱼ wⱼ Pⱼ exp[−2iφ(λ²ⱼ − λ²₀)], K = 1/Σⱼ wⱼ, λ²₀ the weighted mean of λ².
- Units: frequencies as astropy Quantities; λ² in m²; φ in rad m⁻².

## Building the lecture notes

```bash
python notes/sync_code.py     # copy listings, excerpts, outputs and figures into notes/
cd notes && latexmk main.tex  # XeLaTeX, selected by notes/latexmkrc
```

On Overleaf, upload the contents of `notes/` after running `sync_code.py`. The included `latexmkrc` selects XeLaTeX, and the fonts are included in `notes/fonts/`. Continuous integration checks that the generated files in `notes/code/` match the repository.

## Licences

- **Code:** MIT ([LICENSE](LICENSE)).
- **Notes, slides, cheat sheets, figures, prompt templates and the texts of the skills:** CC BY 4.0 ([LICENSE-docs.md](LICENSE-docs.md)).
- **Fonts:** SIL Open Font Licence.
- **TLS logo:** property of the Thüringer Landessternwarte Tautenburg; not covered by either licence.

## Citation

See [CITATION.cff](CITATION.cff).
