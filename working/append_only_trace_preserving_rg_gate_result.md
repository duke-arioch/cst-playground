# Complete trace-preserving append-kernel RG

## Decision

The complete coarse-graining gate passes, and it changes the interpretation of
the preceding conditional RG result.

The uniform coherent fold is only one outcome of a nine-outcome syndrome
instrument.  Once its eight orthogonal failure outcomes are restored, the full
trace-preserving flow does **not** select Haar or the contrast complement.
Instead it conserves two continuous channel marginals and has at least a
two-parameter fixed manifold.  Generic non-copying kernels mix toward the member
of that manifold carrying their original marginals.

Consequently the earlier \(r\mapsto r^2\) two-basin flow is real as a
**conditioned branch**, but its phase selection is postselection rather than the
renormalization of the complete dynamics.

## The honest append channel

The CP1 kernel is not a quantum operator that overwrites \(B\) by \(g\).  It is
the append isometry

\[
 |B\rangle\longmapsto |B\rangle
 \sum_g A_{Bg}|g\rangle .
\]

Keeping the old boundary label is what makes every normalized row of \(A\) an
honest isometry.  Two copies produce the ledger \((B,g,h)\).  Tracing only the
shared internal append \(g\) gives the exact RG law on the full covariant Choi
body:

\[
 \boxed{
 \mathcal R(X)_{B,B'}(h,h')=
 \sum_g X_{B,B'}(g,g)X_{g,g}(h,h') .}
\]

This map preserves complete positivity, trace preservation, and the full
432-element affine covariance.  Across pure and generic interior samples the
largest residuals were

\[
 \epsilon_{\rm TP}=6.13\times10^{-14},\quad
 \epsilon_{\rm PSD}=5.18\times10^{-15},\quad
 \epsilon_{\rm AGL}=7.22\times10^{-16}.
\]

The classical \(P\mapsto P^2\) map from the preceding test is the diagonal
shadow of this channel RG; it is not the entire durable-record channel.

## The complete syndrome instrument

Resolving the internal \(g\) register in the Fourier basis of
\(K=\mathbb F_3^2\) gives nine branches

\[
 B_s(x,z)=\sum_y\langle\chi_s|y\rangle A_{xy}A_{yz},
 \qquad s\in K.
\]

The trivial character is exactly the branch tested previously:

\[
 B_0=A^2/3.
\]

The complete dilation satisfies \(W^\dagger W=I\), and summing all nine branch
Choi matrices reproduces \(\mathcal R(X)\).  Both identities hold below
\(1.4\times10^{-15}\).  The eight nonzero syndromes form one affine orbit and
have equal probabilities:

| Microscopic CP1 kernel | \(p(s=0)\) | each \(p(s\ne0)\) |
|---|---:|---:|
| copy | \(1/9\) | \(1/9\) |
| all distinct | \(7.9\times10^{-1}\) | \(2.6\times10^{-2}\) |
| Haar | \(1\) | \(0\) |
| phase twisted | \(2.8\times10^{-1}\) | \(9.0\times10^{-2}\) |
| contrast complement | \(1/8\) | \(7/64\) |

Thus repeated use of the \(s=0\) rule heavily biases histories except at Haar.
The failure branches are precisely where the probability and information needed
for trace preservation went.

## Two exact RG invariants

Every basis-preserving channel has two natural marginals:

\[
 T_{B,B'}=\operatorname{tr}X_{B,B'},\qquad
 \bar\sigma=\frac1{9}\sum_B X_{B,B}.
\]

Both are exactly conserved by \(\mathcal R\).

For \(T\), this follows immediately from trace preservation of every diagonal
block.  For \(\bar\sigma\), affine covariance makes the diagonal stochastic
kernel doubly stochastic, so averaging over \(B\) commutes with blocking.

Affine invariance reduces them to two real coordinates:

\[
 T(t)=(1-t)I+tJ,\qquad -\frac18\le t\le1,
\]

and

\[
 \bar\sigma(q)=q\Pi_+
 +\frac{1-q}{8}\Pi_-,\qquad 0\le q\le1.
\]

Their measured conservation residuals were
\(6.15\times10^{-14}\) and \(6.84\times10^{-15}\).  These are order-one
physical freedoms, not small irrelevant corrections.

For a pure CP1 kernel, \(q=|u+\sqrt8v|^2/9\); it is the uniform-character
spectral weight.  The conditioned \(r\mapsto r^2\) branch changed this weight,
whereas the complete syndrome sum conserves it.  This pinpoints the exact
mathematical source of the earlier apparent phase selection.

## A fixed manifold, not a fixed point

For every allowed pair \((t,q)\),

\[
 X^{\ast}_{B,B'}=T(t)_{B,B'}\,\bar\sigma(q)
\]

is a positive, trace-preserving, affine-covariant fixed channel.  A grid spanning
the complete positivity rectangle had RG residual below
\(5.7\times10^{-16}\).  This explicitly embeds a two-dimensional fixed
manifold in the 26-dimensional cone.

All tested non-copying CP1 kernels and four independently twirled generic cone
points converged to their own marginal-product fixed channel.  The worst final
normalized distance after eight binary blockings was
\(6.1\times10^{-14}\).  Operationally, blocking erases correlations between
the two conserved channel marginals; it does not erase the marginals themselves.

Exact copying is the expected non-mixing exception.  Its hidden middle label
perfectly records the old boundary, so the first trace destroys boundary
coherence and produces a dephased-copy fixed channel.  It does not approach the
product channel.

The terminal Hesse effect continues to distinguish fixed members.  For example,
the contrast-complement input approaches a response near \(0.05\), while the
phase-twisted input approaches about \(0.01\).  The fixed-manifold coordinates
are therefore not merely redundant Choi parametrizations.

## What this means for the project

This is a useful negative result with a positive structural lesson:

1. Serial append blocking is now understood exactly.
2. The CP1 family immediately enters the full mixed 26-dimensional cone when
   failure syndromes are retained.
3. Coarse-graining produces robust decorrelation, but no unique dynamics.
4. Durable append memory creates RG conservation laws.  It does not by itself
   select the Haar kernel.

This also sharpens the database-log analogy.  An internal append can be removed
from the visible ledger, but the trace-preserving quotient retains its marginal
information as a conservation law.  Conditioning on one merge outcome violates
that ledger accounting in exactly the way that discarding unsuccessful
transactions would bias a log-derived statistic.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The Choi composition law and conserved marginals were derived before iteration. |
| Observable well-defined | CLEAN | TP, PSD, covariance, channel marginals, fixed-channel distance, and the Hesse effect are operational quantities. |
| Smuggled assumptions | CLEAN WITH SCOPE | Homogeneous binary blocking and tracing the shared append are the declared coarse-graining choice. |
| Physical vs algorithmic | CLEAN | The fixed manifold and invariants are identities; random points only test generic convergence. |
| Effect size | CLEAN | \(t\) and \(q\) span their full positivity intervals. |
| Simplest alternative | CLEAN | This is ordinary mixing with conserved marginals, not yet emergent gravity. |
| Falsifiability | CLEAN | Drift of either marginal or a CP/TP failure would have refuted the construction. |

## Best next gate

Further serial-chain blocking cannot select a point on this fixed manifold: the
two conservation identities forbid it.  The next physically distinct test
should therefore insert genuine causal geometry.

Use the smallest fork-and-join causal diamond: two incomparable append events
grow from a common boundary and are then joined by the incidence-conserving
closer.  Trace the internal diamond ledger and derive its induced map on
\((T,\bar\sigma)\).

- If the diamond also conserves both marginals, the fixed-manifold obstruction
  likely extends from chains to causal growth and should be promoted to a
  theorem.
- If one marginal acquires a beta function while Bell causality and affine
  covariance remain intact, causal branching—not serial evolution—is the first
  genuine dynamical selector in the model.
- If only conditioning changes the marginals, then no selector has yet been
  found and the coupling must remain initial data.

