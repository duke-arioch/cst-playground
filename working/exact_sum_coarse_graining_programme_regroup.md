# Programme regroup: exact-sum coarse graining and the cosmological state

Current destination and work-package contract:
[runnable tiny-universe roadmap](runnable_tiny_universe_roadmap.md).
The sections below retain the historical research decisions; later updates
are appended at the end.

## Decision

The recent blocking line has reached a stopping theorem.

> Exact decorated addition, trace preservation, and translation covariance do
> not turn the certified finite-heat append state into a pure coherent coarse
> state.  Coherent Haar remains an allowed exceptional boundary ray, but it is
> not selected by those laws.

This is now part of the finite programme passport as D43--D44.  It does not
make the model quantum gravity, and it does not elevate the exploratory RG
trajectory itself into a programme claim.

## What is newly derived

### D43: general exact-sum channel contract

For every finite abelian decoration group, a deterministic CPTP channel that
sends `(x,y)` to `x+y` has the Stinespring form

\[
|x,y\rangle\longmapsto|x+y\rangle|e_{x,y}\rangle.
\]

The records associated with the different decompositions of one sum must be
orthogonal.  Consequently:

- the environment has dimension at least `|G|`;
- all such channels have the same classical-convolution output diagonal;
- their remaining freedom is the cross-sum Gram matrix of provenance records;
- a pure coarse output occurs exactly when the conditional environment vectors
  for all sums are collinear.

This is an all-finite algebraic contract.  It classifies a mechanism; it does
not select a channel or state.

### D44: complete covariant `F3^2` finite-heat obstruction

Translation covariance makes the Gram kernel a positive-definite difference
kernel.  Bochner expansion gives nonnegative weights

\[
g(u,v)=\sum_{k,l}w_{k,l}\chi_k(u)\chi_l(v),
\qquad\sum_kw_{k,l}=1/9.
\]

The full channel space is a product of nine 8-simplices with `9^9` extreme
points.  This is the complete covariant cone, not a scan of selected channels.

For the certified finite-heat amplitude:

```text
nonzero relative Fourier sectors       9/9
normalized magnitude-profile rank      4
smallest character-alignment defect     0.732636161568
full-cone purity upper bound             0.922460661278
heralded/TP diagonal TV mismatch         0.064177967214
```

Therefore no covariant exact-sum CPTP environment can produce any pure coarse
state from this finite heat input.

## Why Haar is different

For the coherent Haar product, all eight nontrivial relative Fourier sectors
vanish.  The environment-collinearity requirement is then vacuous outside the
single surviving ray, and minimal relative-record channels can fix coherent
Haar exactly.

This makes Haar structurally distinguished but not dynamically selected.  The
difference is essential:

```text
permitted by the channel algebra     YES
attractive after selected folding    YES, conditionally
produced by unconditioned TP blocking NO for finite heat
selected by CST/conservation          NO
```

## What changes in the programme

The state/law division becomes sharper, not weaker.

- Durable provenance is no longer merely an implementation preference.  Exact
  reversible addition requires somewhere for decomposition information to go.
- Classical convolution is the unavoidable diagonal coarse dynamics.
- Coherent purity requires a global relation among the retained provenance
  records.
- The existing append and covariance contracts do not impose that relation.
- The coherent zero-character fold remains a legitimate completed-boundary
  outcome, but treating it as deterministic RG would be postselection.

This explains why state freedom repeatedly reappeared in the earlier gates.
It is not just a parameter that the searches failed to fix.  It occupies the
precise degree of freedom—cross-fiber record alignment—that deterministic
exact-sum dynamics leaves open.

## What does not change

- The edge-first `F3^2` decoration and incidence conservation remain intact.
- The escape from the S&S fixed-space no-go remains intact: the model still
  uses changing Hilbert spaces, rectangular append maps, durable records, and
  higher comparison maps.
- The finite Hesse/Weyl comparison and completed-boundary interference results
  remain valid.
- The publication-trigger and all-causet `Omega` problems remain open.
- No continuum metric, manifoldlike limit, graviton sector, or Einstein
  dynamics has been derived.

## Foundational options after the theorem

| Option | What it buys | Price/status |
|---|---|---|
| Keep exact sum, CPTP, and translation covariance | Conserved local decorated growth with honest probabilities | Coherent Haar must be state/boundary data or a selected completed-boundary outcome. |
| Relax trace preservation on a named outcome | The zero-character fold and its rapid conditional Haar attraction | Requires an outcome-selection or conditioning rule; not ordinary dynamics. |
| Relax exact sum | Possible dissipative purification | Alters the conservation law at the core of the programme; no motivation presently exists. |
| Relax translation covariance | A state-aligned environment can be engineered | Inserts a preferred decoration origin/frame and appears physically worse than a boundary state. |
| Add a generative record-selection law | Could make coherent publication ongoing | New physics; must pass Bell locality, DGC/refoliation, and all-causet composition. |

The conservative and presently best-supported choice is the first: retain the
derived laws and acknowledge one cosmological state.  This has the familiar
shape “fixed laws plus a state,” rather than a failed attempt to derive every
boundary condition from kinematics.

## Research stop and next decision

Do not continue scanning alternative sum-channel completions.  The complete
covariant cone is classified for this cell.

Before further geometry or continuum work, the programme should choose one of
two explicit research postures:

1. **State-endpoint posture:** accept coherent Haar/projective `Omega` as the
   remaining cosmological input and work on existence/consistency of one
   all-causet state carrying the certified finite restrictions.
2. **New-law posture:** demand dynamical state preparation and state exactly
   which axiom is relaxed or which new record-selection transition is added.

The first is recommended.  It preserves every derived contract and targets
the actual open problem O1.  The second is legitimate only with an independent
physical principle; another channel ansatz is no longer enough.

### Outcome of the state-endpoint construction

The recommended construction has now been run.  D45 proves that, after the
trivial coherent-character/Haar ray is supplied, its tensor product over the
immutable Hasse-edge archive is projective on every finite causet and extends
to every deterministic materialized view through a composable view-aware
restriction channel.  Bare partial trace of a forgotten recomputed incidence
view fails by exact trace distance `1-9^(-rank B_+)`; this is ordinary record
backaction, not a conservation failure.

O1 is therefore narrowed rather than declared solved.  Core carrier-state
existence and deterministic views are closed conditionally on the ray.  The
ray's selection, stochastic payload instruments, completed-boundary outcomes,
durable measurement records and their all-causet process composition remain
open.  See `all_causet_edge_haar_state_process_theorem.md`.

The first stochastic follow-up has also passed conditionally.  C51 adds one
sharp rank-one closure record with exact cylinder marginalization, spectator
locality, edge-disjoint refoliation and intervention semantics, without a
terminal cap.  It does not remove the remaining choice: the trigger is a new
generative law, not a consequence of the edge-Haar state or bare CSG.  General
overlapping/contextual publication remains open.  See
`rank_one_closure_publication_process_theorem.md`.

## Evidence and status

| Claim | Passport status | Certificate |
|---|---|---|
| Exact-sum Stinespring/Gram normal form | `D43 derived_contract` | `covariant_exact_sum_channel_purity_theorem.md` |
| Full covariant finite-heat purity obstruction | `D44 derived_finite_support` | `support_full_covariant_pure_output_feasibility_gate.json` |
| All-causet edge carrier and deterministic-view restriction | `D45 derived_contract`, conditional on supplied ray | `support_all_causet_edge_haar_state_gate.json` |
| Rank-one stochastic closure publication | `C51 conditional_extension` | `support_rank_one_closure_publication_process_gate.json` |
| Growth-drive and MaxCal nonselection | `D46 derived_contract` | `support_growth_drive_maxcal_nonselection_gate.json` |
| Amplitude fibre-blind lift and record-Gram theorem | `D47 derived_contract` | `support_amplitude_fiber_blind_lift_gate.json` |
| Minimal holonomy-controlled geometry amplitude | `C52 conditional_extension` | `support_minimal_holonomy_controlled_geometry_amplitude_gate.json` |
| Global holonomy-amplitude Doob classification | `D48 derived_contract` | `support_global_holonomy_amplitude_extension_gate.json` |
| Newborn-increment martingale nonselection | `D49 derived_contract` | `support_newborn_increment_martingale_gate.json` |
| Decoration-extension support nonselection | `D50 derived_contract` | `support_decoration_extension_fiber_gate.json` |
| Backreaction-origin effect normal form | `D51 derived_contract` | `support_backreaction_origin_cycle_capacity_gate.json` |
| Finite causal-cycle-capacity access model | `C53 conditional_extension` | `support_backreaction_origin_cycle_capacity_gate.json` |
| Causal-cycle-capacity geometry insufficiency | `D52 derived_contract` | `support_cycle_capacity_geometry_gate.json` |
| Internal-observer location and public-holonomy effect cone | `D53 derived_contract` | `support_observer_geometry_effect_cone_gate.json` |
| Coherent-Haar state selection | `O1 open` / conditional where explicitly supplied | No selection theorem |
| Intrinsic update, clock and branch-law selection | `O4 open` | D46, D48, and D49 close the simplest selection shortcuts |
| Exploratory conditional blocking trajectory | not adopted | `support_coherent_heat_blocking_rg_gate_result.md` |
| Natural relative-character TP iteration | not adopted | `support_relative_character_tp_completion_gate_result.md` |

## Growth drive is now a named open problem

D46 separates four ingredients that were previously easy to blur together:
append existence, event timing, conditional branch choice, and publication.
The rank-one closure instrument addresses publication only after its trigger is
declared. A sequential-growth kernel addresses conditional branch choice only
after append updating is declared. Neither explains the other, and a branch
kernel leaves an arbitrary positive holding rate.

The maximum-caliber shortcut fails analytically. With only a hard legal-path
constraint, maximizing relative path entropy returns the declared reference
measure conditioned on the legal paths. Two relabelling-covariant references
on five-event causets give outputs separated by exact TV
`158707/617967`. Fixed-horizon uniformity is covariant but not projective;
uniform local append choice is projective but not covariant. Finally, two
transitive-percolation parameters are used strictly as comparison witnesses:
both satisfy covariance and projectivity, but their five-event distributions
differ by TV `13133/19683`.

The stationary identity channel on a fixed D45 carrier supplies the other
exact obstruction: present quantum kinematics and the chosen state do not
force an append. CSG is therefore neither rejected nor adopted. It is one
admissible comparison family among others, while intrinsic law selection is
recorded separately as O4. See
`growth_drive_maxcal_nonselection_theorem.md`.

D47 strengthens the same conclusion from probabilities to amplitudes. Every
normalized scalar or operator-valued base append family lifts by tensoring
with the strict D45 Haar preparation maps. The lift preserves every base
normalization and refoliation equation—and every base defect—so the decoration
does not choose an amplitude functor. What publication does change is the
off-diagonal decoherence functional: a retained record supplies a positive
Gram multiplier with unit diagonal, leaving history probabilities fixed while
suppressing interference between distinguishable records. A common
fibre-blind future cap also leaves relative route weights fixed; retrodictive
route selection requires an added path-sensitive record and boundary effect.
See `amplitude_fiber_blind_lift_theorem.md`.

C52 tests the smallest non-spectator replacement without using CSG. On a
completed causal diamond, the inherited `F3^2` holonomy can control a binary
choice between two legal nonisomorphic appends. `GL(2,3)` covariance reduces
the positive nondemolition family to one amplitude vector for `h=0` and one
for `h!=0`; gauge invariance, completeness, spectators, and refoliations do
not force those vectors to coincide. The no-coupling option is therefore false
locally, but the two vectors and their extension to one globally normalized
all-child law remain unselected. Full holonomy translation would restore
fibre blindness, but it is a physical symmetry axiom rather than vertex gauge
redundancy. See
`minimal_holonomy_controlled_geometry_amplitude_classification.md`.

D48 runs the global-extension gate. Directly assigning the C52 orbit
probabilities as total classes among all legal children is normalized and
passes the isolated-spectator odds control, but fails 186 of 576 refoliation
squares in each sector. Positive endpoint-consistent repairs are exactly Doob
transforms by harmonic functions. Finite terminal payoffs repair every square
but make the early law depend on the cap horizon; the minimal inherited-
holonomy exponential is harmonic only at the fibre-blind point. Thus local
backreaction is real, while autonomous globalization requires a nontrivial
intrinsic martingale, evolving control, or other selected structure. See
`global_holonomy_amplitude_doob_boundary_theorem.md`.

D49 tests the simplest intrinsic-martingale escape suggested by D48. For
independent Haar newborn `F3^2` cycle increments, the compressed accumulated-
holonomy chain has only constant harmonic functions. The full retained
increment archive does admit a nonconstant positive `GL(2,3)`-invariant
martingale family, but each member is exactly the Radon--Nikodym derivative
of a freely chosen alternative increment law. Moreover, conditionally
normalizing such a factor inside every geometry branch leaves all geometry
marginals unchanged (exact TV zero for newborn ranks zero, one, and two).
Branch-dependent means can move geometry, but only by supplying the missing
coupling as new law data. See
`newborn_increment_martingale_nonselection_theorem.md`.

D50 tests the remaining bare support-coupling possibility. Every maximal
append with `k` new Hasse edges has exactly `9^k` extensions over each parent
archive assignment, including a canonical all-zero extension. The new-star
incidence map is injective, and normalized Haar gives every geometry branch
total conditional mass one. Thus incidence conservation neither removes a
geometry child nor reweights one. Raw multiplicity does reweight a diamond
control by TV `92/177`, while a supplied nonzero newborn charge excludes
isolated births, but these are respectively an added measure and an added
state/law constraint. See
`decoration_extension_support_nonselection_theorem.md`.

D51 now gives the finite-instrument regroup its normal form. Every classical
geometry branch is controlled by an effect `E_D`; scalar effects are exactly
state blind, conditionally normalized decoration refinements preserve their
supplied geometry marginal, and support exclusion requires either a zero
effect or a state/resource supported in its kernel. Thus the remaining
mechanisms are primitive non-scalar law effects, state/resource access,
boundary conditioning, coherent pre-publication geometry comparison, or a
global-extension obstruction.

C53 tests the smallest distinct access mechanism. An event consumes
`ell=k-c` units, the number of independent cycles it closes inside its own
causal cone, and a finite state resource obeys `R+L=B`. The resulting support
is intrinsic, parent closed, spectator local, and exactly refoliation
invariant. At six events, budgets zero through three retain respectively
3941, 4682, 4813, and 4823 of 4824 natural-labelled causets. This is genuine
support backreaction, but the capacity resource and `B` are declared new
model/state inputs and the construction selects no probabilities. See
`backreaction_origin_normal_form_and_cycle_capacity_theorem.md`.

D52 rejects C53 as a standalone geometry selector. Chains and antichains both
have zero causal-cycle cost at every size, so even `B=0` retains ordering
fractions zero and one, heights one and `n`, and widths `n` and one. The
seven-event census confirms that the filter is active—`B=0` excludes 29,151
of 96,428 natural-labelled causets—yet retains the full extrema. Counting-
measure mean shifts are not predictions because C53 supplies no measure.
Retain the access construction as a conditional counterexample, not as core
physics. See `cycle_capacity_geometry_insufficiency_theorem.md`.

D53 clarifies where observers live and completes the first effect-cone gate.
An internal observer is a causally supported carrier plus a durable record and
the algebra readable in its causal future. For the completed diamond's public
`F3^2` holonomy record, the invariant diagonal algebra is generated by the
zero/nonzero projectors. The six children form five geometry orbits, and the
complete positive normalized readable cone is an eight-dimensional product
of simplices with 25 extreme points, 20 non-scalar. Sector-controlling any two
independently valid growth laws gives a globally consistent non-scalar
instrument; the explicit comparison witness passes normalization,
refoliation and spectator gates and has five-event geometry TV
`13133/19683`. This proves existence, not selection, and does not adopt CSG.
See `observer_location_and_geometry_effect_cone_theorem.md`.

C54 imposes the first genuine overlap constraint on that cone. For the two
theta reads `(a,b)` and `(b,c)` of the `K_(2,4)` public record, requiring the
same literal local operator would force a scalar, but that is stronger than
physical observer compatibility. Conditional on the canonical Haar
restriction, equality on the shared `b` algebra identifies the two local
coefficient pairs, and existence of one positive complete joint binary effect
cuts the D53 unit square to the exact hexagon with vertices
`(0,0),(1/3,0),(1,1/3),(1,1),(2/3,1),(0,2/3)`. The contradictory sharp corners
are excluded, while non-scalar response survives with maximum contrast `2/3`.
Overlap naturality therefore contracts but does not select the law. See
`overlapping_observer_effect_compatibility_theorem.md`.

C55 closes the corresponding five-outcome problem. In orbit-total coordinates
`A,B in Delta_5`, a complete positive joint effect exists exactly when
`sum_i(A_i-2B_i)_+<=1/3`, equivalently when every binary outcome subset passes
C54, and equivalently when `A=(X+2Y)/3`, `B=(Y+2U)/3` for three probability
distributions. The compatible body remains eight-dimensional and has 105
vertices. Only the five fibre-blind vertices survive from D53's 25 sharp
extremes: all 20 sharp non-scalar laws are forbidden. Yet 100 new non-scalar
unsharp vertices remain, with maximum geometry TV `2/3`. Thus overlap forces
softness but still does not select a law. See
`overlapping_observer_multioutcome_effect_theorem.md`.

C56 performs the CP/refoliation test on the actual overlapping-theta carrier
and corrects an important carrier mismatch: `K_(2,4)` has 18 legal appends in
seven `S4` orbits of sizes `(1,1,4,6,4,1,1)`, not the five transported D53
outcomes. It also corrects the alphabet: core `G=F3^2` gives nine values per
overlap coordinate and 729 global record states; the 27-state result is a
scalar-component control. Both seven-outcome bodies have dimension 12 and 301
vertices, 294 non-scalar; all 42 sharp non-scalar laws are excluded. Maximum
geometry TV is `2/3` in the scalar control and `8/9` in the full core. On every one of the
324 two-incomparable-birth squares, however, durable diagonal square-root
instruments refoliate automatically because their Kraus maps commute and
their unread channels preserve the public algebra. A CPTP completion with the
same effects but a record translation fails at finite order defect, proving
nondemolition is load-bearing. Post-publication CP composition therefore adds
no selector; further restriction must be coherent/prepublication or a global
all-intermediate-causet extension condition. See
`actual_carrier_observer_cp_refoliation_theorem.md`.

C57 opens the coherent/prepublication branch while preserving the C56 carrier
correction. The scalar four-line phase frame has five `S4` orbits and reduces
to the Abelian invariant/complement polarization pair, with maximum
postprocessed geometry response `4lambda/9`. The actual direct `F3^2` lift is
`M4 tensor M4`: its diagonal-`S4` commutant is `M2+M3+C+C`, dimension 15.
The 729 phase outcomes form 55 orbits whose sums span a ten-dimensional
noncommutative operator system and generate the full commutant. Their raw
square-root branches fail strict refoliation for every `lambda>0`. The
canonical center expectation restores refoliation and remains informative,
with maximum isotypic-sector TV `(197/486)lambda`, but this still leaves a
family of classical geometry postprocessings. The center becomes physical
only if multiplicity-basis blindness is added; current CST does not yet derive
that gauge principle, and collective quantum interchangers remain outside the
test. See `prepublication_coherent_actual_core_refoliation_theorem.md`.

D54 supplies the missing internal-covariance audit. The 16 characters of
`M4 tensor M4` are faithful but have projective stabilizer of order two inside
`GL(2,3)`: identity and component exchange only. All other 46 chart changes
fail, so the tensor split and C57 center require a physical decoration frame
that the programme has not derived. C57's frame-relative algebra remains
correct, but it cannot be adopted as the intrinsic full core. The regular
729-character representation proves existence of a covariant alternative;
the smallest joint `GL(2,3)`/`S4` carrier is now the sharply posed next
classification. See
`full_core_coherent_gl2_covariance_obstruction_theorem.md`.

D55/C58 close the minimum-carrier classification. The exact joint action on
the six-dimensional holonomy dual is irreducible, its projective cocycle
cohomology vanishes, and its smallest nonzero orbit has 24 rank-one characters
with affine rank six. This is the exact intrinsic minimum. Its permutation
commutant is a five-dimensional Abelian algebra with sector ranks
`1,2,3,6,12`; the canonical holonomy phase frame is complete, jointly
covariant, automatically refoliating, and has maximum sector TV `64/81`.
However, the 24-state orbit overlaps any translate of C57's tensor frame in at
most three characters. The exact minimum symmetry saturation retaining that
whole frame is 241 states (`1+48+192`). Thus the mathematics derives two clean
capacities but not the physical continuity choice or a geometry kernel. See
`minimal_joint_covariant_coherent_carrier_theorem.md`.

D56/C59 now narrow the continuity choice.  The 24-carrier has no
causal-equivariant linear section to a theta and no scalar restriction
containing the old `M4` simplex.  Nevertheless its section-free Haar marginal
is exactly a `GL(2,3)`-covariant direct sum of eight old `M3` qutrit observer
algebras.  Two overlapping theta charts generate four `M6` sectors indexed by
projective decoration directions and obey exact shared-cycle Fubini descent.
Operational local-observer continuity therefore favors 24; the 241 extension
is only the price of literal continuity with the rejected global frame.  The
next unresolved representation question is a compatible arbitrary-cover
conditional-expectation tower, not another finite carrier guess. See
`intrinsic_carrier_theta_descent_theorem.md`.

D57/C60 establish the next tower step and correct the minimization principle.
The five-branch absolute minimum is 40 but contains no four-face-supported
sector. The unique minimum support-natural answer is 120, decomposing into
five disjoint `S5`-covariant copies of the 24-state D55 carrier. Its
eleven-dimensional invariant commutant remains Abelian, and every one of the
twenty three-level Haar squares reproduces C58/C59 exactly when the intrinsic
parent-face provenance is retained. The programme should therefore minimize
capacity subject to causal support induction, not independently at each rank.
The next open theorem is whether that induced pattern persists for arbitrary
`K_(2,n)`. See `k25_intrinsic_carrier_tower_theorem.md`.

D58 now derives that pattern, but corrects its form. The atoms are literal
four-branch D55 supports, not independent `(n-1)`-branch parents:
`dim C_n=24 binom(n,4)` and support sectors intersect by intersection of
branch subsets. The exact `K_(2,6)` carrier has 360 states, fifteen D55 atoms,
and six overlapping D57 faces. D59 is the equally important negative: its
commutant is `C^13 direct-sum M2 direct-sum M2`, and the uniform phase read
generates all 21 noncommutative dimensions. The capacity tower is therefore
derived, while the phase/refoliation tower stops at five branches. The next
question is not another carrier guess but what operational treatment, if any,
the two overlap-multiplicity qubits justify. See
`four_support_carrier_gluing_theorem.md`.

D60/D61 show that the multiplicity context is minimal support itself, or the
unordered pair of parent faces; a distinguished parent is forbidden by
`S6`. The old global roots change that support, and their support-preserving
compression has completeness weight only `0.791643`. C61 therefore does not
reinterpret D59: it constructs a different, normalized support-first
instrument, fifteen C58 blocks with 105 outcomes and commuting algebra
`direct-sum_15 C^5`. This makes the fork exact: global overlap coherence and
strict phase refoliation cannot both be kept by the present read. Which side
is physical is a publication/access question, not yet a derived law. See
`overlap_context_conditional_refoliation_theorem.md`.

D62 shows that context-first observation is an exact tower but not a repair
forced by C60: the two rank-five instruments have full effect-space
intersection only two. D63/C63 then give the minimal mixed event population.
At an eligible event, hazard `p` interpolates between no read and durable
support publication; globally the process stays pure with records, while
reduced coherence decays as `product(1-p_k)`. A record-blind diagonal geometry
kernel is exactly insensitive to this decoherence. Topology can respond only
through coherence-sensitive future comparison or explicit record feedback.
Thus the new search variables are a causal eligibility predicate, publication
hazard and feedback kernel, all separately priced.

D64/C64 now test those variables on an actual append square. For a serial
publication-then-feedback mechanism, a record created by `o` cannot condition
spacelike `x`; it becomes available to descendant `g`. A full-past observer
and a spacelike anchored event commute in both birth orders, and the later
choice `x<g` versus `x` incomparable `g` is an intrinsic one-relation geometry
change. This serial result does not exclude a same-update completed-region
birth/read instrument of the C52 kind. Passive diagonal dynamics remains
observation blind. A coherent future effect and a relational published-record
kernel are each admissible, positive and `S6` covariant, but the registered
examples move the link probability in opposite directions as the observer
hazard rises. This rules out observer frequency as a standalone geometry
principle while preserving both response mechanisms as explicitly conditional
laws. See `occasional_observer_future_append_square_theorem.md`.

D65 now places a genuine induction condition on two overlapping observer
records. The fixed-size support orbit gives the exact overlap eigenvalue
`-1/5`, so an additive one-record coupling cannot simply be reused: its
two-record coefficient must run by `5/4`. The complete positive lift remains
one-dimensional, while universal state-independent two-sided projectivity
forces the classical geometry response to be scalar. Relative to uniform
`Omega`, a nontrivial martingale response does survive and changes conditional
realized branches, but every observer-hazard mixture has the same unread
geometry marginal. Thus “induction drives growth” splits cleanly: Bayesian or
conditional-expectation induction organizes branches but supplies no ensemble
drive; active publication or coherent amplitudes must provide the genuinely
dynamical part. See `two_observer_geometry_induction_trilemma_theorem.md`.

D66/C66 tests the minimal active part rather than hiding it inside the
conditioning. Writing `Q=M_Omega+delta R`, positivity on the complete
two-record cell gives the exact interval `[-1/24,7/48]` and nonzero `delta`
really changes the unread relation probability. Raw observer-event count is
rejected: duplicate publication of the same durable fact double charges the
response. The surviving finite candidate uses log atom count of the commutative
record algebra in the common descendant's read closure, so duplicate joins
are idempotent and distinct facts add. It passes order, `S6`, spectator,
positivity and pure-dilation gates. This narrows the form of a possible active
induction but does not derive that context rank gravitates, select `delta`, or
establish higher-overlap composition. See
`two_observer_geometry_drift_theorem.md`.

D67 closes that higher-overlap test with a correction rather than a unique
law. Three membership records have seven joint atoms, not eight: `000` is
forbidden by four-of-six support. Accessible Hartley capacity is therefore
`log2(7)`, while minimum binary-generator count is `3`. They agree on all
earlier contexts, and both compose as duplicate-idempotent endpoint
coboundaries with exact causal-order and `S6` covariance. A whole interval of
triple values `[2,3]` also passes the stated lower-context composition axioms.
Accordingly the active-interface idea survives, but C66 is narrowed to a
chosen Hartley-capacity law and C67 records higher-context valuation choice as
new dynamics. See `three_observer_record_valuation_nonselection_theorem.md`.

D68 prevents the natural but invalid next inference. Bell-local commuting
record instruments need not have full Cartesian supported atoms, and they do
not force an additive response where their signals meet. The exact family
`q_xy=1/2+(x+y)/12+gamma xy` closes every local/refoliation/purity gate for
`gamma in [-2/3,1/3]`; only `gamma=0` is additive. C68 does show that
state-independent, normalized, monotone capacity is uniquely Hartley
`log2(n)` if full tensor-product additivity is separately imposed. Thus the
programme may adopt an extensivity principle, but cannot rename it locality;
full support factorization and no common-future synergy remain distinct law
choices. See `disjoint_record_capacity_additivity_and_synergy_theorem.md`.

D69 then replaces the vague idea of different event meanings with an
intrinsic type system. Five independent causal/read/write/homology directions
separate transport, closure, publication, seam completion and common-future
join; a closure-copy event is composite. The `F3^2` ledger fixes exact hidden,
public and seam capacities and the signed Hartley--Möbius interaction indices,
but not their geometry couplings. Multiple inequivalent positive covectors
survive, and the existing publication and seam constructions already realize
zero immediate response. C69 is therefore only the candidate constitutive law
`interaction=delta times signed capacity increment`, not a derived growth
rule. See `intrinsic_typed_event_capacity_potential_theorem.md`.

D70 then tests the tempting next step and rules out a flat typed softmax.
Transport and closure are causal-geometry alternatives, publication values
are conditional outcomes inside a closure cylinder, and seam values are
conditional gluing coordinates. Counting the nine values of either register
as nine new geometry moves produces a factor-nine cylinder defect; in the
Hartley witness it creates an artificial closure bias of `0.468670`. A local
transport/closure kernel exists for any positive response ratio, but the
ratio is unselected. Two such local kernels commute, whereas global one-move
normalization fails unequal-partition refoliation squares. C70 repairs the
finite cell only after a covariant scheduler is independently supplied. The
remaining problem is therefore not “invent more event types,” but jointly
derive or declare a response rule and scheduler on overlapping active fronts.
See `stratified_typed_growth_normalization_theorem.md`.

The proposed overlap test now gives D71 and changes that recommendation.
Ambient cycle-increment-only weights can detect spacelike outside
connectivity and fail precursor Bell locality unless constant. Replacing the
increment with its precursor-local version returns exactly to C53 and D52;
adding a clock leaves the D48 normalization issue unchanged. Literal nonempty
current-maxima-only eligibility cannot even build the V comparison cell from
a singleton seed. Keep the D70 bookkeeping result, but **pause this scalar
capacity/clock line** instead of presenting an old local-cost model as a new
repair. The next regroup should audit existing state-dependent geometry
effects for outcome-complete cross-append assembly, with effect choices kept
conditional. See `overlap_capacity_locality_and_clock_obstruction.md`.

That assembly audit is now recorded in `geometry_effect_assembly_audit.md`.
It finds both real positive constructions and an unclosed interface, not a
new no-go: D53 is normalized globally with a formal central controller; C56
is complete on a remembered two-slot base; C64 locates a publisher and its
causal descendant. These do not yet form one evolving-carrier instrument.
In particular, D53's empty-past effect depends on the diamond sector, and
C56's 18-choice base becomes a 19--36-choice actual parent after one append.
Neither number invalidates the certified interpretation; both prevent its
promotion to a different one. Keep conditional existence, causal assembly,
and law selection distinct. The next bounded task is one C64 successor-state
interface audit, with no new response coefficients or scalar-capacity scan.

That successor audit is complete in `c64_successor_interface_audit.md`.
Blind descendant reuse violates transitivity; same-context sibling reuse
does not. The subsequent `c64_pending_context_process_specification.md`
provides an experimental single-question completion: a supplied located
mark, one prepared arm, one live-memory owner, retry while pending, then
identity transport after joining. Its 18 checks pass and cylinder
normalization telescopes at arbitrary depth. It is not adopted and adds no
prediction ID. The prescribed owner chain is not emergent geometry. The
remaining construction issue is creation/allocation of questions and their
memory, not a new score-to-probability scan.

`fresh_question_resource_audit.md` now traces that supply back to D45/D50,
the intrinsic holonomy restriction ledger, C51, and the seam/support-carrier
results. New edge tensor factors exist; relative holonomy alternatives are
not canonical per-birth factors. Two spacelike joins over disconnected roots
produce one cycle jointly, outside either newborn's causal past. Publication
does not make independent copies, seams cannot be double-counted, and the
360-to-840 support-carrier step is a direct-sum extension rather than an old
carrier times an independent memory. All 13 bounded audit checks pass; no
law or prediction ID is added. The next proposed interface is the old joint
cycle's declared common-future read on the native edge archive, tracking the
reader's new-edge factors and extra cycle separately.

That native interface is implemented in
`joint_cycle_common_future_read_protocol.md`. The complete old-cycle
projector family commutes with D45's two-new-edge preparation at the common
reader; all nine record outcomes are retained and both arm birth orders
agree. The new-edge state remains pure, whereas the control publishing both
cycles gives new-edge purity 1/9 and removes its shift coherence. All 18
checks pass. This is an experimental conditional assembly on one carrier,
not a new law, prediction ID, or proof of geometric backreaction. A further
reader should be tested through the intrinsic relative holonomy fiber with
the first record retained, not by assuming a canonical extra-cycle register.

`sequential_relative_holonomy_read_protocol.md` closes that two-reader test:
all 17 checks pass, with native branch-map equality between sequential and
joint acquisition, exact relative-record resource accounting, and 54 checked
fiber charts preserving the first record. The equality is at the endpoint
with no intervening operation, not equivalence of causal histories; a
translation between reads distinguishes their historical-record/current-
source correlations by TV one. The second reader adds a tree edge, not a
cycle, so consistent record accumulation does not automatically replenish
unread holonomy. Stop iterating this fixed compatible-read gate. A new test
should address a genuine geometry alternative controlled by native records,
with locality/eligibility priced explicitly. No new law or prediction ID is
added by this conditional composition.

`native_record_geometry_cycle_protocol.md` now implements that alternative
on the native carrier. All 24 checks pass. A located historical record
controls a prescribed chain/fork menu; both options can causally access the
record, all branches normalize, and the actual appends preserve incidence
support. Reconvergence creates one additional coherent cycle in the fork
and none in the chain. An optional read destroys that new loop coherence,
but closure does not supply its trigger. The positive result is a finite
composition of publication, record feedback, geometry change and renewed
question capacity. Its statistics are exactly classical record feedback;
the menu, response coefficients and Haar preparation remain supplied.
No prediction ID or fundamental-law status is added. Before iterating this
motif, address the source and consistency of its eligibility protocol;
do not treat larger simulations as a substitute for that missing law input.

`native_menu_locality_audit.md` resolves that immediate question. Its 14
checks confirm a distinction: an intrinsic rooted-parent count reproduces
the three-slot menu (40,320 relabelings pass), but it is not a function only
of the candidate's restricted archive and published records. The first,
second and third same-past arms have identical such inputs, while the exact
protocol demands enabled/enabled/forbidden. The extra arm is natively legal
and supported by conservation. This is a scoped immutable-input eligibility
obstruction, not a general Bell theorem or rejection of all parent-dependent
laws. Reconvergence is locally recognizable; forcing it after precisely two
arms needs more context. Keep the finite composition, pause its promotion to
a local autonomous law, and choose explicitly between physical protocol
context and a larger operation family without a hard motif quota. No new
kernel, law adoption or prediction ID is added.

The user clarified that the three-event quota was never a requirement; it
was our test fixture, not a consequence of `Z3 x Z3` decorations.
`open_native_shape_family.md` now removes it. All ideals containing the
declared record-bearing base give an open future domain isomorphic, at the
support level, to arbitrary finite future posets. The atlas finds 63
unlabeled shapes through exactly five new events; 407 native transitions
and 268 independent support/Haar squares pass (12 checks total). Chains,
fans, multiway reconvergences and overlapping joins are all available.
Uniform-menu probabilities still fail the square control, so the atlas is
not dynamics or typical geometry. A concrete next bridge is the existing
D53 controlled normalized-law family: its controller can now be causally
located in every candidate's past within this domain. Test that native
assembly without adopting the benchmark laws or extrapolating to multiple
record regions. No new kernel or prediction ID is added this round.

`located_record_open_growth_assembly.md` now completes that bounded assembly.
The D53 scalar benchmark family is transported to the future order and lifted
to actual native child archives; this is explicitly not conditioning the
original full-causet law. All 18 checks pass: 407 branches, 268 native squares,
3,645 sector-conditioned deletion comparisons, and depth-five cylinders.
Analytic identities extend completeness and named branch-map consistency to
all finite depths in the one-base domain. The current menu updates without a
three-event schedule and every controlling record is in the candidate past.
Absolute probabilities still depend on the parent; only the stated
conditioned ratio identity is certified. Correct Bayesian record-forgotten
odds change from 17/10 to 5/4 in the spectator control, while the marginal
process remains projective and order-consistent. Keep this as a conditional
fixed-record native process, not a selected law or quantum-gravity result.
Consolidate before adding new-record updates, which would change the fixed-
sector hypothesis. No new prediction ID or adoption of CSG is made.

`fresh_record_growth_update_audit.md` tests that extension without adopting
it. All nine native new-loop publication outcomes are retained. Direct
parameter replacement only in the publisher's future fails normalization;
global renormalization leaks the record into outside probabilities. A
future-only budget splice preserves normalization and outside probabilities
but fails 124 mixed squares out of 338 (zero inside-only or outside-only
failures). The exact same-endpoint witness is 8/243 versus 16/243, with
general ratio (1-p_new)/(1-p_old). Fifteen audit checks reproduce these
results; they are not a fresh-record dynamics pass. This is the D48
normalization obstruction at a new native interface, not another general
no-go. Stop parameter-splice variants. A joint evolving-record/growth process
must solve the mixed interface equations; no such repair, forced rebase or
new prediction ID is installed here. The fixed-record assembly remains valid.

`joint_record_geometry_feasibility.md` solves the joint endpoint-weight
equations rather than splicing scalar laws. Positive finite feedback exists:
a two-step witness transfers 1/9 between an internal fork and chain, preserves
all outside branch probabilities, and passes all 25 native independent
squares. It fails the retained-record Bell ratio (27/16 versus 9/8). The
scoped induction proves that positivity/full support, normalized diagonal
geometry kernels, unchanged unreadable branches and that spectator condition
force the new record multiplier to one; 233 states corroborate the induction.
Thirteen diagnostic checks pass, not the full programme contract. Independent
two- and three-step solutions do not certify one all-depth law. No axiom is
relaxed and no law or prediction ID is adopted. Stop fitting this class;
audit the physical status of the spectator condition and its relation to
operational causality before choosing a different state class or locality
contract. The finite joint positive result and the scoped obstruction must
both remain visible.

`spectator_operational_locality_audit.md` completes that assumption audit.
Twelve diagnostic checks reproduce the Bell defect at equal cardinality and
equal remaining cutoff (27/16 versus 9/8). All 383 ideal restrictions preserve
internal Hasse edges. Generic crossing-edge deletion changes an endpoint's
incidence charge, but the supported zero-edge comparison preserves all old
charges and the publication record without curing the defect. Primary-source
CSG Bell causality is a dynamical assumption; the retained-record scalar
induction remains valid and resembles the original reference-branch recursion.
Neither the defect nor CP completeness establishes operational signalling or
its absence. Exact unchanged unreadable next-birth probabilities are also a
separate strong condition, not automatically local-instrument independence.
Keep all prior contracts and scoped results; adopt no replacement law. Next
audit complete native instruments versus global birth selection, with matched
incidence/read boundaries and every outcome retained. If no operational
comparison exists without added structure, report that gap rather than adding
a clock or tensor factorization silently. No new prediction ID is introduced.

`native_instrument_scheduler_audit.md` executes that bounded test (15 checks,
531,441 active native assignments). Two incomparable loop publications commute;
their complete maps preserve the algebra generated by the other reader's loop
projectors and private new-edge translations. This is an all-state identity
for that named algebra, not unrestricted operational no-signalling. A phase
shift supported in the other reader's inclusive past preserves all incidence
charges and that reader's loop value, but changes the published loop; its
phase effect probability changes from 1 to 1/2 under complete publication.
This conditionally rejects granting all shared-past archive operators local
executability. No such probe access is adopted. Separately, four individually
complete appends sum to 4I as exclusive alternatives; uniform normalization
repeats the known 1/32 versus 1/20 path defect. Native operations do not derive
growth-selection effects, and a physical scheduler is not inferred. Before
another law fit, specify coherent transport versus copyable record access at
incomparable readers. No prior Bell contract is relaxed, no fresh-record
all-depth dynamics is certified, and no new prediction ID is added.

`two_reader_transport_model.md` now tests addressed transport (14 diagnostic
checks, 531,441 native assignments). Independent fresh Haar edge factors alone
cannot supply the old data required for faithful joint edge/pointer outputs.
Four additional covariant arm-label carriers give a causally routed prescribed
protocol with optional local reads and the correct native labels. They retain
extra information: ignoring them dephases the old pair, with coherent-Haar
purity 1/81 and trace distance 80/81 from the native complete output. Already-
classical arm inputs have no additional disturbance. Two compressed difference
packets can be uncomputed locally after both publications, reproducing the
native endpoint exactly; no single source event can perform their joint
encoder, and a skipped publication lacks the output data for that cleanup.
Resetting a skipped packet instead leaves difference dephasing (purity 1/9).
These are conditional implementation costs, not a general distributed-channel
no-go. No auxiliary transport or mandatory observation is adopted. The next
bounded alternative is explicit coherent routing with its departure from
independent Haar preparation and archive semantics priced, before another
growth-law fit. No Bell contract, geometry claim or prediction ID changes.

`relative_mode_coherent_routing.md` tests that alternative (17 diagnostics).
On the native diamond, swapping r=a-b with t=d-c while preserving both sum
modes commutes with vertex gauge transformations; a naive individual-edge
swap does not. The mode route preserves arbitrary reference entanglement and
adds no carrier or publication record. It changes old edge states, exchanges
the middle incidence values, and flips the current loop sign; only native
incidence-image support, not immutable edge assignments, is preserved. A
supplied one-recipient route commutes with a passive other append. Two active
consumers disagree on 80/81 of six-edge columns, with entangled-output overlap
1/9; the other original loop read changes on 8/9. All-Haar input hides both
transport and competition. The joint four-edge unitary is not yet a local
transport circuit and cannot inherit unrestricted shared-past access. Next
audit a bridge to the existing, explicitly augmented port-consuming interface,
without re-deriving it or silently identifying its live carrier with the
immutable archive. No four-port assumption, new law, geometry claim, or
prediction ID is adopted.

`native_live_port_bridge_audit.md` executes that comparison (13 diagnostics).
The old consuming-port geometry controls still pass, but repeating a selected
pair gives a one-parent birth with one new Hasse edge while the live pair
retains dimension nine. Under the unchanged newborn vertex gauge action,
incoming-edge character sectors have dimensions 1,9,81,729 for 1,2,3,4 edges.
One edge can hold nine classical Fourier sectors, not the required arbitrary
coherent mode; the entangled-reference twirl has fidelity and purity 1/9 and
an explicit separable decomposition. Tip-only bookkeeping also loses the
native relative mode's old boundary anchors. This rejects only identification
with fresh Hasse-edge factors and no extra reference or older live carrier.
No history is erased and no merged quantum process is certified. The separate
native routing and supplied port constructions remain intact. A declared
two-layer archive/live-carrier comparison is proposed, not adopted; do not
derive matter ports, four-port genesis, or a new support restriction from this
failed identification. No law, geometry claim, or prediction ID changes.

`two_layer_archive_carrier_model.md` executes the explicitly augmented
comparison (17 checks; 1,554 births and 777 disjoint-resource squares).
Native Haar archive append and the imported four-port carrier instruments
compose as a normalized recorded CP process, with native gauge acting
trivially on the separately declared live carriers. Disjoint marked updates
commute, old edge factors and earlier records are retained, and incidence
views acquire their correct new-star increments rather than being frozen.
The one-edge nonclosure preserves a nine-dimensional live pair's reference
entanglement, because the extra live system persists; the prior fresh-edge
identification failure is not repaired. Geometry pair effects remain I/6:
there is no state-driven growth or archive/carrier interaction in this
baseline. Correlated inputs can steer conditional archive states while the
nonselective old archive marginal stays unchanged. Four ports, singlet gauge
representation, schedule, Haar section and pair weights remain supplied.
Next audit one event-local archive-to-carrier read interface, inheriting the
two-reader accessibility restrictions, before proposing any interaction.
No CSG Bell certificate, new physical law, geometry prediction or ID is added.

`newborn_native_interface_audit.md` audits the actual two-parent closure
(16 checks). Without prior encoding, singlet carriers plus fresh Haar edges
do not deliver the old-arm contribution required for a faithful loop read;
joint edge/pointer outputs, not uniform pointer histograms, distinguish the
targets. Full independent parent gauges leave only constant invariant
edge-label functions on the two-edge star, but its invariant operator algebra
has dimension 81 in the Fourier basis (729 if parent gauges were omitted).
Physical loop-value states have identical local star restrictions, whereas
conjugate loop-character states have orthogonal local restrictions. A supplied
character-controlled copy into the live pair is gauge invariant and succeeds
on those alternative inputs, yet acts identically on fresh Haar for every
carrier input. The singlet gauge-commuting-unitary vacuum restriction is not
an all-covariant-channel no-go; an explicit covariant reset counterexample
enforces that scope. Next consider a representation-explicit local vertex
intertwiner classification before any choice of amplitudes or adoption of
charged carriers. No interaction, preparation change or geometry claim added.

`operational_system_specification.md` reorganizes the current frontier around
typed capabilities, accessible inputs, outputs, events and composition. It
distinguishes causal occurrences from physical audit records, enabling from
selection, and causal joins from payload merges. Native archive, live
resources, records, derived views, environments and state/law choices receive
separate contracts. Existing maps are labeled as contracts, benchmarks,
candidates or open interfaces rather than merged into one unproved mechanism.
Next proposed work is representation-explicit vertex signature classification,
followed by a short complete compositional example. No new computation,
carrier, trigger or prediction ID is introduced.

`vertex_intertwiner_signature_classification.md` executes the representation
signature task (17 checks). Independent parent gauges force each fresh edge
character to equal its delivered parent's total character and the newborn
output character to equal their sum. Input multiplicities must fit the
outgoing multiplicity in each full boundary sector. Charging only a newborn
does not seed edge characters. Delivered regular carriers admit isometric
transport and a two-parent join with two edge outputs plus one live total;
relative information is retained in edge history, not necessarily the live
output. Two regular inputs at one parent instead have multiplicity nine per
total, so one edge and a minimal regular output cannot compress them
isometrically; keeping live dimension 81 fixes this signature. Regular
carriers are dimension nine each, not the old qutrit ports. Smaller selected
charge supports and the conditional full-GL2 support cost are tabulated.
Fresh preparation changes; old archive factors and records are retained.
No amplitudes, charged source state or growth selector is selected. Next test
one complete neutral-pair transport/join/optional-read protocol, with trivial
and incoherent input controls. No programme mechanism or prediction ID added.

`charged_delivery_protocol.md` supplies that finite benchmark (19 checks).
On one prescribed five-event causet, the two independent arm transports
commute for all 81 source columns. Compact and retaining joins both preserve
complete information and gauge characters, but only the retained pair delivers
its relative-charge label to the later reader. No old edge is read there.
For the equal-phase coherent neutral source the compact archive has a sharp
loop holonomy; retaining the live distinguishing system gives reduced-archive
purity 1/9 and uniform holonomy. The incoherent mixture lacks that sharp
compact result, although it has the same late charge-record histogram. The
trivial pair stays Haar. Optional pointer copying is complete and retained;
ignoring it has a priced reduced-channel coherence cost but does not further
change the archive marginal. Loop holonomy is a global diagnostic, not the
locally delivered charge label, and flatness here is not spacetime geometry.
Source state, phases, support and join choice remain supplied. Next assess
retained-resource reuse without a fresh source or hidden reset; no autonomous
growth law or programme mechanism is adopted.

`retained_pair_reuse.md` tests that continuation (23 diagnostics). The same
two regular carriers support a second prescribed cycle with all old edges
and the first optional pointer retained. Identity replays the old label;
supplied neutral-sector unitary mixing gives variable later labels without
purifying the live pair or resetting a source. A reflection commutes with all
48 character GL2 actions and changes a fixed label with probability 32/81;
the Fourier diagnostic gives nine equiprobable labels but fails same-action
GL2 covariance. Earlier publication changes no future local charge statistics
or old archive marginal, yet affects a global old-holonomy/later-character
interference witness. That distinction is checked against incoherent and
trivial inputs. Complete maps remain isometric and independent second arms
commute. New archive and pointer factors remain explicit; only charged live
resources are fixed. Next consolidate the all-depth record update separately
from the complete quantum history. U, support, initial state and read setting
remain supplied; no selected dynamics or geometry claim is added.

`repeated_cycle_record_theorem.md` consolidates the fixed-cycle family
(17 diagnostics; exact induction plus path checks through five cycles).
The emission map V_U is isometric at every finite depth. Potential character
reads have the projectively consistent Markov kernel P[r,q]=|U[r,q]|^2;
predetermined optional pointers give its marginals without making every event
a published record. The live quantum channel is also time-homogeneous CPTP,
Delta(U sigma U*); no non-Markovianity is inferred. For the symmetric phase
family P=lambda I+(1-lambda)J with lambda=1-(4/9)sin^2(theta/2), giving exact
finite-step relaxation when nontrivial. Opposite phases have identical P
but different complete states (trace distance sqrt(32)/9) and different
coherently probed live outcomes (TV 2/9). Thus record-only dynamics does not
determine the quantum operation. U, initial state, cycle support and no-feedback
contract remain supplied. Repetition is analytically closed for this family;
next distinguish a typed enabled-operation menu from occurrence weights.
No autonomous growth law, physical time or geometry prediction is added.

`enabled_operation_menu_audit.md` supplies the typed base-menu comparison
(19 diagnostics; 240 contexts, 662 births, 196 independent squares).
Single transport, pair retention at common or incomparable owners, and compact
fusion at incomparable owners have certified full-input maps. Comparable
owners require actual delivery; common-owner fusion lacks multiplicity.
Enabling uses types and owners, not unknown charges. Disjoint input versions
commute; shared versions conflict and stale candidates are rejected without
forbidding valid later continuations. Read/mix are explicit capability
families, not mandatory event counts. Uniform enabled-menu choice fails an
independent path-weight square (1/8 versus 1/4). Compact fusion leaves a
transport-only tail in this menu, and two original live lines imply causet
width at most two: a supplied resource restriction, not emergent geometry.
Next audit a genuine one-to-two output signature and its extra live capacity
before fitting selectors to this restricted menu. No split, occurrence law,
new source or programme mechanism is adopted.

`one_to_two_split_audit.md` completes that exploratory signature comparison
(19 diagnostics). One regular carrier can output two regular carriers with
edge character t and child charges a,t-a, with an arbitrary normalized
coefficient vector per t. Uniform and equal-half maps both respect output
exchange and all GL(2,3) relabelings, yet give entangled versus product neutral
outputs. Full-reference information is preserved; uniform children separately
are maximally mixed. Two regular outputs add a factor nine of live capacity,
priced explicitly by a fresh neutral multiplicity ancilla. Two fixed
complementary three-level types avoid live-dimension growth but select charge
directions and are not two regular children. Splitting a post-fusion carrier
does not retrieve relative information from old edges. One prescribed
split-and-transport support has width three, exposing the prior fixed-line
restriction without deriving geometry. Next test composition with transport
and joins, exact endpoint contracts and disjoint-operation/resource checks.
No coefficient selection, split occurrence rule or autonomous growth is adopted.

`split_composition_audit.md` checks the candidate split against the actual
transport and join maps (18 diagnostics). Split/transport, split/split and
split/fusion independent squares match complete complex outputs for uniform,
equal-half and generic coefficient arrays. All twelve prescribed loop settings
are isometric, preserve old edges and recover a complex reference. Compact
rejoining returns the input charge but its reduced live channel dephases
cross-charge coherence. The split coefficients remain in the new loop
archive: neutral uniform splitting plus compact fusion gives sharp zero
holonomy, whereas equally symmetric equal-half splitting gives uniform
holonomy with the same final live state. Retaining the pair or an early
coherent pointer removes archive-only coherence without losing full-state
information. This is a global archive diagnostic, not a late-local read.
Extra live capacity, all six native edges and optional pointer are priced;
no code-restricted inverse is promoted to full-input co-located fusion.
Coefficient and occurrence freedom remain. Next examine analytic event-choice
normalization/independent-order squares for the enlarged candidate menu,
without adopting a selector or starting a geometry simulation.

`split_occurrence_normalization_audit.md` gives the analytic occurrence check
(16 diagnostics, including expected rejection controls). In the two-carrier
split/transport square, fixed locally normalized type weights have successor
normalizer difference tau+sigma+kappa_c>0. Uniform paths are 1/35 and 1/20:
no nonnegative tuning fixes this ansatz with positive transport and split.
A declared finite-horizon continuation partition gives normalized positive
choices with all 550 independent squares passing in each of two weight
families; all 2345 depth-four paths telescope and sum to one. This does not
solve indefinite growth: resetting flat terminal data at each horizon gives
first-split probabilities 1/5 versus 7/27, failing projective consistency by
8/135. Future continuation counting is an explicit boundary choice, not a
derived preference for branching. Next examine compatible positive continuation
families across cuts and spectator/locality constraints analytically. No
occurrence law, split coefficient, cosmological state or geometry is selected.

`cut_spectator_continuation_audit.md` separates a positive restricted control
from the unrestricted problem (15 diagnostics). With an explicit two-live
cap, weights (T,S,Kc,Ki,F)=(1,1,1,1,2) and active-class vector (1,2,2,4)
satisfy M phi=3 phi. This gives one indefinitely extendible event-count law
with compatible cut marginals, including first-split probability 2/3 at every
cut. Two explicitly isolated capped sectors use product phi and eigenvalue 6;
606 cross-sector and 118 internal squares pass, and isolated local odds are
unchanged. Caps, isolation and weights are supplied, not programme rules.
Flat-terminal unrestricted S/T odds change from 5/2 to 2 with an isolated
one-choice clock spectator. For unrestricted positive branching, a stationary
active-configuration H_n=lambda^(-n)phi is impossible with fixed positive
transport weight: an N-carrier antichain has N active-self transports, forcing
lambda>N tau for unbounded N. General grade-dependent or archive-dependent
families remain open. Next examine those compatibility equations without
adopting the cap, a new clock or another fitted selector.

`grade_active_continuation_obstruction.md` strengthens the active-state result
(12 finite diagnostics supporting an analytic proof). With fixed positive
type weights and the uncapped T/S/K/F menu, no strictly positive all-depth
H_n depending only on birth grade and anonymous live ownership pattern solves
H_n=L H_(n+1). A maximal-owner T/Kc birth supplies L=delta I+B with B>=0.
Cut-consistent auxiliary I/B words give a variance proof of log-convexity of
H_n at the one-carrier pattern, bounding its decay by a finite exponential.
Split to N carriers, dwell on an antichain with N positive transports per
step, then fuse back: continuation mass exceeds that bound for large N and
dwell. This return is NOT a return of genealogy or physical archive; the
script checks that distinction. Thus arbitrary grade dependence does not
repair this anonymous-active ansatz. General history/quantum-state dependent
laws, changed weights and support restrictions remain open. Next audit which
existing durable distinctions separate these returns and are locally
deliverable, before adding memory or claiming a repaired occurrence law.

`return_memory_access_audit.md` audits that distinction (13 diagnostics).
Zero/one/two compact cycles padded to the same ten-birth grade have global
cycle ranks 0/1/2 but one delivered regular carrier and one fresh incoming
edge each. For uniform, equal-half and generic split coefficients, all nine
complete-to-local channels are sum_t rho_tt |t,t><t,t|. No local read or
common later channel can recover the excursion count without new access.
Formal live-handle renaming changes nothing; genealogy strings are not an
encoded memory. Existing retained-pair and globally accessed old-pointer
controls distinguish split preparations with TV 8/9, but neither supplies
automatic delivery after compact fusion. An exact three-history memory would
need at least three neutral multiplicity states, a conditional capacity price
not an adopted register. The earlier composition pointer report now separates
nine-outcome support from the common ten-state blank-plus-outcomes type;
its 18 checks still pass. Next specify required provenance distinctions and
their delivery through repeated joins before proposing a memory extension.
No occurrence rule, counter, archive query or routing map is installed.

`provenance_recurrence_requirements.md` specifies the repeated-join obligation
(15 diagnostics). Any finite classical tag alphabet unchanged by T/K remains
obstructed if the uncapped menu, positive fixed weights and tagged-active
continuation ansatz are otherwise unchanged: an unbounded subsequence of
excursions shares a final tag, and its log-convex continuation bound is
overwhelmed by N-transport dwell multiplicity. This does not exclude all
finite-dimensional coherent memory or changed weight/support assumptions.
A chosen unbounded merge-depth stamp F(a,b)=1+max(a,b), copied at S and
transported unchanged, avoids the finite-endpoint step on fork/rejoin trees;
its depth is not total event/fusion count or physical time. Bare max fusion
is nonisometric. Its fixed-output fibers have size 2m-1; input stamps of
alphabet size K require a retained neutral environment of dimension at least
2K-1 for a full-input isometry. That bound and reference recovery are checked
for K=2,3,4,8; stamp copying is isometric but not arbitrary-state cloning.
Next, if pursued, test charged composition with this explicit environment
before occurrence equations. No stamp, memory capacity, selector or clock
is adopted; all-depth dynamics remains open.

`charged_provenance_composition.md` certifies the priced candidate interface
(16 diagnostics). Charged T/S/K/F maps are extended by an explicit neutral
stamp and a fresh retained fusion environment. Both fiber encodings are
full-input isometries on 324 charge/stamp columns. Diagonal-first indexing
r(k,k)=0 preserves stamp coherence on split-copy/rejoin inputs, whereas the
lexicographic encoding writes k into E and dephases the reduced stamp; the
same classical update does not fix quantum dynamics. Complete split/T,
split/split and split/F squares match for uniform and generic coefficients
on 324,324,5832 columns per family. Same-ten-birth zero/one/two-cycle controls
deliver stamps k+r; local charge blocks dephase while stamp blocks shift
coherently, and all full outputs recover a complex reference. Old edges and
fusion environments remain retained and are never queried by transport.
This overcomes the earlier delivery zero by adding declared resources, not
by discovering a hidden register. Growing capacity, max-depth rule and fiber
encoding remain supplied; next test enlarged-interface occurrence consistency.
No occurrence law, clock, cosmological state or geometry prediction is adopted.

`stamped_occurrence_audit.md` separates delivered provenance from occurrence
selection (11 diagnostics). Stamp-local current-menu normalization retains
the S/T path mismatch 1/35 versus 1/20. A grade-plus-stamp-multiset H forgets
owner relations and encounters one unmatched positive Kc term. A stationary
active-stamp profile still requires lambda >= N tau(0) for arbitrary N.
A genuinely stamp-sensitive terminal 2^(sum of stamps) passes positive row
normalization and 48 finite independent squares, but first-fusion marginals
are 2/7 versus 2/17 at different terminal cuts; an isolated one-choice clock
changes local S/T odds from 5/2 to 2. These are restricted ansatz negatives,
not a no-go for general grade-and-ownership-sensitive H with unbounded stamps
or for coherent quantum instruments. Next audit that remaining existence
problem directly, starting with the scope of the earlier return obstruction;
do not add another decoration or treat finite terminal fits as an infinite
law. No occurrence rule, spectator axiom or new resource is adopted.

`stamped_return_capacity.md` closes the direct recurrence-extension question
(17 diagnostics), not the general occurrence existence problem. The chosen
stamp has diagnostic monotone C=sum_i 2^k_i: T/K preserve it, S increases it
by 2^k, and F increases it by 2^max(a,b)-2^min(a,b). Thus every earlier live
front of a one-carrier return at stamp j has size <=2^j; balanced actual-menu
excursions attain equality. The old fixed-endpoint unbounded-width premise
is genuinely absent, even with interleaved histories. Stamped log-convexity
and dwell counting still force R_j(n)>=2^j tau, so any positive all-depth
law of the tested scalar form must have p(T|one,j)<=2^-j and p(S)>=1-2^-j.
These are necessary inequalities, not chosen probabilities. C is not a
conserved charge, energy or physical clock; the ratio-saturating trial
H_n=C^-n already fails the unit-weight source recursion (1 versus 3/2).
The census checks 2,886 edges through five births, 49 full-input stamp pairs,
and sharp excursions up to 32 live carriers. Next inspect coupled finite
active-state support blocks organized by C, explicitly pricing any diagnostic
truncation; do not claim a stationary finite result solves an infinite law.
No new memory, growth rule, physical cap or geometry prediction is adopted.

`stamped_coupled_spectral_audit.md` tests the tempting finite stationary route
with all active ownership relations retained (10 diagnostics). Diagnostic
cutoffs C<=1,...,6 contain 1,5,15,51,175,711 anonymous stamped states. Their
unit-weight Perron profiles support exactly the zero-stamp sectors at the
declared tolerance. From positive support, every retained fusion successor
has zero profile: at M=6 this covers 1,716 fusion actions. Source splitting
increases from 0.629 at M=2 to 0.938 at M=6 and obeys the exact identity
p(S)=1-1/rho_M. This is a boundary-selection artifact: killing splits across
C=M rewards maximal zero-stamp proliferation, while fusion irreversibly exits
that sector. It rejects the cutoff-Perron regularization as a strictly
positive law, not fusion in general or arbitrary grade-dependent H_n.
Do not enlarge or tune this stationary scan. The remaining honest fork is an
explicit grade-dependent boundary/entrance state followed by cut/spectator
tests, or a principle that justifies restricted support. No cap, zero-fusion
law, boundary state, selector or geometry prediction is adopted.

`stamped_entrance_boundary_classification.md` gives a positive boundary-state
existence result (nine finite diagnostics plus an analytic comb argument).
Weighted path dimensions define exact cotransitions and endpoint distributions
generate the finite convex entrance cone. The active quotient has
1,2,4,9,22,57,158,468 classes through grade seven and reproduces exactly
1,2,7,34,249,2594,35709,620476 ordered histories. For a declared S,T,T,F
prefix, a stamp-one causal split comb supplies endpoints at every later grade.
Grade/live-count constraints and comb comparability force exactly one early
fusion and the two T orders, so each ordered cylinder has probability 1/2 at
every depth. Compactness yields an infinite normalized projective central
measure in which their union, hence fusion, has probability one. A no-fusion
tail also exists; convex mixtures expose genuine state freedom on the same
primitive graph. This does not give strict full support, spectator covariance,
a unique state principle or a coherent quantum functional. Kc and Ki
envelopes remain positive but decrease through depth seven; prove or disprove
their all-depth extendibility before attempting a full-support mixture.
No boundary state, occurrence law, support restriction or geometry prediction
is adopted.

`retention_boundary_phase.md` proves that the Kc and Ki witness cylinders are
not boundary-transient (10 diagnostics). The zero-extended C<=2, zero-stamp
profile has active classes O,C,P,I and unit-weight matrix
[[1,1,0,0],[0,1,2,0],[0,0,1,1],[0,1,0,2]]. Its positive eigenprofile is
1,rho-1,(rho-1)^2/2,(rho-1)^3/2, where rho=2.6956207696... is the largest
real root of rho^3-4rho^2+5rho-4=0. Exact ordered prefix probabilities are
P(S,Kc)=(rho-1)/rho^2≈0.23335 and
P(S,T,T,Ki)=(rho-1)/rho^4≈0.03211. Capacity/stamp monotonicity proves outside
states cannot feed back into the support; 35,709 finite controls have residual
below 4.5e-15. This phase assigns zero to fusion and capacity-crossing splits.
Mixing it with the fusion-comb phase covers named representatives of all five
primitive types, not every history. Next seek an every-cylinder boundary
extension theorem; only a proved covering family licenses a countable
full-support mixture and then a spectator test. No boundary phase, cap,
occurrence law or geometry prediction is adopted.

`full_archive_cylinder_extension_theorem.md` closes strict-full-support
existence on the native append-only state graph (11 finite controls plus an
analytic theorem), while separating it from the stronger active-only Markov
compression. Every reachable live front covers the complete archive. Any two
carriers can be made incomparable with at most two T moves and fused; repeated
pair reduction yields one common-future carrier using N-1 fusions and at most
3(N-1) births. A subsequent T chain is forced above the entire capped state,
so its length does not increase the full endpoint's history multiplicity.
Every finite cylinder therefore has a positive projective central boundary
extension. Enumerating the countable cylinders and mixing their measures with
positive summable coefficients gives a normalized central measure with strict
full support. The 293-context census passes every cap; equal active keys with
distinct 10-versus-9-relation archives remain distinct after completion, and
their linear-extension counts stay 2 and 4 under tails. The theorem uses full
ontic causal history as H data; it adds no live register but relaxes active
sufficiency. It does not imply Bell causality, spectator independence, local
archive access, uniqueness or quantum coherence. Next test whether a causally
factorizing full-support boundary family exists. No mixture, boundary state,
occurrence law or geometry prediction is adopted.

`full_archive_isolated_spectator_theorem.md` establishes an isolated-sector
extension, not connected Bell locality (16 exact diagnostics). Given full
archive central H_A,H_B, the product g(n,m)H_A H_B is harmonic whenever
g(n,m)=g(n+1,m)+g(n,m+1), with positive g(0,0)=1. It has full support,
projective normalization, centrality, unchanged local odds and commuting
cross-sector squares without a live cap. Fixed Bernoulli and beta-mixture
interleavings both pass, so scheduling is not selected. The finite native
controls use fixed component grade-four boundaries, 1,336 histories at total
grade four, 3,700 odds comparisons and 394 squares per schedule; infinite
existence is the analytic transfer. A correlated mixture of two full-support
central component states changes local split probability from 1/2 to 5/8
after a spectator split (odds 1 to 5/3); summing its outcomes restores the
marginal. Thus centrality/full support do not imply spectator odds, and this
is not a signalling demonstration. Explicit isolation excludes native cross
Ki/F, even for disconnected archives. Next test connected resource-matched
spectator squares with those joins retained. No isolation rule, schedule,
boundary state or growth law is adopted.

`connected_spectator_extension_audit.md` passes the connected scalar test
with native Ki/F retained. Spectator odds plus positive independent-order
squares are equivalent to p(c|X_a)=p(c|X_b) for an outside action c. At a
fixed prepared parent, arbitrary positive first-successor h_a admit a
two-layer patch: shared incomparable endpoints receive eta*h_a*h_c and
dependent private endpoints absorb each row's positive remainder. This is
a nonselection result for one comparison. Holding that patch fixed, exact
rational extensions succeed through three further births in two connected
preparations and two weight families; the unit-weight incomparable case
extends through four, with 1,691 terminal endpoints, 697 independent squares,
3,466 spectator comparisons and 373 positive edges of each join type. All
earlier H values remain fixed. The smallest terminal H there is 1/23760,
not a probability or scaling observable. Full operation provenance is kept,
new labels are quotiented and the prepared boundary is fixed pointwise;
quantum instruments and arbitrary-causet covariance are not recertified.
Sixteen terminal endpoints have three incomparable maximal new events, which
no one binary birth can jointly cap. Next examine exact extension through
those shared-front constraints, rather than assuming the two-layer private
slack argument extends indefinitely. No global spectator-local law, selected
boundary, or geometry prediction is claimed.

`three_front_extension_audit.md` extends the saved unit-weight four-grade
connected witness to grade five without refitting any earlier H. The 13,592
new endpoints obey 51,918 spectator comparisons (1,616 Ki/F alternatives);
11,854 generating ratio edges have no inconsistent loops and reduce to
7,502 positive component amplitudes. Of these, 7,409 are private to a
normalization row and 93 are shared. The sixteen three-maximal-event parents
are exactly the rows lacking private components. Their normalization core
has rank one: every row divided by its old H is 7444800*z_*=1 in the chosen
component scaling. Every successor of each core parent belongs to that one
ratio component, so all sixteen next-event distributions are fixed by the
earlier table and normalization. The remaining shared and private values
have an exact positive rational completion; 3,281 new edges of each Ki/F
type remain positive. A tolerance-level direct LP output was rejected before
the reduced exact solve. The rank-one result is finite and state-conditional,
not a selected coupling, restored symmetry, or infinite law. Next characterize
when native ratio connectivity forces this propagation and whether it depends
on the supplied boundary table. No state, growth law or geometry is adopted.

`frontier_rigidity_structure_theorem.md` explains successor connectivity
without a numerical boundary. With at least three removable maximal new
events, unary transport on every live carrier and input arity at most two,
any options a,b are linked by a->T_u->T_v->b. Each leg leaves some maximal
event untouched; postponing that event gives a valid spectator comparison.
Thus any positive consistent extension has a uniquely fixed next-event row
given the earlier H table. The theorem is all-size within the declared marked
scalar contract. It does not prove ratio-loop consistency, shared-parent
normalization compatibility or infinite existence. Exact controls cover the
sixteen original fronts and 3/4/6-maximal fronts with up to twelve carriers.
A second full positive fifth-level witness changes two fourth-level values
by +/-1/95040 while preserving earlier rows and odds. A later Ki/F pair
changes from (1/282,1/282) to (5/1128,1/376), showing numerical state dependence
despite structural conditional rigidity. Next determine whether valid prior
harmonic/spectator data force consistent propagation or face additional
compatibility constraints. No selected state, occurrence law or geometry is
claimed.

`frontier_integrability_audit.md` establishes exact equality propagation at
the existing fifth-grade horizon while holding the saved grades zero through
three fixed. The 1691 fourth-grade entries become 1110 formal positive ratio
component variables. Every fifth-grade loop cancels as a Laurent-monomial
identity using earlier odds alone; all 51918 pair comparisons are checked.
The fifteen differences among sixteen rigid-parent normalization requirements
have linear numerators, each an explicit combination of four or six earlier
harmonic rows. Those 238 rows have rank 238, leaving a positive boundary
slice of dimension 872. Neither propagation equality restricts that family
further. Ten checks include invalid-data controls and evaluation of both
previously certified boundaries. This is not an all-depth theorem or a
universal positive-extension proof. At this graph the remaining obstruction
is precisely positive residual budget after the fixed rigid component:
1188 non-core rows need a strict inequality; 92 other shared components can
then be chosen small and 7409 private components fill the remainders. Next
test those inequalities over valid earlier data, without deepening the
horizon or adding a physical law. No boundary state or geometry is selected.

`frontier_positive_budget_audit.md` rejects universal positive extension of
the finite boundary family. An exact positive fourth-grade table, with
minimum H=1/760320 and earlier levels unchanged, obeys every old harmonic
and spectator condition and every new ratio/core equality. Nevertheless,
one two-maximal-event parent's rigid successors demand 5820851/5764608 of
its available weight, leaving -56243/5764608. No nonnegative fifth-grade
completion exists for that boundary. An optimizer locates a candidate;
rational back-substitution, positive mixing and optimizer-free verification
certify the result. Both previous successful boundaries retain all 1188
budgets positive, with minimum fractional remainder 113/423. An algebra-only
census converts every budget to an affine numerator modulo old equations,
with 536 distinct forms and explicit row-combination certificates. The
strict-positive extendable region is therefore a proper nonempty relatively
open convex polyhedral subset of the earlier 872-dimensional boundary slice,
still of full relative dimension. Equalities propagate, but positivity
restricts which finite states can be restrictions of longer processes.
Next seek a structurally preserved admissible family or an all-size positive
construction, not universal extension of arbitrary finite tables. Infinite
spectator-consistent growth and geometry remain open; no new physical rule
or unique state is selected.

`frontier_reserved_slack_audit.md` constructs an optimizer-free positive
fifth-grade lift by assigning the free shared components a common small
minimum-normalized amplitude and reserving half each row's residual for its
private components. Its 13592 terminal values have minimum 1/559167840.
The next-stage challenge has 123141 endpoints, 143306 consistent ratio
generators and 440 core rows, but two core normalization requirements
conflict. With all 7502 fifth-grade component coordinates left symbolic,
their denominator-cleared difference reduces, using the rank-1676 earlier
normalization system, to -1/297792. A seven-row exact certificate excludes
every strictly positive fifth-grade boundary above the original fixed
fourth-grade table from sixth-grade continuation. A previous exact fifth
witness independently fails the same pair, with demand ratio 561/536.
Thus that original finite fixture is not an all-depth seed, although its
fifth-grade certificates remain valid. The prior equality inheritance and
872-dimensional admissible region were one-stage results, not an induction.
Ten checks pass; no reserve tuning, seventh-grade expansion or prior-data
refit is attempted. Next trace the compatibility condition to freely variable
fourth-grade data before selecting another seed. Other fourth-grade states,
including the altered example, and full all-depth existence remain open.

`frontier_backward_compatibility_audit.md` traces two sixth-core conflicts
back to fourth-component relations z_41=z_203=(4/9)z_16 with the saved
grades zero through three fixed. Joint symbolic propagation leaves zero
ratio-loop residuals; eliminating fifth-grade normalization rows and then
earlier fourth-grade rows yields the two affine conditions. Their augmented
rank is 240, giving a nonempty 870-dimensional positive earlier slice,
not a dimension claim for sixth-extendable states. An exact reconstruction
reduces both weights from 1/23760 to 1/53460 and redistributes freed mass
through private components, changing 124 components in 22 earlier rows.
All prior equations and all fifth-grade budget inequalities hold. The first
condition removes eight of sixteen clashes; both remove all numerical core
clashes in the rebuilt test. However, its positive fifth-grade continuation
still fails 148 sixth budgets, with worst forced mass 6621219/6307112.
No sixth-grade model is claimed. Next hold this repaired fourth-grade point
fixed and distinguish a bad fifth allocation from an unavoidable earlier
positivity obstruction. No physical rule, decoration or geometry is added.

`frontier_sixth_budget_freedom_audit.md` settles that distinction against the
fixed repaired fourth table. All 7502 fifth-component coordinates remain
free subject to rank-1676 normalization, giving a nonempty positive affine
family of dimension 5826. Every one of the 440 sixth-core equalities holds
throughout that family. However, the full 11456-row forced-budget census
contains 32 negative constant numerators, alongside 3514 positive constants
and 7910 nonconstant affine forms. Parent 1831 has two short original-row
identities (four rows for the core normalization, three for its budget)
forcing probability mass 1241/1206 and residual -35/1206 for every positive
fifth allocation. Both reserve-half and reserve-quarter controls reproduce
the exact excess while satisfying all earlier harmonic and spectator rows.
No optimizer is used. This excludes any nonnegative sixth continuation of
the fixed repaired fourth table, not other fourth tables or zero-support
fifth boundaries. The earlier equality repair is real but insufficient.
Stop fifth-only allocation tuning and deeper enumeration from this seed;
next test backward-imposed equalities and positivity jointly over earlier
state variables. All-depth existence, quantum dynamics and geometry remain
open, and no new rule or preferred state is introduced.

`frontier_joint_earlier_audit.md` supplies a positive sixth-grade witness,
not just another necessary condition. The 32 previously unavoidable budget
failures trace to eight distinct affine inequalities in fourth-component
weights. A first joint candidate exposed 48 further core clashes; exact
backward identities classify these into six additional relations. Together
with the two prior relations they require z26=z188=z16,
z41=z203=(4/9)z16, and z368=z412=z425=z609=(10/9)z16. The named earlier
affine rank is 246; this is not a classification of all extendable states.
An equality-preserving earlier-state line has all known inequalities strict
for 0<a<1782/8897. At its midpoint a=891/8897 every sixth core equality holds,
but the first fifth allocation still fails 24 budgets. Holding that new
fourth table fixed, the complete fifth-freedom budget census has no negative
or zero constant obstruction. An exact affine allocation interval
8235238/4778233<lambda<2 supplies a positive fifth table at its midpoint.
The existing reserved-slack construction then produces all 123141 positive
sixth endpoints, with 440 compatible core rows, 143306 exact sixth ratio
generators, no failed budgets and minimum H6=3/68093985817088. The smallest
residual fraction is 330307/2054424064, positive but not depth-uniformly
bounded by anything proved here. The verifier reconstructs 145 backward
certificates (including the optional generic-census prefix and controls),
checks every harmonic and spectator equation through grade six, and
confirms that grades zero through three and source certificates are
unchanged. The generic fourth-variable core census remains incomplete;
the finite witness does not assume it complete. No optimizer, seventh-grade
enumeration or new physical rule is used. Earlier fixed-table exclusions
remain valid. Next consolidate finite existence and investigate a preserved
compatibility structure, not assume that one positive lift implies an
infinite process or geometry.

`frontier_preservation_contract.md` consolidates the positive sixth witness
without constructing a seventh grade. The potential has H(B)=6 at the
prepared boundary; a specific action history has conditional probability
H(X)/6, while a canonical endpoint has probability m(X)H(X)/6. The exact
ledger counts 873865 histories over 123141 sixth endpoints and verifies
unit aggregate mass at every grade, along with all 15565 harmonic rows and
the spectator generators. Fixed-past one-layer convexity passes an exact
midpoint control. In contrast, averaging two valid fifth prefixes with
different fourth data preserves positivity and harmonic normalization but
fails 3994 fifth spectator generators; a stored nonzero rational residual
verifies the mixture cross-term identity. Arbitrary mixing therefore does
not preserve this scalar contract. A self-contained diagonal argument shows
that all-horizon feasibility with the same fixed prefix would yield an
infinite nonnegative solution of the cross-multiplied equations. Strict
full support additionally requires protection against collapse of fixed
coordinates, equivalently existence of some positive grade-by-grade floor
profile independent of the eventual horizon. Floors may decay with grade;
no common positive bound across all grades is required. These are conditional
criteria, not a new all-depth existence result. No invariant positive family
has been found. Next investigate whether reusable overlap identities can
generate and preserve the compatibility conditions, while retaining full
archives until a reduction is proved.

`frontier_overlap_normal_form.md` supplies that first structural reduction:
in the native unit-weight, positive, full-marked-archive model, all independent
two-birth squares at a parent share one factor chi. Independent triples
transport chi between first-action successors. Maximal-event pair deletion
then proves an all-size parameterization of every next-layer spectator-ratio
solution by cube-connected chi components and private one-maximum terminal
values. Thus earlier valid ratios always admit a positive next ratio layer;
this is a proof of conditional ratio integrability, not an extrapolation of
the census. A parent has a private successor exactly when it has at most two
removable new maxima; every other parent has its successors in one shared
component. Together these give an all-size necessary and sufficient one-step
normalized positive extension criterion: core demands on a shared component
agree, and every outside row has positive residual after forced contributions.
The exact audit verifies 89454 square formulas, 8604 commuting triples, and
every ratio component and relative factor through grade six, where there are
336 shared chi components and 57503 private terminal values. An arbitrary
positive ratio-only assignment fails all 13592 sixth normalization rows;
normalization is not supplied by overlap coherence. Two histories with the
same unmarked causal order and live registers have different exact chi, so
the archive cannot yet be discarded. No grade seven is built. No invariant
positive family or infinite process has been obtained. Next study evolution
of the core demands and residual budgets in this normal form, rather than
returning to larger enumeration or treating the one-step criterion as an
induction theorem.

`frontier_load_transfer.md` makes the remaining one-step constraints explicit
in the square coordinates. For a shared successor P_a, deleting an untouched
maximum c gives H_new(P_a)/H(P)=chi_[P\c] H((P\c)_a)/H(P\c).
With data through n-2 fixed, the transferred sums are linear in H at n-1;
core normalization demands agree iff their positive loads agree linearly.
Every outside parent has at most two removable new maxima and thus touches
at most two shared components. Its remaining budget test consequently has
degree at most two, independent of finite depth (not independent of the
number of variables). Through grade six no outside row sees two forced
components, so the entire fixed-older-prefix next-extendable region is
polyhedral and convex. The saved fifth-allocation segment has all core
agreements throughout, but positive sixth extension only for
t>4117619/4447926 up to t=1. The limiting private budget vanishes exactly
at the threshold while the fifth prefix stays positive. One of the two core
loads varies along the segment: an attempted fixed-load shortcut failed its
assertion and is explicitly rejected. All source witness equations, 25492
multiple-deletion checks and every original ratio-graph residual match
exactly. This generalizes the algebraic description, not the finite horizon;
no seventh grade, invariant growth family, or infinite process is produced.
Convexity under fixed-prefix mixing is not closure under growth. Next seek
an explicit recursive closure for these load and budget constraints, or an
obstruction; another isolated positive allocation would not settle it.

`frontier_quadratic_cube_recurrence.md` finds an explicit local recurrence.
On a maximal-deletion cube of m>=3 independent births, square factors are
radial on proper ranks. Set q_0=1 and q_(r+1)=q_r/chi_r. Rescaled rates
R=q_r p are unchanged by unrelated cube toggles. A prospective native action,
identified by full input-version provenance, is enabled according to at most
two cube bits; hence the total rescaled weight has degree at most two. Proper
normalization fixes it as q(r)=1+r(q_1-1)+binomial(r,2)(q_2-2q_1+1). The
required top factor is q_(m-1)/q(m), yielding the local recurrence
chi_next=1/(3-3 chi_1+chi_0 chi_1). The exact verifier checks all 12332 outgoing
probabilities of the 16 grade-four and 440 grade-five three-maximum cores,
plus 80 grade-six four-maximum cubes using only known deleted-context rows.
One local seventh demand is 8184/13613; no seventh endpoint or globally
consistent seventh table is constructed. The original failed fifth fixture's
parents 311 and 12578 obey the local recurrence but demand 141/268 versus
94/187 in one shared component. Their chi_1 agrees, so compatibility would
force their differing chi_0 values to agree. The repaired pair has identical
inputs 162/8897 and 44485/131511, yielding 43837/87296. This explains the known
backward restriction in square coordinates. It does not supply global
recursive closure: cross-cube agreement and positive narrow-row allocations
remain. Cube rank is not global time or total event count, and no universal
polynomial ansatz is adopted.

`frontier_overlap_product_compatibility.md` turns local recurrence into a
cross-context core test. Choosing any three removable maxima of P gives
L_P=3-d_P H(P), where d_P=(3-alpha)H(X_a)/(H(X_ab)H(X_ac)) depends only on
older data. In current ratio coordinates H(P)=s_P z_j, core parents in the
same next component require a_P z_j=a_Q z_k. Positive solutions of this core
subsystem are classified by coefficient signs, zeros and multiplicative
cycle consistency; normalization and narrow budgets remain separate. All
320 triple choices at the 80 four-maximum sixth parents give identical d_P.
The finite core groups are: 16 target-fifth rows using current coordinate16;
424 target-sixth rows using coordinate10; and 16 target-sixth rows using
coordinate485. In the repaired fixture all coefficients within each group
are equal. Consequently all positive normalized spectator-compatible H5
over the repaired H4 pass sixth core agreement, not just the saved H5.
The original H4 instead forces 7365600 z_10=6771600 z_10 with z_10>0, a
self-loop obstruction reproducing the whole-family exclusion. With repaired
H4 fixed, the pre-reallocation H5 still fails 24 narrow budgets and the final
H5 fails none. The single-forced-component inequality is S_PC+J_C<3 with
J_C=a_P z_j; the earlier budget conditions have not disappeared. No seventh
graph or recursively preserved family is produced. The next requirement is
to select allocations compatible with the following generation of coefficient
tests as well as present positive budgets, not merely to pass the current
core network.

`frontier_targeted_next_overlap_repair.md` tests one following generation
without seventh endpoints. The overlap graph on existing fifth states has
13538 vertices, 77074 cube edges and 1344 components. A scan stops at a
same-coordinate conflict after 117 sixth core parents: parents 3918 and 6474
demand unequal next factors in one future component. Explicit paths of seven
future cube edges and fourteen current ratio edges certify the obstruction.
Thus the saved H5 admits no positive H6 that extends positively to seven.
The old affine H5 reallocation line has its only equality root between 76
and 77, outside its full positivity interval
(-4778233/4447926,4778233/4447926). In the broader fixed-H4 ratio family the
condition is z357=(15039755710/1659540069)z10. A targeted update of z357 to
8897/68743429920, with proportional private-pool compensation in seven
fourth rows, changes 45 H5 values and preserves all data through four.
Every fifth equation, all 440 sixth core agreements and all 13152 sixth outside
budgets pass exactly; the minimum residual fraction remains 330307/2054424064.
A positive revised H6 therefore exists by the one-step theorem, but no revised
H6 array is written and the old H6 must not be paired with the repaired H5.
The selected future equality now holds for any compatible sixth allocation.
Remaining seventh core conditions and budgets are untested. This is a
constructive current-viability-plus-one-future-condition result, not a complete
seventh gate or an infinite process. Next compile the remaining future core
conditions in reduced coordinates and test joint feasibility with known budgets.

`frontier_joint_next_core_feasibility.md` completes that joint core test.
All 7908 sixth core parents fall into six prospective seventh groups, each
using one current sixth ratio coordinate. Symbolic coefficient comparison
over the full H5 ratio family gives 38 distinct affine conditions; the
targeted seed fails 29. Current normalization has exact rank 1676 and the
joint system rank 1714. Joint linear feasibility with all 11456 nontrivial
sixth budget inequalities yields a candidate converted to exact rational
coordinates, with every equality exact and every coordinate/budget strictly
positive. The resulting relative-open finite family has dimension 5788 at
fixed repaired H4. A reserved-half reconstruction produces all 123141 positive
sixth endpoints, verifies 143306 ratio generators and all harmonic rows,
and has minimum residual fraction 861/252032 before free allocation. Direct
native probability sums verify all 7908 following-core loads using 238854
transferred action terms; all six groups agree exactly. The reconstructed
sixth array is reproducible and hashed, not duplicated in JSON. No seventh
endpoints are created. Seventh outside budgets and all-depth closure remain
open; the next gate is their positivity via existing-state deletion transfer.

`frontier_wide_sector_preservation.md` supersedes that census-first next step
after the user's methodological regroup. A connected internal-diamond graph
on states with at least four live carriers propagates successor-chi equality
to arbitrary histories staying in that wide region. Conditional on an
all-depth positive native solution, every such cone therefore has
q(r)=1+A r+C r(r-1)/2 and chi_r=q(r)/q(r+1), not merely a quadratic on each
independent cube. Rebasing gives (A,C)->((A+C)/(1+A),C/(1+A)). A co-owned
two-transport mixed difference is the positive sum of the old Kc and the
rescaled new Ki/F probabilities, forcing C>0; a split supplies such a pair
from every wide state. The formal positive-polynomial family is invariant
under rebasing, but no positive action allocation or all-depth H is supplied.
The existing older positive sixth witness is reverified on 156238 ratio
generators; 88 wide cones, 1965 state comparisons and 96 positive curvature
patches pass exactly. A three-carrier countercontrol and 44 double-F edges
leaving the wide region keep the domain restriction explicit. No new horizon
or state repair is made. The seventh-budget census remains paused; the next
proof target is a positive native action-rate realization of these quadratic
sums and its narrow-front exit/reentry compatibility, not another finite fit.

`frontier_crossed_join_obstruction.md` closes that native realization search
negatively. In a four-live-carrier entrance with two incomparable co-owned
pairs, two retaining Kc moves on each side give
D00+D22-D20-D02=4C. At both diagonal corners, the two complementary crossed
Ki diamonds have comparable-owner zeros in their mixed contexts and force
2C=2I+D+E, with I the old within-owner Kc sum and E the new cross-pair sums.
Combining them gives D20+D02+2I00+2I22+E00+E22=0 with every term strictly
positive. The certificate constructs only 21 named parents, all width four,
and 322 complete native action nodes; 148 licensed spectator identifications
reduce an integer row combination to 52 positive rate classes with total
coefficient 56 while all three quadratic RHS coefficients vanish. A separate
verifier replays native parents, validates each comparison, recomputes graph
components, and confirms the certificate without importing its generator.
The analytic dependency is the derived wide-sector quadratic, not an extra
ansatz. Finite depth accounting excludes a full positive prefix through
grade nine above the prepared boundary; no grade-nine census is performed
and this is not a minimal-horizon claim. Earlier finite witnesses remain
valid. The unchanged full-support native scalar contract therefore admits
no infinite H, but this does not exclude CST, decorations, or quantum growth
in general. Allocation tuning stops; the next step is independent referee
audit and an explicit review of the assumption package, especially scalar
spectator independence for disjoint versions sharing old owners. No menu,
support, spectator, or state assumption has been changed.

`frontier_crossed_join_referee_audit.md` records a fresh-context assistant's
analytic acceptance and a standard-library-only independent-semantics check.
The latter imports no project code, reconstructs causal ancestor sets and
live ownership, uses topological serialization instead of recursive signatures,
and verifies all 21 native parents, 322 complete action nodes and 148 licensed
spectator identifications. It recovers 174 rate classes and the 52 positive
zero-sum terms with total coefficient 56. The comparisons split into 100 with
no shared input owner, 32 with one and 16 with two; a stale-version negative
control is rejected. The analytic review accepts the wide-history induction,
quadratic dependency, crossed-join legality and grade-nine sufficient bound.
No mathematical repair is needed. Wording is sharpened: the axiom is relative
spectator-odds invariance with common chi rescaling, not chi=1 or ordinary
statistical independence. This is internal validation, not external peer
review or physical justification. Tuning cannot repair the identity because
all normalization coefficients cancel; genuine free state data and empirical
parameters remain conceptually distinct from diagnostic fitting. The next
work is an explicit provenance/justification audit of the assumptions, not
another allocation or an unannounced replacement spectator rule.

`spectator_odds_provenance_audit.md` traces that rule to the explicitly added
connected spectator equation, not the earlier quantum-map composition theorem.
The isolated full-archive construction had already supplied a correlated
full-support central counterexample to unconditional promotion of those odds.
An exact 15-check semantic audit reconstructs the fixed-total-zero uniform
split and native transport records: ignoring the edges changes live purity
from one to 1/9 without removing the charge correlation. A supplied complete
binary read has conditional charge odds 16/9 and 9/16, before and after that
decoherence, while unread local statistics are unchanged; all 6561 two-carrier
matrix units pass the marginal check. These are read outcomes, not native
occurrence alternatives. A general linearity argument further proves that a
branch preserving an exact prescribed isometry conditionally on every input
can only have state-independent selection probability at a fixed archive.
State-dependent selection therefore requires explicit backaction or a changed
domain/specification. The event/log/carrier/publication/access/selection ledger
is consolidated; neither full archive access nor a replacement law is assumed.
The no-go remains intact. Next classify selection/backaction on the delivered
interface under inherited conservation, archive retention and independent
composition, before choosing effects or attempting full-menu normalization.

`selection_backaction_classification.md` completes that fixed charge-only
interface analysis with 18 exact controls. Gauge-neutral branch effects have
algebras of dimensions 9 for unary regular inputs, 81 for two independently
gauged parents, and 729 for a co-owned pair (nine 9x9 total-charge blocks).
The general multiplicity-block formula classifies amplitudes and effects,
without selecting their coefficients or conditional backaction. A full-support
co-owned read distinguishes coherent and decohered neutral pairs with outcome
probabilities 16/25 and 88/225; it respects gauge matching, input exchange and
GL(2,3). The same off-diagonal filter fails independent-parent matching.
Crucially, full next-birth instrument normalization forces aggregate native
candidate effects to be charge diagonal at arbitrary finite width: an
equal-total off-diagonal Kc entry changes both consumed charges, and Kc is
the only candidate consuming that co-owned pair. No other term can cancel
that matrix entry in the identity row. Internal read outcomes may cancel
their off-diagonals within Kc and remain coherence-sensitive. The proof uses
neither spectator odds nor strict positivity; 7776 exact matrix-unit witnesses
test its support argument, and 26244 fixed-map columns pass disjoint interchange.
This is a necessary condition for exclusive full-domain instruments on the
unchanged charge-only menu, not a theorem about coherent unrecorded alternatives,
neutral-stamp extensions, or an all-depth growth law. The already supplied
reflection mixer disproves automatic diagonal-algebra closure: a later charge
read pulls back with off-diagonal entry -14/81, and two neutral inputs with
identical populations but opposite relative phase give later read probabilities
25/162 and 1/2. This is a prescribed-operation countercontrol, not a realized
autonomous selector. The next task is joint operator normalization and
context-composition for the classified blocks, not another delayed-read test.
No growth rule or fitted parameter is adopted.

`joint_instrument_normal_form.md` puts normalization and disjoint CP-map
consistency into one necessary-and-sufficient reduction on the fixed local
instrument interface. Nonzero simple-tensor equality around a disjoint square
forces both local maps to rescale by the same positive pair-specific factor.
Dividing each map by its normalized effect trace gives a spectator-invariant
CP shape; the extracted scalars sum to one and obey scalar centrality squares.
The remaining operator equation is a pointwise weighted balance of centered
charge profiles. These CP shapes need not be trace-preserving or even
trace-nonincreasing by themselves; the actual scaled maps are the branches.
Pair-specific rescaling does not imply the old universal spectator-odds axiom.
A centered two-charge term is impossible for unique co-owned Kc, while Ki/F
terms must be opposite proportional, forcing their particular scalar odds
across disjoint extensions of those input versions. Sixteen exact controls
include 31 finite scalar rows, 44 native squares and a charge-sensitive menu
that normalizes on 891 assignments but fails a native T_A/S_B square with
3/80 versus 3/140. Fixed trace-preserving local maps coupled to any earlier
full-support full-archive scalar central law give a conditional all-depth
uncoupled assembly, not quantum backreaction or a selected law. Record-cylinder
consistency is not reversal of physical live channels by tracing new factors.
The genuinely coupled all-depth class remains undecided. Next test scalar
central compatibility with the restricted Ki/F odds required by nonzero pair
profiles, allowing the ancestry dependence actually permitted by the theorem
rather than imposing a universal ratio or tuning another finite prefix.

`bottleneck_pair_coupling.md` supplies a deliberately restricted positive
existence control. For any positive full-archive scalar central law, at an
incomparable pair comprising the entire live front set
E_Ki=k I+gamma M and E_F=f I-gamma M, gamma=epsilon kf/(k+f),
0<epsilon<1, with a centered bounded diagonal pair interaction M; all other
effects remain s_a I. The complete rows normalize and every effect stays
strictly positive. A disjoint outside operation cannot create or eliminate
the last outside carrier, so guarded edges never occur in disjoint squares;
all such squares reduce to the original scalar law and fixed local maps.
This proves an all-depth state-sensitive family under the current contract,
but evades rather than solves nonvacuous spectator-ratio constraints. These
guarded joint births are global causal posts, not generic bulk interactions.
An existing co-owned mixer converts two equal-population phase inputs into
different later pair statistics. The coupling changes the probability of
an unmarked three-birth fork: retention permits two incomparable successors,
fusion cannot within that window. The general gap is B_X gamma 49/144>0.
One fixed finite reference gives 343/416160; it is not asserted to extend
unchanged to infinity. Nineteen checks include 77 finite rows, 104 squares,
and 340 future support histories. Adjoining a third prepared carrier switches
off the effect (normalized Ki profile gap 7/68), exposing failure of padding
naturality. Removing the guard preserves positive normalized rows but fails
a Ki/T_C square, 3817/573750 versus 44/6375. The same-grade outside T_C/S_C
reference Ki/F ratios are 11/6 and 18/11. No local fundamental rule is adopted;
the global-front guard, scalar boundary law, profile and epsilon are supplied.
The hard next target remains a positive scalar central family with nonzero
pair profiles on a spectator-connected class containing actual outside births.

`pair_outside_process.md` treats that actual-spectator class, not a full-front
bottleneck. For a fixed pair of original live versions, central squares make
Ki/F ratio invariance equivalent to equality of the auxiliary scalar outside
transition kernels after Ki versus F. Iterating gives the same stopped outside
process until first contact with a join output, including equality of aggregate
contact probabilities. All cross joins remain enabled and count as contact
when they touch a join output. This is not quantum no-steering: the scalar
weights are normalized-effect-trace components, and Ki/F filtering may still
condition entangled spectators differently. Two ratios fixed in advance, 1
and 2, admit exact positive finite H witnesses through four births from the
prepared three-carrier boundary. Each checks 1260 scalar rows, 5586 independent
squares, 40 actively coupled contexts with outsiders, 3240 charge rows and
408 positive cross-join edges. Neither finite witness is claimed to extend
unchanged to infinity or to select a representative physical law; their
arbitrary boundary bias is displayed explicitly.

The same document proves an all-depth first-contact identity independently
of pair matching. For an initially enabled actual-version event a, moving a
across intervening outside births and counting cylinders stopped at first
output contact gives p_a E[tau_a | a now] = P(a ever occurs) <= 1. An initial
insertion bound first excludes an infinite untouched tail; the stopped-cylinder
identity then proves the stronger finite-mean statement. Under the native
menu contact is the first causal descendant of a newly born event. This is
not an assertion about each individual output, immutable archive records,
permanently idle prepared boundary points, or a proper-time clock. The
identity also holds for actual exclusive CP-history probabilities under full
CP squares. In the matched scalar pair, a common mean L gives
R_Ki=k L, R_F=f L and (k+f)L<=1. Twenty-four finite initial-candidate controls
check the insertion bijection. A separate exact countercontrol rejects the
positive normalized survival kernel S_n=1/(n+1): it contacts almost surely,
but at initial join probability 1/2 its stopped insertion mass already equals
55991/55440>1 by lag 10. No simulation of an infinite tail is used.

The all-depth positive coupled spectator family is STILL OPEN. The next
mathematical task is compatible positive central extension of a common
finite-mean stopped outside kernel through both contact boundaries, retaining
native cross joins. Another fitted terminal layer is not the general solution.

`pair_contact_sector_extension.md` advances the all-depth extension problem
without a new horizon fit. Ki's original outputs either have one dormant
member, have a common first use (necessarily Kc), or have distinct first users
that are necessarily incomparable. The last statement uses the native ban on
distinct comparable-owner joins. The earlier first-contact theorem excludes
neither-used forever for a new birth, not permanent dormancy of one output.
Even full support plus centrality alone need not imply individual-carrier
fairness. First-contact boundaries overlap in the separate-use sector:
independent T_A/T_B orders can exit through different first contacts yet reach
the same marked endpoint. Arbitrarily attached positive normalized continuations
give 1/8 versus 1/16 and fail centrality.

There are exact paired endpoint constructions for the other sectors. An
arbitrary F history maps to Ki with one permanently dormant original output;
Ki followed by Kc maps to F followed by S and then arbitrary native suffixes.
The paired full histories have an order-preserving bijection, including real
outside histories and cross contacts. Native common caps plus forced infinite
T tails give normalized projective central component measures at all depths.
Mixing each pair at r:1 preserves the restricted Ki/F ratio. A positive
countable mixture, including measures that preclude the designated join,
is positive on EVERY nonfork finite cylinder at the fixed prepared boundary.
It is nonetheless zero on the legal Ki(A,B),T_A,T_B cylinder and every
separate-first-use fork. Therefore this family FAILS the requested strict
full-support gate; neither its zero nor its cap construction is a new axiom.
For fixed r, full support exists iff each remaining fork-bearing cylinder has
a supporting normalized central measure obeying the same linear matching
equations. Sufficiency follows by mixing those measures with the nonfork
support family. This is a support reduction, not a general no-go.

A second, non-isomorphic construction does carry the fork: replace Ki by F
and insert S below all old Ki descendants. Deleting S has exactly tau
preimages, where tau is the old join's contact lag. Partner prefix weights
therefore differ by E[tau | outside prefix, Ki]/Z. The exact example has
10 versus 12 presentations and Ki/F prefix-mass ratios 24/25 before outside
T_C and 6/5 after it; the corresponding conditional means are 5/4 and 1.
Both capped partners extend to infinite tails, but a constant mixing weight
cannot remove the conditional tilt. A full-Ki-support capped boundary mixture
with constant conditional contact mean would suffice to remove it and complete
the support construction; no such mixture has been found or assumed. This
is a proposed analytic route, not a necessary condition on every possible law.
Fifteen exact controls include six paired fixtures, native replay of all
presentations, forced-tail count invariance, 10417 first-use census prefixes,
1664 cross first contacts and the explicit fork-support rejection. No new
geometry, physical clock, selected dynamics or quantum-record equivalence
is claimed. The next task is the positive boundary-mixture problem for the
fork's conditional contact-mean tilt, not another fitted terminal layer.

`geometric_fork_boundary_mixture.md` constructs an all-depth positive solution
of that tilt problem on selected fork support. A finite internal fork template
is interleaved with arbitrarily many native T births on an actual C lineage;
in one template the lineage fuses with a retained output before the other
output is used. Every capped history has weight p^m(1-p)^n/2, and the exact
negative-binomial series normalizes the infinite boundary mixture. Full marked
endpoint weights are presentation-independent. After every supported protected
outside prefix the first-contact lag is geometric with mean 1/p. F partners
receive endpoint weights p Z_j times the Ki weights, so their insertion tilt
cancels. Mixing the two sectors at r:1 gives a member of C_r for every 0<p<1
and r>0. Neither parameter is fitted or derived. At p=2/5 the pure-fork and
early-cross prefix controls each have Ki-sector probability 4/125, multiplied
by r/(1+r) in the paired measure.

This is NOT strict full support: S_C,Ki(A,B),T_A,T_B remains a legal zero,
including after mixing with the previous nonfork family. The new result
therefore excludes a blanket obstruction from forks or early cross contact,
but does not settle arbitrary spectator branching. Twelve exact checks cover
1628 rows, 22288 native disjoint squares, exhaustive capped presentations
through five stream births, exact analytic tail mass, 108 prefix ratios,
54 tilt comparisons and 48 contact-law comparisons. The next mathematical
target is a general supporting extension for arbitrary fork cylinders, not
another horizon fit or tuning of p. The stream is not a new clock register;
no full-support physical law, CP lift, geometry or QG result is claimed here.

`branching_forest_fork_extension.md` extends those two fork cores to arbitrary
finite unary spectator forests, with no depth/width bound in the proof.
Positive auxiliary probability budgets sum to one, are preserved by T and
split between the S children. Forest action weights total 1-p; core weights
total p. Cross contact can select any current forest carrier with its budget,
and the combined output inherits that budget. After the early cross the
distinguished lineage may split while other branches keep growing. The core
eventually continues by T on that lineage, alongside the continuing forest;
no terminal common cap or frozen spectator tail is needed. Coincident core
and forest T mechanisms are summed into one physical action, not separately
recorded. The bookkeeping is reconstructed from the full marked archive.

Normalization, budget positivity and disjoint-factor covariance prove an
all-depth central family. Every unary protected outside prefix has identical
Ki/F sector weight and join probability p, so mixing at r:1 remains in C_r.
First-contact hazard is p in both sectors. All 0<p,beta,alpha<1 and r>0 work;
none is tuned or derived. The old missing S_C,Ki,T_A,T_B cylinder has
Ki-sector probability 24/3125 at the rational control, times r/(1+r) in the
paired measure. The budgets are not physical decoration charges or a new
conservation postulate. The theorem generalizes spectator forests, not all
core interactions.

Full native support STILL FAILS: S_C,Kc(S0(C),S1(C)),Ki,T_A,T_B is legal but
zero, including in mixtures with the earlier families. This is a support
limitation, not a reconvergence no-go. Uniformly choosing the current forest
carrier also fails: a disjoint T/S square gives 27/1250 versus 9/625. Eleven
exact checks include 568 rows, 55172 native squares, 185 forest prefixes,
2220 ratio comparisons, 1480 contact-hazard comparisons, and replay of all
267 presentations of four nine/ten-birth endpoints (1620 further squares).
The next structural problem is a binary/reconvergence extension compatible
with normalization and overlapping native squares, not more tree depths.
No full-support law, local archive-read mechanism, CP lift or geometry is
claimed; arbitrary-fork-cylinder support remains open.

`reconvergence_spectator_extension.md` supplies a general Kc-free spectator
template extension. Any finite C-grown T/S/Ki/F history can be capped with
T/F and given its uniform-presentation spectator law plus a transport tail.
Wire insertions from either existing fork core preserve native incomparable
Ki/F input owners; the core follows a distinguished spectator lineage and
does not add causal shortcuts between unrelated spectator branches. Positive
target budgets split at S, remain separate at Ki and add at F. Constant
component shares p and 1-p normalize the all-depth coupled row. This is a
new boundary construction, not the old unary forest law with extra moves.

Core-tail and spectator-template T events can be physically indistinguishable
while leaving different template progress states. The construction sums
those role assignments with an exact posterior filter; it does not append
roles as physical records or pretend they are individually reconstructible.
Disjoint swaps give weight-preserving bijections of the assignment fibers,
so physical cylinder weights and posteriors are central. Before the protected
join only the spectator can act; both initial sectors have join-prefix mass
p(1-p)^n W(pi), giving C_r after the r:1 mixture. All allowed p,alpha and r
work, without selecting any value. A countable mixture can support every
Kc-free spectator-prefix/fixed-fork test, not every possible coupled history
or arbitrary core template.

Reconvergence followed by a fork is now positive: the F spectator control
has Ki-sector cylinder mass 162/78125, times r/(1+r) in the paired measure.
Full native support remains OPEN. S_C,Kc(S0(C),S1(C)),Ki,T_A,T_B remains a
legal zero. Inserting F(A,S0(C)) before that Kc makes its mapped owners
distinct and comparable, so the unchanged Kc template is not native. This
is a wire-insertion failure, not a no-go for Kc or for reconvergence.
Eleven controls pass: 290 rows, 16742 native squares, 888 ratio comparisons,
648 presentations of eight eleven/sixteen-birth fixtures with equal physical
posteriors (2480 additional squares), and 8908 insertion/completion replays
over 221 Kc-free spectator source histories through four births. The next
structural question is Kc-compatible gluing without altering the intended
history or adding a physical scheduler, not another horizon scan. The new
budgets and role summation are not physical charges, coherent interference,
selected dynamics, CP lifting, geometry or QG.

`kc_adaptive_spine_extension.md` constructs an all-depth matched family with
genuine Kc, forks and early cross contact. A distinguished spectator lineage
has an optional co-owned partner. While paired it offers T,S,Kc with fixed
spectator shares; after T or a cross consumes that lineage, its old partner
is left dormant and Kc is no longer offered. A new S creates a new pair on
which Kc can occur again. No required Kc is rewritten or repaired with hidden
transports, and coincident core/spectator T mechanisms are summed. All
spectator mode changes share an input with the affected core cross, so
disjoint squares remain central. The initial sector mixture is in C_r for
all supplied 0<p<1, sigma,kappa>0 with sigma+kappa<1 and r>0.

Kc then pure fork and Kc then early-cross fork have Ki-sector mass 9/15625
at the rational control, times r/(1+r) in the paired measure. This removes
the old simple Kc/fork zero but does NOT extend arbitrary spectator templates:
Kc followed by separate T uses of both spectator outputs and then the core
fork remains a legal zero, including in mixtures with the previous families.
No dormant-partner rule or preferred lineage is adopted as physical law.

Two exact repair obstructions are scoped to their hypotheses. Unilaterally
turning on a dormant sibling after a disjoint transport gives 33/10000
versus zero. In the older two-active-branch forest, scaling all pair-touching
actions by 1-gamma and allocating gamma R to Kc normalizes, but a disjoint
core B transport changes R from q+p/2 to q+p. Its square defect is
gamma p^2/4>0; the control gives 1/25 versus 1/20. This rejects that repair,
not arbitrary Kc-compatible central measures. Twelve controls pass over
1616 rows, 129316 native squares, 144 outside prefixes, 1728 ratio checks,
1152 contact checks, and 230 full endpoint presentations of eight long
fixtures (4184 further squares). The next structural target is joint
two-sided release from Kc under overlapping contact/cross equations, not
more Kc run lengths. Full native support, general core closure, selected
dynamics and geometry remain unresolved.

`two_sided_kc_release.md` separates a positive release law from the unresolved
global coupling. For two spectator ports and 0<k<1, a=(1-k)/2, the pair kernel
assigns T_L=T_R=a and Kc=k at co-ownership, T_L=T_R=a and Ki=k at
incomparability, and a+k to the lower-owner transport with a to the upper
at comparability. It is normalized and central at all depths; both release
orders after Kc have probability a(a+k)>0. It is a supplied restricted-menu
kernel, not a selected native full-support law.

For that unchanged pair kernel and unchanged outside share, a fixed positive
total cross share cannot be repaired by choosing different target weights.
At four full archives X0,XL,XR,XLR, the cross/transport squares give
yL=f y0, xR=f x0, xLR=xL, yLR=yR, f=(a+k)/a. Target normalization forces
xLR+yLR=2-f instead of 1; hence k would have to vanish. Target weights are
independent full-archive variables, not an active-only ansatz. Exact ranks
are 7 versus 8 for k>0 controls and 7 versus 7 at k=0. This is a fixed-share
graft obstruction, not a no-go for all joint growth laws. Subnormalized
cross weights Q(T_i) satisfy the natural squares but have state-dependent
total 1-k or 1; separately normalizing them fails (3/10 versus 6/25).

A positive marked-transport lift fixes S_C and Ki(A,B) in the prepared past,
runs the pair with share 1-b and T_B with share b, and replaces the N-th
left transport by F(A,L) without changing its channel weight. The ordinal
is along the local carrier history, not global time. For N=2, both ordinary
spectator transports can precede the cross. The post-cut Kc,T_L,T_R,F(A,L),T_B
cylinder has mass 243/160000 at the control, equally in both release orders;
further Ki/Kc remain supported. No scheduler outcome is appended.

This is ONLY a central continuation from a fixed expanded cut, not a C_r
extension from the original source. Simply activating the marking rule at
Ki fails a disjoint Ki/T_L square, 0 versus 4/45. Ten controls include 392
pair-release squares, 1410 lifted rows, 75236 native squares, and all 60
presentations of a ten-birth post-cut endpoint. The original global matching
and missing-cylinder problem is not solved by moving Ki into the prepared
past. The next target is joint positive completion of outside, cross and
initial Ki/F weights, allowing state-dependent cross totals; fixed-share
target tuning is excluded for this kernel. No full-support law, physical
trigger, CP lift, geometry or QG claim follows.

### Joint release resolvent: original-boundary normalization, not C_r

[The joint release construction](joint_release_resolvent.md) uses positive
harmonic continuation weights to normalize the entire process at once.
It starts at unchanged BASE and supports S_C,Kc,T_L,T_R,Ki(A,B),F(A,L),T_B
and further Ki/Kc. All 86 presentations of a nine-birth endpoint have mass
36504/7009765625; the former Ki/T_L activation square is now positive and
equal in both orders. The cross share varies with the spectator relation.

However, the obligatory F-then-S partner entering the identical Ki
continuation fails the protected C_r condition. With spectator raw operator
M, h_F=s(Lambda I-M)^(-1)h_K, so constant raw join coefficients match iff
h_K is an M eigenvector. For the one-way left-channel conversion family,
matching would also require a positive U_L eigenvector. Its fixed states
force eigenvalue one, the R comparable state forces the M eigenvalue u+v,
and the incomparable state forces kappa*h_C=0. Positive synchronization
excludes this for the whole specified family, not just its control weights.

Twelve checks pass, including 1208 rows and 59125 native squares. This is
not a member of C_r and cannot close the matched-support gap by being mixed
with existing C_r components. The next target is different Ki/F positive
continuations with common protected-context boundary data; identical split
simulation is a stronger construction choice, not the contract. No new
physical law, full-support theorem, CP lift or geometry claim is made.

### Asymmetric boundary matching: positive C_r two-sided release family

[The asymmetric continuation construction](asymmetric_boundary_matching.md)
closes the named two-sided-release/pure-fork/cross support gap inside C_r,
from unchanged BASE. The Ki branch retains its second output. The F branch
transports its single core output, crosses with L, then creates a new output
by an actual later S on the merged lineage. These are different native
futures, with positive harmonic functions h_X and h_Y satisfying
U_L h_X=U_L h_Y. Their common cross source g gives the same pre-cross
potential v=((Lambda-1)I-M)^(-1)g. Initial raw weights r and one therefore
give H(X_Ki)=r H(X_F) at every protected context, including zero=zero off
support. The obligatory identical-pre-cross-split obstruction is untouched.

The proof covers an open positive parameter region; parameters are supplied
supporting-measure data, not selected physics. Thirteen checks include 4941
rows, 198766 native squares, 369 protected ratio contexts and all 656 full
presentations of four positive fixtures. The original seven-birth cylinder
S_C,Kc,T_L,T_R,Ki(A,B),T_A,T_B is supported, as are early and late crosses.
Unlike the prior unmatched joint law, this family can enter a C_r mixture.

Strict full support is still false for this component (S_C,S_L is zero).
Nor is the law unique: two continuations with identical boundary data give
post-cross split probabilities 4/19 and 2/19. Next consolidate the common
positive boundary-source construction into a reusable native gluing result;
arbitrary spectator branching and core templates remain open. No CP lift,
physical parameter choice, geometry or QG result is claimed.

### Finite native boundary composition theorem

[The composition theorem](native_boundary_composition_theorem.md) consolidates
the asymmetric family into a reusable conditional result. A transient module
with raw internal operator A, exit map B and admitted downstream harmonic
data h completes as v=(Lambda I-A)^(-1)Bh. Positive completion, one common
Lambda, recoverable full-archive bookkeeping and all mixed native raw squares
give an all-depth normalized central law. Entry transfer equality is the
exact protected Ki/F matching condition within that realization. Finite
acyclic compositions associate by block elimination; no depth-by-depth
reproof is needed once all native seams are certified.

The certificate retains two distinctions: aggregate exit-source equality
does not preserve each named exit probability, and equality on admitted
harmonic data is not an unrestricted operator identity. In the current
family, X's harmonic space is one-dimensional and the two transfers agree
on that entire positive cone; their unrestricted difference has rank one.
Thirteen controls pass, including 23 native phase/relation representatives,
807 squares and exact contraction bounds 14/19,18/19,16/19. The previous
full-prefix certificate is hash-verified, not re-counted as new work.

This composes certified native realizations; it does not synthesize new
interfaces, establish arbitrary branching or strict full support, or justify
infinite nesting. Variations of s,tau change raw dynamics and are not thereby
state freedom of one fixed law. No physical parameter selection, CP lift,
geometry or QG claim follows.

### Live spectator graft with matched reconvergence

[The live-branch construction](live_spectator_branch.md) adds one native
spectator S_L to the asymmetric matched family, with both children active.
The S0 child continues as primary L; S1 starts an unbounded unary T/S forest
of conserved auxiliary raw budget delta. A leaf of budget m is used next
with probability m/Lambda until its first use, hence almost surely acts.
No uniform waiting-time bound across generations is claimed. The budgets
are probability data, not the physical decoration conservation law.

Post-graft harmonic weights and synchronization coefficients are solved
jointly with the delta I side contribution. Their I/L values match the old
potentials, so replacing a portion of T_L's raw weight by S_L preserves the
aggregate interface contribution, not the individual T_L probability.
The original protected Ki/F ratio survives before and after the graft,
from unchanged BASE. Kc, pure forks, crosses and later reconvergence remain
supported. Thirteen checks include 40 independent harmonic rows, 44434
native squares, 65 grafted protected contexts and 1890 complete fixture
presentations. This combines the older unary-budget mechanism with the
newer matched reconvergence family; unary forests alone were not new.

Only one primary graft is included; side descendants cannot rejoin or cross
into the primary pair. Further primary S in phase D and A/side fusion remain
legal zeros. Side rejoining, not another unary-depth scan, is the next
distinct interface problem. No full-support, physical dynamics selection,
CP lift, geometry or QG claim is made.

### Side rejoining: local existence versus unchanged entry matching

[The side-rejoin gate](side_rejoin_transfer_gate.md) tests converting part
of one side carrier's raw transport budget into native fusion with primary L.
From a fixed post-cross cut, a positive resolvent yields a normalized central
continuation, almost-sure fusion and subsequent primary Ki/Kc. This is an
all-depth local statement with a transport-only side carrier, not the old
arbitrary unary forest or an original-boundary C_r extension.

The unchanged old I/L entry values cannot both be retained with the specified
primary raw kernel and post-fusion continuation fixed, even allowing a common
downstream harmonic rescaling. Exact elimination requires rate -25/44, so
every positive rate in this candidate family is excluded. At rate 1/8 the
aligned L defect is only 122/294631; exact failure is not a claim of a large
physical effect. The zero-rate closed harmonic component is treated separately.

Eight checks pass: 896 normalized rows, 48984 native disjoint squares
(41932 zero-weight) and 56 equal-weight presentations of a seven-birth
post-cut fixture. These validate the native realization, not the full programme.
Next is joint feasibility of changed primary continuation and entry maps,
not more rate tuning or a general no-go claim. No physical dynamics selection,
CP lift, geometry or QG result is inferred.

### Joint rejoin matching: coefficient repair, native attachment still open

[The joint interface gate](joint_rejoin_interface_gate.md) solves the earlier
four equations with primary Kc now free. For every 0<j<1/4 it gives
v=(2/3,1,1/2,(7/4+j)/(11/4+j)) and
k=261/176+j/4-3j/[2(11/4)(11/4+j)]. The correction to k is positive;
the weighted contraction is 1-3j/19. This certifies a normalized, central,
eventually fusing continuation on the same fixed-cut domain. Its I/L entries
and the reduced upstream K/F matching equations remain exactly unchanged.
The rate is supplied and the compensator derived within the chosen family;
no physical coupling is selected.

Native attachment is not automatic. A six-birth native preparation admits
F(L,D) before a disjoint T_R makes D incomparable to R. Activating fusion
only after that readiness predicate holds gives raw products 0 versus j.
The naive switch is rejected, and no original-BASE C_r extension is claimed.
The former unary side forest has also not been attached to this transport-only
component. Eight checks include 64 reduced upstream rows, 12246 fixed-cut
squares and 56 equal fixture presentations. Next: reachable three-carrier
causal interfaces and their entry maps, not further rate tuning.

### Three-carrier rejoining: twelve-state causal closure

[The complete owner-interface gate](three_carrier_rejoin_interface.md)
replaces the disjoint-readiness switch by fusion whenever its actual L,D
owners are incomparable. All 29 three-owner preorders are enumerated and
realized natively. Both placements of the side graft are retained: the
15 reachable owner types have a 12-state labeled dynamical quotient.
The four release sectors (neither child advanced, D only, L only, both)
contain 2,2,4,4 primary-relation states. The 11-type/eight-state sector
after a later primary advance is not the complete interface.

The release transitions are monotone. Two elementary row-subcritical blocks
feed an eight-state block with weighted contraction 1-3j/19. This proves
positive completion and eventual fusion on the reachable interface for all
0<j<1/4 within the supplied law family. At j=1/8 the former failed square
has equal raw products 1/8 and conditional probabilities 4/361. The native
certificate checks 1874 squares, including 1642 zero-weight squares.

Actual entry fibers remain the obstruction to an unchanged splice. A cross
with the same incomparable primary pair has weight 1 or 9757/19346 according
to the side's release status. The L-only potential is strictly below the
both-advanced potential throughout the rate interval, so common rescaling
cannot restore the old pair-only entries. Direct graft-after-cross entries
also require the two initially unadvanced sectors. These are harmonic
weights, not a claimed macroscopic effect. The finite causal-release summary
is exact for this restricted law, not an identification of archived geometries.
Next is K/F and entry-map matching on all twelve states. No original-BASE
C_r extension, arbitrary side forest, selected physical law or QG claim follows.

### Original-boundary closure of the one-side-rejoin construction

[The joint original-boundary construction](rejoin_original_boundary_matching.md)
builds a positive normalized central scalar law in C_r from unchanged BASE.
It supports one transport-only side graft, release and fusion, followed by
primary reconvergence. The graft can precede or follow the core cross; on
the F branch, side fusion can precede or follow its real delayed split.

The repair matches Y's active and L-only causal-release entries together.
At j=1/8 this forces Y_g's C value to 67639/106720, with positive sync
coefficients 763843/541112 and 106720/67639. The ungrafted X and Y
continuations and the D/K/F predecessors are then recomputed backward
using actual graft and cross maps. K/F potentials agree before and after
grafting, proving the original protected ratio for arbitrary r>0. This is
not preservation of the old full probability measure or pair-only entries.

All nonterminal blocks have strict positive-vector transience certificates.
The finite native audit retains every live-owner relation, not just the
smaller spectator summary: 369 reachable states, 20 protected contexts
(15 grafted), and 24103 squares (21121 zero-weight), repeated at three
supplied (r,j) controls. Four full marked fixtures contribute 1000 complete
presentations from BASE. A positive unmatched F partner still passes active
I/L matching but fails the full protected ratio, confirming the release-aware
condition is doing real work.

This closes the restricted one-side-rejoin attachment problem. Side S,
repeated grafts and pre-cross side fusion remain legal zeros; the former
arbitrary unary forest is not retained. The construction has at most five
live carriers and eventually three. It is a supplied supporting-law family,
not selected physical dynamics, a CP lift, emergent geometry or QG.
Next priority: consolidate the existence theorem and its assumptions before
opening another menu-extension gate.

### Regroup after the original-boundary side-rejoin closure

[The scoped synthesis](side_rejoin_programme_regroup.md) closes this scalar
attachment line without promoting its chosen rates to derived physical laws.
The causal-release summary repairs a specific loss of predictive information;
the new supporting measure does not preserve every old prefix probability or
the earlier arbitrary unary forest. All nine source hashes match the saved
certificate; no new simulation or physics-pass count was added.

The next recommended target returns to the existing joint-instrument normal
form: test a nonzero opposite Ki/F charge profile on this protected-ratio
family, with full local CP maps, complete records and genuinely disjoint
spectator histories. Scalar ratio matching supplies one necessary ingredient,
not a completed CP lift. Keep live character charge, edge-incidence views and
auxiliary raw rate weights distinct. The recommendation is not yet executed;
full support, selected dynamics, observer/publication assembly and QG remain
outside the result.

### Charge-sensitive CP assembly on the side-rejoin support

[The operator assembly](side_rejoin_cp_assembly.md) passes with the scalar law
and its support unchanged. Fixed opposite charge profiles on the original
input versions give complete local CP instruments at arbitrary depth under
the existing contract. The finite interface has 136 nonvacuous charged
spectator squares, 104 with the side present, within 24103 native squares
including zero support. Full named Kraus-column controls supplement the
factorized-map proof; an equal-effect phase twist is correctly rejected.

For the supplied neutral preparations the eventual Ki probabilities are 5/6
and 11/16. An unmarked three-birth fork relative to BASE also changes, by
approximately 0.00073326 in probability, with all 82 supported histories
included. This is not coherent interference between geometries or a metric.

The one-shot character is now classified for this support: only the original
pair has both Ki/F signatures supported (20 contexts); 272 other pair contexts
are one-sided and cannot carry a nonzero centered two-charge interaction under
full-input normalization. A boundary filter factors resolved post-choice maps
and history probabilities, but it changes pre-choice archive coherence and
does not establish all-cut process equivalence. Stop promoting this to ongoing
bulk interaction. A general renewal/support criterion, not another depth scan
or a smaller coupling, is the next question; no new support is adopted here.

### General pair-profile compatibility and renewal criterion

[The renewal criterion](pair_renewal_criterion.md) separates compatible pair
profiles, a supplied identical rule on fresh versions, and actual recurrence.
On finite profile-constraint components, nonzero centered interactions exist
exactly when there is no propagated one-sided-support zero and all comparison
loop ratios multiply to one. Infinite components additionally need bounded
relative scales for a positive nonzero completion. The scalar central law
is an input to this classification, not constructed by it.

A native older counterexample has both Ki/F choices positive and positive
disjoint S_C squares, yet their ratio changes from 208/133 to 52/27; both
profiles must consequently have zero centered pair component. By contrast,
overlapping competing pairs are not a row obstruction: all three pairs in a
729-input native row balance. Overlapping events are not required to commute.

Under a faithful finite interface and uniform positive effects, repeated
active interactions occur almost surely exactly when every reachable closed
class contains an active action. The current law has 1829 positive edges on
369 vertices and five closed four-vertex X classes, all inactive. Its 40 active
edges leave D permanently. No larger run is needed to reject renewal here.
Eighteen controls pass. No new support or renewed process is constructed;
the next target is a globally certified regenerative native component, not
unproved cyclic reuse of the earlier acyclic composition theorem.

### Regenerative charged core with an autonomous branching spectator

[The regenerative construction](regenerative_pair_component.md) is a new
restricted support law, not an extension of the old side-to-core rejoin
measure. Ki returns through two native arm transports; F returns through an
actual S and two transports. An independent spectator also splits, transports
and rejoins. All 25 interface types close, with 1305 native squares including
1253 zeros; the single closed class contains active decisions. Both components
renew almost surely. Twenty-two checks pass without a depth limit or fit.

The same fixed charge profile acts on every fresh core pair. At each conserved
total t, the reduced live return kernel is P_t(q,q')=k_t(q)delta(q,q')+f_t(q)/9,
with all original charge records retained globally. Its stationary law is
pi_t proportional to 1/f_t, with uniform contraction. For the supplied neutral
sector, the zero pair has weight 127/639, each other neutral pair 64/639, and
the F decision fraction is 127/426. These are embedded decision-return
statistics, not global-birth sampling or a selected cosmological state.

The conditional next Ki probability after first Ki versus F is 5/6 versus
11/16 from the initial trivial neutral pair, and all joint outcomes normalize.
This is repeated state-sensitive dynamics, but its reduced chain is classical
and the core/spectator partition remains permanent. Cross-component carrier
exchange, universal pairing, full support, selected rates and QG are not
established. Treat it as a benchmark; the next question concerns relaxing
the partition, not increasing the number of generations.

### Native exchange: fixed-hazard coupling rejected, routing retained as a control

[The exchange gate](regenerative_exchange_gate.md) adds a supplied first-slot
cross-join with crossed component routing, leaving the regenerative benchmark
unchanged. Native charge conservation, records and delivered-pair profile
sensitivity pass. But uniform rescaling of the old choices plus fixed exchange
probability gamma fails a reached disjoint X/T_B square: exchanging one arm
makes its companion the unique lower arm, changing its scheduling weight.

The exact path gap is gamma*(1+gamma)/4 for Ki-only exchange and
gamma*(1-gamma)/4 when co-owned Kc exchange is also allowed at the same rate.
Both reject every 0<gamma<1, without a depth scan or fit. Nineteen diagnostic
checks pass; the candidate law fails. Full row normalization and 729 commuting
unweighted Kraus columns do not repair the scalar mismatch.

Context-dependent weights can repair this single equation, but no such repair
is installed or globally certified. This is not an exchange no-go. The next
target is joint scalar-law feasibility on a faithful cross-component owner
interface, with normalization, native squares and the charged Ki/F balance
imposed together; recurrence follows only after that gate passes.

### Joint occurrence weights admit recurrent native exchange

[The joint exchange construction](joint_regenerative_exchange_law.md) passes.
The full owner-relation support quotient closes at 64 interfaces. Its Ki-only
exchange variant has 185 positive branches and 2421 native squares, with 135
positive and 2286 zero squares, all support-consistent. Unlike the rejected
fixed hazard, all occurrence weights are solved jointly, retaining the same
native shapes and all 16 charged Ki/F balances.

An exact-integer contraction certificate proves a unique positive root in a
rational box of radius 2^-30: it is not a rounded optimizer output. All 64
normalizations and all 151 square/balance constraints hold at that root.
Nineteen checks pass. The root extends to a local three-parameter family;
three rational branch-weight pins locate one supplied example, not selected
physical constants. The certificate proves local compatibility, not a global
classification of laws.

The single closed class contains all 64 interfaces, 32 charged-decision edges
and 25 actual exchange edges. A uniform physical branch lower bound above
0.01511882 implies recurrent decisions and exchange at all depths, even for
history-dependent quantum input states. Nonzero charge transfer on every
exchange and a stationary joint state are not claimed.

The permanent carrier partition is relaxed; distinguished roles, first-slot
partner routing, restricted support, the profile and a finite-interface Markov
law remain supplied. No new decoration or conservation rule was needed. No
continuum, geometry interference, selected dynamics or QG is derived. The next
target is understanding the three scheduling freedoms and simplifying the
family, not another generation scan.

### Three operational scheduling coordinates; no finite-interface clock gauge

[The coordinate audit](regenerative_operational_coordinates.md) identifies a
local chart for the same certified exchanged law: alpha is the initial total
core-only decision probability, chi the initial cross-exchange probability,
and zeta exchange after actual core Ki followed by T_B. All three readouts are
state-independent (aggregate core effect cancellation or unfiltered TP exchange).
They are not selected physical constants.

A nested exact root box and inverse-column bounds put the coordinate Jacobian
determinant strictly between -0.009176363 and -0.009176261. Sixteen checks pass.
Thus the initial menu does not fix the later context response: zeta is locally
independent at fixed alpha and chi. The chart determines all 185 weights only
locally and implicitly through the joint constraints; no global domain or
closed formula is claimed.

On this positive finite irreducible interface, a normalized reweighting
p'_e=c*p_e*h(target)/h(source) forces c=1 and h constant. Distinct laws must
change some directed return-walk likelihood, and no nonzero tangent freedom
is invisible to all such products. These are interface returns with growing
archives, not causal loops or record erasure.

The theorem does not exclude full-archive boundary-state reweightings or
equivalence under a separately specified observer/coarse-graining contract.
The law/state origin question remains open. Next: classify the admissible
region and its boundaries in the operational coordinates, not tune a point
or add generations.

### Admissible-region audit: interior recurrence and exact zero-exchange stratum

[The region/boundary audit](regenerative_region_and_boundaries.md) gives an
exact partial classification, not a global domain. Every strictly positive
law on the fixed 64-state support has recurrent charged decisions and exchange.
An operational box around (alpha,chi,zeta)=(1/2,1/20,1/7), of conservative
half-width about 7.70e-10, is certified uniformly by exact contraction bounds.
Seven box checks pass. Negative or failed numerical probes are not exclusions.

An explicit nonnegative family sets every exchange weight to zero, scales core
intrinsic choices by a and spectator choices by 1-a. All normalization,
square and charged-balance equations hold polynomially for every 0<=a<=1.
Seventeen checks pass. For 0<a<1, both components regenerate on 25 reachable
interfaces despite absent exchange. At a=0 only the spectator continues; at
a=1 only the core continues, each on five reachable interfaces. Zeta's defining
prefix is unreachable at a=0, so its formal value is not an operational readout.

Component waiting counts are exactly 1/a and 1/(1-a). More generally, if all
exchange weights are at most delta, first-exchange waiting count is at least
1/delta. These are event-count statements, not metric criticality or QG.

Connection of the certified positive component to the zero-exchange family
is NOT proved, nor is connection between the two positive certified patches.
The next question is whether exchange can be continuously switched off along
the interacting component, using certified continuation or an analytic
obstruction rather than optimizer success/failure as a boundary test.

### Continuous exchange switch-off: the original component reaches regeneration without exchange

[The connecting-curve certificate](regenerative_continuous_exchange_switch_off.md)
resolves that question positively. On the same 64-interface Ki-only support,
the original exact positive root is connected analytically to the equal-share
zero-exchange regenerative law by pins p130=1/2+t/16, p166=3t/11 and p24=t/7.
The interpolation labels supplied laws; it is not physical time or selected
dynamics. The other positive operational-box witness is not connected by this
certificate, and the full admissible region remains unclassified.

An exact rank-184 endpoint Jacobian is desingularized using p=p*+t*z. Its
missing compatibility equation reduces to a linear condition fixing z75=25/2288.
All exchange slopes are positive, ranging at the endpoint from 131/3094 to 3/11.
Thirty-two rational polynomial tubes cover the entire parameter interval;
exact shared centers, endpoint inclusion and embedding of the original root
box certify one connected curve. Thirteen named checks pass, including corrupted
center and zero-preconditioner controls; the inherited original certificate
also reruns. No previous certified source, decoration or conservation rule changed.

For every positive t, all exchange weights exceed .03*t and are below t/3;
nonexchange weights exceed .15. Thus exchange and charged decisions recur
almost surely for each positive t, whereas exchange is absent at t=0 and both
components still regenerate. Finite-cylinder probabilities converge to the
endpoint law; P(exchange by N)<=N*t/3 and mean first-exchange waiting count
is at least 3/t. The infinite-time and zero-rate limits do not commute.
This is rare-transition scheduling, not metric criticality or QG.

The present constraints therefore impose no positive exchange floor on the
original component. Next: consolidate the minimal mechanism and distinguish
derived compatibility from supplied roles/routing, rather than continue rate
scans or promote this existence witness to a selected fundamental law.

### Mechanism consolidation: exchange is not all charge-sensitive dynamics

[The consolidated mechanism](minimal_regenerative_exchange_mechanism.md)
separates native resources, full-state records, conditional normalization and
square consequences, supplied profiles/support/routing, and still-free laws
and states. It does not merge the incidence, holonomy or fusion contracts into
this charge-only construction without a proved bridge.

The switch-off arc suppresses cross-role exchange, not the fixed core filter.
At its equal-share endpoint, neutral inputs (0,0) and (q,-q), q nonzero, have
next-Ki probabilities 5/12 and 257/768, a difference 21/256, while their core
aggregate probability is 1/2. Native unfiltered Ki preserves each live charge;
crossed role membership changes which future rule receives that charge.
Eleven consolidation checks pass, including current support/native identities
and source provenance. No full historical-proof re-audit is claimed.

The selected next test removes preferred-slot partner selection while keeping
the two role types, native maps, core profile and nonexchange return support:
allow every incomparable cross-role Ki pair and swap only its selected
memberships. First audit complete native support squares, legal zeros,
routed endpoints and shape preservation. The new interface must be proved,
not assumed to have 64 states. No weights should be solved until support passes.
The candidate is specified but not run or adopted in this consolidation round.

A support failure rejects this all-eligible-pairs completion, not all symmetric
or archive-dependent laws. A support pass alone is not a positive-law result.
Full certified success would show preferred slots unnecessary in this benchmark,
not derive the other roles or a universe. Local averaging and hiding a randomly
chosen initial routing label are not interchangeable with eliminating that
label from an interface-Markov law.

### All-partner exchange support rejected before any weight solve

[The preferred-slot-removal gate](unordered_exchange_support_gate.md) fails
the pre-registered Stage A test. After X(A,C) from the prepared boundary,
core {B,C} is incomparable, spectator A shares C's owner, and T_C has zero
support. The all-partner menu permits X(A,B). That exchange makes core {A,C}
comparable, with unchanged C the lower arm, so T_C becomes positive. X(A,B)
and T_C consume disjoint versions; their two native orders reach matching
marked causal endpoints, but one supported path is positive and the other zero.
No strictly positive rates on this declared support can satisfy the square.

The actions share an old owner through different carrier factors. The existing
independent-order contract includes that case; the report makes this assumption
explicit. The original preferred slots select co-owned C,A after the prefix,
thereby blocking the offending second exchange. This identifies what that
routing rule prevents at this context, not a necessity theorem for preferred
slots in all models.

Thirteen diagnostic checks pass while candidate_support_passes is false.
The original 64-state support control still passes; the unordered no-exchange
support closes at 16 quotient states. The candidate search stops after five
audited interfaces and 147 native squares; its discovered 15 states are not a
complete census. Direct replay bypasses the quotient and confirms the failure.
No rate solve, support repair or previous-law mutation was performed.

Next candidate question: classify owner-relation conditions under which exchange
would activate a disjoint zero-support transport, and derive the corresponding
necessary exchange exclusions without slot indices. Whether the remaining
slot-independent support closes and supports positive recurrent weights is
unresolved; a local guard is not automatically a new consistent law.

### Owner-derived exchange support passes on the prepared-boundary component

[The owner-condition classification](exchange_owner_guard.md) replaces the
preferred slot at support level. For an unselected partner u of selected x,
crossed exchange with y changes T_u eligibility from [o(u)<=o(x)] to
[o(u)<=o(x) or o(u)<=o(y)]. Therefore positivity of that exchange requires
o(u)<=o(y) => o(u)<=o(x), in both roles. Violating this implication forces the
exchange weight to zero under the retained mandatory return menu and square
contract. The restriction uses owner relations, not slot indices.

The all-partner syntactic envelope closes at 62 unordered interfaces; its 77
exchange candidates split into 24 forced-zero cases and 53 survivors. Keeping
all survivors reaches 58 interfaces with 205 supported edges. All 2,074 native
squares pass: 174 positive, 1,900 zero, with matched routed endpoints and fixed
CP shapes. This includes 18 positive exchange/exchange and 62 shared-owner
squares. The original preferred-slot support embeds after forgetting its order.
Sixteen diagnostic checks pass. No rates were solved or new law adopted.

The guard is necessary generally, but its sufficient-support claim is only
for the prepared-boundary component. A separately supplied four-carrier owner
diagram, absent even from the syntactic envelope, fails an exchange/exchange
square under the same guard. The report retains that control explicitly.
Within the fixed-boundary/return-support class, the necessity proof plus the
passing reachable audit makes the guarded menu the greatest support passing
this gate, not a selected physical menu or a proved positive probability law.

The 58-state graph is one closed class containing 40 charged-decision and 53
exchange edges. Uniform-positive-law recurrence would follow if the next
joint feasibility gate succeeds. That gate must impose row normalization,
all scalar squares, core Ki/F balance and action-orbit equalities appropriate
to unordered roles. It must not confuse 205 displayed edges with independent
rate variables or use local averaging as a substitute for compatibility.

### Positive unordered guarded law: within-role preference is dispensable

[The joint-law certificate](guarded_exchange_positive_law.md) now upgrades the
preceding support-only result. The 205 supported edges yield 165 state-action
orbit weights; automorphism and carrier-renaming checks preserve multiplicity
without retaining a preferred slot. An exact rational-box contraction proves
a strictly positive solution satisfying all 58 row sums, 174 positive squares
and 20 charged Ki/F balances. The full 2,074 native support/shape squares pass.
Nineteen named certificate checks pass; every scalar weight exceeds 0.02311046.

Two initial numerical searches approached zero exchange, but a positive-start
log-coordinate search found an interior candidate. Neither unsuccessful search
was treated as a no-go. Certification also exposed and resolved one exact
normalization dependency: row 55 follows from other rows and positive squares.
After removing that redundant equation, the inverse certificate establishes
160 independent constraints and a local five-parameter positive family.
Five rational coordinate pins locate one witness; they are not derived rates
or physical constants, and no global classification follows.

Together with the native CP profiles (uniformly at least I/2), positivity and
the single closed 58-state class now imply almost-sure recurrence of exchange
and charged decisions, rather than merely graph prerequisites. The scalar
interface is finite and successor-closed; this is not another depth-limited
scan. Retained records and the distinction between core and spectator roles
remain supplied. The existing outside-boundary support counterexample still
fails, so this is not a universal arbitrary-boundary law or a new QG claim.

Next: analyze a compact normal form and invariant predictions of this positive
family, separating remaining dynamical choices from constraints already forced.
Do not import the previous ordered law's three-parameter chart or switch-off
curve into the new support without proof, and do not tune the five witness
coordinates into a final theory.

### Operational normal form: rate freedom versus conditional quantum response

[The operational normal form](guarded_exchange_operational_normal_form.md)
identifies the existing five local coordinates as reachable unfiltered action
probabilities: one spectator split, three cross-role exchanges at distinct
contexts, and one spectator fusion. Their conditional probabilities equal
their scalar coordinates for every normalized charge state. They are genuine
rate choices within this architecture, not five event species or state-only
ambiguities. The prior inverse certificate makes these coordinates a complete
local implicit analytic chart; a closed rational/global parameterization was
not obtained. Symbolic elimination was stopped after 39 eliminations as its
expressions grew; this is neither a no-go nor part of the certificate.

The Ki/F balance gives a family-wide normalized core instrument with fixed
coefficients 2/3 and 1/3. Its conditional Ki probability is 2/3+Tr(rho M)/6;
the total decision effect is 3*p_F*I. All 81 charge columns are checked. More
generally, a fine event history's CP map factors into a product of scalar rates
times a fixed composed CP map, so its normalized output at fixed initial state
is rate-independent. This is an exact all-length consequence of the supplied
scalar-times-fixed-map ansatz, not new QG physics. Coarse history mixtures may
still have rate-dependent normalized outputs and causal-structure statistics.

Eight new checks and the rerun 19-check existence certificate pass. Next is an
actual two-history coarse-event calculation within the native model, separating
rate-dependent normalized response from mere frequency changes, without adding
operators or selecting rates by tuning.

### Native coarse charge read: rate dependence and a rate-free identity

[The coarse charge gate](guarded_exchange_coarse_charge_response.md) accepts
either initial core Ki(A,B) or spectator S(C), retaining orthogonal event
records globally and reading the unchanged A,B charge factors diagnostically.
For the fixed neutral mixture with half its mass on (0,0,0) and half spread
over (q,-q,0), q nonzero, let b=p1, s=p2 and x=p3. Actual native columns give
acceptance Z=577b/256+s and conditional zero-core-pair probability
Y=(320b+128s)/(577b+256s). Both nearby laws with s shifted by plus/minus 1e-13
are exactly recertified at fixed other pins. A rational inverse bound proves
dY/ds lies between approximately -0.047110 and -0.046290 throughout the box.
Thus this is a normalized-output effect, not merely acceptance-frequency
variation, and not an arbitrary perturbation outside the law constraints.

Including every first-step outcome gives an additional unconditioned signal:
the probability L that the current core total is nonzero is exactly
x=(1-3b-s)/2. It also has certified nonzero sensitivity. Global live charge
stays zero; this is redistribution through supplied role exchange, not a
geometric transport result. All-zero preparation and commuting-order controls
have the expected null behavior. No amplitudes of distinct event records are
coherently added, and rejected outcomes remain in the complete instrument.

Eliminating rates gives 382*Z*(Y-1/2)=63*(1-Z-2L). More generally, for a neutral
core and C=0 with initial zero-pair probability u, the exact relation is
(127-63u)*Z*(Y-u)=63u*((1-u)*(1-Z)-L). This is a necessary observable identity
for the supplied profiles and input sector, not selection of rates or a
universal QG prediction. Twenty-seven checks pass, with the full existing
19-check certificate rerun for each of the three laws. The tiny certified
two-law separation establishes local nonconstancy, not a large effect size.

Next: classify the input/interface conditions under which the same kind of
identity applies at a reachable fresh core decision. Do not promote an
initial-boundary calculation to arbitrary cuts or stationary behavior.

### Fresh-decision scope: conditional identity, not state reset

[The fresh-decision gate](guarded_exchange_fresh_decision_identity.md) derives
6*Z*(Y-u)=u*(1-m)*H at every one of the component's 20 core-decision interfaces.
Here u is the delivered zero-pair probability, m the delivered expectation of
g(q_A)g(q_B), H the probability of a core Ki/F event, and G accepts core Ki or
any supported within-spectator action. Z=P(G), Y is the conditional zero-pair
output probability. The supplied effects and spectator trace-preservation
prove the relation for arbitrary delivered states, not merely a bounded set
of histories. All 1,620 core-effect and 711 spectator-input columns pass.

Only five decision contexts have singleton spectators. In their globally
neutral live sector, paired equal exchanges or absent exchanges give
L=ell+d*X, with t=P(exactly one core charge zero), ell=P(core total nonzero),
d=1-u-t/2-ell, m=(1+63u-9t)/64 and X the total exchange weight. Eliminating
rates gives (2-m)*d*Z*(Y-u)=u*(1-m)*(d*(1-Z)-(L-ell)); all 405 native columns
pass. The prior neutral formula is recovered on ell=t=0 without illicit
division at degenerate endpoints.

That sector is not preserved by all reachable histories. A single cross-role
Ki reaches a decision with ell=t=1/2 and violates the old neutral identity
exactly. Continuing with core Ki and two T events refreshes both core owners
but leaves ell=t=31/71 and a strictly positive old-formula residual. Global
charge is still conserved. Conversely, the native Ki/T/T and F/S/T/T renewals
do satisfy the old formula, but with u=320/577 and u=1/9 respectively, not the
original 1/2. Structural return is not reset of the delivered charge state.

Twenty-one checks pass, including the existing positive-law certificate rerun
and an exact formula for the old identity's defect outside its guaranteed
sector. These are profile-dependent conditional response identities, not rate
selection or stationary/geometry claims. Next: an analytical moment-closure
test under existing maps, looking first for equal-statistic states with
different updates; do not infer a closed recurrent state description from a
one-step response identity.

### Composition work package: benchmark frozen; boundary repair and nonerasable roles

[The composition assessment](guarded_process_composition_assessment.md)
supersedes the immediate moment-closure follow-up as the programme's next
priority. The 58-interface benchmark is frozen. Three separate composition
questions are answered without installing new general dynamics.

Independent finite collections of copies compose by tensoring their instruments
and supplying constant positive scheduler shares summing to one. Cross-module
squares commute and internal squares inherit a squared scheduler factor.
This preserves module/role identities and adds no inter-module operations or
geometry; it is a baseline construction, not a novel quantum theorem.

The known outside owner diagram B<C with all other distinct live pairs
incomparable does admit an exact extension preserving every old coefficient.
With roles {A,B},{C,D}, X(A,C) and X(B,D) are forced zero; X(A,D) is optional.
Boolean square constraints on the 64-interface syntactic envelope fix 203 of
204 support variables, with both values of the remaining exchange satisfying
all clauses. Taking it positive yields a 60-interface candidate, with 2,214
native squares (178 positive and 2,036 zero), all routed endpoints and shapes
passing. An explicit native genealogy realizes the boundary diagram, though
the crossed role partition remains supplied rather than claimed reachable
under the old seed's routing.

For the two new entry contexts, compatibility requires equality of the old
spectator coefficients after core Ki versus F. The old positive-square log
span proves exactly p95=p103 and p110=p112. New core-F/spectator-F weights are
respectively ((1-theta)*p114,(1-theta)*p95)/(3*p114+p95) at entry and
(p123,p110)/(3*p123+p110) after its optional exchange; core Ki has twice the
F weight. These normalize and satisfy every new scalar/CP comparison for
every old positive law and supplied 0<theta<1. No optimizer or rate tuning is
used. Every new path enters the unchanged old component within two events.
This repairs the particular boundary, not arbitrary-boundary composition or
an interacting network. Theta is additional entry-law freedom, not selected.

A separate forgetting-map obstruction identifies the load-bearing data:
on the same current owner/charge interface, F on a core pair has effect
I-M/2, while on a spectator pair it has effect I. Neutral input effects 1/2
and 127/128 cannot both be matched to 1 by any positive scalar. Thus these
instruments do not descend to a role-blind current interface. Retained or
history-reconstructed types are possible; deleting the data is not equivalent.

Twenty-six checks and the existing positive-law certificate pass. Decision:
keep the result as a conditional typed component; stop incremental response
gates. The missing architectural bridge is a composable law for creating and
connecting role/partner contexts, with its admissible boundaries and instruments
specified together. No such general rule, intrinsic geometry, or QG theory
is adopted or derived in this work package.

### Context-log reconstruction: inherited structure is identifiable, not generated

[The reconstruction work package](context_log_reconstruction_and_origin.md)
closes the question of whether the current roles can be recovered from the
native-operation log. Each supported T/S/F/Ki routing map has a unique inverse
on admissible groupings; induction gives reconstruction in both directions
between initial and current grouping, conditioned on that log. This reverses
context data, not the reduced quantum channel. The audit checks 1,288 local
assignment transitions and preserves the frozen model.

For an unknown initial assignment, filter candidates by observed support and
propagate surviving assignments. The original untyped boundary has six
candidates. Ki(A,B) alone leaves five, but Ki(A,B) followed immediately by
T(A) identifies the core pair uniquely. A crossed Ki would leave A a singleton
(which returns by S) or a fresh upper/incomparable arm (which cannot return by
T); within-spectator Ki is excluded. Both output choices work at all twenty
core-decision interfaces. The decoder preserves surviving initial assignments
on all 2,074 native independent-order comparisons.

Every one of the 58 true interfaces has a path of at most three events to
a core decision. With the two-event identifying word and a fixed positive
law's uniform event lower bound epsilon, probability of no identification
after 5k events is at most (1-epsilon^5)^k. Thus identification from this log
is almost sure for arbitrary histories under each such law, without a depth
scan. A repeatable F/S/T/T history retains both role orientations for every
finite repetition, ruling out a guaranteed fixed deadline. No practical
learning time or physical clock is inferred from the conservative bound.

Record scope matters: the read is native signature plus consumed carrier
versions, not bare causal order or guaranteed internal-observer access.
Ki/T and Ki/S under different admissible seed roles give exactly the same
causal past matrix but different live ports, furnishing a negative control
against silently dropping signature information.

Context origin remains separate. All four existing update signatures preserve
the two nonempty context identities: S creates carriers within one context,
F fuses within it, T preserves it, and crossed Ki exchanges memberships.
For a product of N modules, the supplied 2N contexts likewise remain supplied.
This is an architecture invariant, not a new fundamental conservation law or
a geometry no-go. It says no existing operation generates additional contexts.

Fifteen checks and the frozen positive-law certificate pass. Decision: stop
reconstruction/history scans; the log can identify inherited context but cannot
select or create it. Generative context formation would require an explicit
change or addition to context-update rules, with composition and physical
motivation checked as an architectural package. No such law or QG claim is
adopted here.

### Generative context candidate: identical instruments with Ki fission

[The generative-context construction](generative_context_fission_model.md)
is a separate candidate, not an unchanged extension of the frozen exchange
law. A whole-context input/output partition classification identifies where
context count can change under T/S/F/Ki/Kc, with native owner legality and
future-law compatibility kept separate. The candidate chooses within-context
Ki to retire its parent context and create two singleton contexts, while S
keeps its two outputs together and F keeps one context. All contexts use the
old core-local instrument; there is no fixed spectator instrument type.

The older unary-forest conserved-budget method is reused and credited.
Each context of budget m is selected with probability m. Ki assigns m/2 to
each child; other events preserve m, with total budget one. The budgets are
auxiliary probability data reconstructed from ancestry, not physical charge.
Conservation plus declared output symmetry and payload-independent scheduling
gives equal halves in this ansatz. No new birth-probability parameter is fitted:
conditional fission probability is the inherited 2/3+Tr(rho M)/6, between 31/48
and 5/6. Routing, profiles, charge group and the scheduling ansatz remain supplied.

All finite rows are full quantum instruments. Different-context events preserve
each other's factors; the only positive same-context disjoint pair is the old
co-owned T/T square. The complete zero-support argument excludes activation
of a cross-context operation by a disjoint supported event. These proofs apply
at arbitrary finite population and history length. The local audit covers
407 owner/context fixtures, 60,849 local charge-effect columns and 16,325
native squares (835 positive, 15,490 zero), including 168 positive shared-owner
comparisons. Uniform current-context choice fails a retained square, 1/18
versus 1/12.

Each born context has constant selection share m until it fissions, reaches
a local decision within at most four own selections, and fissions there with
probability at least 31/48. Its expected global event lifetime is at most
192/(31m). Every finite node of the specified binary genealogy is therefore
born and fissions almost surely. This is an unbounded-context construction,
not a deeper finite-component scan; it gives no generation-uniform timescale.
The binary genealogy is imposed, not emergent geometry.

Seventeen checks pass; frozen-model and older budget sources are preserved.
Native inter-context Ki/F reconnection and Kc remain excluded, with an explicit
legal-zero witness. Decision: retain this as a conditional generative baseline,
not adopted physics or a replacement for the exchange model. Birth plus
inter-context reconnection under one law is the next distinct architecture
question; further tree-depth tests do not address it. No spacetime or QG
claim is added.

### Birth with early reunion; obstruction to partner-local general contact

[The birth/reunion work package](context_birth_reunion_and_contact_obstruction.md)
extends the separate generative candidate, not the frozen exchange law.
Two co-owned singleton contexts can reunite through native Kc into one
paired context with their summed auxiliary budget. With singleton budgets
a,b, normalization and restoration after either separate S force the entire
three-outcome family: S_A=(1-p)a, S_B=(1-p)b, Kc=p(a+b), for 0<=p<=1.
The constant p is supplied and unselected. The native charge/record maps
and active internal Ki/F effects remain unchanged.

Owner multiplicity at most two makes reunion opportunities a matching.
The local block proof gives normalized full instruments and positive/zero
factor-disjoint marked-history covariance at arbitrary finite population
and history length. For p<1, every intact family of budget M permanently
separates almost surely, with expected global-event count bounded by
223/[31 M(1-p)]. Induction over permanent families makes context count tend
to infinity almost surely. At p=1 a single seed never exceeds two contexts.
This is a branching process with retries, not a continuum or criticality
result. The older two-sided Kc release work is credited, not rediscovered.

The limitation is structural: after one child develops separately, the two
families cannot later contact under this support. Developed-branch native
Ki/F remains a checked legal zero. Early reunion therefore does not solve
general inter-context interaction.

A stronger three-context test excludes the straightforward partner-local
extension. For three incomparable singleton contexts, suppose all pair
Ki/F contacts are positive, cross Ki joins its inputs into one paired
context, its coefficient is unchanged by the third singleton's S, and
that singleton resumes its old budget after contact. Three Ki/S squares
force each initial unary coefficient to its full budget. Normalization then
forces the sum of all contact coefficients to zero. The obstruction allows
arbitrary initial unary weights; tuning cannot solve it within these
hypotheses. A positive normalized pair-rate countercontrol fails by 1/486
at equal budgets and by 1/768 at reachable dyadic budgets. The mutually
incomparable singleton phase is replayed from the actual one-context seed.

Nineteen checks pass, including 156,526 native squares and 810 direct new
Kraus-column comparisons. All-length claims have analytic proofs rather than
depth extrapolation. Decision: no further sibling-tree depth scans or tuning
p. General interaction requires joint contact scheduling/continuation or a
separately justified contact-eligibility rule. The no-go does not exclude
those alternatives or reconnection in general. No model is adopted as
fundamental physics and no new Bell-causality, geometry or QG claim is made.

### Joint contact completion by a finite pending-matching mixture

[The joint contact completion](joint_pending_contact_completion.md) solves
the triangle from a supplied marked boundary: all three potential Ki/F
contacts and all separate S events have positive marginal probability.
The construction is a positive mixture over disjoint pending matchings,
each of which is already a normalized native process. At a pending pair,
separate S coefficients are (1-p)a,(1-p)b and the total contact coefficient
is p(a+b), using Kc for co-owners or the active balanced Ki/F instrument
for incomparable owners. First use cancels the edge; contact merges the
input contexts and budgets. All ordinary contexts follow the generative
fission law. The scalar p and matching prior are supplied and unselected.

Marginalization uses the exact posterior of remaining matchings, with no
extra physical matching record. All supporting components have the same
native event map and common initial quantum state, so the scalar posterior
is valid for the full CP history, not merely its charge diagonal. Disjoint
component squares and their matching updates agree; positive summation
preserves the physical squares and posterior. The proof covers any finite
initial population and arbitrary subsequent history length, including
multiple disjoint contacts. The older positive-posterior method is credited.

For the symmetric three-singleton control at p=1/2, S_i=2/9,
Ki_ij=2/27 and F_ij=1/27. After S_C, the posterior is half AB and half
empty, making Ki_AB=1/9; both Ki_AB/S_C orders have scalar mass 2/81.
The solved square is 1/36 at the earlier report's actually reachable
dyadic developed-leaf cut. This drops partner-local conditional rates,
not native order consistency. It is a continuation theorem from that cut,
not a claim to preserve the probability law that prepared it.

A finite-contact theorem gives the limitation: from N initial singletons,
at most floor(N/2) cross contacts can occur. Edges are only deleted and
each resolves almost surely; eventually the posterior is empty and the
process reverts to ordinary noninteracting fission. Initial contacts need
not be sibling reunions, but later births receive no fresh eligibility.
The prior is therefore finite supplied interaction data, not a derived
source of sustained interaction or a cosmological-state identification.

Two explicit countercontrols prevent overpromotion. Resampling the sole
remaining nonempty matching after S_C gives 4/81 instead of 2/81.
Activating a triangle prior when F_C first creates its third singleton
gives 2/81 versus 1/27 on the native F_C/S_A comparison. Normalized
conditional pieces do not automatically define a consistent earlier law.

Decision: retain the all-population finite-prior completion and its capacity
bound; stop triangle tuning and matching-depth scans. The remaining issue
is a history-consistent source of fresh contact eligibility, with activation
and earlier probabilities treated together. No sustained interacting geometry,
new physical matching record, Bell-causality theorem, or QG claim is added.

### Native renewal from one seed, with partner confinement explicitly retained

[The native renewal construction](native_contact_renewal_and_partner_confinement.md)
is a separate candidate, not replenishment of the pending inter-context
matching mixture. Replace paired logical T advances by actual S events:
S0 continues in the parent pair; S1 founds a new singleton context. Every
context follows the same rule. Internal Ki keeps its pair and F returns
to a singleton. Endpoint activity budgets, rather than the currently
selected whole-context budget, assign each emitted child its share.

For a supplied 0<eta<1, a paired endpoint of budget b retains eta*b and
emits (1-eta)*b. Co-owned/incomparable pairs have equal budgets; a comparable
pair's upper budget is eta times its lower budget. This invariant closes
under every event. From co-owned mass M, two arm emissions in either order
leave parent mass eta*M and two children of mass (1-eta)M/2. Both scalar
path products are (1+eta)M^2/4. A whole-current-context allocation instead
gives order-dependent child budgets differing by (1-eta)^2*M and is rejected.

Complete native quantum instruments normalize at every finite population,
and full positive/zero disjoint comparisons preserve context updates,
budgets and fixed-phase maps. The single seed creates its own first pair,
emits children, and executes parent and child contacts without a later
activation cut or a finite contact list. Each born context completes
infinitely many contact cycles almost surely; each cycle emits two children
and retains eta of its budget. The expected global event count to one next
cycle from budget M is at most 4/(eta*M), with no uniform bound across cycles.
Total live charge is conserved; an individual parent's charge can flow to
its emitted child. Old reduced fixed-charge stationarity is not inherited.

Fourteen checks pass, including 32,650 native comparisons and 810 direct
new-birth/continuation quantum column comparisons. The all-length and
all-eta conclusions have analytic arguments, not depth-scan evidence.
The output convention, eta, restricted menu and budget ansatz are supplied;
no continuous parameter is selected or fitted. Earlier internal regeneration
is credited rather than advertised as a new discovery.

The requested fresh inter-context eligibility law remains open. Every binary
event still consumes one inherited context's inputs; a native-legal cross
between a retained arm and another context's carrier is an explicit zero.
It would be false to rename the paired arms as separate contexts and claim
the missing exchange was solved. The result is generative internal renewal,
not a continuing network of new partners. Decision: stop renewal-depth
testing; target joint birth and context reassignment/exchange from one seed.
Do not splice this candidate into the earlier exchange law without a new
joint consistency proof. No first-principles dynamics, geometry or QG claim
is added.

### Joint birth and cross-context exchange via whole-front unit branching

[The atomic exchange branching construction](atomic_exchange_branching.md)
passes the narrow joint gate from one native seed. A seed S prepares the
co-owned two-singleton core/spectator interface, exactly interface 9 of the
certified 58-state exchange component. Run that finite unit law unchanged
until its cross Ki at the two-incomparable-singleton interface 2 consumes
every live input of the unit. Route the two native outputs to identical
child seed units, each with half the parent's auxiliary activity budget.
Other events, including genuine exchanges between two developed contexts,
keep their old probabilities, profiles and context updates.

The old exact rational-box certificate is reverified; no optimizer or new
probability fit is used. Inside-unit comparisons inherit its exact root
identities. Between-unit factors commute with fixed unit budgets; a full-front
branch has no untouched same-unit input whose continuation could be changed
mid-comparison. Child states are the actual native output state, potentially
entangled, with every archive record retained. The supplied preparation,
typing and branch routing define a separate global continuation, not an
unchanged copy of the old law beyond the branch.

All 58 unit interfaces are reachable from the generated entry without using
a previous branch. Every interface reaches the branch within at most seven
local selections along a positive path. The certified state-uniform action
bound epsilon gives almost-sure branching of each unit and the conservative
seed lifetime bound (1+7/epsilon^7)/m global events. Every finite node of the
imposed binary genealogy appears almost surely, giving unbounded population.
The positive three-selection nonterminal exchange witness after each seed
preparation implies infinitely many genuine cross-context exchanges along
the growing process; these are not merely the terminal branch events.

An actual seed history grows both contexts to two carriers, exchanges their
selected members, then branches and lets a child grow and exchange. This
combines birth and exchange in the same history, without a later contact-prior
activation. Complete local/product comparisons and direct new-fork/seed
quantum column checks accompany the all-population substitution proof.

The boundary of the result is explicit: different exchange units never
interact. A native-legal cross-unit Ki is checked as zero. Thus context-level
confinement has been crossed within each branching unit, while a supplied
finite interaction domain remains at the unit level. The result is a
branching collection of interacting cells, not a general partner network
or derived geometry. A partial-front restart that freezes a disjoint old
positive transport retains a one-sided-zero obstruction.

Decision: retain a completed conditional birth-plus-exchange baseline; stop
population-depth testing of its composition. Any subsequent relaxation must
target unit-level confinement or the supplied types/law, rather than rename
the grouping and repeat the same claim. No selected probabilities, physical
time, new Bell-causality theorem, continuum or QG result is asserted.

### Cross-unit extension: support closure and contact-pool obstruction

See [cross-unit diagnostic](cross_unit_exchange_obstruction.md) and its
[verifier](support_cross_unit_exchange_gate.py). The completed branching
baseline is preserved, not extended by fiat.

Unrestricted developed-unit carrier swaps leave the old certified interface
domain. Filtering swaps by certified successor membership fails on a replayed
single-seed history: an old internal Ki enables a disjoint cross-unit Ki,
giving zero in one order and a positive path in the other. This excludes that
declared support with strictly positive weights, not all possible inter-unit
laws. Completion must either admit the missing boundary/continuation or alter
the positive support, routing or independent-order contract.

Whole-front seed contacts survive the support/native-map controls and have
an all-finite support argument. They are not a developed-context exchange
result or a normalized law. The natural normalized proposal of a uniform
contact pool mixed with the old instrument has products
lambda*(1-lambda)/16 versus lambda*(1-lambda)/8 on an actual four-seed
contact/preparation square. It fails for every 0<lambda<1; no tuning follows.

Decision: no new inter-unit law accepted. Preserve the constructive baseline;
if pursuing the surviving seed-contact support, formulate its joint
normalization/order existence problem instead of adding another local
successor filter, enlarging population-depth scans, or fitting the rejected
uniform pool. No universal contact no-go or geometry claim is inferred.

### Seed contact forces coupled birth weights under fixed unit activity

The [exact birth obstruction](seed_contact_birth_obstruction.md) replaces a
rate search with a general scalar constraint. A replayed single-seed history
reaches a developed unit ready to fork beside the sole remaining seed c.
Its fork creates two co-owned seeds a,b, each incomparable with c. Fixed
developed-unit aggregate budgets, normalized rows and preparation squares
force sc<mc when seed contact is positive. The unchanged old fork would
instead force sc=mc by its disjoint square with S(c).

Thus no strictly positive scalar seed-contact extension retains all old
developed-unit weights. The proof only needs fixed aggregate effects mI
and spectator-independent fork weight, not every old relative probability.
With fixed aggregates but variable fork weights, the necessary relation is
f_after_remote_preparation/f_before_remote_preparation = sc/mc < 1.
This is a necessary growth/contact coupling, not a sufficient joint law.

The verifier passes 26 checks, including an exact nonnegative-sum identity.
A positive rational fixed-cohort control passes its 58 history boundaries
and 22 preparation/contact squares, but attaching the old fork gives a 3/5
path-factor ratio. The control's diagnostic kappa is not selected physics.

Decision: retain the old branching baseline; reject seed-rate-only extension
of frozen developed-unit dynamics. Any continuation must explicitly solve
coupled birth/contact weights and all old profile/order constraints, or
price a change to unit activity, native instruments/support or independence.
No inter-unit global law, Bell-causality, geometry or QG result is promoted.

### Coupled activity: stronger obstruction and a local release

The [coupled activity gate](coupled_activity_obstruction_and_patch.md)
closes the preceding fixed-aggregate loophole. At the ready two-singleton
unit, the two nonfork splits commute with the lone seed's preparation and
keep it the only seed. Their weights must therefore remain unchanged.
The unit's fixed row total then also forces the fork weight unchanged,
contradicting the positive-contact star. No individual old weight is assumed
frozen in this strengthened argument.

Releasing fixed per-unit activity permits an exact local patch: after the
remote preparation, reduce the fork to 3/5 of its old coefficient and give
the newly prepared unit the lost activity Delta=p9/10. Nominal unit labels
remain unchanged; these are contextual row contributions, not a proved
stored-budget transport law. Native charge/record maps are unchanged.

All 28 diagnostics pass: 10 complete rows, 102 positive branches, eight
nonvacuous active-profile checks and 1,180 source native squares. This is a
single-source neighborhood solution, not a globally growing contact law.

Decision: stop the fixed-unit-activity class, not just frozen probabilities.
Preserve the old baseline and local release control. A specified all-state
sufficient family uses w=W*h(next)/h(current); order products telescope,
while normalization requires sum W*h(next)=h and active-core balance requires
h(Ki successor)=h(F successor). Existence of a positive covariant global h
is open; the family is not asserted exhaustive. Do not infer global existence
from finite truncations or promote another depth-by-depth patch.

### Balanced continuation: finite free-boundary certificate and global criterion

The [global continuation status](global_continuation_existence_status.md)
records a positive finite necessary relaxation with free terminal values:
385 structural states, 70 row equations, 51 profile equalities and 14 seed
contact edges. A rational right-inverse perturbation certificate verifies
strict positivity at the old exact root, with h>0.9905018 in the chosen
source normalization. The read-only verifier passes without an optimizer.
There remain 263 finite affine degrees of freedom; no state or rate is
selected. Full global covariance and all histories are not certified by
this finite cone.

Global existence remains open. The exact criterion is: all nested finite
closed cones are feasible, and for each reachable s the limit of the maximum
feasible h(s) is positive. Positive path bounds give coordinate compactness;
statewise protected global solutions can be mixed to obtain one positive
everywhere. No model-specific all-depth protection bound is proved here.

An independent exact countercontrol has positive solutions at every cutoff
but forces a branch's continuation to zero globally. It prevents finite
positivity from being promoted to a complete law. Decision: seek a genuine
non-extinction/comparison theorem or an extinction certificate, not another
larger finite pass. No new global coupled dynamics or geometry/QG claim.

### Bounded agentic continuation audit: exposure, envelope collapse and profile rows

The [contact-exposure and extension report](continuation_contact_exposure_and_extension.md)
completes a constructive/adversarial work package without increasing the
finite cutoff. Under the old scalar structural kernel P, a scale-independent
cousin-seed experiment contributes expected contact exposure proportional
to each genealogical parent's mass. Every generation has the same total
mass, so the expected cumulative unweighted exposure diverges. The exact
identity h=P^N h+sum_(j<N)P^j C h then excludes a uniform positive lower
bound on h over baseline-accessible contact successors. It does not exclude
strict positivity with a zero infimum or small changes of local ratios.

The other all-depth bound uses K(next)<=K+1 and
c<=kappa/2*(1-1/K). With r=(1+kappa/2)^(-1), iteration of r^grade under
P+C tends to zero, bounded by a harmonic-product decay. No nonzero
nonnegative harmonic h can be globally bounded above by a finite multiple
of that particular envelope. Other asymptotics remain open.

Reusing the old finite graph gives an exact profile non-invariance witness:
profile-equal source states 6 and 7 differ on target profile class 48 by
p40/4 versus zero. Generic scalar continuation therefore cannot silently
stand in for the complete quantum-normalization system. Additional global
covariance constraints remain to be included, as before.

The new read-only verifier passes 21 finite ingredient checks; all-depth
claims are separately proved analytically. The prior finite certificate
also remains valid. The remaining constructive lemma is a positive
right-extension/invariant-cone theorem for every event grade, retaining
distinct row equations at profile-equal sources. It is not proved here.
The bounded goal has a scoped result and an explicit open endpoint; the
global coupled law and the geometry/QG milestones are not complete.
