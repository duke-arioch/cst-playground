# Vanilla versus decorated propagation-kinematics gate

## Verdict

ORDER-MEDIUM RESPONSE: the same parameter-free propagation probe distinguishes frozen D41 from vanilla TP at matched ordering density; Minkowski-directed improvement occurs at exact sizes ['24', '48', '96'].

The probe retains the full path-count polynomial; no hop amplitude,
mass, phase or field dynamics is chosen. Negative deltas mean that the
D41 propagation profile is closer than TP to the 4D Minkowski reference.

| interval N | probe | delta TV (95% CI) | delta JS | delta W1 | mean hops: Mink / TP / D41 |
|---:|---|---:|---:|---:|---:|
| 24 | causal_chain | -0.0046 [-0.0204,+0.0104] | -0.0040 | -0.0020 | 2.550 / 5.528 / 5.485 |
| 24 | Hasse_path | -0.0188 [-0.0338,-0.0044] | -0.0142 | -0.0086 | 2.841 / 8.075 / 7.885 |
| 48 | causal_chain | -0.0121 [-0.0295,+0.0042] | -0.0069 | -0.0025 | 2.915 / 6.484 / 6.371 |
| 48 | Hasse_path | -0.0051 [-0.0114,+0.0013] | -0.0049 | -0.0042 | 3.264 / 8.988 / 8.793 |
| 96 | causal_chain | -0.0134 [-0.0243,-0.0024] | -0.0143 | -0.0024 | 3.424 / 7.419 / 7.190 |
| 96 | Hasse_path | -0.0016 [-0.0093,+0.0061] | -0.0028 | -0.0029 | 3.812 / 9.892 / 9.619 |

## Classification

Ordering-fraction match: `True` (D41-TP `+0.00001`).

- `causal_chain`: all-metric improvement sizes `['24', '48', '96']`; all-metric worsening sizes `[]`; significant TV-response sizes `['96']`.
- `Hasse_path`: all-metric improvement sizes `['24', '48', '96']`; all-metric worsening sizes `[]`; significant TV-response sizes `['24']`.

## Premortem scope

- Analytical chain and diamond coefficients are checked exactly.
- Endpoints and interval sizes are intrinsic; birth labels are not read.
- The full coefficient polynomial avoids selecting a hop/stop weight.
- The same probe and exact-size sampling are used for every ensemble.
- This measures propagation phase space supplied by causal order. It
  is not a Hamiltonian, d'Alembertian, matter field, or quantum measure.

## Reproduction

```text
python working/support_vanilla_vs_decorated_propagation_kinematics_gate.py
```
