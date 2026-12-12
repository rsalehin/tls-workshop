@pytest.mark.parametrize(
    "q, u_, expected",
    [
        (1, 0, 0.0),  # pure +Q: angle 0
        (0, 1, np.pi / 4),  # pure +U: 45 deg
        (-1, 0, np.pi / 2),  # pure -Q: 90 deg (arctan(U/Q) would give 0)
        (0, -1, -np.pi / 4),  # pure -U: -45 deg
    ],
)
def test_polarization_angle_quadrants(q, u_, expected):
    assert polarization_angle(q, u_) == pytest.approx(expected)
