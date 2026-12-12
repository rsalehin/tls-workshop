# Visualisation specification

**Lecture notes:** Section 3.8

## Purpose

Specify a scientific figure by its content and conventions, not only by its type. "Plot the RM map" leaves open the coordinates, the colour scale, the orientation and the units. Each of these affects what a reader concludes from the figure.

## When to use

- Any figure intended for a paper, a talk or a decision.

## Template

```text
Write a {matplotlib | ...} script that produces the following figure.

Data: {source file or array, shape, unit, meaning of NaN}

Axes:
- x: {quantity, unit, range}; y: {quantity, unit, range}
- {for images: world coordinates from the FITS WCS, not pixel indices;
  origin at the bottom-left (FITS convention)}

Colour:
- {map and its type: sequential for magnitudes, diverging and centred on zero
  for signed quantities}
- colour bar with label and unit

Additional elements: {reference curves, markers, legend entries}

Output: {file name and format, size in cm, resolution}
Constraints: runs without a display (non-interactive backend); no style
settings beyond those requested.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every axis and the colour bar carry a quantity and a unit. | A figure without units cannot be interpreted. |
| Signed quantities use a diverging map centred on zero. | Otherwise positive and negative values look asymmetric. |
| Images use `origin="lower"` and WCS axes. | `imshow` defaults to `origin="upper"`, which flips FITS images. |
| The script runs headless. | Figures are often produced on a cluster. |

## Worked example

```text
Write a matplotlib script that produces the following figure.

Data: output/sim_rm.fits, a 2-D map of Faraday depth in rad m^-2 with a
celestial WCS; NaN marks pixels without a detection.

Axes:
- right ascension and declination from the FITS WCS (WCSAxes), not pixel
  indices; origin at the bottom-left.

Colour:
- diverging colour map centred on zero (symmetric limits +-max|RM|)
- colour bar labelled "RM (rad m^-2)"

Additional elements: none.

Output: output/rm_map.png, 12 cm wide, 150 dpi.
Constraints: runs without a display (Agg backend).
```

The reference script is `scripts/plot_results.py`, second figure.
