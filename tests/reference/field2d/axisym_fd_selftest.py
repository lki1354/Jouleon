#!/usr/bin/env python3
"""Self-test of the reference solver ``axisym_fd.py`` (issue #293), independent of Jouleon.

1. Long cored solenoid (natural boundaries, radial links): L against the closed form of
   ``axisym_solenoid.py`` at h = 0.5, 0.25, 0.125 mm; second order, |error| < 1e-6 at the
   finest grid.
2. Manufactured solution ψ = (R²r² − r⁴)·sin(πz/Z) with constant ν and ψ = 0 on all sides
   (exercises the axial links): J = ν·[8r + (π/Z)²·(R²r − r³)]·sin(πz/Z) from
   −∂r(ν/r·∂rψ) − ∂z(ν/r·∂zψ) = J; the largest nodal error must fall by about 4 per halving.

Usage: python3 -I tests/reference/field2d/axisym_fd_selftest.py  (exit 0 = passed, a few s)
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402

import axisym_fd as fd  # noqa: E402

MU0 = fd.MU0


def solenoid() -> bool:
    a, b, c, height, n = 5e-3, 7e-3, 12e-3, 10e-3, 100.0
    mu_r = 1000.0
    h0 = n / height
    inner = b / 2 * ((b**3 - a**3) / 3 - a * a * (b - a)) - ((b**4 - a**4) / 4 - a**3 * (b - a)) / 3
    exact = n * MU0 * mu_r * h0 * math.pi * a * a + n * 2 * math.pi * MU0 * h0 / (b - a) ** 2 * inner
    errors = []
    for h in (0.5e-3, 0.25e-3, 0.125e-3):
        r = fd.grid_lines([0.0, a, b, c], h)
        z = fd.grid_lines([0.0, height], h)
        j = n / ((b - a) * height)
        sides = {"z_min": "natural", "z_max": "natural", "r_max": "natural"}
        lv = fd.inductance(r, z, [(0, 0, a, height, mu_r, 0.0), (a, 0, b, height, 1.0, j)], sides, 1.0)
        errors.append(lv / exact - 1.0)
    print(f"solenoid: relative errors {errors}")
    return abs(errors[-1]) < 1e-6 and abs(errors[0] / errors[1]) > 3.5


def manufactured() -> bool:
    big_r, big_z = 10e-3, 8e-3
    nu = 1.0 / MU0
    errors = []
    for n in (20, 40, 80):
        r = np.linspace(0.0, big_r, n + 1)
        z = np.linspace(0.0, big_z, n + 1)
        rc = 0.5 * (r[:-1] + r[1:])[:, None]
        zc = 0.5 * (z[:-1] + z[1:])[None, :]
        k = math.pi / big_z
        j = nu * (8 * rc + k * k * (big_r**2 * rc - rc**3)) * np.sin(k * zc)
        sides = {"z_min": "dirichlet", "z_max": "dirichlet", "r_max": "dirichlet"}
        psi, _ = fd.solve(r, z, np.full(j.shape, nu), j, sides)
        exact = (big_r**2 * r[:, None] ** 2 - r[:, None] ** 4) * np.sin(k * z[None, :])
        errors.append(float(np.max(np.abs(psi - exact)) / np.max(np.abs(exact))))
    ratios = [errors[i] / errors[i + 1] for i in range(2)]
    print(f"manufactured: max nodal errors {errors}, ratios {ratios}")
    return all(3.5 < q < 4.5 for q in ratios)


if __name__ == "__main__":
    ok = solenoid() & manufactured()
    print("passed" if ok else "FAILED")
    sys.exit(0 if ok else 1)
