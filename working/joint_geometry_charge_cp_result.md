# Joint geometry--charge CP test

## Model

The smallest bounded causal-shape input was attached to every charged vertex:

```text
h_sigma = (Hasse-parent count capped at 2, grandparent-present flag).
```

It reads only the radius-two causal past, takes five possible values, contains
no stage number, and is exactly invariant under causet relabeling.  The local
charge Gram matrix was frozen to the earlier `S3 x J`-invariant optimum, so the
new test could not win by silently refitting the charge metric.

Three auxiliary variants were fitted on stages 1--3 only:

- shape scalar weights;
- charge-only noncommuting `S3` reflections; and
- geometry-conditioned charge reflections.

Stage 4, of dimension `4912`, was held out.  All kernels include the same small
identity component, making positivity and full rank structural.

## Predictive result

The causal-shape potential is the first tested boundary metric to pass the
predeclared stage-4 recursion gate:

| auxiliary rule | stage-3 error | held-out stage-4 error |
|---|---:|---:|
| charge only | `20.115%` | `49.952%` |
| shape only | `0.262%` | `2.550%` |
| optimized joint | `0.262%` | `2.551%` |

The shape and joint kernels are full rank, `J`-closed below `4e-18`, locally
`S3 x J` invariant below `1e-16`, and have stage-4 condition bounds near
`9e3`.  The joint channel does not improve the metric prediction: it reproduces
the shape-only answer while adding a unique fixed point.

This identifies a clean division of labor.  The conserved charge alone does
not determine the boundary metric.  A local causal-shape potential supplies
the missing recursion, while noncommuting charge mixing can select a Perron
direction without materially changing it.

## Primitive completion

To avoid tuning the holdout, the shape optimum was frozen and the uniform
reflection strength was selected only by a requested CP spectral gap.  Three
predeclared targets all preserve the prediction:

| CP gap | stage-3 error | held-out stage-4 error | condition bound |
|---:|---:|---:|---:|
| `0.001` | `0.2623%` | `2.5507%` | `8.98e3` |
| `0.005` | `0.2642%` | `2.5527%` | `8.84e3` |
| `0.010` | `0.2666%` | `2.5553%` | `8.66e3` |

Every completion has fixed multiplicity one, fixes `I/2` to below `5e-16`, is
full rank and `J`-closed, and passes the `5%` holdout criterion.  Therefore a
primitive positive metric recursion genuinely coexists with the decorated CST
growth in this finite window.

## Erasure audit

The metric success is not yet a quantum-geometry success.  Its past-complexity
coefficient hit the widened fit boundary `a_p=-5`, so a fixed, non-fitted grid
was evaluated:

| `a_p` | stage-4 error | median stage-4 raw feature weight |
|---:|---:|---:|
| `-2.5` | `15.985%` | `19.69%` |
| `-5.0` | `2.550%` | `3.02%` |
| `-7.5` | `0.671%` | `0.463%` |
| `-10.0` | `0.841%` | `0.071%` |

There is a finite grid minimum rather than monotonic collapse, but the best
prediction is erasure-dominated: a typical stage-4 state carries less than one
percent of the all-minimal off-diagonal feature weight.  The identity floor
keeps the kernel full rank while most nontrivial geometry coherence is strongly
suppressed.  This resembles the successful but geometry-depolarizing Fibonacci
conditional expectation and prevents interpreting the present pass as retained
quantum geometry.

## Exact `D=2` obstruction

There is also an algebraic obstruction independent of the numerical fit.  If a
channel on a two-dimensional auxiliary space retains the complete physical
`M2` algebra, it fixes four linearly independent operators.  Its fixed
multiplicity is then four and its mixing gap is zero.  Conversely, a primitive
channel with a unique fixed point necessarily contracts the three non-scalar
qubit directions.

The data realize both sides exactly:

- the shape-only channel has fixed multiplicity four and can leave `M2`
  untouched, but it does not select a Perron direction;
- each primitive completion has fixed multiplicity one and a positive gap, but
  cannot protect the same `M2` as a noiseless algebra.

Thus one `D=2` factor cannot simultaneously be the metric selector and the
protected qubit.

## Narrowed next architecture

The minimal repair has total bond dimension four:

```text
M2_physical tensor M2_metric,
R = id_physical tensor R_metric(h_sigma, charge).
```

The first factor carries the already verified same-clock `S3` doublet algebra.
The second factor is primitive and selects the positive boundary metric.  The
next test must keep the shape-only stage-4 error below `5%`, fix all four
physical `M2` basis operators exactly, mix the metric ancilla with gap at least
`1e-3`, and add a non-erasure gate on off-diagonal geometry coherence.  Only
after those gates pass is the finite Bateman--Turok null/orthogonality test
physically meaningful.

## Reproduction

```powershell
python working/joint_geometry_charge_cp.py
python working/joint_cp_primitive_completion.py
python working/h_sigma_erasure_audit.py
```

The corresponding JSON files contain the full diagnostics.
