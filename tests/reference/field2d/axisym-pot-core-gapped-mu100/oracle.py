#!/usr/bin/env python3
"""Oracle for field2d/axisym-pot-core-gapped-mu100: inductance of a pot core with an air gap in the centre leg
(axisymmetric custom F2, issue #293), computed with the independent finite-volume solver in ψ of
``axisym_fd.py`` (box method on a rectilinear grid, direct block solve, no finite elements).

The grid has spacing h in the core and winding region and grows by 1.15 per cell to the box.
At the gap edges and the inner core corners the field is singular, so the solver converges like
h^1.3 (observed); the value is the Richardson extrapolation of h = 62.5 µm, 31.25 µm,
15.625 µm (several minutes: about 18 CPU-minutes on a 4-core cloud container). The solver
reproduces the closed form of the long cored solenoid (``axisym_solenoid.py``) to 2e-7 at
h = 0.125 mm and a manufactured solution at second order, see ``axisym_fd_selftest.py``.

Usage: python3 tests/reference/field2d/axisym-pot-core-gapped-mu100/oracle.py  (exit 0 = case.json agrees)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle_util  # noqa: E402

oracle_util.bootstrap(__file__)
import axisym_fd as fd  # noqa: E402

STEPS = [62.5e-6, 31.25e-6, 15.625e-6]  # m


def compute(inp: dict) -> dict:
    assert inp["frequencies"] == [0.0]
    values = [fd.mirrored_model_inductance(inp["model"], h) for h in STEPS]
    l, p = fd.richardson(values)
    print(f"  grid sequence {values} H, observed order {p:.2f}, extrapolated {l} H")
    return {"results": [{"f_hz": 0.0, "l_matrix_h": [[l]]}]}


if __name__ == "__main__":
    oracle_util.run(__file__, compute, rel_tol=1e-9, abs_tol=0.0)
