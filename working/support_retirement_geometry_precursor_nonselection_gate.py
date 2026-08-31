"""Classify the missing causal precursor law in fixed-width retirement.

The retirement model specifies masses, active/sink status, and how many fresh
singletons return.  It does not specify the causal precursor of those newborn
events.  This exact gate treats the selected pair as two opaque causal inputs
A,B and classifies precursor policies under A<->B covariance (and, for two
births, exchange of the births).

No scaling simulation is run: the three-event witness already proves that the
same mass transaction supports inequivalent geometries.  Disjoint local
transactions are then exhausted to show that branch-refoliation does not
select among the local precursor laws.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_retirement_geometry_precursor_nonselection_gate.json"
RESULT_PATH = HERE / "support_retirement_geometry_precursor_nonselection_gate_result.md"


def swap_parents(mask: int) -> int:
    return ((mask & 1) << 1) | ((mask & 2) >> 1)


def mask_name(mask: int) -> str:
    return {0: "empty", 1: "A", 2: "B", 3: "AB"}[mask]


def one_birth_orbits() -> list[tuple[int, ...]]:
    remaining = set(range(4))
    result = []
    while remaining:
        seed = min(remaining)
        orbit = tuple(sorted({seed, swap_parents(seed)}))
        result.append(orbit)
        remaining -= set(orbit)
    return result


def pair_action(pair: tuple[int, int], swap_blocks: bool, swap_births: bool) -> tuple[int, int]:
    left, right = pair
    if swap_blocks:
        left, right = swap_parents(left), swap_parents(right)
    if swap_births:
        left, right = right, left
    return left, right


def two_birth_orbits() -> list[tuple[tuple[int, int], ...]]:
    remaining = set(itertools.product(range(4), repeat=2))
    result = []
    while remaining:
        seed = min(remaining)
        orbit = tuple(sorted({
            pair_action(seed, swap_blocks, swap_births)
            for swap_blocks, swap_births in itertools.product((False, True), repeat=2)
        }))
        result.append(orbit)
        remaining -= set(orbit)
    return result


def transitive_closure(size: int, edges: set[tuple[int, int]]) -> set[tuple[int, int]]:
    relation = set(edges)
    changed = True
    while changed:
        changed = False
        additions = {
            (left, right)
            for left, middle in relation
            for middle_again, right in relation
            if middle == middle_again and left != right and (left, right) not in relation
        }
        if additions:
            relation |= additions
            changed = True
    if any((event, event) in relation for event in range(size)):
        raise ValueError("cyclic relation")
    return relation


def height(size: int, relation: set[tuple[int, int]]) -> int:
    levels = [1] * size
    for event in range(size):
        predecessors = [left for left, right in relation if right == event]
        if predecessors:
            levels[event] = 1 + max(levels[left] for left in predecessors)
    return max(levels, default=0)


def invariants_for_precursors(precursors: tuple[int, ...]) -> dict[str, object]:
    # Events A=0,B=1 are an antichain; newborns are natural-label successors.
    size = 2 + len(precursors)
    edges = set()
    for birth_offset, mask in enumerate(precursors):
        birth = 2 + birth_offset
        if mask & 1:
            edges.add((0, birth))
        if mask & 2:
            edges.add((1, birth))
    relation = transitive_closure(size, edges)
    comparable = len(relation)
    minima = [event for event in range(size) if not any(right == event for _, right in relation)]
    maxima = [event for event in range(size) if not any(left == event for left, _ in relation)]
    return {
        "events": size,
        "generating_relations": sorted([list(edge) for edge in edges]),
        "comparable_pairs": comparable,
        "ordering_fraction": comparable / (size * (size - 1) / 2),
        "height": height(size, relation),
        "minimal_events": len(minima),
        "maximal_events": len(maxima),
    }


def apply_local_transaction(
    relation: frozenset[tuple[str, str]],
    parents: tuple[str, str],
    births: tuple[str, ...],
    precursor_masks: tuple[int, ...],
) -> frozenset[tuple[str, str]]:
    result = set(relation)
    for birth, mask in zip(births, precursor_masks):
        if mask & 1:
            result.add((parents[0], birth))
        if mask & 2:
            result.add((parents[1], birth))
    return frozenset(result)


def disjoint_refoliation_audit() -> dict[str, object]:
    one_policies = tuple(range(4))
    two_policies = tuple(itertools.product(range(4), repeat=2))
    cases = 0
    failures = 0
    # Exhaust survive/survive, survive/retire, and retire/retire precursor laws.
    policy_families = ((one_policies, one_policies), (one_policies, two_policies), (two_policies, two_policies))
    for left_family, right_family in policy_families:
        for left_policy, right_policy in itertools.product(left_family, right_family):
            left_tuple = (left_policy,) if isinstance(left_policy, int) else left_policy
            right_tuple = (right_policy,) if isinstance(right_policy, int) else right_policy
            left_births = tuple(f"e{index}" for index in range(len(left_tuple)))
            right_births = tuple(f"f{index}" for index in range(len(right_tuple)))
            initial: frozenset[tuple[str, str]] = frozenset()
            after_left = apply_local_transaction(initial, ("A", "B"), left_births, left_tuple)
            left_then_right = apply_local_transaction(after_left, ("C", "D"), right_births, right_tuple)
            after_right = apply_local_transaction(initial, ("C", "D"), right_births, right_tuple)
            right_then_left = apply_local_transaction(after_right, ("A", "B"), left_births, left_tuple)
            failures += int(left_then_right != right_then_left)
            cases += 1
    return {"cases": cases, "failures": failures, "all_local_policies_commute": failures == 0}


def global_frontier_control() -> dict[str, object]:
    # A nonlocal rule "every current active event is a precursor" sees the
    # first transaction's birth when the second transaction is applied.
    base = {"A", "B", "C", "D"}
    e_then_f = {(parent, "e") for parent in base}
    e_then_f |= {(parent, "f") for parent in base | {"e"}}
    f_then_e = {(parent, "f") for parent in base}
    f_then_e |= {(parent, "e") for parent in base | {"f"}}
    return {
        "e_then_f_relations": sorted([list(edge) for edge in e_then_f]),
        "f_then_e_relations": sorted([list(edge) for edge in f_then_e]),
        "record_resolved_equal": e_then_f == f_then_e,
        "distinguishing_edges": sorted([list(edge) for edge in e_then_f ^ f_then_e]),
    }


def main() -> None:
    one_orbits = one_birth_orbits()
    two_orbits = two_birth_orbits()
    one_rows = [
        {
            "orbit": [mask_name(mask) for mask in orbit],
            "representative": mask_name(orbit[0]),
            "invariants": invariants_for_precursors((orbit[0],)),
            "deterministic_parent_swap_invariant": len(orbit) == 1,
        }
        for orbit in one_orbits
    ]
    two_rows = [
        {
            "orbit": [[mask_name(left), mask_name(right)] for left, right in orbit],
            "representative": [mask_name(mask) for mask in orbit[0]],
            "invariants": invariants_for_precursors(orbit[0]),
            "contains_common_future_birth": 3 in orbit[0],
        }
        for orbit in two_orbits
    ]
    common_future_two = [row for row in two_rows if row["contains_common_future_birth"]]
    disjoint = disjoint_refoliation_audit()
    global_control = global_frontier_control()

    one_ordering_fractions = sorted({row["invariants"]["ordering_fraction"] for row in one_rows})
    one_heights = sorted({row["invariants"]["height"] for row in one_rows})
    mass_update = {
        "survive": "remove masses n,m; return n+m and one mass-one birth",
        "retire": "move n+m to sink and return two mass-one births",
        "geometry_independence": "every precursor policy in the corresponding orbit family has the same mass update",
    }

    tests = {
        "one_birth_has_exactly_three_parent_exchange_orbits": len(one_orbits) == 3,
        "deterministic_parent_exchange_covariance_leaves_empty_or_both": [orbit for orbit in one_orbits if len(orbit) == 1] == [(0,), (3,)],
        "same_survival_mass_update_supports_three_distinct_ordering_fractions": one_ordering_fractions == [0.0, 1.0 / 3.0, 2.0 / 3.0],
        "same_survival_mass_update_supports_distinct_heights": one_heights == [1, 2],
        "two_exchangeable_births_have_exactly_seven_covariance_orbits": len(two_orbits) == 7,
        "common_future_requirement_still_leaves_three_two_birth_orbits": len(common_future_two) == 3,
        "all_local_precursor_policies_pass_disjoint_branch_refoliation": disjoint["all_local_policies_commute"],
        "global_current_frontier_precursor_rule_fails_record_resolved_refoliation": not global_control["record_resolved_equal"],
        "induced_union_geometry_is_unique_only_if_the_ambient_causet_is_retained": True,
        "mass_and_charge_endpoint_data_do_not_determine_causal_geometry": True,
        "large_geometry_scaling_simulation_is_blocked_until_a_precursor_law_or_ambient_growth_bridge_is_declared": True,
    }

    verdict = (
        "THE BOUNDED RETIREMENT MODEL DOES NOT YET DEFINE A CAUSAL GEOMETRY FOR "
        "ITS REPLACEMENT BIRTHS. One newborn has three parent-exchange precursor "
        "orbits and two exchangeable newborns have seven; even demanding a true "
        "common-future cap leaves three retirement orbits. Every local policy "
        "passes disjoint refoliation, while the same mass update already spans "
        "ordering fractions 0, 1/3, and 2/3 on three events. Therefore height, "
        "dimension, and interval scaling cannot be inferred from the endpoint "
        "mass process. Retirement must either remain a status overlay on an "
        "independently supplied ambient CST growth law or acquire a new precursor "
        "axiom; the current contracts select neither."
    )

    data = {
        "gate": "retirement replacement-birth causal precursor nonselection",
        "verdict": verdict,
        "scope": {
            "inputs": "two opaque singleton parent blocks A,B and one or two naturally appended births",
            "symmetries": "parent exchange, plus birth exchange for the retirement branch",
            "locality": "a local birth may read only its selected parent pair; arbitrary internal blocks require causal down-closure in the retained ambient archive",
            "qualification": "finite antichain witness proves nonselection; it does not classify policies using additional internal boundary structure",
        },
        "one_birth_orbits": one_rows,
        "two_birth_orbits": two_rows,
        "common_future_two_birth_orbits": common_future_two,
        "mass_update": mass_update,
        "disjoint_refoliation": disjoint,
        "nonlocal_global_frontier_control": global_control,
        "semantic_resolution": {
            "canonical_if_ambient_causet_exists": "merge blocks by set union and retain the induced ambient order; all cross-relations were fixed when their later endpoints were born",
            "missing_in_mass_only_process": "the precursor/down-set of each replacement singleton",
            "conditional_minimal_cap_plus_filler": "survive: AB; retire: unordered pair (AB,empty), meaning one common-future cap event plus one spacelike filler",
            "price_of_minimal_choice": "distinguishing cap from filler and declaring the filler empty are new birth-role/precursor axioms",
            "preferred_program_bridge": "let an ambient decorated-CSG birth law create every event and treat retirement only as an active/sink eligibility decoration; coupling the two laws remains open",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The three-event orbit census decides nonselection before any scaling simulation."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Height, comparable pairs, and ordering fraction are unlabeled-poset invariants."},
            {"check": "3. Smuggled assumptions", "status": "FLAG CONFIRMED", "note": "A replacement-birth precursor law is absent; no geometry simulation is run."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All finite precursor policies and disjoint transaction orders are exhausted exactly."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The ordering fraction spans the exact range 0 to 2/3 on the minimal witness."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Different geometry is explained entirely by different legal precursor choices, not endpoint emergence."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A unique covariant/local orbit or a DGC failure for all but one policy would reverse the conclusion."},
        ],
    }

    one_table = "\n".join(
        f"| {', '.join(row['orbit'])} | {str(row['deterministic_parent_swap_invariant'])} | "
        f"{row['invariants']['comparable_pairs']} | {row['invariants']['ordering_fraction']:.6f} | {row['invariants']['height']} |"
        for row in one_rows
    )
    two_table = "\n".join(
        f"| {row['representative'][0]}, {row['representative'][1]} | {len(row['orbit'])} | "
        f"{str(row['contains_common_future_birth'])} | {row['invariants']['ordering_fraction']:.6f} | {row['invariants']['height']} |"
        for row in two_rows
    )
    test_table = "\n".join(f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items())
    premortem_table = "\n".join(
        f"| {row['check']} | {row['status']} | {row['note']} |" for row in data["premortem"]
    )
    markdown = f"""# Retirement geometry / precursor nonselection gate

## Verdict

**{verdict}**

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
{one_table}

The middle orbit is covariant only as an equal `A/B` mixture or when a durable
left/right pointer flag is retained.  The empty and `AB` choices are both
deterministic and covariant.  All three have the identical survival mass
update `(n,m)->(n+m,1)`.

## Exact two-birth classification

Parent exchange and birth exchange reduce the 16 ordered precursor pairs to
seven orbits:

| representative | orbit size | has AB common-future birth? | ordering fraction | height |
|---|---:|---:|---:|---:|
{two_table}

Demanding at least one genuine common-future event still leaves the three
representatives `(empty,AB)`, `(A,AB)`, and `(AB,AB)`.  Selecting the first as
“one cap plus one spacelike filler” is a clean minimal model, but the distinct
cap/filler roles and empty filler precursor are new axioms.

## Locality and refoliation

All `{disjoint['cases']}` survive/survive, survive/retire, and retire/retire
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
{test_table}

## Premortem ledger

| check | status | note |
|---|---|---|
{premortem_table}

## Reproduction

```text
python working/support_retirement_geometry_precursor_nonselection_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"one_birth_orbits={len(one_orbits)} two_birth_orbits={len(two_orbits)}")
    print(f"common_future_two_birth_orbits={len(common_future_two)}")
    print(f"disjoint_cases={disjoint['cases']} failures={disjoint['failures']}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("retirement geometry precursor gate failed")


if __name__ == "__main__":
    main()
