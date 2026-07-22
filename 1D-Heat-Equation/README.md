# Module 1 – 1D Heat Equation Solver

This is my first project while learning numerical methods for heat transfer.

The objective of this project is to solve the transient 1D heat conduction equation using the Explicit Finite Difference Method (FTCS) in Python and understand how temperature changes with time.

---

## Governing Equation

The transient heat conduction equation is

\[
\frac{\partial T}{\partial t}
=
\alpha
\frac{\partial^2T}{\partial x^2}
\]

where

- \(T\) = Temperature
- \(t\) = Time
- \(x\) = Position along the rod
- \(\alpha\) = Thermal diffusivity

---

## Assumptions

For simplicity, I considered:

- One-dimensional heat conduction
- Constant thermal diffusivity
- No internal heat generation
- Fixed temperature at both ends of the rod
- Heat loss from the sides is neglected

---

## Numerical Method

I used the **Forward Time Centered Space (FTCS)** finite difference method.

The update equation used in the program is

\[
T_i^{n+1}
=
T_i^n
+
r
\left(
T_{i+1}^n
-
2T_i^n
+
T_{i-1}^n
\right)
\]

where

\[
r=\frac{\alpha\Delta t}{\Delta x^2}
\]

Since FTCS is an explicit method, it is only stable when

\[
r \le 0.5
\]

The program checks this condition before starting the simulation.

---

## Initial and Boundary Conditions

- Initial temperature is a Gaussian heat pulse at the center of the rod.
- Ambient temperature is 20 °C.
- Both ends of the rod are kept fixed at 20 °C throughout the simulation.

---

## How to Run

Install the required packages

```bash
pip install -r ../requirements.txt
```

Run the program

```bash
python heat_equation_1d.py
```

---

## Output

The program prints the simulation parameters such as

- Grid spacing
- Time step
- Thermal diffusivity
- Stability number

It also generates the temperature distribution at different time steps and saves the figure in

```
output/temperature_profile.png
```

---

## What I Learned

Through this project I learned

- How the 1D heat equation is solved numerically.
- Basics of the FTCS finite difference method.
- Why the stability condition \(r \le 0.5\) is important.
- Using NumPy for numerical calculations.
- Plotting simulation results with Matplotlib.

---

## Future Work

Some improvements I want to add in the future are

- Implicit finite difference method
- Comparison with the analytical solution
- 2D heat equation solver
- Convection–diffusion problems