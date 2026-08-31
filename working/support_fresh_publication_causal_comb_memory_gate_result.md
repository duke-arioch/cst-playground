# Fresh-publication causal-comb/memory gate: result

## Decision

**PASS. The global publication state admits a causal comb, but the law/state
equivalence has an exact memory cost.**

The visible fresh-publication process

\[
P(h,R\mid x)=\frac19\delta_{R,h}
\]

is normalized for every pointer intervention `x`. Both its fresh joint-birth
realization and its hidden cosmological-tape realization have zero causal
normalization residual and identical visible process tensors.

Therefore visible-pointer reset does **not** distinguish a publication law
from an inaccessible common cause. The earlier expectation that every global
`Omega` realization would fail causal-comb normalization is rejected.

## Exact controls

- Record information is `ln(9)=2.197224577336` nats.
- Conditional on the hidden `lambda`, `I(h:R|lambda)=0`: the record is a pure
  common-cause correlation.
- Erasing the hidden memory, if it were accessible, removes the record and
  changes the holonomy marginal from uniform to a delta by TV `8/9`.
- Two disjoint closures commute exactly in both the joint-birth and product
  tape realizations.

## Memory theorem

For deterministic state-only production,

\[
H(h_1,\ldots,h_N)\le\ln D.
\]

Independent uniform nine-valued publications require

\[
D\ge9^N.
\]

The explicit scan through eight closures reaches minimum tape dimension
`9^8=43,046,721`. A fixed nine-state latent can persist at all depths only with
maximal deterministic cross-cycle dependence: the displayed tower has
equality probability one and mutual information `ln 9`, versus equality
probability `1/9` and zero mutual information for independent births.

Thus positive ongoing fact entropy requires either an unbounded primordial
tape or a transition that generates fresh correlated pairs.

## Birth-time mechanism

The coherent isometry

\[
|0\rangle\mapsto 3^{-1}\sum_h|h,h\rangle
\]

passes normalization and affine-`F3^2` covariance exactly. It creates the
holonomy and record together, so it is not an `h`-controlled channel acting
after `h` already exists. This is a genuine birth-time escape from the input
hypothesis of the `I_h tensor Phi` theorem, not a violation of that theorem.

The coherent joint state has purity one; the classical tape mixture has purity
`1/9` with identical record diagonals. A coherent nine-dimensional tape can
match one joint birth exactly, but `N` independent coherent factors inherit
the same `9^N` boundary-dimension cost.

## Consequence

The law/state fork is a resource-allocation theorem:

```text
finite primordial information + positive ongoing fact entropy
    => a generative closure transition is required

no generative closure transition + independent ongoing facts
    => the boundary state must contain an unbounded tape

fixed finite primordial memory
    => zero entropy rate and detectable long-range correlations
```

The dynamical option now includes both later controlled copy and co-emergent
holonomy/record joint birth.

## Reproduction

```powershell
python working\support_fresh_publication_causal_comb_memory_gate.py
```

- Proof: `fresh_publication_causal_comb_memory_theorem.md`
- Machine ledger: `support_fresh_publication_causal_comb_memory_gate.json`

