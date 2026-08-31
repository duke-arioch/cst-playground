# All-depth no-publication theorem for holonomy-blind append dynamics

## Purpose

The finite trigger gate found no Wilson information in one or two future
fragments. This theorem decides whether a larger or deeper scan of the same
dynamics could change that conclusion.

It cannot, provided the channel-level hypothesis actually certified by the
bare model remains true:

\[
\mathcal E=\operatorname{id}_h\otimes\Phi.
\]

Equal visible transition probabilities are not sufficient for the theorem.
An `h`-dependent hidden phase can preserve every coarse probability while
creating a perfect record. The tensor-channel factorization is the
load-bearing condition.

## Setup

Let `H_h` be a durable holonomy carrier and `A_n` the complete non-holonomy
Markov/archive state at depth `n`. The carrier can be one retained Wilson
sector inside a larger, growing `H^1` ledger. Let `F_n` denote newly produced
future fragments.

For every public history `y` and next outcome `a`, assume the selective append
map has Kraus operators

\[
I_h\otimes K^{(n)}_{a\alpha|y}.
\]

Equivalently, the complete adaptive instrument acts trivially on `H_h` and
depends on the previous public history but not on `h`.

For record genesis, impose a cut before the process begins. “No pre-existing
record” means the conditional non-holonomy state is the same for every `h`:

\[
\sigma_{A_0|h}=\sigma_{A_0}.
\]

This excludes the original holonomy carrier itself from every alleged future
fragment.

## The theorem

### 1. Factorization is closed at every depth

Products satisfy

\[
(I_h\otimes\Phi_2)(I_h\otimes\Phi_1)
=I_h\otimes(\Phi_2\Phi_1).
\]

Convex mixtures, public-history conditioning, and classical coarse-graining
also retain the identity factor. Therefore every finite adaptive process has
the form

\[
\mathcal E_{0:n}=\operatorname{id}_h\otimes\Phi_{0:n}.
\]

Two disjoint append maps commute up to their canonical tensor swap, so changing
their natural order cannot evade the result. Refoliation changes only the
presentation of `Phi_{0:n}`.

### 2. No new fragment can acquire an h record

Under the no-record initial condition,

\[
\rho_{F_{0:n}|h}=\Phi_{0:n}(\sigma_{A_0})
\]

is independent of `h`. Hence every collection of disjoint future fragments
has

\[
\chi(h:F_{0:n})=I(h:F_{0:n})=0,
\]

pairwise trace distance zero, and pairwise fidelity one. No number of readers,
adaptive branches, or later coarse-grainings changes this.

### 3. The reduced holonomy source cannot dephase

For every joint input state, including an entangled one, trace preservation on
the non-holonomy factor gives

\[
\operatorname{tr}_{A'}
[(\operatorname{id}_h\otimes\Phi)(\rho_{hA})]
=\operatorname{tr}_A\rho_{hA}.
\]

Thus the reduced `h` density operator is unchanged. In particular, a coherent
holonomy source cannot be dephased by a genuinely factorized append process.

Selective conditioning could steer `h` only when `A_0` already contains an
`h` correlation. That is revelation of an earlier record, not its genesis.

### 4. Pre-existing information can only be transported

If the initial archive contains some record, a later `h`-blind channel may move
or expose it. Data processing gives

\[
I(h:F)\le I(h:A_0).
\]

When the right side is zero, the left side remains zero. When it is nonzero,
later accessibility does not show that the current transition created the
record.

Similarly, a future region containing the original `H_h` carrier can read `h`
directly. Two such regions overlap on the source and are not disjoint copies.

### 5. Converse diagnostic

If a genuinely new disjoint fragment acquires positive information about `h`,
or if the reduced `h` source dephases, at least one of the following must be
true:

1. some transition channel depends on or couples to `h`;
2. the cut already contained an `h`-correlated boundary/archive state; or
3. the alleged fragment includes or shares the source carrier.

Only the first is dynamical record genesis. The second is a boundary/state
condition, and the third is shared access.

## Why equal probabilities are not enough

Let a qutrit environment begin in

\[
|+\rangle=\frac1{\sqrt3}\sum_j|j\rangle
\]

and apply the controlled phase

\[
U=\sum_h|h\rangle\langle h|\otimes Z^h.
\]

The three environment states `Z^h|+>` are orthogonal. The environment therefore
contains `ln 3` nats about `h`, and tracing it fully dephases the source. Yet a
coarse geometry instrument with one outcome has probability one for every
`h`.

Thus “the visible CSG probabilities do not depend on `h`” does not prove the
theorem. One must know that the **whole channel**, including hidden archives
and phases, factors. The outcome-resolved archive construction and the
public-Weyl/Wilson independence gate provide exactly that stronger certificate
for the current bare model.

## Application to the current CST architecture

After a Wilson sector becomes durable, bare CSG acts only on causal geometry
and the existing public-Weyl leaf acts on its independent qutrit/archive
carrier. The retained Wilson factor is untouched:

```text
bare append step = I_Wilson tensor Phi_(geometry, public-H, archive).
```

The class is closed under the model's append composition, archive blocking,
adaptive public histories, and disjoint refoliations. Therefore the finite
zero-information result is not a low-depth accident:

> No larger scan of the unchanged bare CSG plus public-leaf dynamics can
> produce a public Wilson record.

The free Wilson-conditioned response and the sharp closure copy both escape
the theorem because they introduce an `h`-dependent channel. Their legality
can be studied, but their presence cannot be derived by waiting longer inside
the factorized model.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Tensor closure, no-signalling, and data processing prove the all-depth result. |
| 2. Observable well-defined | CLEAN | New disjoint fragments exclude the source; record information and source coherence are audited separately. |
| 3. Smuggled assumptions | CLEAN | Channel factorization and no initial record are explicit hypotheses. |
| 4. Physical vs artifact | CLEAN | The theorem is invariant under depth, adaptation, mixtures, and refoliation. |
| 5. Effect size | CLEAN | The forbidden information increase is exactly zero; the hidden-phase control carries `ln 3`. |
| 6. Simplest alternative | CLEAN | Pre-existing records and shared-source reads are transport/access, not genesis. |
| 7. Falsifiability | CLEAN | Any new information or changed reduced `h` under a truly factorized channel would reject it. |

