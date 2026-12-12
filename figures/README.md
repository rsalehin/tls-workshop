# Figures

Data figures (`fig-0-*`) are drawn by `python scripts/make_figures.py` from
the rmpipe code; do not edit them by hand. Diagrams (`fig-4-*`) are kept as
an SVG source and a PDF for the lecture notes. The SVG is the source: edit
it, then convert it with

    rsvg-convert -f pdf -o NAME.pdf NAME.svg

| Figure | Used in |
|---|---|
| `fig-0-1-angle-vs-lambda-sq` | Lecture notes, Section 0.3 |
| `fig-0-2-rmsf` | Lecture notes, Section 0.5 |
| `fig-0-3-fdf-two-sources` | Lecture notes, Section 0.4 |
| `fig-4-1-debugging-method` | Lecture notes, Section 4.2; slides |
| `fig-4-2-broadcasting` | Lecture notes, Section 4.4; slides; NumPy cheat sheet |
