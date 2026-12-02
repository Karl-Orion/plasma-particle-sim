import numpy as np
from plasmasim.pusher import simulate
from plasmasim.fields import zero_E, uniform_E, uniform_B, gradient_B

N = 64
dt = 2 * np.pi / N


def test_energie_conservee_en_champ_B_pur():
    t, x, v = simulate([0, 0, 0], [1, 0.3, 0.2], zero_E(), uniform_B(1.0), 1.0, dt, 20 * N)
    vit = np.linalg.norm(v, axis=1)
    assert np.ptp(vit) < 1e-10


def test_rayon_de_larmor():
    t, x, v = simulate([0, 0, 0], [1, 0, 0], zero_E(), uniform_B(1.0), 1.0, dt, 5 * N)
    r = np.hypot(x[:, 0], x[:, 1] + 1.0)  # distance au centre (0, -1)
    assert abs(r.mean() - 1.0) < 1e-2


def test_derive_exb():
    t, x, v = simulate([0, 0, 0], [1, 0, 0], uniform_E([0, 0.1, 0]), uniform_B(1.0), 1.0, dt, 50 * N)
    assert abs(np.polyfit(t, x[:, 0], 1)[0] - 0.1) / 0.1 < 0.01


def test_derive_gradB():
    eps = 0.01
    t, x, v = simulate([0, 0, 0], [1, 0, 0], zero_E(), gradient_B(1.0, eps), 1.0, dt, 100 * N)
    assert abs(np.polyfit(t, x[:, 1], 1)[0] - 0.5 * eps) / (0.5 * eps) < 0.05
