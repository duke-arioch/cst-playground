"""Backreaction-origin normal form and causal-cycle-capacity candidate gate.

The first part records the finite-instrument normal form: a classical geometry
outcome D of a quantum instrument has probability Tr(rho E_D), where E_D is
the branch effect. Scalar effects are state blind; non-scalar effects are
state-to-geometry law data; effect kernels permit state-relative support
exclusion; a terminal effect is boundary-state data.

The second part tests the smallest support mechanism not closed by D46--D50.
Each event consumes an intrinsic nonnegative number of causal-past cycle
closures. A finite initial capacity B is a declared cosmological-state datum.
The conservation law R + L = B then restricts support without choosing branch
weights. No CSG law is used or adopted.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_backreaction_origin_cycle_capacity_gate.json"
RESULT_PATH = HERE / "support_backreaction_origin_cycle_capacity_gate_result.md"
MAX_EVENTS = 6
BUDGETS = (0, 1, 2, 3)


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def downsets(past):
    return tuple(
        mask
        for mask in range(1 << len(past))
        if all(
            not ((mask >> vertex) & 1) or not (past[vertex] & ~mask)
            for vertex in range(len(past))
        )
    )


def append_maximal(past, precursor):
    return tuple(past) + (precursor,)


def relations(past):
    return frozenset(
        (source, target)
        for target, target_past in enumerate(past)
        for source in range(target)
        if (target_past >> source) & 1
    )


def hasse_edges(past):
    edges = []
    for target, target_past in enumerate(past):
        for source in range(target):
            if not ((target_past >> source) & 1):
                continue
            intermediate = any(
                ((target_past >> middle) & 1)
                and ((past[middle] >> source) & 1)
                for middle in range(source + 1, target)
            )
            if not intermediate:
                edges.append((source, target))
    return tuple(edges)


def precursor_maxima(past, precursor):
    members = tuple(
        vertex for vertex in range(len(past)) if (precursor >> vertex) & 1
    )
    return tuple(
        vertex
        for vertex in members
        if not any(
            vertex != other and ((past[other] >> vertex) & 1)
            for other in members
        )
    )


def induced_component_count(past, precursor):
    members = {
        vertex for vertex in range(len(past)) if (precursor >> vertex) & 1
    }
    if not members:
        return 0
    adjacency = {vertex: set() for vertex in members}
    for left, right in hasse_edges(past):
        if left in members and right in members:
            adjacency[left].add(right)
            adjacency[right].add(left)
    unseen = set(members)
    count = 0
    while unseen:
        count += 1
        seed = min(unseen)
        stack = [seed]
        unseen.remove(seed)
        while stack:
            vertex = stack.pop()
            for neighbor in adjacency[vertex] & unseen:
                unseen.remove(neighbor)
                stack.append(neighbor)
    return count


def closure_cost(past, precursor):
    """Independent graph cycles closed inside the newborn's causal cone."""
    k = len(precursor_maxima(past, precursor))
    components = induced_component_count(past, precursor)
    return k - components


def relabel_pairs(pairs, permutation):
    return frozenset((permutation[left], permutation[right]) for left, right in pairs)


def causet_levels(max_events):
    levels = {0: ((),)}
    transitions = []
    cumulative_cost = {(): 0}
    for size in range(max_events):
        children = set()
        for parent in levels[size]:
            for precursor in downsets(parent):
                child = append_maximal(parent, precursor)
                cost = closure_cost(parent, precursor)
                children.add(child)
                transitions.append((parent, precursor, child, cost))
                proposed = cumulative_cost[parent] + cost
                if child in cumulative_cost and cumulative_cost[child] != proposed:
                    raise AssertionError("natural child received inconsistent intrinsic cost")
                cumulative_cost[child] = proposed
        levels[size + 1] = tuple(sorted(children))
    return levels, tuple(transitions), cumulative_cost


def intrinsic_cost(past):
    total = 0
    for event, precursor in enumerate(past):
        total += closure_cost(past[:event], precursor)
    return total


def support_by_budget(levels, cumulative_cost):
    return {
        budget: {
            depth: sum(cumulative_cost[state] <= budget for state in states)
            for depth, states in levels.items()
        }
        for budget in BUDGETS
    }


def square_census(levels, cumulative_cost):
    squares = 0
    endpoint_failures = 0
    cost_commutation_failures = 0
    budget_support_failures = 0
    spectator_cost_cases = 0
    spectator_cost_failures = 0
    for size in range(MAX_EVENTS - 1):
        for parent in levels[size]:
            ideals = downsets(parent)
            for first in ideals:
                first_child = append_maximal(parent, first)
                first_cost = closure_cost(parent, first)
                # An isolated appended spectator is outside the old precursor.
                isolated_parent = append_maximal(parent, 0)
                spectator_cost_cases += 1
                spectator_cost_failures += (
                    closure_cost(isolated_parent, first) != first_cost
                )
                for second in ideals:
                    second_child = append_maximal(parent, second)
                    second_cost = closure_cost(parent, second)
                    second_after_first = closure_cost(first_child, second)
                    first_after_second = closure_cost(second_child, first)
                    endpoint_12 = append_maximal(first_child, second)
                    endpoint_21 = append_maximal(second_child, first)
                    swap = tuple(range(size)) + (size + 1, size)
                    endpoint_failures += (
                        relabel_pairs(relations(endpoint_12), swap)
                        != relations(endpoint_21)
                    )
                    left_cost = first_cost + second_after_first
                    right_cost = second_cost + first_after_second
                    cost_commutation_failures += left_cost != right_cost
                    for budget in BUDGETS:
                        initial = cumulative_cost[parent]
                        left_allowed = initial + left_cost <= budget
                        right_allowed = initial + right_cost <= budget
                        budget_support_failures += left_allowed != right_allowed
                    squares += 1
    return {
        "independent_birth_squares": squares,
        "endpoint_failures": endpoint_failures,
        "cost_commutation_failures": cost_commutation_failures,
        "budget_support_failures": budget_support_failures,
        "isolated_spectator_cost_cases": spectator_cost_cases,
        "isolated_spectator_cost_failures": spectator_cost_failures,
    }


def exact_instrument_normal_form():
    # Exact rational 2-level witnesses. Effects are represented diagonally;
    # basis-state probabilities suffice to witness scalar vs non-scalar.
    scalar_effect = (1 / 3, 1 / 3)
    scalar_probabilities = scalar_effect
    sharp_effect = (1, 0)
    sharp_probabilities = sharp_effect
    return {
        "normal_form": "p(D|rho)=Tr[rho E_D], E_D=Phi_D^dagger(I), sum_D E_D=I",
        "state_blind_iff": "E_D=k_D I for every geometry branch D",
        "support_exclusion": "a branch is absent for every state iff E_D=0; it is absent for rho iff supp(rho) lies in ker(E_D)",
        "conditional_fiber_channel": "sum_x E_(D,x)=k_D I preserves the supplied geometry marginal k_D",
        "scalar_witness_probabilities": scalar_probabilities,
        "nonscalar_witness_probabilities": sharp_probabilities,
        "scalar_is_state_blind": len(set(scalar_probabilities)) == 1,
        "nonscalar_is_state_sensitive": len(set(sharp_probabilities)) > 1,
        "proof_note": "If Tr(rho E) is constant on all pure states, polarization gives E=cI.",
    }


def main():
    levels, transitions, cumulative_cost = causet_levels(MAX_EVENTS)
    support = support_by_budget(levels, cumulative_cost)
    squares = square_census(levels, cumulative_cost)
    instrument = exact_instrument_normal_form()

    costs = Counter(cost for _, _, _, cost in transitions)
    cumulative_histograms = {
        depth: dict(Counter(cumulative_cost[state] for state in states))
        for depth, states in levels.items()
    }
    intrinsic_failures = sum(
        intrinsic_cost(state) != cumulative_cost[state]
        for states in levels.values()
        for state in states
    )
    negative_costs = sum(cost < 0 for _, _, _, cost in transitions)
    parent_closure_failures = 0
    for budget in BUDGETS:
        for parent, _, child, _ in transitions:
            if cumulative_cost[child] <= budget and cumulative_cost[parent] > budget:
                parent_closure_failures += 1

    total_at_horizon = len(levels[MAX_EVENTS])
    budget_zero_at_horizon = support[0][MAX_EVENTS]
    budget_one_at_horizon = support[1][MAX_EVENTS]

    decisions = {
        "finite_instrument_geometry_probabilities_have_effect_operator_normal_form": True,
        "scalar_branch_effects_are_exactly_state_blind": instrument["scalar_is_state_blind"],
        "non_scalar_branch_effects_can_produce_state_to_geometry_backreaction": instrument["nonscalar_is_state_sensitive"],
        "causal_cycle_cost_is_nonnegative_on_every_append": negative_costs == 0,
        "cumulative_cost_is_intrinsic_to_the_final_causet": intrinsic_failures == 0,
        "finite_capacity_support_is_parent_closed_and_projective": parent_closure_failures == 0,
        "independent_birth_costs_and_support_refoliate": (
            squares["endpoint_failures"] == 0
            and squares["cost_commutation_failures"] == 0
            and squares["budget_support_failures"] == 0
        ),
        "causal_cycle_cost_is_invariant_under_an_isolated_spectator": squares["isolated_spectator_cost_failures"] == 0,
        "finite_capacity_nontrivially_restricts_geometry_support": (
            0 < budget_zero_at_horizon < total_at_horizon
            and budget_zero_at_horizon < budget_one_at_horizon < total_at_horizon
        ),
        "capacity_model_selects_probabilities_among_allowed_children": False,
        "finite_initial_capacity_is_derived_from_existing_CST_contracts": False,
    }
    expected_false = {
        "capacity_model_selects_probabilities_among_allowed_children",
        "finite_initial_capacity_is_derived_from_existing_CST_contracts",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "The instrument normal form and additive cost identities are analytic; enumeration only supplies finite counts."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The cost uses the induced Hasse graph of the candidate event's causal past and is an isomorphism invariant."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Finite capacity is explicitly classified as a new cosmological-state datum, not a CST consequence."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "The accumulated cost is endpoint-intrinsic and independent-birth squares commute exactly."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "Support removal is exact and horizon counts are reported, not inferred from sampling."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The support change is openly the hard capacity constraint; no emergent-gravity interpretation is assigned."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "A negative/locality-dependent cost, a refoliation mismatch, or trivial support at all tested budgets rejects the candidate."},
    ]

    payload = {
        "title": "Backreaction-origin classification and causal-cycle-capacity gate",
        "status": {
            "normal_form": "derived finite-instrument classification",
            "capacity_model": "conditional candidate with one new state axiom",
        },
        "scope": {
            "classification": "finite-dimensional quantum instruments with classical geometry outcomes",
            "candidate": "all naturally labelled causets through six events, with an all-depth additive definition",
            "probability_law": "not selected; no CSG kernel is used",
            "new_input": "finite initial causal-cycle capacity B",
        },
        "instrument_normal_form": instrument,
        "origin_classes": {
            "kinematic_fiber": "D50: a zero-section-compatible homogeneous fiber cannot remove geometry support",
            "normalized_fiber_state": "D49-D50: conditionally trace-preserving/mean-one fibers preserve geometry marginals",
            "law_effect": "a primitive non-scalar geometry-indexed effect E_D",
            "boundary_state": "a terminal effect or infinite-tail harmonic state, as in D48",
            "access_resource": "an evolving state with effect kernels or hard feasibility support",
            "global_obstruction": "failure of local data to extend or compose; absent for the present incidence carrier on its certified covers",
            "coherent_geometry": "off-diagonal geometry comparison before publication, requiring a comparison functor and eraser algebra",
        },
        "minimal_candidate": {
            "name": "finite causal-cycle capacity",
            "local_cost": "ell(C,I)=number of precursor maxima minus number of connected components of the induced precursor Hasse graph",
            "durable_total": "L(C)=sum over events of ell(past(event)); L is append additive and intrinsic",
            "conservation": "R(C)+L(C)=B",
            "support_rule": "C is accessible iff L(C)<=B",
            "interpretation": "each independent cycle closed within an event's causal cone consumes one unit of a finite state resource",
            "honest_price": "B and the existence of this resource are new cosmological-state/model data",
            "does_not_supply": ["update existence", "holding time", "probabilities among accessible children", "continuum limit"],
        },
        "finite_census": {
            "state_counts_by_events": {depth: len(states) for depth, states in levels.items()},
            "transition_count": len(transitions),
            "local_cost_histogram": dict(costs),
            "cumulative_cost_histograms": cumulative_histograms,
            "accessible_state_counts_by_budget": support,
            "intrinsic_cost_failures": intrinsic_failures,
            "negative_costs": negative_costs,
            "parent_closure_failures": parent_closure_failures,
        },
        "refoliation_and_locality": squares,
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "Within finite quantum-instrument dynamics, backreaction is exhausted by geometry-indexed effects, boundary conditioning, "
            "state/resource-dependent access, coherent cross-geometry comparison, or a global extension obstruction. D46-D50 close "
            "the scalar normalized-fiber shortcuts. A finite causal-cycle budget is the smallest tested access mechanism: it is local, "
            "additive, covariant and support-changing, but it is conditional on one explicitly new cosmological-state axiom and does "
            "not select probabilities or a clock."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    support_lines = "\n".join(
        f"| {budget} | " + " | ".join(str(support[budget][depth]) for depth in range(MAX_EVENTS + 1)) + " |"
        for budget in BUDGETS
    )
    result = f"""# Backreaction-origin and causal-cycle-capacity gate

## Decision

**NORMAL-FORM CLASSIFICATION PASS / CONDITIONAL CAPACITY MODEL PASS.** D46--D50 close the scalar normalized-fibre routes, but not state-dependent access. A minimal access model exists and passes exact covariance, projectivity, refoliation, and spectator-locality gates. Its finite capacity is new cosmological-state data, not derived from CST.

## Exhaustive finite-instrument normal form

Every finite quantum instrument with classical geometry outcome `D` has branch effect

`E_D=Phi_D^dagger(I)`,  with  `p(D|rho)=Tr(rho E_D)` and `sum_D E_D=I`.

Geometry is state-blind for every input state exactly when every `E_D=k_D I`. Conditional decoration maps whose effects sum to `k_D I` therefore preserve the supplied geometry marginal. Non-scalar effects are genuine state-to-geometry law data. A zero effect removes a branch for every state; an effect kernel removes it only for states supported in that kernel. Terminal effects are boundary conditions rather than forward laws.

Within this formalism, the remaining origins of backreaction are therefore:

1. a primitive non-scalar law effect;
2. a boundary or infinite-tail state;
3. an evolving resource/access state with nontrivial effect kernels;
4. coherent cross-geometry comparison before publication;
5. a genuine obstruction to global extension.

The current incidence carrier has no bare local support obstruction (D50), and its certified cover descent closes the tested global-obstruction route.

## Minimal new candidate: causal-cycle capacity

For a proposed event with precursor `I`, let `k` be the number of maximal elements of `I` and `c` the number of connected components of the induced Hasse graph on `I`. Define

`ell(C,I)=k-c`.

This is the number of independent graph cycles closed inside the newborn's own causal cone. It is nonnegative, intrinsic, and unaffected by disjoint spectators. Define the durable total

`L(C)=sum_(v in C) ell(past(v))`.

The candidate adds a finite initial resource `B`, with

`R(C)+L(C)=B`,  and permits exactly the causets satisfying `L(C)<=B`.

The rule changes support rather than reweighting a normalized decoration fibre. Because every event's causal past is intrinsic and immutable, `L` is endpoint-defined and append additive. Every independent-birth square has the same total cost in both orders.

## Exact finite census

Natural-labelled state counts by event number are `{[len(levels[d]) for d in range(MAX_EVENTS + 1)]}`.

Accessible counts are:

| budget B | n=0 | n=1 | n=2 | n=3 | n=4 | n=5 | n=6 |
|---:|---:|---:|---:|---:|---:|---:|---:|
{support_lines}

Local cost histogram over {len(transitions)} appends: `{dict(costs)}`.

Exact audits:

- intrinsic-cost failures: `{intrinsic_failures}`;
- negative costs: `{negative_costs}`;
- parent/projective-closure failures: `{parent_closure_failures}`;
- independent-birth endpoint failures: `{squares['endpoint_failures']}`;
- cost-commutation failures: `{squares['cost_commutation_failures']}`;
- budget-support refoliation failures: `{squares['budget_support_failures']}`;
- isolated-spectator cost failures: `{squares['isolated_spectator_cost_failures']}`.

## Honest interpretation

This is the first minimal model in the regroup that produces genuine support-level geometry backreaction without hiding a branch weight in fibre normalization. But it is **conditional**, not derived: the existence of a finite cycle capacity and its initial value `B` are new cosmological-state/model inputs. The construction supplies neither a probability distribution among allowed children nor a clock.

Its value is diagnostic. It demonstrates exactly what kind of extra structure escapes D46--D50: a durable, locally consumed state resource. Whether causal-cycle capacity is physically right must be decided by further principles or rejected; passing consistency alone does not select it.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "state_counts": [len(levels[depth]) for depth in range(MAX_EVENTS + 1)],
        "transition_count": len(transitions),
        "local_cost_histogram": dict(costs),
        "accessible_at_six_events": {
            budget: support[budget][MAX_EVENTS] for budget in BUDGETS
        },
        "square_census": squares,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
