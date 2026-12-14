# Jouleon cross-simulator comparison

- CPU: AMD EPYC 7763 64-Core Processor (4 threads), Linux-7.0.0-1020-azure-x86_64-with-glibc2.39
- Versions: jouleon 2.16.0, ngspice 42, openmodelica v1.28.0-dev.beta.1.19+ge970447.cmake, julia-mtk Julia 1.13.4, MTK 10.32.1, OrdinaryDiffEq 6.111.0
- Solver settings for every tool: rel_tol = 1e-06, abs_tol = 1e-09, max step = case dt_max; timings are the median of 5 runs

## Accuracy

Max error over the case grid relative to the largest reference value. Reference: closed form (analytic) or the point-wise median of the other tools (consensus). ✗ = above the case tolerance.

| Case | Probe | Reference | Tolerance | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| cauer-thermal | t_j | analytic | 1e-03 | 2.4e-06 ✓ | 5.2e-06 ✓ | 4.1e-08 ✓ | 2.2e-12 ✓ |
| cauer-thermal | t_case | analytic | 1e-03 | 7.8e-09 ✓ | 3.0e-08 ✓ | 3.2e-11 ✓ | 1.8e-14 ✓ |
| diode-buck | v_out | consensus | 1e-02 | 1.6e-05 ✓ | 3.2e-05 ✓ | 1.6e-05 ✓ | error |
| diode-buck | i_l | consensus | 1e-02 | 1.6e-05 ✓ | 3.2e-05 ✓ | 1.6e-05 ✓ | error |
| flyback | v_out | consensus | 1e-02 | 4.2e-05 ✓ | 2.9e-05 ✓ | 7.1e-05 ✓ | error |
| igbt-half-bridge | i_a | consensus | 1e-02 | 2.8e-06 ✓ | 5.1e-06 ✓ | 2.3e-06 ✓ | error |
| igbt-half-bridge | i_b | consensus | 1e-02 | 5.6e-06 ✓ | 9.8e-06 ✓ | 4.6e-06 ✓ | error |
| rc-ladder-10 | v_1 | analytic | 1e-03 | 6.6e-07 ✓ | 1.3e-05 ✓ | 1.9e-06 ✓ | 6.3e-10 ✓ |
| rc-ladder-10 | v_5 | analytic | 1e-03 | 8.9e-07 ✓ | 4.6e-06 ✓ | 4.2e-08 ✓ | 1.4e-11 ✓ |
| rc-ladder-10 | v_10 | analytic | 1e-03 | 1.0e-06 ✓ | 2.7e-06 ✓ | 3.8e-10 ✓ | 1.1e-13 ✓ |
| rc-ladder-100 | v_1 | analytic | 1e-03 | 2.2e-07 ✓ | 1.4e-05 ✓ | 2.6e-06 ✓ | 2.3e-09 ✓ |
| rc-ladder-100 | v_5 | analytic | 1e-03 | 6.0e-07 ✓ | 6.3e-06 ✓ | 1.1e-07 ✓ | 6.2e-11 ✓ |
| rc-ladder-100 | v_10 | analytic | 1e-03 | 4.0e-07 ✓ | 3.2e-06 ✓ | 2.7e-09 ✓ | 2.5e-13 ✓ |
| rc-ladder-1000 | v_1 | analytic | 1e-03 | 2.2e-07 ✓ | 1.4e-05 ✓ | 1.9e-05 ✓ | not run |
| rc-ladder-1000 | v_5 | analytic | 1e-03 | 6.0e-07 ✓ | 6.3e-06 ✓ | 3.6e-07 ✓ | not run |
| rc-ladder-1000 | v_10 | analytic | 1e-03 | 4.0e-07 ✓ | 3.2e-06 ✓ | 5.1e-08 ✓ | not run |
| rc-step | v_c | analytic | 1e-03 | 2.8e-06 ✓ | 3.6e-06 ✓ | 5.1e-08 ✓ | 3.4e-15 ✓ |
| rc-step | i_r | analytic | 1e-03 | 2.8e-06 ✓ | 3.7e-06 ✓ | 5.1e-08 ✓ | 3.4e-15 ✓ |
| rlc-ringdown | v_c | analytic | 1e-03 | 3.0e-05 ✓ | 3.1e-05 ✓ | 1.3e-06 ✓ | 4.1e-14 ✓ |
| rlc-ringdown | i_l | analytic | 1e-03 | 3.5e-05 ✓ | 3.5e-05 ✓ | 1.5e-06 ✓ | 4.8e-14 ✓ |
| sync-buck | v_out | consensus | 1e-02 | 1.6e-05 ✓ | 3.3e-05 ✓ | 1.6e-05 ✓ | error |
| sync-buck | i_l | consensus | 1e-02 | 1.7e-05 ✓ | 3.4e-05 ✓ | 1.7e-05 ✓ | error |
| transformer-4w | v_s2 | consensus | 1e-02 | 3.8e-07 ✓ | 4.6e-04 ✓ | 1.2e-06 ✓ | 3.8e-07 ✓ |
| transformer-4w | v_s3 | consensus | 1e-02 | 3.3e-07 ✓ | 4.6e-04 ✓ | 1.2e-06 ✓ | 4.1e-07 ✓ |
| transformer-4w | v_s4 | consensus | 1e-02 | 3.3e-07 ✓ | 4.6e-04 ✓ | 1.2e-06 ✓ | 5.6e-07 ✓ |
| transformer-4w | i_p | consensus | 1e-02 | 2.6e-05 ✓ | 5.1e-04 ✓ | 2.6e-05 ✓ | 2.6e-05 ✓ |

## Expected vs. simulated values

What each case computes and what it is checked against. Expected = closed form (analytic) or the point-wise median of all tools (consensus); allowed = tolerance × largest expected value of the probe. Check points: 25 %, 50 % and 100 % of t_stop and the point of the largest Jouleon deviation. Every grid point is compared, the full curves are in `<case>.csv`.

Explicit expected values written in the case files (closed forms, derivation in `source`):

| Case | Check | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| diode-buck | V_out average in steady state | 11.4344 | 0.02 | 11.4344 ✓ | 11.434 ✓ | 11.4344 ✓ | – |
| diode-buck | Peak-to-peak inductor ripple in steady state | 2.0668 | 0.05 | 2.06719 ✓ | 2.06743 ✓ | 2.06719 ✓ | – |
| flyback | V_out average in steady state | 15.3508 | 0.1 | 15.2814 ✓ | 15.2815 ✓ | 15.2813 ✓ | – |
| flyback | Peak-to-peak output ripple in steady state | 0.3266 | 0.03 | 0.329888 ✓ | 0.329884 ✓ | 0.330069 ✓ | – |
| igbt-half-bridge | Leg A mean load current | 4.5079 | 0.02 | 4.50466 ✓ | 4.50465 ✓ | 4.50466 ✓ | – |
| igbt-half-bridge | Leg A peak-to-peak ripple | 0.9833 | 0.03 | 0.987554 ✓ | 0.987552 ✓ | 0.987554 ✓ | – |
| igbt-half-bridge | Leg B mean load current | -3.3297 | 0.02 | -3.32743 ✓ | -3.32743 ✓ | -3.32743 ✓ | – |
| igbt-half-bridge | Leg B peak-to-peak ripple | 1.0719 | 0.03 | 1.0743 ✓ | 1.0743 ✓ | 1.0743 ✓ | – |
| rc-ladder-10 | v_5 at 0.5 ms | 0.717074 | 0.001 | 0.717074 ✓ | 0.717074 ✓ | 0.717074 ✓ | 0.717074 ✓ |
| rc-ladder-10 | v_1 at t_stop | 0.979711 | 0.001 | 0.979711 ✓ | 0.979711 ✓ | 0.979711 ✓ | 0.979711 ✓ |
| rc-ladder-100 | v_5 at 0.5 ms | 0.616965 | 0.001 | 0.616965 ✓ | 0.616965 ✓ | 0.616965 ✓ | 0.616965 ✓ |
| rc-ladder-100 | v_1 at t_stop | 0.943616 | 0.001 | 0.943616 ✓ | 0.943616 ✓ | 0.943616 ✓ | 0.943616 ✓ |
| rc-ladder-1000 | v_5 at 0.5 ms | 0.616965 | 0.001 | 0.616965 ✓ | 0.616965 ✓ | 0.616965 ✓ | – |
| rc-ladder-1000 | v_1 at t_stop | 0.943616 | 0.001 | 0.943616 ✓ | 0.943616 ✓ | 0.943616 ✓ | – |
| sync-buck | V_out average in steady state | 11.8033 | 0.02 | 11.8033 ✓ | 11.8034 ✓ | 11.8033 ✓ | – |
| sync-buck | Peak-to-peak inductor ripple in steady state | 2.0566 | 0.05 | 2.01859 ✓ | 2.0187 ✓ | 2.01859 ✓ | – |
| transformer-4w | Winding 2 voltage amplitude | 39.1848 | 0.03 | 39.179 ✓ | 39.1776 ✓ | 39.179 ✓ | 39.179 ✓ |
| transformer-4w | Winding 3 voltage amplitude | 9.7764 | 0.01 | 9.77536 ✓ | 9.77501 ✓ | 9.77536 ✓ | 9.77536 ✓ |
| transformer-4w | Winding 4 voltage amplitude | 4.859 | 0.005 | 4.85864 ✓ | 4.85846 ✓ | 4.85864 ✓ | 4.85864 ✓ |
| transformer-4w | Primary current amplitude | 3.0868 | 0.005 | 3.08522 ✓ | 3.08496 ✓ | 3.0853 ✓ | 3.08522 ✓ |

- *diode-buck – V_out average in steady state:* Continuous conduction (I_L = 19 A >> dI/2 = 1 A). Averaged switch node: V_sw = D (V_in - I_L R_sw) - (1 - D) (V_F0 + I_L R_d) (diode carries I_L while the switch is off), V_out = V_sw (ideal L), I_L = V_out/R_load -> V_out = (D V_in - (1 - D) V_F0) / (1 + (D R_sw + (1 - D) R_d)/R_load) = (12 - 0.375) / 1.016667 V. Start-up transient decays with alpha = 1/(2 R_load C) = 8333 1/s (e^-12 after 1.5 ms); tol covers the sampled output ripple dV = dI/(8 f C) = 13 mV.

- *diode-buck – Peak-to-peak inductor ripple in steady state:* dI_L = (V_in - V_out - I_L R_sw) D T / L = (48 - 11.4344 - 0.1906) * 0.25 * 5e-6 / 22e-6 = 2.0668 A, equal to the falling slope (V_out + V_F0 + I_L R_d) (1 - D) T / L = 2.0668 A (volt-second balance). The 0.25 us grid hits valley (t = kT) and peak (t = kT + D T) of every period, so the sampled peak-to-peak equals dI_L.

- *flyback – V_out average in steady state:* CCM flyback, n = N2/N1 = 0.5. Switch on: v_m = V_in - r_sw I_m (I_m = magnetizing current referred to winding 1); off: the secondary conducts I_m/n and v_m = -(V_out + V_F0 + r_d I_m/n)/n. Volt-second balance D (V_in - r_sw I_m) = (1 - D)(V_out + V_F0 + r_d I_m/n)/n; charge balance V_out/R = (1 - D) I_m/n -> I_m = n V_out / (R (1 - D)) = 3.20 A (ripple 1.92 pk-pk, so CCM). Solve: V_out = (D V_in - (1 - D) V_F0/n) / ((1 - D)/n + D r_sw n/(R (1 - D)) + r_d/(n R)) = 18.6 / 1.211667 = 15.351 V (ideal: n D/(1 - D) V_in = 16 V). The formula leaves out the commutation of the current from the primary to the secondary leakage inductance and second-order ripple terms. All three simulators give 15.2815 V, 0.07 V (0.45 %) below it; with the leakage inductances reduced to a tenth ngspice gives 15.329 V (the snubber changes it by less than 1 mV), so about 0.05 V of the gap is the leakage commutation. tol 0.1 V = 0.65 %. Start-up transient decays with alpha = 1/(2 R C) = 2660 1/s (e^-6.6 after 2.5 ms).

- *flyback – Peak-to-peak output ripple in steady state:* The output capacitor is discharged by I_out = V_out/R = 3.838 A while the switch is on (D T = 4 us) and recharged by the diode current (6.7 A mean over the off-time > I_out, so the capacitor current never changes sign inside the off-time): dV = I_out D T / C = 3.838 A * 4 us / 47 uF = 0.3266 V. The 0.5 us grid hits the minimum (switch turn-off, kT + 4 us) and the maximum (kT) of every period; tol 0.03 V covers the start-up residue, the commutation interval and the sampled edge.

- *igbt-half-bridge – Leg A mean load current:* With i_L > 0 always (ripple 0.98 A pk-pk vs mean 4.5 A) only S1 and D2 conduct. S1 (gate on in [phase T + t_dead, phase T + D T)) conducts D_eff = (D T - t_dead)/T = (37.5 - 2)/50 = 0.71 of the period, D2 carries the current the rest, dead times included. Mean node voltage relative to the mid-point equals R I (L averages out): D_eff (24 - V_CE0 - r_ce I) + (1 - D_eff)(-24 - V_F0 - r_d I) = R I -> I = [0.71 * 23 - 0.29 * 24.8] / (2 + 0.71 * 0.03 + 0.29 * 0.02) = 4.5079 A. Without the dead time (D_eff = 0.75) it would be 4.97 A. The R-L start-up (tau = 250 us) has decayed to e^-6.4 at 1.6 ms (mean error 4 mA).

- *igbt-half-bridge – Leg A peak-to-peak ripple:* The current rises while S1 conducts: dI = (24 - V_CE0 - r_ce I - R I) D_eff T / L = (23 - 0.135 - 9.016) V * 35.5 us / 500 uH = 0.983 A, and falls by the same amount in the remaining 14.5 us ((24 + V_F0 + r_d I + R I) = 33.9 V). The 0.5 us grid hits valley (S1 turn-on, 7 us + kT) and peak (S1 turn-off, 42.5 us + kT).

- *igbt-half-bridge – Leg B mean load current:* Mirror image: with i_L < 0 only S2 and D1 conduct. S2 (complementary, gate on in [phase T + D T + t_dead, phase T + T), a window that wraps around the period start) conducts D_eff = (T - D T - t_dead)/T = (50 - 15 - 2)/50 = 0.66, D1 the rest. With I = -i_L: D_eff (V_CE0 + r_ce I - 24) + (1 - D_eff)(24 + V_F0 + r_d I) = -R I -> I = [0.66 * 23 - 0.34 * 24.8] / (2 + 0.66 * 0.03 + 0.34 * 0.02) = 3.3297 A. The start-up has decayed as for leg A.

- *igbt-half-bridge – Leg B peak-to-peak ripple:* |i| rises while S2 conducts: dI = (24 - V_CE0 - r_ce I - R I) D_eff T / L = (23 - 0.1 - 6.66) V * 33 us / 500 uH = 1.072 A, and falls by the same amount through D1 in the remaining 17 us ((24 + V_F0 + r_d I + R I) = 31.5 V). Valley and peak at the S2 edges (29.5 us and 12.5 us + kT) lie on the 0.5 us grid.

- *rc-ladder-10 – v_5 at 0.5 ms:* Exact solution of C dv/dt = -T v/R + e_1 V/R (T = tridiag(-1, 2, -1), open end) by eigen-decomposition, v(t) = V (1 - exp(-T t/RC) 1) (references.rc_ladder; independent of every simulator). The step has diffused sqrt(t/RC) = 7 sections by 0.5 ms; for N >= 100 the far end is not reached, so the value is the same for every N from 100 up (N = 10 reflects at its open end). Tolerance 1e-3 V = the case tolerance on a 1 V step.

- *rc-ladder-10 – v_1 at t_stop:* As above for the first node (v_1 = 0.9436 V at 1 ms for N >= 100): the source resistor R1 charges C1 and the rest of the ladder in parallel.

- *rc-ladder-100 – v_5 at 0.5 ms:* Exact solution of C dv/dt = -T v/R + e_1 V/R (T = tridiag(-1, 2, -1), open end) by eigen-decomposition, v(t) = V (1 - exp(-T t/RC) 1) (references.rc_ladder; independent of every simulator). The step has diffused sqrt(t/RC) = 7 sections by 0.5 ms; for N >= 100 the far end is not reached, so the value is the same for every N from 100 up (N = 10 reflects at its open end). Tolerance 1e-3 V = the case tolerance on a 1 V step.

- *rc-ladder-100 – v_1 at t_stop:* As above for the first node (v_1 = 0.9436 V at 1 ms for N >= 100): the source resistor R1 charges C1 and the rest of the ladder in parallel.

- *rc-ladder-1000 – v_5 at 0.5 ms:* Exact solution of C dv/dt = -T v/R + e_1 V/R (T = tridiag(-1, 2, -1), open end) by eigen-decomposition, v(t) = V (1 - exp(-T t/RC) 1) (references.rc_ladder; independent of every simulator). The step has diffused sqrt(t/RC) = 7 sections by 0.5 ms; for N >= 100 the far end is not reached, so the value is the same for every N from 100 up (N = 10 reflects at its open end). Tolerance 1e-3 V = the case tolerance on a 1 V step.

- *rc-ladder-1000 – v_1 at t_stop:* As above for the first node (v_1 = 0.9436 V at 1 ms for N >= 100): the source resistor R1 charges C1 and the rest of the ladder in parallel.

- *sync-buck – V_out average in steady state:* Averaged switch node: V_sw = D*V_in - I_L*R_on (each switch carries I_L while on), V_out = V_sw (ideal L), I_L = V_out/R_load -> V_out = D*V_in*R_load/(R_load + R_on) = 0.25*48*0.6/0.61 V. Start-up transient decays with alpha = 1/(2 R_load C) = 8333 1/s (e^-12 after 1.5 ms); tol covers the sampled output ripple dV = dI/(8 f C) = 13 mV.

- *sync-buck – Peak-to-peak inductor ripple in steady state:* dI_L = (V_in - V_out) D T / L = (48 - 11.803) * 0.25 * 5e-6 / 22e-6 = 2.0566 A. The 0.1 us grid hits the valley (t = kT) but not the peak (t = kT + D T = kT + 1.25 us): the nearest sample (1.3 us) is 0.05 us x 0.54 A/us = 0.027 A below it; tol covers this and the on-resistance drop in the slopes (about 0.5 %).

- *transformer-4w – Winding 2 voltage amplitude:* Linear steady state by phasors (independent of every simulator): with the inductance matrix L = L_m n n^T + diag(L_sigma) of the kernel's T model, n = N_k/N_1 = (1, 2, 0.5, 0.25), L_m = 200 uH, L_sigma = (2, 8, 0.5, 0.125) uH, winding resistances (0.05, 0.2, 0.02, 0.01) Ohm and loads (-, 100, 5, 1) Ohm (v_k = -R_Lk i_k), the winding currents solve (diag(R_w + R_L) + j w L) I = V e_1 at w = 2 pi 20 kHz, V = 20 V; the drive is a cosine, so the magnetizing current has no DC offset (a sine start would leave a decay with L_m/R_1 = 4 ms); the start-up of the loaded windings (tau about 30 us) has decayed by 300 us. |V_2| = |R_L2 I_2| = 39.185 V (turns ratio 2 would give 40 V; the winding and leakage drops take 2 %). The sampled maximum on the 0.5 us grid (100 points per period) is at most 0.05 % low.

- *transformer-4w – Winding 3 voltage amplitude:* Linear steady state by phasors (independent of every simulator): with the inductance matrix L = L_m n n^T + diag(L_sigma) of the kernel's T model, n = N_k/N_1 = (1, 2, 0.5, 0.25), L_m = 200 uH, L_sigma = (2, 8, 0.5, 0.125) uH, winding resistances (0.05, 0.2, 0.02, 0.01) Ohm and loads (-, 100, 5, 1) Ohm (v_k = -R_Lk i_k), the winding currents solve (diag(R_w + R_L) + j w L) I = V e_1 at w = 2 pi 20 kHz, V = 20 V; the drive is a cosine, so the magnetizing current has no DC offset (a sine start would leave a decay with L_m/R_1 = 4 ms); the start-up of the loaded windings (tau about 30 us) has decayed by 300 us. |V_3| = |R_L3 I_3| = 9.776 V (turns ratio 0.5 would give 10 V).

- *transformer-4w – Winding 4 voltage amplitude:* Linear steady state by phasors (independent of every simulator): with the inductance matrix L = L_m n n^T + diag(L_sigma) of the kernel's T model, n = N_k/N_1 = (1, 2, 0.5, 0.25), L_m = 200 uH, L_sigma = (2, 8, 0.5, 0.125) uH, winding resistances (0.05, 0.2, 0.02, 0.01) Ohm and loads (-, 100, 5, 1) Ohm (v_k = -R_Lk i_k), the winding currents solve (diag(R_w + R_L) + j w L) I = V e_1 at w = 2 pi 20 kHz, V = 20 V; the drive is a cosine, so the magnetizing current has no DC offset (a sine start would leave a decay with L_m/R_1 = 4 ms); the start-up of the loaded windings (tau about 30 us) has decayed by 300 us. |V_4| = |R_L4 I_4| = 4.859 V (turns ratio 0.25 would give 5 V).

- *transformer-4w – Primary current amplitude:* Linear steady state by phasors (independent of every simulator): with the inductance matrix L = L_m n n^T + diag(L_sigma) of the kernel's T model, n = N_k/N_1 = (1, 2, 0.5, 0.25), L_m = 200 uH, L_sigma = (2, 8, 0.5, 0.125) uH, winding resistances (0.05, 0.2, 0.02, 0.01) Ohm and loads (-, 100, 5, 1) Ohm (v_k = -R_Lk i_k), the winding currents solve (diag(R_w + R_L) + j w L) I = V e_1 at w = 2 pi 20 kHz, V = 20 V; the drive is a cosine, so the magnetizing current has no DC offset (a sine start would leave a decay with L_m/R_1 = 4 ms); the start-up of the loaded windings (tau about 30 us) has decayed by 300 us. |I_1| = 3.0868 A.

### cauer-thermal

Input: Thermal Cauer ladder as its electrical analogue (V = degC, A = W, Ohm = K/W, F = J/K): a 50 W power step into the junction node, four RC stages (tau from 0.5 ms to 5 s, stiff) to a 40 degC ambient. Reference: exact solution of the linear ODE C dT/dt = -G T + b by eigen-decomposition (NumPy), written from the ladder equations, not from any simulator. Netlist: `benchmarks/xsim/cases/` (10 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| t_j | 40.0 ms | 49.8775 °C | 0.085 | 49.8777 ✓ | 49.8776 ✓ | 49.8775 ✓ | 49.8775 ✓ |
| t_j | 2.50 s | 71.9327 °C | 0.085 | 71.9327 ✓ | 71.9327 ✓ | 71.9327 ✓ | 71.9327 ✓ |
| t_j | 5.00 s | 78.4495 °C | 0.085 | 78.4495 ✓ | 78.4495 ✓ | 78.4495 ✓ | 78.4495 ✓ |
| t_j | 10.00 s | 85.2775 °C | 0.085 | 85.2775 ✓ | 85.2775 ✓ | 85.2775 ✓ | 85.2775 ✓ |
| t_case | 320.0 ms | 40.4984 °C | 0.061 | 40.4984 ✓ | 40.4984 ✓ | 40.4984 ✓ | 40.4984 ✓ |
| t_case | 2.50 s | 48.0642 °C | 0.061 | 48.0642 ✓ | 48.0642 ✓ | 48.0642 ✓ | 48.0642 ✓ |
| t_case | 5.00 s | 54.1707 °C | 0.061 | 54.1707 ✓ | 54.1707 ✓ | 54.1707 ✓ | 54.1707 ✓ |
| t_case | 10.00 s | 60.5724 °C | 0.061 | 60.5724 ✓ | 60.5724 ✓ | 60.5724 ✓ | 60.5724 ✓ |

### diode-buck

Input: Asynchronous (diode) buck start-up, 48 V to about 11.4 V: one PWM switch (200 kHz, D = 0.25, R_on = 10 mOhm, R_off = 1 MOhm), freewheeling Schottky-like diode (piecewise linear: V_F0 = 0.5 V, R_on = 10 mOhm, R_off = 1 MOhm), L = 22 uH, C = 100 uF, R_load = 0.6 Ohm, all states zero at t = 0. Same stage as sync-buck with the low-side switch replaced by a diode, so the kernel's diode events (turn-on at v_ak > V_F0, turn-off at i < 0) are exercised 400 times. No closed form for the start-up: reference is the median of the other simulators (consensus); the steady state is checked against closed forms. Netlist: `benchmarks/xsim/cases/` (6 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_out | 135 µs | 13.9711 V | 0.14 | 13.9711 ✓ | 13.9711 ✓ | 13.9711 ✓ | – |
| v_out | 500 µs | 11.5994 V | 0.14 | 11.5994 ✓ | 11.5994 ✓ | 11.5994 ✓ | – |
| v_out | 1.0 ms | 11.428 V | 0.14 | 11.428 ✓ | 11.4276 ✓ | 11.428 ✓ | – |
| v_out | 2.0 ms | 11.4301 V | 0.14 | 11.4301 ✓ | 11.4297 ✓ | 11.4301 ✓ | – |
| i_l | 232 µs | 17.4424 A | 0.3 | 17.4424 ✓ | 17.4426 ✓ | 17.4424 ✓ | – |
| i_l | 500 µs | 18.1399 A | 0.3 | 18.1399 ✓ | 18.1398 ✓ | 18.1399 ✓ | – |
| i_l | 1.0 ms | 18.0246 A | 0.3 | 18.0246 ✓ | 18.024 ✓ | 18.0246 ✓ | – |
| i_l | 2.0 ms | 18.024 A | 0.3 | 18.024 ✓ | 18.0237 ✓ | 18.024 ✓ | – |

### flyback

Input: Flyback converter with a two-winding transformer start-up, 48 V to about 15.4 V: winding 1 (N1 = 20, magnetizing inductance L_m = 100 uH, leakage 100 nH) from the input to the switch node, winding 2 (N2 = 10, leakage 25 nH = n^2 * 100 nH) with its dotted terminal at ground and its other end through a diode (V_F0 = 0.5 V, r_on = 20 mOhm) to C = 47 uF and R_load = 4 Ohm; PWM switch to ground (100 kHz, D = 0.4, R_on = 20 mOhm, R_off = 1 MOhm); RC snubber 20 Ohm + 1 nF across the switch for the leakage energy. Transformer in the kernel's T model; all states zero at t = 0. No closed form for the start-up: reference is the median of the other simulators (consensus); the steady state is checked against closed forms. The Jouleon kernel takes the transformer through the SPICE import (K coupling), see README. Netlist: `benchmarks/xsim/cases/` (9 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_out | 184 µs | 23.8549 V | 0.24 | 23.8552 ✓ | 23.8549 ✓ | 23.8548 ✓ | – |
| v_out | 750 µs | 14.5446 V | 0.24 | 14.5445 ✓ | 14.5448 ✓ | 14.5446 ✓ | – |
| v_out | 1.5 ms | 15.3354 V | 0.24 | 15.3354 ✓ | 15.3355 ✓ | 15.3353 ✓ | – |
| v_out | 3.0 ms | 15.4202 V | 0.24 | 15.4201 ✓ | 15.4202 ✓ | 15.4202 ✓ | – |

### igbt-half-bridge

Input: Two IGBT half-bridge legs from a 48 V bus with a 24 V mid-point (ideal sources), each with its own R-L load (2 Ohm, 500 uH) to the mid-point; every leg has two IGBTs (piecewise linear: V_CE0 = 1 V, r_on = 30 mOhm, forward conduction only, R_off = 1 MOhm) with antiparallel diodes (V_F0 = 0.8 V, r_on = 20 mOhm), 20 kHz, dead time 2 us at every turn-on, complementary low side. Leg A: D = 0.75, phase 0.1 (load current positive: high-side IGBT and low-side diode conduct, the low-side gate window wraps around the period start); leg B: D = 0.3, phase 0.25 (current negative: low-side IGBT and high-side diode conduct). Exercises IGBT gating, diode freewheeling, dead time and phase; all states zero at t = 0. Reference: consensus of the simulators for the waveforms, closed forms for the steady state. Netlist: `benchmarks/xsim/cases/` (14 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| i_a | 10 µs | 0.0207489 A | 0.05 | 0.0207522 ✓ | 0.0207337 ✓ | 0.0207489 ✓ | – |
| i_a | 500 µs | 3.91754 A | 0.05 | 3.91754 ✓ | 3.91753 ✓ | 3.91754 ✓ | – |
| i_a | 1.0 ms | 4.40313 A | 0.05 | 4.40313 ✓ | 4.40313 ✓ | 4.40313 ✓ | – |
| i_a | 2.0 ms | 4.47551 A | 0.05 | 4.47551 ✓ | 4.4755 ✓ | 4.47551 ✓ | – |
| i_b | 24 µs | 0.0205333 A | 0.039 | 0.0205367 ✓ | 0.020501 ✓ | 0.0205333 ✓ | – |
| i_b | 500 µs | -3.04543 A | 0.039 | -3.04543 ✓ | -3.04545 ✓ | -3.04543 ✓ | – |
| i_b | 1.0 ms | -3.41448 A | 0.039 | -3.41448 ✓ | -3.4145 ✓ | -3.41448 ✓ | – |
| i_b | 2.0 ms | -3.46953 A | 0.039 | -3.46953 ✓ | -3.46952 ✓ | -3.46953 ✓ | – |

### rc-ladder-10

Input: Scaling benchmark: RC ladder with N sections (R = 10 Ohm, C = 1 uF each) driven by a 1 V step; 2N + 1 elements, N + 1 nodes. Same 1000 steps (t_stop = 1 ms, dt_max = 1 us) for every N, so the run time shows how the solver scales with the circuit size; N = 10 000 (20 001 elements) is a heavy case, run only when named (--cases rc-ladder-10000) or with --heavy. Reference: exact eigen-decomposition of the ladder (the step reaches only about 10 sections in 1 ms, so a ladder cut at 240 sections is the same to 1e-15). Netlist: `benchmarks/xsim/cases/` (21 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_1 | 110 µs | 0.830894 V | 0.00098 | 0.830894 ✓ | 0.830894 ✓ | 0.830894 ✓ | 0.830894 ✓ |
| v_1 | 250 µs | 0.890358 V | 0.00098 | 0.890358 ✓ | 0.890358 ✓ | 0.890358 ✓ | 0.890358 ✓ |
| v_1 | 500 µs | 0.937999 V | 0.00098 | 0.937999 ✓ | 0.937999 ✓ | 0.937999 ✓ | 0.937999 ✓ |
| v_1 | 1.0 ms | 0.979711 V | 0.00098 | 0.979711 ✓ | 0.979711 ✓ | 0.979711 ✓ | 0.979711 ✓ |
| v_5 | 140 µs | 0.34743 V | 0.00091 | 0.347431 ✓ | 0.347431 ✓ | 0.34743 ✓ | 0.34743 ✓ |
| v_5 | 250 µs | 0.503174 V | 0.00091 | 0.503175 ✓ | 0.503174 ✓ | 0.503174 ✓ | 0.503174 ✓ |
| v_5 | 500 µs | 0.717074 V | 0.00091 | 0.717074 ✓ | 0.717074 ✓ | 0.717074 ✓ | 0.717074 ✓ |
| v_5 | 1.0 ms | 0.907407 V | 0.00091 | 0.907407 ✓ | 0.907407 ✓ | 0.907407 ✓ | 0.907407 ✓ |
| v_10 | 135 µs | 0.0905209 V | 0.00086 | 0.09052 ✓ | 0.0905197 ✓ | 0.0905209 ✓ | 0.0905209 ✓ |
| v_10 | 250 µs | 0.277861 V | 0.00086 | 0.277861 ✓ | 0.27786 ✓ | 0.277861 ✓ | 0.277861 ✓ |
| v_10 | 500 µs | 0.585246 V | 0.00086 | 0.585246 ✓ | 0.585246 ✓ | 0.585246 ✓ | 0.585246 ✓ |
| v_10 | 1.0 ms | 0.86425 V | 0.00086 | 0.86425 ✓ | 0.86425 ✓ | 0.86425 ✓ | 0.86425 ✓ |

### rc-ladder-100

Input: Scaling benchmark: RC ladder with N sections (R = 10 Ohm, C = 1 uF each) driven by a 1 V step; 2N + 1 elements, N + 1 nodes. Same 1000 steps (t_stop = 1 ms, dt_max = 1 us) for every N, so the run time shows how the solver scales with the circuit size; N = 10 000 (20 001 elements) is a heavy case, run only when named (--cases rc-ladder-10000) or with --heavy. Reference: exact eigen-decomposition of the ladder (the step reaches only about 10 sections in 1 ms, so a ladder cut at 240 sections is the same to 1e-15). Netlist: `benchmarks/xsim/cases/` (201 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_1 | 170 µs | 0.86367 V | 0.00094 | 0.86367 ✓ | 0.86367 ✓ | 0.86367 ✓ | 0.86367 ✓ |
| v_1 | 250 µs | 0.887445 V | 0.00094 | 0.887445 ✓ | 0.887445 ✓ | 0.887445 ✓ | 0.887445 ✓ |
| v_1 | 500 µs | 0.920311 V | 0.00094 | 0.920312 ✓ | 0.920311 ✓ | 0.920311 ✓ | 0.920311 ✓ |
| v_1 | 1.0 ms | 0.943616 V | 0.00094 | 0.943616 ✓ | 0.943616 ✓ | 0.943616 ✓ | 0.943616 ✓ |
| v_5 | 200 µs | 0.429017 V | 0.00072 | 0.429017 ✓ | 0.429017 ✓ | 0.429017 ✓ | 0.429017 ✓ |
| v_5 | 250 µs | 0.479318 V | 0.00072 | 0.479318 ✓ | 0.479318 ✓ | 0.479318 ✓ | 0.479318 ✓ |
| v_5 | 500 µs | 0.616965 V | 0.00072 | 0.616965 ✓ | 0.616965 ✓ | 0.616965 ✓ | 0.616965 ✓ |
| v_5 | 1.0 ms | 0.723625 V | 0.00072 | 0.723625 ✓ | 0.723625 ✓ | 0.723625 ✓ | 0.723625 ✓ |
| v_10 | 165 µs | 0.0825085 V | 0.00048 | 0.0825083 ✓ | 0.0825079 ✓ | 0.0825085 ✓ | 0.0825085 ✓ |
| v_10 | 250 µs | 0.157649 V | 0.00048 | 0.157649 ✓ | 0.157649 ✓ | 0.157649 ✓ | 0.157649 ✓ |
| v_10 | 500 µs | 0.317311 V | 0.00048 | 0.317311 ✓ | 0.317311 ✓ | 0.317311 ✓ | 0.317311 ✓ |
| v_10 | 1.0 ms | 0.479454 V | 0.00048 | 0.479454 ✓ | 0.479454 ✓ | 0.479454 ✓ | 0.479454 ✓ |

### rc-ladder-1000

Input: Scaling benchmark: RC ladder with N sections (R = 10 Ohm, C = 1 uF each) driven by a 1 V step; 2N + 1 elements, N + 1 nodes. Same 1000 steps (t_stop = 1 ms, dt_max = 1 us) for every N, so the run time shows how the solver scales with the circuit size; N = 10 000 (20 001 elements) is a heavy case, run only when named (--cases rc-ladder-10000) or with --heavy. Reference: exact eigen-decomposition of the ladder (the step reaches only about 10 sections in 1 ms, so a ladder cut at 240 sections is the same to 1e-15). Netlist: `benchmarks/xsim/cases/` (2001 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_1 | 170 µs | 0.86367 V | 0.00094 | 0.86367 ✓ | 0.86367 ✓ | 0.86367 ✓ | – |
| v_1 | 250 µs | 0.887445 V | 0.00094 | 0.887445 ✓ | 0.887445 ✓ | 0.887445 ✓ | – |
| v_1 | 500 µs | 0.920311 V | 0.00094 | 0.920312 ✓ | 0.920311 ✓ | 0.920311 ✓ | – |
| v_1 | 1.0 ms | 0.943616 V | 0.00094 | 0.943616 ✓ | 0.943616 ✓ | 0.943616 ✓ | – |
| v_5 | 200 µs | 0.429017 V | 0.00072 | 0.429017 ✓ | 0.429017 ✓ | 0.429017 ✓ | – |
| v_5 | 250 µs | 0.479318 V | 0.00072 | 0.479318 ✓ | 0.479318 ✓ | 0.479318 ✓ | – |
| v_5 | 500 µs | 0.616965 V | 0.00072 | 0.616965 ✓ | 0.616965 ✓ | 0.616965 ✓ | – |
| v_5 | 1.0 ms | 0.723625 V | 0.00072 | 0.723625 ✓ | 0.723625 ✓ | 0.723625 ✓ | – |
| v_10 | 165 µs | 0.0825085 V | 0.00048 | 0.0825083 ✓ | 0.0825079 ✓ | 0.0825085 ✓ | – |
| v_10 | 250 µs | 0.157649 V | 0.00048 | 0.157649 ✓ | 0.157649 ✓ | 0.157649 ✓ | – |
| v_10 | 500 µs | 0.317311 V | 0.00048 | 0.317311 ✓ | 0.317311 ✓ | 0.317311 ✓ | – |
| v_10 | 1.0 ms | 0.479454 V | 0.00048 | 0.479454 ✓ | 0.479454 ✓ | 0.479454 ✓ | – |

### rc-step

Input: RC charging: 10 V DC source switched on at t = 0 into R = 1 kOhm and C = 1 uF (tau = 1 ms). Closed form v_c = V (1 - exp(-t/tau)), i_r = V/R exp(-t/tau). Netlist: `benchmarks/xsim/cases/` (3 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_c | 1.1 ms | 6.63784 V | 0.0099 | 6.63786 ✓ | 6.63785 ✓ | 6.63784 ✓ | 6.63784 ✓ |
| v_c | 1.2 ms | 7.13495 V | 0.0099 | 7.13498 ✓ | 7.13497 ✓ | 7.13495 ✓ | 7.13495 ✓ |
| v_c | 2.5 ms | 9.17915 V | 0.0099 | 9.17917 ✓ | 9.17916 ✓ | 9.17915 ✓ | 9.17915 ✓ |
| v_c | 5.0 ms | 9.93262 V | 0.0099 | 9.93262 ✓ | 9.93262 ✓ | 9.93262 ✓ | 9.93262 ✓ |
| i_r | 1.1 ms | 0.00336216 A | 1e-05 | 0.00336214 ✓ | 0.00336215 ✓ | 0.00336216 ✓ | 0.00336216 ✓ |
| i_r | 1.2 ms | 0.00286505 A | 1e-05 | 0.00286502 ✓ | 0.00286503 ✓ | 0.00286505 ✓ | 0.00286505 ✓ |
| i_r | 2.5 ms | 0.00082085 A | 1e-05 | 0.000820834 ✓ | 0.000820836 ✓ | 0.00082085 ✓ | 0.00082085 ✓ |
| i_r | 5.0 ms | 6.73795e-05 A | 1e-05 | 6.73767e-05 ✓ | 6.73767e-05 ✓ | 6.73795e-05 ✓ | 6.73795e-05 ✓ |

### rlc-ringdown

Input: Series RLC ring-down: C = 1 uF precharged to 10 V discharges through R = 2 Ohm and L = 100 uH. alpha = R/(2L) = 1e4 1/s, omega_d = sqrt(1/(LC) - alpha^2) = 99498.744 rad/s. Closed form v_c = V0 exp(-alpha t)(cos(omega_d t) + alpha/omega_d sin(omega_d t)), i_l = V0/(L omega_d) exp(-alpha t) sin(omega_d t). Netlist: `benchmarks/xsim/cases/` (3 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_c | 75 µs | 2.24158 V | 0.01 | 2.24187 ✓ | 2.24185 ✓ | 2.24158 ✓ | 2.24158 ✓ |
| v_c | 108 µs | -1.00401 V | 0.01 | -1.00432 ✓ | -1.00432 ✓ | -1.00402 ✓ | -1.00401 ✓ |
| v_c | 150 µs | -1.42309 V | 0.01 | -1.42294 ✓ | -1.42292 ✓ | -1.42309 ✓ | -1.42309 ✓ |
| v_c | 300 µs | -0.0478005 V | 0.01 | -0.0479226 ✓ | -0.0479229 ✓ | -0.0478012 ✓ | -0.0478005 ✓ |
| i_l | 75 µs | 0.438812 A | 0.00086 | 0.438809 ✓ | 0.438803 ✓ | 0.438812 ✓ | 0.438812 ✓ |
| i_l | 92 µs | 0.107178 A | 0.00086 | 0.107208 ✓ | 0.107208 ✓ | 0.107179 ✓ | 0.107178 ✓ |
| i_l | 150 µs | 0.158215 A | 0.00086 | 0.15824 ✓ | 0.158238 ✓ | 0.158215 ✓ | 0.158215 ✓ |
| i_l | 300 µs | -0.0500374 A | 0.00086 | -0.0500411 ✓ | -0.0500411 ✓ | -0.0500374 ✓ | -0.0500374 ✓ |

### sync-buck

Input: Synchronous buck start-up, 48 V to about 12 V: two PWM switches (200 kHz, D = 0.25, complementary low side, R_on = 10 mOhm, R_off = 1 MOhm, no dead time), L = 22 uH, C = 100 uF, R_load = 0.6 Ohm, all states zero at t = 0. No closed form for the start-up: reference is the median of the other simulators (consensus). Netlist: `benchmarks/xsim/cases/` (6 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_out | 136 µs | 14.4767 V | 0.15 | 14.4767 ✓ | 14.4767 ✓ | 14.4767 ✓ | – |
| v_out | 500 µs | 11.9739 V | 0.15 | 11.9739 ✓ | 11.9739 ✓ | 11.9739 ✓ | – |
| v_out | 1.0 ms | 11.7968 V | 0.15 | 11.7968 ✓ | 11.7972 ✓ | 11.7968 ✓ | – |
| v_out | 2.0 ms | 11.7989 V | 0.15 | 11.7989 ✓ | 11.799 ✓ | 11.7989 ✓ | – |
| i_l | 252 µs | 17.6088 A | 0.31 | 17.6088 ✓ | 17.6088 ✓ | 17.6088 ✓ | – |
| i_l | 500 µs | 18.7697 A | 0.31 | 18.7697 ✓ | 18.7698 ✓ | 18.7697 ✓ | – |
| i_l | 1.0 ms | 18.65 A | 0.31 | 18.65 ✓ | 18.6504 ✓ | 18.65 ✓ | – |
| i_l | 2.0 ms | 18.6494 A | 0.31 | 18.6494 ✓ | 18.6494 ✓ | 18.6494 ✓ | – |

### transformer-4w

Input: Four-winding transformer driven by a 20 V, 20 kHz cosine (sine with phase 90 deg, so the magnetizing flux starts without offset) on winding 1 (N1 = 20 turns, L_m = 200 uH referred to winding 1, leakage 2 uH, R = 50 mOhm) with three loaded secondaries (N = 40, 10, 5 turns, leakage n^2 * 2 uH, R = 200, 20, 10 mOhm; loads 100, 5, 1 Ohm to ground). Linear, so the steady state has a closed form (phasors); all states zero at t = 0. Covers 2 to 4 windings with winding resistance in the translators; the waveforms are compared by consensus. Netlist: `benchmarks/xsim/cases/` (8 elements).

| Probe | t | Expected | Allowed ± | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|---|---|
| v_s2 | 2 µs | 38.1072 V | 0.39 | 38.1072 ✓ | 38.104 ✓ | 38.1072 ✓ | 38.1072 ✓ |
| v_s2 | 100 µs | 39.1446 V | 0.39 | 39.1446 ✓ | 39.1438 ✓ | 39.1446 ✓ | 39.1446 ✓ |
| v_s2 | 200 µs | 39.1446 V | 0.39 | 39.1446 ✓ | 39.1439 ✓ | 39.1446 ✓ | 39.1446 ✓ |
| v_s2 | 400 µs | 39.1446 V | 0.39 | 39.1446 ✓ | 39.1446 ✓ | 39.1446 ✓ | 39.1446 ✓ |
| v_s3 | 2 µs | 9.50842 V | 0.098 | 9.50842 ✓ | 9.50762 ✓ | 9.50842 ✓ | 9.50842 ✓ |
| v_s3 | 100 µs | 9.76526 V | 0.098 | 9.76526 ✓ | 9.76504 ✓ | 9.76526 ✓ | 9.76526 ✓ |
| v_s3 | 200 µs | 9.76526 V | 0.098 | 9.76526 ✓ | 9.76506 ✓ | 9.76526 ✓ | 9.76526 ✓ |
| v_s3 | 400 µs | 9.76525 V | 0.098 | 9.76525 ✓ | 9.76525 ✓ | 9.76525 ✓ | 9.76526 ✓ |
| v_s4 | 2 µs | 4.72586 V | 0.049 | 4.72586 ✓ | 4.72546 ✓ | 4.72586 ✓ | 4.72586 ✓ |
| v_s4 | 100 µs | 4.85269 V | 0.049 | 4.85269 ✓ | 4.85258 ✓ | 4.85269 ✓ | 4.85269 ✓ |
| v_s4 | 200 µs | 4.85269 V | 0.049 | 4.85269 ✓ | 4.85259 ✓ | 4.85269 ✓ | 4.85269 ✓ |
| v_s4 | 400 µs | 4.85269 V | 0.049 | 4.85269 ✓ | 4.85268 ✓ | 4.85269 ✓ | 4.85269 ✓ |
| i_p | 100 µs | 2.94349 A | 0.031 | 2.94349 ✓ | 2.94345 ✓ | 2.9435 ✓ | 2.94349 ✓ |
| i_p | 200 µs | 2.94352 A | 0.031 | 2.94352 ✓ | 2.9435 ✓ | 2.94357 ✓ | 2.94352 ✓ |
| i_p | 374 µs | -2.80718 A | 0.031 | -2.80722 ✓ | -2.80681 ✓ | -2.80714 ✓ | -2.80722 ✓ |
| i_p | 400 µs | 2.94361 A | 0.031 | 2.94359 ✓ | 2.94362 ✓ | 2.94367 ✓ | 2.94359 ✓ |

## Run time

Two times per tool and case, both the median of the repeated runs. *Total time* is what a user waits for on the command line; *solver time* is the numerical work alone as the tool measures it itself. Compare solver times between tools for the kernels, total times for the user's view (process start, compilation and file output included).

| Tool | Total time covers | Solver time covers |
|---|---|---|
| jouleon | Wall time of the `jouleon` CLI process: process start, reading and parsing the JSON input, the solve, writing the JSON result to stdout. | `compute_time_s` that the CLI measures itself (`--timing`) around the tool call: input conversion to the netlist, the transient solve, building the result (sampled probes, statistics). No process start, file I/O or printing. Transformer cases go through the SPICE import; there the time also includes turning the schematic into nets. |
| ngspice | Wall time of `ngspice -b deck.cir`: process start, reading the deck, the transient analysis, writing the `wrdata` result file. | "Transient analysis time" that ngspice reports itself (`rusage trantime`): the transient analysis only (time-step loop with matrix load and solve), in steps of 1 ms. |
| openmodelica | Build + run: `omc` translating the model and compiling the C code (build, shown separately), plus the wall time of the compiled executable (start, initialisation, integration, writing the CSV result). | "simulation" time that the executable reports itself (`-lv=LOG_STATS`): the integration with DASSL only, without initialisation and result output. |
| julia-mtk | Wall time of the `julia` process: start, loading the packages, building and simplifying the ModelingToolkit system, creating the ODE problem, the first solve including JIT compilation, the warm repeat solves and writing the CSV. | Warm `solve` measured in the running Julia session with `@elapsed` (median of the repeats), compiled code only. The first solve including JIT compilation is shown in brackets. |

### Solver time

| Case | Elements | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|
| cauer-thermal | 10 | 7.7 ms | 29.0 ms | 4.3 ms | 21.0 ms (first 17.10 s) |
| diode-buck | 6 | 19.0 ms | 135.0 ms | 89.3 ms | – |
| flyback | 9 | 132.0 ms | 389.0 ms | 515.8 ms | – |
| igbt-half-bridge | 14 | 8.6 ms | 85.0 ms | 89.1 ms | – |
| rc-ladder-10 | 21 | 2.0 ms | 4.0 ms | 621 µs | 4.1 ms (first 36.08 s) |
| rc-ladder-100 | 201 | 16.1 ms | 18.0 ms | 2.1 ms | 46.1 ms (first 359.87 s) |
| rc-ladder-1000 | 2001 | 146.2 ms | 168.0 ms | 21.6 ms | – |
| rc-step | 3 | 367 µs | 1.0 ms | 519 µs | 1.0 ms (first 8.01 s) |
| rlc-ringdown | 3 | 1.6 ms | 10.0 ms | 1.4 ms | 5.1 ms (first 11.20 s) |
| sync-buck | 6 | 21.8 ms | 128.0 ms | 75.9 ms | – |
| transformer-4w | 8 | 7.0 ms | 4.0 ms | 2.8 ms | 3.5 ms (first 18.37 s) |

### Total time

| Case | Elements | jouleon | ngspice | openmodelica | julia-mtk |
|---|---|---|---|---|---|
| cauer-thermal | 10 | 10.2 ms | 46.8 ms | 3.36 s (build 3.35 s + run 15.7 ms) | 60.29 s |
| diode-buck | 6 | 24.7 ms | 170.4 ms | 2.89 s (build 2.72 s + run 175.9 ms) | – |
| flyback | 9 | 140.0 ms | 434.9 ms | 3.63 s (build 2.74 s + run 881.4 ms) | – |
| igbt-half-bridge | 14 | 11.9 ms | 99.4 ms | 3.22 s (build 3.05 s + run 173.8 ms) | – |
| rc-ladder-10 | 21 | 4.0 ms | 11.9 ms | 2.75 s (build 2.74 s + run 10.2 ms) | 79.85 s |
| rc-ladder-100 | 201 | 18.8 ms | 26.6 ms | 5.08 s (build 5.02 s + run 57.3 ms) | 443.42 s |
| rc-ladder-1000 | 2001 | 154.8 ms | 185.3 ms | 32.13 s (build 31.33 s + run 800.4 ms) | – |
| rc-step | 3 | 2.3 ms | 8.2 ms | 2.62 s (build 2.62 s + run 6.5 ms) | 44.79 s |
| rlc-ringdown | 3 | 3.8 ms | 19.2 ms | 2.64 s (build 2.63 s + run 8.9 ms) | 51.33 s |
| sync-buck | 6 | 28.6 ms | 166.4 ms | 2.83 s (build 2.72 s + run 113.6 ms) | – |
| transformer-4w | 8 | 9.9 ms | 12.3 ms | 2.70 s (build 2.69 s + run 12.2 ms) | 67.29 s |

## Errors

- **diode-buck / julia-mtk**: `julia --project=/home/runner/work/Jouleon/Jouleon/benchmarks/xsim/julia case.jl exited 1`
- **flyback / julia-mtk**: `julia --project=/home/runner/work/Jouleon/Jouleon/benchmarks/xsim/julia case.jl exited 1`
- **igbt-half-bridge / julia-mtk**: `julia --project=/home/runner/work/Jouleon/Jouleon/benchmarks/xsim/julia case.jl exited 1`
- **sync-buck / julia-mtk**: `julia --project=/home/runner/work/Jouleon/Jouleon/benchmarks/xsim/julia case.jl exited 1`

## Performance vs. baseline (`ubuntu-latest.json`)

Jouleon wall time vs. baseline (regression: > 1.5x and > noise slack)

| Case | Baseline | Now | Ratio | Status |
|---|---|---|---|---|
| cauer-thermal | 8.0 ms | 10.2 ms | 1.28x | noise (both below 20 ms floor) |
| diode-buck | 20.0 ms | 24.7 ms | 1.23x | ok |
| flyback | 129.0 ms | 140.0 ms | 1.09x | ok |
| igbt-half-bridge | 10.0 ms | 11.9 ms | 1.19x | noise (both below 20 ms floor) |
| rc-ladder-10 | 3.0 ms | 4.0 ms | 1.34x | noise (both below 20 ms floor) |
| rc-ladder-100 | 14.0 ms | 18.8 ms | 1.34x | noise (both below 20 ms floor) |
| rc-ladder-1000 | 127.0 ms | 154.8 ms | 1.22x | ok |
| rc-step | 2.0 ms | 2.3 ms | 1.15x | noise (both below 20 ms floor) |
| rlc-ringdown | 3.0 ms | 3.8 ms | 1.26x | noise (both below 20 ms floor) |
| sync-buck | 26.0 ms | 28.6 ms | 1.10x | ok |
| transformer-4w | 7.0 ms | 9.9 ms | 1.42x | noise (both below 20 ms floor) |
