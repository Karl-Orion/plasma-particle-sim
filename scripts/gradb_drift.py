import os
import numpy as np
import matplotlib.pyplot as plt
from plasmasim.pusher import simulate
from plasmasim.fields import zero_E, gradient_B

os.makedirs("figures", exist_ok=True)

N = 64
dt = 2 * np.pi / N
eps = 0.01
t, x, v = simulate([0, 0, 0], [1, 0, 0], zero_E(), gradient_B(1.0, eps), 1.0, dt, 100 * N)

v_mesure = np.polyfit(t, x[:, 1], 1)[0]
v_theorie = 0.5 * eps * 1.0**2
print(f"Derive mesuree : {v_mesure:.5f}, theorique : {v_theorie:.5f}")

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x[:, 0], x[:, 1], lw=0.6)
ax.set(xlabel="x", ylabel="y", title="Derive grad B")
plt.savefig("figures/gradb_drift.png", dpi=200, bbox_inches="tight")
