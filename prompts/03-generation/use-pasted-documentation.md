# Use pasted documentation

**Lecture notes:** Sections 2.4 and 3.9

## Purpose

Generate code for a library from its current documentation rather than from the model's memory. A model's knowledge of an API reflects the versions in its training data. For specialised software, such as radio-astronomy packages and CASA in particular, this knowledge is incomplete and sometimes invented. Pasting the documentation of the installed version, and restricting the model to it, removes most of this risk.

## When to use

- Any use of a specialised or fast-changing library.
- Whenever a first attempt used a function or parameter that does not exist.

## Template

```text
Use only the functions, classes and parameters documented below, for
{library} version {version}. If the task cannot be done with what is
documented, say so instead of using anything else.

Documentation:
{paste the relevant pages: signatures, parameter descriptions, examples}

Task:
{task}

After the code, list every library call you used, with the part of the
documentation above that documents it.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| Every call in the list is in the pasted documentation (search for it). | This is the purpose of the template. |
| No calls appear in the code that are missing from the list. | Unlisted calls bypass the check. |
| The version in the prompt matches the installed version (`python -c "import pkg; print(pkg.__version__)"`). | Documentation for another version reintroduces the problem. |

## Worked example

```text
Use only the functions, classes and parameters documented below, for
astropy version 8.0.3. If the task cannot be done with what is documented,
say so instead of using anything else.

Documentation:
{paste, for the installed version, the documentation of: astropy.wcs.WCS,
WCS.celestial, WCS.spectral, WCS.pixel_to_world, WCS.wcs.spec,
BaseLowLevelWCS.pixel_to_world_values (pixel indexing: 0-based), indexing a
astropy.io.fits.Header (header["NAXIS3"]), and astropy.units.Quantity.to}

Task:
Given a FITS header of a cube with axes RA, Dec and FREQ, return the channel
frequencies as an astropy Quantity in Hz.

After the code, list every library call you used, with the part of the
documentation above that documents it.
```

In the evaluation (`prompts/EVALUATION.md`), a first version of this example listed only the first four items. The model then declined to finish the function and named the three missing pieces: axis length, pixel indexing and unit conversion. That is the intended behaviour, and the list above now includes them. The reference implementation is `read_frequencies` in `rmpipe/io.py`. It is tested against the frequencies used to write the file in `tests/test_io_pipeline.py`.
