# Curvature-weighted complete-history decoherence gate

## Verdict

**Compatibility passes, coupling does not appear.**  The restored diamond face
action and the parameter-free decorated-diamond quantum kernel coexist in one
normalized, strongly positive complete-history functional on all
`6561` vector-decorated diamonds.  No eventwise normalization is
used, and heat-kernel subdivision commutes with the functional to residual
`2.776e-17`.

The pass is deliberately narrower than quantum gravity.  In the canonical
construction the public incidence ledger `g` and the cycle ledger `h` factor
exactly.  The face action changes the cycle-flux distribution but leaves the
old public-interface interference sector unchanged.  This is a consistent
product of a curvature law and a passive quantum sector, not backreaction.

## Construction

For every assignment of four `Z3 x Z3` Hasse-edge marks, retain

```text
g = e01+e02+e13+e23,
h = e01-e02-e13+e23.
```

Every `(g,h)` pair has exactly `81` edge lifts.  With the
old interface probability `p(g)`, the `O6` overlap `z(g)`, and the restored
heat law `q_t(h)`, the two-order history block is

```text
D_e = P(e)/2 [[1,z(g)],[z(g)*,1]],
P(e) = p(g) q_t(h) / 81.
```

The heat law is uniform in the unused holonomy coordinate and acts on the
previously selected cycle character.  This is one normalization at the
complete-history level.  It is not a row-normalized birth rule.

Across all six old finite-scale kernels and four face areas:

| Audit | Worst value |
|---|---:|
| normalization / marginal / reflection / positivity residual | `3.608e-16` |
| subdivision residual | `2.776e-17` |
| public-cycle mutual information | `9.325e-16` nats |
| sample curved probability at `t=1.0` | `0.421414` |

Thus the action is present and nontrivial, but it commutes with the old
quantum sector.

## Hard control: use the recent factorized history weights

The easy pass might have been an artifact of choosing independent fibres.  As
a stress test, the scalar complete-history weights were therefore extended as
a direct product to `Z3 x Z3`, multiplied by the same face factor, and globally
normalized.  This extension is a diagnostic assumption, not a new programme
law.

| area | old `O6` normalization defect | `I(g:h)` nats | smallest Fourier expectation | full-PD repair vertices |
|---:|---:|---:|---:|---:|
| 0.1 | 0.806493 | 0.226058 | 0.716261 | 0 |
| 0.5 | 0.786722 | 0.277586 | 0.69071 | 0 |
| 1.0 | 0.76305 | 0.327085 | 0.660116 | 0 |
| 2.0 | 0.727177 | 0.384793 | 0.613752 | 0 |

The old `O6` kernel therefore does not survive this harder diagonal unchanged.  Positivity itself is not the issue: every
two-by-two block remains positive.  The obstruction is total quantum-measure
normalization, because the new public marginal need not have zero expectation
of `z_O6`.  In fact all nine character expectations are real and strictly
positive in this control, so **no normalized positive-definite overlap on the
public group exists with that diagonal**, even before imposing the orbit
symmetry.

## What this adds to the programme

The missing face action can be restored consistently at complete-history
level.  But merely placing the two certified ingredients side by side yields

```text
cycle heat action  tensor  passive public-interface quantum kernel.
```

That is useful closure, not the sought quantum-gravity mechanism.  A genuine
next gate must classify **joint** positive overlaps or instruments depending on
`(g,h)` and require normalization for the whole heat semigroup, reflection,
subdivision, and spectator covariance.  It must first ask whether those
constraints force any nonfactorizing solution; fitting a coupling before that
classification would simply replace the missing dynamics by a choice.

## Assumption audit

- The heat-kernel form and `O6` overlap are inherited; neither coupling scale
  nor face area is selected here.
- Uniform `(g,h)` fibres establish existence, not uniqueness or dynamics.
- The direct-product local-weight control is not accepted into the programme.
- No continuum, metric, Einstein dynamics, or quantum backreaction is claimed.

Reproduce with:

```text
python working/support_curvature_weighted_complete_history_gate.py
```
