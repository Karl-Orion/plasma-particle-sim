import numpy as np


def boris_velocity(x, v, E_func, B_func, qm, dt):
    """Un pas de Boris sur la vitesse (demi-acceleration, rotation, demi-acceleration)."""
    E = E_func(x)
    B = B_func(x)
    h = 0.5 * qm * dt
    v_minus = v + h * E
    t = h * B
    s = 2.0 * t / (1.0 + np.dot(t, t))
    v_prime = v_minus + np.cross(v_minus, t)
    v_plus = v_minus + np.cross(v_prime, s)
    return v_plus + h * E


def simulate(x0, v0, E_func, B_func, qm, dt, n_steps):
    """Integre la trajectoire. Renvoie t, positions, vitesses (n_steps+1 lignes).

    Schema saute-mouton : la vitesse stockee a l'indice n+1 est v(n+1/2),
    decalee d'un demi-pas par rapport a la position x(n+1).
    L'indice 0 contient les conditions initiales telles que donnees.
    """
    x = np.array(x0, float)
    v = np.array(v0, float)
    xs = np.empty((n_steps + 1, 3))
    vs = np.empty((n_steps + 1, 3))
    xs[0], vs[0] = x, v
    # On recule la vitesse d'un demi-pas pour demarrer le saute-mouton
    v = boris_velocity(x, v, E_func, B_func, qm, -0.5 * dt)
    for n in range(n_steps):
        v = boris_velocity(x, v, E_func, B_func, qm, dt)
        x = x + v * dt
        xs[n + 1], vs[n + 1] = x, v
    return np.arange(n_steps + 1) * dt, xs, vs
