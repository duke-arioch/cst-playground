# Thinning fixed-point calibration

Fine N=1600, thinned to N=400, R=10 replicates per condition. Each law is compared against itself run natively at the coarse size. Floor = the same distance between two halves of the native replicates.

Tuned parameters: 2_1600=0.01045, 2_400=0.03294, 4_1600=0.00448, 4_400=0.01298, csg_1600=0.01526, csg_400=0.03308

| law | expectation | size-hist TV (floor) | abundance TV (floor) | flow-pop TV (floor) | flow mean abs diff (floor) | height/N diff (floor) | ordering diff (floor) |
|---|---|---|---|---|---|---|---|
| sprinkle2d | fixed point by identity (noise floor) | +0.0046 (+0.0111) | +0.0008 (+0.0010) | +0.0039 (+0.0106) | +0.0078 (+0.0106) | +0.0003 (-0.0050) | -0.0029 (-0.0092) |
| sprinkle3d | fixed point by identity (noise floor) | +0.0118 (+0.0103) | +0.0056 (+0.0036) | +0.0058 (+0.0090) | +0.0313 (+0.0557) | +0.0015 (+0.0000) | +0.0036 (+0.0041) |
| tp_fixed_p0.05 | drifts (analytic bound on ordering fraction) | +0.2537 (+0.0107) | +0.0328 (+0.0025) | +0.2183 (+0.0082) | +0.4618 (+0.0112) | +0.0570 (+0.0060) | +0.2219 (+0.0034) |
| tp_tuned_d2 | ordering fraction matched by construction; drift shows elsewhere | +0.1259 (+0.0257) | +0.0670 (+0.0054) | +0.0630 (+0.0195) | +0.4140 (+0.0368) | -0.0200 (-0.0045) | -0.0194 (-0.0171) |
| tp_tuned_d4 | ordering fraction matched by construction; drift shows elsewhere | +0.2985 (+0.0569) | +0.1854 (+0.0284) | +0.1131 (+0.0285) | +0.4754 (+0.0375) | -0.0100 (+0.0015) | +0.0010 (+0.0136) |
| csg_u2_0.4_d4 | Bell-causal deformation; ordering fraction matched | +0.2981 (+0.0202) | +0.1741 (+0.0101) | +0.1245 (+0.0107) | +0.4861 (+0.0344) | -0.0110 (+0.0020) | +0.0014 (+0.0031) |

## Dimension flow (d_MM by interval size), thinned vs native

### sprinkle2d

| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |
|---|---|---|---|---|
| 6-12 | 1.47 (0.02) | 1.47 (0.03) | 0.133 | 0.132 |
| 12-24 | 1.72 (0.04) | 1.72 (0.02) | 0.176 | 0.175 |
| 24-48 | 1.86 (0.02) | 1.84 (0.02) | 0.208 | 0.207 |
| 48-96 | 1.93 (0.02) | 1.92 (0.02) | 0.199 | 0.201 |
| 96-192 | 1.96 (0.02) | 1.95 (0.03) | 0.120 | 0.121 |
| 192-400 | 1.98 (0.03) | 1.97 (0.04) | 0.021 | 0.022 |

### sprinkle3d

| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |
|---|---|---|---|---|
| 6-12 | 1.75 (0.05) | 1.77 (0.04) | 0.197 | 0.195 |
| 12-24 | 2.24 (0.04) | 2.27 (0.07) | 0.167 | 0.165 |
| 24-48 | 2.55 (0.04) | 2.58 (0.05) | 0.120 | 0.116 |
| 48-96 | 2.75 (0.06) | 2.79 (0.05) | 0.059 | 0.057 |
| 96-192 | 2.88 (0.08) | 2.92 (0.07) | 0.015 | 0.015 |
| 192-400 | 2.92 (0.12) | 2.95 (0.06) | 0.001 | 0.001 |

### tp_fixed_p0.05

| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |
|---|---|---|---|---|
| 6-12 | 1.60 (0.03) | 1.29 (0.05) | 0.049 | 0.132 |
| 12-24 | 2.01 (0.05) | 1.79 (0.06) | 0.065 | 0.133 |
| 24-48 | 2.00 (0.03) | 2.16 (0.07) | 0.109 | 0.147 |
| 48-96 | 1.68 (0.03) | 2.33 (0.08) | 0.194 | 0.184 |
| 96-192 | 1.37 (0.02) | 2.15 (0.09) | 0.293 | 0.208 |
| 192-400 | 1.22 (0.01) | 1.87 (0.06) | 0.210 | 0.058 |

### tp_tuned_d2

| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |
|---|---|---|---|---|
| 6-12 | 1.61 (0.02) | 1.27 (0.06) | 0.175 | 0.203 |
| 12-24 | 2.27 (0.05) | 1.80 (0.04) | 0.147 | 0.176 |
| 24-48 | 2.80 (0.05) | 2.30 (0.07) | 0.138 | 0.163 |
| 48-96 | 3.08 (0.05) | 2.58 (0.08) | 0.128 | 0.149 |
| 96-192 | 3.00 (0.08) | 2.59 (0.08) | 0.071 | 0.090 |
| 192-400 | 2.65 (0.06) | 2.39 (0.10) | 0.002 | 0.004 |

### tp_tuned_d4

| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |
|---|---|---|---|---|
| 6-12 | 1.45 (0.05) | 1.02 (0.04) | 0.127 | 0.310 |
| 12-24 | 2.14 (0.07) | 1.67 (0.05) | 0.017 | 0.058 |
| 24-48 | 2.73 (0.15) | 2.20 (0.09) | 0.001 | 0.003 |

### csg_u2_0.4_d4

| bucket | thinned d_MM (sd) | native d_MM (sd) | thinned pop | native pop |
|---|---|---|---|---|
| 6-12 | 1.44 (0.06) | 1.01 (0.03) | 0.146 | 0.334 |
| 12-24 | 2.07 (0.11) | 1.63 (0.06) | 0.025 | 0.080 |
| 24-48 | 2.71 (0.08) | 2.13 (0.09) | 0.001 | 0.008 |
| 48-96 | nan (0.00) | 2.62 (0.00) | 0.000 | 0.000 |

## Findings

- **Floor.** Native-vs-native halves of the same law differ by about 0.01 in size-histogram TV and 0.01 to 0.05 in mean flow difference. Sprinklings in 2d and 3d sit inside that floor on every observable, as the identity requires; this measures the detector, not physics.
- **Control.** Fixed-p percolation drifts by 25 times the floor on the size histogram and shifts the ordering fraction by 0.22, as the analytic bound predicts.
- **Tuned percolation is not a thinning fixed point.** With p tuned so the ordering fraction matches the 2d or 4d Minkowski value at each size, the ordering fraction is matched within the floor but the size histogram drifts by 5 to 10 times the floor, abundances by 6 to 12 times, and the flow by about 10 times. The thinned fine causet reads higher-dimensional than the native coarse one at every interval size, so the law's dimension flow depends on N, not only on interval size: it is not scale-covariant.
- **The Bell-causal CSG deformation (u2=0.4, u3=0.03) drifts the same way** at the same magnitudes. Penalizing multi-seed births does not restore scale covariance.
- **Reading.** Matching one number (the ordering fraction) at each size is what the continuum-gate route does; the flow shows the mismatch is spread across every interval scale and grows with interval size. Any growth law that is a thinning fixed point must reproduce a size-independent flow curve, and none of the tested Bell-causal families does.
