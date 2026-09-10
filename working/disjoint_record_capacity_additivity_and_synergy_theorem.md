# Disjoint-record capacity additivity and common-future synergy theorem

## Setup

Let two spacelike regions publish durable records with finite commutative
algebras `A` and `B`. Their local publication instruments act on separate
record coordinates and are required to be complete, mutually commuting, and
spectator fixing. A later event `g` lies in their common future and may use
both available records in choosing an intrinsic append relation.

Three propositions must be kept separate:

1. the regional instruments commute and satisfy Bell/spectator locality;
2. the supported joint record carrier is the full Cartesian product;
3. the common-future geometry response is additive across the regions.

## D68A: locality does not force carrier factorization

The D67 seven-atom algebra has sharp classical coarse-grainings with three
and five outcomes. On their full product the joint algebra has fifteen atoms.
The corresponding projectors are complete, commute, and leave the other
coordinate fixed.

But the five-point carrier

```text
(0,0),(1,1),(2,2),(0,3),(1,4)                       (1)
```

retains all three first-region outcomes and all five second-region outcomes.
The same coordinate projectors remain complete, commuting, and spectator
fixing on (1), while their joint supported algebra has only five atoms.
Therefore local instrument compatibility does not imply Cartesian support.

In Hartley units the factorization defect is exactly

```text
log2(3)+log2(5)-log2(5)=log2(3).                    (2)
```

This does not say that every causally disjoint archive fails to factorize. It
says factorization needs an independent carrier/archive theorem and cannot be
deduced from Bell locality alone.

## D68B: locality does not force additive geometry drift

Let `x,y in {0,1}` indicate whether the two regional records are available to
`g`, and define

```text
q_xy = 1/2 + (x+y)/12 + gamma x y.                  (3)
```

Every one-region restriction of (3) is independent of `gamma`. Positivity is
equivalent to

```text
-2/3 <= gamma <= 1/3.                               (4)
```

For every value in (4), the regional publication instruments commute, both
birth orders reach the same causal endpoint, (3) is invariant under exchanging
the regions, and retaining the occurrence and geometry records gives an
isometric completion. The mixed second difference is

```text
q_11-q_10-q_01+q_00 = gamma.                        (5)
```

Hence the additive law is precisely the special point `gamma=0`; a continuum
of nonadditive common-future interactions satisfies the existing contracts.
Two causal signals interacting where their futures meet is not a Bell
violation.

## C68A: conditional Hartley uniqueness

Suppose a state-independent capacity of finite commutative algebras depends
only on the isomorphism class `C^n`, so write it `v(n)`. Add the axioms

```text
v(1)=0,
v(2)=1,
v is monotone,
v(mn)=v(m)+v(n) for full tensor-product carriers.   (6)
```

Then

```text
v(n)=log2(n)                                        (7)
```

for every positive integer `n`.

To prove (7), choose `r` so that

```text
2^r <= n^s < 2^(r+1).
```

Monotonicity and complete additivity give

```text
r/s <= v(n) < (r+1)/s.
```

As `s` grows, both bounds converge to `log2(n)`. This proves uniqueness
without a continuity assumption.

Minimum binary-generator count fails (6):

```text
R(3)+R(5)=2+3=5, while R(15)=4.                     (8)
```

Thus full-product extensivity selects accessible Hartley capacity from the
D67 family. It remains a conditional selection because the factorization and
extensivity premises in (6) are new.

## C68B: capacity selection is not response selection

Even after choosing (7), the geometry law may contain the common-future
interaction (5). To obtain strictly additive Hartley drift one must separately
postulate

```text
gamma=0.                                            (9)
```

Equation (9) is a no-synergy or extensivity condition on the dynamics, not an
algebraic consequence of (6), causal commutation, or spectator locality.

## Consequence for the induction programme

The proposed active interface now has three priced layers:

```text
which records are jointly realizable     -> carrier/archive support;
how accessible context is valued         -> capacity functional v;
how simultaneous contexts affect growth -> response functional, including gamma.
```

The current programme derives the need to distinguish these layers and gives
exact counterexamples to their identification. Conditional on full product
support and (6), it selects Hartley capacity. It does not derive either those
premises or the no-synergy condition (9).

The executable certificate is
`support_disjoint_record_capacity_additivity_gate.py`; all seventeen
registered tests pass.
