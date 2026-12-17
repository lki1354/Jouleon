# Pot core with an air gap in the centre leg (axisymmetric F2)

Status **`active`** (issue #293, follow-up of the v2.9.0 physics review). The sibling case
`axisym-pot-core-gapped-mu100` is the same geometry with μ_r = 100.

## Geometry (generic example, not a real core)

r–z half plane, mirror-symmetric about z = 0, lengths in mm: centre leg 0 ≤ r ≤ 5 with a gap
|z| < 0.25 (0.5 mm total), outer wall 10 ≤ r ≤ 12, plates 4 ≤ |z| ≤ 6 over 0 ≤ r ≤ 12 (window
5 … 10 × −4 … 4), stranded winding 5.5 ≤ r ≤ 9.5, |z| ≤ 3.5 with N = 20 turns, air box
r ≤ 20, |z| ≤ 20 with A = 0 on its outline (ψ = 0 on the axis). Linear core μ_r = 10⁴.

The field is not one-dimensional anywhere: the flux turns from axial (centre leg, outer wall) to
radial (plates), B_r ≠ 0 inside the high-permeability core, and the gap fringes into the window.
No closed form exists, so the reference is an independent numerical solver.

## Reference: finite volumes in ψ (`../axisym_fd.py`)

Same physics, different method and code: the box (vertex-centred finite-volume) method for
−∂r(ν/r·∂rψ) − ∂z(ν/r·∂zψ) = J on a rectilinear grid through every material edge, exact 1D
link conductances for the 1/r weight, a direct block-tridiagonal solve, L = 2π·Σψ·b/I² (the
discrete energy). Mirror symmetry: only z ≥ 0 is solved with ∂ψ/∂z = 0 on z = 0, L = 2·L_half.

Checks of the solver itself (`../axisym_fd_selftest.py`):

- long cored solenoid (`axisym-solenoid-core-l`, closed form `axisym_solenoid.py`): −3.3e-6,
  −8.3e-7, −2.1e-7 at h = 0.5, 0.25, 0.125 mm (second order);
- manufactured solution ψ = (R²r² − r⁴)·sin(πz/Z) with constant ν (exercises the axial
  links): the nodal error falls by 4 per halving of h;
- this case: h = 62.5, 31.25, 15.625 µm give 95.174, 95.328, 95.390 µH, observed order 1.30
  (singular field at the gap edges and inner core corners), Richardson limit 95.433 µH
  (0.045 % above the finest grid). μ_r = 100: 59.912, 59.980, 60.008 µH, order 1.32, 60.026 µH.

Plausibility: the ideal gap formula μ0·N²·π·r1²/g = 79.0 µH ignores fringing and the window
leakage; both add inductance, the field solution is 21 % higher.

## Tolerance

Jouleon P1 with max_element_size 0.2 mm (2.5 elements across the gap): 94.743 µH (−0.72 %),
μ_r = 100: 59.715 µH (−0.52 %). P1 converges like h^1.3 here for the same reason as the
reference solver; 1.5 % leaves room for mesher changes without hiding a wrong formulation (the
earlier A_φ kernel was tens of per cent off at μ_r = 1000). Conforming P1 under a current
source underestimates the energy, so a low value is the expected sign. Slow case (about 1.5 s in
release); the oracle needs several minutes.
