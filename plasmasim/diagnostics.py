import numpy as np


def kinetic_energy(v):
    return 0.5 * np.sum(v**2, axis=1)


def magnetic_moment(x, v, B_func):
    """mu = v_perp^2 / 2B (unites avec m = 1)."""
    B = np.array([B_func(p) for p in x])
    Bn = np.linalg.norm(B, axis=1)
    v_par = np.sum(v * B, axis=1) / Bn
    v_perp2 = np.sum(v**2, axis=1) - v_par**2
    return v_perp2 / (2.0 * Bn)
