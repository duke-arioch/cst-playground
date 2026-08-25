# Triple-cover associativity of append-only causal memory

## Verdict

The triple-cover gate passes on both symmetric and heterogeneous causal
overlaps:

\[
\boxed{
\ker\!\left(
\bigoplus_i C_1(S_i,A_i)
\xrightarrow{\ \sum\partial_i\ }
C_0(A)
\right)
\cong H_1\!\left(\bigcup_iS_i;\mathbb F_3\right).
}
\]

In words: each append retains its event-indexed edge chain together with its
public boundary on the current causal cut.  A completed collection is physical
cycle memory exactly when those boundaries sum to zero.

For every closed record tested:

- all six birth orders agree;
- both binary parenthesizations agree;
- every intermediate merge carries the correct public boundary;
- the final boundary vanishes; and
- the resulting edge records exhaust final (H_1) exactly.

The test also finds a necessary correction.  **Independent pairwise cut
registers overcount memory whenever there is a disconnected triple overlap.**
The triple-overlap Čech relation removes precisely the excess.

## Four triple covers

Three incomparable maximal events were appended above subsets of a common
minimal antichain.  Every one-birth support is a star tree and therefore has no
local (H_1).

| cover | local open-cut ranks | closed-ledger rank | final (H_1) rank | records | tested merge paths |
|---|---:|---:|---:|---:|---:|
| common 2-component cut | (1+1+1) | 2 | 2 | 9 | 108 |
| common 3-component cut | (2+2+2) | 4 | 4 | 81 | 972 |
| heterogeneous nested intersections | (2+3+2) | 4 | 4 | 81 | 972 |
| heterogeneous cyclic intersections | (2+2+2) | 3 | 3 | 27 | 324 |

Every row has zero order, associativity, incidence, and final-closure
residuals.

The heterogeneous cases matter.  The result is not confined to three copies
of the same star or to a shared cut chart.  Their pairwise intersections have
different component patterns, yet the same boundary-kernel construction gives
the complete final cycle space.

## The correct merge object

An atomic event record is

\[
R_i=(E_i,z_i,k_i),
\qquad
k_i=\partial z_i|_A,
\]

where (E_i) names the event support, (z_i) is its retained relative edge
chain, and (k_i) is its public cut incidence.  For event-disjoint records,

\[
R_i\boxplus R_j
=
(E_i\sqcup E_j,\ z_i+z_j,\ k_i+k_j).
\]

This merge is strictly associative and commutative up to the canonical
permutation of event-indexed edge factors.  It does not require selecting a
cycle complement, a preferred top, or a spanning tree in the cover nerve.

A record is closed precisely when

\[
\sum_i k_i=0.
\]

Only then is its retained chain an absolute cycle.  Thus (H_1) is a derived
closed sector of the append log, not the datatype that should be stored at
every intermediate stage.

## Why pairwise cut registers overcount

For three supports, orient the pair records cyclically:

\[
z_{01}(k),\qquad z_{12}(k),\qquad z_{20}(k).
\]

On a common triple cut they satisfy

\[
z_{01}(k)+z_{12}(k)+z_{20}(k)=0.
\]

This is not a dynamical conservation law.  It is the Čech boundary identity:
the same triple-overlap datum has been written once on each pairwise overlap.

The exact audits were:

| cover | raw pairwise rank | triple-relation rank | quotient rank | final (H_1) |
|---|---:|---:|---:|---:|
| common 2-component cut | 3 | 1 | 2 | 2 |
| common 3-component cut | 6 | 2 | 4 | 4 |
| heterogeneous nested | 5 | 1 | 4 | 4 |
| heterogeneous cyclic | 3 | 0 | 3 | 3 |

In every case, the kernel of the pairwise-cycle map equals exactly the image
of the triple-overlap relation.  The cyclic heterogeneous cover has a
connected triple intersection, so no reduced-(H_0) relation exists and its
three pairwise directions are genuinely independent.

This means the fundamental memory cannot be a bag of pairwise cut charges.
It must either:

1. retain event-indexed chains and their boundary, as in this gate; or
2. quotient pairwise registers by all higher-overlap Čech relations.

The first is simpler and more naturally append-like.

## What “cosheaf-like” now means

The phrase must be used carefully.  (H_1) by itself is not a cosheaf:
disconnected overlaps contribute connecting data, and triple overlaps impose
relations among those data.

The cellular **chain complex** is the cosheaf-like object.  Edge records extend
by zero into unions, boundary commutes with those extensions, and merge is
chain addition.  Homology is obtained only after gluing and taking the closed
sector.

This is the cleanest formulation reached so far:

```text
fundamental durable memory:  event-indexed relative chains + public boundary
merge law:                   direct sum / addition
higher coherence:            Čech relations on multiple overlaps
conserved completed memory:  homology of the closed merged chain
quantum boundary read:       an additional map on that completed sector
```

It also strengthens the log analogy.  An entry may carry unresolved foreign
dependencies while it is open.  Merging compatible entries resolves those
dependencies without rewriting history.  A closed transaction is the kernel
condition, not the primitive record type.

## Covariance census

All causal automorphisms preserving each cover were exhausted:

| cover | automorphisms | residual |
|---|---:|---:|
| common 2-component | 12 | 0 |
| common 3-component | 36 | 0 |
| heterogeneous nested | 4 | 0 |
| heterogeneous cyclic | 6 | 0 |

The heterogeneous covers deliberately have little symmetry.  Their success is
therefore not an artifact of a highly automorphic example.

## What this establishes—and what it does not

Established on the tested covers:

- a basis-free chain-level append and merge law;
- exact identification of closed records with final cycle memory;
- strict three-event associativity and order independence;
- the necessity and exact size of higher-overlap relations; and
- compatibility with changing, nonuniform precursor supports.

Not established:

- a theorem for every causal-set cover;
- compatibility of a fixed quantum comparison with the Čech quotient;
- selection of the Hesse frame;
- scalar sequential-growth probabilities or Bell causality; or
- continuum gravitational physics.

The order result is kinematic.  It says the durable memory functor is coherent;
it does not determine how frequently the three births occur.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Exact kernels of boundary and Čech maps decide the gate. |
| observable well-defined | CLEAN | Event-indexed chains and public incidence precede all cycle coordinates. |
| smuggled assumption | CLEAN | No top, pair, or spanning tree is selected as a reference. |
| algorithm artifact | CLEAN | Every closed record, order, parenthesization, and causal automorphism is exhausted. |
| effect size | CLEAN | Closed-ledger and final-(H_1) spaces agree exactly. |
| simplest alternative | CLEAN | Chain addition and the Čech boundary identity fully explain the result. |
| falsifiability | CLEAN | A cover with unequal closed-ledger and final-(H_1) spaces would reject the construction. |

## Next gate

The memory architecture itself has passed its first higher-coherence test.  The
next uncertainty belongs to the quantum read:

> Can a terminal Hesse comparison descend through the triple-cover Čech
> quotient without choosing a preferred top, pair, or spanning tree?

The common three-component cut is the minimal case.  It has six apparent
pairwise (mathbb F_3) directions, a two-dimensional relation sector, and a
four-dimensional physical cycle quotient.  The gate should test whether a
nontrivial Hesse-shaped read can be defined on that quotient and transform
naturally under the full (S_3) top symmetry.

Failure would not damage the append-only memory law.  It would say that the
Hesse frame requires an observer-chosen marking or that a different boundary
comparison algebra is needed.

## Reproduction

```powershell
python working/append_only_triple_cover_gate.py
```

The complete certificate is `working/append_only_triple_cover_gate.json`.
