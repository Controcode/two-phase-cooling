"""
Author: Rishabh Dev

1D Heat Equation Solver using FTCS.
This project was made to understand transient heat conduction,
finite difference method, and stability condition.
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt


def make_grid(length=1.0, n=101):
    """Create the 1D space grid."""
    x = np.linspace(0, length, n)
    dx = x[1] - x[0]
    return x, dx


def initial_temp(n, ambient=20.0, peak=100.0):
    """Initial temperature profile with a hot spot in the middle."""
    T = np.full(n, ambient)
    center = n // 2
    spread = n // 10

    i = np.arange(n)
    pulse = (peak - ambient) * np.exp(-0.5 * ((i - center) / spread) ** 2)
    T += pulse
    return T


def apply_bc(T, left=20.0, right=20.0):
    """Fixed temperature at both ends."""
    T[0] = left
    T[-1] = right
    return T


def ftcs_step(T, r):
    """One FTCS time step."""
    T_new = T.copy()
    T_new[1:-1] = T[1:-1] + r * (T[2:] - 2 * T[1:-1] + T[:-2])
    return T_new


def solve(length=1.0, n=101, total_time=100.0, dt=0.2, alpha=1.6e-4):
    x, dx = make_grid(length, n)
    r = alpha * dt / (dx * dx)

    print("Simulation details")
    print(f"Length           : {length} m")
    print(f"Grid points      : {n}")
    print(f"dx               : {dx:.5f} m")
    print(f"dt               : {dt:.3f} s")
    print(f"alpha            : {alpha:.2e} m^2/s")
    print(f"stability number : {r:.4f}")
    print(f"total time       : {total_time} s")

    if r > 0.5:
        print("\nError: FTCS is unstable here. Reduce dt or increase dx.")
        sys.exit(1)

    steps = int(total_time / dt)
    T = initial_temp(n)
    T = apply_bc(T)

    save_steps = {
        0: "t = 0 s",
        int(0.20 * steps): f"t = {0.20 * total_time:.1f} s",
        int(0.50 * steps): f"t = {0.50 * total_time:.1f} s",
        steps: f"t = {total_time:.1f} s",
    }

    saved = {0: ("t = 0 s", T.copy())}

    for s in range(1, steps + 1):
        T = ftcs_step(T, r)
        T = apply_bc(T)

        if s in save_steps:
            saved[s] = (save_steps[s], T.copy())

    return x, saved


def plot_results(x, saved, out_file):
    plt.figure(figsize=(9, 5.5), dpi=300)

    styles = ["k--", "b-", "g-", "r-"]
    for idx, (_, (label, T)) in enumerate(saved.items()):
        plt.plot(x, T, styles[idx % len(styles)], linewidth=2, label=label)

    plt.title("1D Heat Conduction using FTCS")
    plt.xlabel("Position x (m)")
    plt.ylabel("Temperature (°C)")
    plt.grid(True, linestyle=":", alpha=0.7)
    plt.legend()
    plt.tight_layout()

    out_dir = os.path.dirname(out_file)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    plt.savefig(out_file)
    plt.close()
    print(f"\nSaved plot to: {out_file}")


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    out_file = os.path.join(base_dir, "output", "temperature_profile.png")

    x, saved = solve(
        length=1.0,
        n=101,
        total_time=100.0,
        dt=0.20,
        alpha=1.6e-4,
    )
    plot_results(x, saved, out_file)


if __name__ == "__main__":
    main()