# Causal-comb source-allocation theorem for fresh publication

## Result in one sentence

A global publication state can be realized by a causal hidden-memory comb, so
visible record interventions do not by themselves distinguish state from law;
the distinction reappears as an exact resource theorem: `N` independent sharp
`F3^2` publications require either `9^N` deterministic primordial memory
states or a transition law that generates fresh correlated holonomy/record
pairs.

## One-closure causal comb

Let `x` be the input state of a visible pointer immediately before a fresh
rank-two closure. Let

\[
h,R\in F_3^2,
\qquad |F_3^2|=9.
\]

Consider the conditional process

\[
B(h,R\mid x)=\frac19\delta_{R,h}.
\]

It is normalized for every intervention `x`, and its holonomy marginal is
uniform and independent of `x`. It therefore defines a classical causal comb.
It has two exactly equivalent visible realizations.

### Fresh joint birth

The closure transition emits `h` and `R` together from one new source. There
is no pre-existing `h` input for the pointer channel to read:

\[
\mathrm{vac}\longmapsto(h,R=h).
\]

This is dynamical record genesis, but it is more primitive than a later
controlled copy. Relative to the preclosure cut, holonomy and record
co-emerge.

### Primordial hidden tape

Let a cosmological memory carry `lambda in F3^2`, uniformly. The deterministic
comb

\[
T(h,R,\lambda\mid x)
=\frac19\delta_{h,\lambda}\delta_{R,\lambda}
\]

has the same visible marginal `B`. Conditional on `lambda`,

\[
I(h:R\mid\lambda)=0;
\]

the visible correlation is entirely a common-cause correlation. Resetting the
visible pointer cannot touch it. Only an intervention on the hidden
cosmological memory distinguishes the models, changing the uniform holonomy
marginal to a delta by total variation `8/9` and removing the record entropy.

Thus the diagonal global `Omega` of the fresh-cycle gate does admit a causal
realization. Projectivity alone did not specify that realization, but causal
normalization does not forbid it.

## Why this does not violate the h-blind no-publication theorem

The earlier theorem assumes a durable source factor already exists and every
later map has form

\[
I_h\otimes\Phi.
\]

Neither realization above satisfies that premise at the birth cut:

- joint birth creates the `h` factor and `R` together;
- hidden tape correlates both outputs with a past `lambda`.

After `h` has been born, genuinely factorized later dynamics still cannot
create additional records. The new result identifies a birth-time escape, not
a counterexample to the all-depth theorem.

## Deterministic primordial-memory theorem

Let a primordial variable `Lambda` have `D` possible states. Suppose the first
`N` published holonomies are deterministic functions of it and no transition
introduces new stochastic or coherent generative input. Then

\[
H(h_1,\ldots,h_N)\le H(\Lambda)\le\ln D.
\]

For independent uniform `F3^2` holonomies,

\[
H(h_1,\ldots,h_N)=N\ln9,
\]

so necessarily

\[
D\ge9^N.
\]

Equivalently, a fixed finite deterministic boundary memory has zero
asymptotic output entropy rate. Positive fresh-fact entropy rate requires one
of two resources:

1. an unbounded primordial boundary tape; or
2. a transition law that supplies fresh joint-birth coherence/randomness.

The nine-state common-latent tower is the exact low-memory control. It works at
every depth only because every full-support output is a bijection of the same
`lambda`. Hence any pair of closures has mutual information `ln 9`. In the
identity presentation all holonomies are equal with probability one, whereas
independent closures agree with probability `1/9`.

This produces a physical discriminator without access to the hidden memory:
measure cross-closure entropy rate and correlations. A finite primordial
latent predicts order-one long-range dependence; independent ongoing facts
price exponential initial information.

## Quantum strengthening

The joint-birth isometry

\[
|0\rangle\longmapsto
|\Phi_9\rangle
=\frac13\sum_{h\in F_3^2}|h\rangle_H|h\rangle_R
\]

is normalized and invariant under simultaneous affine label permutations. Its
joint purity is one. Dephasing gives the classical hidden-tape state with the
same record probabilities and purity `1/9`, so joint coherent observables can
distinguish a classical tape.

A coherent primordial tape closes that loophole for one birth: transferring
`|+>_Lambda` isometrically to `|Phi_9>` gives the identical state. But `N`
independent coherent tape factors again require Hilbert dimension `9^N`.
Coherence changes the presentation, not the scaling price.

## Revised publication trilemma

The dynamical branch should now be stated more broadly:

```text
dynamical genesis
    later controlled copy of an existing h
    OR joint birth of h and its record at cycle closure

primordial state
    accessible record transported from the cut
    OR inaccessible cosmological tape/common cause

shared source access
    no new record
```

The real law/state question is where the theory places its **generative
capacity**. Fixed finite boundary memory plus positive ongoing fact entropy
forces generation into the transition law. An unrestricted Hartle--Hawking
state can move all of it to an infinite boundary tape, but that is an explicit
cosmological resource rather than a free equivalence.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Comb normalization and the log-dimension bound are identities. |
| 2. Observable well-defined | CLEAN | Mutual information, entropy rate, cross-cycle correlation, and intervention TV are intrinsic. |
| 3. Smuggled assumptions | CLEAN | Visible archive, inaccessible memory, and fresh transition input are separately priced. |
| 4. Physical vs artifact | CLEAN | Disjoint closure order is checked; no step label defines the tape. |
| 5. Effect size | CLEAN | `ln 9`, `8/9`, and `9^N` are exact. |
| 6. Simplest alternative | CLEAN | The hidden common-cause comb is constructed explicitly. |
| 7. Falsifiability | CLEAN | A fixed finite deterministic memory producing iid nine-valued outputs for arbitrary `N` would refute the theorem. |

