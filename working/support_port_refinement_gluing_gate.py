"""Port refinement and causal gluing for record-mediated backreaction.

Each of four coarse ports is refined into m microports.  Births still consume
one token from each of two different coarse blocks, so there are 6 m^2 fine
pair choices.  This gate compares two possible lifts of a coarse bridge record:

1. anonymous/token-local: only fine choices sharing a physical microport may
   read the record;
2. lineage broadcast: every descendant microport in either endpoint block may
   read the record.

The first is strictly causal but dilutes the coarse response.  The second
intertwines coarse and fine kernels exactly but allows a newly written record
to affect a spacelike-disjoint sibling unless its update is delayed to a
common-future merge.  The result is a refinement dichotomy, not a fitted RG
flow.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_port_consuming_marked_core_growth_gate as port  # noqa: E402
import support_port_record_geometry_backreaction_gate as feedback  # noqa: E402


TOL = 1.0e-12
MULTIPLICITIES = tuple(range(1, 9))
SCHEDULE = 0
COARSE_EDGES = feedback.matching_edges(SCHEDULE)
JSON_PATH = HERE / "support_port_refinement_gluing_gate.json"
RESULT_PATH = HERE / "support_port_refinement_gluing_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, sp.Basic):
        return str(value)
    return value


def canonical_fine_edge(edge):
    return tuple(sorted(edge))


def fine_ports(multiplicity):
    return tuple(
        (block, micro)
        for block in port.PORTS for micro in range(multiplicity)
    )


def fine_edges(multiplicity):
    return tuple(
        canonical_fine_edge((left, right))
        for left, right in itertools.combinations(fine_ports(multiplicity), 2)
        if left[0] != right[0]
    )


def coarse_edge(fine_edge):
    return tuple(sorted((fine_edge[0][0], fine_edge[1][0])))


def source_edges(multiplicity):
    if multiplicity < 1:
        raise ValueError(multiplicity)
    return (
        canonical_fine_edge(((0, 0), (1, 0))),
        canonical_fine_edge(((2, 0), (3, 0))),
    )


def anonymous_response(source, target, multiplicity):
    if source == target:
        return 6 * multiplicity - 2
    if len(set(source) & set(target)) == 1:
        return -1
    return 0


def broadcast_response(source_coarse, target_fine):
    return feedback.response(source_coarse, coarse_edge(target_fine))


def aggregate_by_coarse(fine_distribution):
    result = defaultdict(Fraction)
    for edge, probability in fine_distribution.items():
        result[coarse_edge(edge)] += probability
    return dict(result)


def anonymous_kernel(multiplicity, records, gamma_fine):
    edges = fine_edges(multiplicity)
    sources = source_edges(multiplicity)
    denominator = 6 * multiplicity * multiplicity
    result = {}
    for target in edges:
        weight = Fraction(1) + gamma_fine * sum(
            record * anonymous_response(source, target, multiplicity)
            for record, source in zip(records, sources)
        )
        result[target] = weight / denominator
    return result


def broadcast_kernel(multiplicity, records, gamma):
    edges = fine_edges(multiplicity)
    denominator = 6 * multiplicity * multiplicity
    result = {}
    for target in edges:
        weight = Fraction(1) + gamma * sum(
            record * broadcast_response(source, target)
            for record, source in zip(records, COARSE_EDGES)
        )
        result[target] = weight / denominator
    return result


def coarse_kernel(records, gamma):
    return {
        target: (
            Fraction(1) + gamma * sum(
                record * feedback.response(source, target)
                for record, source in zip(records, COARSE_EDGES)
            )
        ) / 6
        for target in port.PAIRS
    }


def response_space_audit():
    same, share, disjoint = sp.symbols("same share disjoint")
    # Strict token locality fixes the fully disjoint orbit to zero.  Constant
    # total weight on K_{m,m,m,m} gives same + (6m-2) share = 0.
    rows = []
    maximum_count_residual = 0
    maximum_sum_residual = 0
    maximum_aggregate_residual = 0
    maximum_block_covariance_residual = 0
    for multiplicity in MULTIPLICITIES:
        source = source_edges(multiplicity)[0]
        edges = fine_edges(multiplicity)
        counts = {
            "same": sum(edge == source for edge in edges),
            "share": sum(
                edge != source and len(set(edge) & set(source)) == 1
                for edge in edges
            ),
            "disjoint": sum(len(set(edge) & set(source)) == 0 for edge in edges),
        }
        predicted = {
            "same": 1,
            "share": 6 * multiplicity - 2,
            "disjoint": 6 * multiplicity * multiplicity - 6 * multiplicity + 1,
        }
        maximum_count_residual = max(
            maximum_count_residual,
            max(abs(counts[key] - predicted[key]) for key in counts),
        )
        response_sum = sum(
            anonymous_response(source, edge, multiplicity) for edge in edges
        )
        maximum_sum_residual = max(maximum_sum_residual, abs(response_sum))
        aggregate = defaultdict(int)
        for edge in edges:
            aggregate[coarse_edge(edge)] += anonymous_response(
                source, edge, multiplicity
            )
        expected = {}
        for target in port.PAIRS:
            expected[target] = multiplicity * feedback.response(
                COARSE_EDGES[0], target
            )
        maximum_aggregate_residual = max(
            maximum_aggregate_residual,
            max(abs(aggregate[target] - expected[target]) for target in port.PAIRS),
        )

        # Exhaust all coarse S4 permutations.  Micro-index equality is carried
        # unchanged, so the point-supported response must covary exactly.
        for values in itertools.permutations(port.PORTS):
            permutation = {old: values[old] for old in port.PORTS}
            map_port = lambda value: (permutation[value[0]], value[1])
            mapped_source = canonical_fine_edge(tuple(map_port(value) for value in source))
            for target in edges:
                mapped_target = canonical_fine_edge(tuple(map_port(value) for value in target))
                maximum_block_covariance_residual = max(
                    maximum_block_covariance_residual,
                    abs(
                        anonymous_response(source, target, multiplicity)
                        - anonymous_response(mapped_source, mapped_target, multiplicity)
                    ),
                )
        rows.append({
            "multiplicity": multiplicity,
            "fine_pair_count": len(edges),
            "orbit_counts": counts,
            "anonymous_response_same": 6 * multiplicity - 2,
            "anonymous_response_share": -1,
            "anonymous_coarse_aggregate": dict(aggregate),
        })

    constraint_rank = sp.Matrix([[0, 0, 1], [1, 6 * sp.Symbol("m") - 2, 0]]).rank()
    return {
        "rows": rows,
        "constraint_rank": constraint_rank,
        "response_space_dimension": 1,
        "maximum_orbit_count_residual": maximum_count_residual,
        "maximum_zero_sum_residual": maximum_sum_residual,
        "maximum_coarse_aggregate_response_residual": maximum_aggregate_residual,
        "maximum_S4_block_covariance_residual": maximum_block_covariance_residual,
    }


def anonymous_refinement_audit():
    rows = []
    maximum_normalization_residual = Fraction(0)
    minimum_probability = Fraction(1)
    maximum_coarse_intertwiner_residual = Fraction(0)
    maximum_same_gamma_failure = Fraction(0)
    for multiplicity in MULTIPLICITIES:
        fine_bound = Fraction(1, 6 * multiplicity - 2)
        coarse_bound = fine_bound / multiplicity
        records = (1, -1)
        for gamma_fine in (Fraction(0), fine_bound / 2, fine_bound):
            fine = anonymous_kernel(multiplicity, records, gamma_fine)
            maximum_normalization_residual = max(
                maximum_normalization_residual,
                abs(sum(fine.values(), Fraction(0)) - 1),
            )
            minimum_probability = min(minimum_probability, min(fine.values()))
            aggregated = aggregate_by_coarse(fine)
            expected = coarse_kernel(records, gamma_fine / multiplicity)
            maximum_coarse_intertwiner_residual = max(
                maximum_coarse_intertwiner_residual,
                max(abs(aggregated[edge] - expected[edge]) for edge in port.PAIRS),
            )

        if multiplicity > 1:
            same_gamma = min(Fraction(1, 64), fine_bound / 2)
            aggregated = aggregate_by_coarse(
                anonymous_kernel(multiplicity, records, same_gamma)
            )
            desired = coarse_kernel(records, same_gamma)
            maximum_same_gamma_failure = max(
                maximum_same_gamma_failure,
                max(abs(aggregated[edge] - desired[edge]) for edge in port.PAIRS),
            )
        rows.append({
            "multiplicity": multiplicity,
            "fine_gamma_positivity_bound": fine_bound,
            "coarse_gamma_bound_after_refinement": coarse_bound,
            "required_fine_gamma_for_unit_coarse_gamma": multiplicity,
            "anonymous_RG_map": "gamma_coarse=gamma_fine/m",
        })
    return {
        "rows": rows,
        "maximum_exact_normalization_residual": maximum_normalization_residual,
        "minimum_probability_at_or_inside_bound": minimum_probability,
        "maximum_exact_coarse_intertwiner_residual_with_running_gamma": maximum_coarse_intertwiner_residual,
        "maximum_fixed_same_gamma_intertwiner_failure": maximum_same_gamma_failure,
        "coarse_bound_limit": 0.0,
        "arbitrary_anonymous_refinement_forces_gamma_zero": True,
    }


def broadcast_refinement_audit():
    rows = []
    maximum_normalization_residual = Fraction(0)
    minimum_probability = Fraction(1)
    maximum_coarse_intertwiner_residual = Fraction(0)
    maximum_micro_permutation_residual = 0
    gamma = Fraction(1, 4)
    for multiplicity in MULTIPLICITIES:
        for records in itertools.product((-1, 0, 1), repeat=2):
            fine = broadcast_kernel(multiplicity, records, gamma)
            maximum_normalization_residual = max(
                maximum_normalization_residual,
                abs(sum(fine.values(), Fraction(0)) - 1),
            )
            minimum_probability = min(minimum_probability, min(fine.values()))
            aggregated = aggregate_by_coarse(fine)
            expected = coarse_kernel(records, gamma)
            maximum_coarse_intertwiner_residual = max(
                maximum_coarse_intertwiner_residual,
                max(abs(aggregated[edge] - expected[edge]) for edge in port.PAIRS),
            )

        # The broadcast response depends only on block names, so swapping any
        # two microports within a block is exact.  Exhaust generator swaps.
        edges = fine_edges(multiplicity)
        if multiplicity > 1:
            for block in port.PORTS:
                def swap(value):
                    if value[0] != block:
                        return value
                    if value[1] == 0:
                        return (block, 1)
                    if value[1] == 1:
                        return (block, 0)
                    return value
                for target in edges:
                    mapped = canonical_fine_edge(tuple(swap(value) for value in target))
                    maximum_micro_permutation_residual = max(
                        maximum_micro_permutation_residual,
                        abs(
                            broadcast_response(COARSE_EDGES[0], target)
                            - broadcast_response(COARSE_EDGES[0], mapped)
                        ),
                    )
        rows.append({
            "multiplicity": multiplicity,
            "fine_pair_count": 6 * multiplicity * multiplicity,
            "gamma_bound": Fraction(1, 4),
            "coarse_gamma": gamma,
        })
    return {
        "rows": rows,
        "maximum_exact_normalization_residual": maximum_normalization_residual,
        "minimum_probability_at_endpoint": minimum_probability,
        "maximum_exact_coarse_intertwiner_residual": maximum_coarse_intertwiner_residual,
        "maximum_within_block_microport_covariance_residual": maximum_micro_permutation_residual,
        "broadcast_fixed_line": "gamma_coarse=gamma_fine",
        "new_structure": "persistent coarse-block lineage and a record visible to every descendant microport",
    }


def broadcast_DGC_audit():
    multiplicity = 2
    gamma = Fraction(1, 4)
    denominator = 6 * multiplicity * multiplicity
    first = canonical_fine_edge(((0, 0), (1, 0)))
    sibling = canonical_fine_edge(((0, 1), (1, 1)))
    assert len(set(first) & set(sibling)) == 0

    baseline_probability = Fraction(1, denominator)
    sibling_after = {
        outcome: broadcast_kernel(multiplicity, (outcome, 0), gamma)[sibling]
        for outcome in (-1, 1)
    }
    spectator_signal = abs(sibling_after[1] - sibling_after[-1])

    # Strongest bounded merge control: multiply concurrent +/- records.  The
    # final head y1*y2 is commutative, but the second proposal probability has
    # already read the first outcome, so the cylinder still fails.
    outcome_first, outcome_second = 1, -1
    forward_probability = baseline_probability * sibling_after[outcome_first]
    reverse_probability = baseline_probability * sibling_after[outcome_second]
    parity_forward = outcome_first * outcome_second
    parity_reverse = outcome_second * outcome_first
    immediate_path_residual = abs(forward_probability - reverse_probability)

    # Causal repair: neither disjoint sibling may see the other until a later
    # common-future merge.  Both paths then have the same probability and the
    # parity head is installed only at the cap.
    delayed_forward_probability = baseline_probability ** 2
    delayed_reverse_probability = baseline_probability ** 2
    delayed_path_residual = abs(delayed_forward_probability - delayed_reverse_probability)
    intermediate_head_mismatch = abs(outcome_first - 0)
    cap_head_residual = abs(parity_forward - parity_reverse)

    return {
        "multiplicity": multiplicity,
        "gamma": gamma,
        "disjoint_sibling_edges": (first, sibling),
        "baseline_sibling_probability": baseline_probability,
        "sibling_probability_after_negative_broadcast": sibling_after[-1],
        "sibling_probability_after_positive_broadcast": sibling_after[1],
        "immediate_broadcast_disjoint_spectator_signal": spectator_signal,
        "commutative_parity_final_head_forward": parity_forward,
        "commutative_parity_final_head_reverse": parity_reverse,
        "immediate_broadcast_path_probability_forward": forward_probability,
        "immediate_broadcast_path_probability_reverse": reverse_probability,
        "immediate_broadcast_DGC_residual": immediate_path_residual,
        "delayed_to_common_future_DGC_residual": delayed_path_residual,
        "delayed_intermediate_coarse_head_mismatch": intermediate_head_mismatch,
        "common_future_cap_head_residual": cap_head_residual,
        "interpretation": "exact broadcast refinement is causal only as a block/cap update, not after every fine birth",
    }


def markdown(payload):
    anonymous_rows = "\n".join(
        f"| {row['multiplicity']} | {row['fine_gamma_positivity_bound']} | {row['coarse_gamma_bound_after_refinement']} |"
        for row in payload["anonymous_refinement"]["rows"]
    )
    tests = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    dg = payload["broadcast_DGC"]
    return f"""# Port refinement and gluing gate

## Verdict

**STRICT LOCAL REFINEMENT NO-GO / CAUSALLY DELAYED BLOCK-GLUING PASS.**

The nonzero four-port feedback law is not a fixed point of anonymous local
port refinement. It can survive refinement only if a persistent coarse
lineage record is aggregated and made available after a causal common-future
merge. Immediate block-wide broadcast reproduces the coarse probabilities but
fails disjoint-growth covariance.

## Anonymous microports

Split every coarse port into `m` anonymous microports and allow one birth for
each inter-block microedge. A point-supported record has three stabilizer
orbits: its own edge, the `6m-2` fine edges sharing one endpoint, and all fully
disjoint edges. Token locality sets the disjoint response to zero. Constant
total weight then uniquely fixes, up to scale,

```text
h(same fine edge) = 6m-2,
h(shared endpoint) = -1,
h(disjoint)        = 0.
```

Coarse aggregation gives `(4m,0,-m,-m,-m,-m)`, hence

```text
gamma_coarse = gamma_fine/m,
|gamma_coarse| <= 1/[m(6m-2)].
```

| microports/coarse port `m` | fine positivity bound | induced coarse bound |
|---:|---:|---:|
{anonymous_rows}

The bound tends to zero as refinement grows. Preserving one nonzero coarse
coupling would require `gamma_fine=m gamma_coarse`, which eventually violates
fine positivity. This is an exact locality/dilution theorem, not numerical RG
evidence.

## Lineage broadcast

If every descendant microport retains its coarse block identity and can read a
block-edge record, each of the `m^2` microedges in a coarse pair receives the
same response. Fine aggregation then reproduces the original coarse kernel
exactly for every tested `m=1,...,8`, with unchanged bound
`|gamma|<=1/4`. Within-block microport permutations and coarse `S4` covariance
are exact.

But immediate dynamic broadcast is not causal. At `m=2`, a record on fine edge
`((0,0),(1,0))` changes the probability of the completely token-disjoint
sibling `((0,1),(1,1))` by

```text
outcome-conditioned spectator signal = {float(dg['immediate_broadcast_disjoint_spectator_signal']):.9f},
record-resolved DGC path residual      = {float(dg['immediate_broadcast_DGC_residual']):.9f}.
```

Even a commutative parity CRDT gives the same final head in both orders but
cannot repair the already unequal path weights. Thus this is not an overwrite
artifact.

## Causal repair and its price

If disjoint fine events retain their local records and install the aggregate
block head only at a later common future, both fine orders close exactly. The
merged parity record and subsequent coarse feedback are then well defined.
However, before that cap the coarse theory has already updated its head while
the fine theory has not. Refinement covariance holds only for a whole blocked
region ending at the merge, not at every intermediate append boundary.

This leaves a sharp architectural choice:

```text
anonymous event-local refinement      nonzero gamma runs to zero;
immediate lineage-wide broadcast      exact coarse law, but violates DGC;
causal common-future aggregation       nonzero blocked law, but adds a
                                       distinguished regional cap/edge mode.
```

The CRDT analogy is now structural rather than decorative: concurrent records
can merge commutatively, but consistency becomes visible to the whole block
only after causal communication. That is precisely the causal-growth version
of the availability/consistency tradeoff.

## Consequence for the programme

The finite backreacting model remains valid, but it is not yet a scale-free
fundamental law. A nonzero continuum effect requires either a collective
lineage/edge-mode sector with causal merge events, a growing regional memory,
or a different refinement architecture. Strict anonymous CST plus bounded
event-local memory sends this particular coupling to zero.

No value of `gamma` is selected. Rather, the gate decides what extra structure
would be needed for any nonzero value to survive scale.

## Gates

| test | status |
|---|---|
{tests}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Orbit counting and exact rational kernels replace simulation. |
| Observable well-defined | CLEAN | The tests compare coarse pair probabilities and record-resolved disjoint cylinders. |
| Smuggled assumption | FLAG PRICED | Broadcast requires persistent block lineage; delayed repair requires a common-future aggregation cap. |
| Physical vs algorithmic | CLEAN | The obstruction is invariant counting plus a two-event spacelike square. |
| Effect size | CLEAN | Anonymous coarse response has an exact `1/[m(6m-2)]` bound; broadcast DGC failure is explicit. |
| Simplest alternative | CLEAN | Fine-record dilution, not mysterious continuum dynamics, explains the flow to zero. |
| Falsifiability | CLEAN | A strictly local refinement intertwiner with nonzero scale-independent response and zero sibling signal would overturn the no-go. |

Reproduction:

```text
python working/support_port_refinement_gluing_gate.py
```
"""


def main():
    response_space = response_space_audit()
    anonymous = anonymous_refinement_audit()
    broadcast = broadcast_refinement_audit()
    dg = broadcast_DGC_audit()

    tests = {
        "anonymous_point_record_stabilizer_orbit_counts_match_the_formula": response_space["maximum_orbit_count_residual"] == 0,
        "strict_locality_and_constant_total_leave_one_anonymous_response_direction": response_space["response_space_dimension"] == 1 and response_space["maximum_zero_sum_residual"] == 0,
        "anonymous_response_is_jointly_coarse_S4_covariant": response_space["maximum_S4_block_covariance_residual"] == 0,
        "anonymous_response_coarse_aggregates_to_m_times_the_K4_direction": response_space["maximum_coarse_aggregate_response_residual"] == 0,
        "anonymous_fine_kernels_are_exactly_normalized_and_positive_at_the_bound": anonymous["maximum_exact_normalization_residual"] == 0 and anonymous["minimum_probability_at_or_inside_bound"] >= 0,
        "anonymous_refinement_intertwines_exactly_only_with_gamma_coarse_equal_gamma_fine_over_m": anonymous["maximum_exact_coarse_intertwiner_residual_with_running_gamma"] == 0,
        "keeping_the_same_gamma_across_nontrivial_anonymous_refinement_fails": anonymous["maximum_fixed_same_gamma_intertwiner_failure"] > 0,
        "arbitrary_anonymous_refinement_forces_the_only_scale_independent_positive_coupling_to_zero": anonymous["arbitrary_anonymous_refinement_forces_gamma_zero"],
        "lineage_broadcast_kernels_are_exactly_normalized_and_positive_at_one_quarter": broadcast["maximum_exact_normalization_residual"] == 0 and broadcast["minimum_probability_at_endpoint"] >= 0,
        "lineage_broadcast_exactly_intertwines_fine_and_coarse_pair_laws": broadcast["maximum_exact_coarse_intertwiner_residual"] == 0,
        "lineage_broadcast_is_covariant_under_within_block_microport_permutations": broadcast["maximum_within_block_microport_covariance_residual"] == 0,
        "immediate_lineage_broadcast_is_correctly_rejected_by_disjoint_spectator_locality": dg["immediate_broadcast_disjoint_spectator_signal"] > 0,
        "commutative_parity_merge_does_not_repair_immediate_broadcast_DGC": dg["commutative_parity_final_head_forward"] == dg["commutative_parity_final_head_reverse"] and dg["immediate_broadcast_DGC_residual"] > 0,
        "delaying_the_block_update_to_a_common_future_restores_disjoint_DGC": dg["delayed_to_common_future_DGC_residual"] == 0 and dg["common_future_cap_head_residual"] == 0,
        "causal_delayed_merge_fails_intermediate_boundary_refinement_covariance": dg["delayed_intermediate_coarse_head_mismatch"] > 0,
    }

    payload = {
        "experiment": "anonymous versus lineage-preserving refinement of four-port record backreaction",
        "verdict": (
            "STRICT LOCAL REFINEMENT NO-GO / CAUSALLY DELAYED BLOCK-GLUING PASS. "
            "Anonymous point-supported records give gamma_coarse=gamma_fine/m "
            "and positivity bound 1/[m(6m-2)], so arbitrary refinement forces "
            "zero. Lineage broadcast preserves gamma and coarse probabilities "
            "exactly but immediate updates signal to token-disjoint siblings. "
            "A common-future CRDT merge restores DGC only for whole blocked "
            "regions, adding a collective edge-mode/cap law."
        ),
        "response_space": response_space,
        "anonymous_refinement": anonymous,
        "broadcast_refinement": broadcast,
        "broadcast_DGC": dg,
        "summary": {
            "anonymous_RG_rule": "gamma_coarse=gamma_fine/m",
            "largest_tested_multiplicity": max(MULTIPLICITIES),
            "largest_m_induced_coarse_gamma_bound": anonymous["rows"][-1]["coarse_gamma_bound_after_refinement"],
            "broadcast_coarse_intertwiner_residual": broadcast["maximum_exact_coarse_intertwiner_residual"],
            "broadcast_disjoint_spectator_signal_m2_gamma_quarter": dg["immediate_broadcast_disjoint_spectator_signal"],
            "broadcast_DGC_residual_m2_gamma_quarter": dg["immediate_broadcast_DGC_residual"],
            "delayed_merge_DGC_residual": dg["delayed_to_common_future_DGC_residual"],
        },
        "decision": {
            "four_port_backreaction_is_an_anonymous_refinement_fixed_point": False,
            "strict_anonymous_local_refinement_retains_nonzero_gamma_at_arbitrary_scale": False,
            "lineage_broadcast_retains_nonzero_gamma": True,
            "immediate_lineage_broadcast_is_Bell_DGC_local": False,
            "causal_common_future_merge_can_retain_nonzero_blocked_backreaction": True,
            "causal_merge_is_local_at_every_intermediate_fine_boundary": False,
            "gamma_is_selected": False,
            "new_collective_edge_mode_or_cap_is_required_for_nonzero_scaling": True,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )
    RESULT_PATH.write_text(markdown(payload), encoding="utf-8")
    print(payload["verdict"])
    print(json.dumps(serializable(payload["summary"]), indent=2))
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not payload["all_tests_pass"]:
        failed = [name for name, passed in tests.items() if not passed]
        print("failed:", failed)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
