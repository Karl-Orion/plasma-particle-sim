# Plasma Particle Simulator

**Charged Particle Dynamics in Electromagnetic Fields Using the Boris Integrator**

A Python-based computational physics project dedicated to the numerical simulation of charged particle motion in electromagnetic fields.

The project implements the Boris integration method and investigates particle trajectories, numerical stability, conservation properties and convergence through several classical plasma physics configurations.

---

## 1. Overview

The motion of charged particles in electromagnetic fields is a fundamental problem in plasma physics.

This project explores the numerical simulation of charged particle dynamics using the Boris integrator, a widely used numerical method in computational plasma physics.

The main objectives are:

- Simulate charged particle trajectories in electromagnetic fields.
- Implement the Boris particle-pushing algorithm.
- Compare numerical trajectories with analytical solutions.
- Investigate numerical stability and conservation properties.
- Study numerical convergence with respect to the time step.
- Analyse particle motion in different magnetic field configurations.

### Main Features

- Numerical integration of charged particle trajectories.
- Boris particle-pushing algorithm.
- Electromagnetic field models.
- Analytical and numerical trajectory comparison.
- Numerical error and convergence analysis.
- Conservation diagnostics.
- Scientific visualization using Matplotlib.
- Automated testing using Pytest.

---

## 2. Physical Background

### 2.1 Lorentz Force

The motion of a non-relativistic particle of mass \(m\) and electric charge \(q\) in electromagnetic fields is governed by the Lorentz force equation:

$$
m\frac{d\mathbf{v}}{dt}
=
q\left(\mathbf{E}+\mathbf{v}\times\mathbf{B}\right)
$$

where:

- \(m\): particle mass
- \(q\): particle electric charge
- \(\mathbf{v}\): particle velocity
- \(\mathbf{E}\): electric field
- \(\mathbf{B}\): magnetic field

The particle position evolves according to:

$$
\frac{d\mathbf{x}}{dt}=\mathbf{v}
$$

### 2.2 The Boris Integrator

The Boris algorithm is a numerical particle-pushing method designed to integrate the Lorentz force equation.

It separates the electric acceleration and magnetic rotation into successive operations.

For a time step \(\Delta t\), the velocity update can be written as:

**First electric acceleration:**

$$
\mathbf{v}^{-}
=
\mathbf{v}^{n}
+
\frac{q\Delta t}{2m}\mathbf{E}
$$

**Magnetic rotation parameters:**

$$
\mathbf{t}
=
\frac{q\Delta t}{2m}\mathbf{B}
$$

$$
\mathbf{s}
=
\frac{2\mathbf{t}}{1+|\mathbf{t}|^2}
$$

**Velocity rotation:**

$$
\mathbf{v}'
=
\mathbf{v}^{-}
+
\mathbf{v}^{-}\times\mathbf{t}
$$

$$
\mathbf{v}^{+}
=
\mathbf{v}^{-}
+
\mathbf{v}'\times\mathbf{s}
$$

**Second electric acceleration:**

$$
\mathbf{v}^{n+1}
=
\mathbf{v}^{+}
+
\frac{q\Delta t}{2m}\mathbf{E}
$$

The particle position is subsequently advanced using the numerical integration scheme.

The Boris method is particularly interesting because its magnetic rotation preserves the magnitude of the velocity in a purely magnetic field, up to numerical precision.

### 2.3 Cyclotron Motion

In a uniform magnetic field, a charged particle performs circular motion in the plane perpendicular to the magnetic field.

The cyclotron angular frequency is:

$$
\omega_c=\frac{|q|B}{m}
$$

The corresponding cyclotron period is:

$$
T_c=\frac{2\pi}{\omega_c}
$$

The numerical trajectory can be compared with the analytical circular orbit to evaluate the accuracy of the integration method.

### 2.4 Electric and Magnetic Drift (E × B)

In crossed electric and magnetic fields, the guiding centre experiences a drift velocity given by:

$$
\mathbf{v}_{E\times B}
=
\frac{\mathbf{E}\times\mathbf{B}}{B^2}
$$

This drift is independent of the particle mass and charge.

### 2.5 Gradient-B Drift

When the magnetic field varies spatially, the guiding centre experiences a gradient-B drift.

In the guiding-centre approximation:

$$
\mathbf{v}_{\nabla B}
=
\frac{\mu}{qB^2}
\mathbf{B}\times\nabla B
$$

where the magnetic moment is:

$$
\mu=\frac{mv_\perp^2}{2B}
$$

Here, \(v_\perp\) represents the velocity component perpendicular to the magnetic field.

### 2.6 Magnetic Mirror

In a non-uniform magnetic field, the magnetic mirror effect can cause a charged particle to reverse its parallel motion.

The approximate mirror force is:

$$
F_\parallel=-\mu\nabla_\parallel B
$$

This effect produces oscillatory motion between magnetic mirror points.

*These equations provide the theoretical background for the simulated configurations. The numerical implementation may use normalized units or specific model assumptions.*

---

## 3. Simulations

The project currently contains four simulation cases.

### 3.1 Cyclotron Motion

Study of charged particle circular motion in a uniform magnetic field.

The simulation compares the Boris numerical trajectory with the analytical orbit and evaluates numerical convergence.

![Cyclotron simulation](figures/cyclotron.png)

### 3.2 E × B Drift

Simulation of particle motion in crossed electric and magnetic fields.

![E cross B drift](figures/exb_drift.png)

### 3.3 Gradient-B Drift

Study of particle drift in a spatially varying magnetic field.

![Gradient B drift](figures/gradb_drift.png)

### 3.4 Magnetic Mirror

Simulation of particle bouncing motion in a magnetic mirror configuration.

The diagnostics include parallel motion, magnetic moment and kinetic energy.

![Magnetic mirror simulation](figures/magnetic_mirror.png)

---

## 4. Numerical Results

The cyclotron simulation provides a numerical comparison with the analytical orbit.

In the current test run, the following results were obtained:

| Diagnostic | Measured result |
|---|---:|
| Maximum error over 5 periods | 2.55 × 10⁻² |
| Variation of velocity magnitude | 7.8 × 10⁻¹⁶ |
| Measured convergence order | 2.00 |

These results indicate:

- Very strong conservation of velocity magnitude in the tested magnetic-field configuration.
- Second-order numerical convergence in the tested configuration.
- Good agreement between the numerical and analytical cyclotron trajectories.

These values correspond to the current recorded simulation run and are not universal performance guarantees.

---

## 5. Project Structure

```text
plasma-particle-sim/
│
├── plasmasim/
│   ├── __init__.py
│   ├── diagnostics.py
│   ├── fields.py
│   └── pusher.py
│
├── scripts/
│   ├── __init__.py
│   ├── cyclotron.py
│   ├── exb_drift.py
│   ├── gradb_drift.py
│   └── magnetic_mirror.py
│
├── tests/
│   └── test_pusher.py
│
├── figures/
│   ├── cyclotron.png
│   ├── exb_drift.png
│   ├── gradb_drift.png
│   └── magnetic_mirror.png
│
├── conftest.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Main Modules

| Module | Description |
|---|---|
| `pusher.py` | Particle integration algorithm |
| `fields.py` | Electromagnetic field definitions |
| `diagnostics.py` | Numerical diagnostics |
| `scripts/` | Simulation entry points |
| `tests/` | Automated validation |

---

## 6. Installation

### Requirements

The project requires:

- Python 3
- NumPy
- Matplotlib
- Pytest

### Step 1: Clone the Repository

```bash
git clone https://github.com/Karl-Orion/plasma-particle-sim.git
cd plasma-particle-sim
```

### Step 2: Create a Virtual Environment

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## 7. Running the Simulations

All simulations can be executed from the root directory of the project.

### Cyclotron Motion

```bash
python -m scripts.cyclotron
```

### E × B Drift

```bash
python -m scripts.exb_drift
```

### Gradient-B Drift

```bash
python -m scripts.gradb_drift
```

### Magnetic Mirror

```bash
python -m scripts.magnetic_mirror
```

---

## 8. Running the Tests

The project uses Pytest for automated testing.

To execute the test suite:

```bash
python -m pytest
```

Current validation status:

**4 tests passed.**

The current automated tests cover the particle pusher implementation.

---

## 9. Scientific Objectives

This project aims to:

1. Understand charged particle dynamics in electromagnetic fields.
2. Implement and study the Boris integration method.
3. Compare numerical trajectories with theoretical predictions.
4. Investigate numerical stability and conservation properties.
5. Analyse convergence with respect to the time step.
6. Develop a reproducible computational physics project.

---


## 10. Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical computations |
| Matplotlib | Scientific visualization |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Project hosting |

---

## 11. Author

**Karl-Orion**

GitHub Repository:

https://github.com/Karl-Orion/plasma-particle-sim

---

*This project is developed for educational and scientific exploration of charged particle dynamics and numerical methods in plasma physics.*
