# Overlapping-observer five-outcome effect gate

## Decision

**FULL OUTCOME COMPLETENESS EXCLUDES EVERY NON-SCALAR SHARP D53 EXTREME, BUT
DOES NOT SELECT A LAW.**

Let `A,B in Delta_5` be the completed-diamond geometry-orbit distributions
conditional on zero and nonzero public holonomy. Conditional on the canonical
Haar restriction for the overlapping theta charts `(a,b)` and `(b,c)`, one
positive complete joint effect family on `(a,b,c)` exists exactly when

```text
sum_i max(A_i-2B_i,0) <= 1/3.
```

Equivalently, every binary coarse-graining of the five geometry outcomes must
lie in the C54 hexagon.

## Constructive normal form

Compatibility is equivalent to the existence of three probability
distributions `X,Y,U in Delta_5` such that

```text
A = (X+2Y)/3,
B = (Y+2U)/3.
```

Here `X` is the outcome distribution when both private theta coordinates are
zero, `Y` when exactly one is zero, and `U` when neither is zero. For shared
`b!=0`, the joint distribution is constantly `B`. This construction is
positive, pointwise complete, has both required chart marginals, and is
covariant under all 72 linear transformations preserving
the overlap pattern.

## Exact compatible polytope

The original D53 normalized body is `Delta_5 x Delta_5`, of affine dimension
eight with 25 sharp vertices. The overlap-compatible body:

- still has affine dimension `8`;
- has `105` exact vertices;
- has `5` fibre-blind vertices and
  `100` non-scalar vertices;
- has maximum exact zero/nonzero geometry TV `2/3`.

Its vertex candidates are

```text
A=(e_i+2e_j)/3,   B=(e_j+2e_k)/3.
```

Of the 125 triples `(i,j,k)`, exactly 20 with `i=k!=j` are nonextreme. Each has
the exact decomposition

```text
P(i,j,i) = (2/7)P(i,i,i) + (1/7)P(i,j,j) + (4/7)P(j,j,i).
```

Every other candidate is exposed by an explicit rational linear functional,
giving 105 vertices without numerical hull inference.

## The important contraction

At a sharp D53 vertex, the zero sector chooses one geometry orbit with
certainty and the nonzero sector chooses another. Only the five fibre-blind
choices in which those orbits agree survive overlap. **All 20 non-scalar sharp
vertices fail.**

Non-scalar response is not eliminated. It becomes irreducibly unsharp: among
the new compatible vertices, 100 are non-scalar, but at least one of `A` and
`B` is a nontrivial mixture. Eighty vertices attain TV `2/3`, twenty have TV
`1/3`, and the five scalar vertices have TV zero.

## Meaning

This is a stronger conclusion than the binary gate, but not a selector.
Causal overlap forbids deterministic public-holonomy sectors from commanding
different definite geometries. Any observer-compatible state-to-geometry
response must contain a minimum amount of softness/noise. Yet the admissible
body retains full affine dimension and a large continuum of choices.

The origin of the constraint is ordinary positivity and common-marginal
consistency. It is not evidence by itself for a quantum-gravity force, a Born
rule, or observer-caused collapse. Because the joint effects are diagonal,
their square roots do provide a one-shot global nondemolition CP instrument;
this does not certify repeated sequential-local composition or an all-causet
growth functor.

## Exact audit

- 125 product-simplex vertex instruments checked;
- 105 unique exposed vertices and 20 exact decompositions;
- 4900 rational simplex pairs checked;
- criterion-equivalence failures: `0`;
- constructive-recovery failures: `0`;
- joint positivity/completeness/marginal/covariance failures: `0`.

All seven premortem checks are clean. The Haar restriction and the effect-level
scope remain explicit conditional inputs.

Reproduce with:

```text
python working/support_overlapping_observer_multioutcome_effect_gate.py
```
