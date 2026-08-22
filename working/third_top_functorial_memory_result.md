# Third legal top: functorial-memory result

## Outcome

Appending a third maximal top above the same three middle events takes the
Hasse graph from `K_(3,3)` to `K_(4,3)` and raises

```text
dim H1(Z3): 4 -> 6.
```

Within equivariant diagonal-character memory, the smallest carrier that can
inherit the two-top `M9` phase-frame POVM is

```text
M27 = M3 tensor M3 tensor M3.
```

This is an exact classification through dimension 27, not a comparison of a
few proposed ansatze.

## Affine-cocycle classification

The causal automorphism group is

```text
S3(middle events) x S3(maximal tops).
```

Its affine lifts on the six-dimensional character space `Z3^6` were obtained
by solving the generator relations as linear cocycle equations. The cocycle
system has 24 variables, rank 18, and nullity six, giving exactly

```text
3^6 = 729 affine lifts.
```

As a positive control, the same construction at two tops has nullity four and
reproduces the previous `3^4 = 81` lifts.

The 729 three-top actions have only two orbit-size spectra:

```text
243 lifts: 3x1, 6x3, 2x6, 1x12, 20x18, 9x36
486 lifts: 3x3, 3x6, 6x9, 16x18, 10x36
```

Every complete-orbit union of dimension at most 27 was enumerated.

## The ancestral-translate lemma

Let the after-growth characters be `(a_i,b_i)`, where `a_i in Z3^4` is the
old two-top character and `b_i in Z3^2` is the newborn coordinate. After
marginalizing the newborn holonomy, an endpoint effect is

```text
F_u = (1/81) sum_b |v_(u,b)><v_(u,b)|,
```

where `v_(u,b)` is the phase vector on the fiber with newborn character `b`.
Exact inheritance requires an isometry `J` satisfying

```text
J* F_u J = (1/81) |w_u><w_u|
```

for all 81 old holonomies, with `w_u` the ancestral `M9` phase vector. Since
the right side has rank one, every nonzero `J* v_(u,b)` must be collinear with
`w_u`:

```text
J* v_(u,b) = z_b(u) w_u.
```

Each component of this equation is a Fourier polynomial on `Z3^4`. Fourier
uniqueness then says that every nonzero Fourier coefficient of `z_b` shifts
all nine ancestral characters into the same newborn fiber. Therefore:

> Any carrier admitting the exact ancestral marginal must contain a complete
> translate of the old nine-character carrier inside one newborn-character
> fiber.

This is stronger than the earlier operator-norm condition that a fiber merely
have size at least nine.

## Exact census

The weaker size/norm gate first produces candidates at `M18`. Indeed, every
affine lift has one such full-rank carrier. All 729 are equivalent to a direct
sum of three six-character axes, with fiber maxima `(12,12,12)`.

That apparent compression is false. Its 12-state fiber contains no translate
of the ancestral product `M9`. Independently, the rank-one marginal forces the
image into that fiber, where the stabilizer representation has maximum
equivariant intertwiner rank eight rather than nine. The missing multiplicity
is one copy of the trivial-even irrep of `S3 x S2`.

The exhaustive translate census gives:

```text
dimensions 9 through 17 : no fiber of the required size
dimensions 18 through 26: many size-eligible carriers, zero ancestral translates
dimension 27            : 729 ancestral-translate carriers
```

Thus every carrier below 27 fails a necessary and exact condition for POVM
inheritance. At dimension 27 the translate and rank-nine stabilizer gates both
pass.

## Product control

For `T` the three-character theta triangle, take

```text
C3 = T x T x T,
H3 = C^3 tensor C^3 tensor C^3.
```

Embedding the old memory by appending a uniform newborn qutrit gives

```text
J2 = I9 tensor |+>.
```

The machine audit finds

```text
affine rank                         = 6
newborn-fiber sizes                 = (9,9,9)
embedding isometry residual         = 2.22e-16
old-M9 marginal residual            = 1.06e-17
top-swap history isometry residual  = 2.22e-16
```

Because both endpoint families are affine in `lambda`, the endpoint marginal
identity holds for every `lambda`, not just sampled values.

## Interpretation

The first step `M3 -> M9` could have been an isolated coincidence. The third
top shows that it is not: exact retention of ancestral observables again
selects the full tensor-product-sized memory over all smaller symmetry-allowed
compressions.

The emerging CST kinematics is

```text
one independent top  -> one qutrit memory factor
legal top birth      -> append |+>
causal relabeling    -> permute the factors
ancestral read       -> marginalize newborn holonomies.
```

This is a concrete finite-dimensional functor from this family of CST stems to
Hilbert spaces and rectangular isometries. It is precisely the kind of
dimension-changing compatible system that lies outside a fixed-support S&S
description.

## Subsequent induction and next geometry

The follow-up proof combines the ancestral-translate lemma, the three-point
theta orbit, and top-permutation naturality to establish

```text
minimal dim H_t = 3^t
```

for every parallel-top stem in the stated class. See
`functorial_memory_induction_result.md`.

Further parallel tops therefore add no new mechanism. The next physical model
should change the causal connectivity: append a maximal event above only two
of the three middle events. The partial and full tops can be born in either
order, producing a mixed-growth commuting diamond whose maps must couple
memory sectors rather than append a free factor. This is the next plausible
selector for an entangling interaction and the still-free `lambda`.

Reproduce with:

```text
python working/third_top_functorial_memory.py
python working/third_top_m18_inheritance.py
```
