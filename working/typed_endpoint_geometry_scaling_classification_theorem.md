# Typed-endpoint geometry scaling classification

## Classification

The D41 symmetric endpoint-kernel law supplies genuine diagonal
decoration/state-to-geometry backreaction: after the durable type labels are
forgotten and every model is retuned to the same four-dimensional
Myrheim--Meyer ordering fraction, nonconstant endpoint kernels change
intrinsic interval abundances.  This is an effect on the bare causal order,
not a labeled observable or a relation-density artifact.

For three durable types with state `mu`, write `S=sum_a mu_a^2` and use the
symmetric contrast family

```text
p_same = p0(1+c),
p_diff = p0[1-c S/(1-S)].
```

The iid endpoint-pair mean remains exactly `p0`.  Hence `c=0` is scalar
transitive percolation, while `c!=0` changes only the latent endpoint-type
structure before transitive closure.

## Finite calibration

At `N=512`, six matched-order models were compared with independent 4D
Minkowski sprinklings at observation sizes 40 and 80.  Every nonconstant
kernel moved the mean interval profile, but only the biased moderate and
biased strong cells separated from scalar TP under trial-level bootstrap.
Neither repaired both observation scales.  Exact-size midpoint calibration
also showed that all cells remained far below the 4D proper-time/volume
scaling reference on local causal intervals.

This finite failure could not be extrapolated because the scalar TP link
defect changes sign with `N`: at small `N` it has too few links, while the
previous continuum gate found too many at large `N`.  The endpoint contrast
reduces links, so a scaling test was required.

## Large-N interval-abundance result

The strong biased cell

```text
mu=(1/2,1/4,1/4),  c=3/2
```

was followed from `N=512` to `4096`, with `p0` independently retuned at every
size to the 4D ordering fraction.  It crossed from worsening the interval
profile at small `N` to improving it at `N=2048` and `4096`.

An independent held-out gate then regenerated the tuning, histories and
Minkowski reference from fresh seeds.  At matched ordering density it found:

| `N` | observation size | scalar-TP interval TV | typed interval TV | change |
|---:|---:|---:|---:|---:|
| 2048 | 40 | 0.0645 | 0.0318 | -0.0327 |
| 2048 | 80 | 0.0880 | 0.0697 | -0.0183 |
| 4096 | 40 | 0.0860 | 0.0362 | -0.0498 |
| 4096 | 80 | 0.1158 | 0.0564 | -0.0595 |

All four upper 95-percent trial-bootstrap bounds cleared the independently
regenerated Minkowski split-reference noise margin.  At `N=4096` the typed
kernel therefore reduces the tested interval-profile error by roughly one
half.  This is the first held-out positive causal-geometry signal produced by
the D41 decorated backreaction family.

## Independent midpoint falsifier

The same frozen kernel was tested on local midpoint scaling, which was not
used in selecting it.  Every causal interval was compared with a fresh 4D
Minkowski calibration at exactly the same inclusive cardinality.

The cross-observable gate failed.  In the largest interval bin, `64--127`,
the candidate increased the mean absolute midpoint residual by

```text
+0.1029  at N=2048,  95% CI [+0.0554,+0.1494],
+0.0534  at N=4096,  95% CI [+0.0090,+0.0975].
```

Thus the endpoint kernel repairs a standard locality statistic but does not
restore the four-dimensional volume/proper-time relation.  Interval
abundances and midpoint scaling are independent constraints in this model;
matching ordering fraction plus one of them is not sufficient for
manifoldlikeness.

## Consequence

The result is mixed but structural:

1. Decorations and their state can backreact on intrinsic unmarked causal
   geometry without violating the D41 normalization, Bell-locality or DGC
   contracts.
2. A nontrivial large-`N` improvement is possible; the earlier classical-TP
   interval defect is not immutable under marked growth.
3. Simple stationary same/different-type assortativity does not generate a
   manifoldlike 4D geometry.  It redistributes local interval counts without
   supplying the correct multiscale volume law.
4. The next geometry search must jointly constrain at least ordering
   fraction, interval abundance and midpoint scaling.  Optimizing any one in
   isolation is now explicitly falsified.

## Scope

This is a finite scaling classification of an abstract marked-CST RG family.
The values of `mu`, `c` and the running `p0(N)` are not derived.  The all-causet
identification of the endpoint type with the conserved incidence/provenance
archive remains conditional.  No continuum limit, intrinsic metric or
Einstein dynamics is claimed.

Machine certificates:

- `support_typed_endpoint_geometry_observables_gate.py/json`;
- `support_typed_endpoint_geometry_scaling_gate.py/json`;
- `support_typed_endpoint_geometry_heldout_gate.py/json`;
- `support_typed_endpoint_midpoint_crosscheck_gate.py/json`.
