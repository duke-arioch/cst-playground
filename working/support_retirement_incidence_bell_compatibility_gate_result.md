# Retirement / incidence / Bell compatibility gate

## Verdict

**RETIREMENT IS COMPATIBLE WITH THE `Z3` INCIDENCE/HOMOLOGY CORE, AND IT OPENS
A NONTRIVIAL LOCAL BACKREACTION CHANNEL.**

The correct representation is decisive.  Geometry, edge decorations, and
their quantum archive are immutable.  Retirement changes only whether a block
handle is eligible for future growth.  The unsigned incidence-image ledger,
oriented `H1` ledger, and reduced-`H0` interface flux are retained as distinct
objects.

## Archive versus active projection

On the four-edge causal diamond, the full archive has

```text
dim H1(oriented incidence) = 1,
dim coker(unsigned B)      = 1.
```

Toggling one edge's active status changes none of the 81 archived decoration
states or vertex registers.  The rejected active-only projection behaves very
differently: it changes the unsigned vertex register on
`2/3` of all
decorations and collapses the diamond cycle rank from one to zero.

The failure cannot be repaired from the visible active labels.  For every one
of the 27 three-edge records, the forgotten
edge permits all three archive holonomies.  Pointer-only reconstruction has
lost `log2(3)=1.584963` bits.  Exact
read reactivation is possible only because the archived edge label and its
interface records were never removed.

This also preserves an earlier correction: `coker(B)` for unsigned incidence
is not ordinary graph `H1`.  The one-edge control has dimensions
`3` and
`0`, respectively.

## Incidence flow and retirement status

All 1944 exact squares
between a legal edge-decoration shift and retirement of a disjoint handle
commute on both the edge decoration and induced vertex register.  The earlier
growth census remains inherited intact: same-sign incidence flow closes on
100% of stage-4 moves, while neutral and single-site controls close on 0%.

No claim is made for overlapping operations: an incidence flow on a retired
edge is simply not an enabled active move.  Its archived label nevertheless
continues to exist.

## The new connection: decoration controls persistence

Use the cap-boundary read

```text
g = z_0-z_1 mod 3
```

and the charge-conjugation-covariant hazard

```text
rho(0)=1/5,    rho(1)=rho(2)=1/3.
```

The pair selector remains constant.  Decoration affects only whether the
already-selected merged lineage survives or retires.  Across
324 disjoint incidence shifts the
hazard residual is exactly zero; overlapping shifts change it on
`2/3` of cases, as a genuinely local
backreaction should.  All 81
survive-left/survive-right/retire product squares commute exactly.

This avoids the additive-ledger no-go because `rho(g)` is a local instrument
branch probability, not a nonlinear contribution to the globally normalized
pair competition.

## Register-aware Bell gate

When a boundary-neutral archived cycle `y` is unread, the retirement effect
factors as

```text
E_retire = sum_g rho(g)|g><g| tensor I_y.
```

The largest spectator-induced retirement/survival odds residual is exactly
zero.  A forbidden control lets the same unread `y` halve the hazard.  Its
effects remain positive and normalized, but its Bell odds shift by
`3/10`.  Thus normalization alone
does not manufacture the pass.

If a reactivated attachment meets the cap through a disconnected overlap, its
reduced-`H0` cut flux is not neutral: it must re-enter the declared read as an
orthogonal sector.  The inherited flux-conditioned instrument remains CP and
covariant to `4.885e-15` and
`2.479e-17`.  Coherently
erasing that archived flux shifts a Bell ratio by
`1.000000` and remains forbidden.

Here “reactivation” means re-exposing archived memory in a later causal read;
it does not return retired mass to the coagulating active pool.

## Infrared stability with local backreaction

The non-gel mechanism survives any state-dependent local hazard with a
strictly positive floor.  For every selected pair, retirement changes both
`M^2` and `Q` less than survival.  Therefore replacing `rho(g)` by
`rho_min=1/5` gives a pointwise upper drift bound.  Exhausting
809,250 pair/state/read cases gives zero
violations.  The all-mass signs are analytic: for pair mass `U=n+m>=2` and
`K>=3`, `M>=U+1`, so

```text
Delta_retire(M^2)-Delta_survive(M^2)
 = 2M(1-U)+(U-2)^2-1 <= 5-4U-U^2 < 0,

Delta_retire(Q)-Delta_survive(Q)=1-U^2<0.
```

In particular,

```text
E[Delta M|S] <= 1+rho_min-(2 rho_min/K)M,
```

with stationary mass scale at most `3K`; the previous `M^2` and `Q` Foster
bounds follow from the same pointwise domination.

## Consequence

This is a stronger connection than “charge is conserved.”  The decorated CST
ledger can govern **causal persistence**—which merged structures remain on the
active frontier—while the pair selector stays in its constant DGC-compatible
class.  The immutable archive simultaneously explains why retirement does not
destroy incidence or homological memory.

The consistency problem is therefore solved for this minimal join.  The
remaining problem is selection: covariance and Bell locality allow a family
of positive local hazards and do not determine `rho(0)`, `rho(1)=rho(2)`, or
their scale.  The next gate should classify this family under block-fusion
composition and evaluation/boundary-state consistency rather than fit another
coupling.

## Gates

| test | status |
|---|---|
| diamond_archive_has_one_H1_and_one_unsigned_cokernel_dimension | PASS |
| retirement_status_does_not_change_archive_vertex_registers | PASS |
| active_projection_wrongly_changes_vertex_registers_on_two_thirds_of_decorations | PASS |
| active_projection_wrongly_erases_the_diamond_H1_cycle | PASS |
| forgetting_the_retired_edge_leaves_all_three_holonomies_ambiguous | PASS |
| archive_backed_read_reactivation_restores_the_exact_decoration | PASS |
| unsigned_cokernel_and_oriented_H1_are_kept_distinct | PASS |
| disjoint_incidence_flows_and_retirement_status_maps_commute | PASS |
| local_Z3_retirement_hazard_is_charge_conjugation_covariant | PASS |
| disjoint_incidence_shifts_cannot_change_the_local_hazard | PASS |
| overlapping_incidence_shifts_can_change_the_local_hazard | PASS |
| all_local_hazard_disjoint_outcome_branches_commute | PASS |
| unread_boundary_neutral_cycles_preserve_retirement_Bell_odds | PASS |
| forbidden_hidden_cycle_coupling_is_positive_normalized_but_Bell_nonlocal | PASS |
| positive_hazard_floor_retains_M2_and_Q_drift_upper_bounds | PASS |
| retirement_is_strictly_more_stabilizing_than_survival_for_M2_and_Q | PASS |
| inherited_incidence_flow_closure_still_passes | PASS |
| inherited_reduced_H0_cut_flux_conditioned_Bell_gate_still_passes | PASS |
| coherent_cut_flux_erasure_remains_a_reactivation_falsifier | PASS |
| decorations_backreact_through_local_persistence_not_pair_selection | PASS |
| hazard_function_and_rho_scale_are_not_derived | PASS |
| continuum_quantum_gravity_is_not_established | PASS |


## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The diamond incidence algebra, branch products, Bell odds, and drift domination are exact finite calculations. |
| 2. Observable well-defined | CLEAN | Unsigned incidence image, oriented H1, reduced-H0 cut flux, and active status are not conflated. |
| 3. Smuggled assumptions | FLAG PRICED | The local hazard function is a new dynamical choice; only its compatibility, not its derivation, is claimed. |
| 4. Physical vs artifact | CLEAN | Retirement is a local status branch and the hazard reads a causal boundary register, not birth step or age. |
| 5. Effect size | CLEAN | Allowed residuals are exact zero; the active-only and hidden-spectator controls fail on order-one fractions/ratios. |
| 6. Simplest alternative | CLEAN | The pass is not bookkeeping conservation: projecting onto active handles fails explicitly on two thirds of decorations. |
| 7. Falsifiability | CLEAN | Any changed archived sector, nonzero disjoint hazard residual, branch-cylinder defect, or loss of the positive hazard floor rejects the join. |

Reproduction:

```text
python working/support_retirement_incidence_bell_compatibility_gate.py
```
