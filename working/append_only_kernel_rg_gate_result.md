# Append-only kernel RG gate

## Verdict

The surviving affine-covariant CP1 kernel family is exactly closed under the
smallest serial blocking operation.  A genuine universality mechanism exists,
but its phase portrait depends on how the unpublished internal event is treated.

- If its provenance record is durable and traced, every non-copying classical
  kernel flows to the uniform/Haar kernel.
- If it is coherently erased and the chosen fold outcome is conditioned on,
  there are two attractive projective phases: Haar and a contrast-complement
  phase.  They are separated by a phase-doubling unit circle containing the
  exact-copy kernel.

Thus blocking narrows the coupling freedom, but it does **not** yet select a
unique quantum universe.  The remaining question is whether a physical,
trace-preserving coarse-graining of the hidden record destroys or preserves the
second coherent basin.

## Minimal conserved block

Two incidence-conserving triples share one internal register:

\[
 (x,y,-x-y),\qquad (y,z,-y-z),\qquad x,y,z\in K=\mathbb F_3^2.
\]

After hiding \(y\), the effective boundary kernel runs from \(x\) to \(z\).
The exhaustive census contains 729 microscopic paths and has maximum incidence
residual zero.  Blocking therefore respects the already-established conserved
decoration sector; no new kinematic states are inserted by hand.

## Exact coherent flow

Write the normalized two-orbit amplitude kernel as

\[
 A=(u-w)I+wJ,\qquad w=\frac{v}{\sqrt 8},\qquad |u|^2+|v|^2=1.
\]

A normalized uniform fold of the internal register gives the conditional
branch \(A\mapsto A^2\), followed by row normalization:

\[
 u_{\rm raw}=u^2+8w^2,\qquad
 w_{\rm raw}=2uw+7w^2.
\]

In the uniform and contrast eigenspaces,

\[
 \lambda_+=u+8w,\qquad \lambda_-=u-w,
 \qquad r=\frac{\lambda_-}{\lambda_+},
\]

so the entire nonlinear flow reduces exactly to

\[
 r' = r^2.
\]

The direct matrix-squaring residual is \(8.69\times10^{-16}\), the homogeneous
projective residual for \(r'=r^2\) is \(4.48\times10^{-16}\), and affine
covariance remains exact.

| Projective fixed phase | Coordinate | Stability | Fold success | Terminal Hesse response |
|---|---:|---|---:|---:|
| Haar/uniform | \(r=0\) | superattracting | \(1\) | \(0\) |
| exact copy | \(r=1\) | repelling separatrix | \(1/9\) | \(1/3\) |
| contrast complement | \(r=\infty\) | superattracting | \(1/8\) | \(3/8\) |

The exact basins are:

- \(|r|<1\): Haar;
- \(|r|>1\): contrast complement;
- \(|r|=1\): phase-doubling separatrix, \(r=e^{i\theta}\mapsto e^{2i\theta}\).

Representative iterations agree with the exact classification.  The
all-distinct kernel and generic real and phase-twisted kernels approach Haar;
a contrast-dominated perturbation approaches the complement phase.  The Hesse
instrument distinguishes the two limits, so the second basin is not merely a
normalization convention.

The qualification is essential: this fold is a **conditional CP branch**.  Its
success is one only at Haar and can be as small as \(1/9\).  Iterating the
normalized successful branch without retaining the failures would silently
postselect the history and cannot yet be called deterministic causal-set
dynamics.

## Exact durable-record flow

When the internal event leaves an orthogonal, durable provenance record and is
traced, amplitudes do not interfere.  Let the stochastic kernel have diagonal
probability \(\alpha\) and equal off-diagonal probabilities
\((1-\alpha)/8\).  Its contrast coordinate is

\[
 s=\frac{9\alpha-1}{8}.
\]

Ordinary composition \(P\mapsto P^2\) gives

\[
 s'=s^2,\qquad
 \alpha'=\frac{1+8s^2}{9}.
\]

The formula residual is \(1.11\times10^{-16}\).  Uniform
\(\alpha=1/9\) is superattracting; exact copying \(\alpha=1\) is a repelling
endpoint.  Every \(0\leq\alpha<1\) flows to uniform.  For example,
\(\alpha=0.7\) reaches numerical uniformity within six binary blockings.

## What this adds to the architecture

This is the first exact coarse-graining result for the append-like construction:
the incidence law survives composition, the two-orbit kernel family closes, and
the apparent continuum of microscopic couplings collapses into a small phase
portrait governed by spectral dominance.

It also identifies the missing physical datum.  CST, incidence conservation,
affine covariance, and the terminal instrument do not by themselves decide
whether an internal event is coherently erasable or leaves durable provenance.
That choice changes the infrared phase structure.  The database-log/CRDT
intuition therefore remains useful in a precise way: durable append provenance
is not decorative bookkeeping; it changes which interference terms survive
coarse-graining.

## Premortem and scope

- The flow equations are analytic matrix identities; iteration is only an
  illustration, not numerical evidence for them.
- The simplest explanation is ordinary eigenvalue dominance under powers, not
  an emergent-gravity claim.
- Coherent erasure and durable trace are alternative added coarse-graining
  channels, not consequences already derived from CST.
- The calculation is a serial two-block toy model, not a spacetime continuum
  limit.
- Closure would have failed if blocking generated a third orbit amplitude,
  non-scalar boundary normalization, or a violation of spectral squaring; none
  occurs here.

## Decisive next gate

Replace the postselected coherent fold by a complete, trace-preserving
coarse-graining instrument that retains both the uniform-fold outcome and its
orthogonal failure syndrome.  Then iterate the resulting channel on the full
affine-covariant CP cone.

The discriminator is sharp:

1. If the unconditioned channel drives all non-copying inputs to Haar, durable
   append provenance supplies a robust universality mechanism.
2. If a contrast phase remains as a stable operational sector, the model has a
   genuine phase choice that requires an additional principle or cosmological
   initial condition.
3. If the CP1 family no longer closes once failures are kept, the elegant
   \(r\mapsto r^2\) result is a postselection artifact rather than the physical
   RG.

