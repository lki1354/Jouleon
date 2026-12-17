# Physics validation (role `physics-verifier`)

Owned paths: `tests/reference/**`, `tests/oracle/**`. Read-only everywhere else.

The physics-verifier is the independent check that Jouleon computes the right numbers. It
(1) writes reference cases with independently derived results, (2) reviews every PR that changes
physics with the [review checklist](review-checklist.md), and (3) keeps the catalogue below growing
ahead of the implementation (cases with `"status": "pending"`).

## Principles

1. **Independence.** Expected values come from closed forms, literature, measurements or another
   solver, never from Jouleon. Write the derivation down. If you used a script, commit it as
   `oracle.py` (NumPy/SciPy only, no Jouleon import).
2. **Check the model, not only the code.** Is the formula valid for the stated range (CCM vs. DCM,
   δ vs. conductor size, linear vs. saturated)? Are assumptions stated in the doc comment?
3. **Units and dimensions.** Every formula is dimensionally consistent; peak vs. RMS phasors, °C vs.
   K, per-unit-length vs. total are explicit.
4. **Convergence, not single numbers,** for anything discretised (time step, mesh): the error must
   fall at the expected order when refining.
5. **Conservation.** Energy and charge balances close within the solver tolerance.

## Tolerances

| Kind of check | Typical tolerance | Reason to write down |
|---------------|-------------------|----------------------|
| Closed-form arithmetic in the model (mode 1) | rel 1e-9 … 1e-12 | floating point only |
| Iterative solution (fixed point, Newton) | ≥ 10 × the solver stop criterion | stop criterion |
| Time integration | from a dt study: error ratio ≈ 2^p when halving dt (p = 2 for trapezoidal/BDF2) | method order |
| FEM at default mesh vs. exact solution | 0.5 % (static), 1 % (eddy current up to h/δ = 10) | discretisation |
| FEM convergence order (P1) | L2 order 2 ± 0.2, energy order 1 ± 0.2 | theory |
| Literature approximation formulas (e.g. microstrip) | accuracy of the formula, typically 1–2 % | formula accuracy |
| Other solvers (FEMM, Elmer, GetDP) | 1–2 % | their mesh and model differences |
| Measurements | stated measurement uncertainty plus model error, typically 5–10 % | uncertainty budget |

## Case catalogue

Status: ✓ exists, ○ to do. The ids are folder names under `tests/reference/`.

### Losses and topologies (mode 1, phase 0–1)

| Id | Check | Expected value |
|----|-------|----------------|
| ✓ `topology/buck-48v-12v-20a-si` | RMS split, linear E_sw scaling, T_j fixed point | closed form, see its README |
| ○ `topology/buck-zero-ripple` | ΔI = 0: I_rms,HS = I·√D | closed form |
| ○ `topology/buck-runaway` | R_th·P_c0·α ≥ 1 → error, not a number | tool error |
| ○ `topology/half-bridge-m0` | Symmetric half bridge: equal device losses | symmetry |
| ✓ `topology/b6-spwm-igbt` | IGBT/diode conduction, sine PWM: P_T = U_CE0·Î·(1/(2π) + m·cosφ/8) + r_CE·Î²·(1/8 + m·cosφ/(3π)); P_D = U_F0·Î·(1/(2π) − m·cosφ/8) + r_F·Î²·(1/8 − m·cosφ/(3π)); switching P_T,sw = f_sw·(E_on+E_off)·(Î/(π·I_ref))·(U_dc/U_ref) | standard application-note formulas; diode recovery read as `reverse_recovery_w` (also `b6-shared-heatsink*`) |
| ✓ `losses/steinmetz-ige-sine` | iGSE with sinusoidal B equals the original Steinmetz equation P_v = k·f^α·B̂^β; k_i = k/((2π)^(α−1)·∫|cos θ|^α·2^(β−α) dθ), rel 1e-9 | identity, Venkatachalam 2002 |
| ✓ `losses/igse-triangle` | Piecewise-linear iGSE, triangle B with duty D: P_v = k_i·ΔB^β·f^α·(D^(1−α) + (1−D)^(1−α)), rel 1e-9 | Venkatachalam 2002 |
| ✓ `losses/dowell-foil` | Winding factor F_R = φ1(Δ) + (2/3)(m² − 1)·φ2(Δ), φ1 = Δ·(sinh 2Δ + sin 2Δ)/(cosh 2Δ − cos 2Δ), φ2 = Δ·(sinh Δ − sin Δ)/(cosh Δ + cos Δ); m = 4, Δ = 1e-3 … 3, rel 1e-8 (μ0 choice) | Dowell 1966 |
| ✓ `losses/copper-tc` | ρ(T) = ρ20·(1 + 0.00393·(T − 20 °C)) for copper, ρ20 = 1/58 Ω·mm²/m; 120 °C, rel 1e-9 | material data, IEC 60028 |
| ✓ `losses/winding-harmonic-triangle` | P_cu = I_dc²·R_dc + Σ I_n,rms²·R_dc·F_R(n·f) for a buck triangle (I_n from the closed-form Fourier series), F_R ∝ √f above a corner; infinite series via Hurwitz zeta, tolerance from the remainder bound of 32 harmonics | closed form |
| ✓ `losses/dowell-foil-hot` | Dowell F_R at 100 °C with ρ(T) = ρ20·(1 + α20·ΔT) in δ (Δ falls by √1.3144); F_R normalised to R_dc(T), rel 1e-8 | Dowell 1966, IEC 60028 |
| ✓ `losses/steinmetz-fit-range-*` | P_v = k·f^α·B̂^β returned outside the fit range (f or B̂) with a fit-range warning, none inside (`expect_warnings`, pending, BETA-CORE-01) | closed form |
| ✓ `topology/buck-ripple-from-l` | ΔI = (V_in − V_out)·D/(L·f_sw) from L, then mode-1 losses; inconsistent L and i_ripple → error (pending, BETA-CORE-01) | closed form |
| ✓ `magnetics/fit-range-triangle-*` | Steinmetz fit range for triangular flux checked at the iGSE segment equivalent frequency f_eq,j = \|ΔB_j\|/(2·ΔB·Δt_j) (rise f/(2D), fall f/(2(1−D))), at most one warning per bound; P_v = k_i·ΔB^β·f^α·(D^(1−α) + (1−D)^(1−α)); f_eq rel 1e-12, P_v rel 1e-9 (P6-CORE-01) | loss equivalence with a symmetric triangle by bisection, Venkatachalam 2002, Sullivan 2010, Mühlethaler 2012 |
| ✓ `examples/*` | Example projects (`examples/projects/`) through `evaluate_project`: buck + inductor, half bridge, B6 on a heat sink, project with an embedded user component (format 7, equal to the built-in part), rel 1e-6 | reference-case oracles |
| ✓ `magnetics/dc-bias-buck-*` | DC-bias warning of the buck inductor: B_dc = L·I_dc/(N·A_e) against ΔB/2 (strict), warning above (20 A), none at the CCM/DCM boundary (2 A); P_core unchanged, rel 1e-9 (V1-CORE-01) | closed form, Mühlethaler 2012 |

### V2.0: mode 4, magnetics designer, optimizer (V20-VER-01, #201)

| Id | Check | Expected value |
|----|-------|----------------|
| ✓ `mission/rc-step`, `mission/rc-step-trapezoidal` | Single RC power step: exact update rel 1e-9; trapezoidal at τ/100 within 1e-3 of the rise (pending, tool `simulate_mission`) | closed form |
| ✓ `mission/periodic-square` | Periodic square load: θ_max = P·R·(1 − e^(−t_on/τ))/(1 − e^(−T/τ)), θ_min = θ_max·e^(−(T − t_on)/τ); converged rainflow cycle (pending) | closed form |
| ✓ `mission/energy-balance` | Two-stage Cauer: node temperatures by matrix exponential, ∫P dt = Σ C·θ(end) + ∫ heat to ambient (pending) | closed form + quadrature |
| ✓ `mission/rainflow-astm-e1049` | ASTM E1049-85 §5.4.4 Fig. 6 example, cycles in counting order (pending, tool `rainflow`) | literature |
| ✓ `examples/buck-drive-cycle-mission` | Mode 4 of the drive-cycle example: T_j 0.02 K, energy 2e-4 (explicit-coupling bias bound written) (pending, tool `evaluate_mission`) | independent ODE model (quasi-static junctions, solve_ivp) |
| ✓ `losses/dowell-delta1-m1…m5` | Dowell F_R at Δ = 1, m = 1 … 5, rel 1e-8; low-Δ limit 1 + (5m² − 1)/45·Δ⁴ at Δ = 0.05, abs 1e-10 | Dowell 1966 eq. (16), NumPy complex form + ODE |
| ✓ `magnetics/design-*` | Designer: McLyman fringing F = 1 + (l_g/√A_e)·ln(2G/l_g) (cm form), L = μ0N²A_e/((l_e − l_g)/μ_r + l_g/F), IEC 60205 toroid, iGSE, Dowell equivalent foil of round wire, McLyman ΔT = 450·ψ^0.826 (ψ in W/cm²); turns/gap proposal by hand (pending, tools `magnetics_design`, `propose_magnetics_design`) | closed forms, hand calculation |
| ✓ `optimize/buck-f-sw-isothermal` | f* = (R·k²·I_ref·V_ref/(6(E_on + E_off)·I·V_in))^(1/3), rel 1e-5 (pending, tool `optimize_project`); a·x + b/x and n* = I·√(R/P_sw) in `tests/oracle/optimizer_closed_forms.py` | closed form |
| ✓ `examples/buck-drive-cycle`, `buck-optimizer`, `buck-inductor-design` | Format-8 examples through `evaluate_project` at the base point, rel 1e-6 | reference-case oracles |
| ✓ `field2d/custom-axisym-loop-l` | Axisymmetric F2 loop inductance vs. Rosa/Grover, 1 % (slow) | literature + filament quadrature |
| ✓ `field2d/f6-axisym-hollow-cylinder` | Axisymmetric F6 log profile, 1e-3 of the span | closed form (Incropera §3.3.1) |
| ✓ `field2d/f6-transient-slab-first-mode` | Transient F6 slab vs. Fourier series, 1 % of the rise (pending, tool `field2d_thermal_transient`) | Carslaw & Jaeger §3.3 |
| ✓ `field2d/f2-saturated-gapped-ring` | Non-linear F2 gapped ring vs. 1D radial-filament circuit with the same B-H law, 2 % (pending, tool `field2d_inductance_curve`) | 1D magnetic-circuit oracle |

### Library data (datasheet import, phase 6)

| Id | Check | Expected value |
|----|-------|----------------|
| ✓ `library/propose-component-units` | `propose_component` converts printed units to SI (mΩ, nC, µJ/uJ, kV, °C/W = K/W) and keeps the page; rel 1e-12 (P6-LIB-01) | SI prefix definitions (BIPM SI Brochure, 9th ed., Table 7); fictional fixture `example-mosfet-650v` |
| ✓ `library/propose-component-implausible` | A lost prefix (45 Ω for a 45 mΩ R_DS(on)) is outside the plausible range 10 µΩ … 20 Ω → error | plausibility range |
| ✓ `library/propose-component-energy-prefix` | A lost µ on a small switching energy (e.g. 25 µJ read as 25 J) → error, e.g. by a cross-check E/(V_test·I_test) in 1 ns … 10 µs | order-of-magnitude bound E ≈ ½·V·I·(t_r + t_f) |

### Thermal

| Id | Check | Expected value |
|----|-------|----------------|
| ○ `thermal/foster-step` | Z_th(t) = Σ R_i·(1 − e^(−t/τ_i)), limits Z_th(0) = 0, Z_th(∞) = Σ R_i | closed form |
| ○ `thermal/rc-step` | Single RC: ΔT(t) = P·R·(1 − e^(−t/(RC))) | closed form |
| ○ `thermal/foster-cauer` | Cauer from Foster conversion gives the same Z_th(t) (rel 1e-9) and the same R_th | identity |
| ○ `thermal/shared-heatsink` | Two devices on one heat sink: node temperatures from the 3-node network solved by hand | linear algebra |
| ○ `thermal/coupled-closed-form` | Linear TC: T = (T_a + R·P0·(1 − 25α))/(1 − R·P0·α) | closed form |

### Transient circuits (phase 4)

Cases written test first (`pending`, P4-VER-01); proposed tools `transient_simulate` and
`periodic_steady_state`, see [`tests/reference/transient/README.md`](../../../tests/reference/transient/README.md).

| Id | Check | Expected value |
|----|-------|----------------|
| ✓ `transient/rc-step`, `transient/rl-step` | Step responses at dt = τ/100, rel 1e-4 (error estimate for 2nd-order methods); error order 2 under dt halving in the core tests (P4-CORE-01) and P4-VER-02 | closed form |
| ✓ `transient/rlc-ringdown` | Damped frequency ω_d = √(1/(LC) − (R/(2L))²) and decay α = R/(2L), rel 1e-3 | closed form |
| ✓ `transient/buck-ideal-ss` | Periodic steady state of an ideal buck: V_out = D·V_in, I_L = V_out/R, ΔI = (V_in − V_out)·D/(L·f_sw), ΔV ≈ ΔI/(8·f_sw·C); tolerances from a written error estimate | closed form + exact PWL steady state |
| ✓ `transient/half-bridge-ss` | DC-DC half bridge, R-L load to the midpoint: switch avg/RMS currents = mode-1 triangle forms, rel 1e-3 | closed form + exact PWL steady state |
| ✓ `transient/energy-balance` | Buck with R_on, R_L, ESR: ∫ p_in − ∫ p_out − Σ losses per period ≤ 1e-6·P_in | conservation |
| ✓ `transient/buck-mode1-vs-mode3` | `example-si-100v` buck: mode-3 losses and T_j = mode-1 `buck_losses`, rel 1e-3 (T_j abs 1e-3 K) | mode-1 closed form |
| ✓ `transient/buck-mode3-inductor-ccm` | Inductor core (iGSE on the simulated flux) and winding loss (spectrum of the simulated current, Dowell) in CCM = analytic triangle model, rel 1 % (pending, BETA-CORE-01) | closed form |
| ○ `transient/b6-*` | B6 template vs. mode-1 `b6_losses` (P4-CORE-04) | mode-1 closed form |

### V2.3: transformer element and new topologies (V23-VER-02, #239)

**Transformer element, wave 0** (V23-CORE-01): Rust verification tests in
`crates/jouleon-core/tests/circuit_transformer.rs`. Model: v_k = R_k·i_k + L_σk·di_k/dt +
n_k·L_m·di_m/dt, i_m = Σ n_j·i_j, **n_k = N_k/N_1** (the inverse of the templates'
n = N_p/N_s for two windings), L_m referred to winding 1, i_k from the dot a_k through the
winding. Reference formulas re-derived independently by the physics verifier (V23-VER-02).

| Test | Check | Expected value |
|------|-------|----------------|
| ✓ `ideal_ratio_with_resistive_load` | v_2 = (N_2/N_1)·v_1 for L_m → ∞ and small leakage; isolated secondary referenced; leakage drop ω(L_σ2 + n²L_σ1)·Î_2 = 4e-5 relative, trapezoidal (ωh)²/12 = 2e-5, tolerance 2e-4·n·V̂ | ideal transformer |
| ✓ `magnetizing_current_ramp_with_open_secondary` | DC step, R_1 = 0: i_1 = V·t/(L_m + L_σ1), v_2 = n·V·L_m/(L_m + L_σ1); both integration rules exact for a ramp; 1e-9 + 1e-12 A | closed form |
| ✓ `leakage_load_divider_in_sinusoidal_steady_state` | Phasors of the T model referred to winding 1: E = V_1·(Z_m ∥ Z_2/n²)/(Z_1 + Z_m ∥ Z_2/n²), I_2 = −n·E/Z_2, I_1 = V_1/(Z_1 + Z_m ∥ Z_2/n²); shooting from zero finds the same winding currents; P_src = ½ΣI_k²R_k; 1e-4 of the amplitude | closed form. Note: the test text calls the trapezoidal error "accumulated over 3 periods"; for this damped, driven circuit the discrete steady state differs from the exact one by the reactance error (ωh)²/12 = 3.3e-6 without accumulation, so 1e-4 has a margin of 30 either way |
| ✓ `lossless_network_conserves_energy` | ½ΣCv² + ½iᵀLi constant under the trapezoidal rule (Cayley transform of a linear lossless network), E(0) = ½(L_m + L_σ1)·i_0²; round-off 1e-9 | invariant |
| ✓ `centre_tapped_rectifier_three_windings` | Full-wave centre tap: V_out = 2nV̂/π, PIV 2nV̂ (Mohan/Undeland/Robbins ch. 5); leakage drop 6.3e-5 of the peak, tolerance 1e-3 | closed form |
| ✓ `core_loss_of_triangular_magnetizing_flux` | ±V square wave, open secondary: ΔB = L_m·ΔI_m/(N_1A_e), ΔI_m = V·(T/2)/(L_m + L_σ1); iGSE triangle P_v = k_i·ΔB^β·f^α·(D^(1−α) + (1−D)^(1−α)) = 4k_iΔB^βf² at α = 2, D = ½, k_i = k/(2π·2^(β−2)·π); 1e-9 | Venkatachalam 2002 |
| ✓ `dc_paths_and_operating_point` | DC: v_k = R_k·i_k (no coupling); isolated secondary referenced; a part linked neither galvanically nor magnetically to ground stays singular | circuit theory |
| ✓ `transformer/step-resistive-load` | Reference case (`schematic_simulate`): DC step on winding 1, R load on winding 2, linear 2×2 ODE by eigen-decomposition (τ = 0.39 µs and 1.03 ms); rel 1e-3, trapezoidal budget 3e-6 | closed form (oracle `tests/oracle/v23_transformer.py`, RK4 and expm cross-checks) |
| ✓ `transformer/sine-steady-state` | Phasor steady state with the winding `i0` at Im(I_k): samples over the second period; abs 1e-3 of the peak | phasors |
| ✓ `transformer/centre-tap-sine` | Three windings, centre tap grounded, one load per half; dot convention of both halves; abs 1e-3 of the peak | phasors |

**Topologies** (all `active` in 2.3.0 through the tools of V23-AI-01 / V23-AI-03, reviewed in
V23-VER-02 part 2; interface in
[`tests/reference/topology/README.md`](../../../tests/reference/topology/README.md); oracles
`tests/oracle/v23_*.py` with a second numerical route each):

| Id | Check | Expected value |
|----|-------|----------------|
| ✓ `topology/boost-ccm-sync`, `boost-forced-ccm-zvs`, `boost-dcm-diode`, `boost-dcm-diode-verifier` | M = 1/(1 − D), triangle RMS, signed switching currents (ZVS ⇔ i_on ≤ 0), DCM D = √(K·M(M − 1)) for K < D(1 − D)²; rel 1e-9 | Erickson & Maksimović ch. 2, 5 |
| ✓ `topology/dab-sps-matched`, `dab-sps-light-load-zvs-loss`, `dab-sps-reverse-power`, `dab-sps-zvs-boundary` | P = nV₁V₂φ(π − \|φ\|)/(2π²fL), i(0) = −(V₁π − nV₂(π − 2\|φ\|))/(2ωL), i_s = (nV₂π − V₁(π − 2\|φ\|))/(2ωL); secondary ZVS lost for d < 1 − 2\|φ\|/π; rel 1e-9 | Kheraluwala et al. 1992, Krismer 2010 |
| ✓ `topology/full-bridge-psfb-no-leakage`, `full-bridge-psfb-duty-loss`, `full-bridge-psfb-duty-loss-zero-ripple` | D = nV_out/V_in; exact duty loss with commutation through L_lk (0.022609, first-order 0.025 is 10.6 % high); leading/lagging switch currents, ½L_lk·i² | ideal piecewise-linear model, Sabate et al. 1990 |
| ✓ `topology/flyback-ccm`, `flyback-dcm`, `flyback-dcm-rcd-clamp` | M = D/(n(1 − D)); DCM M = D/√K; RCD clamp P_cl = f·½L_lk·I_pk²·V_cl/(V_cl − nV_out) and its share of the magnetizing energy; rel 1e-9 | Erickson & Maksimović ch. 5, 6 |
| ✓ `topology/flyback-ccm-clamp-reset` (v2.11.0, #246) | Flyback CCM with clamp reset t_r = L_lk·I_pk/(V_cl − nV_out) and turn-on commutation t_c = L_lk·I_min/(V_in + nV_out): D = D_eff + t_c/T, charge balance quadratic in I_mid, P_in = P_out + P_cl exactly; rel 1e-9, mode-3 cross-check 0.3 % | closed form from the ideal circuit (plan v2.11.0), independent event-based simulation |
| ✓ `topology/push-pull-diode`, `push-pull-sync` | V_out = 2DV_in/n, freewheeling split I/2 per half, rectifier RMS √((I² + ΔI²/12)(D/2 + ¼)); rel 1e-9 | Erickson & Maksimović ch. 6 |
| ✓ `topology/bidirectional-cll-fha`, `cllc-fha`, `cllc-fha-n2` | FHA gain M = 1/\|1 + (1/k)(1 − 1/f_n²) + jQ(f_n − 1/f_n)\|, R_ac = 8n²R_L/π², CLLC T network with the secondary tank referred by n²; rel 1e-9 (CLL), 1e-6 (CLLC, root of \|H(R_ac)\| = M) (labelled approximation) | Steigerwald 1988 |
| ✓ `topology/bidirectional-cll-time-domain(-po)`, `cllc-time-domain` | Exact ideal circuit (matrix exponential per rectifier mode, Newton shooting): P differs from FHA by −37 % / −42 %; PO mode at the paper's 450 V/48 V where FHA has no solution; rel 1e-3 / 5e-3 from the sensitivity (f/P)·dP/df = −46 / −226 / −33 | exact time domain, Fang et al. 2012 (modes) |

### 2D field cases (phase 5) {#2d-field-cases}

| Id | Formulation | Check | Expected value |
|----|-------------|-------|----------------|
| ○ `field2d/laplace-manufactured` | P1 core | u = sin(πx)·sinh(πy)/sinh(π) on the unit square; L2 order 2 | manufactured solution |
| ○ `field2d/bar-rdc` | F1 | Straight bar R = l/(σ·A) | closed form |
| ○ `field2d/coax-c` | F4 planar | C' = 2π·ε/ln(b/a) | closed form |
| ○ `field2d/plate-c` | F4 planar | Parallel plate with periodic or Neumann sides: C' = ε·w/d | closed form |
| ○ `field2d/microstrip-c` | F4 planar | C' and Z0 within 2 % of Hammerstad–Jensen for 0.1 ≤ w/h ≤ 10 | approximation formula |
| ○ `field2d/two-conductor-cmatrix` | F4 | Maxwell C matrix symmetric, diagonal > 0, off-diagonal < 0, row sums ≥ 0 | properties |
| ○ `field2d/coax-l` | F2 planar | L' = μ0/(2π)·ln(b/a) + μ0/(8π) (solid inner conductor, DC) | closed form |
| ✓ `field2d/toroid-l` | F2 planar (top view, `toroid_top_view`) | Rectangular core: L = μ·N²·h/(2π)·ln(r2/r1); a toroid winding carries poloidal current and B_φ, which the axisymmetric A_φ formulation cannot represent, so the case uses the planar top view with l_z = h (see the case README) | closed form |
| ○ `field2d/round-wire-skin` | F3 planar | Z'(ω) = k/(2π·a·σ) · J0(k·a)/J1(k·a), k = (1 − j)/δ; limits R_ac/R_dc ≈ 1 + (a/δ)⁴/48 (low f) and ≈ a/(2δ) + 1/4 (high f) | Bessel solution |
| ○ `field2d/slot-conductor` | F3 planar | Single conductor in a slot: R_ac/R_dc = ξ·(sinh 2ξ + sin 2ξ)/(cosh 2ξ − cos 2ξ), ξ = h/δ | closed form |
| ○ `field2d/dc-limit` | F3 vs. F2 | F3 at ω → 0 equals F2 (L) and F1 (R) | consistency |
| ○ `field2d/proximity-two-wires` | F3 | Two parallel wires vs. FEMM reference model (stored numbers) | reference solver |
| ○ `field2d/mesh-convergence` | all | R_ac, L, C converge at the expected order under uniform refinement | theory |
| ✓ `field2d/round-wire-copper-loss` | F3 → loss model | R_ac(f) sweep of a round wire at 12 harmonics of 100 kHz (a/δ ≤ 8.3) → harmonic copper loss of a buck triangle current, rel 1 % | Bessel solution + Fourier series |
| ✓ `field2d/busbar-ac` | F3 planar | Rectangular busbar 10 × 2 mm, R'(f) and L'(f) up to t/δ = 9.6, rel 1 % (DC 0.5 %) | reference solver: independent volume integral equation (3-level Richardson, ≤ 1e-5); DC: Grover GMD |
| ✓ `field2d/microstrip-field-gauss` | F4 planar | Field map: ∮ D·n ds around the strip = C'·V, within 1 % of the same solve and 2 % of the MoM C' (pending, BETA-FEM-01) | Gauss's law + spectral MoM |
| ✓ `field2d/f6-cylinder-uniform-q` | F6 planar (custom model) | Cylinder, uniform q, fixed T_s: T(0) = T_s + q·R²/(4λ), mean T_s + q·R²/(8λ), Q' = qπR²; abs 0.5 % of the rise | closed form (Incropera §3.5) |
| ✓ `field2d/f6-wire-insulation-convection` | F6 planar | Wire + insulation + convection: T(0) = T_amb + Q'/(2π·r2·h) + Q'/(2πλ2)·ln(r2/r1) + q·r1²/(4λ1); abs 0.5 % of the rise | closed form (Incropera §3.3, §3.5) |
| ✓ `field2d/f6-slab` | F6 planar (Gmsh import) | Slab with uniform q between two fixed temperatures on a structured mesh: parabolic profile P1-exact at the nodes (1e-9), face heat flows | closed form |
| ✓ `field2d/f6-sigma-t-fixed-point` | F6 + DC σ(T) | Insulated wire, I = 30 A: T̄ = T_amb + P'(T̄)·R'_th,mean with σ(T) = σ20/(1 + α(T − 20 °C)), linear closed form; 0.5 % | closed form |
| ✓ `field2d/f5-rl-step-stranded` | F5 + MNA coupling | Stranded coax loop in series with R, voltage step: i(t) = V/R_tot·(1 − e^(−t/τ)), τ = N²l_zL'/R_tot, 1 % at h ≈ τ/200 | closed form |
| ✓ `field2d/f5-round-wire-sine-vs-bessel(-x5)` | F5 planar | Round wire, sine at a/δ = 2 and 5, fundamental of the last period: ωL' vs. Z'(jω) 2 %; R' and mean loss vs. the Bessel solution at the BE frequency s_h = (1 − e^(−jωh))/h 1 % (R' vs. Re Z'(jω) needs Richardson in h) | Bessel solution |
| ✓ `field2d/custom-coax-l` | F2 planar (custom model) | Coax from three nested circles: L' and R'_dc vs. closed form, 0.5 % | closed form |
| ✓ `field2d/custom-coax-c` | F4 planar (custom model) | Coax from three nested circles: C' = 2πε/ln(b/a), 0.5 % | closed form |
| ✓ `field2d/axisym-pot-core-gapped`, `axisym-pot-core-gapped-mu100` | F2 axisymmetric (custom model) | Pot core with a 0.5 mm gap in the centre leg (μ_r 10⁴ and 100, B_r ≠ 0 in the core, fringing): L within 1.5 % (P1 at h = 0.2 mm is 0.7 % / 0.5 % low, singular gap edges) | reference solver: independent finite volumes in ψ, block-direct, Richardson in h (`axisym_fd.py`) |
| ✓ `field2d/custom-multi-shape-conductor-rdc` | F2 planar (custom model) | One solid conductor made of two touching rectangles = one rectangle: R'_dc = 1/(σ·S), 1e-6 | closed form |

Material constants for all cases: μ0 = 4π·10⁻⁷ H/m (use the CODATA value 1.25663706212e-6 and
say which one), ε0 = 8.8541878128e-12 F/m, copper σ20 = 5.8e7 S/m unless the case states otherwise.

## Workflow per physics PR

1. Read the task's acceptance criteria and the PR description.
2. Check that each formula in the diff has a source and a valid range (review checklist).
3. Make sure at least one case per new model exists and is `active`; write missing ones
   (in your own PR against the implementer's branch, or in a follow-up verification PR).
4. Run `scripts/check.sh` locally; for FEM also the convergence tests marked slow
   (`cargo test -p jouleon-fem2d -- --ignored`).
5. Approve or request changes with concrete numbers: "R_ac/R_dc at h/δ = 3: got 3.21, expected 3.00 (+7 %)".
