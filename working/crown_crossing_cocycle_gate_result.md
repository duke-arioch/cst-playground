# Crown orientation supports braid memory but does not select the faithful class

## Verdict

This gate is worth the effort because it unifies two parts of the model that previously looked independent.

The six-frame crown groupoid supports a path-sensitive signed crossing ledger. After quotienting auxiliary open-chart choices, there are exactly three classes:

\[
k=0,+1,-1\pmod 3.
\]

For a closed two-exchange history they give

\[
z(\text{canceling})=0,\qquad
z(\text{positive braid})=k,\qquad
z(\text{negative braid})=-k.
\]

These three crossing classes coincide canonically, at the quotient-class level, with the three previously classified seam transports. Thus seam twisting and two-core braid memory are not two free structures: they are two readings of one discrete groupoid-cohomology class.

The hoped-for selector still fails. The frame groupoid quantizes the choice, but the trivial class `k=0` remains fully coherent.

## Why a single crossing sign is not physical

The crown frames form

\[
S_3=C_3\rtimes C_2.
\]

The cyclic subgroup changes the auxiliary frame origin. Reflection exchanges the physical orientation doublet. A crossing record must therefore take values in `F3` with reflection acting by negation.

The appropriate compatibility law is the twisted cocycle equation

\[
z(gh)=z(g)+\operatorname{sgn}(g)z(h).
\]

An open crossing value changes under the twisted coboundary

\[
z(g)\mapsto z(g)+(\operatorname{sgn}(g)-1)u.
\]

Therefore no sign attached to one open exchange is gauge-invariant. The physical observable is the holonomy of a closed sequence. In a two-reflection history the two open-gauge shifts cancel exactly.

## Exact classification

Every function `S3 -> F3` was exhausted:

```text
all functions                  729
twisted 1-cocycles               9
open-chart gauge orbits           3
size of every orbit               3
cyclic-basepoint violations       0
```

The result is

\[
H^1(S_3;\mathbb F_3^{\mathrm{sign}})\cong\mathbb F_3.
\]

If `r` is the oriented cyclic frame advance, the invariant is simply

\[
k=z(r).
\]

Reflection sends `k -> -k`, so `k=1` and `k=2` are the two orientations of one faithful unoriented theory.

## Closed braid histories

Let `s` and `rs` be two reflection lifts of a local unoriented exchange. Then

| history | groupoid product | value in class `k` |
|---|---|---:|
| `s,s` | `e` | `0` |
| `s,rs` | `r` | `k` |
| `rs,s` | `r^-1` | `-k` |

The value is independent of all three representatives in each open-chart gauge orbit and of all three cyclic choices of frame origin.

This supplies precisely the path-sensitive information that ordinary incidence conservation and `H1` monodromy erased in the previous test.

## Connection to seam transport

The seam classification found

\[
W_m^3=\omega^{km}I,
\]

with gauge invariant

\[
k=r_0+r_1+r_2\pmod3.
\]

Its quotient classes are also `0,1,2`, with reflection exchanging `1` and `2`. The present classification identifies

\[
\boxed{\text{seam wrap class }k=\text{closed crossing holonomy }z(r)}.
\]

This is more than a numerical match: both are holonomies around the same oriented cyclic frame advance, and both have the same gauge and reflection laws. Their raw local representatives differ, but their physical quotient datum is one shared class.

Consequently a single discrete choice simultaneously determines:

1. whether closed seam transport reads Wilson character;
2. whether a positive or negative two-core braid records mutual linking;
3. which orientation-conjugate ribbon completion is realized.

## Why orientation alone is insufficient

Three cocycles depend only on permutation parity, but all three are gauge representatives of `k=0`. A nontrivial crossing class must use the cyclic relation between successive reflection lifts, not merely the orientation bit at either endpoint.

So the physical orientation doublet is necessary but not sufficient. The full auxiliary frame groupoid supplies the comparison geometry; the class `k` supplies its flat discrete connection.

## What has and has not been derived

Derived:

- the correct gauge-invariant location of braid memory;
- its finite classification;
- conjugation under reflection;
- basepoint-independent closed-braid readout;
- the identity between seam and crossing quotient classes;
- uniqueness of the faithful choice up to orientation.

Not derived:

- exclusion of the trivial flat connection;
- a dynamical reason for choosing the faithful class;
- one physical orientation from the conjugate pair.

No continuous coupling or arbitrary table is needed. What remains is one discrete binary decision at the unoriented level:

```text
trivial transport k=0
versus
faithful transport k=+/-1.
```

## Research stopping point

Further frame-only classifications cannot remove `k=0`: it is the zero element of the exact cohomology group and automatically satisfies every cocycle, locality, gluing, reflection, and canceling-history condition.

The honest options are now:

1. adopt the explicit bridge principle that closed oriented causal windings faithfully read conserved Wilson holonomy; or
2. retain `k=0` and `k=+/-1` as distinct superselection theories and seek a later dynamical or boundary-condition selector.

The first option is now considerably less arbitrary than before. It chooses the unique nonzero unoriented element of a derived cohomology slot, and the same choice fixes seam transport, braid memory, and ribbon winding together.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All 729 functions on `S3` were exhausted exactly. |
| Observable well-defined | CLEAN | Only closed holonomy is physical; open crossing values are explicitly gauge-dependent. |
| Smuggled assumptions | CLEAN | All cocycles were classified and `k=1` was never assumed. |
| Algorithm artifact | CLEAN | The result uses finite group identities rather than sampling or move order. |
| Effect size | CLEAN | Residues `0,+1,-1` are exact. |
| Simplest alternative | SURVIVES | The zero cocycle passes every condition. |
| Falsifiability | CLEAN | An inherited axiom eliminating the zero orbit would reverse the selection verdict. |

## Reproduction

```powershell
python working/crown_crossing_cocycle_gate.py
```

The full certificate is `working/crown_crossing_cocycle_gate.json`.
