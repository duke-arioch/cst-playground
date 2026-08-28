# Collective A+F+G evaluation-state gate

## Verdict

**The frozen three-top theory has a genuine collective qutrit algebra, but
growth leaves a two-parameter cosmological state simplex on it.**

The globally invariant `A+F+G` algebra is

```text
4 C + 3 M_3(C)
```

of complex dimension 31 and center dimension 7.  Thus completing the third
top reorganizes the pairwise qubit sectors into three collective qutrit
sectors; it does not merely add another copy of the `A+F` qubit.

| block | memory size | symmetry multiplicity | carrier rank |
|---|---:|---:|---:|
| M1-d1-1 | 1 | 1 | 1 |
| M1-d1-2 | 1 | 1 | 1 |
| M1-d2-1 | 1 | 2 | 2 |
| M1-d2-2 | 1 | 2 | 2 |
| M3-d1-1 | 3 | 1 | 3 |
| M3-d2-1 | 3 | 2 | 6 |
| M3-d4-1 | 3 | 4 | 12 |

Covariance alone permits the full 30-real-dimensional positive state space of
this algebra.  The six resolved parent-plus-newborn maps are unitary copies of
the 216-state child, and their normalized `Q_raw` synthesis is an exact
coisometry.  It accepts coherent inputs but does not manufacture them from the
currently certified diagonal decorated-growth preparation; the inherited
`K_t` and caps act as identity on the internal carrier.  Twirling those
diagonal payloads therefore gives the present prepared family, while the full
30-dimensional space remains kinematically admissible state data.

## Exact reachable family

The full 216-state carrier has
`14` causal point orbits, but their
restrictions to `A+F+G` collapse exactly to three states, classified only by
the equality partition of the three top qutrit labels:

| class | number of full-carrier orbits | top configurations | central weights |
|---|---:|---:|---|
| all_equal | 4 | 3 | 0, 0, 0, 0, 1/3, 2/3, 0 |
| exactly_two_equal | 8 | 18 | 0, 1/18, 1/9, 1/9, 1/18, 2/9, 4/9 |
| all_distinct | 2 | 6 | 1/6, 0, 0, 0, 1/6, 0, 2/3 |

All orbits within each class give the identical collective state to residual
`2.776e-17`.
Consequently every presently reachable invariant diagonal state has the form

```text
rho(a,b,c) = a rho_all-equal + b rho_exactly-two + c rho_all-distinct,
a,b,c >= 0,  a+b+c = 1.
```

Its affine dimension is `2`, versus 30
for the full covariant state space.  The two intrinsic coordinates may be
taken as

```text
z = Pr(A=F=G) = a,
x = average pair-alignment probability = a + b/3.
```

Their exact allowed region is the triangle

```text
0 <= z <= x <= (1+2z)/3 <= 1.
```

Equivalently, `b=3(x-z)` and `c=1-3x+2z`.  This is the symmetric
three-record state polytope that the earlier abstract overlap calculation was
probing, now derived from the legal CST carrier.

## What familiar state prescriptions do

Independent uniform top labels give

```text
(a,b,c) = (1/9, 2/3, 2/9),   (x,z)=(1/3,1/9).
```

The neutral causal twirl lies at the all-equal vertex `(1,0,0)`, hence
`(x,z)=(1,1)`.  These are exactly the two all-root Markov fixed points found
earlier—but nothing in the frozen growth law chooses between them, and the
entire two-simplex between and beyond them remains available to the diagonal
prepared family.

The coherent uniform vector is also a valid covariant state of the collective
algebra, but it lies outside the diagonal prepared plane.  Preparing it from
the present decorated-growth state would require a coherent newborn/state
prescription or the carrier-coherence transfer mechanism that the completed
commutant gate found absent.

## Consequence

The collective branch does not recover the pair-Markov selector secretly.
It gives a cleaner statement:

```text
full covariant collective states       30 parameters
currently prepared diagonal states      2 parameters (x,z)
current growth law selects               0 of those 2
```

The third top therefore promotes the old pair coordinate `x` into a genuine
two-coordinate cosmological state `(x,z)`.  `z` is irreducible triple
alignment information; it cannot be reconstructed from `x` alone.

The next non-speculative gate is composition across a fourth full top.  It
should test whether the equality-partition simplices form a consistent
exchangeable family.  If they do, finite de Finetti/moment structure will
classify the remaining boundary state.  If composition contracts the
two-simplex, it may finally select a lower-dimensional state family without
adding a reference register.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Finite group orbits and Wedderburn decomposition exhaust the problem. |
| Observable well-defined | CLEAN | `x` and `z` are permutation-invariant equality probabilities of closed top records. |
| Smuggled assumptions | FLAG | Orbit-diagonal reachability does not mean the growth law selects orbit weights. |
| Physical vs artifact | CLEAN | Equality partitions and algebra blocks are invariant under all 36 causal actions. |
| Effect size | CLEAN | Reachability has exact affine dimension two and contains perfectly distinguishable vertices. |
| Simplest alternative | FLAG | A free global evaluation state explains both coordinates without new bulk dynamics. |
| Falsifiability | CLEAN | Affine rank below two or a fourth-top consistency contraction would reverse the conclusion. |

The FLAGS stop any choice of `(x,z)` from being called derived.

Reproduction:

```text
python working/support_AFG_collective_evaluation_state_gate.py
```
