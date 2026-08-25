# Causal semantics of the peer and nested diagrams

## Decision

Raw peer-to-nested coassociativity is **not** implied by causal-set discrete
general covariance.

There are two possible meanings of “reanchor the next append on (y),” and
neither yields the fixed-decoration equation that conditionally selected the
Haar kernel:

1. If reanchoring means that (y) enters the causal precursor of (z), the
   relation (y<z) changes the causet.  The peer and nested diagrams are not
   two growth paths of one unlabeled causet.
2. If reanchoring only changes which register is read on the same peer causet,
   the top automorphism (x\leftrightarrow y) must transport the decorations
   attached to those events.  The correct covariance equation then holds for
   every member of the \(\mathbb{CP}^1\) kernel family.

Therefore the remaining kernel parameters are genuine local couplings unless
we deliberately add a context-free append-algebra axiom.

## Explicit causets

Both models use events

\[
\{a_0,a_1,a_2,x,y,z\}.
\]

The peer causet is (K_{3,3}): every (a_i) precedes every one of
(x,y,z), and the three tops are mutually incomparable.

The causally nested alternative adds (y<z).  Exhausting all (6!=720)
bijections found no isomorphism.

| invariant | peer (K_{3,3}) | nested (y<z) |
|---|---:|---:|
| comparable pairs | 9 | 10 |
| Hasse edges | 9 | 7 |
| height | 2 | 3 |
| maximal events | 3 | 2 |
| automorphisms | 36 | 6 |
| linear extensions | 36 | 18 |
| top growth orders after the stem | 6 | 3 |

The swap (x\leftrightarrow y) is an automorphism of the peer causet and is
not an automorphism of the nested causet.

## Correct transport of decorations

Write

\[
L(x,y,z)=A_{xy}A_{xz},
\qquad
R(x,y,z)=A_{xy}A_{yz}.
\]

Under the peer automorphism (x\leftrightarrow y), event-attached decoration
values move with their events.  Covariance therefore requires

\[
\boxed{L(x,y,z)=R(y,x,z)},
\]

not

\[
L(x,y,z)=R(x,y,z).
\]

Since (A_{xy}=A_{yx}), the properly transported equation is an identity:

\[
R(y,x,z)=A_{yx}A_{xz}=A_{xy}A_{xz}=L(x,y,z).
\]

All 729 open decoration triples were exhausted for five representative
kernels.  The proper transport residual was exactly zero in every case.  The
incorrect fixed-decoration equation had defects as large as 2.25.

Holding (x,y,z) fixed while changing which event each value belongs to was
the hidden extra assumption behind the apparent Haar selection.

## Genuine discrete general covariance

For a closed decorated peer history

\[
k_x+k_y+k_z=0,
\]

choose any of the six top birth orders.  The first top receives the uniform
amplitude (1/3), the second uses the kernel (A), and the third is the unique
incidence closer.  The path amplitude is

\[
\mathcal A_{(i,j,k)}
=\frac13 A_{k_i k_j}.
\]

In characteristic three, a closed triple is either all equal or all distinct.
Thus every pair chosen as “first two” has the same equality type and the same
kernel amplitude.

The gate exhausted 81 closed decorated histories, six top orders, and five
kernel choices—2,430 path comparisons.  Both the growth-path residual and
the decorated-(S_3)-orbit residual were exactly zero.

Hence

\[
\boxed{\text{every }\mathbb{CP}^1\text{ kernel satisfies discrete general covariance on }K_{3,3}.}
\]

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Height and comparable-pair counts already distinguish the causets. |
| observable well-defined | CLEAN | Unlabeled decorated causets are compared with decorations transported with events. |
| smuggled assumption | FLAG RESOLVED | Fixed decoration values under an event swap caused the false selection equation. |
| physical vs algorithmic | CLEAN | All bijections, linear extensions, top orders, and decorations are exhausted. |
| effect size | CLEAN | Every legitimate covariance residual vanishes exactly. |
| simplest alternative | CLEAN | The formulas represented different causal/read markings, not a missing dynamical identity. |
| falsifiability | CLEAN | An isomorphism or nonzero transported path residual would restore a selection constraint. |

## Consequence

The kinematic selection program has reached a natural endpoint:

- conservation fixes the closer;
- Čech descent fixes which reads are physical;
- covariance and Bell locality fix how kernels transport and couple to
  spectators;
- none of them fixes the allowed local response to the boundary register.

That response is dynamics.  Expecting its coupling to disappear was analogous
to expecting Lorentz invariance and locality to determine every coupling in a
field theory.

The context-free coassociative Haar rule remains a coherent optional postulate,
with a useful CRDT-like interpretation.  But it is not derived from CST.

## Best direction now

Treat (u,v)—or the corresponding classical parameter \(\alpha\)—as
microscopic couplings and ask a genuinely dynamical question:

> Under repeated causal composition and coarse-graining, do these couplings
> flow toward universal fixed points?

The smallest next model should concatenate conserved triple-top blocks,
coarse-grain each closed block back to its effective boundary register, and
derive the induced map

\[
(u,v)\longmapsto(u',v').
\]

If Haar is an attractive fixed point, its large-scale appearance can be
explained without falsely deriving it from kinematics.  If multiple stable
fixed points remain, they define distinct phases of decorated causal growth.

