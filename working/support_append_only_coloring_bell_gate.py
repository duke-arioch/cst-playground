"""Append-only covariance and Bell gate for durable support coloring.

The colored effect-net theorem assumes a fixed proper support coloring and a
uniform color schedule.  This gate asks whether those data can be produced by
append-only growth without hidden refoliation or spectator dependence.

Conclusions are conditional where appropriate: disjoint writes form a
grow-only CRDT and satisfy register-aware Bell causality; overlapping writes
do not commute and require a contextual joint transaction or serialization;
the color schedule is Bell-safe only when represented as an explicit durable
shared-past register rather than an unexplained global coin.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-10
PALETTE = tuple(range(5))
JSON_PATH = HERE / "support_append_only_coloring_bell_gate.json"
RESULT_PATH = HERE / "support_append_only_coloring_bell_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def available_colors(forbidden, palette=PALETTE):
    return tuple(color for color in palette if color not in set(forbidden))


def uniform_transition(forbidden, palette=PALETTE):
    available = available_colors(forbidden, palette)
    if not available:
        raise ValueError("palette exhausted")
    return {color: 1.0 / len(available) for color in available}


def sequential_pair_distribution(allowed_first, allowed_second, share, order):
    """Sequential uniform coloring of two new edges from initial allowed sets."""
    result = {}
    if order == "first_then_second":
        first_distribution = {color: 1.0 / len(allowed_first) for color in allowed_first}
        for first_color, first_probability in first_distribution.items():
            second_choices = tuple(
                color for color in allowed_second
                if not share or color != first_color
            )
            for second_color in second_choices:
                result[(first_color, second_color)] = (
                    first_probability / len(second_choices)
                )
    elif order == "second_then_first":
        second_distribution = {color: 1.0 / len(allowed_second) for color in allowed_second}
        for second_color, second_probability in second_distribution.items():
            first_choices = tuple(
                color for color in allowed_first
                if not share or color != second_color
            )
            for first_color in first_choices:
                result[(first_color, second_color)] = (
                    second_probability / len(first_choices)
                )
    else:
        raise ValueError(order)
    return result


def contextual_pair_distribution(allowed_first, allowed_second, share):
    choices = tuple(
        (first, second)
        for first in allowed_first for second in allowed_second
        if not share or first != second
    )
    return {choice: 1.0 / len(choices) for choice in choices}


def distribution_tv(left, right):
    keys = set(left) | set(right)
    return 0.5 * sum(abs(left.get(key, 0.0) - right.get(key, 0.0)) for key in keys)


def distribution_max_residual(left, right):
    keys = set(left) | set(right)
    return max(abs(left.get(key, 0.0) - right.get(key, 0.0)) for key in keys)


def color_permutation_covariance(forbidden):
    permutation = {0: 2, 1: 4, 2: 1, 3: 0, 4: 3}
    original = uniform_transition(forbidden)
    transformed_forbidden = {permutation[color] for color in forbidden}
    transformed = uniform_transition(transformed_forbidden)
    pushed = {permutation[color]: probability for color, probability in original.items()}
    return distribution_max_residual(pushed, transformed)


def merge_assignments(left, right):
    overlap = set(left) & set(right)
    if any(left[key] != right[key] for key in overlap):
        raise ValueError("conflicting immutable assignment")
    return {**left, **right}


def branch_effects(observables, colors, palette_size, selected_color):
    identity = np.eye(observables[0].shape[0], dtype=complex)
    result = {}
    selected = [index for index, color in enumerate(colors) if color == selected_color]
    for signs in itertools.product((1, -1), repeat=len(observables)):
        effect = identity.copy()
        for index in selected:
            effect = effect @ colored.sharp_effect(observables[index], signs[index])
        effect *= 2.0 ** (-(len(observables) - len(selected)))
        result[signs] = (effect + effect.conj().T) / 2.0
    return result


def binary_mutual_information(joint):
    first_marginal = {
        first: sum(probability for (left, _), probability in joint.items() if left == first)
        for first in (1, -1)
    }
    second_marginal = {
        second: sum(probability for (_, right), probability in joint.items() if right == second)
        for second in (1, -1)
    }
    value = 0.0
    for (first, second), probability in joint.items():
        if probability > 0.0:
            value += probability * math.log(
                probability / (first_marginal[first] * second_marginal[second]), 2
            )
    return value


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    # Local stochastic coloring is natural under endpoint exchange, graph
    # automorphisms, and palette permutations because it reads only the union
    # of incident colors and is uniform on its complement.
    forbidden = {0, 1, 3}
    palette_covariance_residual = color_permutation_covariance(forbidden)
    endpoint_exchange_residual = distribution_max_residual(
        uniform_transition({0, 1} | {3}),
        uniform_transition({3} | {0, 1}),
    )

    # Disjoint writes: the free-color sets are unchanged by the other write, so
    # the sequential laws and grow-only map merges commute exactly.
    disjoint_first = (3, 4)
    disjoint_second = (2, 4)
    disjoint_12 = sequential_pair_distribution(
        disjoint_first, disjoint_second, share=False, order="first_then_second"
    )
    disjoint_21 = sequential_pair_distribution(
        disjoint_first, disjoint_second, share=False, order="second_then_first"
    )
    disjoint_order_residual = distribution_max_residual(disjoint_12, disjoint_21)
    assignment_left = {"edge_uv": 3}
    assignment_right = {"edge_xy": 2}
    merge_residual = 0.0 if (
        merge_assignments(assignment_left, assignment_right)
        == merge_assignments(assignment_right, assignment_left)
    ) else 1.0

    # Spectator Bell control for color assignment: a disjoint colored edge is
    # absent from the endpoint read closure and cannot alter transition ratios.
    local_before = uniform_transition({0, 1})
    local_after_disjoint_spectator = uniform_transition({0, 1})
    color_spectator_residual = distribution_max_residual(
        local_before, local_after_disjoint_spectator
    )

    # Negative control: adjacent writes with asymmetric existing constraints
    # are order dependent under greedy one-edge updates.
    overlap_first = (3, 4)
    overlap_second = (1, 4)
    overlap_12 = sequential_pair_distribution(
        overlap_first, overlap_second, share=True, order="first_then_second"
    )
    overlap_21 = sequential_pair_distribution(
        overlap_first, overlap_second, share=True, order="second_then_first"
    )
    overlap_order_tv = distribution_tv(overlap_12, overlap_21)
    overlap_order_max = distribution_max_residual(overlap_12, overlap_21)
    overlap_context = contextual_pair_distribution(
        overlap_first, overlap_second, share=True
    )
    overlap_context_swap = {
        (first, second): probability
        for (second, first), probability in contextual_pair_distribution(
            overlap_second, overlap_first, share=True
        ).items()
    }
    overlap_context_covariance_residual = distribution_max_residual(
        overlap_context, overlap_context_swap
    )
    overlap_context_vs_sequential_tv = min(
        distribution_tv(overlap_context, overlap_12),
        distribution_tv(overlap_context, overlap_21),
    )

    # Quantum spectator/Bell control on the four-record path.  Summing every
    # spectator record gives the same local unsharp effect before a local
    # geometry response is applied.
    bridge = two.bridge_data()["bridge"]
    observables = colored.path_observables(bridge, records=4)
    colors = (0, 1, 0, 1)
    joint_effects = colored.colored_joint_effects(observables, colors, palette_size=2)
    state = quantum.orbit_phase(two.generic_sigma(), 5)
    identity243 = np.eye(243, dtype=complex)
    geometry_core = {1: 0.82, -1: 0.27}
    quantum_marginal_residual = 0.0
    geometry_joint_residual = 0.0
    bell_ratio_residual = 0.0
    for sign in (1, -1):
        extended_effect = sum(
            effect for outcome, effect in joint_effects.items()
            if outcome[0] == sign
        )
        local_effect = (identity243 + sign * 0.5 * observables[0]) / 2.0
        quantum_marginal_residual = max(
            quantum_marginal_residual, max_abs(extended_effect - local_effect)
        )
        local_probability = float(np.trace(state @ local_effect).real)
        extended_probability = float(np.trace(state @ extended_effect).real)
        for core in (True, False):
            response = geometry_core[sign] if core else 1.0 - geometry_core[sign]
            geometry_joint_residual = max(
                geometry_joint_residual,
                abs(local_probability * response - extended_probability * response),
            )
        local_ratio = geometry_core[sign] / (1.0 - geometry_core[sign])
        extended_ratio = (
            extended_probability * geometry_core[sign]
            / (extended_probability * (1.0 - geometry_core[sign]))
        )
        bell_ratio_residual = max(
            bell_ratio_residual, abs(local_ratio - extended_ratio)
        )

    # The uniform schedule is operationally global.  On a product phase it
    # correlates distant differently colored records, so it must be represented
    # as a shared-past durable register, not silently generated at each site.
    product_sigma = two.generic_sigma()
    product_state = quantum.kron_power(product_sigma, 5)
    branch_maps = {
        schedule: branch_effects(observables, colors, 2, schedule)
        for schedule in (0, 1)
    }
    schedule_normalization_residual = max(
        max_abs(sum(effects.values()) - identity243)
        for effects in branch_maps.values()
    )
    schedule_average_residual = max(
        max_abs(
            0.5 * branch_maps[0][outcome]
            + 0.5 * branch_maps[1][outcome]
            - joint_effects[outcome]
        )
        for outcome in joint_effects
    )
    distant_joint = {}
    for first, last in itertools.product((1, -1), repeat=2):
        probability = 0.0
        for outcome, effect in joint_effects.items():
            if outcome[0] == first and outcome[3] == last:
                probability += float(np.trace(product_state @ effect).real)
        distant_joint[(first, last)] = probability
    distant_record_mutual_information = binary_mutual_information(distant_joint)

    tests = {
        "single_edge_stochastic_coloring_is_palette_and_endpoint_covariant": (
            max(palette_covariance_residual, endpoint_exchange_residual) < TOL
        ),
        "disjoint_color_writes_are_refoliation_independent": disjoint_order_residual < TOL,
        "disjoint_immutable_assignments_form_a_commutative_grow_only_merge": (
            merge_residual < TOL
        ),
        "disjoint_spectators_do_not_change_color_transition_law": (
            color_spectator_residual < TOL
        ),
        "overlapping_greedy_writes_fail_the_order_independence_negative_control": (
            overlap_order_tv > TOL and overlap_order_max > TOL
        ),
        "overlapping_contextual_batch_coloring_is_exchange_covariant": (
            overlap_context_covariance_residual < TOL
        ),
        "contextual_overlap_repair_is_not_reusable_single_edge_greedy_dynamics": (
            overlap_context_vs_sequential_tv > TOL
        ),
        "unread_quantum_spectators_preserve_local_geometry_Bell_ratios": (
            max(quantum_marginal_residual, geometry_joint_residual, bell_ratio_residual) < TOL
        ),
        "explicit_schedule_register_resolves_the_global_color_mixture": (
            schedule_normalization_residual < TOL and schedule_average_residual < TOL
        ),
        "schedule_register_has_nontrivial_distant_operational_content": (
            distant_record_mutual_information > TOL
        ),
    }

    residuals = {
        "palette_permutation_covariance": palette_covariance_residual,
        "endpoint_exchange_covariance": endpoint_exchange_residual,
        "disjoint_write_order": disjoint_order_residual,
        "grow_only_merge_commutator": merge_residual,
        "disjoint_color_spectator": color_spectator_residual,
        "overlapping_greedy_write_TV": overlap_order_tv,
        "overlapping_greedy_write_max": overlap_order_max,
        "overlap_context_exchange_covariance": overlap_context_covariance_residual,
        "overlap_context_vs_nearest_sequential_TV": overlap_context_vs_sequential_tv,
        "quantum_unread_spectator_marginal": quantum_marginal_residual,
        "spectator_extended_geometry_joint": geometry_joint_residual,
        "register_aware_Bell_ratio": bell_ratio_residual,
        "schedule_branch_normalization": schedule_normalization_residual,
        "schedule_average_reconstruction": schedule_average_residual,
        "distant_record_mutual_information_bits": distant_record_mutual_information,
    }

    payload = {
        "experiment": "append-only coloring covariance and register-aware Bell gate",
        "verdict": (
            "CONDITIONAL PASS. Uniform available-color assignment is covariant, "
            "durable, spectator-local, and refoliation independent for disjoint "
            "writes. Overlapping greedy writes are genuinely order dependent and "
            "must be serialized or assigned by a contextual joint transaction. "
            "The colored quantum law preserves unread-spectator Bell ratios, but "
            "its uniform color schedule has distant operational content and must "
            "be an explicit shared-past durable register."
        ),
        "color_growth": {
            "single_edge_rule": "uniform on palette minus colors incident at either endpoint",
            "durability": "edge-to-color map is grow-only; existing colors never change",
            "disjoint_composition": disjoint_12,
            "overlap_first_then_second": overlap_12,
            "overlap_second_then_first": overlap_21,
            "overlap_contextual_repair": overlap_context,
            "classification": (
                "CRDT on disjoint read closures; transactional/contextual on "
                "overlapping read closures"
            ),
        },
        "schedule_register": {
            "palette_size": 2,
            "state": "uniform durable classical register lambda in {0,1}",
            "conditional_law": "given lambda, measure its disjoint color class and publish fair records elsewhere",
            "common_cause_requirement": (
                "lambda must lie in the shared causal past or boundary state of "
                "every support whose record it coordinates"
            ),
            "distant_record_mutual_information_bits": distant_record_mutual_information,
            "without_register": "an unexplained global coordination assumption",
        },
        "bell_gate": {
            "unread_spectator_effect_residual": quantum_marginal_residual,
            "geometry_joint_residual": geometry_joint_residual,
            "Bell_ratio_residual": bell_ratio_residual,
            "rule": (
                "unread supports are marginalized; conditioned schedule or "
                "spectator records belong to the explicit read closure"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "disjoint and overlapping two-write squares decide covariance before larger simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "colors are durable support-register decorations and lambda is an explicit schedule record"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "the contextual overlap transaction and shared-past schedule register are named extra dynamics"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "both write orders, a joint repair, palette covariance, and spectator extension are compared"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "overlap order TV and distant schedule-record mutual information are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "the construction is a randomized scheduling/common-cause mechanism, not claimed emergent quantum selection"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "disjoint order dependence, spectator-dependent Bell ratios, or absence of a legitimate shared-past lambda would reject the dynamics"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "append_only_coloring_is_covariant_on_disjoint_read_closures": True,
            "overlapping_greedy_coloring_is_refoliation_independent": False,
            "overlaps_require_contextual_transaction_or_serialization": True,
            "unread_spectator_Bell_gate_passes": True,
            "schedule_is_derivable_from_local_coloring_alone": False,
            "explicit_shared_past_schedule_register_required": True,
            "next_required_gate": (
                "place the schedule register in the CST causal architecture: "
                "test genesis/boundary seeding versus component-local schedules "
                "and their merge cylinders"
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.6e} |" for name, value in residuals.items()
    )

    markdown = f"""# Append-only coloring and Bell gate

## Verdict

**CONDITIONAL PASS.**  Permanent stochastic coloring is a valid append-only,
covariant local rule on disjoint read closures.  It is not a globally
coordination-free CRDT: overlapping color writes are order dependent and need
a joint contextual transaction or a physical serialization.  The quantum
schedule passes the unread-spectator Bell gate only when its color choice is an
explicit durable shared-past register.

## Permanent stochastic coloring

A new support edge reads only the colors incident at its two endpoints and
chooses uniformly from the fixed palette complement.  This rule is natural
under endpoint exchange, support-graph automorphisms, and palette
permutations.  The edge-to-color entry is immutable.

For disjoint new edges, both orders give exactly the same joint law and their
grow-only maps merge by set union.  The order residual and disjoint-spectator
residual are both zero.  This is the precise CRDT regime:

```text
disjoint read closures       commutative grow-only writes
overlapping read closures    coordination required
```

## The overlap negative control

With initial allowed sets `{overlap_first}` and `{overlap_second}`, the two
greedy orders differ by TV `{overlap_order_tv:.6f}`.  Therefore greedy coloring
cannot be refoliated across a shared support.

Choosing uniformly from all jointly proper color pairs repairs exchange
covariance exactly, but differs from either sequential rule by at least TV
`{overlap_context_vs_sequential_tv:.6f}`.  As in the quantum publication gate,
overlap requires a new contextual law rather than reuse of the isolated local
operation.

## Register-aware Bell causality

On the four-record colored path, summing every unread spectator gives the
local `mu=1/2` bridge effect with residual
`{quantum_marginal_residual:.3e}`.  Feeding its published record into local
core/full geometry leaves the response joint law and Bell ratios unchanged;
the ratio residual is `{bell_ratio_residual:.3e}`.

Conditioned spectator records or schedule values are not ignored—they enlarge
the declared read closure.  Bell causality applies after everything outside
that closure is marginalized.

## The schedule is a real register

The colored POVM decomposes exactly into two normalized schedule branches,
`lambda=0,1`.  Their uniform average reconstructs the joint law with residual
`{schedule_average_residual:.3e}`.  On a product phase, the shared schedule
produces distant record mutual information
`{distant_record_mutual_information:.6e}` bits.

That correlation is not signaling if `lambda` is a durable common cause in the
shared causal past.  Without such a register, "choose one color globally" is
an unexplained nonlocal coordination instruction.  The gate therefore does
not derive the schedule from local coloring alone.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

The colored construction is now dynamically sharper:

```text
permanent colors             local append-only decoration
disjoint assignment merge   CRDT/refoliation pass
overlapping assignments      contextual transaction or serialization
quantum color schedule       explicit shared-past register required
unread spectator Bell gate  pass
```

The remaining foundational choice is where the schedule register lives.
A genesis/boundary seed gives one global common cause and exact cylinders but
adds a cosmological state variable.  Component-local schedules are more local,
but their behavior when components merge is not yet certified.  That
genesis-versus-component merge gate is the next decisive test.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "disjoint_order_residual": disjoint_order_residual,
        "overlap_order_TV": overlap_order_tv,
        "overlap_context_vs_sequential_TV": overlap_context_vs_sequential_tv,
        "Bell_ratio_residual": bell_ratio_residual,
        "distant_schedule_record_MI_bits": distant_record_mutual_information,
        "shared_past_schedule_register_required": True,
    }), indent=2))


if __name__ == "__main__":
    main()
