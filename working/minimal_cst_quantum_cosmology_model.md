# Minimal decorated-CST quantum-causal model with cosmological state

## Status

This is the smallest integrated model family supported by the project's
certified interfaces.  It contains causal growth, durable conserved
decoration, local quantum instruments, higher comparison maps, and an explicit
cosmological state.  One variant also has positive state-sensitive diagonal
backreaction and a non-gelling active frontier.

It is **not yet a continuum quantum-gravity model**.  A normalized,
gauge-invariant completed-boundary functional now compares two nonisomorphic
internal causets on the certified support tower.  The quantum comparison
package is not extended to all causets, inequivalent final boundary conditions
have no derived common comparison proposition, and no continuum metric or
Einstein limit is known.

The accurate description is:

> a decorated quantum-causal process toy model with finite completed-region
> quantum geometry, a cosmological state, and an optional semiclassical
> backreaction law.

## 1. Model signature

Write the family schematically as

```text
M[G; geometry law; comparison package; bridge data; Omega].
```

The entries have different logical status.

| datum | minimal choice | status |
|---|---|---|
| causal geometry law | CSG couplings `t_n`; optionally `t_n=s^n` | model input; `s` is not selected |
| decoration group | `G=F3^2` | conditionally minimal after odd orientation-sensitive symplectic assumptions |
| comparison package | rectangular instruments, Weyl interchanger, associator | derived on certified finite supports |
| winding class | `k=0` or reflection pair `k=+/-1` | coherent superselection/bridge choice; faithful winding chooses nonzero pair |
| cosmological state | `Omega` | positive state input subject to projective and positivity constraints |
| bounded-backreaction data | active width `K`, exclusive handles, survival scale `q0` | optional effective model inputs |

`F3^2`, the active-handle frontier, and faithful winding are not consequences
of bare CST.  They are visible assumptions, each with a tested role.

## 2. Finite state at a causal stem

At a finite unlabelled stem `C`, use

```text
Sigma_C=(C,a,q,h,A,S,H_C,R).
```

The registers are:

| register | meaning |
|---|---|
| `C` | finite causal stem; natural labels are presentations, not observables |
| `a` | immutable decorations on Hasse edges |
| `q=B_+a` | public unsigned incidence read |
| `h` | oriented relative-chain, cut-flux, and closed-cycle memory |
| `A` | active ownership/eligibility handles in the retirement variant |
| `S` | immutable retired/sink ledger |
| `H_C` | changing quantum boundary and payload space |
| `R` | durable orthogonal instrument/history records |

The public incidence register and cycle memory are different reads of the
edge-first archive.  They must not be identified:

```text
q in Im(B_+)             public reachable sector;
h in relative/closed H1  provenance and Wilson memory.
```

Changing one edge shifts both public endpoint registers with the same sign.
Opposite-sign neutral changes and isolated vertex shifts generally leave the
reachable state space.

## 3. Shared local laws

Every legal operation obeys the following contracts.

### Causal append

A microscopic birth appends one new maximal event with a past-closed
precursor.  Birth index and the order chosen between incomparable births are
not observables unless written into a durable record.

### Immutable edge ledger

Only new Hasse-edge records are appended.  Old edges, retired blocks, and
their cycle data are never deleted.  Retirement changes future eligibility,
not past existence.

Relative event records add by

```text
(E_i,z_i,k_i) boxplus (E_j,z_j,k_j)
  =(E_i disjoint-union E_j,z_i+z_j,k_i+k_j).
```

Completed exposed boundaries satisfy the appropriate zero-total cut relation;
disconnected interfaces retain reduced-`H0` data and triple overlaps obey
Čech descent.

### Register-aware locality

A local instrument acts only on its intrinsic causal/read closure, tensors the
identity on unread ancestry, and writes its outcome to an explicit retained
record.  Disjoint decorated transactions commute branch by branch.  Operations
sharing a physical handle or nonneutral cut read are causally related, not
spectators.

### Quantum comparison

Boundary spaces change with growth, so evolution is rectangular rather than a
fixed-space endomorphism.  On the certified support category:

```text
independent-birth square  -> Weyl interchanger;
overlapping triple        -> nontrivial conjugate associator;
fourfold overlap          -> exact pentagon.
```

This is the finite causal-growth 2-functor structure presently established.
Its extension to every causet is open.

## 4. Two geometry-law variants

The shared registers do not yet determine one unique geometry kernel.  Two
honest variants are available.

### Variant A: passive decorated CSG

Choose CSG couplings `t_n`.  For precursor size `varpi` with `m` maxima,

```text
lambda(varpi,m)
  = sum_(j=m)^varpi binomial(varpi-m,j-m) t_j.
```

The transitive-percolation ray `t_j=s^j` gives

```text
P(C -> C+x)=p^m(1-p)^(|C|-varpi),
p=s/(1+s).
```

The quantum/archive sector is transported locally, but the unread geometry
marginal remains this classical law.  This is the cleanest decorated-CST
quantum-history model, but it has no derived geometry backreaction.

### Variant B: bounded retirement dynamics

Maintain `K` exclusive active block handles.  Choose an unordered active pair
at constant rate.  Its common-future transaction has two outcomes:

```text
survive: combine the pair, return it active, append one singleton;
retire:  move the combined block to the immutable sink, append two singletons.
```

Both branches retain active width `K` and preserve exactly

```text
active mass + sink mass = initial mass + appended singleton mass.
```

All disjoint branch-resolved cylinders close.  A positive retirement floor
gives a strict Foster--Lyapunov drift and a non-gelling active frontier.

This is an alternative coarse effective dynamics.  No theorem identifies it
with a CSG coupling sequence, so it must not be described as a derived
modification of ordinary CSG.

## 5. Cosmological state

`Omega` is the positive boundary/evaluation state.  Its presently certified
restrictions are:

| sector | state datum |
|---|---|
| parallel-top incidence records | symmetry-invariant de Finetti mixing measure `Lambda` on `Prob(F3^2)` |
| one-cycle marginal | `p=(t,(1-t)/2,(1-t)/2)` |
| finite payload carrier | invariant orbit masses `mu` |
| alternative history presentations | positive record/coherence coordinate `tau` |
| orientation | weights on the reflection-conjugate doublet |

On the parallel-top family,

```text
P_N = integral mu_row^tensor N dLambda(mu_row).
```

Consequently `Lambda` stores persistent relational correlations as well as the
one-row marginal.  Projectivity and covariance classify this state space but
do not select a point.

The core all-causet existence problem is now split precisely.  Once the
trivial coherent-character/Haar ray is supplied, tensoring it over the
immutable Hasse edges gives a projective state on every finite causet.  Every
deterministic incidence, holonomy, or seam view also has a composable
restriction channel: uncompute the child view, trace new archive factors, and
recompute the parent view.  Bare partial trace after forgetting a recomputed
orthogonal incidence view does not work; it dephases the parent by exact trace
distance `1-9^(-rank B_+)`.

Thus the immutable carrier and deterministic views are assembled in D45, but
the full `Omega` remains open at the stochastic layer: payload instruments,
completed-boundary outcomes, durable measurement records, and allowed cross-
register correlations have not yet been combined into one all-causet process.
Nor does the construction select the Haar ray from CST.  See
`all_causet_edge_haar_state_process_theorem.md`.

C51 closes the first stochastic case conditionally.  If an intrinsic rank-one
cycle closure is declared to publish its fresh `F3^2` holonomy, the unique
sharp controlled-copy instrument has nine normalized branches, preserves
prior geometry cylinders and disjoint spectators, and commutes branchwise for
edge-disjoint closures.  Its unread backaction is the required `8/9`
dephasing, while `do(R=0)` and conditioning on `R=0` differ by TV `8/9`.
Therefore a generative fact-creation process needs no terminal cap, but the
publication trigger is new law data.  Overlapping/contextual stochastic
composition remains open.  See
`rank_one_closure_publication_process_theorem.md`.

### Growth-drive nonselection

The model no longer treats a CSG coupling sequence as foundational merely
because it is convenient. D46 proves at the level of the finite append DAG
that covariance, projectivity and the existing quantum/state contracts do not
select a unique growth measure. Hard-constraint MaxCal returns its reference;
the two immediate uniform choices split covariance from projectivity; and two
different transitive-percolation laws serve only as explicit admissible
counterexamples to uniqueness.

There are four separate unresolved dynamical questions: append existence,
event timing, conditional branch probabilities, and publication. The identity
channel on a fixed D45 carrier is a stationary no-growth counterexample, and
any selected child kernel still leaves an arbitrary holding-rate function.
The intrinsic selection of these ingredients is O4, distinct from the
continuum/Einstein-limit problem O3 and the state-selection problem O1. See
`growth_drive_maxcal_nonselection_theorem.md`.

D47 extends this nonselection to quantum amplitudes. Tensoring any normalized
base append amplitude or operator family with the strict D45 edge-Haar maps
preserves its normalization, refoliation equations, projective phases, and
defects. The fibre therefore does not select which extension amplitude occurs.
Its nontrivial effect begins when a record is actually published: the
decoherence functional is multiplied by a positive record Gram kernel, which
preserves every diagonal history weight but can remove distinguishable-record
interference. A common future cap does not change relative path weights;
path-sensitive “will-have-been” selection is an additional boundary effect.
See `amplitude_fiber_blind_lift_theorem.md`.

C52 shows that fibre blindness is not forced once an operator-valued coupling
is admitted. On the completed diamond, the conserved `F3^2` holonomy can
control a binary amplitude for two nonisomorphic legal children. Gauge and
`GL(2,3)` covariance reduce the positive nondemolition family to independent
zero- and nonzero-holonomy amplitude vectors; locality and refoliation do not
identify them. The explicit witness produces `0.114712647054` bits of
holonomy-orbit/geometry correlation on the Haar state.

The mechanism remains conditional: neither orbit vector is selected and the
binary cell is not yet embedded into one normalized all-child process. See
`minimal_holonomy_controlled_geometry_amplitude_classification.md`.

D48 classifies the attempted global extension. Fixed C52 class weights can be
normalized over every child and preserve the tested spectator odds, yet fail
186 of 576 refoliation squares per holonomy sector. Every positive endpoint-
consistent repair is a Doob transform by harmonic data. Finite future caps
give exact repairs but alter the first transition when the cap horizon moves;
the minimal horizon-independent inherited-holonomy exponential forces the
fibre-blind value. A genuine autonomous version therefore needs an intrinsic
martingale/evolving conserved control or another selected physical principle.
See `global_holonomy_amplitude_doob_boundary_theorem.md`.

D49 tests whether newborn conserved increments themselves generate the
missing intrinsic martingale. They do not. Accumulated Haar holonomy has only
constant harmonic functions. The retained archive supports positive
`GL(2,3)`-invariant product martingales, but they are exactly freely selected
alternative-law likelihood ratios. When normalized conditionally in every
geometry branch their geometry effect is identically zero; a nonzero effect
requires branch-dependent means and hence an additional coupling. See
`newborn_increment_martingale_nonselection_theorem.md`.

D50 asks whether conservation can instead act before weighting by forbidding
some geometry children. It cannot in the core model: a child with `k` new
Hasse edges has exactly `9^k` archive extensions, always including the zero
extension, and normalized Haar gives this fibre total mass one. Empty support
appears only after supplying an additional target charge, flux, resource, or
similar exclusion principle. See
`decoration_extension_support_nonselection_theorem.md`.

D51 gives the remaining diagonal mechanisms a finite-instrument normal form:
state-independent geometry has scalar branch effects, while genuine response
requires a non-scalar effect, a state/resource kernel, or boundary
conditioning. C53 tests the smallest new access mechanism by conserving a
finite causal-cycle capacity `R+L=B`, with local append cost `ell=k-c`. The
support restriction is covariant, parent closed, spectator local, and exactly
refoliation invariant, but the resource and `B` are new state/model data and
the construction chooses no probabilities among its allowed children. See
`backreaction_origin_normal_form_and_cycle_capacity_theorem.md`.

D52 then shows that this particular resource does not solve geometry
selection. Chains and antichains both cost zero for every size, so `B=0`
retains the full ordering-fraction, height, and width ranges. Although the
seven-event filter excludes 29,151 of 96,428 natural-labelled causets, it
cannot make either causal extreme unavailable. The capacity model is kept as
a conditional consistency example, not adopted dynamics. See
`cycle_capacity_geometry_insufficiency_theorem.md`.

D53 locates observers as internal causal subsystems with durable orthogonal
records and future-supported read algebras. For a published diamond holonomy,
the invariant observer algebra distinguishes zero from nonzero. Its exact
all-child effect cone contains 20 non-scalar extreme points, and controlling
two independently valid growth laws by the two record sectors produces a
formally central-sector-controlled normalized geometry instrument. Its
spectator checks condition on the sector; causal access to that controller
by every newborn is not established. Thus formal non-scalar existence is
proved, while assembly of a located internal-observer process and selection
of its law pair, cone point and publication trigger remain separate gaps.
See `observer_location_and_geometry_effect_cone_theorem.md`.

C54 provides the first overlap correction. Two theta observers with records
`(a,b)` and `(b,c)` do not need the same literal operator; they need compatible
marginals of one effect on their glued record `(a,b,c)`. Conditional on the
canonical Haar restriction, positivity cuts the binary zero/nonzero response
square to a six-vertex polygon. The perfectly opposed sharp responses are
inconsistent, but non-scalar response remains possible with exact contrast up
to `2/3`. So causal overlap narrows the admissible observer-mediated laws
without deriving one. See
`overlapping_observer_effect_compatibility_theorem.md`.

C55 extends this from one binary question to the complete five-orbit geometry
instrument. The exact compatibility condition is
`sum_i(A_i-2B_i)_+<=1/3`. It removes all 20 sharp non-scalar D53 vertices:
overlapping observers cannot consistently make different public-holonomy
sectors choose different definite geometries. Non-scalar response remains,
but it must be unsharp; the compatible body has 100 non-scalar vertices and
maximum geometry TV `2/3`. This is a substantive restriction on admissible
backreaction, not a derivation of its law. See
`overlapping_observer_multioutcome_effect_theorem.md`.

C56 checks dynamical composition on the actual `K_(2,4)` carrier. Its seven
append orbits replace the five transported D53 outcomes, but the conclusion
persists: all sharp non-scalar responses fail while 294 unsharp non-scalar
vertices survive. The full `G=F3^2` overlap record has 729 states and maximum
geometry TV `8/9`; `2/3` belongs only to its scalar-component control. Canonical
strongly nondemolition diagonal square-root instruments commute on all 324
two-birth refoliation squares and preserve every public read, so classical
post-publication composition supplies no further selection. An equally CPTP
completion with identical effects but a translated record fails, making
nondemolition essential. This closes repeated public observation as a route
to the missing law; coherent prepublication dynamics or an autonomous global
extension remains required. See
`actual_carrier_observer_cp_refoliation_theorem.md`.

C57 tests that coherent/prepublication route without confusing the scalar
phase frame with the full decoration. On the direct `F3^2` lift
`M4 tensor M4`, diagonal `S4` invariance leaves a 15-dimensional non-Abelian
commutant. The 55 invariant phase-orbit effects therefore fail strict
outcome-resolved refoliation for every positive sharpness, unlike C56's
published diagonal record. Projecting onto the four isotypic sectors gives a
positive complete Abelian quotient that refoliates and retains exact maximum
sector TV `(197/486)lambda`. This is a real contraction and a candidate
observer/geometry interface, but it still selects neither the seven-outcome
geometry postprocessing nor `lambda`; treating multiplicity bases as gauge is
an explicit new principle, and a collective multi-birth instrument is not
excluded. See `prepublication_coherent_actual_core_refoliation_theorem.md`.

D54 then tests the premise under the full internal decoration-chart group.
Although the 16 tensor-product characters are faithful, only 2 of 48
`GL(2,3)` transformations preserve them projectively. Thus C57's carrier and
center are frame-relative, not intrinsic full-core objects. A covariant
coherent carrier still exists at dimension 729, and a smaller one may exist,
but neither has been adopted. The next problem is the minimum character set
closed jointly under internal `GL(2,3)` and causal `S4`; the premortem stops
before silently substituting one. See
`full_core_coherent_gl2_covariance_obstruction_theorem.md`.

D55 now derives the minimum intrinsic replacement. Vanishing joint cocycle
cohomology reduces projective covariance to literal orbit closure; the smallest
faithful `GL(2,3) x S4` orbit has 24 rank-one characters and spans all six
holonomy directions. Its commutant is already Abelian with five sectors of
ranks `1,2,3,6,12`. C58's canonical 729-outcome phase frame on this carrier is
positive, covariant and strictly refoliating, with maximum sector TV `64/81`,
but its geometry postprocessing remains free. This minimum is a replacement,
not an extension, of C57: retaining the old `C x C` frame requires exactly 241
states. The model has not chosen between the 24-state intrinsic and 241-state
continuity branches. See
`minimal_joint_covariant_coherent_carrier_theorem.md`.

D56/C59 sharpen the 24-versus-241 interpretation.  The 24-state carrier does
not admit a causal-equivariant linear section to a theta chart and contains no
old `M4` character simplex, but canonical Haar marginalization recovers eight
covariant copies of the old local `M3` qutrit algebra on every theta.  Two
overlapping charts sew into four projective-decoration-axis `M6` sectors with
exact shared-cycle descent.  Hence the 24-carrier passes operational observer
continuity while failing literal old-scaffold continuity.  The latter alone
would require 241 states. See `intrinsic_carrier_theta_descent_theorem.md`.

D57/C60 add the first nontrivial rank extension. At `K_(2,5)`, absolute
intrinsic minimality gives 40 states but no support-local `K_(2,4)` carrier.
Minimum support-natural capacity is instead 120: five disjoint D55 face
sectors permuted by `S5`. The carrier has an eleven-sector Abelian invariant
algebra, and its conditional phase frame composes through all twenty
five-to-four-to-three Haar squares with parent-face provenance retained. This
promotes support-natural induction—not independent rankwise minimum—to the
current finite-tower candidate. See `k25_intrinsic_carrier_tower_theorem.md`.

D58/D59 give the rank-six correction. The support-natural carrier does extend
to every `n>=4`, but as the four-support family
`C_n=direct-sum_(|T|=4) C_T`, of dimension `24 binom(n,4)`. At six branches
this is 360 states: six D57 faces overlap pairwise in fifteen D55 cells, so
minimal support—not a unique parent face—is the durable invariant. The
conditional phase instrument does not extend with it. The 360-state commutant
is `C^13 direct-sum M2 direct-sum M2`, and the uniform phase effects generate
that full non-Abelian algebra. Strict C58/C60 refoliation therefore fails at
the first overlapping-parent rank. This changes no growth or cosmological
state claim; it isolates a new two-qubit overlap-context problem. See
`four_support_carrier_gluing_theorem.md`.

D60/D61/C61 identify the new rank-six issue without repairing it by decree.
Minimal support is the unordered pair of parent faces, and no `S6`-covariant
distinguished parent exists. D59's global phase roots change support; keeping
only their fixed-support pieces loses `0.208357` of channel weight. A clean
normalized alternative exists conditionally: publish support first and run
C58 in that cell, giving 105 outcomes and `direct-sum_15 C^5`. The alternative
is covariant and refoliating, but support publication is not selected. Thus
the finite model now exposes a sharp global-coherence versus durable-context
choice rather than hiding it in the carrier definition.

D62 confirms that the context-first branch is natural across ranks but not
forced: it differs from C60 already at five branches. D63/C63 allow new events
to be occasional observers. With hazard `p`, an eligible event either does
nothing or publishes minimal support; all records retained means the universe
can remain globally pure, while subsystems decohere by the exact factor
`product(1-p_k)`. This alone leaves every support-diagonal record-blind
geometry distribution unchanged. Observable topology changes require either
future coherent recombination or a declared record-to-append response. The
model therefore separates observation frequency from geometry feedback rather
than treating measurement as automatically geometric.

D64 makes that separation causal rather than merely algebraic for **serial
record feedback**. A record produced by a full-past observer cannot affect a
spacelike anchor merely because the observer is first in one linear extension;
it is available to a descendant. This does not prohibit a same-update joint
birth/read instrument, which remains the distinct C52-style regional option.
On the certified `K_(2,6)` square, the descendant choice `x<g` versus `x`
incomparable `g` is a genuine one-relation geometry change.
C64 gives both a coherent response, attenuated by `1-p`, and a classical
published-record response based on the invariant relation `j in T`. Both are
positive, pure under full record retention, refoliating and `S6` covariant;
their sample responses have opposite signs. Consequently the model permits
observer-mediated geometry but derives neither its occurrence, strength nor
direction. Observation, publication and future response remain three separate
interfaces.

D65 checks whether those interfaces form a repeated induction. For two
overlapping membership records of one `K_(2,6)` support, the centered overlap
eigenvalue is `-1/5`; an additive coupling must therefore run as
`beta_2=(5/4)beta_1` to recover both one-record marginals. Universal
state-independent two-sided projectivity forces the response to be scalar.
A nontrivial conditional response exists only relative to a chosen `Omega`
and remains nonunique; as a martingale it changes realized conditional
propensities but leaves the unread growth measure fixed for every observation
hazard. The minimal model therefore distinguishes informational induction from
dynamical induction. Only the latter—active publication backreaction or a
coherent joint instrument—can change the ensemble geometry law.

D66 makes the active alternative explicit. In the affine two-observer cell,
`Q=M_Omega+delta R` is positive exactly for
`-1/24<=delta<=7/48`. Counting observing events is not intrinsic: two events
publishing the same fact spuriously contribute twice. C66 therefore proposes,
without adopting, `R` as log2 of the nonempty-atom count of the durable
commutative record algebra accessible to the future event. It counts a
duplicate join once and two
distinct binary facts twice; at `delta=1/12`, full distinct publication moves
the unread link probability from `1/2` to `2/3`, whereas full duplicate
publication moves it only to `7/12`. This is the first economical
ensemble-driving induction to survive the local tests, but its coupling,
scale, sign, higher-context consistency, state, and continuum meaning are all
unselected.

D67 shows why “rank” must be handled carefully. At three distinct reads the
four-of-six support constraint removes the `000` atom, leaving a seven-atom
algebra. The literal C66 quantity is accessible Hartley capacity `log2(7)`,
not the minimum binary-generator count `3`. Both agree at zero, one and two
records and both compose exactly; every symmetric triple value in `[2,3]`
also satisfies the tested monotonicity, subadditivity and flatness conditions.
The model has therefore found a consistent location for active induction but
not its constitutive valuation. Choosing capacity, generator count, or a
state-weighted information measure remains law/state input.

D68 further shows that causal locality does not resolve that choice. Two
spacelike record instruments can commute and leave one another's statistics
fixed without their supported joint carrier being Cartesian. Where both
records reach a common future, a positive interaction `gamma xy` is also
permitted without any Bell or refoliation failure. Conditional C68 selects
Hartley capacity uniquely only if the model adds full-product support plus
normalized monotone tensor extensivity; choosing additive geometry then
additionally sets `gamma=0`. These are explicit candidate law principles, not
consequences of the existing CST construction.

D69 supplies the corresponding typed normal form. An event is characterized
by invariant operational coordinates—append, cycle creation, public write,
seam completion and common-future read arity—and may carry several at once.
The conserved decorations determine exact capacity and interaction entries,
including opposite signs for constrained supports and seam surpluses. They do
not determine the covector that turns those entries into append probability.
Thus the minimal model now has a derived typed process grammar and a C69
candidate potential, but still no unique typed dynamics.

D70 narrows the missing dynamics further. The operational types form a
stratified process grammar, not one species list: causal transport and closure
may compete in a locally normalized geometry kernel, while publication and
seam values must be normalized conditionally inside the selected geometry
cylinder. Flattening those nine-state registers creates a factor-nine fake
force. Even after a positive capacity response is chosen, global one-move
softmax normalization fails disjoint refoliation when local partition
functions differ. C70 supplies a finite existence construction by adding a
covariant scheduler, but neither the response ratio nor scheduler is selected.

Thus the smallest outstanding dynamical datum is now the pair

```text
(local typed response, covariant scheduling/holding-rate rule),
```

defined consistently on overlapping active-front cells.

The D71 follow-up rejects a particular way of filling this gap. Ambient
cycle-rank-only response reads outside-precursor connectivity and violates
precursor-deletion Bell locality unless constant. The causal replacement is
already C53's local cycle cost, with D52's insufficiency and D48's normalization
problem intact. Literal nonempty current-maxima eligibility gives only chains
from one seed; rescaling a continuous-time clock cannot alter jump odds.
C70 therefore remains fixed-cell only, and no new dynamics is adopted.

The source-linked `geometry_effect_assembly_audit.md` now identifies the
remaining interface: D53's formal all-parent controller, C56's complete
remembered-base two-slot instrument, and C64's causally located binary
feedback have different certified domains and carriers. None supplies the
others' context-update maps. The next audit should follow C64 through one
actual append with explicit retained context and declared support, not
introduce new scores and normalize them. No new physics claim is added.

## 6. Exact law/state compatibility cone

Let

```text
r=x/q=(1-t)/(2t).
```

Bracket-independent fusion makes the survival factor a positive coboundary

```text
c(g,h)=a(g)a(h)/a(g+h).
```

With charge conjugation and neutral law scale `q0`, take

```text
a=(q0,r q0,r q0).
```

The distinct survival values are therefore

```text
(q0,r q0,r^2 q0).
```

Strictly positive survival and retirement require exactly

```text
0<t<1,
0<q0<min(1,r^-2).
```

For a fixed law scale this becomes

```text
t > sqrt(q0)/(2+sqrt(q0)).
```

This is the model's law/state compatibility cone.  Positivity narrows the
cosmological state family but does not choose one state.  Conversely, scaling
`q0` separately for each `Omega` admits every interior ratio, but makes the
survival timescale state-dependent.

### 6.1 The generic equality face is not critical

The equality `r^2 q0=1` removes the **minimum one-step** retirement bound, but
does not make retirement vanish.  On the exact representative face
`q0=1/4,t=1/5`, the survival values are `(1/4,1/2,1)`.  The sole
zero-retirement pair is `(1,2)`, and its forced survival update is

```text
(1,2) -> (0,b).
```

Thus the exceptional pair destroys itself rather than forming an absorbing
sector.  Exact unordered charge chains through `K=20` remain irreducible,
aperiodic, and positive-retirement under independent, perfectly equal, and
perfectly conjugate two-newborn laws sharing the same one-body marginal.  At
`K=12` the spectral gap is `0.184374` on the face versus `0.182842` at
`t=0.21`; there is no boundary-specific gap collapse.  The independent-input
one-step retirement is exactly `43/100`.

The generic equality face is therefore a **zero-retirement-channel face** or
**loss-of-uniform-ellipticity face**, not a derived critical surface.  Only its
closure endpoint `(q0,t)=(1,1/3)` makes every retirement probability vanish
and recovers the already-certified gelling process.  Endpoint scaling may be
studied, but gelation is not yet a spacetime continuum limit.  The exact
certificate is `support_law_state_cone_boundary_gate_result.md`.

### 6.2 The closure endpoint has a mean-field condensation crossover

The endpoint scaling has now been tested.  On the equality face set

```text
s=sqrt(q0)=1-epsilon,
t=s/(2+s).
```

The retirement channels are `1-s^2` for a pair containing charge zero,
`1-s` for equal nonzero charges, and zero for opposite nonzero charges.  The
endpoint charge marginal is uniform, so its iid activity is

```text
rho_bar=(4/3)epsilon+O(epsilon^2).
```

For the certified constant-hazard process, the exact closed stationary moment
equations imply the joint-limit identity

```text
rho=z/K  =>  E[Q]/E[M^2] -> 1/(1+z),
M=sum_i n_i,  Q=sum_i n_i^2.
```

Thus the charge-resolved endpoint predicts the scaling variable `K epsilon`
and curve `1/(1+4K epsilon/3)`.  Fifty-seven charge-resolved runs through
`K=128` give activity/epsilon `1.325204`, fixed-width mass exponent
`-0.931083` against `-1`, maximum activity-matched condensation residual
`0.032743`, and maximum parameter-free curve residual `0.034379`.  Equal-pair
and conjugate-pair two-newborn controls retain the crossover.  Every run
closes the append-only mass ledger exactly.

This promotes the endpoint to a genuine critical locus of the **declared
bounded active-front model**, but only in the sense of a finite-size
mean-field condensation crossover.  Small `K epsilon` means that one or a few
blocks carry a macroscopic fraction of active mass.  No metric, dimension,
manifoldlikeness, or Lorentzian continuum follows.  Indeed, a dominant block
may be an obstruction to extended spacetime.  The next geometric question is
whether intrinsic causal distance or interval-abundance observables acquire a
controlled scale on this mass partition.  The certificate is
`support_law_state_endpoint_mass_scaling_gate_result.md`.

### 6.3 Replacement-birth geometry is not selected

The endpoint mass process still does not define a causal geometry.  A block
union has a unique induced order only when the ambient causet is retained;
append-only growth cannot add relations between already-existing events.  But
the retirement rule says only that one or two fresh singleton handles return.
It does not specify their precursor down-sets.

For two opaque singleton parents, one birth has three exchange-covariant
precursor orbits—`empty`, `A or B`, and `AB`—and two exchangeable births have
seven.  Requiring at least one genuine common-future event still leaves three
retirement orbits.  All 336 disjoint branch-policy combinations refoliate
exactly, while the identical survival mass update realizes ordering fractions
`0`, `1/3`, and `2/3` on three events.  Thus covariance, locality, conservation,
and endpoint scaling do not determine height or dimension.

The minimal conditional `cap+filler` rule (`survive: AB`,
`retire: (AB,empty)`) is coherent but adds cap/filler roles and an empty-filler
axiom.  The cleaner programme-level bridge is to let an ambient decorated-CSG
law assign every newborn precursor and make retirement an active/sink
eligibility decoration on that causet.  This coupled kernel has not yet been
constructed.  The exact certificate is
`support_retirement_geometry_precursor_nonselection_gate_result.md`.

### 6.4 The ambient causet already supplies the canonical frontier

The precursor ambiguity disappears if retirement is read from the ambient
causet rather than implemented by replacement births.  In transitive
percolation, take the active set to be `Max(C_n)`.  Its width obeys the exact
law

```text
K_(n+1)=1+Binomial(K_n,1-p),
```

because an old maximum retires exactly when the newborn directly selects it.
No event or record is deleted.  At fixed `p`, the limiting mean is `1/p`, the
variance is `(1-p)/[p(2-p)]`, and the mean retirement count per append is one.
Complete history weights are `p^L(1-p)^I`, with `L` the Hasse-link count and
`I` the incomparable-pair count, so the construction is discretely generally
covariant.

The finite certificate exhausts 12,131 selection transitions through five
parent events, all 4,824 naturally labelled six-event causets, and 376,292
disjoint append squares.  On the independently tuned trajectory
`p(N)~(a log N+b)/N`, it predicts `E[K_N]~N/(a log N+b)`: a divergent but
subextensive causal working set.

This is now the canonical fundamental geometry.  The fixed-`K` retirement
model remains a valid effective block extension, including its compatibility
cone and condensation theorem, but its pair-survival scale `q0` is not the CSG
coupling `1-p`.  The remaining dynamical bridge is to let decorations or the
state affect ambient precursor weights while preserving Bell causality and
DGC.  See `canonical_maximal_frontier_csg_retirement_theorem.md` and
`support_canonical_maximal_frontier_csg_retirement_gate_result.md`.

### 6.5 A consistent diagonal state-to-geometry kernel

There is now an exact nontrivial way for durable state data to alter the
ambient causal law.  Let each event retain a type `a`, let a newborn receive
type `b` from a diagonal state `mu`, and let it independently select old event
`x` with probability `p(a_x,b)` before transitive closure.  The aggregated
precursor law is

```text
Pr(P,b)=mu(b)
        product_(x in Max(P)) p(a_x,b)
        product_(y outside P) [1-p(a_y,b)].
```

Normalization and matched-read Bell cancellation are exact.  DGC on the
two-birth antichain forces and, on full support, is guaranteed by
`p(a,b)=p(b,a)`.  Thus the complete history weight is intrinsic to the final
marked causet.  The old source-only hazard fails precisely because it is not
symmetric under exchange of two incomparable typed births.

The maximal frontier becomes type-sensitive:

```text
K_a(n+1)=1[b=a]+Binomial(K_a(n),1-p(a,b)).
```

With `r_a=sum_b mu_b p(a,b)`, its stationary mean is `mu_a/r_a` and
stationary causal retirements still total one per append.  The certified
`Z3` equality/difference kernel changes precursor odds by a factor of nine
when only durable types change, and changing `mu` changes the geometry
marginal and frontier width.

This is an all-depth theorem for abstract marked causets and an exact diagonal
state-to-geometry model family.  It is not yet coherent quantum backreaction.
The endpoint type must still be realized functorially from the actual
incidence/provenance archive, and neither its kernel nor `mu` is selected.
See `symmetric_endpoint_kernel_decorated_csg_theorem.md` and
`support_symmetric_endpoint_kernel_csg_backreaction_gate_result.md`.

### 6.6 Why the first provenance realization is not yet closed

On the certified `A3 -> A6` peer-cap tower, the named newborn trit is invariant
under every anchor interchanger.  The candidate refinement
`t=g0+g1+g2 mod 3` has nine incident-edge outcomes per type, is permutation
covariant, commutes across peer births, and marginalizes to the endpoint
kernel.  Thus neither chart dependence nor incidence refinement is the
obstruction.

The obstruction is support closure.  The tower contains only mutually
unlinked caps.  A nonconstant positive endpoint kernel also permits the later
cap to select an earlier cap; this replaces three newborn Hasse edges by one
cap-to-cap edge and changes the minimal cycle rank from two to zero.  Those
linked geometries require a different provenance fiber.

The raw peer cylinder refoliates but has total mass only `109/576`.  Locally
renormalizing it produces 162 birth-order failures with maximum defect
`4/665`.  For Haar types the equal- and different-pair third-birth masses obey

```text
Z_equal-Z_different=(q_same-q_different)^2/3,
```

so restricted DGC forces the constant-kernel limit.  The endpoint theorem is
not rejected; the fixed tower is too small.  A normalized realization needs
provenance carriers indexed by causal geometry and comparison maps between
linked and peer fibers.  See
`endpoint_kernel_provenance_support_closure_no_go.md` and
`support_endpoint_kernel_provenance_tower_realization_gate_result.md`.

### 6.7 The minimal geometry-fibered repair

The required linked/peer completion exists on one finite completed region.
Take three boundary sources and a common future boundary cap, with either two
peer internal events or a linked internal chain.  Impose zero internal
divergence on oriented `F3` Hasse-edge labels.  Both geometries then map onto
the same 27-state `A4` boundary, but their provenance fibers differ:

```text
peer:   27 fillings = one F3^3 cycle torsor,
linked:  1 filling.
```

The normalized uniform-fiber states define exact boundary coisometries.
Cycle translations uniquely select the peer uniform evaluation line, and an
exact Fourier basis retains the other 26 cycle modes.  Thus one endpoint
decision has the normalized isometry

```text
J_ab=sqrt(1-p(a,b)) V_peer + sqrt(p(a,b)) V_link.
```

A complementary two-outcome cap rotation makes the peer/link comparison
unitary, permits a nonzero gauge-invariant geometry cross term, and requires
no postselection or deletion of cycle information.  The `F3^2` tensor lift has
729 boundary labels and 729 peer fillings per boundary.

This is conditional on the Gauss constraint, counting metric, endpoint types,
kernel and cap phase.  It repairs one binary decision only.  See
`geometry_fibered_incidence_provenance_junction_theorem.md` and
`support_geometry_fibered_incidence_provenance_junction_gate_result.md`.

### 6.8 The first overlap forces the seam

Two such cells were glued along a source and cap with no shared edge.  The
overlap has two connected components, so Mayer--Vietoris predicts

```text
s=2-1-1+1=1.
```

Direct `F3` incidence ranks confirm this in every peer/linked branch.  The
local/global cycle dimensions are respectively `6/7`, `3/4`, `3/4`, and
`0/1`.  Hence the tensor product of local archives is short by exactly a
factor three per scalar character.  It can give the correct boundary-only
evaluation while still failing to reconstruct the global archive; its
single-coset uniform state has overlap squared only `1/3` with the global
uniform state.

Every merged boundary label has exactly three compatible pairs of local
source/cap flow allocations.  Retaining that already-present allocation seam
is necessary and sufficient to complete each scalar fiber; no new primitive
datum is added.  For the full `F3^2` decoration this is a nine-state, two-trit
seam and
the no-seam overlap squared is `1/9`.  Because the seam dimension is the same
in all four geometry branches, a normalized seam ket leaves the endpoint
kernel probabilities and Bell-spectator cancellation unchanged.  This
closes the first two-junction archive square without adding a tunable
coupling.  See
`overlapping_geometry_junction_seam_composition_theorem.md` and
`support_overlapping_geometry_junction_seam_composition_gate_result.md`.

### 6.9 The three-cell associator is a chart change

For three cells the global cycle rank exceeds the sum of local ranks by two
in all eight peer/linked branches.  Every one of the 2,187 merged scalar
boundaries has nine compatible local source/cap allocations.  The seam bases
adapted to `((UV)W)` and `(U(VW))` satisfy

```text
M=[[2,2],[1,0]] in GL(2,3),  det(M)=1,
```

or, on allocation coordinates, `(x,y)->(y,Q-x-y)` for recorded merged source
flow `Q`.  All 19,683 allocations have zero roundtrip, associator, and
three-chart cocycle failures.  The map is therefore a nine-state permutation
unitary, not a physical transition.  It preserves all eight nontrivial scalar
Fourier modes.  The full `F3^2` seam has 81 states and preserves all 80
nontrivial modes.

The nonidentity map makes the archive pseudonaturally associative with a
strict chart cocycle, rather than literally strict in one fixed coordinate
basis.  No associator phase or new register is needed.  See
`three_geometry_junction_seam_associator_theorem.md` and
`support_three_geometry_junction_seam_associator_gate_result.md`.

### 6.10 The incidence-seam pentagon closes

Four cells have a three-dimensional scalar seam in every one of their sixteen
peer/linked branches.  All five binary parenthesizations independently give
rank-three seam bases that complete the global incidence cycle space.  Every
one of the 19,683 merged scalar boundaries has 27 local source/cap
allocations, and all 531,441 allocations conserve the cap flow.

The five Stasheff edge maps are invertible `GL(3,3)` permutations of the 27
seam states.  The three-edge long route and two-edge short route agree
exactly, and every five-chart cocycle closes.  Consequently all 26 nontrivial
scalar Fourier modes survive.  The full `F3^2` seam has 729 states and retains
all 728 nontrivial modes.

This gives a canonical phase-free pentagon in the incidence seam sector with
no new register.  It does not show that a separate quantum comparison
3-cocycle is absent or uniquely selected.  Arbitrary-cover coherence, the
all-causet geometry functor, and recovery of the full multi-birth
normalization remain unproved.  See
`four_geometry_junction_seam_pentagon_theorem.md` and
`support_four_geometry_junction_seam_pentagon_gate_result.md`.

### 6.11 All-rank common-interface coherence

The pattern is now a theorem for every finite `n>=2`.  For connected,
edge-disjoint cells sharing exactly source and cap,

```text
beta(global)=sum_i beta_i+n-1.
```

Each merged boundary has an affine `F3^(n-1)` torsor of local source/cap
allocations.  Any ordered binary tree records the source total in the left
subtree of each internal node; given the root total, these data recursively
recover every leaf allocation.  Hence all tree transitions are affine
`GL(n-1,3)` permutations satisfying the strict encode/decode groupoid law,
so every associahedron coherence diagram commutes.

Directed source-to-cap paths embed the tree coordinates as a genuine
`(n-1)`-dimensional complement of the local cycle spaces.  At rank `n`, all
`3^(n-1)-1` scalar Fourier modes and all `3^(2(n-1))-1` full-`F3^2` modes are
retained.  The finite certificate reaches `n=7`, all 196 binary trees and all
252 peer/linked branches with zero defects.

This closes the entire common-source/cap family.  It does not cover unequal
pairwise overlaps, nontrivial triple intersections, cyclic/general nerves, or
arbitrary causets.  See
`all_n_common_interface_geometry_junction_functor_theorem.md` and
`support_all_n_common_interface_geometry_junction_functor_gate_result.md`.

### 6.12 The first cyclic cover forces a nerve seam

The minimal non-star test uses three connected cells whose three disjoint
pairwise interfaces each contain two vertices, with empty triple
intersection.  The cover nerve is a triangle.  Across all eight peer/linked
branches, the global cycle rank exceeds the sum of local ranks by four.

Only three of those dimensions come from the reduced-`H0` seams of the
original pairwise interfaces.  Their explicit incidence cycles have rank
three modulo local cycles and leave one exact deficit.  A fourth closed flow
lifting the unique `H1` cycle of the triangle nerve completes the global
archive in every branch.

The boundary census makes the same obstruction operational.  Each of the 243
global scalar boundaries has 81 compatible triples of local boundary
allocations.  The three original pairwise reads take only 27 values, each
with three preimages.  Adding one nerve-cycle coordinate makes the read
bijective.  All three iterated-gluing orders give affine `GL(4,3)` charts on
the same allocation torsor and obey the strict chart cocycle across all
19,683 allocation rows.

Thus “retain one seam per original pairwise overlap” is false.  The corrected
rule is to recompute the composite intersection at each gluing or retain the
equivalent derived Cech/chain ledger, including nerve cycles.  The additional
coordinate is a read of the existing local boundary allocations, not a new
primitive physical register.  Omitting it loses a factor three at scalar
`F3` level and a factor nine for `F3^2`.

This closes the smallest cyclic nerve, not arbitrary nerves, higher Cech
degrees, or nonempty triple intersections.  See
`triangle_nerve_geometry_junction_cech_theorem.md` and
`support_triangle_nerve_geometry_junction_cech_gate_result.md`.

### 6.13 A triple overlap fills and kills the nerve cycle

The direct control adds one common triple-overlap vertex while leaving every
pairwise intersection two-component.  The cover nerve is now a filled
triangle.  Inclusion–exclusion lowers the global-minus-local cycle dimension
from four to three in all eight peer/linked branches.

The three original pairwise seam cycles now complete the global incidence
archive.  The path lift of the apparent triangle loop remains closed, but it
adds zero quotient rank: in every branch it is a combination of pairwise
seams modulo local cycles.  This realizes the simplicial identity that the
oriented edge loop is the boundary of the triangular 2-simplex and hence zero
in nerve `H1`.

Correspondingly, every one of 27 global boundary labels has 27—not 81—local
allocation triples.  The three pairwise reads are bijective across all 729
rows.  Every first gluing contributes one seam; because the two remaining
interfaces meet at the triple vertex, the composite intersection has three
components and contributes two more.  All three parenthesizations are affine
`GL(3,3)` charts with a strict cocycle.

Thus the empty/filled comparison is exact:

```text
empty triple:  3 pair seams + 1 nerve-H1 seam = 4,
filled triple: 3 pair seams + 0 nerve-H1 seam = 3.
```

For `F3^2`, filling the triangle reduces the seam archive from 6,561 to 729
states.  This is a descent relation, not dynamical erasure or a new physical
flatness law.  See `filled_triangle_geometry_junction_cech_boundary_theorem.md`
and `support_filled_triangle_geometry_junction_cech_boundary_gate_result.md`.

### 6.14 General vertex-overlap descent

The common-interface and triangle results are now instances of one all-finite
theorem.  Let a connected graph `G` be covered by connected cells `U_i` whose
edge sets are disjoint, so overlaps contain vertices but no edges.  Form the
bipartite incidence multinerve `K` with one node for every cell, one node for
every shared global vertex, and one edge for every cell membership at that
vertex.  Then

```text
H1(G;F3) / direct_sum_i H1(U_i;F3)  ~=  H1(K;F3).
```

For a connected cover,

```text
seam dimension = sum_shared_v (multiplicity(v)-1) - number_of_cells + 1.
```

This follows directly from the chain complex.  Quotienting each connected
cell by its local cycles leaves its zero-sum boundary-divergence assignments.
Private-vertex divergence must vanish globally.  The remaining variables are
the cell-to-shared-vertex allocations, with zero sum at every cell and every
shared vertex—exactly the cycle space of `K`.

The theorem is component sensitive.  An ordinary nerve records only whether
an intersection is nonempty and loses repeated disconnected overlap
components.  The multinerve retains each shared vertex as a distinct
allocation channel.  Higher vertex overlaps are handled automatically: one
vertex shared by three cells is one three-spoke node, imposing precisely the
filled-triangle relation found above.

The machine census checks 1,167 connected cover patterns, 18,872 independent
local tree/cycle branches, and 50,126 insertion orders.  Every lifted
multinerve basis completes the global archive, and every insertion order sums
the Mayer–Vietoris increments to the same rank.  There are 869 controls where
the ordinary simple nerve one-skeleton gives the wrong answer.

This closes finite conserved-flow descent for connected edge-disjoint cells
with vertex-only overlaps.  Shared-edge or higher-chain intersections require
the full Čech–cellular total complex and remain open.  See
`general_vertex_overlap_incidence_multinerve_theorem.md` and
`support_general_vertex_overlap_incidence_multinerve_gate_result.md`.

### 6.15 Shared edges require the Čech mapping cone

For two connected cells with arbitrary shared subgraph `I` and connected
union `G`, the exact graph Mayer–Vietoris sequence is

```text
0 -> H1(I) -> H1(U) direct_sum H1(V) -> H1(G)
  -> reduced_H0(I) -> 0.
```

Therefore

```text
beta1(G)=beta1(U)+beta1(V)-beta1(I)+c(I)-1.
```

This reveals two distinct roles for overlap data.  Every additional connected
component creates one seam through `reduced_H0(I)`.  Every cycle already
contained in the shared subgraph identifies one duplicated cycle in the two
local archives through `H1(I)`.

The exact chain model is the mapping cone

```text
T2=C1(I),
T1=C1(U) direct_sum C1(V) direct_sum C0(I),
T0=C0(U) direct_sum C0(V).
```

The `C0(I)` coordinates are relative local allocations.  The `C1(I)`
differential identifies shared-edge copies and removes the false allocation
directions along their boundaries.  Consequently a connected shared tree
creates no seam; two disconnected shared components create one; and a shared
cycle creates a local-archive relation rather than a new seam.

All 1,099 labeled overlap graphs through five vertices and 4,396 independent
private tree/cycle branches pass exactly.  The vertex-only multinerve gives
the wrong count on 1,094 cases—every case containing a shared edge.  The
mapping cone satisfies `d1 d2=0` and reproduces global `H1` throughout.

This closes arbitrary finite shared subgraphs for two cells.  Three or more
cells require the full multi-column Čech–cellular total complex.  See
`two_cell_shared_edge_cech_mapping_cone_theorem.md` and
`support_two_cell_shared_edge_cech_mapping_cone_gate_result.md`.

### 6.16 The full finite graph-cover total complex

The three-cell higher-overlap gate supplies the missing columns and yields the
general finite theorem.  For a graph cover `{U_i}`, define

```text
C_pq = direct_sum_(i0<...<ip) C_q(U_i0 intersection ... intersection U_ip)
```

and use total differential

```text
d = partial_cellular + (-1)^q partial_Cech.
```

The augmentation from this total complex to the global graph chain complex is
a quasi-isomorphism.  The proof is local to each graph vertex or edge: its
horizontal Čech row is the augmented simplex complex on the cells containing
it, which is exact.  Therefore

```text
H_*(Tot C) ~= H_*(G)
```

for every finite graph-subcomplex cover.

For three cells,

```text
T3 = C1(triple overlap),
T2 = pairwise C1 + triple C0,
T1 = local C1 + pairwise C0,
T0 = local C0.
```

The triple `C0` column relates pairwise seam allocations.  Omitting it
overcounts `H1`.  Triple `C1` relates pairwise shared-edge identifications;
omitting it leaves spurious `H2`.  These are higher consistency relations,
not additional physical decorations.

The gate checks 515 membership-labelled overlap configurations and 4,120
private-cycle branches.  Pairwise cones alone fail in 467 configurations, and
the triple-`C1` relation is necessary in 98.  The complete complex has zero
chain and homology defects throughout:

```text
H0=F3, H1=H1(global graph), H2=H3=0.
```

This closes finite graph-chain kinematic descent.  What remains is no longer
the seam bookkeeping itself, but derivation of the physical cover/comparison
structure from CST growth and its quantum amplitudes.  See
`finite_graph_cover_cech_cellular_total_complex_theorem.md` and
`support_three_cell_shared_chain_cech_total_complex_gate_result.md`.

### 6.17 Append naturality of the intrinsic shadow archive

The first dynamical part of that remaining gap now closes.  For a finite
causet, choose the already-defined intrinsic cover of its Hasse graph by

```text
U_b = J^-(b),  b in Max(P).
```

Under one append, an old maximal shadow maps to itself if the maximum remains
active.  If it is retired by the newborn precursor, its whole causal past is
contained in the newborn shadow and the cell maps there.  This is a
subordinate cover map and induces a chain map on the complete Čech--cellular
total complex.

Two disjoint births expose exactly why raw chart equality is too strong.  If
an old maximum lies in both precursors, one order sends its cell to newborn
`e` and the other sends it to newborn `f`.  The maps differ, but the old cell
lies in `U_e intersection U_f`; the two maps are contiguous and the signed
Čech prism gives

```text
F_(e then f)-F_(f then e)=dH+Hd.
```

Thus the intrinsic shadow complex is an append functor into the homotopy
category.  After augmentation, its `H1` archive is an ordinary strict
refoliation-independent functor.  The map is injective because append growth
only enlarges the Hasse graph and a graph has no two-boundaries capable of
killing an old cycle.

The finite certificate exhausts 3,645 disjoint append squares on all
naturally labelled old causets through four events.  Among 4,510 distinct
shadow complexes, 1,275 squares have genuinely unequal raw maps; all and only
the doubly-retired cases differ, and all 1,275 admit explicit nonzero prism
homotopies.  No old `H1` class is lost and every transported class is order
independent.

This derives the classical CST cover/comparison map that C43 left open.  It
does not yet attach a Hilbert metric or quantum phase to the prism, prove
compatibility with the coherent `Q` instruments, or compare inequivalent
final causets.  Those are now the sharply isolated quantum lift.  See
`causal_shadow_append_homotopy_naturality_theorem.md` and
`support_causal_shadow_append_naturality_gate_result.md`.

### 6.18 Quantum lift and the residual projective phase

The C44 archive map has a strict quantum lift once the declared counting/Haar
metric is used.  If

```text
i:H1(P)->H1(P')
```

is the injective append map, duality gives the surjective holonomy restriction

```text
r=i^*:H^1(P')->H^1(P).
```

Define the normalized pushforward

```text
Q_r|x> = |r(x)>/sqrt(|ker r|).
```

It is a coisometry.  Surjective kernel sizes multiply, so these `Q` maps
compose exactly.  Since C44 makes both disjoint birth orders the same map on
`H1`, their dual restrictions and complete quantum `Q` operators are
literally identical.  The adjoint `Q_r^*` is the coherent uniform extension
over every compatible new holonomy.

The construction is outcome complete: `Q_r^*Q_r` is a projector and its
orthogonal complement supplies the retained no branch.  Both paths therefore
give the same normalized instrument and the same pullback of every effect,
including non-diagonal Fourier effects.

The exact census rechecks all 3,645 C44 squares and 4,510 shadow complexes,
reaching final cycle rank four and 81-dimensional holonomy Hilbert spaces.
Every `Q` composition, coisometry, completed instrument and non-diagonal
effect square passes.

Phase uniqueness has a precise qualification.  Additive-translation
covariance removes all label-dependent twists: among 19,683 cube-root phase
functions on the minimal `F3^2 -> F3` restriction, exactly the three constant
functions survive.  But a scalar swap phase can give nontrivial holonomy
around a two-birth square while still satisfying the three-birth braid.
Chain homotopy and triple coherence alone therefore do not rule out a
projective append cocycle.

The adopted positive counting-cone `Q` has real nonnegative entries, and the
independent cross-context theorem fixes its scalar phase to zero.  Hence no
new phase is required in the current branch.  The remaining freedom is
selection: bare CST has not yet derived the counting-positive branch or
excluded projective alternatives outside it.  See
`causal_shadow_quantum_prism_lift_theorem.md` and
`support_causal_shadow_quantum_prism_lift_gate_result.md`.

### 6.19 Operational status of a projective refoliation phase

The residual C45 projective phase is now classified by observer access.  If
the two birth orders remain coherent, their common archive isometry factors
from the route pointer:

```text
(|0> + exp(i phi)|1>)/sqrt(2) tensor Q^*|psi>.
```

Complementary pointer measurements recover

```text
<X>=cos(phi),
<Y>=sin(phi).
```

Thus the phase is mathematically measurable, including its orientation.

But copying which order occurred into durable schedule records produces

```text
(|0...0> + exp(i phi)|1...1>)/sqrt(2).
```

Every proper subsystem and every observable diagonal in the classical
schedule basis is exactly phase independent.  Only a joint complementary
measurement on **all** schedule copies recovers the global `X` and `YX`
parities.  This is ordinary redundant-record phase superselection in the
specific CST archive: the information remains in the complete dilation but
is absent from the frozen observer algebra.

The machine gate checks `phi=0,+2pi/3,-2pi/3`, zero through five redundant
copies, the nontrivial `F3^3 -> F3` C45 coisometry, three old archive states,
complete binary eraser outcomes and a disjoint spectator.  All fourteen tests
pass.  The unread geometry/archive state and every local schedule marginal
are phase blind, while full access recovers exact cosine and sine fringes.

Therefore the current positive phase-zero model loses no observable freedom.
Making a projective phase physical requires two new bridges: coherent
preparation of alternative birth orders and a completed-common-future
quantum-eraser instrument with nonclassical access to every schedule record.
The existing cap does not supply this while retaining durable records.  See
`refoliation_phase_superselection_quantum_eraser_theorem.md` and
`support_refoliation_phase_observability_gate_result.md`.

### 6.20 Inequivalent boundaries inside a common future

The positive-Haar transport also supplies the missing finite comparison when
two genuinely inequivalent causet boundaries occur as stems of a specified
common future `R`.  If their holonomy restrictions are `r` and `s`, define

```text
K_R(P,P') = Q_r Q_s^*.
```

This is not a fitted overlap.  Its entries count common extension fibers with
the unique Haar normalization.  Writing `p,q` for the endpoint cycle ranks
and `j` for the rank of the joint restriction `(r,s)`, the shared embedded
cycle dimension is

```text
c=p+q-j.
```

The cross operator has rank `3^c` and every nonzero singular value is one.
It is therefore a partial isometry and a contraction; `K^*K` together with
`I-K^*K` gives a positive complete binary instrument.  If the common future
grows further, C45 coisometry gives `Q_t Q_t^*=I`, so `K` is literally
unchanged.  The comparison is available at any reconvergence and does not
require a distinguished terminal cap.

The finite census contains 8,852 nonisomorphic incomparable stem cospans
through five common-future events and 1,040 intrinsic complexes.  All rank,
spectrum, fiber-amplitude, instrument and later-cap tests pass.  Larger named
examples distinguish a shared diamond cycle (`c=1`, rank three) from
independent diamond/theta cycles (`c=0`, rank one).

The limitation is decisive: the abstract endpoints do not determine their
cospan.  The same two one-cycle carriers can be embedded as the same cycle or
as independent cycles, producing different `K`.  Thus the construction is a
canonical causal-cobordism comparison **relative to a specified common
future**, not an inner product between arbitrary universes.  A law or state
must still select or sum over common futures.  See
`common_future_causal_boundary_comparison_theorem.md` and
`support_common_future_cross_comparison_gate_result.md`.

### 6.21 Common-refinement sectors and what `K` forgets

C47's cospan dependence has an exact finite classification.  For a cospan
`P->R<-P'`, form the boundary span

```text
D=im(P) union im(P').
```

This is a downset.  Two cospans over the fixed endpoints admit a common
injective stem refinement exactly when their boundary spans are isomorphic
over both endpoints.  Necessity follows from injectivity and order
reflection.  Sufficiency is constructive: freely amalgamate disjoint copies
of the two apices outside their common downset `D`.  Both apices remain stems.

The quantum comparison factors through

```text
L_D=im[H^1(D)->H^1(P)+H^1(P')],
support(K_D)=L_D.
```

Thus the positive-Haar `K` is faithful on the complete subdirect cohomology
relation, not merely its shared dimension.  Equal rank is insufficient: two
one-cycle relations of slopes `+1` and `-1` give different rank-three
operators.  Every compatible refinement nevertheless gives exactly the same
full `K`.

But `K` is not faithful on causal spans.  Two fixed singleton endpoints can
be identified in a one-event span or kept distinct in a two-event span.  Both
have trivial cohomology and `K=(1)`, yet they cannot share an injective
refinement because equality and inequality of the endpoint images cannot
both be preserved.

Therefore the full refinement sectors are boundary-span sectors, while `K`
classifies their cohomological comparison image.  The causet gate checks
17,406 refinement legs and 1,111 genuinely branching apex pairs through five
events; an independent census exhausts all 107 subdirect `F3` relations
through two trits per endpoint.  All thirteen tests pass.  The remaining
law/state problem is selection or summation of boundary spans, not an
arbitrary normalization within one span.  See
`common_refinement_boundary_span_sector_theorem.md` and
`support_common_refinement_comparison_sector_gate_result.md`.

### 6.22 CSG history weights do not select comparison queries

The remaining “measure over spans” question factorizes into three maps:

```text
CSG history law mu_n(C)
  -> endpoint-pair selector s(alpha|C)
  -> colored boundary span D(alpha).
```

Once its positive coupling sequence is chosen, CSG gives a normalized,
projectively consistent and DGC measure `mu_n` on causal histories.  If a
normalized relabeling-covariant selector `s` is separately supplied, then

```text
nu_n(D)=sum_C mu_n(C) sum_alpha s(alpha|C) 1[D(alpha)=D]
```

is automatically a normalized classical pushforward.  Recording `D`
orthogonally makes this measure exactly cut consistent: later growth acts by
identity on the durable span record.  Selecting a pair afresh at a later cut
is a different observable and need not reproduce the earlier record.

Bare CSG does not determine `s`.  Uniform weighting of all admissible stem
pairs and weighting by `2^(|P|+|P'|)` are both normalized and relabeling
covariant, yet at five events their span measures have total-variation
distances `0.360084`, `0.292524`, `0.176671`, and `0.331602` across four
positive coupling families.  Covariance therefore leaves genuine comparison
access freedom.

The quantum consequence is equally sharp.  Weighting the complete C47
instrument for each span and retaining its orthogonal record gives a
normalized block-diagonal mixture.  Relative span phases are invisible.  A
coherent sum needs amplitudes `sqrt(nu(D)) exp(i theta_D)` and a nonclassical
eraser accessing every durable span record.  In the two-sector control,
phases `0,+/-2pi/3` leave the retained state unchanged but move a complete
eraser's `+` probability from `1` to `1/4`.

Thus CSG supplies history probabilities, not a unique distribution over
comparison questions and not coherent geometry amplitudes.  The exact gate
checks 1,628 transitions, 352 coupling-resolved isomorphism classes and 816
selector/state cases with fourteen passing tests.  See
`csg_history_vs_boundary_span_measure_theorem.md` and
`support_csg_boundary_span_measure_gate_result.md`.

### 6.23 Endpoint types repair one geometry diagnostic, not manifoldlikeness

The D41 kernel has now been tested on intrinsic causal-set observables after
forgetting every type label.  In the symmetric contrast family

```text
p_same=p0(1+c),
p_diff=p0[1-c S/(1-S)],    S=sum_a mu_a^2,
```

the mean direct-selection probability remains exactly `p0`.  Retuning every
cell to the same four-dimensional Myrheim--Meyer ordering fraction therefore
separates causal shape from raw relation density.

For `mu=(1/2,1/4,1/4)` and `c=3/2`, a fresh-seed held-out test validates a
large-`N` interval-abundance improvement.  At `N=4096`, total-variation error
against independent 4D Minkowski references falls from `0.0860` to `0.0362`
at observation size 40 and from `0.1158` to `0.0564` at size 80.  Thus durable
types and their state genuinely backreact on the unmarked causal order, and
the scalar transitive-percolation locality defect is not immutable.

The independent midpoint-scaling falsifier fails, however.  With the kernel
frozen, the mean absolute 4D midpoint residual on intervals of size `64--127`
increases by `0.1029` at `N=2048` and `0.0534` at `N=4096`, both with positive
95-percent bootstrap lower bounds.  The model repairs local interval counts
without recovering the proper-time/volume scaling of a 4D causal diamond.

This is the first positive geometry response and also its correct boundary:
ordering fraction, interval abundance and midpoint scaling must be treated as
a joint target.  The state, contrast, running law and all-causet provenance
realization remain conditional.  See
`typed_endpoint_geometry_scaling_classification_theorem.md` and the four
`support_typed_endpoint_*_gate` certificates.

## 7. Probabilities and records

A local instrument `{K_r}` gives

```text
Pr(r|Omega)=Tr(K_r Omega K_r^dagger).
```

The archive instrument is CPTP and retains arbitrary spectator correlations.
Fine histories with different durable records are orthogonal and have a
normalized classical probability measure.

On completed certified regions the durable state contains the positive segment

```text
K_tau=(1-tau)diag(pi)+tau|Omega_pi><Omega_pi|.
```

The later cross-context theorem fixes the comparison phase to zero, and the
resolved-newborn construction lifts it to a covariant raw coisometry.  For the
four marked sectors, the complete cap instrument

```text
E_yes=Q^*Q,
E_no=I-Q^*Q
```

gives strongly positive kernels whose unread sum is exactly the classical CSG
diagonal.  After coarse-graining the marked sectors to two nonisomorphic
three-birth shapes, the selected cross entry is `3 tau/16`.  Thus normalized
interference between distinct **internal** causal geometries ending at one
physical boundary is derived on this finite tower.  Retaining every fine
geometry record still removes it, and no comparison between inequivalent
final boundary conditions is implied.

## 8. Universal and state-dependent predictions

The stable classification is:

### Derived within the stated scope

- public records remain in the incidence image;
- disjoint decorated transactions refoliate exactly;
- archives and cycle memories are never deleted by retirement;
- regional fusion survival has the coboundary form;
- a positive retirement floor prevents active-front gelation;
- the finite Weyl/associator comparison package closes;
- the phase-zero raw comparison produces a normalized completed-boundary
  off-diagonal `3 tau/16` between nonisomorphic internal causets;
- the generic law/state equality face is nonabsorbing on all tested finite
  widths and newborn-correlation controls;
- parallel-top projective states have a de Finetti classification;
- no certified kinematic or transfer principle selects `x/q`.

### Determined only after `Omega` and compatible law inputs are supplied

- `p0`, `x/q`, and decorated retirement contrast;
- correlations between multiple cycles;
- history interference visibility `tau`;
- payload orbit frequencies `mu`;
- orientation-sector weights;
- long-run state-sensitive statistics of the bounded active frontier.

### Conditional benchmarks or bridge theories

- maximum record entropy/counting metric gives `p0=1/3` and `x/q=1`;
- faithful winding gives the unoriented `k=+/-1` theory;
- transitive percolation gives the displayed one-parameter CSG law;
- fresh branch independence gives the diamond convolution attractor.
- the declared biased D41 endpoint state and strong symmetric contrast give a
  held-out large-`N` interval-abundance repair, but fail midpoint scaling.

### Not predicted

- one all-causet state jointly realizing all certified marginals;
- an intrinsic endpoint-pair selector or coherent measure over boundary-span
  comparison sectors;
- a comparison of unrelated final boundaries without a specified common
  future;
- a unique CSG coupling or survival scale;
- a joint multiscale manifoldlike trajectory, intrinsic metric, Lorentzian
  continuum, or Einstein dynamics.

The machine-readable dependency and falsifier ledger is generated by
`support_law_state_toy_model_synthesis_gate.py`.

## 9. Relation to the S&S obstruction

The construction escapes the fixed-space assumptions behind the S&S no-go
because:

- boundary Hilbert spaces grow with the causal boundary;
- legal maps are rectangular instruments/coisometries;
- conserved archives create nontrivial fibres and superselection data;
- alternative append orders are related by explicit higher comparison maps;
- evaluation depends on a boundary state rather than a fixed endomorphism
  trace.

This proves that decorated growth can consistently evade that obstruction.  It
does not prove that the resulting theory is quantum gravity.

## 10. Next decisive construction

The previous proposed gate has passed in its physically meaningful form:
nonisomorphic internal geometries interfere when they end at one completed
physical boundary, while every complementary record branch restores the
classical unread law.  Asking for interference between inequivalent terminal
universes without specifying a common future proposition is not a stronger
observable; it is an undefined comparison.

The remaining extension problem is therefore functorial rather than another
two-by-two interference test:

> Extend `Q_raw` and the completed-region instruments from the certified
> support tower to an all-causet family, with consistent restrictions,
> overlapping-region contextuality, durable state transport, and spectator
> locality.

The sharp overlapping caps are incompatible, while compatible unsharp joint
reads exist without a selected resolution.  The complete 216-state decorated
union carrier removes the carrier loophole: its incidence and associator
actions commute exactly with the cap folds, so decoration selects neither
measurement order nor unsharpness `eta`.

The first genuine cyclic overlap has now passed constructively.  Three caps
on the `720 x 216` carrier admit an `S3`-covariant branch-resolved global
instrument at effective strength `eta=0.565069...`; every smaller-region
instrument is a literal coarse-graining. But locally legal laws cannot be
chosen independently without limit. The exact canonical-law threshold is the
degree-eight algebraic number `eta_c=0.819630042192...`, strictly below the
pairwise maximum `eta=0.847604...` by `0.027974193801`. Thus pairwise
compatibility does not imply cyclic compatibility, and retaining a shared
scheduler/context record is sufficient but not uniquely selected.

The first higher-descent square is now also classified. On the eleven-event
carrier with four omit-one regions, the maximal `(A,B,C)` and `(A,B,D)` triple
POVMs agree on their literal shared `AB` effects but have no common four-cap
parent. A balanced PSD witness in the `AB=++` branch has objective
`-0.000323257`. Their standalone Lüders `AB` channels differ by `0.283537`.
A durable pair scheduler repairs global descent at effective
`eta=0.433771745`, but replaces the maximal triple laws with weaker coherent
restrictions.

The optimal symmetric repair is now tightly classified. Requiring one
`S4`-covariant parent to reproduce all six canonical pair laws, while
optimizing the complete six-dimensional higher-correlation commutant, gives

\[
 0.847015537132\leq\eta_4<0.847025537132.
\]

A strictly positive lower construction and a balanced PSD dual at the upper
point certify the bracket. On this seven-position carrier the finite sequence
is therefore `eta2=0.867543491135 > eta3=0.847041446561 > eta4`. The
three-to-four loss is only `1.59e-5` to `2.59e-5`; the scheduler's much lower
value was a construction cost, not the optimal contextuality cost.

The five-cap same-carrier control strengthens that conclusion. On one
eight-position carrier, with every lower context recomputed inside the same
five-ray geometry, the complete `S5` commutant gives

\[
 \eta_2=0.882923885360\ldots>
 \eta_3>\eta_4>\eta_5,
\]

with certified intervals

```text
eta3 in [0.867248360, 0.867248510)
eta4 in [0.867230020, 0.867230080)
eta5 in [0.867229720, 0.867229840).
```

The triple-to-quadruple loss is about `1.84e-5`, while the
quadruple-to-quintuple loss is only `1.8e-7` to `3.6e-7`. This is evidence for
rapid saturation at nonzero resolution, not a proof of a positive all-depth
limit.

The attempted all-`n` continuation then found the missing consistency
condition. At `n=10`, the complete Hamming-orbit parent family has positive
solutions at `eta=0.5` and `eta=0.9`, while a strictly PSD balanced dual
excludes `eta=0.8` with objective `-0.0162585`. Thus the pointwise canonical
pair laws are re-entrant: `eta` is not one monotone resolution coordinate.
Independent blurring of the `0.9` parent to single strength `0.8` differs from
the canonical `0.8` pair law by an exact two-ray-span term. The all-depth law
must therefore be chosen at high resolution first and its lower resolutions
defined by stochastic postprocessing; independent re-maximization at each
`eta` is not a coherent scale family.

That constructive replacement now passes on the complete ten-cap parent.
Independent binary postprocessing produces positive `eta=0.8` and `0.6`
parents, composes as an exact stochastic semigroup to `1.11e-16`, and commutes
with retained-context restriction to `3.33e-16`. Thus fixed-carrier
projectivity is solved. Between the native `n+1` and `n` carriers, the minimal
`S_n`-equivariant unital CP comparison maps retained rays with exact scale
`alpha_n^2=1-1/(n+3)^2`. An asymmetric bit channel repairs all singles, but
the pair square remains nonzero at every finite size tested. Its Frobenius
defect decreases monotonically through `n=220`, with tail fit `n^-1.942484`.
This is numerical evidence for inverse-square asymptotic descent, not an exact
finite functor or an analytic limit theorem.

The next gate upgraded both qualifications. The independent defect has the
exact invariant decomposition

\[
 \Delta C_n=d_+(n)P_+ + d_-(n)P_-,\qquad d_{\perp}(n)=0,
\]

with symbolic limits

\[
 n^2d_+(n)\to {e^2(2E-1)\over E},\qquad
 n^2d_-(n)\to -{3e^2\over E}.
\]

Thus inverse-square decay is an analytic theorem for the stated minimal
independent comparison. More importantly, it is repairable at the certified
`10 -> 9` transition. A strictly positive, permutation-covariant correlated
count kernel cancels the pair defect while preserving every single. Its full
conditional moment hierarchy through order nine makes every retained marginal
spectator-independent below `7.9e-15`; the corrected quantum parent remains
strictly positive. A control kernel with the same singles, pairs, positivity,
and covariance but without hierarchy constraints fails triple spectator
locality by `0.0305`, confirming that the projective condition is substantive.

The open issue has consequently narrowed again: prove a controlled asymptotic
native-carrier functor by choosing such correlated corrections compatibly at
every depth and proving the `10 -> 9 -> 8` composition square, then intertwine
it with enlargement of the full causet overlap complex. It is no longer open
whether one finite changing-carrier step can be positive, covariant, and
spectator-local.

The first composition square now passes. The inherited `9 -> 8` kernel has
strict count-cell floor `0.00305264`, Frechet slack `0.114418`, and spectator
residual below `2.45e-15`. The two-step `10 -> 9 -> 8` output agrees with its
direct composite to `2.05e-16`. More importantly, deleting the two discarded
caps in the opposite order gives the same complete eight-cap parent to
`4.51e-17`. The common output is strictly positive, covariant, and has
positive complete marginals on all 255 nonempty contexts. Thus the observer
law contained a genuine finite changing-carrier functor segment. At this
stage, a uniform recursive section for all `n` and a principle selecting its
sharpness schedule and higher conditional moments remained open.

The segment now extends once more to seven caps: the `8 -> 7` count-cell floor
is `0.00458657`, the seven-cap parent has minimum effect eigenvalue
`0.00202114`, and the direct three-step and alternate deletion paths agree
below `1.9e-16`.

But the all-depth schedule question has a sharp negative answer under the old
native-reference condition. If every target carrier is re-anchored to an
independently canonical native pair law, the elementary conditional bound
`z_pp<=1` forces

\[
 r_n\leq1-{k_{\rm crit}\over n}+o(n^{-1}),\qquad
 k_{\rm crit}={(1+s)(h+s)\over2h}>0.
\]

Hence the resolution product vanishes. This `1/n` loss is already pairwise;
the full moment LP reaches arbitrarily close to its ceiling.

The escape is to remove native re-anchoring, which is an extra cross-scale
stationarity condition rather than a consequence of descent. If every lower
law is its higher law's actual image, independent binary channels with

\[
 r_n=1-{2\over(n+3)^2}
\]

are positive, local, covariant, and composable for every single strength in
`[0,1]`. Their infinite resolution factor is `0.6930217034`. This solves the
classical descent layer conditionally.

The formerly missing positive parent tower now has a closed solution on the
symmetric equiangular carrier family. If `P_i^(n)` are its cap rays, then for
any fixed `0<lambda<=1`

\[
 F_i^{(n)}=\lambda {n+2\over n+3}P_i^{(n)},\qquad
 F_0^{(n)}=I-\sum_iF_i^{(n)}
\]

is a positive covariant POVM for every `n>=3`. Its null spectrum is exactly
`1-lambda` on the standard sector and `1-3lambda/(n+3)` on the trivial sector.
Under the native coisometry every retained outcome descends exactly, while a
deleted outcome merges into `F_0`; multi-deletion order is therefore
projective by construction.

Binary cap observables are classical context reads of this durable frame
record. Their resolution is

\[
 \eta_n={t_n\over2-t_n},\qquad
 t_n=\lambda {n+2\over n+3},\qquad
 \eta_\infty={\lambda\over2-\lambda}>0.
\]

At `lambda=1`, the infinite adjacent-resolution product is exactly `5/7`.
Thus an all-depth positive effect/record tower exists; the earlier zero-limit
theorem applies only to re-anchoring each scale to a separately canonical
binary pair law. The remaining O2 problem is narrower: construct compatible
CP state-update instruments and extend this special carrier tower to
arbitrary causets. The choice of the frame law and `lambda` remains bridge
data, not a prediction of bare CST.

The first CP-instrument lift gate then separates effect descent from dynamical
naturality. All retained rank-one cap operations possess a common all-deletion
measure/prepare lift on the `4 -> 3` square, but the square-root/Lüders choice
does not. At the maximal `lambda=1` boundary the null effect is also rank one,
so every possible branch operation is classified by a post-measurement state.
The complete 116-variable all-deletion system has full rank and irreducible
residual `0.0596252`, although one distinguished deletion closes below
`5.8e-15`. The obstruction is therefore specifically the simultaneous
deleted-cap/null merge, not CP existence or the retained branches.

For `lambda<1`, a three-parameter full Choi scan found no positive null channel
down to `lambda=0.001`, but this lacks a dual certificate and remains numerical
evidence. The derived conclusion is narrower and architecturally useful: the
maximal observer cannot be a strict same-carrier natural instrument. Its
dynamical lift must either retain deletion provenance in the archive/history
carrier and use higher interchangers, or abandon refoliation covariance by
selecting a preferred deletion.

The provenance-retaining construction takes the first option and closes it.
For a path `p:m->n`, the coherent frame dilation `W_m C_p^*` retains the
original high outcome and the entire high carrier in the quantum archive;
only its public record is coarse-grained. Every public block has Gram operator
exactly `F_k^(n)`, so polar/Stinespring uniqueness supplies an isometric
interchanger to the canonical target dilation. Both `5 -> 3` orders and all
six `6 -> 3` deletion orders obey the interchanger cocycle on the physical
Stinespring image below `3.8e-15`.

Thus CP existence and refoliation coherence are now derived for every finite
path on the equiangular archive tower. This is an existence theorem, not a
new selector: square-root dilation and complement unitaries are gauge choices,
and `lambda` remains free. O2 has narrowed to integrating this archive lift
with the complete decorated-causet growth 2-functor and extending it beyond
the symmetric carrier family.

The subsequent mixed-coherence gate prevents that last phrase from being
overread. The archive lift and the Weyl/associator package commute exactly on
their present tensor factors, but that is external-product coherence, not an
interaction. Full `S_n` naturality gives a two-dimensional carrier commutant;
requiring preservation of every individual frame effect reduces it to
scalars, and the cap-outcome centralizer is trivial. Therefore no nontrivial
Weyl action on the frame observer is already supplied by the current axioms.

An oriented three-cap frame does admit a `Z3` rotation, but a single oriented
sector fails reflection covariance. The named bridge has now been tested on
the reflection-conjugate orientation doublet:

```text
M(a)=diag(omega^a C^a,omega^-a C^-a).
```

It succeeds nontrivially. Reflection and cap-effect covariance close below
`1.0e-15`; the bridge/cap commutator has norm `0.734847`; and an
orientation-averaged effect still changes by `0.728115`. Both ordinary Weyl
hexagons close below `7.1e-16`.

But the bridge does not survive the existing type-III support associator.
Both mixed quasi-monoidal hexagons have the exact order-one residual
`sqrt(3)` over all `27^3` label triples. The two orientation sectors carry
alternating-tricharacter exponents `1` and `2`, so reflection doubling
conjugates rather than cancels the obstruction. This rules out the simplest
commuting cyclic braided integration, not all interacting completions.

The module-action gate supplies the append-like completion on the certified
support family. With `G=Z3^3`, choose the three-state orbit
`X=G/ker(g_F)`. Its stabilizer sees the type-III cocycle as pointwise trivial,
and the explicit module associator

```text
mu_j(q;g,h)=-q(g1 h2-g2 h1)+j beta(g,h) mod 3
```

closes all 118,098 orientation/module/history pentagons exactly. Action,
antiunitary reflection, module-reflection, and cap covariance pass below
`1.4e-15`; the cap commutator remains `0.734847`; and the previous oriented
bridge is recovered below `6.5e-16`. Setting the module associator to identity
restores the `sqrt(3)` defect, so this is a genuine interacting completion,
not the old external product.

The price is one orthogonal `Z3` module/provenance register retained in the
durable archive. The same-carrier commutant theorem says it cannot be hidden on
the frame carrier while preserving every cap effect. All thirteen rank-three
quotients are cohomologically admissible and five have pointwise-trivial
restriction, so the chosen full-charge quotient is simple and bridge-compatible
but not uniquely selected.

The null-complete instrument gate extends this structure through the actual
frame measurement. Public effects are `I_X tensor F_k`; the public read forgets
`X`, while the archive retains all three module labels even for outcome zero.
Across every retained triple and all 432 deletion paths from four through six
caps, isometry, effect, history-action, module-associator, public-record, and
deletion covariance pass below `5.6e-15`. A path deleting `r` caps leaves
exactly `3(1+r)` orthogonal hidden sectors inside public null.

Provenance is necessary, not optional bookkeeping. One arbitrary linear
four-cap action cannot descend to all four oriented triples, even after each
target independently chooses its orientation and cube-root phase and even
when the action may mix the joint module/carrier space. The optimal relative
residual is `0.594088526`. Thus the model is pseudonatural on retained context
blocks, not strict on a compressed carrier.

The overlapping-context gate resolves the symmetric all-`n` gluing problem,
but as higher descent rather than strict descent. In the complete `n=4,5,6`
context complexes, 84 of 154 triangle cells have nonidentity forced holonomy.
Every such holonomy nevertheless fixes the literal common public effects and
null branch below `8.9e-16`, while the triangle interchangers satisfy the
nonabelian Cech tetrahedron identity below `1.0e-15`. The universal chart maps
form the exact `S3` representation, and edge, triangle, and four-context cells
use at most four, five, and six cap labels. Those finite union bounds promote
the local coherence result to every finite symmetric cap tower; this is not an
extrapolation from three census sizes.

There is now a concrete intrinsic candidate on arbitrary finite causets. Let
the future boundary be the maximal antichain and take the intersection nerve
of its causal shadows. This uses only the partial order, is relabeling
covariant, and makes the universal module pseudofunctor restrict exactly to
every extracted triple-context subcomplex. The maximum tested residual is
`1.515e-15`.

The filling controls state the price precisely. Two nonisomorphic six-event
fillings with the same bare four-cap boundary have four versus two triple
contexts, so bare-boundary filling independence is false. A different pair of
nonisomorphic six-event fillings has the same complete shadow nerve and
identical module descent fingerprints. Thus

```text
P -> Q_shadow(P) -> module pseudofunctor
```

is exact, but choosing `Q_shadow` as the physical boundary quotient is a
conditional bridge rather than a CST theorem.

The decorated fixed-nerve gate shows that this plain quotient is still too
coarse. Two nonisomorphic seven-event fillings have the same complete
`Q_shadow`, ten Hasse edges, boundary-incidence fiber size `729`, and
`H1(F3)=F3^4`. A boundary-invisible automorphism acts trivially on the nerve
but reduces the fixed cycle dimension from four to one in the second filling.
The complete `128 x 16` natural intertwiner system has nullity one, maximum
rank one, and zero invertible comparisons. Hence the plain nerve cannot be
both filling-independent and faithful to the immutable cycle archive.

The minimal replacement is a stacky boundary object retaining the isotropy
groupoid and its incidence/cycle representation:

```text
Q_stack(P) = (Q_shadow(P), boundary-invisible isotropy action).
```

On the matched pair this stack is now explicit. The two transformation
groupoids have invariant Hilbert dimensions `81` and `42` and crossed-product
center dimensions `81` and `45`, so they are not Morita equivalent. Yet the
all-lifts equations select a unique projective rank-one common quotient
`F3^4 -> F3`. Its 27-label fibers lift coisometrically to one common qutrit,
with exact translation and boundary covariance.

What remains is precisely a state: every comparison

```text
[sqrt(w) Q_433, exp(-i phi) sqrt(1-w) Q_442],  0<=w<=1,
```

is positive, complete, and covariant. For two fillings `phi` is branch gauge;
the positive weight `w` is not selected. O2 is now global extension of this
stacky functor and selection of its evaluation/context state. The result is a
coherent Cech-2/pseudofunctor structure, not a strict sheaf on one compressed
carrier.

The first three-filling extension passes a weaker and more informative global
descent condition. A third pairwise-nonisomorphic seven-event filling keeps
the same complete shadow nerve, ten edges, and four-dimensional cycle space.
The two unique rank-one legs through the `4-4-2` filling select the same
projective coordinate. The direct `4-3-3` leg has intertwiner nullity four and
maximum rank two, but nine projective maps induce the selected quotient. Thus
the common qutrit glues even though pairwise comparison maps are not all
unique.

On this triangle the gauge-invariant phase is
`Theta=theta_AB+theta_BC+theta_CA`. Pairwise positive comparisons permit any
`Theta`, but one global filling-evaluation state forces `Theta=0`; the
`2pi/3` control has obstruction residual `sqrt(3)`. Nonzero filling holonomy
would therefore be additional Cech-2/evaluation data. The laws currently
derive flat descent, while the positive filling weights remain cosmological
state data and extension to an arbitrary filling groupoid remains open.

The fixed-support object census is in fact complete. An analytical
degree/coverage argument and independent enumeration find 16 raw support
multisets and exactly three relabeling classes of sizes `4,6,6`, precisely the
three triangle fillings. All six ordered pairs admit quotient-compatible
maps; all 74 compatible two-step paths and 108 loops agree on the common
qutrit.

Most lift choices are incoherent. Only `9/40` and `27/40` natural maps on the
two directed `4-3-3` legs preserve the anchored quotient, and only `56/74`
arbitrary path composites equal a direct normalized lift. But after the four
unique directed edges are fixed, exactly one of the `9*27=243` global direct-
lift sections closes all six distinct-object triangles. Cross-context
coherence therefore uniquely selects the comparison law at this finite
support. Larger support classes, noninvertible endomorphism completion, and
the unselected two-simplex of evaluation weights remain open.

The split-idempotent completion is obstructed over the bare conservation
field. The selected maps factor algebraically as `L_ij=s_j q_i`, but an
equivariant `F3` section exists only for the fillings with automorphism orders
four and eight. The duplicate filling has group order twelve, divisible by
characteristic three, and exhaustive search of all 81 section vectors finds
zero equivariant splittings. Hence there is no natural common retract in the
bare modular archive category.

On the complex 81-label Hilbert carriers, the existing orthonormal counting
structure supplies `Q_i^dagger`. The resulting rank-three projectors and
cross-filling partial isometries satisfy every triangle, relative-inverse,
Karoubi-sandwich, and automorphism covariance identity below `1.4e-17`. The
common physical qutrit retract is therefore a Hilbert-linearized result. The
counting metric, its stability on larger fillings, and the evaluation-weight
two-simplex remain explicit bridge/state data.

The field-characteristic scan gives a nontrivial decoration selector on this
support. Reconstructing every representation over `F2,F3,F5,F7` shows that
`F2` destroys unique rank-one anchoring; `F5/F7` preserve one coherent
shared-boundary section but its duplicate-filling coordinate is not a
full-isotropy character; only `F3` creates the global one-dimensional quotient.
Characteristic three also makes that quotient nonsplit, after which complex
Hilbert linearization restores the natural retract. Thus the same resonance
both selects `Z3` and makes the Hilbert bridge necessary in the finite model.
Larger supports, composite rings, and derivation of the complex metric remain
open.

The isotropy-matched scan shows that the qutrit is not isolated, and the exact
augmentation-module reduction now determines the family law. For generalized
supports with `m+1` caps, overlap selects comparison rank `m-2`. In odd
characteristic away from `p|(m-1)`, the kernel descends under full `S_m`
exactly when `p|m`; the quotient is then nonsplit. Thus the original
`m=3,F3` qutrit and `m=5,F5` 125-state retract are joined by the decisive
even/composite control `m=6,F3`, whose quotient dimension is four and whose
complex retract dimension is `3^4=81`. The selector is modular divisibility,
not literal `p=m` or odd support size.

This is an exact representation theorem for the declared support family, not
a derivation of that family from bare CST. Characteristic two, the singular
`p|(m-1)` locus, other support types, and derivation of the complex counting
metric remain open.

The quotient family is not autonomous under append. Canonical raw-archive
zero-extension is strictly associative, but the constant line discarded in
`W3=A3/<1>` becomes a nonzero relative class in `W6`; therefore no
deterministic `W3 -> W6` map commutes with archive growth. Uniform completion
over new labels repairs representative independence but not composition:
sequential `3 -> 6 -> 9` and direct `3 -> 9` have overlap squared exactly
`1/3`, differing by one `F3` bridge/provenance register. Accordingly `W_m` is
a contextual completed-interface read, not sufficient Markov state. The
durable archive must remain the compositional source of truth.

Within this comparison channel the minimal future-sufficient state is
`E_m=A_m`, the symmetric-sum quotient of the larger duplicate archive. Every
delayed `W_M` read after zero-extension is injective on `E_m`, so no smaller
compression can suffice: `|E_m|=3|W_m|`, exactly one additional provenance
trit. Its append maps and counting-Hilbert isometries compose strictly. The
trit is nonsplit—causal isotropy acts on `(public,provenance)` by an exact
skew-product cocycle with nonzero stabilizer holonomy—so it cannot be removed
as an independent spectator. This is minimality for the declared comparison
family, not permission to discard the full edge archive.

The comparison state has a branch-complete one-event realization on the
`m=3 -> 4 -> 5 -> 6` chain. Every step is a legal maximal birth adding three
Hasse edges and one `E_m` trit. At the resonant first step an independent
newborn tensor factor is impossible—the required `S3` fixed-point character
is `(3,3,1)`—so the tower is pseudonatural. Anchor charts give bijective
Hilbert steps with skew isotropy, and chart interchangers obey a strict
cocycle. All six spacelike birth orders give the same `E6` state for all 243
branch inputs; reverse deletion and spectators are exact. `E4/E5` therefore
carry provenance between public `W3/W6` interfaces. The coherent chart policy
and growth amplitudes remain unselected bridge data.

The newborn-amplitude classification makes that freedom precise. Exact
old-state recovery and strict standard `S3` covariance for a preparation from
`E3` alone allow only the zero provenance branch. Nontrivial birth must use a
joint state on the skew-product input already carried by the pseudonatural
tower. If fresh product branch preparation is separately assumed, all six
birth orders force the stage amplitudes onto one common projective ray
`[alpha] in CP2`, but do not select the ray. Freshness is not a consequence of
register-aware Bell locality: births with a common precursor may carry any
symmetric correlated amplitude in `Sym^3(C^3)`, dimension ten, while leaving
disjoint spectators untouched. Charge conjugation reduces probabilities only
to `(r,(1-r)/2,(1-r)/2)`; Haar `r=1/3` is still a conditional entropy/counting
choice. The remaining amplitude is therefore cosmological state data, not a
derived decoration-growth coupling.

There is nevertheless a canonical-looking bridge between the old state arm
and this amplitude freedom. The conserved holonomy row `X=F3^2` and
`E3=A3` are not equivariantly identical label modules: no linear label
bijection exists. Instead they possess an essentially unique invariant
perfect pairing. Its 18 matrix presentations reduce modulo constant-functional
gauge to two nonzero scalar choices, exchanged by charge conjugation, and its
counting-Hilbert Fourier transform is unitary and equivariant.

Consequently, if the cosmological state is diagonal in the conserved-holonomy
basis and this Fourier evaluation extends to the `E4` dual, provenance and
newborn Born probabilities are forced to Haar. The state parameter does not
disappear: different holonomy laws become different provenance coherences and
purities. A delta dual state and the uniform dual state have the same uniform
provenance diagonal but purities `1` and `1/9`; the same one-cycle marginal
also permits iid and common-latent extensions differing by `5/8` in a
two-cycle equality read. Thus one global `Omega` can contain both data, but
its coherent all-causet Fourier extension and relative phases remain open.

The dual bridge extends naturally across every certified one-event step. For
`E_m=A_m`, character evaluation forces
`E_m^*=F3^m/<(1,...,1)>`; the dual of an anchor append is not chosen but is
the pullback `([y_old],y_new-y_anchor)`. Through `m=6`, every anchor has exact
pairing factorization, unitary Fourier naturality, contragredient skew
symmetry, and cocycle-coherent chart interchangers. All six birth orders give
the same `E3^* x (F3^*)^3` endpoint, with exact pairing factorization on all
`243 x 243` endpoint labels.

This supplies a finite state-restriction theorem. For an arbitrary correlated
dual-diagonal distribution, dual marginalization is exactly the primal
partial trace. Every newborn provenance measurement is Haar, while its
reduced density matrix stores the dual marginal as coherence and eigenvalues.
Three orthogonal pure Fourier rays and the maximally mixed qutrit therefore
share the same Born probabilities. Haar is selected only at the probability
level and only conditional on dual diagonality plus counting-Hilbert
evaluation; a global coherent `Omega` is still open.

Durable memory does not remove that final condition. Conservation and
immutable identity transport preserve character coherences, while a coherent
orthogonal record copy `|g> -> |g>|g>` preserves global purity and can be
uncomputed. Diagonality appears only after tracing, publishing, or phase
twirling the record. Moreover, the clock and shift generate full `M3` with
scalar center, so imposing a record-sector superselection would remove the
very Fourier comparison read used above and is an additional algebra choice.

Accordingly, identical holonomy record probabilities can yield delta or Haar
provenance probabilities before a read. The exact operational prediction is
narrower and cleaner: actually read/dephase the holonomy record and then make
the conjugate provenance read; its outcomes are Haar. The unmeasured universe
still requires a coherent cosmological state rather than an automatically
diagonal one.

The completed-region cap does not automatically supply that read. The earlier
boundary functional was proved pointwise in `h` and assembled with a classical
record prior, leaving coherent `h,h'` blocks unspecified. For all 60 certified
cap effects, all nine `F3^2` records, and all 48 `GL(2,3)` charts, the same
pointwise blocks admit both a positive coherent Gram completion and a positive
dephased direct-sum completion. They have the same cap POVM. Equivalently, the
cap Lüders instrument acts as `sqrt(E_a) tensor I_h` and leaves archive
coherence intact; appending the projectors `|h><h|` is a separate publication
instrument. That publication map gives exact dephasing and exact Haar Fourier
statistics. Thus the remaining input is not dual diagonality of the universe,
but the intrinsic rule saying when a completed boundary makes a durable record
public.

The pre-existing internal-observer public record `H in F3^2` is the minimal
candidate for that publication. Its actual `S3` module is equivalent to the
regional holonomy module: among all 81 linear maps there are only the zero map
and two invertible intertwiners `B,-B`, with
`B=[[1,1],[0,1]]`. They preserve addition and transport the Fourier pairing
exactly, so nonzero identification is unique up to charge conjugation.

But this does not yet identify the physical variables. A locked uniform law
`h=B H` and an independent uniform law are both `S3` invariant, stable under
additive block composition, and have identical uniform marginals. Their mutual
informations are `log2(9)` and zero. This leaves a discrete identification
question, but the dynamical gate rules out its strict eventwise realization.
On every tree prefix of the five-event theta, `h=0`, whereas the existing
public Weyl leaf has all nine outcomes in support and nonzero-increment
probability `0.7123258661`; an invertible `h=B H` lock would force `H=0`.

A different minimal construction does pass. At the intrinsic top birth where
the theta's two cycles first close, the controlled copy
`|h>|0> -> |h>|H=h>` is isometric, exactly refoliation covariant, compatible
with disjoint readers, and neutral to a connected boundary-neutral spectator.
Tracing an actual reader dephases the published holonomy and gives exact Haar
conjugate statistics. This is a new delayed closure-copy law, not the old
full-support Weyl leaf instrument.

The first overlap fixes the record geometry. In `K(2,4)`, two local theta
records `(a,b)` and `(b,c)` glue into the 27-value fiber product `(a,b,c)`;
one fixed nine-value `H` represents only 3 of those 27 sectors. A global
publication law must therefore maintain a growing, closure-indexed public
holonomy ledger.

The general graph theorem now classifies that ledger. If a birth adds `d`
Hasse edges meeting `s` parent components, its rank jump is `r=d-s`.
Restriction `H^1(child)->H^1(parent)` is surjective with `3^r`-element
fibers, so exactly `r` trits of new capacity are needed. Those trits form an
affine torsor, not a canonically named tensor factor; the refoliation-safe
record is the full abstract `H^1` class with its restriction maps.

Ordinary local `H^1` is not a cosheaf on arbitrary covers. Disconnected
overlaps contribute a Mayer--Vietoris seam space of dimension
`c(U intersection V)-c(U)-c(V)+c(G)`. The `K(2,4)` overlap has zero seam, so
its 27-value fiber product remains exact; a four-cycle split into two paths
has one missing seam trit. Globalization therefore uses full `H^1` or an
equivalent derived Cech/chain ledger containing the seam data. This form and
minimum capacity are derived; the closure-copy publication dynamics remain
conditional.

Conditional on a sharp faithful public record existing, its mechanism is now
classified. Nondemolition gives `V|h>=|h>|phi_h>` and perfect pointer
distinguishability forces the pointer states to be orthogonal. Tracing the
pointer therefore uniquely gives `H^1`-basis dephasing. At minimum memory the
pure dilation is controlled copy up to pointer coordinates and sector phases;
strict affine record covariance removes nonconstant phases. Given the old
public record, a rank-`r` extension needs exactly `r` fresh pointer trits.

This does not select the trigger. Probability-level Bell locality permits an
outcome-dependent spectator unitary with the same local effects, so local
implementation uniqueness requires channel-level spectator locality. The
identity/no-record channel is natural, nondemolition, and channel-local while
preserving all coherence. Hence the sharp-publication channel is forced **if a
public fact exists**, but current CST dynamics still do not force that fact to
exist.

The first direct trigger test now checks the existing dynamics rather than
another axiom. On the six-event common future with genuine Wilson memory, all
four positive bare-CSG families and the existing public-Weyl leaf produce new
fragment states independent of `h`. One or two disjoint future fragments have
zero trace distance and zero Holevo information about the nine holonomies,
and the source retains off-diagonal `1/9` exactly.

Descendants whose causal past contains the original cycle can query `h`, but
their alleged fragments overlap on that same source and are not redundant
copies. The free Wilson cap response produces `0.0531631` nats in one binary
record and can asymptotically distinguish only zero from nonzero, with ceiling
`0.3488321 < ln 9`; its coupling is not selected and repeated iid caps are not
a certified nested dynamics. Existing append dynamics therefore realize the
coherent/no-publication regime. The sharp closure-copy trigger remains an
additional law or cosmological state/boundary condition.

The finite negative is now promoted to an all-depth theorem. The complete
bare append/archive map acts as `I_h tensor Phi`, and this class is closed
under finite composition, adaptive public histories, mixtures, and disjoint
refoliations. From a cut with no `h` record outside the source, every newly
created disjoint fragment therefore has zero information about `h`, and the
reduced `h` state cannot dephase. Prior correlations may be transported and a
region may share the original source, but neither is new record genesis.

The condition is deliberately stronger than equality of visible CSG
probabilities. A controlled hidden qutrit phase leaves one coarse geometry
outcome certain for every `h` while depositing `ln 3` nats in its environment
and fully dephasing the source. Hence full channel factorization, including
hidden archives and phases, is load-bearing. The current bare CSG/public-leaf
construction satisfies it, so no deeper scan of the unchanged dynamics can
find publication. The remaining alternatives are an explicitly `h`-dependent
law, an `h`-correlated cosmological boundary state, or shared source access;
only the first is dynamical creation of a new public fact.

The fresh-cycle intervention theorem now separates two meanings of option 2.
At the final theta birth, cycle rank jumps from zero to two, creating a new
nine-valued `F3^2` holonomy after the cut. If the cosmological state is a
causally prepared state on the cut algebra, complete `h'`-blind archive reset
followed by any `h'`-blind read leaves zero information, while closure-copy
produces `ln 9` and dephases the source. Fresh closure therefore distinguishes
ongoing publication from transport of a primordial record available at the
cut.

A whole-history projective `Omega` is not restricted that way. Exact
independent-pair and common-latent towers can correlate every future `(h',R)`
pair, remain projectively consistent and affine-`F3^2` covariant, and reproduce
the passive closure-copy distribution at every depth. They do not, however,
supply a causal intervention rule. Surgical `do(R=0)` leaves `h'` uniform,
whereas conditioning the global state on `R=0` forces `h'=0`, an exact
holonomy-marginal TV difference `8/9`. The residual foundation choice is thus
causal process-state semantics versus final-boundary reconditioning. Calling
both simply “the initial state” would conceal a physical distinction.

The causal-comb realization gate adds a crucial correction: although a global
`Omega` does not itself specify an intervention rule, its diagonal publication
tower **does admit** a causal hidden-memory implementation. A uniform
cosmological `lambda in F3^2` can emit `h'=R=lambda`; conditional on `lambda`,
`I(h':R|lambda)=0`, and every visible pointer intervention sees exactly the
same process as a fresh joint-birth law. Visible resets therefore cannot
distinguish an inaccessible primordial common cause.

The equivalence has an exact scaling price. If `N` independent uniform
nine-valued holonomies are deterministic functions of `D` primordial states,
then `N ln 9 <= ln D`, hence `D>=9^N`. Fixed nine-state memory works at all
depths only with maximal cross-cycle dependence; in the displayed tower every
closure agrees, versus probability `1/9` for independent births. A coherent
nine-dimensional tape can reproduce one affine-covariant entangled joint
birth, but `N` independent coherent factors inherit dimension `9^N`.

Thus positive ongoing fact entropy requires either an unbounded cosmological
tape or a generative transition. The latter need not read a pre-existing
holonomy: because the boundary Hilbert space grows at closure, `h'` and its
pointer may co-emerge from one joint-birth isometry. This is outside the input
scope of `I_h tensor Phi`, not a violation of its no-publication theorem. The
law/state fork is now an allocation of generative capacity between boundary
memory and the closure law.

The all-rank joint-birth theorem removes the remaining concern that this
co-emergent mechanism was peculiar to the rank-two theta. For every
surjective restriction `f:H_child->H_parent`, the affine fiber `f^{-1}(x)` is
the intrinsic pointer, and any positive projective `Omega` disintegration
defines an isometric birth. Consecutive restrictions telescope and all 16,932
certified two-birth squares refoliate under the canonical final-class archive
interchanger. Uniform fiber amplitudes are admissible, with capacity `r` trits
and entropy `r ln 3`, but a non-Haar control composes equally well: coherence
does not select the cosmological state.

Overlap descent is lossless exactly when the Mayer--Vietoris seam is retained.
For seam dimension `s`, uniform conditional seam entropy is `s ln 3`; the
four-cycle disconnected-overlap witness gives `ln 3`, while the connected
`K(2,4)` control gives zero. This is an exact seam/edge-mode entropy, not yet a
topological-entanglement-entropy theorem. Thus the **instrument family** is
now global at all finite ranks conditional on `Omega`, flat phase data, and
seam retention; its trigger and amplitude state remain unselected.

The first TQFT entropy junction is now classified. One `F3` seam trit has
entropy `ln 3`, exactly the topological constant `gamma=ln D` of the candidate
pointed center `D(Z3)`, whose total quantum dimension is `D=3`. Hence
`S_seam=s gamma[D(Z3)]` is an exact conditional edge-mode dictionary.

It is not yet a TEE theorem. On `C4`, seam entropy, direct flat-gauge
edge-state entanglement, and `gamma[D(Z3)]` all equal `ln 3`; on the connected
`K(2,4)` overlap the seam vanishes while the raw edge entropy remains `ln 3`.
The exhaustive cover census finds 2,274 such mismatches among 12,769 covers,
with raw edge entropy equal to the seam plus a nonnegative cut excess on every
case. A two-dimensional thickening, physical vacuum, and area-law subtraction
must remove that excess before the residual can be called topological
entanglement entropy. Neither `D(Z3^2)` nor doubled Fibonacci has the one-trit
constant, so the match is group-specific and does not alone select a category.

The two-dimensional pointed-TV thickening now fixes the missing normalization.
For the trivial-sector `D(Zp)` vacuum on torus cellulations, subgroup-state
ranks compute every entropy exactly. The boundary-matched annular combination
cancels local boundary length but returns `2s ln p`, not `s ln p`: the annulus
has two entangling boundaries. An independent contractible-disk
Kitaev--Preskill combination gives `I3=-ln p`, hence `gamma_KP=ln p`.
Therefore

```text
S_seam = s gamma_KP = Q_annulus/2.
```

For the CST field this is `s ln 3`. The identity passes 120 configurations
across three primes, three sizes, two thicknesses, and four local edge
factorizations with zero residual. This closes the entropy normalization
inside the conditional `D(Z3)` bridge; it still does not derive that bridge or
a continuum limit from CST.

The pointed-double boundary correspondence is now explicit. For every
surjective holonomy restriction `f`, flux pushes forward, charge descends only
when it is a pullback through `f`, and the normalized map averages over the
flux fiber with amplitude `3^(-dim ker(f)/2)`. These coisometries compose
exactly; their adjoints are growth isometries; and they compress candidate
pointed `S` and the physical character-transport `T` to `1.6e-16`.

This forces a refinement of the seam ledger. A lossless quantum-double overlap
requires both the `s`-trit seam flux `K` and its `s`-trit Fourier-dual
provenance `K*`. Flux-only retention remains short by `s` trits. Thus the full
doubled seam carries `2s ln 3`, explaining the annular signal, while the public
seam side carries `s ln 3=s gamma_KP`. The construction is functorial and
unique once the pointed modular bridge is assumed, but bare CST still has not
selected that bridge or produced physical modular-`S` and ribbon cylinders.

The modular-`S` obstruction is now classified rather than merely left after a
failed search. On an unpolarized torus, the quarter-turn
`J=[[0,-1],[1,0]]` becomes exactly the candidate `D(Z3)` modular `S` after
Fourier transforming longitude holonomy into the dual charge/provenance
label. But the timelike-core boundary carries a canonical temporal class
`tau`, so every causal endomorphism preserves the meridian line `ker(tau)`.
Over `F3`, `J` has irreducible characteristic polynomial `x^2+1` and no
invariant line; neither does any conjugate. All 48 elements of `GL(2,3)` and
all four temporal lines confirm the theorem. The actual three oriented crown
frames exactly exhaust the allowed `tau`-preserving shears and none realizes
`S`. Thus modular `S` can only change/forget causal polarization, arise from
an as-yet-unbuilt noninvertible or coherently summed cobordism, or remain an
external Euclidean/TQFT bridge. It is not an invertible evolution in the
present causal boundary category.

The minimal polarization-forgetting construction nevertheless passes. In the
charge-Fourier basis the same boundary coisometry is simply normalized double
pushforward,

```text
Q_f|x,l> = 3^(-dim ker f)|f(x),f(l)>.
```

It therefore composes and intertwines every scalar `SL(2,3)` change of the two
torus cycles. All 1,464 mapping-class/restriction squares through rank two
pass. The four temporal lines carry a transitive `SL(2,3)` action, so their
unique positive invariant contraction is the uniform cap
`E=<u| tensor I`. This cap commutes with every `Q_f`; after contracting only
the line register, modular `S` remains nontrivial. Gauging the full
mapping-class action instead makes `S` trivial. Thus modular covariance can
emerge after causal-polarization forgetting, but the required contraction is
a noninvertible evaluation/coarse-graining choice, not yet a derived unitary
retirement law.

The coherent and operational branches are now integrated in one
outcome-complete completed-region instrument. The boundary carries the product
outcomes `{invariant,complement} x {geometry yes,geometry no}`. Across 60 cap
families, nine records, and nine line-state controls, every joint kernel is
strongly positive and the four outcomes normalize. Forgetting the line result
recovers sink traceout and the old geometry functional; forgetting everything
recovers the classical decorated-CSG diagonal. Retaining the invariant outcome
on the uniform line state reproduces the coherent cap exactly. The complement
is retained as a nonzero fine-history null kernel even when its total
probability vanishes, so the construction does not hide postselection.
`SL(2,3)`, all 244 `Q_f` squares, DGC, cap covariance, spectators, bulk CSG,
and retirement marginals remain unchanged. The completed boundary can
therefore host coherent modular evaluation consistently, but neither the
invariant outcome nor uniform-line cosmological state is selected.

The retirement/sink realization now separates operational and coherent
forgetting. Assigning the four-valued temporal-line context to a retireable
handle gives the reversible global map

```text
|L,z> -> |z>_accessible |L>_sink.
```

The sink has the minimal dimension four and recovers the exact polarized
state. Restricting the active read gives `Tr_line`, a deterministic CPTP
channel that remains `SL(2,3)` covariant, commutes with all 244 line-resolved
`Q_f` squares, and leaves disjoint spectators unchanged. Thus operational
infrared modularity is compatible with append-only causal memory: the active
observer forgets the polarization while the universe does not.

The coherent cap `E=<u| tensor I` is different. Its trace-preservation defect
is one and its outcome probability changes from one to zero between uniform
and orthogonal line phases, whereas the existing Bell-compatible retirement
effect is identity on the unread archive and phase-blind. Hence `E` remains a
completed-boundary outcome or uniform-line cosmological state, not a local
retirement law.

### Exact-sum coarse-graining stop theorem

The remaining deterministic blocking ambiguity is now classified. Every
finite exact-sum CPTP channel has a provenance-record Gram dilation, fixes the
classical-convolution output diagonal, and produces a pure coarse state exactly
when its conditional environment vectors align. Translation covariance leaves
a full positive-definite difference-kernel cone rather than selecting that
alignment.

For the `F3^2` finite-heat blocking cell, Bochner theory covers all `9^9`
extreme covariant kernels. All nine relative Fourier sectors are nonzero and
fail character alignment, giving the cone-wide bound

```text
purity <= 0.922460661278 < 1.
```

Coherent Haar is permitted because its eight nontrivial relative sectors
vanish, but it is not selected. The programme therefore records the general
channel theorem as D43, the finite-support obstruction as D44, and coherent-
Haar selection under O1 rather than converting the conditional fold into a
trace-preserving RG law. See `covariant_exact_sum_channel_purity_theorem.md`
and `exact_sum_coarse_graining_programme_regroup.md`.

## Machine certificates

- `support_law_state_toy_model_synthesis_gate.py`
- `support_law_state_toy_model_synthesis_gate.json`
- `support_law_state_toy_model_synthesis_gate_result.md`
- `covariant_exact_sum_channel_purity_theorem.md`
- `support_covariant_exact_sum_purity_theorem_gate.py`
- `support_covariant_exact_sum_purity_theorem_gate.json`
- `support_covariant_exact_sum_purity_theorem_gate_result.md`
- `support_full_covariant_pure_output_feasibility_gate.py`
- `support_full_covariant_pure_output_feasibility_gate.json`
- `support_full_covariant_pure_output_feasibility_gate_result.md`
- `exact_sum_coarse_graining_programme_regroup.md`
- `all_rank_joint_birth_seam_functor_theorem.md`
- `support_all_rank_joint_birth_seam_functor_gate.py`
- `support_all_rank_joint_birth_seam_functor_gate.json`
- `support_all_rank_joint_birth_seam_functor_gate_result.md`
- `overlapping_geometry_junction_seam_composition_theorem.md`
- `support_overlapping_geometry_junction_seam_composition_gate.py`
- `support_overlapping_geometry_junction_seam_composition_gate.json`
- `support_overlapping_geometry_junction_seam_composition_gate_result.md`
- `three_geometry_junction_seam_associator_theorem.md`
- `support_three_geometry_junction_seam_associator_gate.py`
- `support_three_geometry_junction_seam_associator_gate.json`
- `support_three_geometry_junction_seam_associator_gate_result.md`
- `four_geometry_junction_seam_pentagon_theorem.md`
- `support_four_geometry_junction_seam_pentagon_gate.py`
- `support_four_geometry_junction_seam_pentagon_gate.json`
- `support_four_geometry_junction_seam_pentagon_gate_result.md`
- `all_n_common_interface_geometry_junction_functor_theorem.md`
- `support_all_n_common_interface_geometry_junction_functor_gate.py`
- `support_all_n_common_interface_geometry_junction_functor_gate.json`
- `support_all_n_common_interface_geometry_junction_functor_gate_result.md`
- `triangle_nerve_geometry_junction_cech_theorem.md`
- `support_triangle_nerve_geometry_junction_cech_gate.py`
- `support_triangle_nerve_geometry_junction_cech_gate.json`
- `support_triangle_nerve_geometry_junction_cech_gate_result.md`
- `filled_triangle_geometry_junction_cech_boundary_theorem.md`
- `support_filled_triangle_geometry_junction_cech_boundary_gate.py`
- `support_filled_triangle_geometry_junction_cech_boundary_gate.json`
- `support_filled_triangle_geometry_junction_cech_boundary_gate_result.md`
- `general_vertex_overlap_incidence_multinerve_theorem.md`
- `support_general_vertex_overlap_incidence_multinerve_gate.py`
- `support_general_vertex_overlap_incidence_multinerve_gate.json`
- `support_general_vertex_overlap_incidence_multinerve_gate_result.md`
- `two_cell_shared_edge_cech_mapping_cone_theorem.md`
- `support_two_cell_shared_edge_cech_mapping_cone_gate.py`
- `support_two_cell_shared_edge_cech_mapping_cone_gate.json`
- `support_two_cell_shared_edge_cech_mapping_cone_gate_result.md`
- `finite_graph_cover_cech_cellular_total_complex_theorem.md`
- `support_three_cell_shared_chain_cech_total_complex_gate.py`
- `support_three_cell_shared_chain_cech_total_complex_gate.json`
- `support_three_cell_shared_chain_cech_total_complex_gate_result.md`
- `causal_shadow_append_homotopy_naturality_theorem.md`
- `support_causal_shadow_append_naturality_gate.py`
- `support_causal_shadow_append_naturality_gate.json`
- `support_causal_shadow_append_naturality_gate_result.md`
- `causal_shadow_quantum_prism_lift_theorem.md`
- `support_causal_shadow_quantum_prism_lift_gate.py`
- `support_causal_shadow_quantum_prism_lift_gate.json`
- `support_causal_shadow_quantum_prism_lift_gate_result.md`
- `refoliation_phase_superselection_quantum_eraser_theorem.md`
- `support_refoliation_phase_observability_gate.py`
- `support_refoliation_phase_observability_gate.json`
- `support_refoliation_phase_observability_gate_result.md`
- `common_future_causal_boundary_comparison_theorem.md`
- `support_common_future_cross_comparison_gate.py`
- `support_common_future_cross_comparison_gate.json`
- `support_common_future_cross_comparison_gate_result.md`
- `common_refinement_boundary_span_sector_theorem.md`
- `support_common_refinement_comparison_sector_gate.py`
- `support_common_refinement_comparison_sector_gate.json`
- `support_common_refinement_comparison_sector_gate_result.md`
- `csg_history_vs_boundary_span_measure_theorem.md`
- `support_csg_boundary_span_measure_gate.py`
- `support_csg_boundary_span_measure_gate.json`
- `support_csg_boundary_span_measure_gate_result.md`
- `mayer_vietoris_tqft_entropy_junction_classification.md`
- `support_mayer_vietoris_tqft_entropy_junction_gate.py`
- `support_mayer_vietoris_tqft_entropy_junction_gate.json`
- `support_mayer_vietoris_tqft_entropy_junction_gate_result.md`
- `pointed_tv_thickened_seam_entropy_theorem.md`
- `support_pointed_tv_thickened_seam_entropy_gate.py`
- `support_pointed_tv_thickened_seam_entropy_gate.json`
- `support_pointed_tv_thickened_seam_entropy_gate_result.md`
- `cst_pointed_double_boundary_functor_theorem.md`
- `support_cst_pointed_double_boundary_functor_gate.py`
- `support_causal_modular_s_boundary_rotation_gate.py`
- `support_causal_modular_s_boundary_rotation_gate.json`
- `support_causal_modular_s_boundary_rotation_gate_result.md`
- `causal_modular_s_boundary_rotation_no_go_theorem.md`
- `polarization_forgetting_modular_descent_theorem.md`
- `support_polarization_forgetting_modular_descent_gate.py`
- `support_polarization_forgetting_modular_descent_gate.json`
- `support_polarization_forgetting_modular_descent_gate_result.md`
- `polarization_retirement_operational_modularity_theorem.md`
- `support_polarization_retirement_sink_channel_gate.py`
- `support_polarization_retirement_sink_channel_gate.json`
- `support_polarization_retirement_sink_channel_gate_result.md`
- `completed_region_polarization_instrument_theorem.md`
- `support_completed_region_polarization_instrument_gate.py`
- `support_completed_region_polarization_instrument_gate.json`
- `support_completed_region_polarization_instrument_gate_result.md`
- `support_cst_pointed_double_boundary_functor_gate.json`
- `support_cst_pointed_double_boundary_functor_gate_result.md`
- `support_parallel_top_projective_limit_state_gate.py`
- `support_canonical_reflection_transfer_selection_gate.py`
- `support_boundary_Q_cross_context_gate.py`
- `support_raw_boundary_Q_lift_gate.py`
- `support_endpoint_crossing_decoherence_gate.py`
- `support_law_state_cone_boundary_gate.py`
- `support_decorated_union_carrier_observer_fork_gate.py`
- `support_three_cap_contextual_net_gate.py`
- `support_three_cap_exact_threshold_gate.py`
- `support_two_cycle_shared_pair_descent_gate.py`
- `support_s4_four_cap_optimal_resolution_gate.py`
- `support_s5_same_carrier_resolution_profile_gate.py`
- `support_canonical_pair_reentrant_compatibility_gate.py`
- `support_postprocessed_projective_descent_gate.py`
- `support_correlated_native_carrier_repair_gate.py`
- `support_successive_native_carrier_composition_gate.py`
- `support_recursive_resolution_obstruction_gate.py`
- `support_frame_povm_projective_tower_gate.py`
- `support_frame_povm_cp_instrument_lift_gate.py`
- `support_frame_povm_null_channel_cp_feasibility_gate.py`
- `support_frame_povm_provenance_archive_lift_gate.py`
- `support_frame_weyl_mixed_coherence_gate.py`
- `support_oriented_doublet_frame_weyl_bridge_gate.py`
- `support_oriented_doublet_module_action_gate.py`
- `support_module_frame_instrument_null_deletion_gate.py`
- `support_module_overlap_context_gluing_gate.py`
- `support_intrinsic_causal_shadow_context_gate.py`
- `support_fixed_shadow_decorated_filling_comparison_gate.py`
- `support_stacky_shadow_invariant_sector_gate.py`
- `support_three_filling_stack_triangle_gate.py`
- `support_fixed_shadow_filling_groupoid_census_gate.py`
- `support_common_qutrit_karoubi_retract_gate.py`
- `support_decoration_characteristic_isotropy_resonance_gate.py`
- `support_isotropy_matched_characteristic_family_gate.py`
- `support_isotropy_divisibility_representation_theorem_gate.py`
- `support_modular_quotient_append_composition_gate.py`
- `support_minimal_provenance_augmented_growth_state_gate.py`
- `support_one_event_provenance_growth_tower_gate.py`
- `support_one_event_branch_amplitude_classification_gate.py`
- `support_holonomy_provenance_fourier_omega_bridge_gate.py`
- `support_one_event_fourier_dual_tower_gate.py`
- `support_dual_diagonality_record_superselection_gate.py`
- `support_completed_cap_holonomy_read_gate.py`
- `support_internal_public_holonomy_identification_gate.py`
- `support_theta_closure_public_holonomy_lock_gate.py`
- `support_general_public_holonomy_ledger_theorem_gate.py`
- `general_public_holonomy_ledger_theorem.md`
- `support_public_holonomy_publication_uniqueness_gate.py`
- `public_holonomy_publication_uniqueness_theorem.md`
- `support_existing_growth_holonomy_redundant_record_trigger_gate.py`
- `support_h_blind_append_no_publication_theorem_gate.py`
- `h_blind_append_no_publication_theorem.md`
- `support_fresh_cycle_law_state_intervention_gate.py`
- `fresh_cycle_law_state_intervention_theorem.md`
- `support_fresh_publication_causal_comb_memory_gate.py`
- `fresh_publication_causal_comb_memory_theorem.md`
