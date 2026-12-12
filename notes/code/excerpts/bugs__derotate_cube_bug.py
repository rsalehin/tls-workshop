# B1 - shape/broadcasting: per-pixel phase factor without aligning axes.
def derotate_cube_bug(p_cube, rm_map, lambda_sq):
    # p_cube: (nchan, ny, nx); lambda_sq: (nchan,)
    # BUG: lambda_sq broadcasts against the LAST axis (nx), not the first.
    return p_cube * np.exp(-2j * rm_map * lambda_sq)
