# Law/state toy-model synthesis gate

## Verdict

**A CLOSED FINITE DECORATED-CST QUANTUM-CAUSAL MODEL FAMILY IS SPECIFIED,
WITH AN EXACT LAW/STATE COMPATIBILITY CONE.  IT IS NOT YET A QUANTUM-GRAVITY
MODEL.**

## What has actually been assembled

At a finite stem the state has the schematic form

```text
Sigma_C=(C,a,q=B_+a,h,A,S,H_C,R).
```

Here `C` is the causal stem, `a` the immutable edge archive, `q` its public
incidence read, `h` the cycle/cut memory, `A/S` the active/sink ownership
ledger, `H_C` the changing quantum boundary space, and `R` the durable outcome
record.  A legal operation appends a maximal event, extends only its new edge
and quantum factors, acts on the register-aware read closure, and carries
unread ancestry coherently.

The complete finite model family has five distinct sorts of data:

1. **Geometry law:** a declared CSG coupling sequence; `t_n=s^n` is the
   one-parameter minimal choice but `s` is not selected.
2. **Decoration:** `F3^2`, conditionally minimal after requiring odd,
   orientation-sensitive symplectic records—not derived from bare CST.
3. **Quantum comparison law:** rectangular instruments, Weyl interchangers,
   and the pentagon associator on the certified support category.
4. **Backreaction extension:** exclusive active handles, fixed width, immutable
   sink/archive, and a fusion-compatible survival scale.
5. **Cosmological state:** a positive projective state `Omega`, whose certified
   restrictions include the de Finetti measure `Lambda`, one-cycle `p`, payload
   masses `mu`, history visibility `tau`, and orientation-doublet weights.

The last restrictions have been classified separately.  A single all-causet
`Omega` realizing them jointly has **not** been constructed.  A tensor product
is a valid finite-register model choice, but it would remove allowed
cross-register correlations.

There are two honest geometry-law variants over these shared interfaces:

```text
passive CSG variant       ordinary precursor append + quantum ledger;
                          unread geometry remains classical

bounded retirement       active-block merge/survive/retire transactions;
variant                   diagonal state-dependent backreaction and non-gel front
```

The retirement process is not proved to be a CSG coupling sequence.  It is an
alternative effective geometry dynamics sharing the archive, locality, and
state interfaces—not an extra coin silently inserted into ordinary CSG.

## New synthesis theorem: the law/state compatibility cone

Write the state marginal as

```text
p=(t,(1-t)/2,(1-t)/2),
r=x/q=(1-t)/(2t).
```

The fusion survival law has `a=(q0,r q0,r q0)` and therefore exactly three
values

```text
c in (q0, r q0, r^2 q0).
```

Strict survival and retirement are equivalent to

```text
0<t<1,
0<q0<min(1,r^-2).
```

Equivalently, fixing the law scale `q0` restricts the cosmological state to

```text
t > sqrt(q0)/(2+sqrt(q0)).
```

Thus law and state are not an unconstrained Cartesian product.  Positivity
narrows the state family but does not select a point.  Representative exact
controls, choosing half of each state's allowed scale, are:

| `p0=t` | `x/q=r` | allowed law interval | half-margin `q0` | survival values |
|---:|---:|---|---:|---|
| `1/5` | `2` | `0<q0<1/4` | `1/8` | `(1/8,1/4,1/2)` |
| `1/3` | `1` | `0<q0<1` | `1/2` | `(1/2,1/2,1/2)` |
| `1/2` | `1/2` | `0<q0<1` | `1/2` | `(1/2,1/4,1/8)` |
| `4/5` | `1/8` | `0<q0<1` | `1/2` | `(1/2,1/16,1/128)` |

Every half-margin construction has retirement floor exactly `1/2`.  Conversely,
holding the law fixed gives:

| fixed `q0` | state condition | numerical lower `p0` | maximum `x/q` |
|---:|---|---:|---:|
| `1/8` | `t>sqrt(q0)/(2+sqrt(q0))` | `0.150221` | `2.828427` |
| `1/4` | `t>sqrt(q0)/(2+sqrt(q0))` | `0.200000` | `2.000000` |
| `1/2` | `t>sqrt(q0)/(2+sqrt(q0))` | `0.261204` | `1.414214` |
| `3/4` | `t>sqrt(q0)/(2+sqrt(q0))` | `0.302169` | `1.154701` |

Allowing the law scale to be rescaled separately for each state recovers every
interior state, but then the “law” depends on the cosmological state.  The
ledger records this price explicitly.

### The closure endpoint has a mass-condensation crossover

The generic equality face is not critical: its one zero-retirement charge
pair fuses to zero and destroys itself.  Its closure endpoint is different.
Writing `s=sqrt(q0)=1-epsilon` and `t=s/(2+s)`, the total retirement activity
obeys

```text
rho_bar=(4/3)epsilon+O(epsilon^2).
```

The exact constant-hazard moment equations give

```text
rho=z/K  =>  E[Q]/E[M^2] -> 1/(1+z),
```

so the charge-resolved prediction is the parameter-free curve
`1/(1+4K epsilon/3)`.  A 57-run scan through `K=128`, with every charge and
mass correlation retained, finds activity/epsilon `1.325204`, mean-mass
exponent `-0.931083` against `-1`, and maximum curve residual `0.034379`.
The endpoint is therefore a genuine mean-field condensation crossover of the
bounded-front model.

This is not yet a spacetime continuum.  It says that one or a few active
causal blocks can carry macroscopic mass when `K epsilon` is small; that may
obstruct rather than create extended geometry.  The next continuum gate must
measure an intrinsic geometric distance or causal-interval observable on
these mass partitions.  See
`support_law_state_endpoint_mass_scaling_gate_result.md`.

### Why the endpoint does not yet have a dimension

The required geometry audit stops a hidden assumption before simulation.
The retirement transaction fixes the number and mass of replacement
singletons but never fixes their causal precursor down-sets.  Over two opaque
singleton parents, one birth has three parent-exchange precursor orbits and
two exchangeable births have seven.  Even requiring one genuine common-future
cap leaves three retirement orbits.  All 336 local branch combinations pass
disjoint refoliation, so DGC does not choose among them; meanwhile the same
mass update already realizes ordering fractions `0`, `1/3`, and `2/3`.

If an ambient causet is retained, block union has the unique induced order and
old cross-relations cannot be added later.  The missing law is the precursor
of each new replacement event.  The preferred architectural bridge is
therefore an ambient decorated-CSG birth law with retirement acting only on
eligibility/backreaction.  The project has not yet constructed that coupled
kernel.  See
`support_retirement_geometry_precursor_nonselection_gate_result.md`.

### Canonical ambient frontier

The first half of that bridge is already present in ordinary CST.  In
transitive percolation the intrinsic active set is the maximal-event frontier.
If its width is `K_n`, then exactly

```text
K_(n+1)=1+Binomial(K_n,1-p).
```

At fixed `p` its limiting mean and variance are `1/p` and
`(1-p)/[p(2-p)]`; one old maximal event retires per append on average, while
the event and all of its records remain in the immutable archive.  The finite
census checks 12,131 direct-selection transitions, all 4,824 naturally
labelled six-event causets, and 376,292 disjoint append squares.  Complete
path weights depend only on Hasse-link and incomparable-pair counts, so DGC
is exact.

On the independently tuned trajectory `p(N)~(a log N+b)/N`, this theorem
predicts `E[K_N]~N/(a log N+b)`: the working frontier diverges but becomes a
vanishing fraction of history.  This removes the need for artificial filler
births in the fundamental geometry.  It does not identify `p` with the old
fixed-width survival scale `q0`, and it does not yet make growth weights
decoration- or state-sensitive.  That Bell-causal, DGC-preserving
backreaction classification is now the missing bridge.  See
`support_canonical_maximal_frontier_csg_retirement_gate_result.md`.

### Symmetric endpoint-kernel backreaction

The first exact ambient backreaction family is now available on abstract
marked causets.  Give each event a durable type `a`; sample newborn type `b`
from a diagonal state `mu`; and independently select old event `x` with
probability `p(a_x,b)`.  After transitive closure, the precursor weight is

```text
mu(b) product_(x in Max(P)) p(a_x,b)
      product_(y outside P) [1-p(a_y,b)].
```

It normalizes identically and disjoint Bell spectators cancel.  The two-birth
antichain supplies the load-bearing classification: DGC holds on full-support
types exactly when `p(a,b)=p(b,a)`.  The complete path weight is consequently
a function of the final marked causet, with endpoint factors on Hasse links
and incomparable pairs.

For the symmetric `Z3` equality/difference kernel, the same bare precursor
comparison changes by a factor of nine when only the durable marks change;
changing the reflection-even diagonal newborn state also shifts the geometry
marginal and stationary frontier width.  Exact audits cover 160,293 selection
masks, 86,751 marked five-event causets, 111,573 DGC squares, and 59,976 Bell
comparisons.

This is diagonal state-to-geometry backreaction, not yet coherent quantum
backreaction or a selected law.  The endpoint type is primitive in the
abstract theorem.  The next bridge must realize it chart-independently from
the certified incidence/provenance/Fourier archive and recover the symmetric
kernel after marginalizing actual edge-decoration outcomes.  See
`support_symmetric_endpoint_kernel_csg_backreaction_gate_result.md`.

### Provenance-tower realization gate

Installing that kernel on the existing `A3 -> A6` tower produces a precise
partial pass.  The newborn provenance type is invariant across all 7,614
anchor comparisons.  On the peer cylinder it has a nine-outcome refinement
`t=g0+g1+g2 mod 3`; all 19,683 three-birth edge refinements commute and
marginalize correctly.  The raw cylinder and final `E6` archive also
refoliate in all six orders.

The tower nevertheless contains only the unlinked peer outcome.  For the
nonconstant symmetric kernel its total mass is `109/576`; linked-cap
geometries carry `467/576` and have a different Hasse support and cycle rank.
Conditioning each step back onto the peer family creates 162 order failures,
with exact maximum DGC defect `4/665`.  Analytically, the allowed third-birth
masses after equal and different type pairs differ by
`(q_same-q_different)^2/3`; the constant-kernel control alone removes it.

This does not retract D41.  It proves that a nontrivial normalized kernel
cannot live on only one of its positive geometry branches.  The required next
object is a provenance functor fibered over linked and peer causal geometries,
with comparison/interchanger maps on their common completed boundary.  See
`support_endpoint_kernel_provenance_tower_realization_gate_result.md`.

### Minimal geometry-fibered junction

The required two-fiber completion exists on the smallest common-boundary
cell.  Three boundary sources and one common future cap enclose either peer
internal events or a linked pair.  With oriented `F3` edge labels and declared
zero internal divergence, both bulks map onto the same 27-label `A4` boundary.
The peer fiber is an `F3^3` cycle torsor with 27 fillings per boundary; the
linked fiber is a singleton.

Normalized uniform-fiber maps are exact boundary isometries/coisometries.
Cycle translations uniquely select the uniform peer evaluation line, while
the other 26 Fourier modes remain archived.  Consequently

```text
J_ab=sqrt(1-p_ab)V_peer direct-sum sqrt(p_ab)V_link
```

is an isometric, type-sensitive birth for every endpoint pair.  A complete
two-outcome peer/link rotation supplies a coherent boundary comparison with
unitarity residual `2.220e-16`, retains every complementary outcome and cycle
mode, and passes disjoint refoliation and Bell spectator checks.  The full
`F3^2` tensor lift has 729 boundary labels and 729 peer fillings per boundary.

This repairs one local support decision, not the entire earlier `467/576`
multi-decision deficit.  Internal Gauss neutrality, the counting metric,
endpoint-type identification, kernel/state and cap phase remain bridge data.
See `support_geometry_fibered_incidence_provenance_junction_gate_result.md`.

### Seam-completed overlap and associator

The first full-archive overlap square is exact only when the relative
source/cap flow allocation is retained.  For two cells this is one `F3` seam
trit: every merged boundary has three local allocations, and discarding that
coordinate loses a factor three in every peer/linked branch.  This is not a
new primitive register; it is boundary data already present before merging.

For three cells the quotient has dimension two and every merged boundary has
nine allocations.  Across all eight peer/linked branches, the seam bases for
`((UV)W)` and `(U(VW))` are related by one determinant-one `GL(2,3)` matrix.
All 19,683 allocations obey exact roundtrip and three-chart cocycle identities.
The full `F3^2` seam has 81 states and retains all 80 nontrivial Fourier modes.
Thus the three-cell associator is a pseudonatural archive-coordinate change
with a strict chart cocycle and no new phase or register.  See
`support_three_geometry_junction_seam_associator_gate_result.md`.

The four-cell Stasheff pentagon now closes on the same incidence-seam logic.
All five binary trees independently furnish rank-three seam bases completing
the global cycle space in all sixteen peer/linked branches.  Each of 19,683
merged scalar boundaries has 27 local allocations, and all 531,441 conserve
the cap flow.  The five tree changes are invertible `GL(3,3)` permutations;
the long and short pentagon routes agree exactly, as do all five-chart
cocycles.  The full `F3^2` seam has 729 states and retains all 728 nontrivial
Fourier modes.  This supplies a canonical phase-free incidence pentagon, not
a proof that a separate quantum comparison 3-cocycle is absent or uniquely
selected.  Arbitrary cover nerves remain open.  See
`support_four_geometry_junction_seam_pentagon_gate_result.md`.

The rank pattern now has an all-finite proof.  For `n` connected edge-disjoint
cells sharing only source and cap, Euler counting gives
`beta_global=sum beta_i+n-1`; compatible local boundaries form an affine
`F3^(n-1)` allocation torsor.  Every binary tree records its left-subtree
source totals and recursively reconstructs the leaves, so chart transitions
obey the strict encode/decode groupoid law and every associahedron commutes.
Directed source-to-cap paths realize those coordinates as a genuine complement
of the local incidence cycles.  Corroboration through `n=7` checks all 196
trees, 252 peer/linked branches, and every rotation edge with zero defects.
This closes the common-interface family, not general overlap nerves.  See
`support_all_n_common_interface_geometry_junction_functor_gate_result.md`.

## New observer theorem: a positive all-depth effect tower

On the symmetric equiangular cap carriers, let `P_i^(n)` denote the cap-ray
projectors.  For every fixed `0<lambda<=1`,

```text
F_i^(n)=lambda (n+2)/(n+3) P_i^(n),
F_0^(n)=I-sum_i F_i^(n)
```

is a positive permutation-covariant POVM for every `n>=3`.  The null spectrum
is `1-lambda` on the standard sector and `1-3lambda/(n+3)` on the trivial
sector.  The minimal native-carrier comparison sends every retained outcome
exactly to its namesake and merges every deleted outcome into `F_0`; alternate
deletion orders therefore agree.

Binary cap questions are classical reads of this primary frame record. Their
resolution obeys

```text
eta_n=t_n/(2-t_n),  t_n=lambda(n+2)/(n+3),
eta_infinity=lambda/(2-lambda)>0.
```

At `lambda=1`, the all-depth adjacent-resolution product is exactly `5/7`.
This closes the positive-parent problem for this carrier family.  `lambda` is
a declared observer-law parameter, not selected by bare CST.

The strict same-carrier CP lift is obstructed at `lambda=1`: all retained cap
operations are compatible, but the simultaneous deleted-cap/null merge has
no all-deletion instrument even before positivity is imposed.  Retaining the
original outcome and high carrier in the quantum archive removes precisely
that information loss.  The grouped Stinespring path dilation has public
block Grams `F_k^(n)`, is isometric, and all deletion presentations are joined
by coherent blockwise archive interchangers.  Their cocycle is exact on the
physical Stinespring image; complement unitaries are archive gauge.

Thus CP existence and all-depth coherence are derived on the equiangular
archive tower.  Integration with the complete decorated growth 2-functor and
arbitrary completed boundaries remains open.

## Conditional mixed bridge audit

The minimal named bridge identifies support orientation with cyclic order on
an oriented three-cap frame.  On the reflection-conjugate doublet it acts as

```text
M(a)=diag(omega^a C^a,omega^-a C^-a).
```

This is a genuine interaction rather than the former external product: its
maximum cap-effect commutator norm is `0.734846923`, the orientation-averaged
effect changes by `0.728115295`, and antiunitary reflection covariance closes
below `8.5e-16`.  Both ordinary Weyl hexagons also close below `7.1e-16`.

The bridge does not extend the certified type-III support associator to a
braided growth functor.  Exhausting all `27^3` label triples gives residual
`sqrt(3)` in each mixed hexagon.  The conjugate alternating-tricharacter
exponents are `1` and `2`: doubling conjugates the obstruction rather than
cancelling it.

The append-like module completion does exist on this support family. Retaining
an orthogonal three-state archive orbit `X=G/ker(g_F)` permits an explicit
module associator whose coboundary supplies the type-III phase. All `118098`
orientation/module/history pentagons close exactly; reflection, action
composition, and cap covariance close below `1.4e-15`; and the nonfactorizing
cap commutator remains `0.734846923`. The identity-module control still fails
by `sqrt(3)`, so this is not the former external product.

Both constructions are conditional on the named cyclic bridge. The module
pass additionally requires a retained `Z3` archive/provenance organization
that cannot be hidden on the same effect-preserving frame carrier.

The full three-cap frame instrument now carries this orbit through every
public branch, including null. Every retained triple and all 432 deletion
paths from four through six caps pass isometry, public-effect, action,
associator, and coarse-record covariance below `5.6e-15`. Deleted outcomes
merge publicly to null while their original outcome and all three module
labels remain orthogonal archive sectors.

This provenance is necessary. Even an arbitrary linear four-cap action on the
joint module/carrier space cannot descend to all four oriented triples: after
exhausting independent orientation signs and cube-root phases, the best
relative residual is `0.594088526`. Thus the pass is pseudonatural on durable
context blocks, not strict on one compressed carrier.

The overlapping-context gate now resolves the symmetric all-`n` part of that
question. Ordinary one-cocycle gluing fails: `84/154` tested triangle cells
have nonidentity forced holonomy. But every such holonomy fixes the literal
common public effects and null branch below `8.9e-16`, and the corresponding
triangle interchangers obey the nonabelian Cech tetrahedron identity below
`1.0e-15`. This is coherent higher descent, not a hidden strict sheaf.

The all-`n` statement is analytic rather than an extrapolation from the
`n=4,5,6` census: the chart maps form the exact universal `S3` representation,
while an edge, triangle, and four-context coherence cell uses at most `4`, `5`,
and `6` cap labels respectively.

A candidate intrinsic restriction now exists on every finite causet. Let the
future boundary be its maximal antichain and form the intersection nerve of
the causal shadows of those maxima. The universal triple-context object
restricts to that nerve below `1.6e-15`, with no natural labeling or birth
order. Two equal-size nonisomorphic fillings with the same bare four-cap
boundary have four versus two triple contexts, so bare-boundary filling
independence is false. A second nonisomorphic pair with the same complete
shadow nerve receives identical module descent data.

This is the conditional factorization `P -> Q_shadow(P) -> module`, not a
derivation selecting `Q_shadow`.

The decorated fixed-nerve control then proves that the plain quotient is not
archive-faithful. Two nonisomorphic seven-event fillings have the same complete
shadow nerve, ten Hasse edges, boundary-incidence fiber size `729`, and
`H1(F3)` dimension four. Yet a boundary-invisible automorphism fixes all four
cycle directions in one filling and only one in the other. The complete
`128 x 16` all-lifts intertwiner system has nullity one, maximum map rank one,
and no invertible comparison.

Thus a decorated boundary must either retain the forgotten isotropy groupoid
and its archive representation or explicitly erase conserved memory. The
minimal candidate is `Q_stack=(Q_shadow,isotropy action)`.

On the matched pair this stacky object is now explicit. Its invariant Hilbert
dimensions are `81` and `42`, and its crossed-product center dimensions are
`81` and `45`, so the filling groupoids are not Morita equivalent. The unique
projective rank-one all-lifts quotient nevertheless maps each `F3^4` cycle
space to one common `F3` coordinate with 27-label fibers. Uniform fiber lifts
give exact qutrit coisometries, with translation and boundary covariance
residual zero.

The remaining comparison has normal form
`[sqrt(w) Q_433, exp(-i phi)sqrt(1-w) Q_442]`. For two fillings `phi` is branch
gauge, while every `0<=w<=1` is positive, complete, and covariant. Thus the
stack selects the common conserved observable but not its positive evaluation
weight. Global extension of `Q_stack`, selection of that state, and the choice
among admissible module quotients remain open.

The first three-filling control now tests that global direction without
pretending one triangle is an all-groupoid theorem. The three nonisomorphic
seven-event fillings share the same complete shadow skeleton. Two comparison
legs through the `4-4-2` filling are uniquely rank one and select the same
projective coordinate there. The direct comparison between the two `4-3-3`
fillings is richer—intertwiner nullity four and maximum rank two—but contains
nine projective maps inducing the already selected quotient. Thus the common
qutrit genuinely descends on this triangle even though edgewise uniqueness is
false.

This makes a loop phase meaningful for the first time. Arbitrary phases on
the three pairwise positive comparisons leave every two-branch effect valid,
but one global filling-evaluation vector requires
`theta_AB+theta_BC+theta_CA=0 mod 2pi`. The `2pi/3` control misses global
descent by exactly `sqrt(3)`. Hence the current stack laws derive flat descent;
a nonzero Bargmann loop would be extra Cech-2/boundary-state data, not an
emergent phase selected by incidence conservation. Positive filling weights
and extension beyond this finite triangle remain open.

The exhaustive support census then removes the remaining sampling caveat at
this size. The complete-shadow and ten-edge conditions admit exactly 16 raw
support multisets and three relabeling classes—the three C12 controls. Across
all six ordered pairs there is at least one compatible natural map, and all 74
compatible length-two paths plus 108 three-object loops act identically on the
common qutrit.

That flat public result does not make every natural lift coherent. Only 9 of
40 direct maps in one `4-3-3` direction and 27 of 40 in the reverse preserve
the anchored qutrit, and only 56 of 74 arbitrary compatible path composites
equal a normalized direct lift. The decisive cross-context test nevertheless
finds exactly one of the 243 global direct-lift sections closes all six
distinct-object triangles. Coherence therefore removes the lift freedom and
selects one comparison law at this finite support. The positive evaluation
weights still fill an unselected two-simplex; endomorphism completion and an
all-causet `Q_stack` functor remain open.

The split-idempotent audit then locates a genuine classical/quantum boundary.
The selected maps factor algebraically as `L_ij=s_j q_i`, but the split is not
natural over every `F3` archive representation. The order-four and order-eight
automorphism groups admit equivariant sections. The duplicate filling has
automorphism order twelve, divisible by characteristic three, and exhaustive
search of all 81 section vectors finds none equivariant. Thus the bare
conservation module has a modular nonsplitting obstruction.

The existing complex 81-label Hilbert carrier removes it. Uniform-fiber
adjoints produce rank-three orthogonal projectors and strict partial
isometries through the common qutrit, natural under every automorphism below
`1.4e-17`. The physical common retract is therefore derived only conditional
on the orthonormal counting Hilbert linearization. Deriving that metric,
stabilizing the retract on larger supports, and selecting the object weights
remain open.

The characteristic scan shows that this is not a generic prime-field story.
Rebuilding every cycle representation and comparison over `F2,F3,F5,F7`
gives three regimes. `F2` loses the unique rank-one anchors. `F5` and `F7`
still select one shared-boundary strict section—from 3125 and 16807 choices—
but the duplicate-filling coordinate is not a character of its full isotropy.
Only `F3` promotes the coordinate to a global one-dimensional quotient, while
the same characteristic-three resonance makes that quotient nonsplit.

Thus `F3` is selected twice on this support: it creates the public quotient and
forces the complex Hilbert bridge that splits it. This is finite selection
pressure for the model's `Z3` decoration, not a derivation of quantum theory.
Composite rings, larger isotropy groups, characteristic stability, and the
origin of the complex counting metric remain open.

The isotropy-matched family gate shows that the qutrit is not an isolated
finite accident.  In the generalized support with `m+1` caps, causal overlap
selects a rank-`m-2` bridge--duplicate comparison.  At the two certified odd
diagonal points, `m=3,F3` and `m=5,F5`, its kernel is invariant under the full
`S_m` isotropy and the resulting quotient has no equivariant finite-field
section.  Complex uniform-fiber completion gives Hilbert retract dimensions
`3` and `125=p^(m-2)`, respectively.  Off-diagonal odd characteristics retain
the comparison rank but fail full-isotropy descent, while the characteristic-
two controls lose the required anchors.

Those two diagonal points suggested an odd `p=m` family, but the exact module
reduction sharpens and corrects that interpretation.  Write
`A_m={x in F^m: sum x=0}`.  The duplicate cycle module is
`D_m=A_m direct-sum A_m`, and the nonzero all-lifts comparison is unique up to
scale with rank `m-2` whenever the characteristic is odd and does not divide
`m-1`.  Its kernel is invariant under the full `S_m` isotropy exactly when
`char(F)` divides `m`, not only when `p=m` and not only for odd `m`.

On the divisibility locus the quotient is nonsplit: an equivariant section
would produce an invariant retraction `A_m -> F1`, but every invariant
functional vanishes on the differences `e_i-e_j`, which span `A_m` in odd
characteristic.  A direct causal reconstruction at the new even/composite
control `m=6,F3` confirms quotient dimension four, zero equivariant sections,
and complex Hilbert retract dimension `3^4=81`.  This is an exact theorem for
the declared support family.  Characteristic two, the singular
`char(F)|(m-1)` locus, other support families, and the origin of the complex
counting metric remain open.

The append-composition gate then prevents a new overstatement.  Although the
raw augmentation archive extends strictly associatively, the modular public
quotients `W_m=A_m/<1>` do not form an autonomous growth tower.  Under
`m=3 -> 6`, the constant representative discarded in `W3` extends to
`(1,1,1,0,0,0)`, a nonzero relative class in `W6`; no equivariant
archive-preserving deterministic correction exists.  Uniform completion over
new archive labels repairs representative independence and gives a
block-covariant isometry, but the sequential `3 -> 6 -> 9` state has overlap
squared exactly `1/3` with the direct `3 -> 9` state.  The defect is one
missing `F3` bridge/provenance register.

Thus `W_m` is a contextual completed-interface read, not sufficient Markov
state for later growth.  Retaining the durable archive and delaying the read
restores exact path independence.  This is a positive result for the existing
append-only architecture and a no-go for replacing its source-of-truth
archive by the smaller public Hilbert retract.

The minimal sufficient replacement theorem quantifies exactly what the public
read omitted.  For this symmetric comparison channel, let `E_m=A_m` be the
sum-mode quotient of the full duplicate archive `D_m=A_m direct-sum A_m`.
For every later certified size `M>m`, the delayed read `q_M i_mM` is injective
on `E_m`: a zero-extended vector can equal a global constant only when it is
zero.  Hence every future-sufficient compression must retain all
`3^(m-1)` labels, exactly one provenance trit more than `W_m`; `E_m` attains
the bound and its counting-Hilbert append maps are strict isometries.

The one-trit Stinespring fiber is not an equivariantly detachable spectator.
In public/fiber coordinates isotropy acts by
`(w,c)->(g w,c+kappa(g,w))`; the cocycle closes exactly and has nonzero
stabilizer holonomy at `m=3` and `m=6`.  Thus provenance is a nonsplit part of
the minimal comparison state.  This does not replace the larger edge archive
or derive the counting metric; it identifies the least state sufficient for
this one family of future public reads.

The one-event gate realizes that state through the intermediate nonsymmetric
stages.  Each transition `m -> m+1`, from three through six support caps, is a
legal maximal-event birth adding three immutable Hasse edges and one `E_m`
trit.  The resonant `3 -> 4` step cannot be an independent tensor-product
birth: fixed-point covariance would require the impossible `S3` character
`(3,3,1)`.  Anchor charts instead give branch-complete Hilbert unitaries with
an exact skew isotropy action; chart changes are interchangers satisfying a
strict cocycle, so the anchor is coordinate data rather than a physical
selection.

With one coherent chart policy, every one of the six orders of three
spacelike births gives the same named `E6` state for all 243 input/branch
labels.  Reverse deletion, spectator locality, and the endpoint bijection are
exact.  The public read is available at `m=3`, absent at `m=4,5`, and restored
as `W6`; `E4,E5` carry the provenance through the middle.  This proves a
finite one-event pseudonatural tower, while the chart policy, amplitudes, and
arbitrary-precursor extension remain bridge/open data.

The amplitude-classification gate now says exactly what that last caveat
means.  Exact old-state recovery and strict standard `S3` covariance for a
preparation from `E3` alone permit only the zero provenance branch.  A
nontrivial birth therefore uses the joint skew-product input already present
in the kinematics; covariance transports that input but does not prepare its
state.  If one additionally assumes fresh product branches, all-six-order
refoliation forces the stage vectors onto one shared ray `[alpha] in CP2`,
without selecting a point.  That assumption is stronger than register-aware
Bell locality: three births with a shared precursor may instead occupy
`Sym^3(C^3)`, dimension ten, and still leave every disjoint spectator
untouched.  Reflection reduces probabilities only to
`(r,(1-r)/2,(1-r)/2)`; the Haar value `r=1/3` remains a conditional state
principle.  Thus this gate classifies, rather than eliminates, the remaining
amplitude freedom.

The smallest law/state merge is now visible.  The conserved one-row holonomy
module `X=F3^2` and `E3=A3` are not the same classical register: their common
fixed-label counts differ and no equivariant linear label bijection exists.
They are instead dual.  Eighteen presentations of the invariant perfect
pairing reduce, after constant-functional gauge, to two nonzero scalar choices
related by charge conjugation.  The induced counting-Hilbert Fourier map is
unitary and equivariant.

This duality conditionally explains the Haar point without erasing the
cosmological state.  If `Omega` is diagonal in the conserved-holonomy basis
and the pairing extends to the `E4` dual, its provenance and newborn Born
diagonals are uniform.  Different holonomy states then reappear as different
off-diagonal coherences and purities; the one-cycle marginal still leaves an
exact `5/8` iid/common-latent joint-state gap at `p0=1/2`, and diagonal data do
not select a reflection-even relative phase.  Thus probability-level freedom
can be one state's conjugate restrictions, while a global coherent Fourier
evaluation state remains a named bridge rather than a derived law.

The dual construction is not confined to the endpoint.  For every actual
anchor append in the named `E3 -> E4 -> E5 -> E6` tower, character pullback
forces `E_m^*=F3^m/<1>` to split as the old dual plus the newborn character,
and the evaluation pairing splits exactly.  The resulting Fourier squares are
unitary and natural; pulled primal/dual symmetry actions are contragredient,
dual chart interchangers obey the strict cocycle, and all six named birth
orders give one `E3^* x (F3^*)^3` endpoint with zero pairing failures on all
`243 x 243` endpoint labels.

For a general nonuniform correlated diagonal state on the dual labels,
character marginalization becomes the exact primal partial trace.  Every
newborn provenance Born diagonal is Haar, but its reduced density matrix
retains the dual marginal as coherence and eigenvalues.  Three mutually
orthogonal pure Fourier rays and the maximally mixed qutrit therefore share
the same Haar diagonal.  This is an exact finite-support probability theorem
conditional on dual diagonality and the counting-Hilbert evaluation—not a
selection of a unique amplitude or a completed all-causet `Omega`.

The durable-record audit prevents promoting that condition away. Conservation
and immutable identity transport preserve character coherence, and the
coherent copy `|g> -> |g>|g>` preserves global purity and can be exactly
uncomputed. Tracing or actually publishing one copy produces dephasing, but
that is an operation rather than a consequence of durability. Algebraically,
the qutrit clock and shift generate full `M3` with scalar center; restricting
to record-diagonal observables would exclude the Fourier read and is therefore
a new superselection choice.

This yields a sharp operational distinction on the finite carrier. States
with identical holonomy record probabilities can give delta or Haar
provenance probabilities depending on retained coherence. An actual holonomy
read followed by its conjugate Fourier provenance read gives Haar exactly.
Thus Haar remains conditional for an unmeasured cosmological `Omega`, while it
is derived for the explicitly post-record experiment.

The completed-cap audit now identifies whether the existing boundary operation
already supplies that post-record experiment. It does not. The earlier
completed-region functional was proved pointwise in the durable record and
assembled with a classical record prior, so it fixed only the diagonal record
blocks. Across all 60 certified cap effects, those same blocks have both a
strongly positive `GL(2,3)`-covariant coherent Gram completion and a dephased
direct-sum completion. They induce the same cap POVM.

Equivalently, the cap Lüders operators are `sqrt(E_a) tensor I_h` and leave a
coherent archive unchanged. Adding projectors `|h><h|` is a separate
publication instrument: it is the trace-preserving conditional expectation
onto the diagonal public-record algebra. That named operation produces exact
dephasing and hence an exact Haar Fourier distribution, including uniform
one-qutrit marginals. The global `Omega` may remain coherent; what is still
open is the intrinsic completed-boundary criterion that declares a record
public.

The internal-observer broadcast offers a candidate publication mechanism, but
its public Weyl outcome `H` must not be identified with geometric holonomy by
notation alone. The exact comparison is unusually rigid: the two `F3^2`
registers have the same `S3` character, and all 81 linear maps contain only
the zero intertwiner and two invertible maps `B,-B`. They preserve the additive
ledger and transport the Fourier evaluation exactly, so a nonzero
identification is unique up to charge conjugation.

That algebra does not select the physical joint law. The locked uniform law
`h=B H` and the independent uniform law are both `S3` invariant, stable under
additive block composition, and have identical certified marginals; their
mutual informations are respectively `log2(9)` and zero. Thus the remaining
choice is one discrete event-level bridge, not a continuous fit. Conditional
on the locked bridge, the existing disjoint-reader `H` copier is exactly the
missing holonomy publication and the conjugate provenance read is Haar.
Without it, publishing `H` leaves coherent `h` untouched.

The dynamical square sharpens that bridge. On every tree prefix of the
five-event theta, cycle rank and holonomy are zero, so an invertible
eventwise lock would force `H=0`. The existing Weyl leaf contradicts this:
it has all nine outcomes in support and nonzero-increment probability
`0.7123258661`. The strict birth-by-birth identification is therefore ruled
out, not merely unselected.

There is nevertheless one minimal finite construction. At the intrinsic
top birth where the theta's two cycles first close, the controlled copy
`|h>|0> -> |h>|H=h>` is isometric, exactly refoliation covariant, compatible
with disjoint readers, and insensitive to a connected boundary-neutral
spectator. Tracing an actual reader dephases the published holonomy and makes
its conjugate Fourier read Haar. This is a new closure-copy law, not the old
full-support leaf instrument.

The first overlap also determines the record's shape. In `K(2,4)`, local
theta records `(a,b)` and `(b,c)` glue over their common coordinate into a
27-value fiber product `(a,b,c)`; one fixed nine-value `H` can represent only
3 of those 27 sectors. Thus any global construction must be a growing,
closure-indexed public holonomy ledger, not one universal qutrit pair.

The general graph theorem makes that statement precise and corrects its naive
cosheaf wording. If a birth adds `d` Hasse edges meeting `s` parent components,
the rank jump is `r=d-s`; restriction to the parent is surjective and each
extension fiber has `3^r` points. Hence `r` trits of capacity are exact, but
they form an affine torsor rather than a canonically named tensor factor. The
full `H^1` class with its restriction maps is basis covariant and refoliation
safe.

For a general cover, compatible local `H^1` records can miss a
Mayer--Vietoris seam space of dimension
`c(U intersection V)-c(U)-c(V)+c(G)`. The `K(2,4)` theta overlap has zero seam,
so its 27-value fiber product remains exact. A four-cycle split into two paths
has one missing seam trit, proving that ordinary local homology is not a
cosheaf on arbitrary covers. The correct global object is the full `H^1`
restriction ledger, or an equivalent derived Cech/chain ledger carrying seam
data. This kinematic form and minimum capacity are derived; adopting the
all-causet closure-copy publication law remains conditional.

The sharp-publication classification then removes freedom from the mechanism
without hiding the trigger. Nondemolition makes every pure dilation blockwise,
`V|h>=|h>|phi_h>`. A perfectly distinguishable public pointer forces the
`|phi_h>` to be orthogonal, so tracing it uniquely gives the `H^1`-basis
dephasing conditional expectation. At minimum capacity the dilation is the
controlled copy up to a pointer unitary and sector phases; strict affine
record covariance removes nonconstant phases. Relative to an already public
parent, a rank-`r` birth needs exactly `r` fresh pointer trits.

Probability-level Bell locality is not enough to make the implementation
local: an outcome-dependent spectator unitary has the same sharp effects
`|h><h| tensor I` while disturbing the spectator. Channel-level spectator
locality is therefore the load-bearing condition. Conversely, the natural
identity/no-record channel preserves every coherence and satisfies the weaker
kinematic principles. Thus a sharp public fact, **if it exists**, has a forced
channel and minimal implementation; whether it exists is still the single
publication-trigger bridge.

The direct trigger test is negative on the first causet where Wilson memory
actually exists. Across four positive CSG families and the existing
full-support public-Weyl leaf, the conditional state of every newly produced
reader fragment is identical for all nine `h` values. One or two disjoint
fragments therefore have zero trace distance and zero Holevo information,
while the coherent source retains off-diagonal `1/9` exactly.

Allowing each alleged reader to include the original cycle makes `h` perfectly
accessible, but the two fragments then overlap on the same source system; this
is shared access, not redundant record creation. The free Wilson cap response
does leak `0.0531631` nats into one binary geometry record, but it distinguishes
only zero from the eight nonzero sectors and its coupling is not selected by
CSG. Hence current append dynamics realize the coherent/no-publication branch.
The sharp closure-copy branch remains an additional law or state/boundary
condition, not an emergent consequence of the existing kernel.

That finite negative now has an all-depth explanation.  The complete bare
append/archive channel factors as `I_h tensor Phi`, and this form is closed
under composition, adaptive public histories, mixtures, and disjoint
refoliations.  If the cut initially contains no `h` record outside the source,
no newly created disjoint fragment can ever acquire one and the reduced source
cannot dephase.  Existing correlations may be transported, but that is not
record genesis.  The hypothesis is deliberately channel-level: equal visible
growth probabilities would be too weak, because an `h`-controlled hidden phase
can leave those probabilities unchanged while depositing `ln(3)` nats in an
environment.  Thus a larger scan of the unchanged dynamics is closed; a
publication requires an explicitly `h`-dependent law, an `h`-correlated
boundary state, or shared access to the original source.

The fresh-cycle discriminator resolves what “boundary state” means in that
trilemma.  The theta top birth creates a new `F3^2` holonomy after a tree cut.
For a causally prepared cut state, complete `h'`-blind archive reset followed
by any `h'`-blind process leaves zero future record information, whereas
closure-copy produces `ln(9)` and dephases the source.  This separates an
ongoing publication law from transport of primordial records available at the
cut.  A whole-history projective `Omega` is more general: explicit independent
and common-latent towers place `ln(9)` directly in every future `(h',R)` pair
and are projectively consistent at all depths.  They match the law passively
but do not define a causal channel.  Surgical `do(R=0)` leaves `h'` uniform,
while boundary conditioning on `R=0` selects one holonomy, an exact marginal
TV of `8/9`.  Thus the remaining fork is causal process-state semantics versus
final-boundary reconditioning, not merely two parameterizations of one
initial density matrix.

The causal-comb gate then finds that final-boundary correlations are not
automatically noncausal.  A hidden cosmological `lambda` gives a normalized
comb with `h=R=lambda`; conditional on `lambda`, `I(h:R|lambda)=0`, and every
visible pointer intervention sees exactly the same process as a fresh
joint-birth law.  The distinction is a resource allocation.  Deterministic
primordial memory of dimension `D` can carry at most `ln D` sequence entropy,
so `N` independent sharp `F3^2` publications require `D>=9^N`.  Fixed
nine-state memory survives all depths only with maximal cross-cycle mutual
information; the displayed tower makes all closures equal.  Alternatively a
closure transition can generate each new `h/R` pair.  This joint-birth
presentation is a new birth-time escape from the durable-input premise of
`I_h tensor Phi`, not a violation of that theorem.  Hence finite primordial
information plus positive ongoing fact entropy forces generative capacity
into the law, while a pure state account remains possible only with an
unbounded boundary tape or detectable long-range constraints.

## Exact-sum coarse graining does not select the coherent state

The new D43 channel theorem closes a recurring ambiguity.  Any deterministic
CPTP operation that maps two decoration labels `(x,y)` exactly to `x+y` has a
Stinespring record for every microscopic decomposition.  Records within one
sum fiber are orthogonal, so the environment has dimension at least `|G|` and
the coarse output diagonal is always the classical convolution.  A pure output
occurs exactly when the conditional environment vectors associated with every
sum are collinear.  This is an alignment between law and state, not a
consequence of addition.

D44 then exhausts the full translation-covariant channel cone for the
`F3^2` finite-heat blocking cell.  Finite Bochner theory makes the cone a
product of nine 8-simplices with `9^9` extreme points.  All nine relative
Fourier sectors of finite heat are nonzero, their normalized magnitude
profiles have rank four, their smallest character-alignment defect is
`0.732636161568`, and every covariant exact-sum output obeys

```text
purity <= 0.922460661278 < 1.
```

Thus no untested covariant environment kernel can derive a pure coarse state
from finite heat.  Coherent Haar is an exceptional permitted ray because its
eight nontrivial relative Fourier sectors vanish, but neither exact sum nor
covariance selects it.  The earlier conditional coherent blocking result is
therefore correctly classified as a completed-boundary/selected outcome, not
as trace-preserving RG.  See
`covariant_exact_sum_channel_purity_theorem.md` and
`support_full_covariant_pure_output_feasibility_gate_result.md`.

## All-causet state: carrier solved, process assembly narrowed

D45 supplies the first literal all-finite-causet state section.  Once the
trivial coherent-character/Haar ray is chosen, tensoring it over the immutable
Hasse edges is projective under maximal append, invariant under causet
automorphisms, and exactly covariant on independent-birth refoliation squares.
Its nonzero linear cycle reads are Haar, so `t=1/3`, `r=1` and the compatibility
cone becomes `0<q0<1`.

The construction also exposes why “put every register into one pure state and
partially trace” was too crude.  If a recomputed full incidence view is copied
orthogonally and then forgotten, the old coherent archive is dephased by

```text
D = 1-9^(-rank_F3 B_+).
```

The view-aware restriction that uncomputes the child view, traces new archive
factors, and recomputes the parent view is CPTP and composes exactly.  Thus the
correct all-causet object is a state/process with named restriction channels.
This closes the immutable archive and deterministic views after the state ray
is supplied.  It does not select that ray or yet assemble stochastic payload
instruments, completed-boundary outcomes, and actual durable measurement
records.  See `all_causet_edge_haar_state_process_theorem.md` and
`support_all_causet_edge_haar_state_gate_result.md`.

## First stochastic publication layer

C51 attaches the unique sharp faithful publication instrument to the minimal
rank-one diamond closure.  On the D45 edge-Haar state its nine gauge-invariant
holonomy outcomes have probability `1/9`.  Outcome cylinders marginalize to
the prior geometry weight, disjoint durable spectators are unchanged, and two
edge-disjoint closures commute on all 81 branches.

Unread publication correctly dephases the old relative mode by trace distance
`8/9`.  Jointly uncomputing the pointer restores the counterfactual unmeasured
parent but erases the fact.  A pointer-local `do(R=0)` instead leaves holonomy
Haar, whereas conditioning on `R=0` selects zero; their TV distance is `8/9`.
The conditional generative process therefore has well-defined intervention
semantics and needs no terminal cap.  Its publication trigger is nevertheless
new law data.  Overlapping/contextual closure instruments and the remaining
payload/cap sectors are still open.  See
`rank_one_closure_publication_process_theorem.md` and
`support_rank_one_closure_publication_process_gate_result.md`.

## Assembly scope audit

`geometry_effect_assembly_audit.md` separates three different achievements:
D53's formally central-sector-controlled normalized family, C56's complete
remembered-base two-slot instrument, and C64's causally located serial
feedback example. No source identifies all three as one autonomous family on
successive actual decorated parents. D53's spectator checks are conditioned
on its sector, and do not establish every-newborn causal access or the
sector-forgotten Bell identity. Retained context, restricted support and joint
regional instruments remain admissible interpretations when explicitly
specified. This is an assembly and scope audit, not a new law-selection
theorem; it adds no derived-claim count.

An experimental completion is now specified in
`c64_pending_context_process_specification.md`: a supplied located mark,
single prepared arm and live-memory owner, retry while pending, then
identity transport after joining. Its complete successor maps give
telescoping cylinder normalization. This closes one explicitly conditional
single-question protocol, not the combined all-causet programme; question
creation/allocation and a general scheduler remain open. It is not adopted
and adds no prediction ID or source-certificate count.

## Prediction classification

The model now has a dependency passport for every major claim:

| id | status | observable | prediction |
|---|---|---|---|
| D1 | `derived_contract` | reachable public vertex record | q lies in Im(B_+); a legal edge change shifts both endpoint registers with the same sign |
| D2 | `derived_contract` | disjoint decorated transaction odds/channel | register-disjoint operations commute and unread ancestry tensors with identity |
| D3 | `derived_contract` | retired incidence/homology record | retirement changes active status but preserves the full archive, incidence register, and H1 memory |
| D4 | `derived_contract` | regional all-survival amplitude | bracket independence forces c(g,h)=a(g)a(h)/a(g+h) |
| D5 | `derived_contract` | active mass process | a positive retirement floor gives positive recurrence and prevents active-front gelation |
| D6 | `derived_finite_support` | comparison of legal birth orders | Weyl interchangers are isometric/covariant and triple overlap requires the certified pentagon associator |
| D7 | `derived_finite_support` | fine retained-record geometry histories | the normalized retained-record measure has zero fine-history interference |
| D8 | `derived_contract` | parallel-top projective state space | states are de Finetti mixtures; covariance/projectivity do not select x/q |
| D9 | `derived_finite_support` | completed-boundary comparison of nonisomorphic internal causal geometries | for tau>0 the selected cap has shape cross entry 3 tau/16, while the complete unread instrument restores the classical CSG diagonal |
| D10 | `derived_finite_support` | charge dynamics on the law/state equality face | the unique zero-retirement pair is self-destroying and the tested finite-K chains retain one recurrent class and positive stationary retirement |
| D11 | `derived_finite_support` | overlapping completed-region cap law on the decorated union carrier | the 216-state decoration/associator representation commutes with both sharp cap folds, so it selects neither causal order nor unsharpness eta |
| D12 | `derived_finite_support` | three-region cyclic contextual cap net | a branch-resolved S3-covariant global instrument exists, while the canonical pair laws extend at eta=0.8 but have a balanced PSD nonextension witness at their maximal pairwise strength |
| D13 | `derived_finite_support` | canonical three-cap cyclic compatibility threshold | the maximal parent-POVM strength is eta_c=0.819630042192..., the unique root in (0.8,0.82) of the certified quartic, leaving gap 0.027974193801 below pairwise compatibility |
| D14 | `derived_finite_support` | two three-cap observer cycles with a literal shared pair | shared pair effects agree, but maximal triple parents have no four-cap parent; a shared pair scheduler restores S4-covariant descent at effective eta=0.433771744568 |
| D15 | `derived_finite_support` | optimal S4-covariant four-cap completion of all six canonical pair laws | eta4 lies in [0.847015537132,0.847025537132), so the certified finite sequence satisfies eta2>eta3>eta4; the scheduler value 0.433771744568 is only a conservative lower bound |
| D16 | `derived_finite_support` | nested S5-covariant pair-through-quintuple resolution profile | on one eight-position carrier the connected canonical branch has eta2>eta3>eta4>eta5, with eta3 in [0.86724836,0.86724851), eta4 in [0.86723002,0.86723008), and eta5 in [0.86722972,0.86722984); this finite profile is not a globally monotone noise family |
| D17 | `derived_finite_support` | global compatibility of the pointwise canonical pair-law family as eta varies | at n=10 positive parents exist at eta=0.5 and 0.9 while a strictly PSD balanced dual excludes eta=0.8; independent output blurring fails to reproduce the canonical middle pair operator by an exact span-supported term |
| D18 | `derived_finite_support` | postprocessing-closed observer resolution and adjacent native-carrier descent | a positive eta=0.9 parent generates exact eta=0.8 and 0.6 resolution families whose stochastic channels form a semigroup and commute with every tested context restriction; the minimal S_n-equivariant unital CP comparison repairs singles exactly but has a nonzero pair defect at finite n, decreasing monotonically through n=220 with fitted tail power -1.942484 |
| D19 | `derived_contract` | invariant native-carrier pair defect under the minimal independent comparison map | the defect is exactly Delta C_n=d_plus P_plus+d_minus P_minus with no complement component, and n^2(d_plus,d_minus) tends to (e^2(2E-1)/E,-3e^2/E) |
| D20 | `derived_finite_support` | correlated spectator-local native-carrier observer descent | at 10-to-9 a strict 270-variable permutation-covariant stochastic kernel cancels the pair defect, descends all singles and pairs, and has spectator-independent retained marginals through every order, while the corrected full parent remains positive |
| D21 | `derived_finite_support` | successive changing-carrier observer composition | strict correlated 10-to-9 and 9-to-8 kernels compose to a positive spectator-local direct 10-to-8 kernel; deleting the two discarded caps in either order gives the same complete eight-cap parent |
| D22 | `derived_finite_support` | three-step changing-carrier observer composition | the inherited 8-to-7 kernel is strict and spectator-local; the complete 10-to-9-to-8-to-7 parent agrees with its direct composite and an alternate cap-deletion order |
| D23 | `derived_contract` | infinite-depth resolution under canonical native-law re-anchoring | the conditional z_pp<=1 bound forces r_n<=1-kcrit/n+o(1/n), with kcrit=(1+s)(h+s)/(2h)>0, so the product of adjacent sharpness ratios and the infinite-depth resolution vanish |
| D24 | `derived_contract` | all-depth equiangular cap-frame record and its binary context reads | F_i=lambda(n+2)/(n+3)P_i plus a null effect is a positive permutation-covariant POVM for every n>=3; retained outcomes descend exactly, deleted outcomes merge into null, and binary reads have eta_n=t_n/(2-t_n) with positive limit lambda/(2-lambda) |
| D25 | `derived_finite_support` | strict same-carrier CP-instrument naturality for the frame observer | on the 4-to-3 square all retained rank-one cap operations admit one all-deletion lift, but at lambda=1 the simultaneous deleted-cap/null branch has no same-carrier CP lift; the relaxed 116-variable linear system has full rank and residual 0.0596252 |
| D26 | `derived_contract` | provenance-retaining quantum archive lift of the frame observer | grouping W_m C_p^* by public outcomes while retaining the original outcome and high carrier gives an isometric CP dilation with block Grams F_k^(n); deletion-path interchangers obey the cocycle on the realized Stinespring image |
| D27 | `derived_contract` | mixed action of frame-archive and Weyl/associator coherence | their certified external tensor product closes exactly, but full S_n naturality leaves only scalar carrier actions preserving every cap effect and a trivial outcome centralizer; no nonfactorizing mixed action is supplied without an oriented/colored cap bridge |
| S1 | `state_dependent` | one-cycle zero-flux probability and hazard contrast | p0=t and x/q=(1-t)/(2t) are supplied by Omega |
| S2 | `state_dependent` | multi-cycle correlations | Lambda controls persistent correlations invisible to one-cycle marginals |
| S3 | `state_dependent` | decorated retirement probabilities | survival values are (q0,r q0,r^2 q0) inside the law/state compatibility cone |
| S4 | `state_dependent` | history-order interference visibility | tau controls recorded versus coherent comparison on certified completed regions |
| S5 | `state_dependent` | finite payload orbit frequencies | mu supplies the invariant carrier-orbit masses |
| S6 | `state_dependent` | long-run active geometry and record activity | state-sensitive retirement/record sectors can change stationary active-front statistics |
| C1 | `conditional_extension` | one-cycle state under Haar/maximum record entropy | p0=1/3 and x/q=1 |
| C2 | `conditional_extension` | closed winding response | faithful winding uses the reflection-conjugate k=+/-1 doublet |
| C3 | `conditional_extension` | classical causal-set distribution | transitive percolation gives P(C->C+x)=p^m(1-p)^(|C|-varpi) |
| C4 | `conditional_extension` | all-depth observer resolution under pure functorial inheritance | independent binary descent with r_n=1-2/(n+3)^2 is stochastic, covariant, spectator-local, and composable, with infinite resolution factor Gamma(6)^2/[Gamma(6-sqrt(2))Gamma(6+sqrt(2))]=0.6930217034 |
| C5 | `conditional_extension` | oriented-doublet frame/Weyl bridge and its mixed associator coherence | once support orientation is explicitly identified with cyclic three-cap order, the conjugate doublet gives a reflection-covariant nonfactorizing cap action that survives orientation averaging and closes both ordinary Weyl hexagons; the certified type-III associator nevertheless obstructs both mixed hexagons by exactly sqrt(3) |
| C6 | `conditional_extension` | append-like module action of decorated histories on the oriented cap archive | after retaining an orthogonal three-state archive orbit X=G/ker(g_F), an explicit module associator absorbs the type-III defect: all 118098 module pentagons close exactly, reflection and cap covariance pass, and the prior nonfactorizing bridge is recovered; the strict and same-carrier controls remain obstructed |
| C7 | `conditional_extension` | null-complete deletion-natural frame instrument carrying the archive module orbit | with the Z3 module label and retained-triple context kept in the archive, every public branch including null and all 432 deletion paths from four through six caps are isometric, effect-correct, action-covariant, and module-associator natural below 5.6e-15; one context-free four-cap action remains impossible even as an arbitrary linear module/carrier map, with best relative residual 0.594089 |
| C8 | `conditional_extension` | overlap descent of the provenance-resolved oriented-triple module contexts | forced shared-pair maps have nontrivial holonomy in 84 of 154 finite triangle cells, rejecting strict gluing, but the holonomy is invisible on literal common public effects and its higher interchangers obey tetrahedron coherence below 1.0e-15; the exact S3 representation and 4/5/6-label cell bounds extend this higher descent to every finite n |
| C9 | `conditional_extension` | intrinsic context nerve of an arbitrary finite completed causet | taking the maximal antichain and the intersection nerve of its causal shadows gives a relabeling-covariant context complex on every finite causet, and the C8 module pseudofunctor restricts to it below 1.6e-15; equal bare four-cap boundaries can carry four versus two triple contexts, whereas nonisomorphic fillings with equal causal-shadow nerves receive identical module descent data |
| C10 | `conditional_extension` | decorated filling comparison at fixed causal-shadow context nerve | two nonisomorphic seven-event fillings with the same complete Q_shadow, ten Hasse edges, boundary-incidence fiber size 729, and H1(F3) dimension four have different boundary-invisible isotropy actions: their fixed cycle dimensions are four and one; the complete 128-by-16 all-lifts intertwiner system has nullity one but maximum map rank one, so no invertible additive archive-faithful comparison exists through the plain nerve |
| C11 | `conditional_extension` | stacky invariant sector and common decorated boundary evaluation | retaining boundary-invisible isotropy gives invariant Hilbert dimensions 81 and 42 and crossed-product center dimensions 81 and 45, excluding Morita equivalence; nevertheless the unique projective rank-one all-lifts quotient maps each F3^4 cycle space onto one common F3 coordinate with 27-label fibers and exact translation/boundary covariance, while every positive filling weight 0<=w<=1 defines a valid comparison and remains unselected |
| C12 | `conditional_extension` | three-filling stack descent and gauge-invariant comparison holonomy | three pairwise-nonisomorphic seven-event fillings at one complete Q_shadow share one global F3 coordinate: the two unique rank-one legs through the 4-4-2 filling pin it, while the richer direct 4-3-3 comparison has nullity four, maximum rank two, and nine projective maps inducing that same quotient; pairwise CP comparisons allow arbitrary edge phases, but one global filling-evaluation state forces the Bargmann loop phase to zero, with a 2pi/3 control obstructed by residual sqrt(3) |
| C13 | `conditional_extension` | complete fixed-shadow filling census and public comparison-path descent | the C12 triangle exhausts the entire seven-event, three-interior/four-cap, ten-edge complete-shadow support class: 16 raw support multisets form exactly three relabeling classes of orbit sizes 4,6,6; all six ordered pairs contain quotient-compatible maps, and all 74 compatible two-step paths plus 108 three-object loops are flat on the common qutrit; although only 56 arbitrary path composites equal a direct normalized lift, exactly one of all 243 global direct-lift sections closes all six distinct-object triangles, so cross-context coherence uniquely selects the comparison law while the full positive two-simplex of filling weights remains unselected |
| C14 | `conditional_extension` | natural split-idempotent completion of the common qutrit sector | the unique C13 section factors algebraically as L_ij=s_j q_i with q_i s_i=1 and rank-one idempotents e_i=s_i q_i; the order-4 and order-8 filling automorphism representations split equivariantly over F3, but the duplicate filling has automorphism order 12 and zero equivariant sections among all 81 candidates, rejecting a natural retract of the bare characteristic-three archive module; on the orthonormal complex 81-label carriers, uniform-fiber adjoints give covariant rank-three projectors and strict partial isometries through one common qutrit below 1.4e-17 |
| C15 | `conditional_extension` | decoration-characteristic selection by cross-filling isotropy | rebuilding the complete fixed-support comparison problem over F2,F3,F5,F7 gives three distinct regimes: F2 loses unique rank-one anchoring; F5 and F7 retain a unique shared-boundary strict section (one among 3125 and 16807 choices) but its duplicate-filling coordinate is not a character of the full isotropy group; only F3 yields a full-symmetry one-dimensional quotient, while characteristic three simultaneously makes that quotient nonsplit, after which the complex counting-Hilbert carrier restores a natural qutrit retract with zero combinatorial covariance failures |
| C16 | `conditional_extension` | isotropy-matched modular quotient family | in the generalized three-filling family with m+1 caps and duplicate S_m isotropy, the one-dimensional conjecture is replaced by a rank-(m-2) law: the two odd diagonal discovery points m=3 over F3 and m=5 over F5 have full-isotropy quotient dimensions one and three, respectively, with zero equivariant finite-field sections; uniform-fiber complex completion gives retract dimensions 3 and 125, while the scanned odd off-diagonal fields retain comparison rank but fail kernel invariance under full isotropy |
| C17 | `conditional_extension` | isotropy-divisibility modular quotient theorem | on the declared generalized duplicate/bridge support family, for any finite field of odd characteristic p with p not dividing m-1, the nonzero all-lifts comparison is unique up to scale and has rank m-2; its kernel descends under the full S_m isotropy exactly when the characteristic divides m, and on that locus the quotient is nonsplit; the direct even/composite control m=6 over F3 has quotient dimension four, zero equivariant sections, and an 81-dimensional complex Hilbert retract |
| C18 | `conditional_extension` | append composition of the modular public quotient | on the F3 divisibility chain m=3,6,9, durable augmentation-archive zero-extension is strictly associative, but the public quotients W_m=A_m/<1> do not form an autonomous append tower: deterministic W3-to-W6 descent fails because the discarded constant becomes a nonzero relative class; uniform new-archive completion is representative-independent and block-covariant but the sequential 3-to-6-to-9 state has overlap squared 1/3 with the direct 3-to-9 state, exactly one missing F3 bridge register; retaining the archive and delaying the contextual W_m read restores path independence |
| C19 | `conditional_extension` | minimal future-sufficient provenance-augmented comparison state | within the declared F3 divisibility family, E_m=A_m is the unique minimal linear state sufficient for every later public W_M read: q_M after zero-extension is injective on A_m, so every sufficient compression must retain all 3^(m-1) labels, exactly one provenance trit beyond W_m; E_m append is strictly associative and induces counting-Hilbert isometries; a three-dimensional minimal Stinespring environment realizes the public read, but S_m acts on public and provenance coordinates through a nontrivial skew-product cocycle with stabilizer holonomy rather than an equivariantly split tensor factor |
| C20 | `conditional_extension` | one-event provenance-resolved comparison-state growth tower | the declared F3 support chain m=3-to-4-to-5-to-6 admits legal single-maximal-event births and a branch-complete pseudonatural Hilbert tower: each birth adds three immutable Hasse edges and one E_m trit; the resonant first step rejects an independent S3-factorized newborn because its required fixed-point character is (3,3,1), while anchor charts give bijective one-event unitaries, exact skew isotropy, and cocycle-coherent chart interchangers; all six orders of three spacelike births agree on the final E6 state for all 243 old-state/newborn inputs, with exact reverse deletion and spectator locality; E4 and E5 retain provenance between the public W3 and W6 interfaces |
| C21 | `conditional_extension` | newborn-trit amplitude classification on the one-event tower | strict S3-covariant exact-recovery preparation from E3 alone permits only the zero provenance branch, so nontrivial birth requires a provenance-resolved joint branch state; with the additional fresh-product assumption, all-six-order refoliation forces one shared projective ray [alpha] in CP2 but does not select it; register-aware Bell locality does not imply that assumption and permits shared-past correlated states in Sym^3(C^3), of dimension 10; reflection leaves the probability segment (r,(1-r)/2,(1-r)/2), with Haar r=1/3 only a conditional entropy choice; a common CSG precursor scalar cannot select the conditional decoration ray |
| C22 | `conditional_extension` | holonomy-provenance Fourier restriction of the cosmological state | the certified F3 holonomy row X and minimal comparison state E3=A3 are not equivariantly identical classical label registers—there are zero equivariant linear label bijections and their common fixed-label counts are one versus three—but their counting-Hilbert permutation characters agree and they admit an essentially unique perfect equivariant pairing: 18 matrix presentations reduce modulo constant-functional gauge to two scalar-conjugate pairings; the resulting Fourier transform is unitary and equivariant; conditional on Omega being diagonal in the conserved-holonomy basis and this pairing extending to the one-event E4 dual, every provenance-label and newborn-label Born probability is Haar, while the holonomy parameter survives in off-diagonal coherence/purity, joint iid/common-latent extensions retain an exact 5/8 ambiguity at p0=1/2, and reflection-even Haar amplitude phases remain unselected |
| C23 | `conditional_extension` | Fourier-dual naturality of the one-event comparison-state tower | for E_m=A_m on the named F3 chain m=3,4,5,6, the character dual E_m^*=F3^m/<1> and every actual anchor append J_a force the pullback chart [y] to ([y_old],y_new-y_anchor); the evaluation pairing factorizes exactly into old plus newborn terms for every label and anchor; the Fourier transforms are unitary, primal/dual skew symmetry actions are contragredient, dual chart interchangers obey the strict cocycle, and all six orders give the same E3^* times (F3^*)^3 endpoint with exact pairing factorization on all 243-by-243 endpoint labels; Fourier naturality turns dual marginalization into primal partial trace, so conditional on dual-diagonal Omega and counting-Hilbert evaluation every newborn provenance Born distribution is exactly Haar, while the reduced density matrix, purity, one of three orthogonal pure Haar Fourier rays, phases, and correlations remain state data |
| D28 | `derived_finite_support` | durable-record, conservation, and superselection status of dual diagonality | on the certified qutrit holonomy/provenance carrier, neither conservation nor immutable identity archive transport nor coherent orthogonal record copying forces the global state to be character diagonal: a copied coherent record retains purity one, order-one off-diagonals, and an exact logical phase read; the clock and shift generate all of M3 with scalar center, so the full Fourier/Weyl comparison algebra has no intrinsic record-sector superselection; restricting to the diagonal record algebra, phase twirling, or actually publishing/tracing the record are additional operations, and the last produces exact dephasing; consequently equal holonomy record probabilities can give delta versus Haar provenance probabilities before a read, while the named sequence actual holonomy read then conjugate Fourier provenance read gives Haar exactly |
| D29 | `derived_finite_support` | whether completed cap contraction itself publishes the holonomy record | across all 60 certified cap effects, all nine F3^2 durable records, and all 48 GL(2,3) record charts, every pointwise classical-record kernel admits both a strongly positive covariant coherent Gram completion with nonzero h-not-equal-h' blocks and a strongly positive covariant direct-sum completion with zero cross-record blocks; the two completions agree on every certified diagonal block and induce the same cap POVM E_a tensor I_h; correspondingly the cap-only Lueder instrument leaves a coherent archive unchanged with off-diagonal 1/9 and Fourier Haar defect 8/9, whereas adding the named trace-preserving publication expectation Delta_h dephases exactly and makes the F3^2 Fourier distribution uniform, with either one-coordinate marginal exactly (1/3,1/3,1/3) |
| D30 | `derived_finite_support` | algebraic and probabilistic relation between the internal public Weyl record H and conserved incidence holonomy h | the nine-valued public H and regional holonomy h carry the same S3 fixed-label character (9,3,3,3,3,3); exhausting all 81 linear 2-by-2 maps gives exactly three intertwiners, of ranks zero,two,two, with the invertible maps B=[[1,1],[0,1]] and -B, so every nonzero equivariant additive identification is unique up to charge conjugation and transports the certified Fourier pairing with zero equivariance defect; nevertheless the locked uniform joint law h=B H and the independent uniform joint law are both S3 invariant, fixed by additive convolution, and have identical certified marginals, while their mutual informations are log2(9) and zero respectively; existing marginal symmetry and composition laws therefore do not identify the two physical records |
| C24 | `conditional_extension` | internal-observer provenance statistics after public-H broadcast | conditional on the single discrete locked-identification bridge h=plus-or-minus B H, the already-certified repeatable disjoint-reader broadcast of public H is also an actual holonomy publication: it dephases h exactly and the transported conjugate provenance Fourier read is Haar; without the locked bridge an independent public-H broadcast leaves holonomy off-diagonal 1/9 and has Fourier Haar defect 8/9 |
| D31 | `derived_finite_support` | dynamical realizability of the public-H/holonomy lock at births, isolated theta closure, and the first overlap | on every tree prefix of the five-event theta the cycle rank and holonomy are zero, so an invertible eventwise h=B H lock forces every public increment to zero; the certified interior Weyl leaf instead has full nine-outcome support and nonzero-increment probability 0.7123258661, rejecting the strict local square; at the intrinsic final-top closure, where rank two appears, the controlled copy W|h>=|h>|H=h> is isometric, exactly S3/refoliation covariant, disjoint-reader compatible, connected-boundary-neutral-spectator local, and dephases after a reader trace; on K(2,4), however, overlapping chart records (a,b) and (b,c) form a 27-value fiber product, while one fixed H9 equals both on only 3 of 27 sectors, so globalization requires a closure-indexed growing public homology ledger |
| D32 | `derived_contract` | minimum capacity, chart covariance, sequential composition, overlap descent, and spectator locality of a general public holonomy ledger | for every finite one-vertex Hasse-graph birth over F3, if d new edges meet s parent components then the cycle-rank jump is r=d-s; restriction H^1(child)->H^1(parent) is surjective with 3^r-element fibers, so exactly r trits of extension capacity are necessary and sufficient, but the fiber is an affine torsor with no canonical named tensor coordinates; the full H^1 class with restriction maps is basis covariant and refoliation safe; for a cover G=U union V the compatible local H^1 fiber product misses the Mayer-Vietoris seam space of dimension c(U intersection V)-c(U)-c(V)+c(G), so ordinary local H^1 is not a cosheaf on arbitrary covers, while full H^1 or an equivalent derived Cech/chain ledger including seam data globalizes; connected acyclic attachments split and support Bell-local E tensor I reads |
| D33 | `derived_contract` | uniqueness and minimum apparatus of a sharp faithful nondemolition public holonomy measurement | for every finite H^1 record set, conditional on a sharp faithful nondemolition public record existing, tracing the pointer uniquely gives the H^1-basis dephasing conditional expectation; a minimum-capacity pure Stinespring dilation is the controlled copy up to a pointer unitary and sector phases, and strict affine record covariance removes nonconstant phases; relative to a retained parent record, a rank-r extension requires and admits exactly r fresh pointer trits; full publication absorbs every earlier coarse pinching and is refoliation safe; probability-level Bell-local effects do not exclude outcome-dependent spectator unitaries, so channel-level spectator locality is required for local implementation uniqueness; the natural local identity/no-record channel and unfaithful partial records prove that these axioms do not force publication to occur |
| D34 | `derived_finite_support` | whether existing append dynamics redundantly broadcast Wilson holonomy into disjoint future fragments | on the first six-event cycle-supporting chain/V common future, bare CSG geometry for all four certified positive coupling families and the existing full-support public-Weyl leaf have conditional new-fragment states identical for all nine Wilson h values; one or two disjoint new fragments therefore have zero trace distance and zero Holevo information about h, while an initially coherent h source retains off-diagonal 1/9 rather than dephasing; descendants containing the original cycle in their shared causal past can query h perfectly, but this is shared source access rather than redundant record creation; the free p(0)=3/4,p(h!=0)=1/4 Wilson response creates only 0.0531631 nats in one cap and can asymptotically distinguish only the zero/nonzero orbit with ceiling 0.3488321 nats, not the full ln(9), and that coupling is not selected by CSG |
| D35 | `derived_contract` | all-depth genesis of a public holonomy record under holonomy-blind append dynamics | for every finite adaptive depth, if the complete outcome-resolved append channel, including hidden archives and phases, factors as I_h tensor Phi and the initial non-holonomy archive contains no h record, every newly produced disjoint fragment remains identical for all h, has zero Holevo information and trace distance, and the reduced h source is unchanged; mixtures, public-history adaptation, and disjoint refoliations preserve this factorization, while pre-existing h correlations can only be transported by data processing and a fragment sharing the original source is access rather than genesis; equal visible transition probabilities are insufficient, because an h-dependent hidden controlled phase can preserve all coarse probabilities while creating ln(3) nats and dephasing h; the current bare CSG plus public-Weyl leaf satisfies the stronger channel factorization, so no larger scan of that unchanged dynamics can publish holonomy |
| D36 | `derived_contract` | fresh-cycle discrimination of publication law, transported cut-state record, and whole-history boundary correlation | the final theta birth raises cycle rank from zero to two and creates a nine-valued F3^2 holonomy h'; after a complete h'-blind reset of the current archive, every causal h'-blind read has zero information about h', whereas controlled closure-copy has I(h':R)=ln(9) and dephases a coherent source; an accessible common-latent cut record also carries ln(9) but reset removes it, proving that fresh closure distinguishes a new law from transport through the current cut; it does not distinguish the law by passive statistics from every global state, because explicit independent-pair and common-latent whole-history Omega towers are projectively consistent, exchangeable, affine-F3^2 covariant, and give every future pair ln(9) without defining a causal channel; surgical do(R=0) preserves the uniform h' marginal while boundary conditioning on R=0 selects h'=0, an exact TV difference 8/9, so projectivity alone supplies no intervention rule |
| D37 | `derived_contract` | causal-comb realizability and primordial-memory cost of repeated fresh holonomy publication | the visible sharp-publication comb P(h,R|x)=delta_(R,h)/9 is causally normalized and independent of every visible pointer intervention x; it has two exactly identical visible realizations, a generative joint birth of h and R and a causal hidden-tape model h=R=lambda with I(h:R|lambda)=0, so visible resets do not distinguish law from inaccessible cosmological common cause and the diagonal global-Omega tower does admit a causal realization; the equivalence has an exact resource price: if N independent uniform F3^2 holonomies are deterministic functions of D primordial states with no fresh generative transition, entropy forces D>=9^N, while a fixed nine-state full-support latent makes every pair maximally dependent with mutual information ln(9), the displayed identity tower having equality probability one versus 1/9 for independent closures; a coherent nine-dimensional tape can match one affine-covariant joint-birth isometry, but N independent coherent factors inherit dimension 9^N; therefore positive fresh-fact entropy rate requires an unbounded boundary tape or a closure transition that generates fresh correlated h/record pairs |
| D38 | `derived_contract` | all-rank composition, refoliation, and overlap descent of the conditional joint-birth publication instrument | for every finite surjective F3 holonomy restriction f:H_child->H_parent with rank jump r, the affine fiber f^{-1}(x) is an intrinsic 3^r-element pointer and every positive projectively compatible Omega disintegration defines an isometric joint birth; consecutive births compose by telescoping conditional weights and alternative spacelike orders are related by the canonical final-class archive interchanger, while flat endpoint-potential phases compose and a nonflat path phase obstructs refoliation; uniform counting amplitudes are one admissible case with fresh entropy r ln(3), not a consequence of coherence; for every cover G=U union V, retaining the Mayer-Vietoris seam of dimension s=c(U intersection V)-c(U)-c(V)+c(G) completes compatible local H1 data to an injective global ledger, with exact uniform conditional seam entropy s ln(3); the seam quantity is not yet certified as topological entanglement entropy, and neither the publication trigger nor Omega is selected |
| D39 | `derived_contract` | causal precursor geometry of replacement births in the bounded retirement process | the existing retirement contracts do not determine it: one newborn over two opaque singleton parents has three parent-exchange precursor orbits, two exchangeable newborns have seven, and a common-future requirement still leaves three retirement orbits; all 336 local survive/retire policy pairs commute on disjoint transactions, while the same survival mass update realizes ordering fractions 0,1/3,2/3 and heights one or two on the minimal witness; an induced block-union order is canonical only when the ambient causet is retained, because append-only growth cannot add relations between old events later, so the missing datum is the precursor down-set of each replacement event |
| D40 | `derived_contract` | intrinsic maximal-event working frontier under transitive-percolation CSG | if K_n is the number of maximal events after n births, then K_(n+1)=1+Binomial(K_n,1-p) exactly and K_n is a sum of independent Bernoulli((1-p)^j) variables; at fixed p its limiting mean is 1/p, its variance is (1-p)/[p(2-p)], and one old maximum retires per append on average without deleting any archived event; 12131 direct-selection transitions generate all 4824 naturally labelled six-event causets and 376292 disjoint append squares close exactly, while complete path weight p^(Hasse links)(1-p)^(incomparable pairs) proves DGC; on the independently tuned d=4 trajectory p(N)~(a log N+b)/N the frontier therefore grows as N/(a log N+b), divergent but subextensive; this ambient geometry coupling p is structurally inequivalent to the fixed-width pair-survival q0 |
| D41 | `derived_contract` | Bell-local and DGC-compatible diagonal state backreaction through durable endpoint types | for a finite durable type set with full-support newborn state mu, independently selecting old event x with probability p(a_x,b) and taking transitive closure gives normalized precursor weight mu(b) product_(x in Max(P))p(a_x,b) product_(y outside P)[1-p(a_y,b)]; matched-read Bell spectators cancel exactly, while the two-birth antichain proves DGC iff p(a,b)=p(b,a) on supported type pairs; the complete history weight is a final marked-causet function, product mu times endpoint factors on Hasse links and incomparable pairs; the maximal frontier becomes type-sensitive with E[K_a(n)]=mu_a[1-(1-r_a)^n]/r_a, r_a=sum_b mu_b p(a,b), so changing the diagonal cosmological type state changes geometry while stationary retirements still balance one per append; 160293 masks, 86751 marked five-event causets, 111573 DGC squares, and 59976 Bell comparisons pass exactly, and an asymmetric source-only control fails |
| D42 | `derived_finite_support` | realization of the symmetric endpoint kernel on the certified A3-to-A6 provenance tower | the named newborn provenance trit is invariant across 7614 anchor-chart comparisons and admits a nine-outcome permutation-covariant three-edge incidence refinement, with 19683 three-birth refinements commuting and marginalizing exactly; the raw no-peer-link cylinder and final E6 archive refoliate in all six orders, but the cylinder has probability only 109/576 because positive linked-cap outcomes carry 467/576 and change the minimal Hasse support from six edges/cycle rank two to four edges/cycle rank zero; locally renormalizing the fixed peer tower produces 162 order failures with maximum exact DGC defect 4/665, while the constant-kernel control has zero defect; analytically the equal/different two-peer normalization masses differ by (q_same-q_different)^2/3, so every nonconstant equality/difference kernel requires geometry-indexed provenance fibers rather than scalar restriction to this tower |
| D43 | `derived_contract` | environment record and output purity of a deterministic exact-sum coarse-graining channel | for every finite abelian decoration group G, any CPTP channel sending each basis pair ket(x,y) deterministically to ket(x+y) has a Stinespring form ket(x,y) -> ket(x+y) tensor e_(x,y) in which the card(G) decomposition records at every fixed sum are orthonormal; equivalently the channel is classified by a positive Gram matrix whose fixed-sum blocks are identities, so its minimum environment dimension is at least card(G), its output diagonal on every coherent input is the classical sum-fiber probability, and its output is pure exactly when the conditional environment vectors E_s=sum_q c_(s,q)e_(s,q) are all collinear; deterministic pure coarse states are therefore possible only through a joint input/environment alignment not selected by exact addition itself |
| D44 | `derived_finite_support` | whether any translation-covariant exact-sum environment can purify the finite F3^2 heat append state | on the certified F3^2 two-append block, every translation-covariant exact-sum Gram kernel has the Bochner form g(u,v)=sum_(k,l)w_(k,l)chi_k(u)chi_l(v), with w>=0 and sum_k w_(k,l)=1/9; hence the complete channel cone is a product of nine 8-simplices with 9^9 extreme points, and a pure output exists iff one sum-character shift per nonzero relative Fourier sector makes all sector vectors collinear; finite heat has all nine sectors nonzero, normalized magnitude-profile rank four, minimum alignment defect 0.732636161568 and cone-wide purity bound at most 0.922460661278, so no channel in the full covariant cone yields any pure coarse output; coherent Haar escapes because its eight nontrivial relative sectors vanish, but neither the state nor a unique mixed channel is selected |
| D45 | `derived_contract` | all-causet projectivity of the chosen coherent edge-Haar state and its deterministic materialized views | once the trivial coherent-character ray is supplied as cosmological state data, every finite causet C carries Omega_C=tensor_(e in E(C))|+><+|_e; maximal append preserves all old Hasse edges and factors the child carrier into parent and new-edge factors, every independent-birth square differs only by the newborn swap, and automorphisms permute equal factors, so the edge state is projective and DGC/refoliation covariant on all finite causets; its incidence pushforward is uniform on Im(B_+) and every nonzero linear cycle read is Haar, giving t=1/3, r=1 and compatibility 0<q0<1; however, orthogonally copying a recomputed full incidence view and then using bare partial trace dephases the old archive to purity 9^(-rank_F3 B_+) at trace distance 1-9^(-rank_F3 B_+), while increment-only reads have zero disturbance; for any deterministic archive view f_C, the channel that reversibly uncomputes the child view, traces the new edges and zeroed child view, prepares a parent view, and recomputes f_C is CPTP, projective and exactly composable on nested appends |
| D46 | `derived_contract` | selection of growth drive or branch measure by covariance, projectivity, stationarity, or maximum caliber | for every finite legal path set and positive reference R, hard-constraint maximum caliber uniquely returns R conditioned on that set, while moment constraints retain R, their observables and target moments as inputs; on the bare append DAG, fixed-horizon uniformity is DGC but fails projectivity first by TV 1/14, whereas uniform local choice among downsets is projective but fails DGC first through isomorphic probabilities 1/8 versus 1/6; two positive covariant horizon-five references give MaxCal outputs at TV 158707/617967, and the comparison-only transitive-percolation laws p=1/3 and p=2/3 are each normalized, projective and DGC yet differ by TV 13133/19683; moreover the fixed-carrier identity CPTP channel is a stationary no-growth counterexample and any conditional branch kernel leaves an arbitrary holding rate gamma(C), so update existence, event rate, branch selection and publication trigger are distinct dynamical inputs |
| D47 | `derived_contract` | whether the D45 decorated fibre selects append amplitudes, history interference, or future-conditioned route weights | for every normalized scalar append family a_f, the D45 lift W_f=a_f V_f preserves normalization, and on every independent-birth square its operator residual is exactly the base scalar residual because the Haar preparation maps commute up to the newborn swap; more generally A_f maps faithfully to A_f tensor V_f, preserving adjoints, sums, compositions and projective cocycles, so the decorated fibre neither selects nor repairs a base amplitude functor; all 3645 finite squares have zero extra residual while 3238 deliberate base defects remain unchanged, and two inequivalent positive amplitude laws both lift; a retained publication record instead changes the full decoherence functional by the positive Schur multiplier K(gamma,gamma')=<r_gamma'|r_gamma>, preserving every diagonal history weight while suppressing only distinguishable-record off-diagonals; a common fibre-blind future cap preserves normalized route weights, while path-sensitive will-have-been selection requires an added retained record and chosen boundary effect |
| D48 | `derived_contract` | global all-child extension of the C52 holonomy-controlled local geometry amplitude | relative to any strictly positive path-consistent reference kernel K, every positive deformation whose path Radon--Nikodym ratio depends only on endpoints has the Doob form K^F(C,D)=K(C,D)F(D)/F(C), and normalization is exactly harmonicity F(C)=sum_D K(C,D)F(D); directly forcing the C52 open-class totals p_zero=4/5 and p_nonzero=1/5 while renormalizing within all legal children passes normalization on 857 states and isolated-spectator odds but fails 186 of 576 refoliation squares in each holonomy sector, with maximum exact probability defect 48/3125; positive finite-terminal payoffs propagated backward repair normalization and every square exactly and reproduce C52 at a one-step cap, but their first-step laws vary with cap horizon by exact nonzero TVs 1/30 and 65/2082 in the zero sector and 8/165 and 5240/214269 in the nonzero sector; for the minimal horizon-independent potential F(C,h)=r_h^n_full(C), harmonicity forces r_h=1 because the full-precursor class has positive mass, so the only autonomous member of that ansatz is fibre blind |
| D49 | `derived_contract` | positive intrinsic martingales generated by newborn conserved F3^2 increments and their effect on geometry marginals | for independent Haar newborn cycle increments X_i, the compressed accumulated-holonomy chain has identical uniform rows and rank(I-P)=8, hence only constant harmonic functions; on the full retained archive GL(2,3) invariance gives the one-parameter strictly positive normalized likelihood family w_epsilon(x)=1+epsilon S(x), S(0)=8, S(x!=0)=-1, -1/8<epsilon<1, and M_n=product_i w_epsilon(X_i) is an exact martingale, but it is precisely the Radon--Nikodym derivative dQ_epsilon^n/dHaar^n for the alternative increment law Q_epsilon=Haar*w_epsilon and epsilon is not selected; histories with the same accumulated holonomy can have different M_n, so the archive is essential; if each geometry child has conditional increment-factor mean one, integrating any number of newborn increments leaves its probability exactly unchanged, as certified at TV zero for ranks 0,1,2, while branch-dependent means can shift geometry (example TV 1/10) only by inserting new coupling data |
| D50 | `derived_contract` | whether incidence conservation makes any legal undecorated maximal append lack a compatible edge-decoration extension | for every maximal append C->D with k new Hasse edges, old Hasse edges persist and E(D)=E(C) disjoint-union E_new, so restriction of the D45 F3^2 edge archive has the canonical fiber G^k of cardinality 9^k over every parent assignment and is surjective; the old-source rows of the new-star unsigned incidence matrix contain I_k, making the new-label to incidence-increment map injective; normalized Haar assigns the whole fiber conditional mass one independently of k, so neither support nor geometry probabilities change; even the optional stronger requirements of fixed old incidence or fixed naive total unsigned charge leave respectively one and 9^(k-1) extensions for k>0 (one for k=0), while a supplied nonzero newborn charge excludes the 408 isolated births in the 5231-transition census and raw cardinality shifts the diamond control by TV 92/177 only because those are additional state or measure choices |
| D51 | `derived_contract` | exhaustive origin of diagonal state-to-geometry backreaction in a finite-dimensional quantum growth instrument | every instrument branch with classical geometry outcome D has an effect E_D=Phi_D^dagger(I), with p(D|rho)=Tr(rho E_D), E_D positive and sum_D E_D=I; geometry probabilities are independent of the carrier state for every rho if and only if every E_D=k_D I, so summing conditionally normalized decoration refinements preserves the supplied geometry marginal; a branch is absent for every state exactly when E_D=0 and absent for a particular state exactly when supp(rho) lies in ker(E_D); within finite instrument dynamics, nontrivial diagonal backreaction must therefore enter through a primitive non-scalar law effect, state or resource support meeting effect kernels, or future/boundary conditioning, while coherent cross-geometry response lies before the classical-outcome reduction and a global-extension obstruction lies outside a single instrument context |
| C53 | `conditional_extension` | minimal state-resource access model coupling causal-cycle creation to geometry support | conditional on a finite initial capacity B, assign an append with precursor I the intrinsic cost ell=k-c, where k is the number of precursor maxima and c the number of connected components of the induced precursor Hasse graph; the durable total L(C)=sum_v ell(past(v)) is nonnegative, intrinsic and append additive, and the conserved resource R+L=B permits exactly L(C)<=B; this support is parent closed, isomorphism covariant, unchanged by an isolated spectator and identical on both arms of all 3645 independent-birth squares tested; at six events budgets B=0,1,2,3 retain respectively 3941,4682,4813,4823 of 4824 naturally labelled causets, so the resource gives a genuine hard support effect without a fibre weight |
| D52 | `derived_contract` | whether finite causal-cycle capacity alone narrows causal support toward a definite extended geometry class | for every event number n, both the n-antichain and n-chain have accumulated causal-cycle cost L=0, while their ordering fractions are respectively 0 and 1, heights 1 and n, and widths n and 1; hence even the strongest B=0 support retains the full extrema of these observables at every size and cannot alone force finite dimension, extended geometry, or manifoldlikeness; the filter is nevertheless nontrivial, excluding 29151 of 96428 naturally labelled seven-event causets at B=0, but uniform natural-label counting averages are diagnostic measure choices rather than predictions because C53 supplies no branch law |
| D53 | `derived_contract` | location of internal observers and the complete GL(2,3)-invariant diagonal geometry-effect cone readable from the completed-diamond public holonomy record | an internal observer is a causally supported carrier with a durable orthogonal record and the algebra of reads implementable in its causal future, not an external agent or distinguished event; for the public F3^2 diamond record, the GL-invariant diagonal algebra is span{P_zero,P_nonzero}, and all six children form five parent-automorphism orbits of sizes 1,1,1,1,2; every positive complete readable effect is E_i=a_i P_zero+b_i P_nonzero with sum_i |O_i|a_i=sum_i |O_i|b_i=1, giving an eight-dimensional product of weighted simplices with 25 extreme points, 20 non-scalar; moreover any pair of valid covariant/projective spectator-local growth laws K_zero,K_nonzero yields the all-depth effect E_(C,D)=K_zero(D|C)P_zero+K_nonzero(D|C)P_nonzero sectorwise, and the explicit 1/3 versus 2/3 comparison witness has zero audited normalization, refoliation and spectator failures and five-event unlabelled geometry TV 13133/19683; observers and current symmetries therefore permit but do not select non-scalar backreaction |
| C54 | `conditional_extension` | compatibility of one binary geometry effect read by two overlapping theta observers with a shared public holonomy trit | conditional on the canonical normalized-Haar restriction from the glued record J=(a,b,c) to the theta records A=(a,b) and B=(b,c), literal equality of the two GL-invariant local operators is scalar-only, but physical marginal compatibility first identifies their coefficient pairs and then admits a positive complete joint lift exactly on the hexagon with vertices (0,0),(1/3,0),(1,1/3),(1,1),(2/3,1),(0,2/3); the contradictory sharp effects (1,0) and (0,1) do not globalize, while non-scalar effects survive with the exact order-one bound |alpha_zero-alpha_nonzero|<=2/3; every vertex has a joint witness covariant under the full 72-element linear stabilizer of the ordered overlap pattern |
| C55 | `conditional_extension` | complete five-geometry-orbit effect compatibility for two overlapping public-holonomy observers | write A_i=|O_i|a_i and B_i=|O_i|b_i for the zero/nonzero-sector probability distributions on the five diamond child orbits; conditional on the canonical Haar restriction, a positive pointwise-complete joint effect family on the glued theta record exists if and only if sum_i max(A_i-2B_i,0)<=1/3, equivalently if and only if every binary outcome subset passes C54, and equivalently if A=(X+2Y)/3 and B=(Y+2U)/3 for probability distributions X,Y,U; the compatible body remains affine dimension eight but has exactly 105 vertices, of which 100 are non-scalar; only the five fibre-blind vertices survive from the 25 sharp D53 extremes, so all 20 deterministic non-scalar sector-to-geometry laws are forbidden while intrinsically unsharp non-scalar response remains with exact maximum TV(A,B)=2/3 |
| C56 | `conditional_extension` | outcome-resolved CP refoliation of overlapping-observer geometry instruments on the actual K(2,4) append carrier | the actual overlapping-theta parent K(2,4) has 18 legal maximal appends in seven S4 orbits of sizes 1,1,4,6,4,1,1, rather than the five transported D53 outcomes; its core G=F3^2 overlap coordinate has nine values and the glued public record has 729 states, while the 27-state F3 calculation is only a scalar-component control; conditional on Haar restriction and one remembered two-slot square base, both seven-outcome bodies have affine dimension twelve and 301 vertices, exclude all 42 sharp non-scalar effects, and retain 294 unsharp non-scalar effects, with maximum geometry TV 2/3 in the scalar control and 8/9 in the full core; the canonical strongly nondemolition positive-square-root instruments are diagonal, so their outcome-resolved Kraus maps and nonselective Schur channels commute, preserve every public diagonal observable, and tensor with all 324 exact two-incomparable-birth endpoint squares; hence CP refoliation adds no further effect selection, while an explicitly record-translating CPTP completion with identical effects has branch defect 1.7320508075688772 and channel defect 5.1105527104307855 already in the scalar component |
| C57 | `conditional_extension` | strict outcome-resolved CP refoliation of coherent prepublication phase-orbit instruments on a frame-relative tensor-square F3^2 K(2,4) candidate | the established M4 phase frame is only a scalar-F3 control: its 27 outcomes form S4 orbits of sizes 1,4,4,6,12, its invariant effects are exactly the uniform/standard polarization algebra, and every invariant seven-geometry-outcome postprocessing has TV at most 4 lambda/9; conditional on a supplied decoration-component frame and the direct tensor candidate M4 tensor M4, the 729 phase outcomes form 55 diagonal-S4 orbits whose effects span a ten-dimensional noncommutative operator system and generate the commutant M2+M3+C+C of dimension fifteen; an explicit orbit-effect commutator scales as lambda squared, so the raw positive-square-root branch instrument fails strict refoliation for every lambda>0; trace conditional expectation onto the four isotypic projectors is positive and complete, makes every branch commute, and retains maximum sector TV (197/486)lambda; D54 subsequently proves that this carrier and center are not intrinsic under full internal GL(2,3) |
| D54 | `derived_contract` | projective internal-GL(2,3) covariance of the C57 tensor-square coherent character carrier | the 16 characters C x C are distinct and span the full six-dimensional holonomy dual, but projective covariance requires A^(-T)(C x C) to equal one common translate of C x C; exact exhaustion of all 48 internal GL(2,3) matrices and the 16 exhaustive shifts leaves only identity and component exchange, while the other 46 fail, the elementary shear has best overlap 7/16, and one-component negation has best overlap 8/16; therefore M4 tensor M4 and its four-sector S4 center are not intrinsic full-F3^2 objects and C57 is valid only relative to a supplied decoration frame |
| D55 | `derived_contract` | minimum faithful coherent-character capacity under joint projective internal GL(2,3) and causal S4 covariance | on the six-dimensional full-core holonomy dual the joint group has order 1152 and character-orbit sizes 1,24,32,48,144,192,288; every nonzero orbit spans all six dimensions, while exact group cohomology gives dim Z1=dim B1=6 and H1=0, so every proper projectively covariant carrier translates to a literal orbit union and the unique 24-character rank-one orbit is the exact minimum; its transitive permutation commutant equals its five-dimensional center with sector ranks 1,2,3,6,12, hence every jointly invariant positive effect and positive-square-root branch commutes; the intrinsic minimum is not an extension of C57, because it overlaps any tensor-frame translate in at most three weights, while the minimum covariant saturation preserving all C x C weights has exact dimension 241 with orbit sizes 1,48,192 |
| C58 | `conditional_extension` | canonical coherent holonomy phase-frame instrument on the derived 24-character joint-covariant carrier | acting with all 729 full-core holonomies on the uniform 24-carrier ray gives effects E_h=(24/729)|psi_h><psi_h| summing to identity; joint GL(2,3)xS4 covariance groups them into seven outcome orbits of sizes 1,24,32,48,144,192,288 whose sums linearly span four dimensions and generate the full five-sector Abelian commutant; their effects and positive-square-root branches commute, so strict independent-branch refoliation is automatic, while their five exact sector-conditioned outcome distributions reach maximum TV 64/81 |
| D56 | `derived_contract` | naturality of the intrinsic 24-character full-core carrier under restriction to a three-branch theta subgraph and literal retention of the old M4 character simplex | the intrinsic full-F3^2 theta problem has joint GL(2,3)xS3 group order 288, character-orbit sizes 1,8,24,48 with linear spans 0,2,4,4 and exact cocycle dimensions dim Z1=dim B1=4, H1=0; its unique proper invariant subspace is the dimension-two span of the size-eight orbit, whose nine-point cosets require at least three quotient points and hence at least 27 characters for faithfulness, while the zero-translation-stabilizer branch has minimum 24, so the exact projective minimum is 24; for each of the four K(2,3) subgraphs, the nine linear sections of H1 restriction yield respectively 16,17,24 distinct projected global characters three times each, but none is causal-S3 equivariant, so favorable section descent exists but is not natural; moreover every nonzero scalar internal read of the global 24-carrier has seven characters with multiplicities 6,3,3,3,3,3,3 and contains no translate of the old four-path M4 simplex, with maximum overlap only 3/4 |
| C59 | `conditional_extension` | section-free local observer content and overlap sewing of C58's intrinsic 24-state phase frame | conditional on C58's uniform phase fiducial, Haar marginalization over the missing F3^2 holonomy gives on every theta chart a normalized 81-outcome POVM whose carrier decomposes into eight rank-three sectors indexed by nonzero decoration covectors; each sector has exactly nine distinct effects repeated nine times and identical-effect coarse graining is affine/coordinate equivalent to the old M3 theta-qutrit frame, while the effects span dimension 25 and generate direct-sum_(u nonzero) M3 of dimension 72; every one of the six theta-chart pairs has block-intersection census 48 zeros, 8 ones and 8 twos and generates four M6 sectors indexed by P1(F3), dimension 144, while the complete four-chart cover remains the same M6^4 algebra; further descent through either established overlapping chart to the shared cycle equals direct global Haar descent with residual 5.888e-17 |
| D57 | `derived_contract` | minimum projectively covariant K(2,5) coherent-character capacity compatible with support-local restriction to every K(2,4) face | the GL(2,3)xS5 action on F3^2 tensor F3^4 has order 5760, twelve character orbits of sizes 1,40,80,80,120,480,480,720,720,960,1440,1440, every nonzero orbit spans all eight dimensions, and exact cohomology gives dim Z1=dim B1=8, H1=0; hence the absolute projective minimum is 40, but on every four-branch face it has eight five-state nonzero-complement blocks and no support-local sector; exhaustive orbit-union and translation testing through dimension 120 instead gives a unique minimum support-natural carrier of dimension 120, whose five zero-complement face sectors are pairwise-disjoint literal copies of D55's 24-carrier, partition all 120 states, and are permuted covariantly by S5; its permutation commutant equals its eleven-dimensional Abelian center with sector ranks 1,3,4,5,5,12,15,15,16,20,24 |
| C60 | `conditional_extension` | coherent phase read and three-level Haar descent on the D57 120-state support-natural carrier | conditional on the uniform carrier fiducial, the 6561 full-holonomy phase outcomes form twelve joint-symmetry orbits whose effects normalize, commute, span dimension eight, generate the full eleven-sector invariant algebra and have maximum exact sector TV 502/729; Haar marginalization to any four-branch face followed by its canonical zero-complement compression reproduces C58's complete 729-outcome phase frame, while all twenty K(2,5)-to-K(2,4)-to-K(2,3) restriction maps and phase-effect conditional expectations compose exactly and recover C59; for a common theta the two parent-face sectors are orthogonal but the complementary-branch transposition maps them covariantly, so path independence is obtained with intrinsic durable parent provenance rather than by identifying the two carrier copies |
| D58 | `derived_contract` | minimum literal support-natural coherent-character capacity on K(2,n), defined by containing D55 on every four-branch support | for every n>=4, branch-charge coordinates classify the required orbit as type (n-4,2,2), giving exactly 3 binom(n,4) causal projective lines and the carrier C_n=direct-sum_(|T|=4) C_T of dimension 24 binom(n,4); for all branch subsets R,S, dim C(R)=24 binom(|R|,4) and C(R) intersect C(S)=C(R intersect S); exhaustive K(2,6) enumeration confirms one 360-state joint orbit partitioned into fifteen literal D55 cells, six literal 120-state D57 face sectors, pairwise face intersections of size 24, zero triple intersections, state face-membership two, and zero cell/face covariance failures under all 720 elements of S6 |
| D59 | `derived_contract` | invariant observable algebra and uniform phase-orbit instrument on the D58 K(2,6) 360-state carrier | the K(2,6) carrier permutation commutant has dimension 21 and center dimension 15, hence exact Wedderburn multiplicity algebra C^13 direct-sum M2 direct-sum M2; the 23 uniform holonomy-orbit effects normalize with residual 2.220e-16, span dimension 13, generate the full 21-dimensional commutant and have maximum commutator 4.452e-02, so the direct C58/C60 uniform positive-square-root phase read does not satisfy strict independent-branch refoliation at n=6 |
| D60 | `derived_contract` | intrinsic context carried by a rank-six D58 four-support state and the possibility of choosing one of its two K(2,5) parent faces covariantly | each of the fifteen minimal four-branch supports is in bijection with its unordered complementary pair of five-branch parents and with its complete parent-incidence signature; exhaustive testing of all 2^15 deterministic parent choices against all 720 branch permutations finds zero S6-equivariant single-parent selectors, as forced analytically by the parent-pair stabilizer transposition |
| D61 | `derived_contract` | location of D59 phase noncommutativity relative to D60 minimal-support context and completeness of the old phase roots after no-context-change compression | D59's global phase effects have off-support Frobenius fractions from 0.407688 to 0.966092 and its worst-pair positive roots leak across support by 0.357498 and 0.244988; canonical support expectation makes all fifteen blocks equal to residual 1.561e-17 and collapses the effects to one symmetry-diagonal copy of D55 with span four, generated algebra dimension five and maximum commutator 1.735e-18; simply compressing the old roots gives commuting no-support-change branches but retains mean completeness weight only 0.791643, so the missing 0.208357 is a real support-changing channel branch rather than a removable refoliation artifact |
| C61 | `conditional_extension` | context-first rank-six phase instrument with outcome equal to minimal four-support and the local C58 phase orbit | conditional on publishing or superselecting D60 minimal support before the phase read, the fifteen literal D55 cells each carry C58's seven phase-orbit effects, producing a normalized 105-outcome instrument whose algebra is direct-sum_(15 supports) C^5 of dimension 75; all effects and positive roots commute, every cell projects literally to D55, and the instrument has zero covariance failures under all 720 causal permutations and the internal GL(2,3) generators |
| D62 | `derived_contract` | tower naturality of the C61 support-first phase family and its operational relation to C60 at rank five | the support-first family descends literally on all thirty K(2,6)-to-K(2,5)-to-K(2,4) support chains and agrees with C58 at rank four; at rank five its 35 effects have span 20 and generate direct-sum_5 C^5 of dimension 25, while C60's twelve effects have span eight and algebra dimension eleven; their full effect spaces intersect in only two dimensions, C60 has nonzero off-support blocks, and the support-first span contains the five individual support projectors, so neither instrument is a classical postprocessing of the other; only after support dephasing does C60 yield the same four-dimensional effect span and five-dimensional D55 algebra as support-label-forgotten C61 |
| C62 | `conditional_extension` | arbitrary-rank context-first phase family obtained by publishing four-support and applying C58 in that cell | conditional on support publication at every eligible rank, the instrument family direct-sum_(four-supports T) C58(T) is support-natural under restriction, with rank-four member C58, rank-five member of 35 outcomes and algebra dimension 25, and rank-six member C61 of 105 outcomes and algebra dimension 75 |
| D63 | `derived_contract` | state and geometry consequences of an eligible event that either does nothing or publishes D60 support into a durable record | the Kraus family K_no=sqrt(1-p)I and K_T=sqrt(p)P_T is CPTP and has a pure Stinespring completion; ignoring the record gives Phi_p(rho)=(1-p)rho+p Delta_support(rho), while every conditioned branch and the record-included global state remain pure; after hazards p_k every inter-support coherence is multiplied by product_k(1-p_k), and an equal fifteen-support superposition has purity [1+14 product_k(1-p_k)^2]/15; every support-diagonal record-blind geometry effect has exactly unchanged expectation, whereas coherence-sensitive comparisons inherit the coherence multiplier and classical geometry marginals change only when an explicit record-conditioned response kernel is supplied |
| C63 | `conditional_extension` | partial classicalization produced by occasional observer-like events | conditional on a declared set of causally eligible events and a Bell-local covariant Bernoulli hazard p, nonobserver events retain support coherence while observer events publish support; constant p gives remaining coherence (1-p)^N after N opportunities, ranging continuously from global coherence at p=0 to effective support superselection at p=1, while record-conditioned append feedback can make the resulting topology distribution depend on the observation history |
| D64 | `derived_contract` | causal placement and geometry consequences of a full-support observer read on the first actual future append square | in a serial publication-then-feedback mechanism, a record produced at o cannot control the spacelike anchor x merely because one linear extension generates o first, but is available to a descendant g; this leaves a same-update joint completed-region birth/read instrument as a distinct allowed mechanism; the two observer/anchor birth orders reach the same endpoint branchwise, x<g versus x incomparable g are distinct unlabeled causets, diagonal geometry effects are exactly observation blind, and any coherent geometry contribution is multiplied by 1-p; all 720 S6 covariance maps and both append orders close exactly, while an illegal spacelike record read has conditional square defect 0.4 |
| C64 | `conditional_extension` | coherent and published-record mechanisms by which an occasional full-support observer changes a later intrinsic causal relation | conditional on the displayed future response laws, the covariant effect E_j=I/2+epsilon(|u_in><u_out|+h.c.) with |epsilon|<=1/2 changes Pr(x<g) only through surviving inter-support coherence, while a positive descendant kernel q_no,q_in,q_out depending on the invariant membership j in T changes it through a durable record; the witness epsilon=0.4 and (q_no,q_in,q_out)=(0.4,0.8,0.2) gives p=0-to-1 shifts -0.377123617 and +0.2 respectively, both with pure retained-record dilations, exact branchwise refoliation and S6 covariance |
| D65 | `derived_contract` | projective consistency of a classical geometry propensity under two overlapping spacelike observer records | for the K(2,6) four-support orbit, two distinct membership records have joint fiber counts 1,4,4,6 and centered conditional-expectation eigenvalue -1/5; requiring one state-independent Q1 and exchange-symmetric Q2 to recover either one-record response for every input state forces Q2(b,c)=Q1(b)=Q1(c) on all four patterns and hence Q1(0)=Q1(1), so universal two-sided projective classical induction is geometry blind; the actual two-observer/common-descendant append square, commuting optional-publication instruments, shared-record rather than independent-resampling control, retained-record purity and all S6 covariance checks pass exactly |
| C65 | `conditional_extension` | Omega-relative martingale induction of common-future geometry propensities from one to two observer records | relative to uniform Omega and the additive centered ansatz Q1=1/2+beta_1(m-2/3), overlap consistency forces beta_2=(5/4)beta_1; at beta_1=1/4 the exact two-record values are 1/12,19/48,19/48,17/24, while unrenormalized reuse fails by 1/30 and the complete positive symmetric lift remains the interval Q2(01)=Q2(10) in [1/6,5/12]; every observer-hazard pair leaves the unread geometry probability exactly 1/2 although the record/geometry mutual information is 0.107553884 bits, and a biased-state control breaks the fixed-Haar marginal by 1/48 |
| D66 | `derived_contract` | positivity and duplicate invariance of an affine predictable geometry drift added to the D65 two-observer martingale | writing Q=M_Omega+delta R on the actual K(2,6) common-future cell, simultaneous positivity of all zero-, one- and two-record branches is exactly -1/24<=delta<=7/48; for two distinct records the unread link law is 1/2+delta(p0+p1), so nonzero ensemble drift is admissible, but taking R to be the number of publication events double charges two copies of the same durable fact by the exact amount delta p0 p1 and is therefore not invariant under duplicate publication |
| C66 | `conditional_extension` | ensemble geometry drift sourced by growth of the durable record algebra accessible to a common-future event | conditional on A=delta R_g with R_g=log2 of the number of nonempty atoms in g's accessible commutative binary-record algebra, the local valuation is 0 for no record, 1 for one record or a duplicate join, and 2 for two distinct records; at delta=1/12 full distinct publication raises Pr(y<g) from 1/2 to 2/3 while full duplicate publication raises it only to 7/12, and the response is observer-order independent, S6 covariant in all 324000 transports, spectator local and admits a pure retained-record dilation |
| D67 | `derived_contract` | composition and selection of accessible-record valuations on the first non-Boolean three-observer context | three distinct membership reads on the K(2,6) four-of-six support orbit have exactly seven joint atoms, with 000 uniquely absent, while all one- and two-record restrictions have two and four atoms; Hartley log-dimension and minimum binary-generator count therefore agree as 0,1,2 on every prior context but separate as log2(7) and 3, with exact deficit 3-log2(7); both define duplicate-idempotent endpoint coboundaries, close all six observer orders and all 30240 S6 transports, so the lower-context contracts do not select the three-record valuation |
| C67 | `conditional_extension` | higher-context geometry drift under competing intrinsic valuations of one accessible commutative record algebra | if the active term uses accessible Hartley capacity, optional hazards give E[R]=p0+p1+p2-(3-log2(7))p0p1p2 and at delta=1/12 full publication gives Pr(y<g)=1/2+log2(7)/12=0.733946243505; if it uses minimum binary-generator count, E[R]=p0+p1+p2 and the corresponding probability is 3/4; every symmetric triple value in [2,3] is monotone, subadditive, agrees with all lower faces and composes as an endpoint coboundary |
| D68 | `derived_contract` | whether Bell/spectator locality and refoliation force product record support or additive common-future geometry response | complete commuting spectator-fixing three- and five-outcome record PVMs exist both on a full fifteen-atom product and on a five-atom correlated carrier retaining every local outcome, so local instrument compatibility does not force Cartesian support; moreover q_xy=1/2+(x+y)/12+gamma*x*y is positive exactly for gamma in [-2/3,1/3], preserves every zero- and one-region restriction, closes both causal orders, is swap covariant and has a pure retained-record completion, while its mixed second difference is gamma, proving that additive common-future drift is not implied and gamma=0 is only one allowed law |
| C68 | `conditional_extension` | selection of an extensive state-independent accessible-record capacity and a strictly additive geometry drift | if v(C^n) is isomorphism invariant, normalized by v(1)=0 and v(2)=1, monotone, and additive on full tensor products, then v(C^n)=log2(n) uniquely; minimum binary-generator count fails because R(3)+R(5)=5 while R(15)=4; adopting full Cartesian carrier support and the separate no-synergy condition gamma=0 therefore selects additive Hartley-capacity drift |
| D69 | `derived_contract` | intrinsic operational event-type signatures and the information determined by conserved decoration, publication and seam structure before choosing geometry response | transport, cycle closure, publication, seam join and common-future join have five distinct linearly independent relabeling-invariant causal/read/write/homology signatures, while closure-copy is the composite signature (1,1,1,0,1); for F3^2, cycle creation, public accessibility and seam allocation each carry scalar magnitude log2(9), although deterministic publication adds zero physical copy capacity, so scalar capacity collapses different operational meanings; conditional Hartley-Mobius coordinates are exactly 0 on the full product, -log2(3) on the correlated 3x5 support, -(3-log2(7)) on the fixed-cardinality triple and +log2(9) on the Mayer-Vietoris seam; five inequivalent positive coupling covectors and existing zero-response publication/seam controls prove that the map from the derived type vector to geometry is not selected |
| C69 | `conditional_extension` | typed geometry interaction obtained by coupling append response to signed accessible Hartley/seam capacity increments | if C68 Hartley capacity is adopted and one universal coefficient delta maps its signed Mobius increments to geometry, then full products have zero interaction, constrained 3x5 and fixed-cardinality triple joins contribute -delta log2(3) and -delta(3-log2(7)), and the F3^2 Mayer-Vietoris seam contributes +delta log2(9); at delta=1/12 all terms lie inside the D68 positivity window, fixing relative signs and ratios but not the overall scale |
| D70 | `derived_contract` | normalization level of intrinsic event roles and refoliation covariance of a typed local-growth kernel | on the minimal two-maximal-event active-front comparison cell, covariance gives two equal transport weights and one closure weight, so every positive ratio rho=c/t defines P(T_left)=P(T_right)=1/(2+rho) and P(C)=rho/(2+rho), but rho remains free; publication and F3^2 seam values are conditional nine-state fibers of already selected cylinders rather than geometry alternatives, and flattening either register overcounts its cylinder by nine; at the C69 witness rho=9^(1/12), flat publication changes the closure marginal from 0.375182945492 to 0.843852869200; disjoint local kernels tensor and commute, whereas global one-move softmax histories differ by Z_A/Z_B for unequal local partition functions, so Bell-local odds do not by themselves select a refoliation-covariant scheduler |
| C70 | `conditional_extension` | finite stratified typed-growth process with local capacity response and covariant scheduling | after declaring the bounded active-front proposal cell, a positive response map such as rho=2^(delta Delta K_cycle) gives a normalized transport/closure kernel; attaching the C51 publication pointer and C35 seam as separately normalized conditional fibers preserves the selected geometry cylinders, and a symmetric external schedule assigns equal probabilities to disjoint update orders and coarse-grains to the tensor-product endpoint |
| D71 | `derived_contract` | causal availability of cycle-capacity controls and the distinction between raw, normalized and clocked overlapping growth | ambient Hasse-cycle increment splits as ell(I)+c(I)-c_C(I), with ell(I)=maxima(I)-components(I) the existing C53 precursor-local cost; disconnected overlapping append squares force a positive ambient-rank-only raw response into f(k)=f(0)rho^k, but deleting a spacelike common top changes closure-to-singleton odds from f(m-1)/f(0) to one, so Bell locality on the full ideal domain forces every f(k)=f(0); precursor-local nonlinear weights instead pass all raw and Bell checks but not normalized growth. Across 51 parents, 2026 squares and 1619 Bell pairs the geometric global response has 140 Bell and 1326 normalized-square failures, while local 1+k^2 has zero raw/Bell defects but 1435 normalized-square failures. Strict nonempty current-maxima eligibility removes both shared-parent paths and generates only chains from one seed; state-dependent clock rescaling leaves the embedded jump kernel unchanged |
| C34 | `conditional_extension` | smallest geometry-indexed incidence/provenance junction for one endpoint-kernel decision | conditional on internal F3 Gauss neutrality and the counting metric, the peer and linked causal fillings with one common four-event boundary map onto the same 27-label A4 boundary but have respectively an F3^3 torsor of 27 fillings and one filling per boundary; cycle-translation invariance uniquely selects the peer uniform evaluation line while an exact Fourier basis retains all 26 nontrivial cycle modes; for every endpoint type pair the direct-sum birth sqrt(1-p_ab)V_peer plus sqrt(p_ab)V_link is isometric and restores exact one-decision normalization, and a complete two-outcome cap rotation compares the invariant geometry modes coherently with maximum unitarity residual 2.220e-16, no postselection, nonzero gauge-invariant geometry interference, exact disjoint refoliation and Bell spectator cancellation; the F3^2 tensor lift has 729 boundary labels and 729 peer fillings per boundary |
| C35 | `conditional_extension` | full-archive composition of two overlapping geometry-fibered incidence junctions | conditional on the C34 Gauss/counting bridge, two linked/peer cells sharing a source and cap but no edge have a disconnected overlap with Mayer-Vietoris dimension s=1; in all four geometry branches their common scalar boundary image has 243 labels, while global cycle dimensions 7,4,4,1 exceed the embedded local sums 6,3,3,0 by exactly one, so composition after merging away the seam is short by a factor three and its local-coset vacuum has overlap squared 1/3 with the direct global vacuum; every merged boundary label has exactly three compatible local source/cap flow allocations, and retaining this already-present F3 allocation seam is necessary and sufficient to reconstruct every scalar fiber without changing endpoint probabilities or adding a primitive datum, while the full F3^2 decoration retains a nine-state two-trit allocation seam and has no-seam overlap squared 1/9 |
| C36 | `conditional_extension` | associativity of three overlapping geometry-fibered incidence junctions | conditional on the C34/C35 Gauss/counting bridge, every one of the eight peer/linked three-cell branches has a common 2187-label scalar boundary and global cycle rank exactly two above the sum of local ranks; every merged boundary has nine compatible local source/cap allocations, and the ((UV)W) and (U(VW)) seam bases are related by the nonidentity determinant-one matrix [[2,2],[1,0]] in GL(2,3), equivalently by the boundary-controlled affine permutation (x,y)->(y,Q-x-y); all 19683 allocations have zero roundtrip, associator and three-chart cocycle failures, so the archive is pseudonaturally associative with a strict chart cocycle rather than literally strict in one coordinate basis; all eight nontrivial scalar seam Fourier modes survive, and the full F3^2 decoration retains all 80 nontrivial modes on its 81-state seam while all 5832 endpoint-geometry probability branches remain normalized; no associator phase or new primitive register is required |
| C37 | `conditional_extension` | four-cell Stasheff pentagon for overlapping geometry-fibered incidence junctions | conditional on the C34--C36 Gauss/counting bridge, all sixteen peer/linked four-cell branches have a common 19683-label scalar boundary and global cycle rank exactly three above the sum of local ranks; every merged boundary has 27 compatible source/cap allocations, all 531441 of which conserve the cap flow; each of the five binary parenthesizations independently supplies a rank-three seam basis completing the actual incidence cycle archive, every pentagon edge is an invertible GL(3,3) permutation of the 27 seam states, and the long and short Stasheff routes agree with zero defect while all five-chart cocycles close; all 26 nontrivial scalar Fourier modes survive, the full F3^2 decoration retains all 728 nontrivial modes on its 729-state seam, and all 104976 endpoint-geometry probability branches remain normalized; the incidence seam sector therefore has a canonical phase-free pentagon with no new register, without proving that a separate quantum comparison 3-cocycle is absent or selected |
| C38 | `conditional_extension` | all-rank functoriality of common-interface geometry-fibered incidence junctions | conditional on the C34--C37 Gauss/counting bridge, every finite family of n>=2 connected edge-disjoint cells sharing exactly a source and cap has global cycle dimension sum_i beta_i+n-1 and an affine F3^(n-1) local-boundary allocation seam over each merged boundary; every ordered full binary tree is a bijective chart given by left-subtree source totals, its directed source-to-cap path basis completes the actual incidence archive, and the transitions T_ST=encode_T o decode_S obey T_TU T_ST=T_SU, so every associahedron coherence diagram commutes; the C34 cell family has boundary dimension 2n+1, retains all 3^(n-1)-1 scalar seam Fourier modes and all 3^(2(n-1))-1 full-F3^2 modes, and keeps endpoint weights normalized; finite corroboration checks all 196 trees, all associahedron rotation edges and all 252 peer/linked branches through n=7 with zero defects |
| C39 | `conditional_extension` | descent of geometry-fibered incidence junctions on the minimal cyclic cover nerve | conditional on the C34--C38 Gauss/counting bridge, three connected edge-disjoint linked/peer cells with three disjoint two-vertex pairwise overlaps, empty triple intersection and triangle nerve have global cycle rank exactly four above the embedded local ranks in all eight geometry branches; the three original reduced-H0 pairwise seams have rank only three and leave one missing scalar trit, while an explicit lifted H1(nerve) cycle completes every global incidence archive; every one of the 243 global boundary labels has 81 compatible local boundary allocations, but original pairwise reads produce only 27 values with three preimages each; all three iterated-gluing charts are affine GL(4,3), reconstruct all 19683 allocation rows and obey the strict cocycle, so recomputing composite intersections or retaining the equivalent derived Cech/chain ledger restores exact associative composition without a new primitive register; omission is short by factor three for scalar F3 and factor nine for F3^2 |
| C40 | `conditional_extension` | Čech-boundary relation for geometry-fibered incidence junctions with a nonempty triple overlap | conditional on the C34--C39 Gauss/counting bridge, three connected edge-disjoint linked/peer cells whose three two-component pairwise overlaps share one common triple-overlap vertex have a filled triangle nerve with H1=0 and global cycle rank exactly three above the embedded local ranks in all eight geometry branches; the three original reduced-H0 pairwise seams now complete every global archive, while the path lift of the apparent triangle loop is closed but adds zero quotient rank and is a pairwise-seam combination modulo local cycles; all 27 global boundary labels have exactly 27 compatible local allocations and the three pairwise reads are bijective on all 729 rows; all three iterated-gluing charts are affine GL(3,3) and obey the strict cocycle, so the triple overlap removes exactly the one scalar nerve trit present in C39, or two F3 coordinates for the full F3^2 decoration, without a new phase or primitive register |
| C41 | `conditional_extension` | all-finite conserved-flow descent on connected edge-disjoint vertex-overlap cell covers | conditional on the C34--C40 Gauss/counting bridge, for every finite connected union G of connected cells U_i with disjoint edge sets and vertex-only overlaps, construct the bipartite incidence multinerve K with one node per cell, one node per shared global vertex and one incidence edge for each membership; then H1(G;F3)/direct_sum_i H1(U_i;F3) is naturally isomorphic to H1(K;F3), with connected-cover seam dimension sum_v(m_v-1)-number_of_cells+1; K-cycles lift to actual global flows and complete the local cycle archive, while every cell insertion contributes the Mayer--Vietoris component increment and all orders telescope to the same rank; 1167 connected cover patterns, 18872 independent local tree/cycle geometry branches and 50126 insertion orders pass exactly through exhaustive rank four plus structured rank seven, including 869 controls where the ordinary simple nerve one-skeleton gives the wrong count; C35--C40 are therefore instances of one component-sensitive multinerve theorem and no new primitive seam register is required |
| C42 | `conditional_extension` | two-cell conserved-flow descent with an arbitrary shared edge subgraph | conditional on the C34--C41 Gauss/counting bridge, for any two connected graph cells U,V with finite shared subgraph I and connected union G, the exact sequence 0->H1(I)->H1(U) direct_sum H1(V)->H1(G)->reduced_H0(I)->0 gives beta1(G)=beta1(U)+beta1(V)-beta1(I)+c(I)-1; overlap H1 is exactly the relation space identifying duplicated local cycles, while reduced H0(I) is exactly the new seam quotient; the Cech mapping cone T2=C1(I), T1=C1(U)+C1(V)+C0(I), T0=C0(U)+C0(V) satisfies d1d2=0 and reproduces H1(G), with shared-edge boundaries removing |V(I)|-c(I) false vertex-multinerve seam directions; every one of 1099 labeled overlap graphs through five vertices and all 4396 private tree/cycle branches passes with zero failures, while the C41 vertex-only rule fails on the 1094 overlaps containing at least one edge; no new primitive register is added because every cone term is an existing cell or intersection chain |
| C43 | `conditional_extension` | all-finite graph-chain descent through the Čech--cellular total complex | conditional on the C34--C42 Gauss/counting bridge, for any finite graph G covered by subgraphs U_i, the double complex C_pq=direct_sum over (p+1)-fold intersections of C_q with total differential d=partial_cellular+(-1)^q partial_Cech augments quasi-isomorphically to C_*(G), because the horizontal row belonging to each graph vertex or edge is the exact augmented simplex complex on the cells containing it; hence total homology equals graph homology for every finite cover and all higher total homology vanishes; in the first three-cell shared-chain gate, triple C0 relates pairwise seam allocations and triple C1 relates pairwise shared-edge identifications, with 515 overlap configurations and 4120 private-cycle branches giving zero defects, while omitting triple C0 overcounts H1 in 467 configurations and omitting triple C1 leaves spurious H2 in 98; every total-complex group is an existing intersection chain and every differential a canonical boundary/inclusion, so finite graph-chain descent requires no new primitive seam register |
| C44 | `conditional_extension` | append/refoliation naturality of the intrinsic maximal-shadow conserved-flow archive | conditional on the C34--C43 Gauss/counting bridge and the previously declared intrinsic causal-shadow cover U_b=G(P)|J^-(b), every causet append canonically induces a subordinate cover map: an old maximum maps to itself if it survives and otherwise to the newborn whose shadow contains its entire old shadow; the induced normalized Cech--cellular chain map commutes with augmentation; for two disjoint births, the raw composite cover maps differ exactly when an old maximum lies in both precursors, but the two maps are contiguous and the signed Cech prism gives an explicit all-degree chain homotopy, so the archive is functorial in the homotopy category; the induced H1 map is the literal Hasse-graph inclusion, is injective, and is strictly independent of birth order; all 3645 disjoint append squares on naturally labelled old causets through four events, involving 4510 distinct shadow complexes and 1275 noncommuting raw path pairs, pass with 1275 explicit nonzero homotopies and zero lost H1 classes |
| C45 | `conditional_extension` | quantum coisometry/instrument lift of the intrinsic causal-shadow refoliation prism | conditional on C44 and the declared counting/Haar metric, dualizing each injective append map i on H1 gives a surjective holonomy restriction r=i^*, whose normalized finite-group pushforward Q_r|x>=|r(x)>/sqrt(|ker r|) is a coisometry; surjective kernel sizes multiply, so sequential and direct Q maps compose exactly, and C44 path equality makes both disjoint birth orders literally the same Q rather than merely the same channel; Q completes without postselection through the complementary projector I-Q^*Q, and every pulled-back effect, including a non-diagonal Fourier effect, is refoliation independent; all 3645 C44 squares and 4510 shadow complexes pass through final H1 rank four and Hilbert dimension 81; phase uniqueness is classified rather than assumed: exhausting 19683 cube-root phase functions on F3^2->F3 leaves exactly the three constant phases under translation covariance, while a nontrivial scalar square holonomy survives the three-birth braid, so chain homotopy and triple coherence alone do not kill a projective append cocycle; the existing positive counting-cone/cross-context Q convention fixes the remaining scalar to phase zero, hence no new phase is needed inside the adopted branch but bare CST has not selected that branch |
| C46 | `conditional_extension` | operational accessibility of a projective refoliation-square phase under durable schedule records | conditional on the C45 two-path quantum lift, a scalar square holonomy phi is exactly observable on a coherent route pointer through <X>=cos(phi) and <Y>=sin(phi), with positive outcome-complete complementary instruments; copying which order occurred into N durable orthogonal schedule records produces a GHZ phase whose every proper-subsystem marginal and every computational/classical schedule observable is exactly phi independent, while global X parity and YX parity on all N+1 order systems recover its cosine and sine; the nontrivial F3^3->F3 C45 Q control factors the final archive from this phase for basis, uniform and generic complex inputs, and disjoint spectators do not change eraser probabilities; zero through five redundant copies and the phases 0,+2pi/3,-2pi/3 pass all 14 tests; therefore the optional cocycle is operationally superselected by the current durable classical schedule algebra and changes no existing prediction, but becomes measurable after adding coherent preparation of alternative birth orders and a new completed-common-future quantum-eraser instrument with nonclassical access to every schedule copy and all outcomes retained |
| C47 | `conditional_extension` | normalized quantum comparison of inequivalent causal boundaries inside a specified common future | conditional on C45's positive counting/Haar transport and a specified common-future cospan P->R<-P', the cross operator K_R=Q_r Q_s^* is a partial isometry whose rank is exactly 3^c, where c=dim H1(P)+dim H1(P')-rank(r,s) is the shared embedded cycle dimension; its nonzero matrix elements equal the normalized common-extension fiber count 3^((p+q)/2-j), K is a contraction, K^*K and I-K^*K form a positive complete binary instrument, and every further common append leaves K literally unchanged; all 8852 nonisomorphic incomparable stem cospans through five common-future events and 1040 intrinsic complexes pass all rank, spectrum, amplitude, instrument and future-enlargement checks, while named inequivalent shared-cycle and independent-cycle examples give ranks three and one; the same abstract one-cycle endpoints admit both ranks under different embeddings, so the cospan is physical comparison data and no canonical inner product between unrelated final universes is claimed |
| C48 | `conditional_extension` | common-refinement sectors and the information retained by the positive-Haar boundary comparison | conditional on C47 and fixed endpoint causets, two finite common-future cospans admit a common injective stem refinement exactly when their induced endpoint-union boundary spans are endpoint-compatibly isomorphic; sufficiency is constructive by free amalgamation along that common downset; every compatible refinement preserves the full K operator, not only its rank; K factors through the subdirect relation L_D=im[H^1(D)->H^1(P) plus H^1(P')], and in fixed endpoint charts support(K)=L_D, so K is faithful on cohomological relations while shared dimension alone is not; the causet census checks 17406 refinement legs over 8852 endpoint spans, 12583 compatible apex pairs and 1111 genuinely branching pairs with zero defects, and the independent census exhausts all 107 subdirect F3 relations through two trits per endpoint with zero operator collisions; nevertheless K is not a complete causal-sector invariant, because identified versus distinct singleton endpoint spans have the same trivial K=(1) but no common injective refinement; full causal sectors are boundary-span sectors, while K classifies their cohomological comparison image |
| C49 | `conditional_extension` | classical and coherent measures over C48 boundary-span sectors under CSG growth | conditional on a positive CSG coupling sequence, the sequential law gives a normalized projectively consistent DGC measure mu_n on causet histories, but it does not select which unordered pair of embedded stems is the comparison query; after any normalized relabeling-covariant selector s(alpha|C) is declared, the C48 span pushforward nu_n(D)=sum_C mu_n(C) sum_alpha s(alpha|C)1[D(alpha)=D] is automatically a normalized classical measure, and storing D in an orthogonal durable record makes that measure exactly cut consistent; across four positive coupling families through five events, 1628 transition cases, 352 coupling-resolved isomorphism classes and 816 selector/state cases have zero normalization, DGC, covariance and durable-cut defects; nevertheless uniform-occurrence and size-biased selectors are both covariant but differ by total variation 0.360084, 0.292524, 0.176671 and 0.331602 in the four families, proving selector nonuniqueness; the retained-record comparison is block diagonal, while phases 0,+/-2pi/3 leave its density matrix unchanged but change a complete coherent eraser probability from 1 to 1/4, so coherent span interference additionally requires relative phases and a nonclassical eraser not supplied by CSG probabilities |
| C50 | `conditional_extension` | intrinsic causal geometry response of the D41 symmetric endpoint-type kernel along a matched-order finite scaling trajectory | conditional on the abstract D41 durable endpoint types and an independently retuned finite RG family, the symmetric contrast p_same=p0(1+c), p_diff=p0[1-c S/(1-S)] with S=sum_a mu_a^2 keeps the iid endpoint-pair mean exactly p0 while changing unmarked causal shape after transitive closure; the biased strong cell mu=(1/2,1/4,1/4), c=3/2 crosses from worsening the 4D interval profile at N=512 to improving it at N=2048 and 4096; a fresh-seed held-out gate with a regenerated Minkowski reference validates reductions in interval-profile TV from 0.0645 to 0.0318 and 0.0880 to 0.0697 at N=2048, and from 0.0860 to 0.0362 and 0.1158 to 0.0564 at N=4096 for observation sizes 40 and 80, with all bootstrap bounds clearing reference noise and realized ordering differences at most 0.00249; however, the frozen candidate fails the independent exact-cardinality midpoint-scaling gate and significantly worsens the 64--127 interval residual by 0.1029 at N=2048 and 0.0534 at N=4096, proving that a real interval-abundance repair is not yet manifoldlike multiscale geometry |
| C51 | `conditional_extension` | causal-process consistency of one genuine sharp holonomy-publication event on the D45 all-causet carrier | conditional on adding a generative rule that fires at an intrinsic rank-one cycle closure, the minimal four-event diamond has gauge-invariant F3^2 holonomy h=a01-a02+a13-a23 and the unique sharp faithful nondemolition publication is the nine-state controlled copy; on the chosen D45 edge-Haar state all outcomes have probability 1/9, the unread source has purity 1/9 and its old relative mode lies at trace distance 8/9 from the unmeasured coherent parent; nevertheless outcome cylinders marginalize exactly to every prior geometry weight, repeat readers agree, disjoint durable spectators are unchanged, and two edge-disjoint closures give 81 normalized branchwise-commuting outcomes; D45 joint uncomputation restores the counterfactual unmeasured parent but erases the fact, whereas pointer-local do(R=0) leaves the source dephased and h Haar while conditioning on R=0 selects h=0, producing exact TV 8/9; a zero-Fourier pointer-erasure branch restores coherence with probability 1/9; hence the closure-copy law defines a causal stochastic process without a distinguished final boundary, but the publication trigger remains new conditional dynamics rather than a consequence of CST, conservation or Omega |
| C52 | `conditional_extension` | local amplitudes for two nonisomorphic fifth-event appends controlled by inherited gauge-invariant diamond holonomy | conditional on a binary local decision between the legal open-lower-diamond and full-diamond precursors and on a positive nondemolition holonomy control, GL(2,3) has exactly the zero and nonzero orbits on F3^2, so every equivariant binary isometry is specified by one unit C2 amplitude vector per orbit; the canonical probability family is (p_zero,p_nonzero) in [0,1]^2 with coherent relative phases, and the explicit p_zero=4/5, p_nonzero=1/5 witness is complete, gauge invariant, GL-covariant, spectator-local and exactly commuting under disjoint refoliation while its open Kraus operator lies 0.397523195999963 from the closest fibre-blind scalar; on Haar h it gives P(open)=4/15, P(h=0|open)=1/3 versus prior 1/9, and orbit/geometry mutual information 0.114712647054 bits; full physical holonomy-translation symmetry would collapse the two orbits and force fibre blindness, but that symmetry changes h and is not vertex gauge redundancy |
| C25 | `conditional_extension` | Haar provenance statistics from a closure-indexed derived Cech public holonomy ledger | conditional on the new generative law that each intrinsic cycle closure creates a sharp faithful public record of the full newly extended H^1 class, D33 forces exact dephasing in the controlled-copy presentation and hence the conjugate finite Fourier provenance read is Haar; D37 adds an equivalent birth-cut presentation in which the new holonomy and pointer co-emerge from one affine-covariant joint-birth isometry, rather than an h-dependent channel reading a pre-existing source; D38 globalizes that presentation to every rank and overlap: positive projective Omega disintegrations compose across refoliations, and retaining the Mayer-Vietoris seam gives lossless descent with uniform conditional seam entropy s ln(3), but this very classification proves that functoriality does not select Haar amplitudes; this law is compatible with refoliations, connected acyclic spectators, and arbitrary finite graph covers, but it is not the existing full-support Weyl leaf instrument, its publication trigger and Omega remain unselected by current CST growth axioms, D34 finds no trigger on the first cycle-supporting common future, D35 proves that no larger scan of the unchanged I_h tensor Phi dynamics can supply one after h is durable, D36 separates it from transported causal-cut records, and D37 shows that an inaccessible primordial tape is visibly equivalent only by paying exponential memory for independent ongoing facts or imposing maximal cross-cycle dependence |
| C26 | `conditional_extension` | relation between Mayer-Vietoris seam information and the topological entropy unit of the candidate pointed center | conditional on the group-matched pointed D(Z3) center dictionary, every F3 Mayer-Vietoris seam trit contributes exactly ln(3)=gamma[D(Z3)], so a seam of dimension s carries s candidate topological entropy units; the C4 witness has seam entropy, direct flat-state edge entropy, and pointed-center gamma all equal to ln(3), but the connected-overlap K(2,4) control has zero seam and raw edge entropy ln(3), and 2274 of 12769 four-vertex covers likewise separate the quantities; throughout that census raw edge entropy is seam plus a nonnegative cut excess, so the seam is a group-matched topological edge-mode contribution rather than the complete entanglement entropy; D(Z3^2) and doubled Fibonacci have different gamma, the match does not select a unique category, and physical TEE still requires a two-dimensional thickening, gapped vacuum, boundary-factorization prescription, and area-law subtraction |
| C27 | `conditional_extension` | two-dimensional pointed-TV entropy subtraction associated with a Mayer-Vietoris seam | conditional on the D(Z3) vacuum bridge and a two-dimensional cell thickening, the exact boundary-matched annular combination Q=S(U)+S(V)-S(U intersection V)-S(U union V) cancels local boundary length and equals 2s ln(3), not s ln(3); an independent contractible-disk Kitaev-Preskill tripartite combination has I3=-ln(3), fixing gamma_KP=ln(3), and therefore the correctly normalized junction identity is S_seam=s gamma_KP=Q/2; connected-overlap s=0 controls give Q=0; the result is exact across 120 configurations spanning p=2,3,5, sizes 8,10,12, thicknesses 1,2, and four local edge-ownership conventions, with zero entropy and convention residual; this establishes the TEE normalization inside the pointed bridge but does not derive D(Z3), the thickening, modular/ribbon observables, or a continuum limit from bare CST |
| C28 | `conditional_extension` | functorial pointed-double boundary transport of the CST H1 holonomy and Fourier-dual provenance ledgers | conditional on assigning the pointed-double sector space D(H)=H x H* to each finite F3 holonomy ledger, every surjective restriction f:H_child->H_parent has a canonical positive coisometry Q_f: flux pushes forward to f(x), charge survives exactly when it is the pullback f*(b), and the surviving amplitude is 3^(-dim ker(f)/2); these maps compose exactly, their adjoints give normalized growth isometries, and they compress the candidate pointed modular S and the already physical character-transport T with residuals below 1.6e-16; kernel-translation covariance removes phases within fibers, candidate-S compression removes relative sector phases, and vacuum normalization fixes the global phase; for overlap seam dimension s, compatible local doubled data are short by 2s trits, so lossless quantum gluing requires both the intrinsic seam flux K and dual seam provenance K*, with flux-only retention still short by s; this identifies the annular 2s ln(3) signal with the full doubled seam while s ln(3) is one KP unit per public seam; the correspondence is an explicit functorial construction but bare CST still does not select D(H), realize physical modular S, or supply ribbon framing/Dehn twist |
| C29 | `conditional_extension` | physical realizability of pointed-double modular S as an invertible timelike-core boundary operation | conditional on the pointed-double mixed flux/charge dictionary, the unpolarized torus quarter-turn J=[[0,-1],[1,0]] becomes exactly the D(Z3) modular S matrix after Fourier transforming longitude holonomy to charge, with residual below 4.3e-16; however, the previously derived temporal class tau makes ker(tau) a canonical meridian line that every causal boundary endomorphism must preserve, while J has irreducible characteristic polynomial x^2+1 over F3 and neither it nor any of its six conjugates preserves an F3 line; all 48 GL(2,3) maps and four projective lines are exhausted, the full line stabilizer has 12 elements, and the exact tau- and orientation-preserving subgroup consists of the same three shears already realized by the oriented crown frames, none of which realizes S; therefore physical modular S is not an invertible evolution in the present timelike-core causal boundary category and can arise only by changing or forgetting temporal polarization, through an out-of-scope noninvertible/coherent cobordism, or as an external Euclidean/TQFT bridge |
| C30 | `conditional_extension` | descent of the pointed-double modular action after covariant contraction of causal temporal polarization | after Fourier transforming charge to a second holonomy, every pointed-double coisometry has the exact all-rank form Q_f|x,l>=3^(-dim ker f)|f(x),f(l)>, so it is normalized double pushforward, composes, and intertwines the scalar SL(2,3) action on the holonomy pair; all 61 surjections through rank two, 1464 mapping-class/restriction squares, and every composition square pass below 4.5e-16, upgrading candidate-S compression to full modular naturality; the four temporal lines form one transitive SL(2,3) orbit whose positive invariant contraction E=<u| tensor I is unique up to global phase, is a coisometry, and commutes exactly with every Q_f and mapping-class map; contracting only the line context leaves modular J nontrivial, whereas gauging the complete simultaneous SL(2,3) action makes J trivial; therefore modular covariance descends consistently after causal-polarization forgetting, but E is a noninvertible cap/coarse-graining or boundary evaluation and is not derived as unitary causal retirement of a durable record |
| C31 | `conditional_extension` | retirement/sink realization of operational causal-polarization forgetting and its distinction from coherent boundary evaluation | conditional on treating temporal polarization as an independently retireable context handle, the certified immutable-archive ontology has a minimal no-deletion Stinespring realization |L,z>->|z>_accessible|L>_sink with a four-dimensional sink; the global map is exactly reversible and SL(2,3)-equivariant, while restricting the active read gives the deterministic CPTP channel Tr_line, whose accessible modular covariance residual is below 1.2e-16, whose arbitrary qutrit spectator marginal is unchanged, and whose 244 line-resolved squares commute exactly with every Q_f through rank two; hence modular covariance is operationally emergent for the infrared observer although the global append-only state retains the causal line; the coherent cap E=<u| tensor I is not this channel because E^dagger E is a rank-one line-sector projector with trace-preservation spectral defect one and its branch probability separates uniform from orthogonal line phases by exactly one, whereas the existing Bell-compatible retirement effect is identity on the unread archive and phase-blind; E is available only as a new covariant completed-boundary outcome or is deterministic on a supplied uniform-line boundary state |
| C32 | `conditional_extension` | outcome-complete integration of operational polarization retirement and coherent modular evaluation at a completed region | conditional on admitting the invariant/complement temporal-line measurement only at a completed boundary, its product with the existing yes/no geometry cap is a normalized strongly positive four-outcome decoherence instrument; across 60 cap/coupling instances, all nine F3^2 records, nine line-state controls, and 4860 four-outcome state instances, the minimum eigenvalue is above -8.9e-17, normalization closes below 6.7e-16, summing the line outcome recovers the sink-trace channel and old geometry functional below 3.4e-16, and summing every outcome recovers the classical decorated-CSG diagonal below 4.5e-16; the retained invariant outcome on the uniform line state reproduces the coherent E cap exactly, while the complement is a nonzero fine-history null kernel with zero probability and zero coarse geometry contribution; invariant and aggregated-complement outcomes are SL(2,3)-covariant, all 244 Q_f Kraus squares close, and cap/refoliation, DGC, spectator, bulk-CSG, and retirement marginals remain unchanged; the architecture therefore hosts coherent modular evaluation as one valid completed-boundary branch but does not select that branch or the uniform-line cosmological state |
| C33 | `conditional_extension` | active-mass scaling at the closure endpoint of the law/state compatibility cone | within the declared fixed-width retirement model, put s=sqrt(q0)=1-epsilon and t=s/(2+s) on the equality face; the iid endpoint retirement activity is (4/3)epsilon+O(epsilon^2), while the already-certified charge-blind drift equations give the exact joint-limit condensation crossover rho=z/K => E[Q]/E[M^2]->1/(1+z); 57 charge-resolved trajectories with exact append-only mass conservation give activity/epsilon=1.325204, fixed-K mean-mass exponent -0.931083 against -1, and maximum condensation residuals 0.032743 after activity matching and 0.034379 against the parameter-free curve 1/(1+4K epsilon/3); equal-pair and conjugate-pair newborn controls retain the crossover, so the endpoint is a finite-model mean-field condensation locus rather than the generic cone face being critical |
| O1 | `open` | global cosmological state | a finite E3-to-E6 coherent restriction is now classified: character-pullback dual charts and Fourier evaluation commute with every anchor and all six named birth orders, and any dual-diagonal restriction gives Haar newborn Born probabilities while retaining coherence, purity, phase, and correlation data; however, durable memory and conservation do not force the unmeasured global state to be dual diagonal, because coherent records retain phase information and the full Weyl algebra has scalar center; completed-region cap contraction also does not force diagonality, since it has the same cap POVM with or without a separate holonomy publication expectation; public H is uniquely compatible with h up to charge conjugation but their locked versus independent joint law is not selected, and the only finite constructive lock is a new delayed closure-copy law whose invariant record is the full H^1 restriction ledger with Mayer-Vietoris seam data; if a sharp faithful public fact exists its channel is uniquely dephasing, but the natural identity/no-record control proves that the publication trigger is still not selected, the first dynamic trigger audit finds zero Wilson information in one or two new disjoint fragments under bare CSG plus the existing leaf, and the all-depth I_h tensor Phi theorem proves that no larger scan of this unchanged factorized dynamics can publish it; D43-D44 prove that deterministic exact-sum CPTP blocking does not select coherent Haar from finite heat; D45 constructs, after the trivial coherent-character ray is supplied, a projective edge-Haar state on every finite causet and an exactly composable view-aware restriction for every deterministic archive view, while proving that bare partial trace of forgotten recomputed reads instead produces order-one dephasing; C51 now integrates one actual rank-one closure-publication instrument: its history cylinders, spectators and edge-disjoint refoliations close, do-reset differs from conditioning by TV 8/9, and no final boundary is required, but the trigger is explicitly a new conditional law; the core carrier and first stochastic record are therefore mutually consistent, while selection of the Haar ray or trigger and assembly with overlapping/contextual payload instruments and completed-boundary outcomes remain open |
| O2 | `open` | all-causet contextual net of completed-boundary instruments | an exact positive all-n effect/record tower and provenance-retaining Stinespring lift exist; Q_shadow is not decoration-faithful and the stacky enrichment distinguishes filling groupoids; on the fixed S3 support only F3 produces the modular and nonsplit global one-dimensional quotient with a unique direct-lift section; the earlier two diagonal points m=3/F3 and m=5/F5 are subsumed by the exact rank-(m-2) divisibility theorem on the declared support family, with full-isotropy descent iff the characteristic divides m and a direct m=6/F3 quotient of dimension four; the W_m public quotients are contextual reads rather than autonomous append states, and their exact one-F3-register composition defect is minimally repaired by retaining the durable archive's nonsplit provenance extension E_m=A_m, whose isotropy action is a skew-product cocycle; the branch-complete m=3-to-4-to-5-to-6 realization is pseudonatural, carries E4/E5 through nonpublic stages, and refoliates across all six birth orders; its amplitude classification proves vacuum-only strict preparation from E3 alone, a still-unselected common CP2 ray under fresh factorization, and a larger Bell-compatible Sym3(C3) shared-past sector, so Haar amplitudes are state data rather than a derived growth law; the holonomy and E3 label modules are not equivariantly identical but possess an essentially unique Fourier evaluation pairing, under which a dual-diagonal Omega conditionally forces Haar provenance probabilities while retaining its parameter as coherence; this Fourier dual is natural through the full E3-to-E6 segment: character pullback forces every dual chart, partial traces equal dual marginals, and all six dual endpoints agree; durable memory and conservation do not force dual diagonality, since coherent record copying preserves global phase and the full Weyl algebra has scalar center; moreover, the completed cap contracts the rank-two boundary carrier rather than the archive, because coherent and dephased GL(2,3)-covariant record completions share every certified diagonal block and cap POVM; the internal public H and conserved h are uniquely equivariantly/additively compatible up to charge conjugation, but locked and independent joint laws share all certified marginals; the strict eventwise lock fails because the existing leaf has full nonzero support on tree prefixes, while the unique minimal delayed theta-closure copy passes its finite tests; the general theorem identifies exactly r=d-s trits of extension capacity as a restriction-fiber torsor and rejects an ordinary H^1 cosheaf on disconnected overlaps, replacing it with the full H^1 restriction ledger or an equivalent derived Cech/chain ledger carrying Mayer-Vietoris seam data; if sharp faithful publication occurs, its channel is uniquely H^1 dephasing and its minimal affine/channel-local dilation is controlled copy, but probability Bell locality alone permits hidden spectator twists and the natural identity channel proves that the trigger remains unselected; the first dynamical trigger audit strengthens that negative: bare CSG plus the existing public-Weyl leaf puts zero Wilson information in one or two new disjoint fragments and leaves source off-diagonal 1/9 unchanged, while shared causal access is not copying and the free zero/nonzero response is only a partial conditional orbit record; the all-depth I_h tensor Phi theorem closes this route by proving that no larger adaptive/refoliated scan of the unchanged factorized channel can publish holonomy, while also showing that equal visible probabilities alone would not suffice to establish the no-go; operational holonomy reads with Haar conjugate outcomes therefore require the new h-dependent closure-copy publication law or an h-correlated boundary state, with shared-source access classified separately; coherent chart policy and growth amplitudes remain bridge/open data, and so do the event-level H/h coupling and intrinsic publication criterion, now narrowing the residual freedom to density matrices, phases, correlations, and the all-causet Fourier extension; positive filling weights, derivation of that metric, other support families, and global extension of Q_stack remain open |
| O3 | `open` | continuum spacetime, dimension, metric, Einstein limit | the compatibility-cone closure endpoint supplies an internally selected mean-field mass-condensation crossover with scaling variable K epsilon, while D39 proves that this mass/status process alone does not define replacement-birth causal geometry; D40 supplies the canonical ambient maximal-event working set and its N/log(N) tuned-trajectory scale; D41 proves exact symmetric endpoint-kernel diagonal state-to-geometry backreaction on abstract marked causets; D42 forces geometry-indexed provenance fibers; C34 constructs the smallest such linked/peer junction with a shared conserved-flow boundary, normalized one-decision birth and complete coherent cap while retaining all cycle modes; C35--C40 establish its seams, common-interface coherence and empty/filled triangle descent, C41 proves all-finite conserved-flow descent for every connected edge-disjoint vertex-overlap cover, C42 closes arbitrary shared-subgraph descent for every finite two-cell graph cover, C43 proves all-finite graph-chain descent for arbitrary finite subgraph covers through the full Cech--cellular total complex, C44 derives the intrinsic maximal-shadow cover's append comparison as a refoliation-covariant homotopy functor with injective durable H1 transport, C45 gives that prism a strict coisometric quantum/instrument lift in the positive counting/Haar branch while proving that homotopy alone leaves an optional scalar projective cocycle, C46 proves that such a cocycle is globally X/Y observable but exactly superselected by every proper or classical durable schedule algebra unless a new complete-record quantum eraser is added, C47 gives a normalized partial-isometry comparison between inequivalent boundaries whenever a common-future cospan is specified, with exact shared-cycle rank and invariance under every later common append, C48 proves that compatible-refinement sectors are exactly endpoint-union boundary-span sectors while K faithfully records only their subdirect cohomology relation and can forget cycle-blind causal overlap data, C49 proves that CSG gives normalized history weights and classical span pushforwards only after an endpoint-pair selector is supplied, while covariance leaves distinct selectors and coherent span phases/erasers unselected, and C50 proves that a biased symmetric endpoint-type kernel can reproducibly halve the large-N interval-abundance error at matched ordering density but fails the independent midpoint-scaling test on the largest local intervals; D52 further proves that the conditional finite causal-cycle-capacity support cannot select geometry because it retains both chains and antichains with zero cost at every size; nevertheless an intrinsic selector or sum of boundary spans, comparison of unrelated endpoints, selection of the counting-positive branch or eraser algebra, recovery of the multi-decision quantum law, and the Gauss/counting/type/kernel/state data remain unproved or unselected; no intrinsic metric response or Einstein limit follows, and no projective manifoldlike limit has been established |
| O4 | `open` | intrinsic growth drive, clock, and conditional branch measure | D46 proves that the present covariance, projectivity, conservation, locality and state contracts define an admissible arena but neither force appends nor select their timing or branch probabilities; D47 strengthens this to amplitudes: tensoring any valid scalar or operator-valued base append functor with D45 preserves all of its equations without selecting it, while C51-type records modify only the off-diagonal decoherence functional and a will-have-been route selection requires an added path-sensitive boundary effect; C52 proves that the no-coupling option is nevertheless false locally, because zero/nonzero holonomy-orbit amplitude vectors can control two nonisomorphic appends while passing gauge, GL, spectator and refoliation tests; D48 then proves that directly normalizing those local orbit weights over every child preserves the tested spectator odds but breaks refoliation, while every positive endpoint-consistent repair is Doob/harmonic data, finite repairs depend on the future cap, and the minimal horizon-independent inherited-holonomy exponential is fibre blind; D49 closes the simplest newborn-increment martingale route: compressed Haar holonomy has only constant positive harmonic functions, while nonconstant archive martingales are freely chosen Radon--Nikodym derivatives and leave geometry marginals unchanged when conditionally normalized; D50 closes bare support coupling: every legal maximal append has a nonempty 9^k decorated fiber and normalized Haar mass one, while raw multiplicity or a target charge changes geometry only after an additional measure or state choice; D51 gives the exhaustive finite-instrument normal form, locating diagonal backreaction in non-scalar branch effects, state/resource kernels, or boundary conditioning; C53 proves that a finite causal-cycle capacity is a consistent support-changing access mechanism, but D52 shows it retains chain and antichain extremes at every size and therefore fails as a standalone geometry selector; D53 then proves that the established internal public-holonomy observer algebra admits abundant non-scalar all-child effects and a globally consistent sector-controlled construction, but neither the observer nor current symmetries select the pair of base laws or cone point; hard-constraint maximum caliber returns its reference and even the comparison-only CSG family contains inequivalent laws; an additional physical principle must therefore specify or derive update existence, a holding rate when physical timing is claimed, and a global conditional amplitude or instrument with genuinely branch-coupled, shape-sensitive, evolving, nonergodic, or boundary-state data, separately from publication and future conditioning |

Status meanings:

* `derived_contract`: exact throughout the stated model scope;
* `derived_finite_support`: exact only on the certified support category;
* `state_dependent`: predicted once `Omega` and compatible law inputs are
  supplied;
* `conditional_extension`: follows only after the named bridge/model choice;
* `open`: the model currently makes no derived prediction.

This classification prevents three especially tempting overstatements:

1. Haar `x/q=1` is a conditional entropy/metric choice, not a CST theorem.
2. The nonzero winding doublet is a faithful bridge choice, while `k=0`
   remains coherent.
3. A normalized comparison between nonisomorphic **internal** geometries is
   derived on the certified completed-boundary tower.  This is not interference
   between inequivalent final boundary conditions and is not yet an all-causet
   comparison functor.

## Where this reaches on the CST-to-QG ladder

```text
CST causal substrate                         YES
durable conserved decoration                 YES
register-aware local quantum instruments     YES, finite certified supports
projective cap effects/records                YES, all n on equiangular carriers
provenance-retaining Stinespring lift         YES, equiangular archive tower
higher history coherence                     YES, finite squares/triples
state-sensitive diagonal backreaction        YES, bounded active-front extension
exact-sum CPTP coarse-state classification   YES; finite heat cannot purify covariantly
coherent-Haar cosmological-state selection   NOT DERIVED
all-causet immutable edge-state existence    YES, after the state ray is supplied
all-causet deterministic-view restriction    YES, through named recovery channels
all-causet stochastic record/payload process ONE RANK-ONE LAW PASSES; GENERAL OPEN
completed-boundary internal geometry interference YES, finite certified supports
inequivalent final-universe comparison         NOT DERIVED / no common proposition
all-causet quantum growth functor             OPEN
continuum metric / Einstein dynamics          OPEN
```

The accurate name is therefore **a decorated quantum-causal process toy model
with finite completed-region quantum geometry and semiclassical
backreaction**.  It escapes the fixed-space hypotheses of
the S&S obstruction through changing boundary spaces, rectangular evolution,
durable records, and higher comparison maps.  Escaping the obstruction does
not by itself establish quantum gravity.

## Source certificates

| component | source | status | certified fact |
|---|---|---:|---|
| incidence_flow | `incidence_flow_kinematics.json` | PASS | edge-first reachable sectors and local incidence-flow covariance |
| chain_complex | `append_only_chain_complex_theorem_gate.json` | PASS | relative-chain addition, Cech descent, and Bell-local reads |
| decorated_retirement_Bell | `support_retirement_incidence_bell_compatibility_gate.json` | PASS | immutable decorated archive and local state-sensitive persistence |
| fusion_hazard | `support_z3_retirement_hazard_fusion_classification_gate.json` | PASS | positive survival coboundary c(g,h)=a(g)a(h)/a(g+h) |
| retirement_sink | `support_causal_retirement_sink_growth_gate.json` | PASS | fixed-width active process, exact mass ledger, and non-gel drift |
| quantum_archive | `support_quantum_archive_retirement_instrument_gate.json` | PASS | CPTP immutable-archive pointer instrument and disjoint refoliation |
| first_cycle_state | `support_first_available_incidence_evaluation_state_gate.json` | PASS | p=(t,(1-t)/2,(1-t)/2) and fusion-state pullback |
| projective_state | `support_parallel_top_projective_limit_state_gate.json` | PASS | parallel-top de Finetti projective state classification |
| transfer_nonselection | `support_canonical_reflection_transfer_selection_gate.json` | PASS | reference-state circularity and absence of an inherited primitive selector |
| retained_record_measure | `retained_record_quantum_measure_gate.json` | PASS | normalized recorded measure and failure of parameter-free geometry interference |
| Weyl_interchanger | `coherent_weyl_interchanger.json` | PASS | finite retained-record Weyl comparison package |
| Yang_Baxter_obstruction | `support_weyl_yang_baxter.json` | PASS | pairwise comparison alone is insufficient on triples |
| associator_pentagon | `support_associator_pentagon.json` | PASS | nontrivial conjugate associator with exact pentagon |
| winding_scope | `crown_frame_groupoid_winding_gate.json` | PASS | orientation doublet and the still-conditional winding bridge |
| cross_context_Q | `support_boundary_Q_cross_context_gate.json` | PASS | one comparison law fixes the Q phase across all marked decompositions |
| raw_Q_lift | `support_raw_boundary_Q_lift_gate.json` | PASS | complete covariant resolved-newborn lift of the phase-zero comparison |
| endpoint_crossing_geometry | `support_endpoint_crossing_decoherence_gate.json` | PASS | normalized completed-boundary interference between nonisomorphic internal causets |
| cone_boundary_audit | `support_law_state_cone_boundary_gate.json` | PASS | generic equality face is nonabsorbing; only its endpoint has zero retirement |
| cone_endpoint_mass_scaling | `support_law_state_endpoint_mass_scaling_gate.json` | PASS | inverse-epsilon active-mass divergence and K-epsilon condensation crossover at the closure endpoint |
| retirement_geometry_precursor_nonselection | `support_retirement_geometry_precursor_nonselection_gate.json` | PASS | replacement-birth precursor freedom and the absence of geometry selection by mass/status retirement |
| canonical_maximal_frontier_CSG_retirement | `support_canonical_maximal_frontier_csg_retirement_gate.json` | PASS | the intrinsic variable-width maximal-event frontier, exact retirement recursion and moments, DGC, and conditional N/log(N) continuum scaling |
| symmetric_endpoint_kernel_CSG_backreaction | `support_symmetric_endpoint_kernel_csg_backreaction_gate.json` | PASS | an all-depth marked-CSG endpoint-kernel theorem with exact normalization, Bell locality, DGC, and diagonal state-sensitive frontier backreaction |
| endpoint_kernel_provenance_tower_realization | `support_endpoint_kernel_provenance_tower_realization_gate.json` | PASS | chart-safe provenance and incidence refinement on the peer cylinder, plus the exact support-closure/DGC no-go for installing a nonconstant kernel on the fixed tower |
| geometry_fibered_incidence_provenance_junction | `support_geometry_fibered_incidence_provenance_junction_gate.json` | PASS | the conditional finite linked/peer incidence-fiber junction, common-boundary coisometries, normalized endpoint birth, and complete coherent cap rotation |
| overlapping_geometry_junction_seam_composition | `support_overlapping_geometry_junction_seam_composition_gate.json` | PASS | the exact factor-three merged-boundary archive obstruction and the necessary-and-sufficient retention of the already-present Mayer-Vietoris boundary-allocation seam |
| three_geometry_junction_seam_associator | `support_three_geometry_junction_seam_associator_gate.json` | PASS | the exact affine GL(2,3) equivalence of the two three-cell parenthesizations, strict seam-chart cocycle, and preservation of the complete Fourier archive |
| four_geometry_junction_seam_pentagon | `support_four_geometry_junction_seam_pentagon_gate.json` | PASS | the exact Stasheff pentagon for five independently completed incidence-seam tree charts across all sixteen geometry branches |
| all_n_common_interface_geometry_junction_functor | `support_all_n_common_interface_geometry_junction_functor_gate.json` | PASS | the all-finite-n allocation-seam torsor, binary-tree chart functor, and complete associahedron coherence for the common-source/cap cell family |
| triangle_nerve_geometry_junction_Cech_composition | `support_triangle_nerve_geometry_junction_cech_gate.json` | PASS | the exact one-trit failure of original pairwise seams on the minimal cyclic cover and restoration by the derived nerve-cycle allocation coordinate |
| filled_triangle_geometry_junction_Cech_boundary | `support_filled_triangle_geometry_junction_cech_boundary_gate.json` | PASS | the exact removal of the nerve-cycle seam by a nonempty triple overlap and closure of all filled-triangle gluing charts |
| general_vertex_overlap_incidence_multinerve_descent | `support_general_vertex_overlap_incidence_multinerve_gate.json` | PASS | the all-finite exact identification of global-mod-local conserved cycles with H1 of the component-sensitive cell--shared-vertex incidence multinerve |
| two_cell_shared_edge_Cech_mapping_cone | `support_two_cell_shared_edge_cech_mapping_cone_gate.json` | PASS | the all-finite two-cell Mayer-Vietoris classification of shared-subgraph seam creation, duplicated local-cycle relations, and exact mapping-cone reconstruction |
| three_cell_shared_chain_Cech_total_complex | `support_three_cell_shared_chain_cech_total_complex_gate.json` | PASS | the necessity of triple C0/C1 coherence and the all-finite graph-cover Cech--cellular total-complex quasi-isomorphism |
| causal_shadow_append_homotopy_naturality | `support_causal_shadow_append_naturality_gate.json` | PASS | single-append naturality and disjoint-refoliation chain homotopy for the intrinsic maximal-shadow Cech archive, with injective order-independent H1 transport |
| causal_shadow_quantum_prism_lift | `support_causal_shadow_quantum_prism_lift_gate.json` | PASS | strict normalized-Haar Q transport, completed-instrument and nondiagonal-effect refoliation invariance, plus the separation between positive-branch phase selection and optional projective append cocycles |
| refoliation_phase_observability | `support_refoliation_phase_observability_gate.json` | PASS | global X/Y observability of a projective square phase, its exact superselection by every proper/classical durable schedule algebra, and the need for a new complete-record quantum-eraser instrument |
| common_future_cross_comparison | `support_common_future_cross_comparison_gate.json` | PASS | the cospan-relative partial-isometry comparison of inequivalent causal boundaries, its exact shared-cycle rank, positive instrument completion and invariance under every further common append |
| common_refinement_comparison_sectors | `support_common_refinement_comparison_sector_gate.json` | PASS | boundary-span classification of finite common-refinement sectors, exact refinement invariance of K, faithfulness on subdirect H1 relations and loss of cycle-blind classical overlap data |
| CSG_boundary_span_measure | `support_csg_boundary_span_measure_gate.json` | PASS | the exact separation between law-derived CSG history weights, selector-dependent classical boundary-span pushforwards and phase/eraser-dependent coherent span comparison |
| typed_endpoint_geometry_scaling_classification | `support_typed_endpoint_geometry_observables_gate.json; support_typed_endpoint_geometry_scaling_gate.json; support_typed_endpoint_geometry_heldout_gate.json; support_typed_endpoint_midpoint_crosscheck_gate.json` | PASS | genuine D41 type/state response in unmarked causal geometry, a held-out large-N interval-abundance repair, and its independent failure to repair exact-size-calibrated midpoint scaling |
| decorated_union_observer_fork | `support_decorated_union_carrier_observer_fork_gate.json` | PASS | complete 216-state decorated carrier and independence of the overlapping observer law |
| three_cap_contextual_net | `support_three_cap_contextual_net_gate.json` | PASS | cyclic global cap instrument and nonextension of maximal canonical pair laws |
| three_cap_exact_threshold | `support_three_cap_exact_threshold_gate.json` | PASS | exact algebraic cyclic extension threshold eta_c=0.819630042192... for the canonical pair law |
| two_cycle_shared_pair_descent | `support_two_cycle_shared_pair_descent_gate.json` | PASS | higher-descent obstruction for maximal triple parents and a covariant scheduler repair |
| S4_four_cap_optimal_resolution | `support_s4_four_cap_optimal_resolution_gate.json` | PASS | two-sided optimal four-cap resolution bracket and strict eta2>eta3>eta4 descent |
| S5_same_carrier_resolution_profile | `support_s5_same_carrier_resolution_profile_gate.json` | PASS | complete same-carrier eta2>eta3>eta4>eta5 profile with rapidly shrinking losses |
| canonical_pair_reentry | `support_canonical_pair_reentrant_compatibility_gate.json` | PASS | positive-low/forbidden-middle/positive-high re-entrance and failure of eta as a monotone noise coordinate |
| postprocessed_projective_descent | `support_postprocessed_projective_descent_gate.json` | PASS | exact fixed-carrier postprocessing descent and an inverse-square finite native-carrier pair defect for the minimal comparison map |
| correlated_native_carrier_repair | `support_correlated_native_carrier_repair_gate.json` | PASS | exact inverse-square defect theorem and strict spectator-local correlated repair of the finite 10-to-9 observer descent |
| successive_native_carrier_composition | `support_successive_native_carrier_composition_gate.json` | PASS | positive spectator-local 10-to-9-to-8 observer-functor segment with exact deletion-order and direct-composite squares |
| recursive_resolution_obstruction | `support_recursive_resolution_obstruction_gate.json` | PASS | finite functor extension through seven caps, native-reference inverse-linear obstruction, and conditional inherited-law inverse-square escape |
| projective_frame_POVM_tower | `support_frame_povm_projective_tower_gate.json` | PASS | closed positive all-n equiangular frame-POVM tower, projective record coarse-graining, and nonzero limiting binary resolution |
| frame_POVM_CP_lift_boundary | `support_frame_povm_cp_instrument_lift_gate.json` | PASS | retained cap-operation compatibility and an exact lambda-one obstruction to strict all-deletion same-carrier instruments |
| provenance_frame_archive_lift | `support_frame_povm_provenance_archive_lift_gate.json` | PASS | pseudonatural Stinespring lift with durable provenance, all deletion orders, and physical-image cocycle coherence |
| frame_Weyl_mixed_typing | `support_frame_weyl_mixed_coherence_gate.json` | PASS | external-product coherence and the absence of a nontrivial fully permutation-natural cap/Weyl action without new bridge data |
| oriented_doublet_frame_Weyl_bridge | `support_oriented_doublet_frame_weyl_bridge_gate.json` | PASS | conditional reflection-covariant nonfactorizing cap/Weyl action, ordinary hexagon closure, and an order-one type-III mixed-hexagon obstruction |
| oriented_doublet_archive_module_action | `support_oriented_doublet_module_action_gate.json` | PASS | conditional three-state archive module action, explicit type-III module associator, exact module pentagon, and the required provenance-register price |
| null_complete_module_frame_instrument | `support_module_frame_instrument_null_deletion_gate.json` | PASS | null-complete provenance-resolved frame instrument through every retained triple and deletion order from six caps, plus a strict context-free linear obstruction |
| module_overlap_context_gluing | `support_module_overlap_context_gluing_gate.json` | PASS | all-n higher descent of overlapping oriented triple contexts, nontrivial hidden triangle holonomy, and exact tetrahedral coherence |
| intrinsic_causal_shadow_context | `support_intrinsic_causal_shadow_context_gate.json` | PASS | intrinsic all-finite-causet causal-shadow context extraction, exact restriction of module higher descent, and the boundary-quotient price of filling independence |
| fixed_shadow_decorated_filling | `support_fixed_shadow_decorated_filling_comparison_gate.json` | PASS | plain-shadow failure of decoration-faithful filling comparison and the need to retain boundary-invisible isotropy representations |
| stacky_shadow_invariant_sector | `support_stacky_shadow_invariant_sector_gate.json` | PASS | non-equivalent filling groupoids, a unique projective common conserved qutrit, and an unselected positive evaluation weight |
| three_filling_stack_triangle | `support_three_filling_stack_triangle_gate.json` | PASS | three-filling common-qutrit descent, rejection of edgewise uniqueness, and flatness of any single global evaluation state |
| fixed_shadow_filling_census | `support_fixed_shadow_filling_groupoid_census_gate.json` | PASS | complete three-class fixed-support census, flat public qutrit path descent, and a unique globally coherent direct-lift section |
| common_qutrit_Karoubi_retract | `support_common_qutrit_karoubi_retract_gate.json` | PASS | modular obstruction to an equivariant F3 retract and exact natural split-idempotent completion on the complex Hilbert carriers |
| decoration_characteristic_isotropy_resonance | `support_decoration_characteristic_isotropy_resonance_gate.json` | PASS | F2 degeneracy, F5/F7 full-isotropy rejection, and the unique F3 nonsplit global quotient repaired by complex Hilbert linearization |
| isotropy_matched_characteristic_family | `support_isotropy_matched_characteristic_family_gate.json` | PASS | m=3/F3 and m=5/F5 diagonal discovery points with quotient dimension m-2 and Hilbert retract dimension p^(m-2) |
| isotropy_divisibility_representation_theorem | `support_isotropy_divisibility_representation_theorem_gate.json` | PASS | on the declared support family, unique rank-(m-2) comparison, full-isotropy descent iff char(F) divides m, modular nonsplitting, and the direct m=6/F3 control |
| modular_quotient_append_composition | `support_modular_quotient_append_composition_gate.json` | PASS | strict archive append, failure of autonomous public-quotient descent, exact one-trit composition defect, and path-independent delayed public reads |
| minimal_provenance_augmented_growth_state | `support_minimal_provenance_augmented_growth_state_gate.json` | PASS | A_m as the unique minimal future-sufficient comparison state, one necessary provenance trit, strict Hilbert append isometries, and a nontrivial isotropy skew-product cocycle |
| one_event_provenance_growth_tower | `support_one_event_provenance_growth_tower_gate.json` | PASS | legal single-event m=3-to-6 growth, resonant factorization obstruction, branch-complete pseudonatural Hilbert unitaries, and exact six-order refoliation |
| one_event_branch_amplitude_classification | `support_one_event_branch_amplitude_classification_gate.json` | PASS | vacuum-only strict natural preparation, a common CP2 ray under fresh factorization, the larger Sym3(C3) shared-past sector, and nonselection of Haar amplitudes |
| holonomy_provenance_fourier_Omega_bridge | `support_holonomy_provenance_fourier_omega_bridge_gate.json` | PASS | no equivariant classical label identification, an essentially unique perfect pairing, a unitary Fourier bridge, conditional Haar provenance probabilities, and retained coherence/state freedom |
| one_event_Fourier_dual_tower | `support_one_event_fourier_dual_tower_gate.json` | PASS | forced character-pullback dual charts, Fourier naturality through E6, dual chart/skew/refoliation coherence, exact partial-trace marginalization, and conditional Haar newborn Born probabilities |
| dual_diagonality_record_superselection_audit | `support_dual_diagonality_record_superselection_gate.json` | PASS | conservation and coherent durable copying do not force diagonality, the full Weyl algebra has scalar center, actual reading/dephasing does force it, and post-read Fourier outcomes are Haar |
| completed_cap_holonomy_read_separation | `support_completed_cap_holonomy_read_gate.json` | PASS | the completed cap acts on the rank-two boundary carrier rather than the durable archive; coherent and dephased record extensions share every classical block and cap POVM, while named publication dephases and makes the conjugate Fourier read Haar |
| internal_public_H_holonomy_identification | `support_internal_public_holonomy_identification_gate.json` | PASS | the public Weyl H and conserved holonomy h are the same additive S3 module up to one nonzero map and charge conjugation, while locked and independent joint laws prove that their physical identification is not selected by existing marginal axioms |
| theta_closure_public_holonomy_lock | `support_theta_closure_public_holonomy_lock_gate.json` | PASS | the existing full-support public leaf cannot satisfy an eventwise holonomy lock; an isolated theta admits a unique delayed covariant copy, while overlapping theta charts force a growing F3^3 fiber-product public record rather than one fixed H9 ledger |
| general_public_holonomy_ledger_theorem | `support_general_public_holonomy_ledger_theorem_gate.json` | PASS | a rank-r birth adds exactly r trits of extension capacity as an intrinsic restriction-fiber torsor; full H^1 is basis/refoliation covariant, while arbitrary overlap gluing requires the Mayer-Vietoris seam datum rather than an ordinary homology cosheaf |
| public_holonomy_publication_uniqueness | `support_public_holonomy_publication_uniqueness_gate.json` | PASS | conditional on a sharp faithful public record, the reduced channel is uniquely H^1 dephasing and the minimal dilation is controlled copy up to pointer coordinates/phases; probability Bell locality is weaker than channel locality, and no kinematic axiom forces the publication trigger |
| existing_growth_holonomy_redundant_record_trigger | `support_existing_growth_holonomy_redundant_record_trigger_gate.json` | PASS | on the first cycle-supporting common future, bare CSG and the existing public-Weyl leaf leave every new disjoint fragment independent of Wilson h and preserve source coherence; shared causal access is not copying, while the free zero/nonzero response is only a partial conditional record |
| h_blind_append_no_publication_theorem | `support_h_blind_append_no_publication_theorem_gate.json` | PASS | at every finite adaptive depth, an I_h tensor Phi append channel cannot create h information in a new disjoint fragment or change the reduced h source; prior correlations may only be transported, and equal visible transition probabilities alone are insufficient because hidden h-dependent phases evade the theorem |
| fresh_cycle_law_state_intervention_discriminator | `support_fresh_cycle_law_state_intervention_gate.json` | PASS | a fresh rank-two closure separates h-dependent publication from transport through a causally prepared cut, while explicit projective global-Omega towers reproduce the same passive records without supplying a causal intervention rule; do-intervention and boundary conditioning differ by an exact 8/9 holonomy-marginal TV |
| fresh_publication_causal_comb_memory_allocation | `support_fresh_publication_causal_comb_memory_gate.json` | PASS | the diagonal global-Omega publication tower admits a causally normalized hidden-memory comb indistinguishable from fresh joint birth under visible pointer interventions; N independent sharp F3^2 publications cost at least 9^N deterministic primordial states, while fixed nine-state memory forces maximal cross-cycle dependence |
| all_rank_joint_birth_seam_functor | `support_all_rank_joint_birth_seam_functor_gate.json` | PASS | intrinsic-fiber joint birth composes on every H1 rank and refoliation square conditional on a positive projective Omega; arbitrary overlap covers globalize after Mayer-Vietoris seam retention, whose uniform conditional entropy is exactly s ln(3), while functoriality does not select Haar amplitudes |
| mayer_vietoris_TQFT_entropy_junction | `support_mayer_vietoris_tqft_entropy_junction_gate.json` | PASS | one F3 Mayer-Vietoris seam trit equals one candidate D(Z3) topological entropy unit ln(3), while the K(2,4) control and 12769-cover census prove that raw flat-gauge edge entanglement also contains nonseam cut data; no physical TEE or center functor is promoted |
| pointed_TV_thickened_seam_entropy | `support_pointed_tv_thickened_seam_entropy_gate.json` | PASS | inside the conditional D(Zp) vacuum bridge, exact 2D boundary-matched subtraction gives Q_annulus=2s ln(p), while an independent disk Kitaev-Preskill calculation gives gamma=ln(p); hence the CST seam is s gamma=Q_annulus/2, robust across 120 regulator/factorization controls |
| CST_pointed_double_boundary_functor | `support_cst_pointed_double_boundary_functor_gate.json` | PASS | the conditional D(H1) bridge has a unique positive composable boundary coisometry that pushes flux forward and descends kernel-trivial charge, compresses candidate S and transport T, and requires both seam flux and dual seam provenance for lossless overlap gluing; physical modular/ribbon selection remains absent |
| causal_modular_S_boundary_rotation | `support_causal_modular_s_boundary_rotation_gate.json` | PASS | the unpolarized torus quarter-turn becomes exactly the pointed-double D(Z3) modular S after partial Fourier transform, but the canonical timelike-core temporal class forces an invariant meridian line while every S-like exchange has none; the actual three crown frames exhaust the allowed oriented tau-preserving shears, so physical modular S is excluded as an invertible endomorphism of this causal boundary category |
| polarization_forgetting_modular_descent | `support_polarization_forgetting_modular_descent_gate.json` | PASS | after charge Fourier transform every Q_f is normalized pushforward of both torus holonomies and intertwines all 24 SL(2,3) maps; the unique positive uniform contraction of the four temporal-line contexts commutes with every Q_f while leaving modular S nontrivial, conditionally realizing emergent modular descent as a noninvertible boundary evaluation rather than fixed-polarization causal evolution |
| polarization_retirement_sink_channel | `support_polarization_retirement_sink_channel_gate.json` | PASS | the existing no-deletion retirement ontology can move the temporal-line context into an immutable four-state sink, yielding a deterministic CPTP accessible traceout that is SL(2,3)-covariant, spectator-local, and natural for all Q_f; the coherent uniform-line cap is instead a trace-decreasing invariant-sector boundary outcome and is not selected by the phase-blind Bell-compatible retirement law |
| completed_region_polarization_instrument | `support_completed_region_polarization_instrument_gate.json` | PASS | the invariant/complement polarization measurement and existing yes/no geometry cap form a normalized strongly positive four-outcome completed-boundary instrument; unread line outcomes recover sink traceout and the old geometry functional, all unread outcomes recover classical decorated CSG, and the retained invariant outcome on the uniform line state gives the coherent cap without changing bulk or retirement laws |
| covariant_exact_sum_channel_purity | `support_covariant_exact_sum_purity_theorem_gate.json` | PASS | the all-finite exact-sum Stinespring/Gram normal form, minimum provenance capacity, universal classical-convolution output diagonal, exact environment-collinearity purity criterion, and nonuniqueness under translation covariance |
| full_covariant_pure_output_feasibility | `support_full_covariant_pure_output_feasibility_gate.json` | PASS | the complete F3^2 translation-covariant exact-sum channel cone as a Bochner product of simplices, a strict finite-heat purity obstruction across all 9^9 extreme kernels, and the exceptional coherent-Haar zero-sector escape |
| all_causet_edge_haar_state_process | `support_all_causet_edge_haar_state_gate.json` | PASS | the all-finite-causet projective coherent edge-Haar section after its ray is chosen, exact append/refoliation factorization, the materialized-incidence-read partial-trace obstruction, and the composable view-aware recovery restriction for deterministic archive views |
| rank_one_closure_publication_process | `support_rank_one_closure_publication_process_gate.json` | PASS | conditional integration of one intrinsic rank-one sharp holonomy-publication instrument with the D45 carrier, including gauge/affine covariance, cylinder marginalization, spectator locality, disjoint refoliation and the exact do-versus-conditioning distinction |
| growth_drive_maxcal_nonselection | `support_growth_drive_maxcal_nonselection_gate.json` | PASS | the all-finite hard-constraint MaxCal reference-dependence theorem, exact covariance/projectivity uniformity obstruction, two-law nonuniqueness witness, identity-channel no-growth counterexample, and separation of update, rate, branch and publication dynamics without adopting CSG |
| amplitude_fiber_blind_lift | `support_amplitude_fiber_blind_lift_gate.json` | PASS | the faithful amplitude/operator lift through the strict D45 edge-Haar functor, preservation of every base refoliation equation and defect, positive record-Gram modification of off-diagonal history coherence, and separation of forward amplitudes from future-effect conditioning |
| minimal_holonomy_controlled_geometry_amplitude | `support_minimal_holonomy_controlled_geometry_amplitude_gate.json` | PASS | the exact zero/nonzero GL(2,3)-orbit classification of positive nondemolition holonomy-controlled binary geometry amplitudes and one non-fibre-blind gauge-covariant, spectator-local, refoliation-compatible witness without using CSG |
| global_holonomy_amplitude_extension | `support_global_holonomy_amplitude_extension_gate.json` | PASS | the Doob/harmonic classification of positive path-consistent growth deformations, failure of direct all-child C52 normalization on refoliation despite spectator-odds locality, exact finite-cap repair with horizon dependence, and fibre-blindness of the minimal autonomous exponential potential |
| newborn_increment_martingale | `support_newborn_increment_martingale_gate.json` | PASS | constant-only harmonic functions on compressed finite Haar holonomy, the one-parameter GL-invariant positive archive-martingale family as Radon--Nikodym data, and exact preservation of geometry marginals by normalized increment-only weights |
| decoration_extension_fiber | `support_decoration_extension_fiber_gate.json` | PASS | surjectivity and exact 9^k fiber cardinality for every edge-first decorated maximal append, injectivity of the new-star incidence increment, unit normalized-Haar branch mass, and the separation of raw multiplicity or supplied charge constraints from core conservation |
| backreaction_origin_cycle_capacity | `support_backreaction_origin_cycle_capacity_gate.json` | PASS | the finite-instrument effect-operator normal form for diagonal geometry backreaction and the conditional causal-cycle-capacity model's exact additive, projective, refoliation-covariant, spectator-local support restriction |
| cycle_capacity_geometry | `support_cycle_capacity_geometry_gate.json` | PASS | the all-size chain/antichain zero-cost obstruction to geometry selection by finite causal-cycle capacity and exact seven-event support and intrinsic-geometry diagnostics |
| observer_geometry_effect_cone | `support_observer_geometry_effect_cone_gate.json` | PASS | the exact observer-readable GL-invariant all-child diamond effect cone, 20 non-scalar extreme points, and a formally central-sector-controlled witness passing normalization, refoliation and sector-conditioned spectator tests; neither causal access to that control by every newborn nor the sector-forgotten Bell identity is certified, and the comparison laws are unselected |
| overlapping_observer_effect_compatibility | `support_overlapping_observer_effect_compatibility_gate.json` | PASS | conditional on the canonical Haar restriction, the exact hexagonal binary effect body for two theta observers sharing one holonomy trit, exclusion of the contradictory sharp corners, and survival of non-scalar effects with maximum contrast 2/3 |
| overlapping_observer_multioutcome_effect | `support_overlapping_observer_multioutcome_effect_gate.json` | PASS | conditional on canonical Haar restriction, the exact eight-dimensional five-outcome overlap body, its 105 vertices, exclusion of all 20 sharp non-scalar D53 extremes, and survival of 100 intrinsically unsharp non-scalar extremes with maximum geometry TV 2/3 |
| actual_carrier_observer_CP_refoliation | `support_actual_carrier_observer_cp_refoliation_gate.json` | PASS | the corrected seven-orbit K(2,4) append carrier and 729-state G=F3^2 public record, the exact 301-vertex overlap-compatible body with full-core maximum TV 8/9, automatic CP refoliation for canonical strongly nondemolition diagonal instruments on all 324 local two-birth squares, and failure of a same-effect record-disturbing completion |
| prepublication_coherent_actual_core | `support_prepublication_coherent_actual_core_gate.json` | PASS | conditional on the direct tensor-square coherent lift, the scalar/full-core distinction, the 15-dimensional non-Abelian diagonal-S4 commutant on M4 tensor M4, failure of the raw invariant phase-orbit square-root instrument under strict branch refoliation for every positive sharpness, and a positive complete informative four-isotypic-sector center quotient |
| full_core_coherent_GL2_covariance | `support_full_core_coherent_gl2_covariance_gate.json` | PASS | the exact projective character-set obstruction showing that the C57 M4 tensor M4 candidate has only the identity/component-exchange stabilizer inside internal GL(2,3), despite faithful rank-six holonomy support, so it and its S4 center are intrinsic only after a decoration frame is supplied |
| minimal_joint_covariant_coherent_carrier | `support_minimal_joint_covariant_coherent_carrier_gate.json` | PASS | the exact 24-character minimum for faithful projective GL(2,3)xS4 covariance, its rank-one transitive structure and five-sector Abelian commutant, the normalized informative refoliating phase-frame construction, and the distinct 241-character minimum required to preserve the old C57 tensor frame |
| intrinsic_carrier_theta_descent | `support_intrinsic_carrier_theta_descent_gate.json` | PASS | the nonsplit full-to-theta restriction sequence, exact absence of the old M4 simplex from every scalar read, and—conditional on C58—the section-free Haar recovery of eight GL(2,3)-covariant old-M3 qutrit sectors per theta chart, with two charts sewing into four projective-axis M6 sectors and exact shared-cycle Fubini descent |
| k25_intrinsic_carrier_tower | `support_k25_intrinsic_carrier_tower_gate.json` | PASS | the exact failure of the 40-state five-branch rankwise minimum under four-face support locality, the unique 120-state minimum support-natural carrier as five disjoint S5-covariant D55 face sectors, its eleven-sector Abelian commutant, and—conditional on the uniform phase fiducial—exact C58/C59 Haar compatibility on all twenty K(2,5)-to-K(2,4)-to-K(2,3) chains |
| k26_four_support_carrier | `support_k26_four_support_carrier_gate.json` | PASS | the all-n literal four-support carrier formula dim C_n=24 binom(n,4), its exact support-intersection law and exhaustive 360-state K(2,6) realization, together with the negative theorem that its commutant is C^13 direct-sum M2 direct-sum M2 and the uniform phase effects generate this non-Abelian algebra, falsifying direct extension of C58/C60 strict refoliation |
| k26_overlap_context_refoliation | `support_k26_overlap_context_refoliation_gate.json` | PASS | the absence of an S6-equivariant distinguished-parent pointer, the identification of D59 noncommutativity with coherent inter-support recoupling, the five-dimensional D55 collapse under support expectation, the 0.791643 subnormalization of compressed old roots, and—conditional on support publication—the normalized covariant commuting 105-outcome direct sum of fifteen literal C58 instruments |
| context_first_phase_tower | `support_context_first_phase_tower_gate.json` | PASS | exact context-first descent on all thirty K(2,6)-to-K(2,5)-to-K(2,4) support chains and its inequivalence to C60 already at rank five: effect spans 20 versus 8, generated algebras 25 versus 11, full-span intersection two, with a common D55 quotient only after support dephasing |
| occasional_observer_event | `support_occasional_observer_event_gate.json` | PASS | the CPTP Bernoulli support-publication channel, pure global Stinespring and pure conditional branches, exact multiplicative coherence survival, record-blind diagonal geometry nonresponse, and the necessity of coherent future comparison or explicit record feedback for observer frequency to affect geometry |
| occasional_observer_future_append | `support_occasional_observer_future_append_square_gate.json` | PASS | serial publication-to-feedback causality and its distinction from a same-update joint instrument, plus the first actual K(2,6) observer/anchor append square on which both a coherent support effect and a relational published-record kernel change the later intrinsic relation x<g while remaining positive, pure under dilation, branchwise refoliating and S6 covariant; the opposite response signs prove that observer frequency alone is not a geometry law |
| two_observer_geometry_induction | `support_two_observer_geometry_induction_gate.json` | PASS | the exact two-observer common-future induction trilemma: universal state-independent two-sided projectivity scalarizes classical geometry response; uniform-Omega martingale induction survives with beta_2=(5/4)beta_1 and a nonunique positive lift interval but fixes every unread hazard-averaged geometry marginal; active publication or coherent joint dynamics is required for unconditional geometry drive |
| two_observer_geometry_drift | `support_two_observer_geometry_drift_gate.json` | PASS | the exact affine Doob-drift positivity interval [-1/24,7/48], a nonzero ensemble geometry response on the actual two-observer cell, and the duplicate-publication obstruction to raw event-count drive; the literal log-atom valuation survives the finite order, S6, locality, purity and duplication gates, while D67 later separates it from integer generator count and its use, scale and sign remain unselected |
| three_observer_record_valuation | `support_three_observer_record_valuation_composition_gate.json` | PASS | the exact 1,2,4,7 accessible-algebra atom census on the three-observer four-of-six carrier, the missing-000 non-Boolean defect 3-log2(7), flat duplicate-idempotent endpoint-coboundary composition, and nonselection between Hartley capacity, minimum binary-generator count, and a continuum of lower-context-compatible valuations |
| disjoint_record_capacity_additivity | `support_disjoint_record_capacity_additivity_gate.json` | PASS | the exact nonimplication of Cartesian support and additive common-future drift from Bell/refoliation locality, including a positive nonzero-synergy counterexample; conditional on full tensor support, isomorphism invariance, normalization, monotonicity and tensor additivity, Hartley log dimension is the unique state-independent finite-algebra capacity |
| intrinsic_typed_event_capacity | `support_intrinsic_typed_event_capacity_potential_gate.json` | PASS | the five-dimensional intrinsic operational type signature, composite closure-publication structure, vector-valued hidden/public/seam capacity ledger, exact signed Hartley-Mobius interaction coordinates, scalar-capacity role degeneracy, and nonselection of the covector mapping these features to geometry response |
| stratified_typed_growth | `support_stratified_typed_growth_normalization_gate.json` | PASS | the stratification of causal geometry proposals, conditional publication outcomes and conditional seam fibers; exact factor-nine cylinder overcounting under flat type competition; existence but nonselection of a locally normalized typed response; and failure of global one-move softmax refoliation for unequal local partition functions unless a separate covariant scheduler is supplied |
| overlap_capacity_locality | `support_overlap_capacity_locality_gate.json` | PASS | ambient cycle-increment-only positive weights are Bell local on the full precursor domain only if constant; raw overlap selects a geometric family before that locality test, while precursor-local nonlinear responses remain raw-flat but fail generic normalization; strict current-maxima eligibility loses shared-parent support and gives only chains from a singleton seed; clock rescaling cannot repair embedded jump probabilities; the local-capacity and Doob alternatives are already C53/D52 and D48, not new selected laws |

## Gates

| test | status |
|---|---:|
| all_source_certificates_match_their_declared_scope | PASS |
| every_prediction_has_a_unique_identifier | PASS |
| every_prediction_has_dependencies_scope_source_and_falsifier | PASS |
| every_prediction_uses_one_declared_status | PASS |
| no_open_claim_is_labeled_as_derived | PASS |
| derived_contracts_are_backed_by_non_open_sources | PASS |
| state_and_law_inputs_are_kept_separate_in_the_specification | PASS |
| all_causet_joint_Omega_is_explicitly_unproved | PASS |
| retained_fine_records_and_completed_boundary_interference_are_distinguished | PASS |
| all_causet_boundary_functor_remains_open | PASS |
| finite_contextuality_threshold_is_not_promoted_to_all_causet_functor | PASS |
| finite_scheduler_repair_is_not_promoted_to_selected_resolution_law | PASS |
| finite_resolution_sequence_is_not_promoted_to_an_all_causet_scaling_law | PASS |
| five_cap_saturation_evidence_is_not_promoted_to_a_positive_all_depth_limit | PASS |
| reentrant_eta_family_is_not_called_a_monotone_resolution_law | PASS |
| fixed_carrier_postprocessing_is_not_promoted_to_an_all_causet_functor | PASS |
| inverse_square_defect_theorem_is_scoped_to_the_minimal_comparison | PASS |
| finite_correlated_repair_is_not_promoted_to_recursive_functor | PASS |
| two_step_functor_segment_is_not_promoted_to_all_n_selection | PASS |
| three_step_functor_segment_is_not_promoted_to_all_n_parent_tower | PASS |
| native_reference_obstruction_is_scoped_to_reanchoring | PASS |
| inherited_resolution_schedule_is_conditional_not_derived | PASS |
| all_n_frame_effect_tower_is_not_promoted_to_arbitrary_causet_CP_functor | PASS |
| lambda_one_CP_obstruction_is_not_promoted_to_all_lambda_or_all_causets | PASS |
| archive_Stinespring_lift_is_not_promoted_to_selected_all_causet_dynamics | PASS |
| tensor_mixed_coherence_is_not_called_an_interacting_growth_2_functor | PASS |
| oriented_doublet_reflection_success_is_not_promoted_past_the_associator_hexagon | PASS |
| module_pentagon_pass_is_priced_by_archive_orbit_and_not_promoted_to_all_causets | PASS |
| null_complete_module_instrument_is_provenance_resolved_and_extended_only_by_later_certificates | PASS |
| all_n_context_descent_is_higher_not_strict_and_arbitrary_causet_extraction_is_conditional | PASS |
| causal_shadow_factorization_is_not_called_bare_boundary_filling_independence | PASS |
| fixed_shadow_isotropy_obstruction_is_not_promoted_to_a_global_stack_functor | PASS |
| stacky_common_qutrit_is_not_called_a_selected_global_evaluation_state | PASS |
| three_filling_descent_does_not_promote_pairwise_map_uniqueness_or_select_a_phase | PASS |
| finite_filling_census_separates_arbitrary_lift_freedom_from_unique_coherent_section | PASS |
| Hilbert_retract_is_priced_as_linearization_not_bare_F3_kinematics | PASS |
| characteristic_scan_selects_F3_without_claiming_a_quantum_derivation | PASS |
| isotropy_matched_family_is_limited_to_two_odd_diagonal_certificates | PASS |
| divisibility_theorem_supersedes_literal_odd_diagonal_interpretation | PASS |
| public_modular_quotient_is_not_promoted_to_an_autonomous_growth_state | PASS |
| minimal_provenance_state_is_scoped_and_not_confused_with_the_full_archive | PASS |
| one_event_tower_is_pseudonatural_and_does_not_claim_selected_amplitudes | PASS |
| branch_amplitudes_are_state_data_not_a_derived_Haar_growth_law | PASS |
| holonomy_and_provenance_are_Fourier_dual_not_classically_identical | PASS |
| Fourier_dual_naturality_selects_only_Haar_Born_diagonals_on_finite_support | PASS |
| durable_records_do_not_become_an_unstated_dual_diagonality_postulate | PASS |
| completed_cap_is_not_silently_promoted_to_a_holonomy_read | PASS |
| public_H_is_not_silently_identified_with_geometric_holonomy | PASS |
| theta_closure_lock_is_not_mistaken_for_the_existing_leaf_or_a_fixed_global_record | PASS |
| general_holonomy_ledger_is_not_overstated_as_a_canonical_tensor_or_ordinary_cosheaf | PASS |
| sharp_publication_mechanism_is_classified_without_claiming_its_trigger | PASS |
| existing_growth_trigger_negative_distinguishes_new_fragments_from_shared_source_access | PASS |
| h_blind_append_no_publication_is_all_depth_and_channel_level | PASS |
| fresh_cycle_separates_causal_transport_without_overclaiming_global_Omega | PASS |
| causal_comb_equivalence_is_priced_by_primordial_memory_not_called_a_no_go | PASS |
| all_rank_joint_birth_is_globalized_without_promoting_state_or_trigger_to_a_theorem | PASS |
| seam_TQFT_junction_is_recorded_as_conditional_unit_match_not_physical_TEE | PASS |
| thickened_pointed_TV_gate_keeps_factor_two_and_bridge_scope_honest | PASS |
| pointed_double_boundary_functor_is_explicit_but_physical_selection_remains_conditional | PASS |
| causal_temporal_polarization_obstructs_modular_S_without_overclaiming | PASS |
| polarization_forgetting_restores_modularity_but_is_priced_as_boundary_evaluation | PASS |
| retirement_derives_operational_modularity_without_promoting_coherent_cap_to_law | PASS |
| completed_boundary_hosts_coherent_cap_without_hidden_postselection_or_state_promotion | PASS |
| endpoint_mass_crossover_is_recorded_without_promoting_condensation_to_continuum_QG | PASS |
| retirement_geometry_nonselection_blocks_dimension_claims_until_the_precursor_bridge_exists | PASS |
| canonical_maximal_frontier_is_derived_without_identifying_p_with_q0_or_claiming_backreaction | PASS |
| symmetric_endpoint_kernel_is_exact_backreaction_without_promoting_the_archive_bridge_or_quantum_coherence | PASS |
| provenance_tower_realization_is_chart_safe_but_fails_support_closure_without_overturning_D41 | PASS |
| geometry_fibered_junction_closes_one_decision_without_promoting_overlap_or_continuum | PASS |
| overlapping_junction_composition_requires_exactly_the_derived_seam | PASS |
| three_junction_associator_is_strict_without_promoting_the_pentagon | PASS |
| four_junction_incidence_pentagon_closes_without_erasing_phase_scope | PASS |
| all_n_common_interface_functor_closes_without_promoting_general_covers | PASS |
| triangle_nerve_requires_derived_Cech_cycle_without_claiming_general_descent | PASS |
| filled_triangle_Cech_boundary_kills_only_the_nerve_cycle | PASS |
| general_vertex_overlap_descent_is_closed_without_promoting_shared_edges | PASS |
| two_cell_shared_edge_mapping_cone_separates_seams_from_local_relations | PASS |
| three_cell_total_complex_closes_graph_kinematics_without_promoting_quantum_dynamics | PASS |
| causal_shadow_append_maps_are_homotopy_natural_and_H1_strict | PASS |
| causal_shadow_prism_has_a_strict_positive_Haar_Q_lift_with_priced_phase_scope | PASS |
| projective_refoliation_phase_is_globally_observable_but_schedule_superselected | PASS |
| inequivalent_boundaries_are_compared_only_relative_to_a_specified_common_future | PASS |
| common_refinement_sectors_are_boundary_spans_and_K_is_their_lossy_cohomological_image | PASS |
| CSG_history_weights_induce_only_selector_conditional_classical_span_measures | PASS |
| typed_endpoint_backreaction_repairs_interval_abundance_but_not_midpoint_scaling | PASS |
| CSG_and_retirement_are_not_spliced_into_one_unproved_kernel | PASS |
| strict_fusion_survival_has_the_exact_joint_law_state_cone | PASS |
| half_margin_construction_has_retirement_floor_one_half | PASS |
| fixed_law_scale_does_not_admit_every_cosmological_state | PASS |
| exact_sum_channel_normal_form_is_general_but_does_not_select_record_alignment | PASS |
| finite_heat_full_covariant_purity_no_go_is_not_promoted_to_all_causet_RG | PASS |
| full_covariant_cone_closes_pure_finite_heat_loophole_but_not_mixed_channel_choice | PASS |
| all_causet_edge_Haar_existence_is_not_promoted_to_state_selection | PASS |
| materialized_read_defect_is_record_backaction_not_conservation_failure | PASS |
| view_aware_restriction_closes_deterministic_views_but_only_one_stochastic_record_is_now_integrated | PASS |
| rank_one_publication_is_conditional_new_dynamics_not_a_derived_trigger | PASS |
| publication_process_projectivity_does_not_require_coherence_preserving_partial_trace | PASS |
| no_final_boundary_claim_is_scoped_to_the_conditional_generative_process | PASS |
| growth_drive_nonselection_is_not_misreported_as_a_selected_law | PASS |
| growth_publication_and_clock_are_kept_distinct | PASS |
| amplitude_lift_nonselection_is_separated_from_record_decoherence | PASS |
| future_cap_conditioning_is_not_promoted_to_forward_dynamics | PASS |
| minimal_non_fibre_blind_geometry_amplitude_is_conditional_not_selected | PASS |
| vertex_gauge_and_physical_holonomy_translation_are_not_conflated | PASS |
| global_positive_amplitude_repairs_are_priced_as_harmonic_data | PASS |
| finite_cap_Doob_repair_is_not_promoted_to_autonomous_law | PASS |
| newborn_increment_martingale_is_not_misreported_as_geometry_drive | PASS |
| durable_archive_martingale_freedom_is_kept_distinct_from_compressed_harmonicity | PASS |
| decoration_extension_support_is_not_misreported_as_geometry_selection | PASS |
| raw_fiber_counting_and_supplied_charge_are_priced_as_extra_data | PASS |
| backreaction_origin_normal_form_is_exhaustive_but_not_a_selector | PASS |
| causal_cycle_capacity_is_conditional_and_not_promoted_to_derived_physics | PASS |
| cycle_capacity_geometry_insufficiency_is_recorded_without_measure_smuggling | PASS |
| internal_observer_location_and_effect_nonselection_are_kept_distinct | PASS |
| overlapping_observer_effect_contraction_is_conditional_and_non_scalar | PASS |
| multioutcome_overlap_forces_unsharpness_without_selecting_a_law | PASS |
| actual_carrier_CP_refoliation_is_a_nondemolition_nonselector | PASS |
| prepublication_full_core_refoliation_forces_only_a_conditional_center_quotient | PASS |
| full_internal_covariance_rejects_the_C57_tensor_carrier_as_intrinsic | PASS |
| minimum_joint_covariant_carrier_and_continuity_cost_are_separated | PASS |
| minimum_carrier_phase_frame_is_conditional_informative_and_refoliating | PASS |
| intrinsic_carrier_section_obstruction_is_derived_without_denying_operational_descent | PASS |
| intrinsic_carrier_Haar_descent_recovers_local_M3_without_promoting_C58 | PASS |
| rankwise_minimality_failure_and_support_natural_120_minimum_are_separated | PASS |
| five_branch_phase_tower_is_conditional_and_provenance_retaining | PASS |
| all_rank_four_support_formula_is_derived_without_absolute_minimality_overclaim | PASS |
| rank_six_phase_obstruction_is_derived_without_repair_smuggling | PASS |
| unordered_parent_context_is_derived_without_a_pointer | PASS |
| inter_support_phase_obstruction_is_not_mistaken_for_a_normalized_channel | PASS |
| context_first_phase_repair_is_conditional_not_adopted | PASS |
| context_first_tower_is_natural_but_inequivalent_to_C60 | PASS |
| all_rank_context_first_family_remains_conditional | PASS |
| observer_event_purity_and_geometry_nonresponse_are_derived | PASS |
| occasional_observer_hazard_is_conditional_and_feedback_priced | PASS |
| serial_record_feedback_is_future_directed_without_excluding_joint_birth_reads | PASS |
| observer_future_geometry_responses_exist_but_are_not_selected | PASS |
| universal_two_observer_classical_induction_scalarizes | PASS |
| Omega_relative_geometry_induction_is_martingale_not_drive | PASS |
| affine_active_drift_interval_and_event_count_obstruction_are_derived | PASS |
| accessible_record_algebra_drift_is_conditional_not_gravity | PASS |
| three_observer_atom_census_corrects_generator_language_without_breaking_composition | PASS |
| higher_context_record_valuation_remains_a_conditional_family | PASS |
| Bell_and_refoliation_locality_do_not_imply_extensive_geometry_drive | PASS |
| Hartley_uniqueness_requires_explicit_tensor_extensivity_and_no_synergy | PASS |
| intrinsic_event_roles_form_a_vector_ledger_not_a_selected_geometry_law | PASS |
| signed_capacity_potential_geometry_response_is_kept_conditional | PASS |
| typed_growth_roles_are_stratified_before_normalization | PASS |
| finite_typed_growth_process_is_existence_not_selection | PASS |
| uniform_Haar_state_is_a_conditional_not_derived_prediction | PASS |
| ambient_cycle_response_is_not_mistaken_for_a_causally_local_read | PASS |
| overlap_audit_does_not_reopen_old_capacity_or_clock_repairs | PASS |
| continuum_quantum_gravity_remains_open | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Synthesis uses exact source certificates and the new compatibility cone is an algebraic inequality. |
| 2. Observable well-defined | CLEAN | Every prediction names its register, scope, dependencies, and falsifier. |
| 3. Smuggled assumptions | CLEAN | Geometry couplings, decoration, active handles, winding, Haar prior, and branch independence are labeled as inputs or bridges. |
| 4. Physical vs artifact | CLEAN | Birth index and natural labels never appear as observables; only causal/read-closure data do. |
| 5. Effect size | CLEAN | Exact intervals and order-one state variations replace qualitative claims. |
| 6. Simplest alternative | CLEAN | The present backreaction is identified as diagonal semiclassical feedback, not geometry superposition. |
| 7. Falsifiability | CLEAN | Every ledger entry carries a concrete falsifier or an explicit construction/obstruction criterion. |

Reproduction:

```text
python working/support_law_state_toy_model_synthesis_gate.py
```
