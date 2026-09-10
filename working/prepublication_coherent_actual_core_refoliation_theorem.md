# Prepublication coherent actual-core refoliation theorem

> **Subsequent covariance correction (D54).** The `M4 tensor M4` carrier below
> is not preserved projectively by the full internal `GL(2,3)` decoration
> covariance: only identity and component exchange survive. The theorem below
> remains correct relative to a supplied decoration-component frame, but its
> carrier and four-sector center are not intrinsic full-core objects. See
> `full_core_coherent_gl2_covariance_obstruction_theorem.md`.

## Question and corrected carrier

C56 proved that once the holonomy record has been published, its durable
diagonal algebra makes the canonical CP/refoliation squares commute
automatically. The remaining possibility was that a coherent archive, before
publication, might constrain the geometry response more strongly.

The established coherent phase frame on `K_(2,4)` must first be scoped
correctly. Its four-dimensional branch carrier represents one scalar
`F3` component:

```text
H1(K_(2,4);F3) = F3^3,
M4 branch memory,
27 phase-frame outcomes.
```

The programme's actual decoration group is `G=F3^2`. The direct product lift
of that established construction is therefore

```text
H1(K_(2,4);G) = F3^6,
M4 tensor M4 coherent memory,
27^2 = 729 phase-frame outcomes.
```

This tensor-square lift is the smallest construction tested here, not a
uniqueness theorem for the full coherent carrier.

## Scalar control: symmetry gives the old polarization pair

Let `E_h*=(4/27)|psi_h><psi_h|` be the 27-outcome scalar phase frame and let
`S4` permute the four causal branches. The outcomes split into five exact
orbits of sizes

```text
(1,4,4,6,12).
```

Writing `P_u=|u><u|` for the uniform line and `P_s=I-P_u` for the standard
three-dimensional representation, the five orbit sums are

```text
|O|   coefficient of P_u   coefficient of P_s
 1           4/27                   0
 4           7/27                  1/9
 4           7/27                  1/9
 6            2/9                  2/9
12            1/9                  5/9.
```

Thus the invariant operator system is exactly the Abelian algebra
`span(P_u,P_s)`. If an invariant stochastic postprocessing sends the five
phase orbits to the seven unlabeled append orbits, its two sector-conditioned
geometry distributions `A,B` are a common garbling of

```text
alpha=(4,7,7,6,3)/27,
beta =(0,3,3,6,15)/27.
```

Data processing gives the exact sharp bound

```text
TV(A,B) <= TV(alpha,beta) lambda = 4 lambda / 9,
```

and grouping the positive and negative likelihood-difference orbits attains
it. This is stronger than the post-publication `8/9` bound in C56, but still
leaves a full family of stochastic geometry kernels and does not select
`lambda`.

## Frame-relative tensor candidate: the invariant algebra is non-Abelian

Let `V=C^4=1+3` be the four-branch permutation representation. On the direct
full-core carrier, diagonal branch permutations act on `V tensor V`. The
exact `S4` character decomposition is

```text
V tensor V = 2*1 + 3*3 + 1*3' + 1*2.
```

Therefore its invariant commutant is

```text
End_S4(V tensor V) = M2 + M3 + C + C,
dim End_S4(V tensor V) = 2^2+3^2+1^2+1^2 = 15.       (1)
```

The 729 product phase outcomes form 55 diagonal-`S4` orbits, with orbit-size
histogram

```text
size 1:   1 orbit
size 4:   8 orbits
size 6:   4 orbits
size 12: 28 orbits
size 24: 14 orbits.
```

Their positive orbit sums normalize to identity and span a ten-dimensional
noncommutative operator system. Products of those effects generate all 15
dimensions in (1). Hence the scalar conclusion cannot be promoted to the
actual core: `S4` invariance alone does not make the coherent geometry read
classical.

## Strong branch-refoliation obstruction

Use the natural one-parameter product-frame family

```text
E_x(lambda)=(1-lambda)I/729 + lambda E_x*,
```

and sum it over each of the 55 phase orbits. Two incomparable geometry
decisions sharing this coherent archive have canonical positive-square-root
branch maps `K_r=sqrt(E_r)`.

At the scalar point `lambda=0`, every `E_r` is proportional to identity. For
two explicit full-core phase orbits `r,s`, however, the endpoint certificate
has

```text
||[E_r*,E_s*]||_F = 0.0040846926265796415 > 0.       (2)
```

For general `lambda`, scalar identity pieces drop out and

```text
[E_r(lambda),E_s(lambda)] = lambda^2 [E_r*,E_s*].   (3)
```

Positive operators commute if and only if their positive square roots
commute. Equations (2)--(3) therefore prove:

> The raw full-core invariant orbit instrument fails strict
> outcome-resolved branch refoliation for every `lambda>0`.

The sampled square-root defects rise from `0.00267435` at `lambda=1/4` to
`0.0661620` at `lambda=1`; they are controls on the analytic nonzero result,
not the basis of an extrapolation.

This is the contraction absent after publication. A single collective
two-birth instrument or a nontrivial quantum interchanger is not covered by
the strict independent-branch test and remains a possible escape.

## Canonical refoliating quotient

Let `P_r` be the four nonzero isotypic projectors in (1), with ranks

```text
rank P_1  = 2,
rank P_3  = 9,
rank P_3' = 3,
rank P_2  = 2.
```

The trace conditional expectation onto the center is

```text
Z(E)=sum_r Tr(P_r E)/rank(P_r) P_r.                 (4)
```

Equation (4) is positive and unital. Applied outcome by outcome, it preserves
POVM completeness. Its image is the four-dimensional Abelian center, so all
centralized effects and their positive square roots commute. The strong
branch-refoliation gate then passes for the entire `lambda` family.

The quotient is not geometry blind. At `lambda=1`, the four isotypic-sector
outcome distributions have maximum pairwise total variation

```text
197/486,
```

and the value scales as `(197/486)lambda` after adding the scalar noise. A
classical postprocessing can therefore correlate those sectors with append
orbits while preserving strict branch refoliation.

## Frame-relative interpretation

The coherent actual core supplies a sharper observer architecture:

```text
private coherent archive
    15-dimensional non-Abelian S4 commutant
    raw repeated geometry interrogation fails refoliation

refoliating public geometry interface
    four-dimensional isotypic center
    nonzero but bounded sector response

durable published record
    diagonal classical algebra
    subsequent CP refoliation automatic (C56).
```

The four-sector center is not yet a derived law. Replacing the commutant by
its center means declaring rotations among equivalent irreducible copies to
be operationally unobservable. That is a plausible **multiplicity-basis
blindness** or internal-label gauge principle, but current CST, conservation,
publication, and spectator contracts do not contain it.

Consequently the gate achieves three things and stops there:

1. it corrects the scalar/full-core mismatch;
2. it excludes the raw direct-product coherent orbit instrument under strict
   independent-branch refoliation for every positive sharpness;
3. it identifies a canonical informative refoliating quotient, without
   pretending that the quotient, its postprocessing, or its sharpness has
   been selected.

This is recorded as `C57 conditional_extension`, not as adopted fundamental
dynamics or a completed quantum sequential-growth functor. D54 subsequently
shows that the required decoration-component frame is extra structure.

## Machine certificate and premortem

`support_prepublication_coherent_actual_core_gate.py` checks all 24 branch
automorphisms, all 55 full-core phase orbits, POVM normalization and
invariance, the ten-dimensional effect span and 15-dimensional generated
algebra, the exact representation multiplicities and isotypic ranks, raw and
centralized commutators across five sharpness values, sector normalization,
and the exact rational TV value.

All seven premortem checks are clean. In particular, the direct tensor-square
lift, positive-square-root branch choice, shared-archive two-slot context, and
multiplicity-basis blindness are separately exposed as assumptions rather
than absorbed into the conclusion.
