# Fresh-cycle law/state/intervention classification

## Question

Can a cycle first closed after a chosen cut distinguish dynamical publication
from publication supplied by a cosmological state?

The answer has two layers:

1. **Yes** for a causally prepared state on the algebra present at the cut.
2. **No from passive statistics alone** for a whole-history projective
   `Omega`; an intervention rule is then additional structure.

This distinction is necessary because “boundary state” has been used for both
objects in the programme.

## Fresh theta carrier

Before its final top is born, the theta support is the four-vertex tree with
three edges from one bottom to three incomparable middles. Its cycle rank is
zero. Adding the top and its three Hasse edges produces `K(2,3)`, with

\[
\beta_1=6-5+1=2.
\]

Over `F3`, the newborn holonomy is therefore

\[
h'\in F_3^2,
\qquad |F_3^2|=9.
\]

No coordinate representing this cycle existed in the parent graph.

## The causal-cut theorem

Let `A0` be the complete physical archive algebra at the cut and suppose
causal freshness means

\[
\rho_{h'A_0}=\rho_{h'}\otimes\rho_{A_0}.
\]

Let every transition from `A0` to a new reader `R` be `h'` blind. Then data
processing gives

\[
I(h':R)\le I(h':A_0)=0.
\]

A complete `h'`-blind reset of `A0` preserves this conclusion. Conversely,
the closure-copy map

\[
|h'\rangle|0\rangle_R\longmapsto|h'\rangle|h'\rangle_R
\]

produces

\[
I(h':R)=\ln 9
\]

for the uniform state and dephases the source if the reader is traced. Thus a
fresh closure exactly distinguishes a new `h'`-dependent law from transport
through the current cut.

If `A0` already contains a common latent record of `h'`, an `h'`-blind read can
reveal `ln 9`; a complete reset reduces that information to zero. This is the
explicit transport control.

## Why a global projective Omega evades the premise

A whole-history state may assign the future pair `(h'_i,R_i)` jointly even
though neither variable belongs to the algebra at an earlier cut. For every
number `N` of future closures, define

\[
\Omega_N^{\rm iid}
=9^{-N}\prod_{i=1}^N\delta_{R_i,h'_i}.
\]

These states are positive, normalized, exchangeable, affine-`F3^2`
covariant, and projectively consistent under deletion of the last pair. Each
future record contains `ln 9` about its fresh holonomy. A second exact tower is
the common-latent family

\[
\Omega_N^{\rm latent}
=\frac19\sum_{\lambda\in F_3^2}
\prod_i\delta_{h'_i,\lambda}\delta_{R_i,\lambda}.
\]

It has the same one-closure publication but order-one correlations between
different closures. Both towers exist at every finite `N` by their displayed
formulae. Resetting an independent current archive `A0` does not change their
future `(h',R)` marginal, because the correlation was never transported
through `A0`.

Therefore the assertion “a boundary state has never met a fresh holonomy” is
true for a causally prepared cut state but false for a state over complete
histories. Projective consistency alone does not choose between them.

The subsequent causal-comb gate sharpens this sentence: the static `Omega`
does not itself define a process, but it **does admit** a causal hidden-memory
realization. What remains unselected is which realization—and where its
generative memory—is physical.

## Passive equality is not operational equality

For one closure, the post-copy classical joint law and the diagonal global
state are identical:

\[
P(h',R)=\frac19\delta_{R,h'}.
\]

But a surgical intervention and a boundary condition differ. Under
`do(R=0)`,

\[
P^{\rm do}(h',R)=\frac19\delta_{R,0};
\]

the holonomy remains uniform and `I(h':R)=0`. Conditioning the global state on
`R=0` instead forces `h'=0`, changing its marginal from uniform to a delta
distribution by total variation `8/9`.

Consequently a whole-history `Omega` is not by itself an operational theory.
It must be supplemented by either:

- a causal process/intervention rule, in which case the `h`-blind no-go
  applies and ongoing publication needs an `h`-dependent law; or
- a final-boundary reconditioning rule, in which case future classical facts
  may be primordial correlations and law/state underdetermination survives.

## Classification

```text
closure-copy law
    causal process: yes
    passive fresh record: ln 9
    survives blank preclosure pointer: yes

transport through current cut
    causal process: yes
    passive fresh record after complete cut reset: 0

whole-history projective Omega
    causal process: not supplied by projectivity alone
    passive fresh record: ln 9 is possible at every depth
    response to interventions: requires an additional semantic rule
```

The fresh-cycle test therefore sharpens rather than erases the law/state fork.
It locates the remaining choice at the level of **causal process state versus
whole-history boundary semantics**.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Finite identities give `0`, `ln 9`, and `8/9`; no fit is needed. |
| 2. Observable well-defined | CLEAN | The reader excludes the source and is measured by mutual information. |
| 3. Smuggled assumptions | CLEAN | Causal-cut and global-`Omega` meanings of state are separate arms. |
| 4. Physical vs artifact | CLEAN | The theta rank jump and intervention order are intrinsic. |
| 5. Effect size | CLEAN | All discriminants are exact and order one. |
| 6. Simplest alternative | CLEAN | Accessible common-latent transport and direct future correlation are explicit controls. |
| 7. Falsifiability | CLEAN | A causal `h'`-blind process producing a post-reset record would falsify the causal theorem. |
