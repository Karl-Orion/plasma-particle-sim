import numpy as np


def zero_E():
    return lambda x: np.zeros(3)


def uniform_E(E0):
    E0 = np.array(E0, float)
    return lambda x: E0


def uniform_B(B0=1.0):
    return lambda x: np.array([0.0, 0.0, B0])


def gradient_B(B0=1.0, eps=0.01):
    """B = B0 (1 + eps x) selon z. Jouet : div B = 0 mais rot B != 0."""
    return lambda x: np.array([0.0, 0.0, B0 * (1.0 + eps * x[0])])


def mirror_B(B0=1.0, L=20.0):
    """Miroir paraxial : Bz = B0 (1 + z^2/L^2), Br deduit de div B = 0."""
    def B(x):
        return np.array([
            -B0 * x[0] * x[2] / L**2,
            -B0 * x[1] * x[2] / L**2,
            B0 * (1.0 + x[2] ** 2 / L**2),
        ])
    return B
