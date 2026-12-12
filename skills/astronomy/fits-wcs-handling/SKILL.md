---
name: fits-wcs-handling
description: Read and write FITS images and cubes correctly with astropy. Use the WCS for every pixel-to-world conversion (never hand-written CRVAL/CDELT/CRPIX arithmetic); handle the reversed axis order between FITS/WCS and NumPy, arbitrary spectral and STOKES axis positions, spectral units, big-endian data and memory mapping. Use when code reads FITS headers, extracts frequency or sky coordinates, or writes maps.
---

# FITS files and WCS

FITS headers describe coordinates with keywords such as CRVAL, CDELT, CRPIX, CTYPE and CUNIT. Hand-written arithmetic with these keywords breaks in four common ways:
- CRPIX is 1-based;
- units are not always SI (CUNIT3 = 'MHz');
- the spectral axis is not always axis 3 (images written by CASA commonly order RA, DEC, STOKES, FREQ);
- NumPy reverses the axis order of the FITS file.

astropy's WCS handles all four correctly, provided it is used consistently.

## Rules

1. **WCS for coordinates.** Convert pixels to world coordinates only through `astropy.wcs.WCS`: `wcs.spectral`, `wcs.celestial`, `pixel_to_world` and `pixel_to_world_values`. Never compute `CRVAL + i * CDELT`.
2. **Find axes by type.** Locate the spectral axis with `wcs.wcs.spec` and the STOKES axis by `CTYPEn == 'STOKES'`. Never assume a fixed axis number.
3. **Axis order.** WCS and FITS order axes as (x, y, …); NumPy reverses this to (…, y, x). FITS axis n corresponds to NumPy axis `NAXIS - n`. Write the mapping in a comment wherever it is used.
4. **0-based pixel indices.** `pixel_to_world` takes 0-based pixel indices; FITS CRPIX is 1-based. Let the WCS handle the offset.
5. **Units from the header.** Return spectral coordinates as Quantities converted to the unit the caller expects (`.to(u.Hz)`). Never assume CUNIT is SI.
6. **Data handling.** Open large files with `memmap=True` and slice them. Convert data to native byte order and float64 before computation (`np.asarray(data, dtype=np.float64)`). Remove length-1 STOKES axes deliberately, never by a blind `np.squeeze`, which would also remove a genuine length-1 spectral axis.
7. **Writing maps.** When writing a 2-D map derived from a cube, write `wcs.celestial.to_header()`, so that the map carries exactly the cube's sky coordinates and no stale spectral keywords.
8. **Test with awkward headers.** Use CRPIX ≠ 1, non-SI CUNIT, and the spectral axis in position 4.

## Workflow

1. Print the header's CTYPE, CUNIT, CRPIX and NAXIS values, and write down the axis order in FITS and in NumPy.
2. Build the WCS, find the axes by type (rule 2), and derive the coordinates (rules 1, 4, 5).
3. Handle the data array (rule 6) and any output map (rule 7).
4. Test with the awkward headers of rule 8, comparing with values computed by hand from the FITS standard.

## Files

- `references/axis-order.md`: the FITS–NumPy axis mapping with examples, and a header check script.
- `eval/`: acceptance task and automated check.
