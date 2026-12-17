#!/usr/bin/env python3
"""Oracle for field2d/custom-multi-shape-conductor-rdc: one solid conductor made of two touching
rectangles in the free geometry (issue #293).

At f = 0 the current density in a solid conductor is uniform, so the P1 solution gives
R' = 1/(σ·S) with the meshed conductor area S exactly, whatever the triangulation. Two
rectangles w1 × t and w2 × t that touch along a full side form one conductor of area
(w1 + w2)·t: the same R' as a single rectangle (w1 + w2) × t. A conductor that loses one of
its shapes, or a model in which each shape carries the full current, gives a different R'
(twice or half the value). At DC, a merge that keeps the shapes as parallel parts or treats the
shared edge as a cut still gives the same R', so this case does not detect those.

Usage: python3 tests/reference/field2d/custom-multi-shape-conductor-rdc/oracle.py
(exit 0 = case.json agrees)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import oracle_util  # noqa: E402


def compute(inp: dict) -> dict:
    model = inp["model"]
    shapes = {x["name"]: x for x in model["shapes"]}
    cond = model["conductors"][0]
    sigma = next(
        m for m in model["materials"] if m["name"] == shapes[cond["shapes"][0]]["material"]
    )["sigma"]
    area = sum(
        (shapes[n]["x1"] - shapes[n]["x0"]) * (shapes[n]["y1"] - shapes[n]["y0"])
        for n in cond["shapes"]
    )
    return {"results": [{"f_hz": 0.0, "r_ohm_per_m": 1 / (sigma * area)}]}


if __name__ == "__main__":
    oracle_util.run(__file__, compute, rel_tol=1e-12, abs_tol=0.0)
