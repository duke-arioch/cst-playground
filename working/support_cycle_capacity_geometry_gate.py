"""Exact geometry diagnostics for the conditional causal-cycle-capacity model.

This is a support test, not a probability-law simulation.  It first applies
the analytic chain/antichain counterexample, then enumerates naturally labelled
causets through seven events.  Counting-measure means are reported only as
diagnostics; extrema and support inclusion are measure independent.
"""

from __future__ import annotations

import json
from collections import Counter, deque
from fractions import Fraction
from math import comb
from pathlib import Path

from support_backreaction_origin_cycle_capacity_gate import (
    causet_levels,
    hasse_edges,
    intrinsic_cost,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_cycle_capacity_geometry_gate.json"
RESULT_PATH = HERE / "support_cycle_capacity_geometry_gate_result.md"
MAX_EVENTS = 7
BUDGETS = (0, 1, 2, 3)


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def descendants(past):
    result = [0] * len(past)
    for child, ancestors in enumerate(past):
        for parent in range(child):
            if (ancestors >> parent) & 1:
                result[parent] |= 1 << child
    return tuple(result)


def height(past):
    heights = [1] * len(past)
    for child, ancestors in enumerate(past):
        if ancestors:
            heights[child] = 1 + max(
                heights[parent]
                for parent in range(child)
                if (ancestors >> parent) & 1
            )
    return max(heights, default=0)


def width(past):
    """Dilworth width via bipartite maximum matching."""
    n = len(past)
    desc = descendants(past)
    adjacency = [
        tuple(vertex for vertex in range(n) if (desc[left] >> vertex) & 1)
        for left in range(n)
    ]
    pair_left = [-1] * n
    pair_right = [-1] * n
    distance = [0] * n
    infinity = n + 1

    def breadth_first():
        queue = deque()
        shortest = infinity
        for left in range(n):
            if pair_left[left] == -1:
                distance[left] = 0
                queue.append(left)
            else:
                distance[left] = infinity
        while queue:
            left = queue.popleft()
            if distance[left] >= shortest:
                continue
            for right in adjacency[left]:
                partner = pair_right[right]
                if partner == -1:
                    shortest = distance[left] + 1
                elif distance[partner] == infinity:
                    distance[partner] = distance[left] + 1
                    queue.append(partner)
        return shortest != infinity

    def depth_first(left):
        for right in adjacency[left]:
            partner = pair_right[right]
            if partner == -1 or (
                distance[partner] == distance[left] + 1 and depth_first(partner)
            ):
                pair_left[left] = right
                pair_right[right] = left
                return True
        distance[left] = infinity
        return False

    matching = 0
    while breadth_first():
        for left in range(n):
            if pair_left[left] == -1 and depth_first(left):
                matching += 1
    return n - matching


def interval_counts(past):
    desc = descendants(past)
    counts = [0] * max(len(past) - 1, 1)
    for top, ancestors in enumerate(past):
        for bottom in range(top):
            if not ((ancestors >> bottom) & 1):
                continue
            interior = (desc[bottom] & ancestors).bit_count()
            counts[interior] += 1
    return tuple(counts)


def geometry_metrics(past):
    n = len(past)
    relation_count = sum(mask.bit_count() for mask in past)
    return {
        "relations": relation_count,
        "ordering_fraction": Fraction(relation_count, comb(n, 2)) if n >= 2 else Fraction(0),
        "height": height(past),
        "width": width(past),
        "Hasse_edges": len(hasse_edges(past)),
        "interval_counts": interval_counts(past),
    }


def empty_accumulator(interval_slots):
    return {
        "count": 0,
        "sums": {
            "relations": 0,
            "ordering_fraction": Fraction(0),
            "height": 0,
            "width": 0,
            "Hasse_edges": 0,
        },
        "mins": {},
        "maxs": {},
        "interval_sums": [0] * interval_slots,
    }


def update_accumulator(accumulator, metrics):
    accumulator["count"] += 1
    for key in accumulator["sums"]:
        value = metrics[key]
        accumulator["sums"][key] += value
        accumulator["mins"][key] = min(accumulator["mins"].get(key, value), value)
        accumulator["maxs"][key] = max(accumulator["maxs"].get(key, value), value)
    for index, value in enumerate(metrics["interval_counts"]):
        accumulator["interval_sums"][index] += value


def finalize_accumulator(accumulator):
    count = accumulator["count"]
    return {
        "count": count,
        "means_under_natural_label_counting": {
            key: value / count for key, value in accumulator["sums"].items()
        },
        "minimum": accumulator["mins"],
        "maximum": accumulator["maxs"],
        "mean_interval_counts_under_natural_label_counting": [
            Fraction(value, count) for value in accumulator["interval_sums"]
        ],
    }


def extremal_witnesses(n):
    antichain = tuple(0 for _ in range(n))
    chain = tuple((1 << event) - 1 for event in range(n))
    return {
        "antichain": {
            "past": antichain,
            "cycle_capacity_cost": intrinsic_cost(antichain),
            "metrics": geometry_metrics(antichain),
        },
        "chain": {
            "past": chain,
            "cycle_capacity_cost": intrinsic_cost(chain),
            "metrics": geometry_metrics(chain),
        },
    }


def main():
    levels, transitions, cumulative_cost = causet_levels(MAX_EVENTS)
    horizon_states = levels[MAX_EVENTS]
    interval_slots = MAX_EVENTS - 1

    accumulators = {"all": empty_accumulator(interval_slots)}
    accumulators.update({budget: empty_accumulator(interval_slots) for budget in BUDGETS})
    cost_histogram = Counter()

    for state in horizon_states:
        cost = cumulative_cost[state]
        cost_histogram[cost] += 1
        metrics = geometry_metrics(state)
        update_accumulator(accumulators["all"], metrics)
        for budget in BUDGETS:
            if cost <= budget:
                update_accumulator(accumulators[budget], metrics)

    summaries = {key: finalize_accumulator(value) for key, value in accumulators.items()}
    support_counts_by_depth = {
        budget: {
            depth: sum(cumulative_cost[state] <= budget for state in states)
            for depth, states in levels.items()
        }
        for budget in BUDGETS
    }
    extremals = extremal_witnesses(MAX_EVENTS)

    all_ranges = summaries["all"]
    zero_ranges = summaries[0]
    extremal_range_keys = ("relations", "ordering_fraction", "height", "width")
    zero_retains_extremes = all(
        zero_ranges["minimum"][key] == all_ranges["minimum"][key]
        and zero_ranges["maximum"][key] == all_ranges["maximum"][key]
        for key in extremal_range_keys
    )

    all_count = len(horizon_states)
    excluded_fractions = {
        budget: Fraction(all_count - summaries[budget]["count"], all_count)
        for budget in BUDGETS
    }

    decisions = {
        "chain_and_antichain_both_have_zero_cycle_capacity_cost": (
            extremals["chain"]["cycle_capacity_cost"] == 0
            and extremals["antichain"]["cycle_capacity_cost"] == 0
        ),
        "zero_budget_retains_full_height_width_and_ordering_extrema": zero_retains_extremes,
        "finite_budget_nontrivially_changes_small_causet_support": all(
            summaries[budget]["count"] < all_count for budget in BUDGETS
        ),
        "finite_budget_changes_counting_measure_metric_means": any(
            summaries[0]["means_under_natural_label_counting"][key]
            != summaries["all"]["means_under_natural_label_counting"][key]
            for key in summaries["all"]["means_under_natural_label_counting"]
        ),
        "counting_measure_means_are_a_selected_physical_prediction": False,
        "bounded_cycle_capacity_alone_forces_a_manifoldlike_geometry_class": False,
        "large_size_scaling_has_been_established": False,
    }
    expected_false = {
        "counting_measure_means_are_a_selected_physical_prediction",
        "bounded_cycle_capacity_alone_forces_a_manifoldlike_geometry_class",
        "large_size_scaling_has_been_established",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "Chain and antichain are exact zero-cost counterexamples, so no large simulation was run."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Height, width, relation count, Hasse links, and interval counts are intrinsic; ordering fraction is labeled only as a proxy."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Uniform natural-label counting is retained only as a diagnostic measure and never promoted to dynamics."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "The decisive extrema are isomorphism invariants and do not use birth step or sampling order."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "Exact excluded fractions and metric ranges are reported through seven events."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Any mean shift is attributed to the hard support filter plus diagnostic counting, not emergent gravity."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "Loss of an extremal witness or convergence to a narrow intrinsic range would overturn the insufficiency claim."},
    ]

    payload = {
        "title": "Causal-cycle-capacity geometry discrimination gate",
        "status": "derived insufficiency theorem plus exact finite support diagnostics",
        "scope": {
            "support": "conditional C53 capacity families B=0,1,2,3",
            "horizon": MAX_EVENTS,
            "measure_warning": "natural-labelled counting means are diagnostics only; C53 supplies no probability law",
            "dimension_warning": "ordering fraction is not promoted to a dimension estimator on these finite arbitrary causets",
        },
        "analytic_extremal_witnesses": extremals,
        "state_counts_by_events": {depth: len(states) for depth, states in levels.items()},
        "transition_count": len(transitions),
        "cycle_capacity_histogram_at_horizon": dict(cost_histogram),
        "support_counts_by_depth": support_counts_by_depth,
        "excluded_fractions_at_horizon": excluded_fractions,
        "horizon_geometry_summaries": summaries,
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "Finite causal-cycle capacity is a consistent nontrivial support filter, but it cannot by itself select an extended geometry. "
            "The zero-budget family contains both the total order and the antichain at every size, hence retains the full possible ranges "
            "of ordering fraction, height, and width. Any typical-geometry claim requires a separately selected measure or an additional "
            "constraint; counting-measure mean shifts are not predictions of C53."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    def mean_line(key):
        return " | ".join(
            str(summaries[label]["means_under_natural_label_counting"][key])
            for label in ("all", 0, 1, 2, 3)
        )

    result = f"""# Causal-cycle-capacity geometry gate

## Decision

**FAIL AS A STANDALONE GEOMETRY SELECTOR.** Finite causal-cycle capacity is a consistent support restriction, but it does not force a narrow or manifoldlike geometry class.

## Analytic obstruction

For every event number `n`:

- the antichain has no causal-past cycle closures, so `L=0`, ordering fraction `0`, height `1`, and width `n`;
- the chain has no causal-past cycle closures, so `L=0`, ordering fraction `1`, height `n`, and width `1`.

Thus even the strongest budget `B=0` retains both causal extremes. It cannot bound ordering density away from zero or one, cannot select a height/width scaling, and cannot by itself imply a finite dimension or extended spacetime.

This analytic counterexample made a large simulation unnecessary.

## Exact seven-event support census

There are `{all_count}` naturally labelled seven-event causets. The capacity supports retain:

| B | retained | excluded | excluded fraction |
|---:|---:|---:|---:|
""" + "\n".join(
        f"| {budget} | {summaries[budget]['count']} | {all_count-summaries[budget]['count']} | {excluded_fractions[budget]} |"
        for budget in BUDGETS
    ) + f"""

The cost histogram is `{dict(cost_histogram)}`. The filter is nontrivial, but its measure-independent ranges remain:

| support | ordering fraction | height | width |
|---|---|---|---|
| all | `{all_ranges['minimum']['ordering_fraction']}..{all_ranges['maximum']['ordering_fraction']}` | `{all_ranges['minimum']['height']}..{all_ranges['maximum']['height']}` | `{all_ranges['minimum']['width']}..{all_ranges['maximum']['width']}` |
| B=0 | `{zero_ranges['minimum']['ordering_fraction']}..{zero_ranges['maximum']['ordering_fraction']}` | `{zero_ranges['minimum']['height']}..{zero_ranges['maximum']['height']}` | `{zero_ranges['minimum']['width']}..{zero_ranges['maximum']['width']}` |

They are identical on all three decisive observables.

## Counting-measure diagnostic only

Uniform natural-label counting gives the following exact means:

| observable | all | B=0 | B=1 | B=2 | B=3 |
|---|---:|---:|---:|---:|---:|
| relations | {mean_line('relations')} |
| ordering fraction | {mean_line('ordering_fraction')} |
| height | {mean_line('height')} |
| width | {mean_line('width')} |
| Hasse edges | {mean_line('Hasse_edges')} |

The support filter changes these means, but C53 supplied no probability law. Uniform natural-label counting weights an unlabelled causet by its number of natural labellings, so these shifts are diagnostics, not physical predictions.

## Consequence

The candidate survives as a mathematically consistent resource constraint but fails the reason we introduced it: by itself it does not narrow causal geometry enough to point toward spacetime. Making it predictive would require a separate branch measure or another constraint, returning us to the unselected input problem.

We should therefore **not promote finite cycle capacity into the core programme**. Its useful residue is D51's normal-form lesson: genuine diagonal backreaction requires a non-scalar geometry effect, state/resource kernel, or boundary condition. The particular C53 resource is a worked counterexample showing that consistency and nontrivial support are still far weaker than geometric selection.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "state_counts": payload["state_counts_by_events"],
        "transition_count": len(transitions),
        "horizon_count": all_count,
        "cost_histogram": dict(cost_histogram),
        "retained_counts": {budget: summaries[budget]["count"] for budget in BUDGETS},
        "excluded_fractions": excluded_fractions,
        "all_ranges": {
            key: [all_ranges["minimum"][key], all_ranges["maximum"][key]]
            for key in ("ordering_fraction", "height", "width")
        },
        "B0_ranges": {
            key: [zero_ranges["minimum"][key], zero_ranges["maximum"][key]]
            for key in ("ordering_fraction", "height", "width")
        },
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
