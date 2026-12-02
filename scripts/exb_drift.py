import os
import numpy as np
import matplotlib.pyplot as plt
from plasmasim.pusher import simulate
from plasmasim.fields import uniform_E, uniform_B

os.makedirs("figures", exist_ok=True)

N = 64
dt = 2 * np.pi / N
E0 = 0.1
t, x, v = simulate([0, 0, 0], [1, 0, 0], uniform_E([0, E0, 0]), uniform_B(1.0), 1.0, dt, 50 * N)

# La pente de x(t) sur de nombreuses periodes donne la vitesse de derive
v_mesure = np.polyfit(t, x[:, 0], 1)[0]
v_theorie = E0 / 1.0
print(f"Derive mesuree : {v_mesure:.5f}, theorique : {v_theorie:.5f}")
print(f"Erreur relative : {abs(v_mesure - v_theorie) / v_theorie:.2%}")

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x[:, 0], x[:, 1], lw=0.8)
ax.set(xlabel="x", ylabel="y", title="Derive ExB (cycloide)")
plt.savefig("figures/exb_drift.png", dpi=200, bbox_inches="tight")
