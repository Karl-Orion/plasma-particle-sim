import os
import numpy as np
import matplotlib.pyplot as plt
from plasmasim.pusher import simulate
from plasmasim.fields import zero_E, mirror_B
from plasmasim.diagnostics import magnetic_moment, kinetic_energy

os.makedirs("figures", exist_ok=True)

L = 20.0
B_func = mirror_B(1.0, L)
v_perp0, v_par0 = 0.5, 0.25
t, x, v = simulate([0, 0, 0], [v_perp0, 0, v_par0], zero_E(), B_func, 1.0, 0.1, 20000)

z_pred = L * v_par0 / v_perp0
mu = magnetic_moment(x, v, B_func)
print(f"z max mesure : {x[:, 2].max():.3f}, predit : {z_pred:.3f}")
print(f"mu : de {mu.min():.5f} a {mu.max():.5f}")

fig, ax = plt.subplots(1, 3, figsize=(15, 4))
ax[0].plot(t, x[:, 2])
ax[0].axhline(z_pred, color="k", ls="--", lw=0.8)
ax[0].axhline(-z_pred, color="k", ls="--", lw=0.8)
ax[0].set(xlabel="t", ylabel="z", title="Rebonds dans le miroir")
ax[1].plot(t, mu)
ax[1].set(xlabel="t", ylabel="mu", title="Moment magnetique", ylim=(0, 0.2))
ax[2].plot(t, kinetic_energy(v))
ax[2].set(xlabel="t", ylabel="energie", title="Energie cinetique")
plt.savefig("figures/magnetic_mirror.png", dpi=200, bbox_inches="tight")
