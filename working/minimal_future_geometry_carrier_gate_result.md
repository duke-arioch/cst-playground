# Minimal future-geometry carrier gate

## Verdict: **rank two exists algebraically, but no finite local carrier programs the causal geometry**

For each fixed CSG coupling law, the mature three-output Wilson response has
amplitude rank exactly two.  A two-dimensional predictive carrier reconstructs
it covariantly and isometrically; dimension one is excluded.

That carrier does not solve causal-geometry genesis.  Above a common maximal
cap there is only one one-event causal extension.  The first genuine geometry
choice occurs at two future events—chain versus fork—and the fork consists of
spacelike births with identical immutable causal reads.  Bell locality then
prevents a finite carrier from counting or consuming those peer births.  The
minimal chain/fork response fails all 36 Bell tests despite exact normalization.

## 1. Exact carrier classification

Normalize the mature three-archive block and write its conditional amplitude
column for record value \(h\) as

\[
a_h=\begin{pmatrix}
\sqrt{p(h)}\\
\sqrt{[1-p(h)]q_1}\\
\sqrt{[1-p(h)]q_2}
\end{pmatrix},
\qquad q_1+q_2=1,
\]

where \(p(0)=3/4\), \(p(h\ne0)=1/4\), and \(q_1,q_2\) are the already-defined
baseline CSG split of the two nontrivial archives.  It factors as

\[
a_h=
\begin{pmatrix}
1&0\\
0&\sqrt{q_1}\\
0&\sqrt{q_2}
\end{pmatrix}
\begin{pmatrix}
\sqrt{p(h)}\\
\sqrt{1-p(h)}
\end{pmatrix}.
\]

The first matrix is an isometry \(\mathbb C^2\to\mathbb C^3\).  Retaining the
orthogonal Wilson record makes the controlled carrier preparation an isometry
as well.

| diagnostic | result |
|---|---:|
| target rank, each of four CSG families | 2 |
| smallest best rank-1 error | 0.477491 |
| maximum reconstruction residual | 1.110e-16 |
| maximum preparation residual | 1.110e-16 |
| maximum full-isometry residual | 3.331e-16 |
| maximum \(GL(2,3)\) covariance residual | 0 |
| overlap of the two carrier-orbit states | \(\sqrt3/2\) |

Thus dimension two is necessary and sufficient for any one fixed physical CSG
law.  Stacking the four different CSG control families has rank three because
their \(q_1/q_2\) splits differ.  That does not raise the carrier dimension of
one theory; it says a single coupling-blind decoder cannot represent several
different CSG laws at once.

## 2. The first future causal-geometry choice

Let \(R\) be a common maximal readiness event containing the record.  A first
future event above \(R\) has one causal type.  With two future events there are
two types:

- chain: \(R<a<b\), with one future linear extension;
- fork: \(R<a\) and \(R<b\), with two future linear extensions.

The fork is the obstruction.  Both peer events have precursor exactly
\(\downarrow R\).  Neither has the other in its past, so neither can read an
update written by the other.

## 3. Finite-peer locality theorem

Let \(E_n\) be the positive local effect for appending another fork event when
\(n\) peers already exist.  Those peers are outside the new event's causal
read.  Relative to any positive nonreading CSG reference move, register-aware
Bell naturality requires

\[
E_{n+1}=E_n.
\]

For peer counts zero through six, the difference matrix has rank six and
nullity one: its kernel consists exactly of constant sequences.  Requiring an
exact two-peer motif demands \(E_0,E_1>0\) but \(E_2=0\), which is inconsistent.
With scale fixed by \(E_0=1\), the best linear residual is 0.5.

The operator version is independent of carrier dimension:

| carrier dimension | Hermitian coordinates | Bell nullity | nullity after \(E_2=0\) |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 4 | 4 | 0 |
| 3 | 9 | 9 | 0 |

The same proof applies to every dimension.  An immutable carrier may influence
every peer identically, but it cannot be consumed by spacelike events.  If the
next peer is forbidden after a finite count, it was forbidden before the first.

## 4. Direct chain/fork control

At the parent \(R<a\), redistribute the fixed CSG total of the two next births:

- fork precursor \(\downarrow R\);
- chain precursor \(\downarrow R\cup\{a\}\).

The Wilson split normalizes exactly at every parent, with residual
\(2.22\times10^{-16}\).  Nevertheless it changes the old fork multiplier after
the unread peer \(a\) appears:

| diagnostic | result |
|---|---:|
| CSG-family/Wilson instances | 36 |
| Bell failures | 36 |
| maximum Bell residual | 1.55 |

This is the triangular genesis obstruction in the smallest possible future
causal motif.

## 5. Why the coherent carrier is not a coordination token

The two carrier-orbit states have overlap \(s=\sqrt3/2\).  An isometry copying
both into spacelike branches would require preservation of inner products,
\(s=s^2\), which holds only for identical or orthogonal states.  Here the defect
is

\[
|s-s^2|=0.116025.
\]

The coherent carrier therefore cannot be broadcast.  The orthogonal retained
record \(h\) *can* be copied, and each branch can regenerate the carrier from
it, but then the carrier is unlimited shared data rather than a consumable
token.  It still cannot enforce a finite fork.

## Scope and premortem

The no-go assumes:

- immutable append-only common-past records;
- ordinary one-event Markov growth;
- a positive nonreading CSG reference transition;
- an exact bounded spacelike motif;
- no terminal postselection or coherent boundary contraction.

It does not exclude unbounded exchangeable branching, a purely timelike token,
geometry encoded only as a decoration, or a cylinder-level law with a physical
final cap.

| check | status | result |
|---|---|---|
| Analytical first | CLEAN | Rank and peer-effect equations are exact. |
| Observable well-defined | CLEAN | Internal labels and causal geometries are separated. |
| Smuggled assumption | CLEAN | The decoder is tested as a model, not claimed as a CST theorem. |
| Physical vs artifact | CLEAN | All minimal natural orders are included. |
| Effect size | CLEAN | Ranks/nullities are exact and Bell failures are order one. |
| Simplest alternative | CLEAN | The carrier is shown to be a re-encoding, not a token. |
| Falsifiability | CLEAN | A nonconstant Bell-natural peer effect would reverse the no-go. |

## Consequence

The future-carrier fork has resolved.  A bond-two object is genuinely singled
out by the mature response, but ordinary append-only Markov growth cannot use
it to program an exact finite spacelike causal geometry.  In that setting it
is only an internal decoration.

The honest surviving use of the rank-two object is as a **cylinder bond**:
prepare it at the common cap, contract it once at a physical final cap, and
sum the intervening spacelike alternatives coherently rather than trying to
consume the bond independently on each branch.

The next gate is therefore the bond-two common-cap cylinder.  It must test
coherent pullback, strong positivity, cap/refoliation covariance, and—most
importantly—whether the final cap contraction is physically selected rather
than an arbitrary eraser.

