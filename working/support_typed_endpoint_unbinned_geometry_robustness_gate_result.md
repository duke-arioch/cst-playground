# Unbinned D41 geometry robustness gate

## Verdict

ROBUSTNESS FAIL: the frozen D41 interval-profile improvement does not satisfy the preregistered unbinned multi-scale, multi-metric criterion.

This audit uses exact, unbinned open-interval cardinalities and an
independent dense-relation-matrix counter. The D41 kernel is frozen from
the previous held-out gate. Negative deltas favor the decorated model.

| N | m | delta TV (95% CI) | delta JS (95% CI) | delta W1 (95% CI) |
|---:|---:|---:|---:|---:|
| 2048 | 24 | -0.0380 [-0.0463,-0.0193] | -0.0457 [-0.0565,-0.0297] | -0.0031 [-0.0034,-0.0019] |
| 2048 | 40 | -0.0186 [-0.0274,-0.0057] | -0.0316 [-0.0471,-0.0135] | -0.0021 [-0.0025,-0.0011] |
| 2048 | 64 | -0.0257 [-0.0360,-0.0143] | -0.0539 [-0.0631,-0.0428] | -0.0023 [-0.0027,-0.0019] |
| 2048 | 80 | -0.0270 [-0.0374,-0.0159] | -0.0555 [-0.0632,-0.0470] | -0.0022 [-0.0025,-0.0019] |
| 2048 | 120 | -0.0098 [-0.0191,-0.0003] | -0.0603 [-0.0673,-0.0524] | -0.0024 [-0.0027,-0.0020] |
| 4096 | 24 | -0.0232 [-0.0411,-0.0039] | -0.0383 [-0.0586,-0.0141] | -0.0015 [-0.0026,-0.0005] |
| 4096 | 40 | -0.0498 [-0.0605,-0.0380] | -0.0620 [-0.0733,-0.0489] | -0.0025 [-0.0031,-0.0019] |
| 4096 | 64 | -0.0590 [-0.0743,-0.0444] | -0.0728 [-0.0866,-0.0584] | -0.0026 [-0.0031,-0.0020] |
| 4096 | 80 | -0.0464 [-0.0623,-0.0338] | -0.0677 [-0.0796,-0.0539] | -0.0022 [-0.0028,-0.0017] |
| 4096 | 120 | -0.0703 [-0.0811,-0.0598] | -0.0782 [-0.0887,-0.0674] | -0.0026 [-0.0030,-0.0022] |

## Decision rule

At N=4096, all five observation sizes must improve in all three
distances. For each distance at least three sizes must have an upper
95% bootstrap bound below minus the independently measured
Minkowski split-reference distance. Candidate-control ordering
fractions must agree within 0.005 at both fine sizes.

## Classification

- ordering match: `False`
- TV: all-scale direction `True`, noise-clearing scales `4/5`
- Jensen_Shannon: all-scale direction `True`, noise-clearing scales `4/5`
- Wasserstein_1_normalized: all-scale direction `True`, noise-clearing scales `4/5`

## Scope

A pass certifies robustness of the interval-distribution improvement
to binning, observation scale and distance choice. It does not repair
the already-failed midpoint-scaling observable or establish
manifoldlikeness.

## Reproduction

```text
python working/support_typed_endpoint_unbinned_geometry_robustness_gate.py
```
