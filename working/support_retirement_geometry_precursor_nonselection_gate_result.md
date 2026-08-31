# Retirement geometry / precursor nonselection gate

## Verdict

**THE BOUNDED RETIREMENT MODEL DOES NOT YET DEFINE A CAUSAL GEOMETRY FOR ITS REPLACEMENT BIRTHS. One newborn has three parent-exchange precursor orbits and two exchangeable newborns have seven; even demanding a true common-future cap leaves three retirement orbits. Every local policy passes disjoint refoliation, while the same mass update already spans ordering fractions 0, 1/3, and 2/3 on three events. Therefore height, dimension, and interval scaling cannot be inferred from the endpoint mass process. Retirement must either remain a status overlay on an independently supplied ambient CST growth law or acquire a new precursor axiom; the current contracts select neither.**

## The missing rule

For an ambient causet, the order on a union of two existing blocks is already
fixed: take the induced subcauset.  Append-only growth cannot add a new
relation between two old events later.  The mass-only retirement process does
not retain enough information to perform that construction and, more
specifically, never states the precursor down-set of a replacement singleton.

## Exact one-birth classification

For two singleton parents `A,B`, a new event has four literal precursor
subsets.  Parent exchange gives three orbits:

| precursor orbit | deterministic exchange invariant? | comparable pairs | ordering fraction | height |
|---|---:|---:|---:|---:|
| empty | True | 0 | 0.000000 | 1 |
| A, B | False | 1 | 0.333333 | 2 |
| AB | True | 2 | 0.666667 | 2 |

The middle orbit is covariant only as an equal `A/B` mixture or when a durable
left/right pointer flag is retained.  The empty and `AB` choices are both
deterministic and covariant.  All three have the identical survival mass
update `(n,m)->(n+m,1)`.

## Exact two-birth classification

Parent exchange and birth exchange reduce the 16 ordered precursor pairs to
seven orbits:

| representative | orbit size | has AB common-future birth? | ordering fraction | height |
|---|---:|---:|---:|---:|
| empty, empty | 1 | False | 0.000000 | 1 |
| empty, A | 4 | False | 0.166667 | 2 |
| empty, AB | 2 | True | 0.333333 | 2 |
| A, A | 2 | False | 0.333333 | 2 |
| A, B | 2 | False | 0.333333 | 2 |
| A, AB | 4 | True | 0.500000 | 2 |
| AB, AB | 1 | True | 0.666667 | 2 |

Demanding at least one genuine common-future event still leaves the three
representatives `(empty,AB)`, `(A,AB)`, and `(AB,AB)`.  Selecting the first as
“one cap plus one spacelike filler” is a clean minimal model, but the distinct
cap/filler roles and empty filler precursor are new axioms.

## Locality and refoliation

All `336` survive/survive, survive/retire, and retire/retire
combinations of literal local precursor policies commute exactly on disjoint
parent pairs.  Thus the branch-resolved DGC square does not select an orbit.
The nonlocal control in which every current active event is a precursor fails
record-resolved refoliation: it adds `e<f` in one order and `f<e` in the other.

## Consequence for the endpoint

The endpoint mass-condensation law remains valid for the declared mass/status
process.  But its masses do not determine height, ordering fraction, interval
abundance, dimension, or manifoldlikeness.  A large geometry simulation at
this stage would measure an inserted precursor convention.

The architecturally clean route is to let the ambient decorated-CSG law assign
every newborn precursor and treat retirement as an eligibility/backreaction
decoration on that causet.  The project has so far kept passive CSG and bounded
retirement as separate geometry-law variants; their coupled kernel is now the
load-bearing missing bridge.

## Gates

| test | status |
|---|---:|
| one_birth_has_exactly_three_parent_exchange_orbits | PASS |
| deterministic_parent_exchange_covariance_leaves_empty_or_both | PASS |
| same_survival_mass_update_supports_three_distinct_ordering_fractions | PASS |
| same_survival_mass_update_supports_distinct_heights | PASS |
| two_exchangeable_births_have_exactly_seven_covariance_orbits | PASS |
| common_future_requirement_still_leaves_three_two_birth_orbits | PASS |
| all_local_precursor_policies_pass_disjoint_branch_refoliation | PASS |
| global_current_frontier_precursor_rule_fails_record_resolved_refoliation | PASS |
| induced_union_geometry_is_unique_only_if_the_ambient_causet_is_retained | PASS |
| mass_and_charge_endpoint_data_do_not_determine_causal_geometry | PASS |
| large_geometry_scaling_simulation_is_blocked_until_a_precursor_law_or_ambient_growth_bridge_is_declared | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The three-event orbit census decides nonselection before any scaling simulation. |
| 2. Observable well-defined | CLEAN | Height, comparable pairs, and ordering fraction are unlabeled-poset invariants. |
| 3. Smuggled assumptions | FLAG CONFIRMED | A replacement-birth precursor law is absent; no geometry simulation is run. |
| 4. Physical vs artifact | CLEAN | All finite precursor policies and disjoint transaction orders are exhausted exactly. |
| 5. Effect size | CLEAN | The ordering fraction spans the exact range 0 to 2/3 on the minimal witness. |
| 6. Simplest alternative | CLEAN | Different geometry is explained entirely by different legal precursor choices, not endpoint emergence. |
| 7. Falsifiability | CLEAN | A unique covariant/local orbit or a DGC failure for all but one policy would reverse the conclusion. |

## Reproduction

```text
python working/support_retirement_geometry_precursor_nonselection_gate.py
```
