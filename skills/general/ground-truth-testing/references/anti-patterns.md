# Tests that check nothing

Each example below passes on correct code, and also on code containing an error. The corrected version names its source of truth.

## 1. The tautological test

```python
def test_rmsynth_matches_formula(band, phi):
    freq, l2 = band
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 50.0)
    fdf, l0 = rmsynth_1d(q, u_, l2, phi)
    # The "expected" value re-implements the function under test.
    l2v = l2.value
    expected = np.exp(-2j * np.outer(phi, l2v - l2v.mean())) @ (q + 1j * u_) / q.size
    assert np.allclose(fdf, expected)
```

If `rmsynth_1d` had the wrong kernel sign, a test generated from the same understanding would most likely contain the same sign. The test then checks that the code equals itself.

**Corrected:** compare a property known from the physics: the simulated source has RM = +50 rad m⁻², so the peak of |F| must lie at +50 rad m⁻².

```python
def test_peak_at_simulated_rm(band, phi):
    freq, l2 = band
    # Ground truth: the simulated Faraday-thin source has RM = +50 rad m^-2.
    q, u_ = simulate_faraday_thin(freq, 1.0, 0.3, 50.0)
    rm, _ = peak_rm(phi, rmsynth_1d(q, u_, l2, phi)[0])
    # Interpolation error for this set-up is < 1e-4 rad m^-2 (measured).
    assert rm == pytest.approx(50.0, abs=0.05)
```

## 2. The shape-only test

```python
def test_rmsynth_cube_shape():
    fdf, _ = rmsynth_cube(np.ones((8, 4, 4)), np.zeros((8, 4, 4)), l2, phi)
    assert fdf.shape == (phi.size, 4, 4)
```

This test passes even if every value is wrong. Its square sky axes cannot detect an axis confusion. Shape checks are useful, but only in addition to value checks, and only with distinct axis lengths, e.g. `(8, 5, 3)`.

## 3. The tolerance chosen to pass

```python
assert abs(rm_estimated - rm_true) < 5.0   # was 0.5, failed sometimes
```

Widening a tolerance after a failure hides the reason for the failure. Either the expected error was misjudged, and the tolerance must be re-derived, or the code is wrong.

## 4. The snapshot presented as truth

```python
def test_fdf_value():
    assert fdf[1000] == pytest.approx(0.9871 - 0.1602j)   # copied from a run
```

A value copied from a run of the code is a regression reference, not a correct value. Keep such references in a regression test that is labelled as such (lecture notes, Section 5.6), and never use them as evidence of correctness.
