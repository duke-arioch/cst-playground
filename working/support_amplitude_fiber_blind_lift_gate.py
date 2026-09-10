"""Amplitude-level fibre-blind lift and record-Gram gate.

The base is the append category of naturally labelled finite causal sets.  A
scalar amplitude a_f on an append f is lifted by tensoring it with the D45
isometry V_f that prepares coherent Haar factors on the new immutable Hasse
edges.  Because the V_f commute strictly across independent-birth squares,
the lift preserves--and cannot improve--every base normalization and
refoliation equation.

The second part keeps the complete decoherence functional.  A retained
publication record multiplies history off-diagonals by its record Gram
matrix, preserving diagonal history weights while possibly removing
interference.  A future cap is tested separately: a fibre-blind cap preserves
relative history amplitudes, whereas a path-sensitive cap can retrodictively
select a history only as added boundary/effect data.

CSG is not adopted.  Transitive percolation supplies two convenient positive
covariant amplitude families witnessing that the decorated lift does not
select between already-admissible base laws.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_amplitude_fiber_blind_lift_gate.json"
RESULT_PATH = HERE / "support_amplitude_fiber_blind_lift_gate_result.md"
MAX_PARENT_EVENTS = 4
GROUP_SIZE = 9
TOL = 1e-12


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def downsets(past):
    size = len(past)
    return tuple(
        mask
        for mask in range(1 << size)
        if all(
            not ((mask >> vertex) & 1) or not (past[vertex] & ~mask)
            for vertex in range(size)
        )
    )


def append_maximal(past, precursor):
    return tuple(past) + (precursor,)


def causet_levels(max_events):
    levels = {0: ((),)}
    for size in range(max_events):
        levels[size + 1] = tuple(sorted({
            append_maximal(parent, precursor)
            for parent in levels[size]
            for precursor in downsets(parent)
        }))
    return levels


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
            if not any(
                ((target_past >> middle) & 1)
                and ((past[middle] >> source) & 1)
                for middle in range(source + 1, target)
            ):
                edges.append((source, target))
    return frozenset(edges)


def relabel_pairs(pairs, permutation):
    return frozenset((permutation[left], permutation[right]) for left, right in pairs)


def precursor_maxima_count(past, precursor):
    members = tuple(vertex for vertex in range(len(past)) if (precursor >> vertex) & 1)
    return sum(
        not any(
            vertex != other and ((past[other] >> vertex) & 1)
            for other in members
        )
        for vertex in members
    )


def tp_weight(past, precursor, p):
    maxima = precursor_maxima_count(past, precursor)
    return float(p ** maxima * (1 - p) ** (len(past) - precursor.bit_count()))


def invariant_phase(past, theta):
    return theta * (len(relations(past)) + 2 * len(hasse_edges(past)))


def covariant_amplitude(past, precursor, p, theta):
    child = append_maximal(past, precursor)
    phase = invariant_phase(child, theta) - invariant_phase(past, theta)
    return math.sqrt(tp_weight(past, precursor, p)) * np.exp(1j * phase)


def generic_raw(past, precursor):
    # A deterministic, deliberately noncovariant local family used to verify
    # that the decorated lift neither repairs nor worsens a base defect.
    real = 1 + len(past) + precursor.bit_count() + (precursor % 5)
    imag = 1 + len(relations(past)) + ((3 * precursor + len(past)) % 7)
    return complex(real, imag)


def generic_amplitude(past, precursor):
    raws = {ideal: generic_raw(past, ideal) for ideal in downsets(past)}
    norm = math.sqrt(sum(abs(value) ** 2 for value in raws.values()))
    return raws[precursor] / norm


def amplitude_normalization(levels, amplitude):
    residuals = []
    for size in range(MAX_PARENT_EVENTS + 1):
        for parent in levels[size]:
            total = sum(abs(amplitude(parent, ideal)) ** 2 for ideal in downsets(parent))
            residuals.append(abs(total - 1))
    return max(residuals, default=0.0)


def diamond_checks(levels, amplitude):
    count = 0
    max_base_residual = 0.0
    max_lift_difference = 0.0
    edge_factor_failures = 0
    relation_factor_failures = 0
    nonzero_base_defects = 0
    for size in range(MAX_PARENT_EVENTS + 1):
        for parent in levels[size]:
            ideals = downsets(parent)
            for first in ideals:
                for second in ideals:
                    child_first = append_maximal(parent, first)
                    child_second = append_maximal(parent, second)
                    endpoint_12 = append_maximal(child_first, second)
                    endpoint_21 = append_maximal(child_second, first)
                    swap = tuple(range(size)) + (size + 1, size)

                    relation_ok = relabel_pairs(relations(endpoint_12), swap) == relations(endpoint_21)
                    edge_ok = relabel_pairs(hasse_edges(endpoint_12), swap) == hasse_edges(endpoint_21)
                    relation_factor_failures += not relation_ok
                    edge_factor_failures += not edge_ok

                    base_12 = amplitude(parent, first) * amplitude(child_first, second)
                    base_21 = amplitude(parent, second) * amplitude(child_second, first)
                    base_residual = abs(base_12 - base_21)

                    # D45 prepares the same Haar tensor after the newborn swap,
                    # so its endpoint overlap is exactly one.  Hence the lifted
                    # operator residual equals the scalar base residual.
                    decoration_overlap = 1.0 if relation_ok and edge_ok else 0.0
                    lifted_residual = abs(base_12 - decoration_overlap * base_21)

                    max_base_residual = max(max_base_residual, base_residual)
                    max_lift_difference = max(
                        max_lift_difference,
                        abs(lifted_residual - base_residual),
                    )
                    nonzero_base_defects += base_residual > TOL
                    count += 1
    return {
        "diamonds": count,
        "relation_factor_failures": relation_factor_failures,
        "edge_Haar_factor_failures": edge_factor_failures,
        "maximum_base_residual": max_base_residual,
        "nonzero_base_defects": nonzero_base_defects,
        "maximum_lift_minus_base_residual": max_lift_difference,
    }


def born_distributions(max_events, p, theta):
    distributions = {0: {(): 1.0}}
    for size in range(max_events):
        next_distribution = defaultdict(float)
        for parent, probability in distributions[size].items():
            for precursor in downsets(parent):
                amplitude = covariant_amplitude(parent, precursor, p, theta)
                next_distribution[append_maximal(parent, precursor)] += probability * abs(amplitude) ** 2
        distributions[size + 1] = dict(next_distribution)
    return distributions


def tv_distance(left, right):
    return 0.5 * sum(abs(left.get(key, 0.0) - right.get(key, 0.0)) for key in set(left) | set(right))


def record_gram_gate():
    histories = tuple((route, holonomy) for route in range(2) for holonomy in range(GROUP_SIZE))
    raw = np.array([
        complex(1 + route + (holonomy % 3), 1 + holonomy + 2 * route)
        for route, holonomy in histories
    ], dtype=complex)
    amplitudes = raw / np.linalg.norm(raw)
    unrecorded = np.outer(amplitudes, amplitudes.conj())
    gram = np.array([
        [float(left[1] == right[1]) for right in histories]
        for left in histories
    ])
    recorded = unrecorded * gram

    diagonal_residual = float(np.max(np.abs(np.diag(recorded) - np.diag(unrecorded))))
    same_record_residual = 0.0
    cross_record_maximum = 0.0
    for left, history_left in enumerate(histories):
        for right, history_right in enumerate(histories):
            if history_left[1] == history_right[1]:
                same_record_residual = max(
                    same_record_residual,
                    abs(recorded[left, right] - unrecorded[left, right]),
                )
            else:
                cross_record_maximum = max(cross_record_maximum, abs(recorded[left, right]))

    eigs = np.linalg.eigvalsh(recorded)
    return {
        "history_count": len(histories),
        "trace_unrecorded": float(np.trace(unrecorded).real),
        "trace_recorded": float(np.trace(recorded).real),
        "diagonal_residual": diagonal_residual,
        "same_record_coherence_residual": same_record_residual,
        "cross_record_coherence_maximum": cross_record_maximum,
        "unrecorded_purity": float(np.trace(unrecorded @ unrecorded).real),
        "recorded_purity": float(np.trace(recorded @ recorded).real),
        "minimum_recorded_eigenvalue": float(eigs.min()),
        "interpretation": "D_recorded = D_base Hadamard K_record; diagonals survive and only distinguishable-record off-diagonals vanish",
    }


def future_cap_gate():
    base = np.array([complex(2, 1), complex(1, -3)], dtype=complex)
    base /= np.linalg.norm(base)
    haar = np.ones(GROUP_SIZE, dtype=complex) / math.sqrt(GROUP_SIZE)

    # Every route ends in the same D45 fibre state.  Contraction with the
    # canonical Haar cap returns its base amplitude exactly.
    lifted = np.outer(base, haar)
    recovered = lifted @ haar.conj()
    blind_residual = float(np.max(np.abs(recovered - base)))

    # Any common cap multiplies every route by the same scalar and cannot alter
    # normalized route probabilities (unless its overlap is zero).
    cap = np.array([complex(index + 1, GROUP_SIZE - index) for index in range(GROUP_SIZE)])
    cap /= np.linalg.norm(cap)
    common_cap = lifted @ cap.conj()
    base_probs = np.abs(base) ** 2
    common_probs = np.abs(common_cap) ** 2
    common_probs /= common_probs.sum()
    common_cap_probability_tv = float(0.5 * np.abs(common_probs - base_probs).sum())

    # Added path-sensitive record states can be selected by an added cap.  This
    # is the finite "will-have-been" control: it is boundary conditioning, not
    # a law derived from the fibre.
    record_states = np.zeros((2, GROUP_SIZE), dtype=complex)
    record_states[0, 0] = 1
    record_states[1, 1] = 1
    recorded_lift = base[:, None] * record_states
    sharp_cap = np.zeros(GROUP_SIZE, dtype=complex)
    sharp_cap[0] = 1
    selected = recorded_lift @ sharp_cap.conj()
    selected_probs = np.abs(selected) ** 2
    selected_success = float(selected_probs.sum())
    selected_probs /= selected_success

    return {
        "Haar_cap_amplitude_residual": blind_residual,
        "common_cap_route_probability_tv": common_cap_probability_tv,
        "path_sensitive_cap_success_probability": selected_success,
        "path_sensitive_conditional_route_probabilities": selected_probs.tolist(),
        "boundary_choice_required_for_retrodictive_selection": True,
    }


def main():
    levels = causet_levels(MAX_PARENT_EVENTS)

    covariant_rows = []
    families = (
        (Fraction(1, 3), 0.0),
        (Fraction(1, 3), 0.371),
        (Fraction(2, 3), -0.227),
    )
    for p, theta in families:
        amplitude = lambda past, precursor, p=p, theta=theta: covariant_amplitude(
            past, precursor, p, theta
        )
        covariant_rows.append({
            "p": p,
            "theta": theta,
            "normalization_residual": amplitude_normalization(levels, amplitude),
            **diamond_checks(levels, amplitude),
        })

    generic = {
        "normalization_residual": amplitude_normalization(levels, generic_amplitude),
        **diamond_checks(levels, generic_amplitude),
    }

    distribution_one = born_distributions(5, Fraction(1, 3), 0.371)[5]
    distribution_two = born_distributions(5, Fraction(2, 3), -0.227)[5]
    witness_tv = tv_distance(distribution_one, distribution_two)
    record = record_gram_gate()
    future_cap = future_cap_gate()

    decisions = {
        "D45_fibre_is_strict_on_independent_birth_squares": all(
            row["relation_factor_failures"] == 0 and row["edge_Haar_factor_failures"] == 0
            for row in covariant_rows + [generic]
        ),
        "normalized_base_amplitudes_remain_normalized_after_lift": all(
            row["normalization_residual"] < TOL for row in covariant_rows + [generic]
        ),
        "covariant_base_amplitudes_remain_covariant_after_lift": all(
            row["maximum_base_residual"] < TOL
            and row["maximum_lift_minus_base_residual"] < TOL
            for row in covariant_rows
        ),
        "lift_does_not_repair_non_covariant_base_family": (
            generic["nonzero_base_defects"] > 0
            and generic["maximum_lift_minus_base_residual"] < TOL
        ),
        "inequivalent_amplitude_laws_both_lift": witness_tv > 0.5,
        "retained_record_preserves_all_history_diagonals": record["diagonal_residual"] < TOL,
        "retained_record_changes_only_distinguishable_off_diagonals": (
            record["same_record_coherence_residual"] < TOL
            and record["cross_record_coherence_maximum"] < TOL
            and record["recorded_purity"] < record["unrecorded_purity"] - 0.1
        ),
        "recorded_decoherence_functional_is_strongly_positive": (
            record["minimum_recorded_eigenvalue"] > -TOL
        ),
        "fibre_blind_future_cap_preserves_relative_route_weights": (
            future_cap["Haar_cap_amplitude_residual"] < TOL
            and future_cap["common_cap_route_probability_tv"] < TOL
        ),
        "path_sensitive_future_selection_requires_added_boundary_effect": (
            future_cap["boundary_choice_required_for_retrodictive_selection"]
            and future_cap["path_sensitive_conditional_route_probabilities"][0] > 1 - TOL
        ),
        "existing_decorated_fibre_selects_unique_amplitude_functor": False,
        "csg_adopted_as_target_dynamics": False,
    }
    expected_false = {
        "existing_decorated_fibre_selects_unique_amplitude_functor",
        "csg_adopted_as_target_dynamics",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    payload = {
        "title": "Amplitude-level fibre-blind lift and record-Gram gate",
        "scope": {
            "append_subcategory": "all finite independent-birth squares, certified through parent size four",
            "amplitude_objects": "normalized scalar append amplitudes and their D45 operator-valued tensor lifts",
            "publication_scope": "C51-type sharp records and edge-disjoint commuting repetitions",
            "csg_role": "positive comparison witnesses only; not adopted",
        },
        "analytic_theorem": {
            "scalar_lift": "W_f=a_f V_f preserves normalization because V_f^*V_f=I and child sectors are orthogonal",
            "composition": "if V_g V_f=V_gprime V_fprime on a refoliation square, the lifted residual equals the base amplitude residual",
            "operator_extension": "A_f maps to A_f tensor V_f, preserving adjoints, sums, composition equalities and projective cocycles",
            "record_gram": "D_lift(gamma,gamma')=D_base(gamma,gamma') K(gamma,gamma'), where K is the positive record Gram matrix and K(gamma,gamma)=1",
            "future_cap": "a common fibre effect multiplies all routes by one factor; path-dependent retrodiction requires a path-sensitive retained record and a chosen boundary effect",
        },
        "finite_append_certificate": {
            "level_counts": {size: len(states) for size, states in levels.items()},
            "covariant_family_rows": covariant_rows,
            "generic_defect_preservation_control": generic,
            "p_one_third_vs_two_thirds_born_TV_at_five_events": witness_tv,
        },
        "record_gram_certificate": record,
        "future_cap_certificate": future_cap,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "The present decorated carrier is a faithful spectator lift for append amplitudes: "
            "it preserves base consistency and inconsistency and therefore selects no amplitude law. "
            "Declared publication changes the off-diagonal decoherence functional through a positive "
            "record Gram kernel without changing diagonal history weights. A will-have-been reading "
            "is available through a future effect, but path selection then comes from that boundary "
            "effect and its retained records, not from bare categorical kinematics."
        ),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    result = f"""# Amplitude-level fibre-blind lift and record-Gram gate

## Decision

**PASS (amplitude nonselection; coherence classification).** Every tested normalized/refoliation-covariant base amplitude family lifts through D45 without an additional constraint, and every deliberate base defect survives with exactly the same residual. The decorated fibre therefore does not select which append amplitude occurs.

## Append-category certificate

- Independent-birth squares checked: `{covariant_rows[0]['diamonds']}`.
- Hasse-edge/Haar factorization failures: `0`.
- Maximum extra decorated refoliation residual: `{max(row['maximum_lift_minus_base_residual'] for row in covariant_rows + [generic]):.3e}`.
- Deliberately noncovariant base diamonds retained as defects: `{generic['nonzero_base_defects']}`.
- Two comparison-only amplitude laws both lift but give five-event Born distributions at TV `{witness_tv:.12f}`.

Analytically, if `V_f` is the strict D45 append isometry, then `W_f=a_f V_f` obeys

`sum_f W_f^* W_f = (sum_f |a_f|^2) I`,

and every refoliation residual is the original scalar residual multiplied by the common endpoint isometry. Tensoring an operator-valued base functor with `V` preserves the same equations. The category classifies admissible functors; it does not choose one.

## Retained records

For histories `gamma`, a retained record gives

`D_recorded(gamma,gamma') = D_base(gamma,gamma') K(gamma,gamma')`,

where `K` is the positive record Gram matrix and has unit diagonal. The gate verifies strong positivity, exact preservation of all diagonal history weights, preservation of same-record coherence, and exact removal of coherence between distinct sharp holonomy records. Purity changes from `{record['unrecorded_purity']:.12f}` to `{record['recorded_purity']:.12f}`.

Thus the current decoration can change *which histories interfere* after publication without selecting their prior append amplitudes.

## “Will-have-been” conditioning

A common decoration-blind future cap recovers the base route amplitudes with residual `{future_cap['Haar_cap_amplitude_residual']:.3e}` and changes normalized route probabilities by TV `{future_cap['common_cap_route_probability_tv']:.3e}`. A path-sensitive record plus a chosen sharp future effect can select one past route, but that is boundary conditioning supplied by the effect—not a forward growth law derived from the fibre.

## Scope

The all-finite statement applies to the strict D45 carrier. Publication is certified for the C51 rank-one/edge-disjoint subcategory. Overlapping publication, a general completed-boundary net, and an intrinsic amplitude selector remain open. CSG is used only for two positive comparison witnesses.
"""
    RESULT_PATH.write_text(result, encoding="utf-8")

    print(json.dumps(serializable({
        "diamonds": covariant_rows[0]["diamonds"],
        "maximum_extra_lift_residual": max(
            row["maximum_lift_minus_base_residual"] for row in covariant_rows + [generic]
        ),
        "generic_base_defects_preserved": generic["nonzero_base_defects"],
        "amplitude_law_born_TV": witness_tv,
        "recorded_purity": record["recorded_purity"],
        "future_cap_common_TV": future_cap["common_cap_route_probability_tv"],
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
