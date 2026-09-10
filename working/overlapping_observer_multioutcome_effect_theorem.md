# Overlapping-observer multioutcome effect theorem

## Setup and status

The completed diamond has five child-geometry orbits under its parent
automorphisms, with sizes

```text
w = (1,1,1,1,2).
```

In D53, a normalized public-record-readable effect family has coefficients
`a_i` in the zero holonomy sector and `b_i` in the nonzero sector, satisfying

```text
sum_i w_i a_i = sum_i w_i b_i = 1.
```

Use orbit-total probabilities

```text
A_i = w_i a_i,       B_i = w_i b_i.
```

Then `A,B` are probability distributions in `Delta_5`, and the original D53
body is `Delta_5 x Delta_5`.

Now place this five-outcome geometry question on the two overlapping theta
records

```text
(a,b),       (b,c)
```

inside the already-derived `K_(2,4)` public record `(a,b,c) in F3^3`.  We ask
whether both local effect families are normalized-Haar conditional marginals
of one positive complete effect family on the glued record.

This Haar restriction is explicit conditional state/evaluation data.  The
result is therefore C55, not a state-independent consequence of bare CST.

## Theorem 1: constructive normal form

A compatible joint five-outcome family exists if and only if there are three
probability distributions

```text
X,Y,U in Delta_5
```

such that

```text
A = (X+2Y)/3,
B = (Y+2U)/3.                         (1)
```

Here:

- `X` is the outcome distribution when the two private theta coordinates are
  both zero;
- `Y` is the distribution when exactly one private coordinate is zero;
- `U` is the distribution when neither is zero.

For shared coordinate `b!=0`, use the constant distribution `B`.  At `b=0`,
the joint distribution has the symmetric array

```text
      c=0 c=1 c=2
a=0    X   Y   Y
a=1    Y   U   U
a=2    Y   U   U.
```

Its row and column Haar averages are exactly the local zero/nonzero
distributions `A,B`.  Conversely, averaging any positive joint family over
the finite overlap stabilizer and outer-chart exchange produces this form
without changing either marginal.

Because every cell is a probability distribution, the corresponding diagonal
effects are positive and sum pointwise to identity.  Their positive square
roots therefore give a one-shot nondemolition CP instrument on the glued
record.

## Theorem 2: exact compatibility criterion

Solving (1) for `X,U` gives

```text
X = 3A-2Y,
U = (3B-Y)/2.
```

Thus a middle distribution `Y` must obey

```text
0 <= Y_i <= min(3A_i/2, 3B_i),
sum_i Y_i = 1.
```

Such a distribution exists exactly when

```text
sum_i min(3A_i/2,3B_i) >= 1.          (2)
```

Since

```text
sum_i min(A_i,2B_i)
    = 1 - sum_i max(A_i-2B_i,0),
```

(2) is equivalent to

```text
delta(A,B) := sum_i (A_i-2B_i)_+ <= 1/3.    (3)
```

This supplies both an exact decision criterion and a constructive lift: choose
any `Y` below the component capacities with total mass one, then recover
`X,U` from (1).

## Theorem 3: equivalence to every binary C54 coarse-graining

For a subset `S` of the five geometry outcomes, write

```text
A(S)=sum_(i in S) A_i,       B(S)=sum_(i in S) B_i.
```

The maximum of `A(S)-2B(S)` over all subsets is

```text
sum_i (A_i-2B_i)_+.
```

Therefore (3) holds exactly when

```text
A(S)-2B(S) <= 1/3
```

for every `S`.  Applying the same inequality to the complement gives

```text
-A(S)+2B(S) <= 4/3.
```

These are precisely the two nontrivial faces of the C54 binary hexagon.
Consequently:

> The full five-outcome family globalizes if and only if every binary
> coarse-graining of its outcomes passes C54.

There is no hidden higher-outcome obstruction beyond the complete family of
binary subset tests.

## Theorem 4: exact polytope and its vertices

Equation (1) identifies the compatible body as the linear image of

```text
Delta_5 x Delta_5 x Delta_5.
```

It is therefore the convex hull of the 125 points

```text
P(i,j,k):
A=(e_i+2e_j)/3,
B=(e_j+2e_k)/3.
```

Exactly the 20 points with `i=k!=j` are nonextreme.  They have the explicit
decomposition

```text
P(i,j,i)
  = (2/7) P(i,i,i)
  + (1/7) P(i,j,j)
  + (4/7) P(j,j,i).                   (4)
```

Every other candidate is exposed by a rational linear functional.  The
construction separates into four exhaustive cases:

1. `i=j=k`: maximize `p_i=q_i=1`;
2. `i=j!=k`: maximize `p_i=1,q_k=1`;
3. `j=k!=i`: maximize `p_i=1,q_k=3`;
4. `i,j,k` distinct: take
   `p_i=q_k=1`, `p_j=q_j=3/4`, with other components zero.

For a functional `p dot A + q dot B`, its pullback to `(X,Y,U)` has independent
coefficients proportional to `p`, `2p+q`, and `q`.  The choices above uniquely
maximize those three terms at `i,j,k`.  The excluded pattern `i=k!=j` cannot
be exposed: `p_i>p_j` and `q_i>q_j` would force
`(2p+q)_i>(2p+q)_j`, contradicting the requirement that `j` maximize the
middle term.

Hence the compatible body has:

```text
affine dimension       8,
exact vertices       105,
fibre-blind vertices   5,
non-scalar vertices  100.
```

Its dimension is the same as the original D53 product of simplices.  Overlap
changes the body's shape and its extreme laws, not its affine dimension.

## Corollary 1: all sharp non-scalar D53 extremes are forbidden

The 25 original D53 vertices have

```text
A=e_i,       B=e_k.
```

When `i=k`, the effect is fibre blind and satisfies (3).  When `i!=k`,
`delta(A,B)=1`, violating the bound by a factor of three.  Therefore exactly
five D53 vertices survive, all fibre blind:

```text
compatible sharp non-scalar D53 vertices = 0/20.
```

This does not say that non-scalar backreaction is impossible.  It says that a
non-scalar overlap-compatible response cannot deterministically send the two
holonomy sectors to different definite geometries.

## Corollary 2: surviving response is intrinsically unsharp

Of the 105 new vertices, 100 are non-scalar.  At every such vertex at least one
of `A,B` is a nontrivial mixture.  Thus compatible state-to-geometry response
survives only with irreducible softness at one or both record sectors.

The exact geometry-distribution total variation obeys

```text
TV(A,B) <= 2/3,
```

and the bound is attained.  Among the vertices:

```text
TV=0:     5,
TV=1/3:  20,
TV=2/3:  80.
```

So the effect need not be perturbatively small.  Overlap limits certainty,
not the response to an infinitesimal regime.

## Meaning for the programme

This is a genuine narrowing result:

```text
D53: many sharp non-scalar observer-readable laws are locally admissible;
C54: one binary overlap removes the contradictory sharp corners;
C55: full completeness removes every sharp non-scalar D53 extreme.
```

The surviving rule is structural: overlapping internal observers cannot assign
different definite geometries to the same shared causal information.  Any
consistent holonomy-sensitive geometry response must be unsharp.

But this is not a law selector.  The compatible body is still
eight-dimensional and has 100 non-scalar vertices.  Nor is the softness a
specifically quantum-gravitational effect: its immediate mathematical origin
is positive marginal compatibility, the same obstruction appearing in a
classical transportation problem.  Quantum content enters elsewhere—in the
coherent archive, the CP implementation, and possible pre-publication
cross-geometry comparison.

This theorem certifies one joint completed-region instrument.  It does not
establish sequential composition of independently applied local instruments,
an arbitrary-cover sheaf of instruments, an all-causet growth functor, a
publication trigger, or a unique state/law pair.

## Subsequent CP/refoliation result

C56 performs the dynamical composition test on the actual `K_(2,4)` carrier.
That correction produces seven append orbits rather than the five transported
D53 outcomes. Durable diagonal instruments commute on every local two-birth
square and add no effect selection; a same-effect record-disturbing completion
fails. See `actual_carrier_observer_cp_refoliation_theorem.md`.

## Machine certificate

`support_overlapping_observer_multioutcome_effect_gate.py` verifies exactly:

- the 125 distinct product-simplex images;
- affine dimension eight;
- explicit decompositions of all 20 nonvertices;
- explicit exposing functionals for all 105 vertices;
- positive, complete, exact-marginal joint instruments for all 125 candidate
  images;
- covariance under all 72 overlap-stabilizing chart transformations;
- equivalence of (2), (3), constructive recovery, and all binary subset gates
  on 4,900 exact rational simplex pairs;
- exclusion of all 20 sharp non-scalar D53 vertices;
- the exact vertex TV distribution and maximum `2/3`.
