# Finite append–descent and Bell-locality theorem

## Purpose

This result promotes the successful finite append-only examples to a theorem.
It does **not** derive a growth measure, select the Hesse effect, or prove a
continuum quantum-gravity limit.  It identifies the precise kinematic
conditions under which three properties follow:

1. completed append records sew independently of merge order and
   parenthesization;
2. a terminal read is physical rather than a choice of Čech representative;
3. a boundary-neutral spectator cannot change the terminal probabilities.

The theorem separates those claims because none of them implies the others.

## Setup

Let all vector spaces be finite-dimensional over a finite field (k).

- The event-indexed append spaces are (C_i), embedded in the completed
  record space
  
  \[
  C=\bigoplus_i C_i.
  \]

- The total boundary is a linear map

  \[
  \partial:C\longrightarrow B,
  \qquad Z=\ker\partial.
  \]

  Thus (Z) is the space of closed completed records.

- Higher overlaps generate a linear Čech-relation map

  \[
  \delta:T\longrightarrow Z,
  \qquad R=\operatorname{im}\delta.
  \]

- The physical closed ledger is

  \[
  L=Z/R,
  \qquad q:Z\longrightarrow L.
  \]

An append family ((c_i)) represents the completed record
(c=\sum_i c_i).  This statement compares different sewings of the **same
event-indexed completed configuration**.  It does not identify genuinely
different causal birth histories.

For a finite set (X), write (mathcal H_X=\ell^2(X)).  Define the coherent
quotient fold and embedding by

\[
A:\mathcal H_Z\to\mathcal H_L,
\quad A|z\rangle=|qz\rangle/\sqrt{|R|},
\qquad J=A^\dagger.
\]

The image of (J) is the subspace of states uniform on each (R)-coset.

## The theorem

### 1. Closure and append sewing

For every finite append family,

\[
\partial\!\left(\sum_i c_i\right)=\sum_i\partial c_i.
\]

Consequently, closure is exactly cancellation of the total boundary.  The
completed record, its closure status, and its class in (L) are independent
of parenthesization.  They are also independent of the order used to merge
disjoint event-indexed blocks, after the canonical permutation identifying
their direct-sum factors.

### 2. Čech descent

For any set (Y), a raw read (f:Z\to Y) defines a unique physical read
\(\bar f:L\to Y\) with (f=\bar f\circ q) if and only if

\[
f(z+r)=f(z)
\quad\text{for every }z\in Z, r\in R.
\]

For a linear scalar read, this is equivalent to (f(R)=0), or equivalently
to (f) belonging to the row space of any matrix presenting (q).

### 3. Quantum descent and complete positivity

The fold is a coisometry:

\[
AA^\dagger=I_{mathcal H_L}.
\]

Every physical effect (0\le E\le I) has the orbit-invariant raw pullback

\[
\widetilde E=JEA,
\qquad A\widetilde E J=E.
\]

More generally, every completely positive trace-preserving physical
instrument has a completely positive trace-preserving extension to
\(\mathcal H_Z) that agrees with it on (J\mathcal H_L).  One explicit
extension is obtained by lifting every Kraus operator (K_{a\alpha}) to
\(JK_{a\alpha}A) and adding the orthogonal complement
(Q=I-JA) to one Kraus operator.  Orthogonality makes all cross terms vanish,
and the lifted completeness relation is

\[
\sum_{a,\alpha}\widetilde K_{a\alpha}^\dagger
\widetilde K_{a\alpha}=JA+Q=I.
\]

This proves existence, not uniqueness, of the raw extension.  The physical
instrument is the quotient-level object.

### 4. Publication criterion

Suppose a classical label (g(z)) is copied from the raw basis to an
environment and the environment is discarded.  This publication preserves
every coherent quotient state (J|[z]\rangle) if and only if (g) is
constant on every (R)-coset.

If the multiplicities of labels on one coset are (n_y), the probability of
remaining in the physical quotient subspace is

\[
S_g=\frac{\sum_y n_y^2}{|R|^2}.
\]

Thus (S_g=1) exactly for a descended publication.  Publishing a bare Čech
representative is a genuine physical disturbance, not harmless bookkeeping.

### 5. Boundary-neutral refinement and Bell locality

Let a refinement add only a boundary-neutral spectator and suppose its
physical ledger is identified as

\[
L'\cong L\oplus S,
\qquad
\mathcal H_{L'}\cong\mathcal H_L\otimes\mathcal H_S.
\]

For a local outcome with effect (E_a), the refined effect

\[
E'_a=E_a\otimes I_S

\]

satisfies, for every density operator (ho_{LS}), including entangled
ones,

\[
\Pr(a\mid\rho_{LS})
=\operatorname{tr}[(E_a\otimes I_S)\rho_{LS}]
=\operatorname{tr}[E_a\operatorname{tr}_S(\rho_{LS})].
\]

It is therefore unchanged by every trace-preserving operation confined to
the spectator.  Cross-multiplied Bell ratios, and ordinary ratios whenever
their denominators are nonzero, are spectator-independent.

The condition is also necessary at the level of outcome probabilities: a
joint effect (F) has probabilities determined only by the reduced (L)
state for all joint density operators if and only if there is a unique effect
(E) such that

\[
F=E\otimes I_S.
\]

This last equivalence concerns probabilities.  Locality of conditional
post-measurement states would require the stronger corresponding channel or
Kraus-factorization condition.

## Proof

Linearity of (partial) gives the closure identity.  Associativity and the
canonical interchange of disjoint blocks are inherited from addition in the
direct sum (C); applying the linear quotient (q) preserves both.

For descent, if (f=\bar f\circ q), then (q(z+r)=qz), so (f) is constant
on cosets.  Conversely, coset constancy makes
\(\bar f([z])=f(z)) independent of the representative.  This also proves
uniqueness.  In the linear case, constancy is (f|_R=0), the standard
annihilator/row-space condition.

Every quotient fiber has (|R|) elements.  Direct substitution therefore
gives (AA^\dagger=I), the effect pullback identity, and the Kraus
completeness calculation above.  For publication, copying (g) removes
coherences between distinct labels.  Projecting the resulting coset state
back onto its original uniform vector yields
\(\sum_y n_y^2/|R|^2), which is one exactly when a single label occurs.

The Bell identity is the defining partial-trace relation.  Conversely, if
all probabilities equal
\(\operatorname{tr}[E\operatorname{tr}_S\rho]), then
\(\operatorname{tr}[(F-E\otimes I_S)\rho]=0) for every density operator.
Density operators span the Hermitian operator space, so
\(F-E\otimes I_S=0).  Uniqueness follows by taking the normalized partial
trace over (S).

## Why the assumptions are necessary

- If merge is changed from chain addition to
  (x\star y=x+2y) over \(\mathbb F_3\), then
  \((0\star0)\star1=2\) while \(0\star(0\star1)=1\).
- If a publication varies around an (R\)-orbit, it leaks out of the
  physical quotient subspace.  For a three-element orbit with three distinct
  published labels, the survival is (1/3).
- If a valid effect contains a spectator term, two joint states with the same
  reduced core can have different probabilities.  Positivity alone does not
  imply Bell locality.
- If (R) is not the actual relation subspace, the quotient either retains
  presentation redundancy or identifies physically distinct records.
- A boundary-neutral extension does not by itself prove the tensor
  decomposition.  That decomposition must be supplied by the refined chain
  complex (or independently proved).

## Corollary for the current finite CST architecture

The previous gates instantiate the theorem as follows:

- event-cut and incidence records supply the summands (C_i);
- boundary cancellation supplies (Z=\ker\partial);
- the diagonal pair-register redundancy supplies (R);
- the Hesse terminal instrument is defined on (L=Z/R);
- delayed quotient publications are constant on (R)-orbits;
- the tested connected boundary-neutral diamond supplies the spectator
  factor, and its terminal effect is (E\otimes I).

Therefore the append-order, Čech-descent, complete-positivity, and
register-aware Bell results are not four numerical coincidences.  They are
instances of one finite theorem.  What remains dynamical—and is not settled
here—is why nature selects a particular quotient-level instrument and growth
measure, and whether the spectator splitting persists for general causets.

