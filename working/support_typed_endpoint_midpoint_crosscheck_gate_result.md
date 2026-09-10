# D41 midpoint-scaling cross-observable gate

## Verdict

CROSS-OBSERVABLE FAIL: the interval-profile repair does not generalize to the preregistered midpoint-scaling criterion.

The endpoint kernel was frozen from the held-out interval-profile gate.
Each sampled causal interval is compared with a fresh 4D Minkowski
midpoint reference at exactly the same inclusive cardinality. Negative
delta absolute residual favors the decorated model.

| N | interval size | TP abs residual | candidate abs residual | delta (95% bootstrap CI) | TP signed residual | candidate signed residual |
|---:|---:|---:|---:|---:|---:|---:|
| 2048 | 16-31 | 1.1004 | 1.1035 | +0.0032 [-0.0336,+0.0401] | -1.1004 | -1.1035 |
| 2048 | 32-63 | 0.9573 | 0.9456 | -0.0118 [-0.0500,+0.0261] | -0.9573 | -0.9456 |
| 2048 | 64-127 | 0.6441 | 0.7470 | +0.1029 [+0.0554,+0.1494] | -0.6440 | -0.7470 |
| 4096 | 16-31 | 1.1592 | 1.1310 | -0.0283 [-0.0646,+0.0092] | -1.1592 | -1.1310 |
| 4096 | 32-63 | 0.9437 | 0.9463 | +0.0026 [-0.0365,+0.0422] | -0.9437 | -0.9463 |
| 4096 | 64-127 | 0.6059 | 0.6593 | +0.0534 [+0.0090,+0.0975] | -0.6059 | -0.6588 |

## Decision rule

PASS iff at N=4096 the upper 95% bootstrap bound on candidate-minus-TP mean absolute midpoint residual is below zero in all three interval-size bins, and at N=2048 no bin has a lower bound above zero.

## Scope

Midpoint scaling is independent of the interval-abundance statistic
used to select the candidate, but it is still a finite causal-set
manifoldlikeness diagnostic rather than a metric or continuum proof.

## Reproduction

```text
python working/support_typed_endpoint_midpoint_crosscheck_gate.py
```
