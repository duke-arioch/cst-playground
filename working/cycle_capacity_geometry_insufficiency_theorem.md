# Causal-cycle-capacity geometry insufficiency theorem

## Status

`D52 derived_contract`, with an all-size analytic counterexample and exact
support diagnostics through seven events.

The theorem evaluates the conditional C53 causal-cycle-capacity model. It
does not adopt C53 as fundamental physics and uses no CSG probability law.

## 1. Analytic obstruction

Recall that an append with precursor `I` has cost

`ell(I)=k(I)-c(I)`,

where `k` is the number of maximal precursor elements and `c` is the number
of components of its induced Hasse graph. The accumulated capacity use is

`L(C)=sum_v ell(past(v))`.

For the `n`-element antichain, every precursor at birth is empty, so every
cost is zero and

`L(A_n)=0`.

Its ordering fraction is zero, height is one, and width is `n`.

For the `n`-element chain, every nonempty precursor is connected and has one
maximal element. Hence `k=c=1` at every noninitial birth and

`L(T_n)=0`.

Its ordering fraction is one, height is `n`, and width is one.

Therefore every budget `B>=0`, including the strongest `B=0` support, contains
both causal extremes for every size. No fixed finite cycle capacity can by
itself:

- bound ordering density away from zero or one;
- select a height or width scaling;
- imply a finite dimension;
- force an extended or manifoldlike causal geometry.

This is an all-size theorem and made a large stochastic simulation
unnecessary.

## 2. Exact finite support effect

The negative conclusion is not because the filter does nothing. At seven
events there are 96,428 naturally labelled causets, with capacity histogram

| `L` | causets |
|---:|---:|
| 0 | 67,277 |
| 1 | 21,198 |
| 2 | 6,551 |
| 3 | 1,182 |
| 4 | 197 |
| 5 | 21 |
| 6 | 2 |

The accessible counts are:

| budget `B` | retained | excluded |
|---:|---:|---:|
| 0 | 67,277 | 29,151 |
| 1 | 88,475 | 7,953 |
| 2 | 95,026 | 1,402 |
| 3 | 96,208 | 220 |

Despite these nontrivial exclusions, the `B=0` ranges equal the full ranges:

| observable | all causets | `B=0` |
|---|---:|---:|
| ordering fraction | `0..1` | `0..1` |
| height | `1..7` | `1..7` |
| width | `1..7` | `1..7` |

Thus support restriction and geometric selection are demonstrably different
notions.

## 3. Why counting averages do not rescue the model

Uniform counting over naturally labelled causets produces different metric
means after the capacity filter. But C53 supplies no branch measure, and
natural-label counting weights an unlabelled causet by its number of natural
labellings. These averages are diagnostics of one chosen counting measure,
not physical predictions.

Selecting another reference measure could change them, exactly as D46's
MaxCal theorem warns. The support rule alone cannot say which surviving
geometries are typical.

## 4. Consequence

C53 remains a mathematically valid example of state/resource-dependent
access, but it fails the physical purpose for which it was introduced. It
should not be promoted into the core programme.

Its useful residue is conceptual:

1. a consistent, covariant, nontrivial support constraint may still leave all
   causal extremes;
2. conservation plus finite resources need not select geometry;
3. a geometry programme must constrain relational shape strongly enough to
   remove both chainlike and antichainlike extremes, or supply a justified
   measure that makes them atypical;
4. such a measure returns us to D51's non-scalar effect or boundary-state
   alternatives and must be named as new physical input.

The programme should retain D51's normal-form theorem and D52's insufficiency
result, while keeping C53 only as a rejected-for-selection conditional
example.

## 5. Falsifiers and scope

The theorem would be false if either the chain or antichain acquired positive
cycle cost, or if `B=0` failed to retain the full ordering, height, and width
extrema. Neither happens.

The theorem does not prove that every possible resource constraint fails. A
different intrinsic resource sensitive to the chain/antichain distinction,
or a separately justified non-scalar quantum effect, could still narrow
geometry. It proves only that bounded causal-cycle creation is insufficient.

## Reproducibility

Run:

`python working/support_cycle_capacity_geometry_gate.py`

Machine-readable output:
`support_cycle_capacity_geometry_gate.json`.

Human-readable certificate:
`support_cycle_capacity_geometry_gate_result.md`.
