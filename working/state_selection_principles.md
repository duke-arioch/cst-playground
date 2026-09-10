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

The all-causet edge-state theorem closes a different question: existence after
a ray is chosen.  The coherent trivial-character/Haar ray tensors naturally
over the immutable Hasse-edge archive of every finite causet and is exactly
projective and refoliation covariant.  Deterministic materialized views remain
projective only under their view-aware recovery channels; forgetting a copied
full incidence view by bare partial trace causes trace distance
`1-9^(-rank B_+)`.  Pure monoidality plus strict independent-translation and
reflection invariance would select the trivial character, but this is an
explicit cosmological-state symmetry principle, not a consequence of law
covariance.  Stochastic payloads and actual outcome records remain outside the
constructed state section.

The rank-one closure-publication theorem now shows that one actual record can
be added consistently once a trigger is declared.  Cylinder probabilities,
spectators and edge-disjoint refoliations close without a final-boundary cap,
and causal `do`-reset differs from boundary conditioning by TV `8/9`.  This
does not select the state: the edge-Haar ray remains supplied data.  Nor does
it select the trigger: closure-copy is a new generative law, while bare CSG
remains on the no-publication branch and whole-history boundary semantics
remains a separate option.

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

## Observer induction is also law/state coupled

D65 finds the same separation in a different guise. Two overlapping support
records admit a nontrivial projective conditional-expectation induction only
relative to a chosen reference state. For uniform `Omega`, centered membership
has overlap eigenvalue `-1/5` and the additive response coefficient runs as
`beta_2=(5/4)beta_1`. A biased-state control changes the induced one-record
marginal by `1/48`. Thus the renormalization belongs to the pair
`(Omega,response law)`, not to the causal carrier alone.

Demanding the same two-sided projectivity for every state forces the classical
geometry response to be scalar. Conversely, retaining a nontrivial
`Omega`-martingale changes conditional realized branches but exactly preserves
the unread geometry marginal for every observer hazard. State selection cannot
therefore be disguised as informational updating: unconditional geometry drive
still requires active publication backreaction or coherent joint dynamics.
See `two_observer_geometry_induction_trilemma_theorem.md`.

D66/C66 keeps that distinction honest. The D65 state-relative martingale can
be supplemented by an active affine drift without violating positivity, but
the exact allowed interval `[-1/24,7/48]` contains both signs and does not
select a value. Duplicate publication rules out observer-event count as the
source. Log atom count of the future event's accessible record algebra is an
idempotent finite candidate, not a state-selection principle and not a
derived geometry law. `Omega` still fixes the martingale component; the new
`delta` remains law data. See `two_observer_geometry_drift_theorem.md`.

D67 then proves that the valuation is additional data too. The first
non-Boolean three-record algebra has seven atoms: Hartley capacity gives
`log2(7)`, minimum binary-generator count gives `3`, and all lower contexts
see both as the same `0,1,2` sequence. Composition and covariance select
neither. A state-weighted entropy could provide a third value but would make
the drift explicitly `Omega`-dependent. The programme should therefore not
describe accessible-context growth as a unique derived source until a
capacity, modularity, or state-relative principle is separately justified.
See `three_observer_record_valuation_nonselection_theorem.md`.

D68/C68 also blocks a hidden state assumption. Commuting local record algebras
may live on a correlated supported carrier, so their number of realized joint
atoms need not multiply even though every local outcome survives. Full
Cartesian support is therefore a factorization condition on the admissible
carrier/state, not Bell locality. If it and tensor extensivity are imposed,
Hartley capacity is uniquely selected; if correlations are allowed, supported
capacity acquires a joint defect. A separate common-future synergy remains
possible in either case. See
`disjoint_record_capacity_additivity_and_synergy_theorem.md`.

D69 shows that this is not merely one more scalar state parameter. The
intrinsic event ledger has separate hidden-cycle, public-access, seam and
common-future interaction coordinates. A cosmological state can change which
joint atoms are supported and hence the signed Hartley interaction, while a
law covector independently chooses which coordinates affect geometry. State
selection and typed-response selection therefore remain distinct even under
the C69 universal-`delta` candidate. See
`intrinsic_typed_event_capacity_potential_theorem.md`.

D70 adds a separate warning: state or record-space multiplicity must not be
used as proposal multiplicity. The nine publication outcomes and nine seam
values are conditional refinements whose probabilities sum back to one fixed
geometry cylinder. Treating them as independent geometry moves manufactures a
factor-nine response. A cosmological state may set their conditional
distribution, but it does not thereby select the causal closure-to-transport
odds or the scheduler. See
`stratified_typed_growth_normalization_theorem.md`.

D71 further separates causal access from invariant topology. Ambient cycle
rank can change through a connection outside the newborn's precursor, so a
positive scalar rank-only growth weight is not Bell local unless constant on
the full precursor domain. Precursor-local capacity is already C53, while its
normalization still requires the data classified in D48. Neither a topology
count nor an independent holding-time choice supplies a selected state or
law. See `overlap_capacity_locality_and_clock_obstruction.md`.
