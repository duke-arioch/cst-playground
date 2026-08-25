# Cross-core and projective-consistency gate

## Decision

Genuine causally exchangeable overlapping closures do **not** reduce the
\(\mathbb{CP}^1\) growth-kernel family.

A stronger raw refinement-associativity axiom has much more power: within the
pure coherent family it leaves only

1. the degenerate copying kernel, and
2. the independent Haar kernel.

Requiring nonzero amplitude for every locally allowed decoration then selects
Haar uniquely.  But raw refinement associativity compares different local
register assignments, not merely two causal orderings of the same peer
closures.  It is additional physics, not a consequence of the existing
append-only, conservation, Bell, or covariance axioms.

## The genuine peer square

Two triple closures share a boundary label (x).  The first appends

\[
(y,-x-y),
\]

and the second independently appends

\[
(p,-x-p).
\]

Both are controlled by the same locally available (x).  Applying the first
then the second gives amplitude

\[
A_{xy}A_{xp};
\]

the reverse order gives (A_{xp}A_{xy}).  After the canonical interchange of
the two output pairs, the channels are identical for every kernel.

All five representative kernels had:

- peer channel residual exactly zero;
- incidence residual exactly zero; and
- spectator Bell residual below (2.78\times10^{-17}).

This is the cross-core equality required by ordinary causal-order covariance.
It cannot determine the internal local response because the two local scalar
amplitudes simply commute.

## The stronger nested-refinement equation

Let

\[
A_{xy}=
\begin{cases}
u,&x=y,\\
w,&x\ne y,
\end{cases}
\qquad |u|^2+8|w|^2=1.
\]

Compare two raw three-label constructions:

\[
L_{xyz}=A_{xy}A_{xz},
\qquad
R_{xyz}=A_{xy}A_{yz}.
\]

The first keeps both appends controlled by the original shared register
(x); the second reanchors the final append on the newly written register
(y).  Exhausting all 729 open triples gives the exact defect

\[
\boxed{\|L-R\|_F=12|w(u-w)|}.
\]

Therefore raw coassociativity has exactly two normalized solution classes:

\[
w=0
\quad\Longrightarrow\quad
|x\rangle\mapsto|x,x\rangle,
\]

and

\[
u=w
\quad\Longrightarrow\quad
|x\rangle\mapsto
|x\rangle\otimes\frac13\sum_y|y\rangle.
\]

The second is the independent Haar kernel.  It is the unique solution with
full decoration support.  Generic raw failures are large and observable: the
tested open-register trace distances ranged up to 0.6953.

This conditional result also assumes the pure/extremal coherent kernel class.
It does not classify coassociative points in the entire 26-dimensional mixed
CP body.

## Why conservation removes the defect

Project both candidate nested routes onto the common closed triple ledger

\[
x+y+z=0.
\]

Over \(\mathbb F_3^2\), every such triple is either

- (x=y=z), or
- pairwise distinct.

A triple with exactly two equal entries is impossible: if (x=y), then
(z=-2x=x).  On the all-equal sector both routes have amplitude (u^2); on
the all-distinct sector both have amplitude (w^2).  Hence

\[
P_{\rm closed}L=P_{\rm closed}R
\]

for every (u,w).

The gate confirmed:

- zero closed-route residual for every sample;
- zero conditional closed-channel residual;
- zero terminal Hesse-quotient residual; and
- scalar closure success on every input register.

Thus the characteristic-three conservation law hides the raw associator
exactly.  Any observer restricted to the completed closed ledger cannot use
this square to select the kernel.

## Representative results

| kernel | raw defect | open trace-distance witness | closed defect |
|---|---:|---:|---:|
| all equal | 0 | 0 | 0 |
| all distinct | 1.5000 | 0.4841 | 0 |
| independent Haar | \(1.67\times10^{-16}\) | 0 | 0 |
| generic real | 1.1785 | 0.3852 | 0 |
| phase twisted | 2.2500 | 0.6953 | 0 |

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | The defect polynomial and characteristic-three equality pattern are exact identities. |
| observable well-defined | CLEAN | Genuine peer closures, raw nested refinement, and closed quotient comparison are separated. |
| smuggled assumption | FLAG RESOLVED | Nested raw coassociativity is explicitly an optional new axiom, not causal covariance. |
| physical vs algorithmic | CLEAN | Every open and closed triple is exhausted. |
| effect size | CLEAN | Raw failures have order-one operational witnesses; closed failures vanish exactly. |
| simplest alternative | CLEAN | Conservation itself explains the disappearance of the associator. |
| falsifiability | CLEAN | A closed triple with exactly two equal labels or any nonzero closed residual would reject the conclusion. |

## Interpretation

The existing theory is behaving consistently: genuinely disjoint or peer
append operations commute, while a boundary-responsive kernel is allowed to
distinguish different nested contexts.  That is precisely why its coupling
survives.

There is now a clear optional fork:

### Context-sensitive dynamics

Retain register-aware boundary response.  Then the surviving kernel
parameters are physical couplings and should be constrained by larger-scale
phenomenology, stability, or a continuum limit—not expected to follow from
locality alone.

### Context-free append algebra

Postulate that the raw append operation is a coassociative, faithful
comultiplication: its result cannot depend on the evaluation tree or which
equivalent register anchors the next append.  In the pure minimal model this
selects the Haar kernel.

This second option has a CRDT-like interpretation: merge/refinement is
referentially transparent before closure, not only after quotienting.  It is
conceptually attractive, but adopting it would be a new foundational axiom.

## Best next step

Before running another large census, decide whether raw context-free
coassociativity is physically intended.  The smallest decisive follow-up is
to derive its status from the causal semantics:

1. construct explicit causets for the peer and nested diagrams;
2. determine whether they are two labelings/growth paths of one unlabeled
   decorated causet or genuinely different precursor structures; and
3. impose raw equality only in the first case.

If they are the same causet, Haar gains a genuine derivation.  If they are
different, the \(\mathbb{CP}^1\) parameters are legitimate local couplings and
we should stop trying to eliminate them kinematically.

