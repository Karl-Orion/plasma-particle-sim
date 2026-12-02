import os
import numpy as np
import matplotlib.pyplot as plt
from plasmasim.pusher import simulate
from plasmasim.fields import zero_E, uniform_B

os.makedirs("figures", exist_ok=True)


def erreur(N, n_periodes=5):
    dt = 2 * np.pi / N
    t, x, v = simulate([0, 0, 0], [1, 0, 0], zero_E(), uniform_B(1.0), 1.0, dt, n_periodes * N)
    err = np.hypot(x[:, 0] - np.sin(t), x[:, 1] - (np.cos(t) - 1))
    return t, x, v, err


# Cas de reference : 64 pas par periode
t, x, v, err = erreur(64)
print(f"Erreur max sur 5 periodes : {err.max():.2e}")
print(f"Variation de |v| : {np.ptp(np.linalg.norm(v, axis=1)):.1e}")

# Etude de convergence : l'erreur doit decroitre en dt^2
Ns = np.array([16, 32, 64, 128, 256])
errs = np.array([erreur(N)[3].max() for N in Ns])
pente = np.polyfit(np.log(2 * np.pi / Ns), np.log(errs), 1)[0]
print(f"Ordre de convergence mesure : {pente:.2f}")

fig, ax = plt.subplots(1, 3, figsize=(14, 4))
ax[0].plot(x[:, 0], x[:, 1], "o", ms=2, label="Boris")
ax[0].plot(np.sin(t), np.cos(t) - 1, "k--", lw=0.8, label="analytique")
ax[0].set_aspect("equal")
ax[0].set(xlabel="x", ylabel="y", title="Trajectoire")
ax[0].legend()
ax[1].semilogy(t, err + 1e-16)
ax[1].set(xlabel="t", ylabel="erreur", title="Ecart a la solution exacte")
ax[2].loglog(2 * np.pi / Ns, errs, "o-", label="mesure")
ax[2].loglog(2 * np.pi / Ns, errs[0] * (Ns[0] / Ns) ** 2, "k--", label="pente 2")
ax[2].set(xlabel="dt", ylabel="erreur max", title="Convergence")
ax[2].legend()
plt.savefig("figures/cyclotron.png", dpi=200, bbox_inches="tight")
