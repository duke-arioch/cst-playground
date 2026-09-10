# D41 typed-endpoint intrinsic geometry gate

## Verdict

D41 endpoint types measurably change intrinsic causal shape at fixed ordering fraction, but none repairs the Minkowski interval profile at both tested scales above the reference-noise gate.

Every observable below forgets the durable type labels. Each model was
retuned to the same four-dimensional Myrheim--Meyer ordering fraction,
so the comparison tests causal shape rather than raw relation density.

## Matched-order geometry comparison

| model | p0 | p_same | p_diff | fine d_MM | interval TV m=40 | delta vs TP (95% CI) | interval TV m=80 | delta vs TP (95% CI) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| scalar_TP | 0.010957 | 0.010957 | 0.010957 | 3.996 | 0.0694 | +0.0000 [+0.0000,+0.0000] | 0.1626 | +0.0000 [+0.0000,+0.0000] |
| Haar_disassortative | 0.010723 | 0.002145 | 0.015012 | 4.001 | 0.0743 | +0.0050 [-0.0163,+0.0274] | 0.1710 | +0.0085 [-0.0149,+0.0302] |
| Haar_moderate_assortative | 0.010957 | 0.021914 | 0.005479 | 3.967 | 0.0769 | +0.0076 [-0.0112,+0.0248] | 0.1653 | +0.0027 [-0.0177,+0.0235] |
| Haar_strong_assortative | 0.011660 | 0.032648 | 0.001166 | 4.011 | 0.0869 | +0.0175 [-0.0059,+0.0452] | 0.1817 | +0.0192 [-0.0038,+0.0407] |
| biased_moderate_assortative | 0.010723 | 0.021445 | 0.004289 | 3.980 | 0.0959 | +0.0265 [+0.0087,+0.0474] | 0.1730 | +0.0105 [-0.0113,+0.0327] |
| biased_strong_assortative | 0.011074 | 0.027686 | 0.001107 | 3.979 | 0.1080 | +0.0387 [+0.0122,+0.0712] | 0.1983 | +0.0357 [+0.0094,+0.0599] |

Independent Minkowski split-reference interval-TV noise:

- m=40: `0.00850`
- m=80: `0.00219`

## Midpoint scaling

The estimator is evaluated only on intrinsic causal intervals and
stratified by inclusive interval cardinality. Direct four-dimensional
Minkowski intervals calibrate its finite-size bias:

- N=24: mean `3.119` +/- `0.021` (standard error)
- N=48: mean `3.530` +/- `0.020` (standard error)
- N=96: mean `3.874` +/- `0.019` (standard error)

| model | d_mid 16-31 | d_mid 32-63 | d_mid 64-127 |
|---|---:|---:|---:|
| scalar_TP | 1.917 | 2.505 | 2.975 |
| Haar_disassortative | 1.907 | 2.488 | 2.929 |
| Haar_moderate_assortative | 1.906 | 2.494 | 3.052 |
| Haar_strong_assortative | 1.892 | 2.395 | 2.829 |
| biased_moderate_assortative | 1.883 | 2.468 | 2.820 |
| biased_strong_assortative | 1.937 | 2.446 | 2.745 |

## Scope

- The D41 law remains exactly normalized, Bell-local and DGC by its
  existing theorem; this gate samples that law rather than retesting
  its finite algebra.
- The tuned p0(N) values define a finite RG-family diagnostic, not a
  proved projectively consistent continuum law.
- A type-sensitive change in an unmarked observable is genuine diagonal
  state/decorated backreaction, but only a robust move toward the
  Minkowski reference counts as a manifoldlikeness improvement.
- Identifying D41 endpoint types with the conserved incidence/provenance
  archive remains conditional on the previously named bridge.

## Reproduction

```text
python working/support_typed_endpoint_geometry_observables_gate.py
```
