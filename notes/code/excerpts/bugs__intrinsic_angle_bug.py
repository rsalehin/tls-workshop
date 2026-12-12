# B7 - reference wavelength: intrinsic angle without the lambda0^2 term.
def intrinsic_angle_bug(fdf_at_peak, rm, lambda0_sq):
    # BUG: arg F(rm) refers to lambda0^2, not to lambda^2 = 0.
    return 0.5 * np.angle(fdf_at_peak)
