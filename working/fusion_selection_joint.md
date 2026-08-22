# Joint kernel/event rigidity and the route to matter

## Question

The fixed-kernel selection theorem ruled out arbitrary scalar reweighting of
the 15 supported tetrahedron closures.  Could a local deformation survive if
the rank-one interface state and event law move together?

## Smallest joint local ansatz

The event law again has 15 arbitrary resolved closure multipliers.  The
boundary state is multiplied, to first order, by the most general product of
local factors that distinguishes:

- vacuum and tau boundary edges; and
- admissible boundary triangles containing 0, 2, or 3 tau labels.

Together with four independent move rates, this gives

```text
15 event + 5 interface + 4 rate = 24 tangent variables.
```

Linearizing the four full-density pullback equations gives a `165 x 24`
matrix.

## Exact result

The matrix has rank 20 and nullity four.  The four null directions are all
explicitly nonphysical:

1. overall event scale with the corresponding rate rescaling;
2. uniform normalization per boundary edge;
3. uniform normalization per boundary face; and
4. the exact incidence identity

```text
2 N_tau_edges - 2 N_faces_with_2_tau - 3 N_faces_with_3_tau = 0.
```

The last identity follows because every boundary edge belongs to two faces.
After quotienting these four directions, the physical tangent nullity is
zero.

> **Joint local-rigidity theorem.**  At the TV sphere vacuum, there is no
> infinitesimal joint deformation consisting of arbitrary closure-local event
> multipliers and edge/triangle-local rank-one interface factors, modulo
> normalization, rate, and incidence gauges.

## Exact certificate

The numerical matrix has a large smallest nonzero singular value (`5.868`).
More importantly, its rank/nullity is `20/4` at every root of
`t^4-t^2-1` in both `F_101` and `F_181`.  The four explicit characteristic-
zero null vectors give `rank <= 20`; a nonzero reduced 20-minor gives
`rank >= 20`.  Hence the rank decision is exact over the Fibonacci number
field.

## Interpretation

The rank-one sphere vacuum is locally isolated more strongly than the
power-law audit suggested:

- changing event weights alone fails;
- changing local edge/triangle kernel factors with them still fails;
- the only survivors are conventions that do not change physics.

This does not say that matter is impossible.  It says matter is not a scalar
deformation of the unpunctured rank-one vacuum.  It must enlarge the state
space.

## Next minimal matter model

The natural next object is a **punctured sphere with persistent defect
worldlines**.  Four Fibonacci tau punctures with fixed total vacuum already
have a two-dimensional fusion space.  Growth in the complement acts on this
space, F-moves transport its basis, and the punctures persist through the
event log.  This realizes the intended ontology:

```text
events build geometry;
defect worldlines are persistent patterns in that geometry;
their fusion space carries quantum matter degrees of freedom.
```

The decisive experiment is therefore:

1. construct the four-puncture interface and its two fusion channels;
2. implement append-only tetrahedron moves away from and adjacent to the
   defect strands;
3. verify strong positivity and full-density consistency on the resulting
   rank-two kernel;
4. check F-covariance and Markov-boundary Bell locality; and
5. recover finite-group charge worldlines at the pointed anchor.

This is a structured defect/module extension, not another scalar-weight scan.

## Reproduction

```text
python working/fusion_selection_joint.py
```
