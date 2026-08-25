# Fork-and-join causal-diamond RG

## Decision

The diamond gate passes and supplies the first universal selector in this line
of work.  The result is sharp but double-edged:

\[
\boxed{\text{durable causal branching selects the classical uniform append channel}.}
\]

For the complete 26-dimensional affine-covariant CP cone:

1. one diamond resets both continuous invariants of the serial RG;
2. two diamonds force the complete effective channel into the classical
   covariant interval; and
3. thereafter the single classical contrast obeys \(s\mapsto s^2\), so every
   non-copying channel flows to uniform.

Exact copying is the sole non-mixing endpoint.  The price of universality is
that all locally visible quantum coherence is transferred into the hidden
diamond record.

## The minimal diamond

Two fresh, incomparable appends \(g,h\in K=\mathbb F_3^2\) grow from a common
boundary label \(B\).  The join is the affine torsor operation

\[
 k=g+h-B,
\]

or equivalently the zero-flux incidence equation

\[
 B-g-h+k=0.
\]

This join is symmetric under exchange of the two branches and natural under
every affine transformation:

\[
 f(MB+t,Mg+t,Mh+t)=Mf(B,g,h)+t.
\]

All 729 decorations, both branch orders, and all 432 affine maps were exhausted
with zero residual.  Unlike an origin-dependent sum of four event labels, the
torsor law is compatible with the decoration symmetry.

## Complete trace-preserving channel

The two branches use fresh Bell-local append environments.  Their durable
records \(g,h\) are retained in the dilation and traced only when forming the
effective \((B,k)\) channel.  No branch outcome or join fiber is postselected.

For a basis-preserving Choi matrix \(X\), the exact diamond RG is

\[
 \mathcal D(X)_{B,B'}(k,k')=
 \sum_{g,h}X_{B,B'}(g,g)X_{B,B'}(h,h)
 \delta_{k,g+h-B}\delta_{k',g+h-B'}.
\]

The explicit pure dilation satisfies

| diagnostic | maximum residual |
|---|---:|
| isometry | \(1.33\times10^{-15}\) |
| branch-order independence | \(0\) |
| reconstruction after tracing \(g,h\) | \(1.39\times10^{-17}\) |

On pure CP1 kernels and independently twirled interior points, the effective map
preserves the full covariant CP cone:

\[
 \epsilon_{\rm TP}=1.01\times10^{-13},\quad
 \epsilon_{\rm PSD}=4.93\times10^{-15},\quad
 \epsilon_{\rm AGL}=6.79\times10^{-15}.
\]

## Exact two-step classicalization theorem

The result is analytic; iteration only checks it.

For \(B=B'\), the two Kronecker constraints coincide.  Every diagonal output
block is therefore diagonal after one diamond:

\[
 \mathcal D(X)_{B,B}(k,k')=
 \delta_{k,k'}\sum_{g+h=k+B}p_B(g)p_B(h).
\]

For \(B\ne B'\), the same internal pair produces
\(k'-k=B-B'\ne0\).  Hence every off-boundary block has zero diagonal, and

\[
 T'_{B,B'}=\operatorname{tr}\mathcal D(X)_{B,B'}=\delta_{B,B'}.
\]

Affine covariance then forces the averaged diagonal output to be maximally
mixed:

\[
 T'=I,\qquad \bar\sigma'=I/9.
\]

These reset identities held with residuals \(6.67\times10^{-16}\) and
\(5.56\times10^{-17}\).  They replace, rather than conserve, the two serial
invariants \((t,q)\).

On a second diamond, the map uses only the diagonal entries of each
off-boundary block.  Those entries are already zero, so every off-boundary
block vanishes.  The diagonal blocks remain diagonal.  Thus

\[
 \boxed{\mathcal D^2(X)\text{ is a classical covariant channel for every }X.}
\]

The measured classicalization residual is exactly zero.

## Remaining classical flow

Write the classical append law as

\[
 p(g=B|B)=\alpha,\qquad
 p(g\ne B|B)=\frac{1-\alpha}{8},
\]

with Fourier contrast

\[
 s=\alpha-\frac{1-\alpha}{8}=\frac{9\alpha-1}{8}.
\]

The torsor join convolves two independent branch differences, so

\[
 s'=s^2.
\]

The residual was \(7.93\times10^{-15}\).  Since
\(-1/8\le s\le1\), every \(s\ne1\) converges doubly exponentially to
\(s=0\), the uniform channel.  The only other fixed point is \(s=1\), exact
copying.  The final distance to the appropriate endpoint was below
\(6.75\times10^{-14}\) for all samples.

This upgrades the numerical statement to the full covariant cone: any channel
whose diagonal append law is not exact copy enters the uniform basin.

## Operational effect

The selector is not producing a hidden quantum fixed point.  It is ordinary
which-branch decoherence:

- Haar flows from terminal Hesse response \(0\) to the classical value
  \(1/27\).
- The phase-twisted kernel flows from \(3/16\) to \(1/27\).
- The contrast complement flows from \(3/8\) to \(1/27\).
- Every non-copying kernel's boundary-output mutual information tends to zero.
- Copy retains \(\log_2 9\) bits of classical correlation but its Hesse response
  also becomes \(1/27\) after dephasing.

So causal branching has generated a genuine beta function, but it selects a
classical local spacetime law.  It does not derive persistent local quantum
dynamics.

## Where the quantum information went

The complete diamond dilation is an isometry; information is transferred, not
destroyed.  Given the visible \((B,k)\), the nine internal pairs \((g,h)\) are
canonically parametrized by

\[
 d=g-h\in\mathbb F_3^2,
\]

because \((k,d,B)\) reconstructs \((g,h)\) uniquely.  This is precisely a
nine-dimensional diamond-fiber or cycle coordinate.  It has the same
\(\mathbb F_3^2\) structure as the incidence-derived cut-flux register and the
Hesse comparison register found earlier.

This suggests a coherent architectural interpretation:

```text
local visible growth       -> universal classical channel
discarded diamond fiber d  -> nonlocal quantum/cycle memory
terminal boundary read     -> possible Hesse comparison of that memory
```

That possibility is not yet established.  The present calculation only proves
local classicalization and identifies the canonical complementary register.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The torsor law and two-step classicalization are finite identities. |
| Observable well-defined | CLEAN | CP, TP, covariance, Choi coherence, mutual information, and terminal effects are operational. |
| Smuggled assumptions | CLEAN WITH SCOPE | Fresh branch environments and homogeneous diamond blocking are the declared Bell-local sewing rule. |
| Physical vs algorithmic | CLEAN | Both branch orders and all affine relabelings are exhausted. |
| Effect size | CLEAN | Both serial marginals reset exactly; all local coherence vanishes after two blocks. |
| Simplest alternative | CLEAN | This is environment-induced which-branch decoherence, not evidence for quantum gravity. |
| Falsifiability | CLEAN | A surviving off-diagonal block, marginal-reset failure, or violation of \(s'=s^2\) would reject the classification. |

## Decisive next gate

Test the complementary diamond channel rather than modifying the successful
local selector:

1. change variables exactly from \((g,h)\) to the visible join \(k\) and
   internal cycle coordinate \(d=g-h\);
2. compute the reduced and conditional channel carried by \(d\);
3. test whether the CP1 phase/Hesse information lost from \((B,k)\) is retained
   in \(d\) in a basis-independent, affine-covariant way; and
4. sew adjacent diamonds to see whether these \(d\) registers glue by the
   already-derived relative-homology/cut-flux maps.

Pass would give a genuinely valuable separation: universal classical causal
growth locally, with quantum information protected in nonlocal homological
memory.  Failure would mean the current durable-record dynamics is simply a
classicalizing theory and needs an additional protected quantum sector.

