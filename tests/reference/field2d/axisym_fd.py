"""Independent finite-volume solver for axisymmetric magnetostatics in the flux function
ψ = r·A_φ, used by the gapped pot core cases (``axisym-pot-core-gapped*``, issue #293).

NumPy only, no Jouleon, no finite elements. SI units.

Equation (body of revolution, φ-directed current density J in A/m², reluctivity ν = 1/μ):

    −∂/∂r(ν/r·∂ψ/∂r) − ∂/∂z(ν/r·∂ψ/∂z) = J

(from ∇×(ν∇×A) = J with B = ∇ψ×φ̂/r; the energy is W = π∫ν|∇ψ|²/r dr dz, the flux through
the circle of radius r at height z is 2π·ψ). ψ = 0 on the axis.

Discretisation: the box (vertex-centred finite-volume) method on a rectilinear grid whose lines
contain every material edge. ν and J are constant per cell. The conductance between two
neighbouring vertices is the exact 1D one of the half cells on either side of the link:

- radial link (r_i … r_i+1) through a cell of height Δz/2: 2ν·(Δz/2)/(r_i+1² − r_i²)
  (series resistance ∫ r/ν dr, exact for the 1/r weight);
- axial link (z_j … z_j+1) through the half cell r_a … r_b: ν·ln(r_b/r_a)/Δz.

The right-hand side of a vertex is ∫J over its dual cell (quarter cells). The inductance of a
stranded winding with N turns and current I spread uniformly over its r–z area S
(J = N·I/S) is L = Ψ/I = 2π·Σ ψ_v·b_v / I², with b_v the right-hand side (flux linkage
N/S·∫2πψ dA evaluated with the same quadrature as the source, the discrete energy identity
L·I² = 2W).

Boundaries: ψ = 0 on r = 0; each of the sides z = z_min, z = z_max, r = r_max is either
Dirichlet ψ = 0 or natural (∂ψ/∂n = 0: B_r = 0 on a z face, B_z = 0 on an r face).

Solver: the system is block tridiagonal (one block per z line, tridiagonal in r); it is solved
directly by block Gaussian elimination (block Thomas algorithm) with dense NumPy blocks.

References: R. Albanese, G. Rubinacci, "Finite element methods for the solution of 3D eddy
current problems", Adv. Imaging Electron Phys. 102 (1998) (ψ formulation); S. V. Patankar,
*Numerical Heat Transfer and Fluid Flow*, Hemisphere 1980, ch. 4 (box method, harmonic
conductances).
"""

from __future__ import annotations

import math

import numpy as np

MU0 = 1.25663706212e-6  # H/m, CODATA 2018


def grid_lines(breaks: list[float], h: float, grade_last: float = 1.0) -> np.ndarray:
    """Grid coordinates (m) through every value of `breaks` (sorted), spacing ≤ `h` in m in
    every interval; the last interval grows geometrically by `grade_last` (≥ 1) from `h`."""
    xs = [breaks[0]]
    for k, (a, b) in enumerate(zip(breaks[:-1], breaks[1:])):
        last = k == len(breaks) - 2
        if last and grade_last > 1.0:
            # Spacings h·g^m until the end is reached, then scaled to land on b.
            steps = []
            s = h
            while sum(steps) + s < b - a:
                steps.append(s)
                s *= grade_last
            steps.append(s)
            steps = np.array(steps) * (b - a) / sum(steps)
            xs.extend((a + np.cumsum(steps)).tolist())
        else:
            n = max(1, math.ceil((b - a) / h - 1e-9))
            xs.extend((a + (b - a) * np.arange(1, n + 1) / n).tolist())
    return np.array(xs)


def solve(r: np.ndarray, z: np.ndarray, nu: np.ndarray, j: np.ndarray, sides: dict) -> tuple:
    """ψ on the grid (Wb/rad) and the vertex right-hand side b (A).

    `r` (Nr+1, r[0] = 0) and `z` (Nz+1) are the grid lines in m, `nu` and `j` (Nr × Nz) the
    cell reluctivity in m/H and current density in A/m², `sides` maps "z_min", "z_max",
    "r_max" to "dirichlet" or "natural". Returns (psi of shape (Nr+1, Nz+1), b of that shape).
    """
    nr, nz = len(r) - 1, len(z) - 1
    dr, dz = np.diff(r), np.diff(z)
    # Radial conductance of link i (r_i … r_i+1) at vertex row jz: half cells below and above.
    gr_cell = 2.0 * nu / (r[1:] ** 2 - r[:-1] ** 2)[:, None]  # per unit height, (nr, nz)
    gr = np.zeros((nr, nz + 1))
    gr[:, :-1] += gr_cell * dz[None, :] / 2
    gr[:, 1:] += gr_cell * dz[None, :] / 2
    # Axial conductance of link jz (z_j … z_j+1) at vertex column i: half cells left and right.
    rm = 0.5 * (r[:-1] + r[1:])
    gz = np.zeros((nr + 1, nz))
    with np.errstate(divide="ignore"):
        left = np.where(r[1:] > 0, np.log(r[1:] / rm), 0.0)  # cell i, half next to vertex i+1
        right = np.where(r[:-1] > 0, np.log(rm / np.where(r[:-1] > 0, r[:-1], 1.0)), np.inf)
    gz[1:, :] += nu * left[:, None] / dz[None, :]
    gz[:-1, :] += nu * right[:, None] / dz[None, :]
    gz[0, :] = 0.0  # axis column is Dirichlet ψ = 0 (its half cell weight ln(r/0) is unused)
    # Right-hand side: quarter cells.
    q = j * dr[:, None] * dz[None, :] / 4
    b = np.zeros((nr + 1, nz + 1))
    b[:-1, :-1] += q
    b[1:, :-1] += q
    b[:-1, 1:] += q
    b[1:, 1:] += q
    # Unknown vertices: i = 1 … nr (nr only if r_max is natural), jz range by the z sides.
    i_hi = nr if sides["r_max"] == "natural" else nr - 1
    j_lo = 0 if sides["z_min"] == "natural" else 1
    j_hi = nz if sides["z_max"] == "natural" else nz - 1
    ii = np.arange(1, i_hi + 1)
    rows = list(range(j_lo, j_hi + 1))
    m = len(ii)

    def block(jz: int) -> np.ndarray:
        a = np.zeros((m, m))
        diag = np.zeros(m)
        # radial links to i−1 and i+1
        g_lo = gr[ii - 1, jz]  # link (i−1, i)
        diag += g_lo
        g_hi = np.where(ii < nr, gr[np.minimum(ii, nr - 1), jz], 0.0)  # link (i, i+1)
        diag += g_hi
        off = g_hi[:-1]
        a[np.arange(m - 1), np.arange(1, m)] = -off
        a[np.arange(1, m), np.arange(m - 1)] = -off
        # axial links to jz−1 and jz+1 (present in the grid even if the neighbour is fixed)
        if jz > 0:
            diag += gz[ii, jz - 1]
        if jz < nz:
            diag += gz[ii, jz]
        a[np.arange(m), np.arange(m)] = diag
        return a

    # Block Thomas: A_k ψ_k − c_{k−1} ψ_{k−1} − c_k ψ_{k+1} = b_k with c_k = gz[ii, row_k].
    # Elimination: D_k = A_k − c_{k−1}·D_{k−1}⁻¹·c_{k−1}, g_k = b_k + c_{k−1}·D_{k−1}⁻¹·g_{k−1};
    # back substitution ψ_k = D_k⁻¹·(g_k + c_k·ψ_{k+1}). To keep the memory at about
    # 2·√n blocks, D⁻¹ and g are stored only at checkpoints and recomputed per segment.
    n = len(rows)
    coup = [gz[ii, rows[k]] if k < n - 1 else np.zeros(m) for k in range(n)]

    def step(k: int, d_prev_inv, g_prev):
        a = block(rows[k])
        g = b[ii, rows[k]].copy()
        if k > 0:
            c = coup[k - 1]
            a -= c[:, None] * d_prev_inv * c[None, :]
            g += c * (d_prev_inv @ g_prev)
        return np.linalg.inv(a), g

    seg = max(1, int(math.isqrt(n)))
    checkpoints = {}
    d_inv, g = None, None
    for k in range(n):
        if k % seg == 0:
            checkpoints[k] = (d_inv, g)
        d_inv, g = step(k, d_inv, g)
    psi = np.zeros((nr + 1, nz + 1))
    nxt = np.zeros(m)
    for start in sorted(checkpoints, reverse=True):
        stop = min(start + seg, n)
        d_inv, g = checkpoints[start]
        saved = []
        for k in range(start, stop):
            d_inv, g = step(k, d_inv, g)
            saved.append((d_inv, g))
        for k in range(stop - 1, start - 1, -1):
            d_inv, g = saved[k - start]
            cur = d_inv @ (g + coup[k] * nxt)
            psi[ii, rows[k]] = cur
            nxt = cur
    return psi, b


def paint(r: np.ndarray, z: np.ndarray, rects: list[tuple]) -> tuple[np.ndarray, np.ndarray]:
    """Cell reluctivity (m/H) and current density (A/m²) from `rects`
    [(r0, z0, r1, z1, mu_r, j), ...] painted in order (later ones on top) over air."""
    rc = 0.5 * (r[:-1] + r[1:])
    zc = 0.5 * (z[:-1] + z[1:])
    nu = np.full((len(rc), len(zc)), 1.0 / MU0)
    jj = np.zeros_like(nu)
    for r0, z0, r1, z1, mu_r, j in rects:
        sel = ((rc > r0) & (rc < r1))[:, None] & ((zc > z0) & (zc < z1))[None, :]
        nu[sel] = 1.0 / (MU0 * mu_r)
        jj[sel] = j
    return nu, jj


def inductance(r, z, rects, sides, current: float) -> float:
    """L in H of the winding whose current density in `rects` corresponds to `current` (A)."""
    nu, jj = paint(r, z, rects)
    psi, b = solve(r, z, nu, jj, sides)
    return 2 * math.pi * float(np.sum(psi * b)) / current**2


def mirrored_model_inductance(model: dict, h: float, grade: float = 1.15) -> float:
    """L in H of the single stranded coil of an axisymmetric custom model (JSON layout of the
    case, all shapes axis-aligned rectangles, the first shape the air box with A = 0 on its
    outline, every other shape mirror-symmetric about z = 0 as a whole) on a grid of spacing
    `h` (m) up to the outermost non-box shape, graded by `grade` to the box.

    The mirror symmetry gives B_r = 0 on z = 0, so only z ≥ 0 is solved, with the natural
    condition there: ψ and the flux linkage per turn are the same in both halves, so
    L = 2·L_half with the half winding carrying N/2 turns at the same current density.
    """
    assert model["model_kind"]["kind"] == "axisymmetric"
    shapes = model["shapes"]
    assert all(s["type"] == "rectangle" for s in shapes)
    box = shapes[0]
    assert box["x0"] == 0.0 and box["y0"] == -box["y1"]
    (bc,) = model["boundary_conditions"]
    assert bc["on"] == {"shape": box["name"]} and bc["condition"]["type"] == "dirichlet"
    assert bc["condition"]["value"] == 0.0
    (cond,) = model["conductors"]
    assert cond["kind"] == "stranded"
    mu = {m["name"]: m.get("mu_r", 1.0) for m in model["materials"]}
    inner = shapes[1:]
    # Mirror symmetry of the whole set of inner shapes.
    key = lambda s: (s["material"], s["x0"], s["x1"])  # noqa: E731
    halves = sorted((key(s), s["y0"], s["y1"]) for s in inner)
    mirrored = sorted((key(s), -s["y1"], -s["y0"]) for s in inner)
    assert halves == mirrored, "the inner shapes are not mirror-symmetric about z = 0"
    wdg = [s for s in inner if s["name"] in cond["shapes"]]
    area = sum((s["x1"] - s["x0"]) * (s["y1"] - s["y0"]) for s in wdg)
    j = cond["turns"] * 1.0 / area  # A/m² at I = 1 A
    rects = []
    for s in inner:
        z0, z1 = max(s["y0"], 0.0), s["y1"]
        if z1 <= 0.0:
            continue
        rects.append((s["x0"], z0, s["x1"], z1, mu[s["material"]], j if s in wdg else 0.0))
    r_breaks = sorted({0.0, box["x1"], *(x for s in inner for x in (s["x0"], s["x1"]))})
    z_breaks = sorted({0.0, box["y1"], *(max(y, 0.0) for s in inner for y in (s["y0"], s["y1"]))})
    r = grid_lines(r_breaks, h, grade)
    z = grid_lines(z_breaks, h, grade)
    sides = {"z_min": "natural", "z_max": "dirichlet", "r_max": "dirichlet"}
    return 2.0 * inductance(r, z, rects, sides, 1.0)


def richardson(values: list[float]) -> tuple[float, float]:
    """Extrapolated limit and observed order p of a sequence computed with h, h/2, h/4
    (last three values): L∞ = L3 + (L3 − L2)/(2^p − 1), 2^p = (L2 − L1)/(L3 − L2)."""
    l1, l2, l3 = values[-3:]
    ratio = (l2 - l1) / (l3 - l2)
    assert ratio > 1.0, f"not in the asymptotic range: ratio {ratio}"
    return l3 + (l3 - l2) / (ratio - 1.0), math.log2(ratio)
