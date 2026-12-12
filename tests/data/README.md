# Test data

`reference_fdf.npz` holds one array, `fdf`, of shape (2001,): the Faraday
dispersion function of the regression case defined by
`compute_reference_case` in `tests/test_regression.py` (1–2 GHz, 300
channels, φ from −1000 to 1000 rad m⁻² in steps of 1).

- Produced by: `python scripts/make_reference.py`
- Environment: the versions pinned in `requirements.txt`
- SHA-256: `6ed147ea9c96404dcca1077f1ee9a80f451858a06502e9df038edab9d6cbc806`

Regenerate it only after a deliberate, reviewed change of behaviour, and
update the checksum above in the same commit.
