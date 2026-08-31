# State-selection principles after the incidence-tower classification

## Fixed result

The diagonal `Z3` incidence-state selector funnel is closed under the tested
kinematic inputs:

```text
fusion + positivity + Bell locality + causal covariance
+ common-context restriction + projective top deletion
```

These inputs classify, but do not select, the reflection-state ratio `x/q`.
On the full `K_(N+1,3)` parallel-top tower, every invariant one-row law has an
exact iid projective extension.  All projective exchangeable diagonal states
are de Finetti mixtures

```text
P_N = integral mu^tensor N dLambda(mu),
```

where `Lambda` is invariant under the induced middle-permutation and charge-
conjugation action.  `Lambda` and `x/q` are state data, not unfixed pieces of
the bulk composition law.

## The three honest choices

### 1. Maximum record entropy

Choose the Shannon-entropy maximizer relative to counting/Haar measure on the
diagonal `H1` records, with no additional dynamical constraints.  Then

```text
P_N(record)=9^(-N),
p0=1/3,
x/q=1.
```

This is exact and projectively stable.  Its price is the entropy principle and
its reference measure.  It is a zero-extra-constraint maximum-caliber
specialization, not yet a derivation from the probability of complete growth
histories.

### 2. Primitive reflection-positive transfer

**Closed with the current certified maps.**  Cone contraction, schedule use,
and ancestral append transport are identity on the holonomy probabilities;
conjugation averaging fixes the full reflection segment; fusion retains its
evaluation parameters; and the incidence heat candidate failed its growth-
kernel gate.

There is a reference-state circularity theorem.  For every strictly positive
reflection state `pi` and `0<epsilon<=1`,

```text
K=(1-epsilon)I+epsilon 1 pi
```

is primitive, reversible, and reflection-positive in the `pi` metric, with
unique stationary state `pi`.  Counting-metric reflection positivity selects
Haar and `x/q=1`, but adopting that metric is the same state-principle choice
as adopting the counting/Haar prior in maximum record entropy.

The earlier fork/join uniform attractor assumes fresh independent branches.
Allowed common-latent projective states preserve arbitrary reflection
marginals through the same join.  Independence therefore cannot be imported
as a derived selector.

### 3. Cosmological boundary data

Retain `Lambda` (or a restricted finite-parameter subfamily) as the universe's
boundary/evaluation state.  The bulk laws remain fixed while one global state
is free.  Reflection positivity constrains admissibility but need not select a
unique point.

This is not failure of the program.  It is the familiar laws-plus-state shape
of quantum theory, made precise in the toy architecture.  Predictivity then
requires either observational inference of the state or a deliberately added
cosmological-state proposal.

The fresh-publication comb theorem prices how much can be moved into this
state. A hidden cosmological `lambda` gives a valid causal realization of one
sharp closure record and survives every intervention on the visible pointer.
But if `N` fresh `F3^2` closures are independently and sharply published by a
deterministic primordial tape, entropy requires tape dimension at least
`9^N`. Fixed finite memory has zero asymptotic fact entropy rate; the
nine-state control instead produces maximal cross-cycle mutual information.
Thus “one free state” remains honest, but an all-history state that replaces
ongoing publication dynamics is an unbounded information resource, not a
costless reparameterization. Finite primordial information plus positive
fresh-fact entropy requires a generative closure transition.

The all-rank joint-birth theorem strengthens the nonselection result. For any
strictly positive projective `Omega`, its conditional disintegrations define
normalized births and telescope across every refoliation square. Uniform/Haar
fiber weights are therefore a valid counting-measure choice, not a consequence
of functoriality. Flat phase potentials remain compatible data as well. State
selection must add information beyond composition, locality, and overlap
descent.

## Decision rule

Do not run another finite covariance or positivity carrier to select `x/q`.
Such gates may classify new relational sectors, but the product section proves
they cannot decide the parallel-top projective marginal by themselves.

The canonical transfer test has now been run and option 2 failed with the
present maps.  Choose explicitly between option 1 and option 3.  Reopening the
transfer route requires genuinely new dynamics that fixes both the primitive
kernel and its reflection metric independently of the desired state.

Machine certificate:
`support_parallel_top_projective_limit_state_gate.py` and
`support_canonical_reflection_transfer_selection_gate.py`, with their
JSON/result artifacts, together with
`support_fresh_publication_causal_comb_memory_gate.py` for the publication
memory bound, and `support_all_rank_joint_birth_seam_functor_gate.py` for the
all-rank projective-disintegration nonselection theorem.

## Compatibility with the backreaction law

State nonselection does not mean every state can be paired with every fixed
retirement law.  If `r=x/q=(1-t)/(2t)` comes from the one-cycle cosmological
state and `q0=a(0)` is the law's neutral fusion-survival scale, the three
survival values are `(q0,rq0,r^2q0)`.  Strict probabilities require

```text
0<t<1,
0<q0<min(1,r^-2).
```

Equivalently, fixed `q0` requires
`t>sqrt(q0)/(2+sqrt(q0))`.  This is a compatibility restriction, not a unique
state principle.  Scaling `q0` separately for each state restores every
interior ratio but makes the law timescale depend on the state.

The generic equality face is only a loss of uniform ellipticity, but its
closure endpoint is dynamically singular.  Along
`sqrt(q0)=1-epsilon`, `t=sqrt(q0)/(2+sqrt(q0))`, the bounded-front retirement
activity is `(4/3)epsilon+O(epsilon^2)` and the active mean mass diverges as
`K/epsilon`.  The finite-size order parameter `E[Q]/E[M^2]` follows the
mean-field crossover `1/(1+4K epsilon/3)` to the tested accuracy.  This does
not select the state: it identifies what happens when the law/state pair is
tuned to the cone's closure endpoint.  Nor does it yet provide a spacetime
continuum; its immediate effect is condensation into macroscopic active
blocks.  See `support_law_state_endpoint_mass_scaling_gate_result.md`.
