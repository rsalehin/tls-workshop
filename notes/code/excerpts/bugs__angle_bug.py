# B6 - convention: one-argument arctan loses the quadrant.
def angle_bug(q, u_):
    # BUG: wrong for Q < 0, and divides by zero for Q = 0.
    return 0.5 * np.arctan(u_ / q)
