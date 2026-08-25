# Local CP growth-kernel cone

## Decision

The current structural principles do **not** select a unique decorated growth
kernel, even on the smallest nontrivial core.

Within the complete basis-preserving local-channel class on the triple-top
\(K=\mathbb F_3^2\) boundary:

- the normalized covariant CP body has affine dimension **26**;
- its classical stochastic subcone is a one-parameter interval; and
- its pure, strictly natural, order-independent extremal family is
  \(\mathbb{CP}^1\).

All tested members conserve incidence, sew to an (S_3)-invariant completed
state, and remain register-aware Bell-local to an arbitrary neutral spectator.
Their terminal Hesse probabilities nevertheless range from 0 to (1/3).
The remaining freedom is therefore physically real.

## Exact scope

This is a complete classification for one precisely defined local channel
class.  The input is the available aggregate boundary register
(B\in K).  The channel preserves that old append-basis label and appends a
new label (g\in K).  It may coherently condition on (B), because (B) is
the register-aware local cut read established in the earlier Bell gates.

The result does not classify channels that overwrite old event records,
different causal precursor types, or arbitrary larger causets.

## Complete Choi description

Every basis-preserving channel has the form

\[
\Phi_X(|B\rangle\!\langle B'|)
=|B\rangle\!\langle B'|\otimes X_{B,B'},
\]

where the blocks (X_{B,B'}) form an (81\times81) positive semidefinite
matrix (X).  Complete positivity is exactly (X\succeq0), and trace
preservation is

\[
\operatorname{tr}X_{B,B}=1
\quad\text{for every }B.
\]

Decoration naturality acts diagonally on the pair ((B,g)) by the complete
432-element group (AGL(2,3)).  The gate exhausted all 6,561 matrix entries
and found 27 group orbitals:

| orbital size | number |
|---:|---:|
| 9 | 1 |
| 72 | 13 |
| 432 | 13 |

Thus the invariant Hermitian space has real dimension 27.  Translation
covariance makes the nine trace equations equivalent, leaving

\[
\boxed{\dim_{\mathbb R}\mathcal K_{m CP}=26}.
\]

The invariant interior point (X=I/9) satisfies trace preservation exactly,
so positivity does not secretly reduce this affine dimension.

## Classical stochastic subcone

The action has only two orbits on the appended pair:

\[
g=B \quad(9\text{ pairs}),
\qquad
g\ne B \quad(72\text{ pairs}).
\]

Every covariant classical kernel is therefore

\[
p(g=B\mid B)=\alpha,
\qquad
p(g\ne B\mid B)=\frac{1-\alpha}{8},
\qquad0\le\alpha\le1.
\]

Incidence conservation, covariance, and Bell locality do not determine
\(\alpha\).  Its endpoints are “always repeat the boundary label” and
“choose uniformly among the distinct labels.”

## Pure coherent extremal family

Strictly natural invariant vectors are constant on those same two orbits.
Consequently every pure append isometry obeying the strict intertwining
equation tested here is

\[
V_{u,v}|B\rangle
=|B\rangle\otimes\left(
u|B\rangle
+\frac{v}{\sqrt8}\sum_{g\ne B}|g\rangle
\right),
\qquad |u|^2+|v|^2=1.
\]

After removing overall phase, these kernels form (\mathbb{CP}^1\).  Their
rank-one Choi matrices are extremal rays of the full positive cone.

The deterministic closer

\[
k_2=-(B+g)
\]

then gives zero total incidence.  In characteristic three, a completed
history is either

- (k_0=k_1=k_2), or
- all three labels are distinct.

Those two sectors are individually (S_3)-invariant, so every (V_{u,v})
produces the same final state in every top birth ordering.  Top symmetry does
not fix their relative amplitude or phase.

## Explicit inequivalent kernels

| kernel | (u) | (v) | Hesse probability | largest residual |
|---|---:|---:|---:|---:|
| all equal | 1 | 0 | (1/3) | (1.39\times10^{-17}) |
| all distinct | 0 | 1 | (1/24) | (1.11\times10^{-16}) |
| independent Haar | (1/3) | \(\sqrt8/3\) | 0 | (2.22\times10^{-16}) |
| phase twisted | \(1/\sqrt2\) | \(i/\sqrt2\) | (3/16) | (2.22\times10^{-16}) |

Their closest pair of final states is still separated by Hilbert-space norm
0.3382.  Thus these are not alternative coordinates for the same process.

## Conservation and Bell locality

The closer is an exact isometry and is affine-natural with zero residual.
Every output has zero incidence.  For every local kernel, a boundary-neutral
spectator extends the process as

\[
\Phi_X\otimes\operatorname{id}_S.
\]

Accordingly every local terminal probability depends only on the reduced
local state.  Random entangled spectator probes gave a worst Bell residual of
(1.39\times10^{-17}).

This explains why Bell causality cannot select (u,v) or \(\alpha\): Bell
locality forbids dependence on a disjoint spectator, but it does not forbid
dependence on the genuinely local boundary register (B).

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Choi positivity and group orbitals determine the cone before examples are tested. |
| observable well-defined | CLEAN | Cone dimension is paired with distinct final states and Hesse probabilities. |
| smuggled assumption | CLEAN WITH SCOPE | Basis preservation and affine decoration naturality define the declared finite channel class. |
| physical vs algorithmic | CLEAN | All affine maps and matrix orbitals are exhausted; no sampler is used. |
| effect size | CLEAN | Dimensions are exact and the response range is order one. |
| simplest alternative | CLEAN | Local constraints govern spectator coupling, not internal local dynamics. |
| falsifiability | CLEAN | A zero-dimensional cone or a unique natural rank-one ray would have established uniqueness. |

## What this teaches us

This is structurally analogous to ordinary dynamics: locality, conservation,
and covariance constrain a Hamiltonian or action but generally do not fix its
couplings.  We were asking Bell locality to do more than locality normally
does.

The independent-Haar kernel remains elegant—it is the unique member that
ignores the available boundary value and it produces the maximal uniform
closed state—but **independence is an additional dynamical premise**.  The
register-aware formulation specifically permits the other kernels to respond
to (B).

## Best next gate

The remaining freedom will not be removed by another one-core symmetry.  The
next legitimate constraint is **cross-core/projective consistency**:

1. place the same kernel on two overlapping triple-top closures;
2. compose them in both causal orders;
3. trace or quotient to their common completed ledger; and
4. require equality as channels, not merely equality on the uniform vacuum.

This is the dynamical analogue of the Čech sewing theorem.  It can genuinely
reduce (\mathbb{CP}^1\), because the same local coupling must work in two
incompatible boundary contexts.  If it still leaves a family, the surviving
parameters should be treated as physical coupling constants rather than as
missing kinematics.
