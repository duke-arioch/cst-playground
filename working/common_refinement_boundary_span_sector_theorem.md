# Common-refinement boundary-span sector theorem

## Setup

Fix two finite causal-set boundaries `P` and `P'`.  A finite common-future
cospan consists of injective stem embeddings

```text
P -> R <- P'.
```

Inside `R`, define the boundary span

```text
D_R = im(P) union im(P').
```

The union of two downsets is a downset, so `D_R` is itself a causet stem and
both endpoint maps factor through it.

## Theorem 1: classification of common-refinement sectors

Two finite cospans over the fixed endpoints admit a common injective stem
refinement if and only if their boundary spans are isomorphic by an
isomorphism commuting with both endpoint maps.

Necessity is immediate.  Any common refinement is injective and
order-reflecting, so it preserves every equality and order relation among
the two endpoint images.  It therefore identifies the two induced boundary
spans over `P` and `P'`.

For sufficiency, identify the two boundary spans with one causet `D`.  Take
disjoint copies of the two apices outside `D` and form their free union over
`D`.  There are no cross-branch relations.  Since `D` is a downset in both
apices, no element outside either branch can lie below an element of the
other branch or of `D`.  The union relation is therefore a strict partial
order and each original apex remains a downset.  This free amalgam is the
required common stem refinement.

Thus the exact finite common-refinement sectors are the endpoint-compatible
isomorphism classes of boundary spans.

## Theorem 2: cohomological factorization

In the positive counting/Haar branch, let

```text
L_D = im[H^1(D;F3) -> H^1(P;F3) plus H^1(P';F3)].
```

This is a subdirect linear relation: both coordinate projections are
surjective.  C47 future invariance gives

```text
K_R(P,P') = K_D(P,P').
```

In fixed endpoint character bases,

```text
support(K_D)=L_D,
```

and every supported entry has the same positive Haar value

```text
3^((p+q)/2-dim L_D).
```

Consequently

```text
K_D=K_D'  iff  L_D=L_D'
```

in fixed endpoint charts.  Endpoint basis changes act covariantly on both
the relation and the operator.  The rank depends only on

```text
c=p+q-dim L_D,
rank K_D=3^c,
```

but the full relation, not merely `c`, determines the operator.  For two
one-cycle endpoints the two nonzero slopes in `F3` already give distinct
rank-three permutation operators.

Equivalently, a subdirect relation has the Goursat data

```text
N_P subset H^1(P),
N_P' subset H^1(P'),
H^1(P)/N_P ~= H^1(P')/N_P',
```

with common quotient dimension `c`.  The positive-Haar operator coherently
matches that quotient and Haar-averages the private kernels.

## Theorem 3: the quantum comparison is intentionally lossy

The map

```text
boundary-span sector D -> cohomological relation L_D -> K_D
```

need not be injective at its first arrow.  Take two fixed singleton
endpoints.  A one-event span may identify their images, while a two-event
span may keep them distinct.  Both have trivial `H^1` and hence the same
`1 x 1` comparison operator `K=(1)`.  Nevertheless they cannot have a common
injective refinement: such a refinement would have to preserve both equality
and inequality of the endpoint images.

Therefore `K` is a complete invariant of the cohomological comparison
relation, but not of the full causal common-refinement sector.  Cycle-blind
classical overlap data belongs to the boundary span and is genuinely absent
from `K`.

## Finite certificates

The causet census through five final events checks 17,406 refinement legs
over 8,852 nonisomorphic incomparable endpoint spans.  It contains 12,583
compatible apex pairs, including 1,111 genuinely incomparable pairs.  The
full operator and the shared-cycle dimension are unchanged in every case.

The independent linear census exhausts all 107 subdirect `F3` relations with
at most two trits per endpoint:

```text
(p,q)=(1,1): 3 relations,
(p,q)=(1,2) or (2,1): 9 relations,
(p,q)=(2,2): 81 relations.
```

Operator support recovers every relation with zero collisions, and every
relation obeys the rank law.  A named free amalgam of two genuinely distinct
apex branches preserves the rank-three operator to numerical residual
`4.0e-15`.  All thirteen registered tests pass.

## Consequence for the programme

The unresolved law/state freedom is now more sharply located.  It is not an
arbitrary normalization, phase, or later-cap choice within one causal
sector.  Once a boundary span is fixed, its positive-Haar comparison is
rigid and future independent.  The remaining choice is a law or state that
selects or sums inequivalent boundary spans.

This theorem does not provide that measure, select the positive-Haar branch,
construct the all-causet cosmological state, or derive continuum physics.

Machine certificate:

- `support_common_refinement_comparison_sector_gate.py`
- `support_common_refinement_comparison_sector_gate.json`
- `support_common_refinement_comparison_sector_gate_result.md`
