# Block processing

**Lecture notes:** Section 6.4

## Purpose

Process data that do not fit in memory, by reading them memory-mapped and working on one block at a time. Only the per-block results are kept. Block boundaries are a classic source of off-by-one errors, so the template asks for a test with a block size that does not divide the data evenly.

## When to use

- When the input or an intermediate array exceeds the available memory.
- When the same computation must run on cubes of very different sizes.

## Template

```text
Rewrite the processing below so that it works on {data} that do not fit in
memory.

Current code: {function}
Input: {file format, how it is opened, shape and dtype}
Output kept: {only these per-element results}

Requirements:
- Open the input memory-mapped; read one block of {rows | channels | ...}
  at a time.
- Keep only the per-block results; never allocate {the large intermediate}
  for the whole input.
- Make the block size a parameter, and state the peak memory as a function
  of it.
- Handle the last block correctly when the block size does not divide the
  input size.
- Provide a test that compares block-wise and whole-array results on a small
  input, using a block size that does not divide the input size.
```

## What to check in the output

| Check | Why it matters |
|---|---|
| The test uses a block size that does not divide the input size. | Off-by-one errors only appear with an uneven last block. |
| The peak-memory formula is plausible (check it with a calculation). | It decides the block size on the cluster. |
| Block results equal whole-array results. | Block processing must not change the result. |

## Worked example

```text
Rewrite the processing below so that it works on Q/U cubes that do not fit
in memory.

Current code: rmsynth_cube followed by peak_rm on the whole cube
Input: FITS files, opened with astropy.io.fits; shape (nchan, ny, nx),
big-endian float32
Output kept: peak RM, peak |F| and intrinsic angle per pixel, shape (ny, nx)

(requirements as in the template, blocks of image rows)
```

The reference implementation is `process_cube` in `rmpipe/pipeline.py`, with `open_qu` in `rmpipe/io.py`. The tests use 7 rows per block for 32 rows, and 5 rows per block for 12 rows.
