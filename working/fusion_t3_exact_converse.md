# Exact finite-web categorical PBC converse

## Theorem

On the S3-quotiented 4,075-component Fibonacci sphere web, assume:

1. the scalar event law is nowhere zero;
2. **support-complete PBC** holds: all canonical parallel-edge equalities and
   every support-allowed configuration/closure rectangle are imposed;
3. the full-edge-density `1 -> 3` rank-one pullback equations hold with
   nonzero consistency rates.

Then the event law has the categorical read-local normal form.  Equivalently,
its multiplicative incidence holonomy is trivial.

This is an exact complex-multiplicative result.  It is stronger than the
previous tangent-rank statement and excludes isolated root-of-unity phases.

## Proof

### 1. Integral cycle coordinates

The canonical incidence graph has 638 vertices and 4,075 edges and is
connected.  Choose a spanning tree with 637 edges.  Restriction of an integral
cycle to the remaining 3,438 chord edges is an isomorphism

```text
Z_1(Gamma;Z) ~= Z^3438.
```

The 5,543 canonical parallel and rectangle rows are genuine integral cycles.
Sparse elimination using only pivots `+1` or `-1` gives

```text
local rows:       3437 unit pivots, 0 residual rows
local + hexagon:  3438 unit pivots, 0 residual rows.
```

Because every elimination step is unimodular, this is an integral certificate,
not a rational-rank measurement.  Therefore

```text
Z_1 / B_local ~= Z,
```

with no finite Smith torsion, and the canonical closure hexagon

```text
(000000, 010101, 110111)
```

is a primitive generator.  A primitive dual cochain exists with hexagon
evaluation one; the implementation finds one supported on 813 edges with
coefficients only `-1,0,1`.

### 2. Multiplicative parameterization

The supported-PBC classification theorem now gives every nowhere-zero law,
modulo local factors, one holonomy parameter.  For the multiplier entering the
adjoint pullback,

```text
b_e = g_C f_r zeta^x_e,
```

where `C` is the parent configuration, `r` the canonical read closure, `x` the
primitive dual cochain, and `zeta` is in `C^x`.  Complex conjugation merely
replaces the original holonomy by its conjugate and does not change the final
conclusion.

### 3. Exact full-density closure sums

The seven canonical closures and their full-density pullback coefficients
reduce to three sums after the quantum-dimension factors are absorbed into the
nonzero closure potentials:

```text
A = y0 + phi^2 y1,
B = y2 + y3 + phi y4,
C = 3 y5 + phi^-1 y6.
```

Across all 631 configurations, both the base and after-spectator contexts have
the same nine exact E/F pattern pairs:

```text
(A,A) (A,B) (A,C)
(B,A) (B,B) (B,zeta^-1 C)
(C,A) (C,zeta B) (C,C).
```

This reduction is exact: each Barrett--Westbury coefficient is a monomial in
`phi`, and the script verifies every raw component before aggregation.

### 4. Nonlinear decision

Let `k` be the ratio of the nonzero E and F consistency rates in either
context.  The same nonzero configuration factor multiplies both sides, so
each pattern obeys

```text
left = k right.
```

Nonzero rates imply that `A`, `B`, and `C` are nonzero.  The patterns give,
successively,

```text
A = k A                 => k = 1,
A = k B and A = k C     => A = B = C,
B = k zeta^-1 C         => zeta = 1.
```

Thus every admissible multiplicative holonomy is trivial.  There are no
isolated exceptional phases.  This completes the proof.

## Scope: what is and is not closed

The theorem's support-completeness hypothesis is essential with the present
web.  A direct tangent-space audit gives

| constraints | rank |
|---|---:|
| sampled physical PBC + canonical parallel covariance | 3014 |
| plus full-density kernel equations | 3721 |
| plus every support-allowed rectangle | 4069 |

Consequently the currently sampled edge-disjoint spectator squares do **not**
derive support completeness, even after kernel consistency is added.  The
exact algebraic/holonomy gap is closed; the remaining geometric problem is to
construct a legal shelling/spectator web that realizes enough of the missing
rectangles, or to adopt support-complete PBC as the finite-web hypothesis.

`fusion_t3_geometric_completion.md` supplies the precise resolution.  Legal
relative-coning shells realize the missing transport provided locality is
extended from strict edge-disjointness to closure-preserving conditional
independence across a shared fixed read boundary.  Under that explicitly
named axiom, support completeness follows geometrically; under strict
edge-disjoint PBC, the 348-direction deficit remains.

## Reproduction

Run:

```text
python working/fusion_t3_exact_converse.py
```

The script imports `working/fusion_t3_incidence.py`, independently constructs
the spanning tree and integral cycle coordinates, performs the unit-pivot
certificate, extracts the primitive dual, verifies the exact nine-pattern
reduction, and runs the physical-premise scope diagnostic.
