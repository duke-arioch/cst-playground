# Causal-shadow quantum prism-lift theorem and phase classification

## Setup

Adopt the C44 intrinsic maximal-shadow chain functor over `F3`, together with
the programme's declared counting/Haar Hilbert metric.  For a finite causet
append, C44 supplies an injective map

```text
i:H1(P;F3) -> H1(P';F3).
```

Dualization gives a surjective restriction of holonomy characters

```text
r=i^*:H^1(P';F3) -> H^1(P;F3).
```

For any surjective linear map `r:X->Y`, define

```text
Q_r:l2(X)->l2(Y),
Q_r|x> = |r(x)>/sqrt(|ker r|).
```

## Theorem

Within this finite counting/Haar branch:

1. `Q_r` is a coisometry:

   ```text
   Q_r Q_r^* = I.
   ```

2. For composable surjections `X->Y->Z`,

   ```text
   Q_s Q_r = Q_(s r).
   ```

3. The two C44 disjoint-birth paths produce the same `H1` inclusion, hence
   the same dual restriction and literally the same `Q` operator.

4. `Q_r` has an outcome-complete positive realization.  Let

   ```text
   P_r=Q_r^*Q_r.
   ```

   Then `P_r` is a projector and the direct-sum-output Kraus family

   ```text
   K_yes=Q_r,
   K_no=I-P_r
   ```

   satisfies

   ```text
   K_yes^*K_yes + K_no^*K_no = I.
   ```

5. Every old-region effect, including non-diagonal effects, has the same
   final pullback along both refoliations.

Thus the C44 classical homotopy functor has a strict quantum coisometry lift
on the declared finite counting/Haar archive.

## Proof

Every fiber of a surjective finite linear map has cardinality `|ker r|`.
Distinct output fibers are disjoint, so the rows of `Q_r` are orthonormal.
This proves coisometry.

For `X --r-> Y --s-> Z`, surjectivity gives the short exact sequence

```text
0 -> ker r -> ker(s r) -> ker s -> 0,
```

and hence

```text
|ker(s r)|=|ker r| |ker s|.
```

Each basis vector follows the same deterministic label map under sequential
and direct pushforward, while the normalization factors agree by this kernel
identity.  Therefore the `Q` operators compose exactly.

C44 proves that both disjoint append orders induce the same literal map on
global `H1`.  Dual maps and normalized pushforwards are consequently equal.
The projector and instrument identities follow directly from coisometry.
Equality of the complete operators implies equality of every pulled-back
effect, not only diagonal probabilities.

## Phase classification

The theorem proves a phase-free lift exists.  Phase uniqueness needs a
separate statement.

### Translation covariance

Twist the deterministic fiber map by phases:

```text
Q_theta|x> = exp(i theta(x)) |r(x)>/sqrt(|ker r|).
```

Requiring covariance with every additive translation of `X` gives

```text
theta(x+a)=theta(x)
```

for every `x,a`.  Since translations act transitively, `theta` is constant.
Thus archive covariance removes label-dependent phases but leaves one scalar
phase per append comparison.

### Projective append cocycles

Scalar phases are invisible to an isolated channel but can create holonomy
around a coherent refoliation square.  Triple braid coherence does not by
itself remove them.  For three distinguishable births, attach a cube-root
phase to every adjacent inversion.  The two sides of the braid relation each
accumulate three swap phases and agree, while a two-birth square still has a
nontrivial phase.  Endpoint/object rephasings cancel around the square, so
they cannot remove its holonomy.

Therefore:

```text
chain homotopy + translation covariance + triple coherence
does not imply a strictly phase-free quantum lift.
```

### Why the current branch is phase free

The programme's existing cross-context `Q` theorem uses the normalized
positive counting-cone evaluation.  Its matrix entries are real and
nonnegative, and comparison across every binary decomposition fixes the
remaining scalar phase to zero.  Hence the projective cocycle is absent in
the adopted branch.

This is a conditional selection result:

```text
positive counting-cone Q  =>  strict phase-free prism lift.
```

It is not a theorem that bare causal-set order and chain homotopy alone forbid
all projective phases.

## Finite certificate

The machine gate exhausts the same 3,645 disjoint append squares and 4,510
intrinsic shadow complexes as C44.  Final cycle ranks reach four, giving
81-dimensional holonomy Hilbert spaces.  Every coordinate inclusion, dual
restriction, `Q` composition, coisometry, completed instrument and
non-diagonal Fourier-effect comparison passes.

The phase control exhausts all `3^9=19,683` cube-root phase functions on the
minimal `F3^2 -> F3` restriction.  Exactly three are translation covariant,
and all three are constant.  A separate three-birth control exhibits the
nontrivial scalar square cocycle while satisfying the braid.

See `support_causal_shadow_quantum_prism_lift_gate_result.md`.

## Scope and consequence

Derived inside the declared branch:

- strict refoliation-independent `Q` transport;
- coherent uniform extension by `Q^*`;
- outcome-complete positivity;
- equality of all descended effects;
- absence of an additional phase in the positive cross-context convention.

Still conditional or open:

- selection of the counting/Haar metric and positive coherent extension by
  bare CST;
- whether a physical superposition of refoliations can observe a projective
  append cocycle outside that branch;
- comparison amplitudes between inequivalent final causets;
- publication, cosmological-state and continuum selection.

The remaining issue is selection rather than existence: the programme has a
complete finite classical-and-quantum transport on the intrinsic shadow/Haar
branch, but bare CST has not yet been shown to choose that branch.
