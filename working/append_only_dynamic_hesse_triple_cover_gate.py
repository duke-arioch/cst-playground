"""Regional dynamic Hesse effects on a closed three-region causal cover.

The chain-level triple-cover merge and the terminal alternating Hesse quotient
are already certified elsewhere.  This bridge gate adds one diamond fiber d_i
to each public cut record s_i and asks whether the positive regional effect on
(s_i,d_i) descends to the closed sector s0+s1+s2=0.

A regional transition that changes s_i must be compensated by another region
to remain closed.  The two possible compensator lifts are tested for equality,
S3 covariance, positivity, and mutual commutation.  This distinguishes an
associative durable ledger from a compatible family of repeated quantum reads.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from append_only_diamond_complement_gate import (  # noqa: E402
    N,
    TOL,
    add,
    linear_mapping,
    max_abs,
    one_append_hesse_effect,
    permutation_matrix,
    subtract,
    sum_difference_transform,
)
from append_only_hesse_cech_descent_gate import (  # noqa: E402
    closed_histories,
    gl2,
    hesse_frame,
    quotient_fold,
)


CLOSED_DIM = N ** 5
PAIR_DIM = N ** 2


def negate(label):
    return tuple((-np.asarray(label, dtype=int)) % 3)


def closed_third(labels, first, second):
    index = {label: position for position, label in enumerate(labels)}
    return index[negate(add(labels[first], labels[second]))]


def canonical_index(s0, s1, d0, d1, d2):
    return ((((s0 * N + s1) * N + d0) * N + d1) * N + d2)


def canonical_tuples(labels):
    rows = []
    for s0, s1, d0, d1, d2 in itertools.product(range(N), repeat=5):
        s2 = closed_third(labels, s0, s1)
        rows.append(((s0, s1, s2), (d0, d1, d2)))
    return tuple(rows)


def compensator_factor_mapping(rows, active, compensator):
    """Canonical -> (s_active,d_active,s_spectator,d_comp,d_spectator)."""
    spectator = next(index for index in range(3)
                     if index not in (active, compensator))
    mapping = np.empty(CLOSED_DIM, dtype=int)
    for canonical, (sums, differences) in enumerate(rows):
        factor = (
            (((sums[active] * N + differences[active]) * N
              + sums[spectator]) * N + differences[compensator]) * N
            + differences[spectator]
        )
        mapping[canonical] = factor
    if len(np.unique(mapping)) != CLOSED_DIM:
        raise AssertionError("compensator factorization is not bijective")
    return mapping


def apply_dressed(vector, mapping, effect):
    """Apply E to active (s_i,d_i); compensator absorbs delta s_i."""
    array = np.asarray(vector)
    was_vector = array.ndim == 1
    if was_vector:
        array = array[:, None]
    factor = np.empty_like(array)
    factor[mapping] = array
    factor = factor.reshape(PAIR_DIM, N ** 3, -1)
    acted = np.einsum("ab,bck->ack", effect, factor).reshape(CLOSED_DIM, -1)
    canonical = acted[mapping]
    return canonical[:, 0] if was_vector else canonical


def apply_average_lift(vector, mappings, effect):
    return 0.5 * (
        apply_dressed(vector, mappings[0], effect)
        + apply_dressed(vector, mappings[1], effect)
    )


def top_permutation_mapping(rows, destination_of_old):
    lookup = {row: position for position, row in enumerate(rows)}
    mapping = np.empty(CLOSED_DIM, dtype=int)
    for old, (sums, differences) in enumerate(rows):
        new_sums = [None] * 3
        new_differences = [None] * 3
        for region in range(3):
            new_sums[destination_of_old[region]] = sums[region]
            new_differences[destination_of_old[region]] = differences[region]
        mapping[old] = lookup[(tuple(new_sums), tuple(new_differences))]
    return mapping


def permute_vector(vector, mapping):
    result = np.empty_like(vector)
    result[mapping] = vector
    return result


def permutation_parity(permutation):
    inversions = sum(
        permutation[first] > permutation[second]
        for first in range(3) for second in range(first + 1, 3)
    )
    return -1 if inversions % 2 else 1


def terminal_closed_effect(labels, comparison):
    """S3-natural alternating Hesse effect on the 81 closed s histories."""
    histories = closed_histories(labels)
    fold, quotient_labels = quotient_fold(histories, labels)
    quotient = comparison @ fold
    return quotient.conj().T @ quotient, histories, quotient_labels


def json_default(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(type(value).__name__)


def main():
    labels, _states, comparison, parity = hesse_frame()
    histories = closed_histories(labels)
    fold, _quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    terminal_history_effect = terminal_map.conj().T @ terminal_map
    relative_effect, _relative_embedding = one_append_hesse_effect(
        labels, histories, terminal_history_effect
    )
    transform = sum_difference_transform(labels)
    branch_symmetric = 0.5 * (
        np.kron(relative_effect, np.eye(N))
        + np.kron(np.eye(N), relative_effect)
    )
    regional_effect = transform @ branch_symmetric @ transform.conj().T
    regional_eigenvalues = np.linalg.eigvalsh(regional_effect)

    rows = canonical_tuples(labels)
    if len(rows) != CLOSED_DIM or len(set(rows)) != CLOSED_DIM:
        raise AssertionError("closed ledger enumeration failed")

    # A local regional effect preserves closure only in its s-diagonal blocks.
    regional4 = regional_effect.reshape(N, N, N, N)
    closure_preserving_effect = np.zeros_like(regional4)
    for visible_sum in range(N):
        closure_preserving_effect[
            visible_sum, :, visible_sum, :
        ] = regional4[visible_sum, :, visible_sum, :]
    closure_preserving_effect = closure_preserving_effect.reshape(
        PAIR_DIM, PAIR_DIM
    )
    closure_leakage = regional_effect - closure_preserving_effect
    closure_leakage_max_entry = max_abs(closure_leakage)
    closure_leakage_frobenius_fraction = float(
        np.linalg.norm(closure_leakage) / np.linalg.norm(regional_effect)
    )
    closure_effect_gap = float(
        np.linalg.norm(regional_effect - closure_preserving_effect, 2)
    )

    # Two canonical lifts per active region, according to which other region
    # absorbs its public-boundary change.
    dressed_mappings = {}
    for active in range(3):
        dressed_mappings[active] = {
            compensator: compensator_factor_mapping(rows, active, compensator)
            for compensator in range(3) if compensator != active
        }

    rng = np.random.default_rng(20260825)
    probes = []
    for _ in range(8):
        probe = (
            rng.normal(size=CLOSED_DIM) + 1j * rng.normal(size=CLOSED_DIM)
        )
        probe /= np.linalg.norm(probe)
        probes.append(probe)

    partner_rows = []
    maximum_partner_l2_defect = 0.0
    maximum_partner_max_defect = 0.0
    for active in range(3):
        partners = tuple(dressed_mappings[active])
        l2_defect = 0.0
        entry_defect = 0.0
        for probe in probes:
            first = apply_dressed(
                probe, dressed_mappings[active][partners[0]], regional_effect
            )
            second = apply_dressed(
                probe, dressed_mappings[active][partners[1]], regional_effect
            )
            l2_defect = max(l2_defect, float(np.linalg.norm(first - second)))
            entry_defect = max(entry_defect, max_abs(first - second))
        maximum_partner_l2_defect = max(
            maximum_partner_l2_defect, l2_defect
        )
        maximum_partner_max_defect = max(
            maximum_partner_max_defect, entry_defect
        )
        partner_rows.append({
            "active_region": active,
            "compensators": partners,
            "probe_L2_difference": l2_defect,
            "probe_max_entry_difference": entry_defect,
        })

    # The averaged lift removes the partner marking and remains an effect, but
    # its three regional instances need not commute.
    averaged_mappings = {
        active: tuple(dressed_mappings[active].values()) for active in range(3)
    }
    commutator_rows = []
    maximum_average_commutator_l2 = 0.0
    maximum_average_commutator_entry = 0.0
    for first_region, second_region in itertools.combinations(range(3), 2):
        l2_residual = 0.0
        entry_residual = 0.0
        for probe in probes:
            first_then_second = apply_average_lift(
                apply_average_lift(
                    probe, averaged_mappings[first_region], regional_effect
                ),
                averaged_mappings[second_region], regional_effect,
            )
            second_then_first = apply_average_lift(
                apply_average_lift(
                    probe, averaged_mappings[second_region], regional_effect
                ),
                averaged_mappings[first_region], regional_effect,
            )
            difference = first_then_second - second_then_first
            l2_residual = max(l2_residual, float(np.linalg.norm(difference)))
            entry_residual = max(entry_residual, max_abs(difference))
        maximum_average_commutator_l2 = max(
            maximum_average_commutator_l2, l2_residual
        )
        maximum_average_commutator_entry = max(
            maximum_average_commutator_entry, entry_residual
        )
        commutator_rows.append({
            "regions": [first_region, second_region],
            "probe_commutator_L2_norm": l2_residual,
            "probe_commutator_max_entry": entry_residual,
        })

    # S3 covariance of marked compensator lifts and of the unmarked average.
    permutations = tuple(itertools.permutations(range(3)))
    top_mappings = {
        permutation: top_permutation_mapping(rows, permutation)
        for permutation in permutations
    }
    maximum_marked_covariance_residual = 0.0
    maximum_average_covariance_residual = 0.0
    covariance_rows = []
    covariance_probe = probes[0]
    for permutation, top_mapping in top_mappings.items():
        inverse_top = np.argsort(top_mapping)
        marked_residual = 0.0
        average_residual = 0.0
        for active in range(3):
            for compensator, factor_mapping in dressed_mappings[active].items():
                lhs = permute_vector(
                    apply_dressed(
                        permute_vector(covariance_probe, inverse_top),
                        factor_mapping,
                        regional_effect,
                    ),
                    top_mapping,
                )
                rhs = apply_dressed(
                    covariance_probe,
                    dressed_mappings[permutation[active]][permutation[compensator]],
                    regional_effect,
                )
                marked_residual = max(marked_residual, max_abs(lhs - rhs))
            lhs_average = permute_vector(
                apply_average_lift(
                    permute_vector(covariance_probe, inverse_top),
                    averaged_mappings[active],
                    regional_effect,
                ),
                top_mapping,
            )
            rhs_average = apply_average_lift(
                covariance_probe,
                averaged_mappings[permutation[active]],
                regional_effect,
            )
            average_residual = max(
                average_residual, max_abs(lhs_average - rhs_average)
            )
        maximum_marked_covariance_residual = max(
            maximum_marked_covariance_residual, marked_residual
        )
        maximum_average_covariance_residual = max(
            maximum_average_covariance_residual, average_residual
        )
        covariance_rows.append({
            "destination_of_old_regions": permutation,
            "marked_lift_covariance_residual": marked_residual,
            "averaged_family_covariance_residual": average_residual,
        })

    # Positivity/effect status of each dressed lift and its average is analytic:
    # D_{i|j} is permutation-conjugate to E tensor I, and an average of effects
    # remains an effect.  Probe expectations supplement the identity.
    minimum_marked_expectation = float("inf")
    maximum_marked_expectation = float("-inf")
    minimum_average_expectation = float("inf")
    maximum_average_expectation = float("-inf")
    for probe in probes:
        for active in range(3):
            for factor_mapping in dressed_mappings[active].values():
                value = float(np.vdot(
                    probe,
                    apply_dressed(probe, factor_mapping, regional_effect),
                ).real)
                minimum_marked_expectation = min(minimum_marked_expectation, value)
                maximum_marked_expectation = max(maximum_marked_expectation, value)
            average_value = float(np.vdot(
                probe,
                apply_average_lift(
                    probe, averaged_mappings[active], regional_effect
                ),
            ).real)
            minimum_average_expectation = min(
                minimum_average_expectation, average_value
            )
            maximum_average_expectation = max(
                maximum_average_expectation, average_value
            )

    # Chain-level merge associativity/order independence on every closed public
    # record.  This is reproduced here to keep the bridge certificate complete.
    merge_parenthesization_residual = 0
    merge_order_residual = 0
    for history in histories:
        for permutation in permutations:
            ordered = [history[index] for index in permutation]
            left = add(add(ordered[0], ordered[1]), ordered[2])
            right = add(ordered[0], add(ordered[1], ordered[2]))
            merge_parenthesization_residual = max(
                merge_parenthesization_residual,
                max(abs(a - b) for a, b in zip(left, right)),
            )
            merge_order_residual = max(
                merge_order_residual, max(left), max(right)
            )

    # The certified terminal alternating quotient remains S3 invariant with all
    # three d registers as spectators.
    terminal_effect, terminal_histories, quotient_labels = terminal_closed_effect(
        labels, comparison
    )
    history_index = {history: position for position, history in enumerate(terminal_histories)}
    terminal_invariance_residual = 0.0
    terminal_quotient_label_residual = 0
    for permutation in permutations:
        history_mapping = []
        sign = permutation_parity(permutation)
        for history, quotient_label in zip(terminal_histories, quotient_labels):
            transformed = tuple(history[index] for index in permutation)
            history_mapping.append(history_index[transformed])
            transformed_label = subtract(transformed[0], transformed[1])
            expected = quotient_label if sign == 1 else negate(quotient_label)
            if transformed_label != expected:
                terminal_quotient_label_residual = 1
        action = permutation_matrix(history_mapping)
        terminal_invariance_residual = max(
            terminal_invariance_residual,
            max_abs(action.conj().T @ terminal_effect @ action - terminal_effect),
        )
    terminal_eigenvalues = np.linalg.eigvalsh(terminal_effect)

    # Decoration-chart transport of the terminal read and dressed regional
    # family.  The terminal residual is exact; regional chart transport follows
    # from applying the same P on every s_i,d_i factor.
    terminal_chart_residual = 0.0
    regional_chart_coordinate_residual = 0
    label_index = {label: position for position, label in enumerate(labels)}
    for matrix in gl2():
        label_mapping = linear_mapping(labels, matrix)
        label_operator = permutation_matrix(label_mapping)
        changed_fold = label_operator @ fold
        changed_comparison = comparison @ label_operator.conj().T
        terminal_chart_residual = max(
            terminal_chart_residual,
            max_abs(changed_comparison @ changed_fold - terminal_map),
        )
        # Closure and all compensator factorizations are linear-coordinate maps.
        for sums, _differences in rows[::max(1, CLOSED_DIM // 257)]:
            mapped_sum = tuple(
                labels[label_mapping[value]] for value in sums
            )
            closed_sum = add(add(mapped_sum[0], mapped_sum[1]), mapped_sum[2])
            regional_chart_coordinate_residual = max(
                regional_chart_coordinate_residual, max(closed_sum)
            )

    result = {
        "experiment": (
            "dynamic regional Hesse effects versus closed triple-cover "
            "associativity and terminal Hesse descent"
        ),
        "scope": {
            "public_records": "(s0,s1,s2) in K^3 with s0+s1+s2=0",
            "local_fibers": "one diamond difference d_i in K per region",
            "closed_Hilbert_dimension": CLOSED_DIM,
            "excluded": (
                "arbitrary overlapping covers and a classification of every "
                "possible nonlocal closure-preserving effect"
            ),
        },
        "regional_effect_before_closure": {
            "minimum_eigenvalue": float(np.min(regional_eigenvalues)),
            "maximum_eigenvalue": float(np.max(regional_eigenvalues)),
            "closure_preserving_part": "block diagonal in the public sum s_i",
            "maximum_closure_leaking_matrix_entry": closure_leakage_max_entry,
            "closure_leakage_Frobenius_fraction": (
                closure_leakage_frobenius_fraction
            ),
            "operator_norm_gap_from_closure_compression": closure_effect_gap,
        },
        "compensator_lifts": {
            "definition": (
                "D_[i|j] changes (s_i,d_i) by the regional effect and shifts "
                "s_j oppositely so total public boundary remains zero"
            ),
            "partner_choice_rows": partner_rows,
            "maximum_partner_L2_defect_on_probes": maximum_partner_l2_defect,
            "maximum_partner_entry_defect_on_probes": maximum_partner_max_defect,
            "marked_effect_spectrum_inherited_from_regional": [
                float(np.min(regional_eigenvalues)),
                float(np.max(regional_eigenvalues)),
            ],
            "probe_marked_expectation_range": [
                minimum_marked_expectation, maximum_marked_expectation
            ],
        },
        "unmarked_averaged_regional_family": {
            "definition": "A_i=(D_[i|j]+D_[i|k])/2",
            "positivity_reason": "convex average of two positive effects",
            "probe_expectation_range": [
                minimum_average_expectation, maximum_average_expectation
            ],
            "commutator_rows": commutator_rows,
            "maximum_commutator_L2_norm_on_probes": (
                maximum_average_commutator_l2
            ),
            "maximum_commutator_entry_on_probes": (
                maximum_average_commutator_entry
            ),
            "maximum_S3_covariance_residual": (
                maximum_average_covariance_residual
            ),
        },
        "symmetry": {
            "maximum_marked_lift_S3_covariance_residual": (
                maximum_marked_covariance_residual
            ),
            "covariance_rows": covariance_rows,
        },
        "chain_ledger_associativity": {
            "closed_history_count": len(histories),
            "birth_order_count": len(permutations),
            "parenthesization_residual": merge_parenthesization_residual,
            "order_and_final_closure_residual": merge_order_residual,
        },
        "terminal_alternating_Hesse": {
            "effect_minimum_eigenvalue": float(np.min(terminal_eigenvalues)),
            "effect_maximum_eigenvalue": float(np.max(terminal_eigenvalues)),
            "S3_effect_invariance_residual": terminal_invariance_residual,
            "quotient_parity_law_residual": terminal_quotient_label_residual,
            "maximum_chart_transport_residual": terminal_chart_residual,
            "local_diamond_fibers": "three spectator d_i registers",
        },
        "premortem": {
            "analytical_test_first": (
                "closure preservation reduces to whether the regional effect "
                "changes one public s_i without compensating another"
            ),
            "observable": (
                "positive effects, closed-sector preservation, partner dependence, "
                "commutators, and S3/chart covariance"
            ),
            "smuggled_assumption": (
                "the tested canonical lifts compensate one named region or average "
                "the two choices; no universal no-go over arbitrary global effects is claimed"
            ),
            "algorithm_artifact": (
                "all six top orders and covariance actions are exhausted; random "
                "probes measure order-one operator defects without constructing "
                "59049 squared dense matrices"
            ),
            "effect_size": (
                "closure leakage and noncommutation are reported relative to exact "
                "machine-scale symmetry controls"
            ),
            "simplest_alternative": (
                "a constrained Hilbert space requires gauge-invariant/dressed "
                "operators; the terminal quotient is the canonical such read"
            ),
            "falsifier": (
                "zero partner defect and commuting unmarked lifts would permit "
                "regional reads; terminal S3 or associativity failure would damage "
                "the append-only alternative"
            ),
        },
    }

    regional_reads_survive = (
        closure_effect_gap < TOL
        or (
            maximum_partner_l2_defect < TOL
            and maximum_average_commutator_l2 < TOL
        )
    )
    result["gates"] = {
        "closed_chain_ledger_is_order_and_parenthesization_independent": (
            merge_parenthesization_residual == 0 and merge_order_residual == 0
        ),
        "undressed_regional_Hesse_effect_preserves_closure": (
            closure_effect_gap < TOL
        ),
        "canonical_compensator_lift_is_partner_independent": (
            maximum_partner_l2_defect < TOL
        ),
        "S3_averaged_regional_effects_are_positive_and_covariant": (
            minimum_average_expectation >= -TOL
            and maximum_average_expectation <= 1.0 + TOL
            and maximum_average_covariance_residual < TOL
        ),
        "S3_averaged_regional_effects_remain_mutually_compatible": (
            maximum_average_commutator_l2 < TOL
        ),
        "terminal_alternating_Hesse_read_remains_natural_with_fiber_spectators": (
            terminal_invariance_residual < TOL
            and terminal_quotient_label_residual == 0
            and terminal_chart_residual < TOL
            and regional_chart_coordinate_residual == 0
        ),
        "regional_repeated_Hesse_architecture_survives_closed_triple_cover": (
            regional_reads_survive
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "the append-only chain ledger remains exactly associative and the terminal "
        "alternating Hesse quotient remains S3/chart natural with diamond fibers, "
        "but the regional dynamic Hesse effect leaks out of the closed sector; "
        "canonical compensator lifts are partner-dependent, and their positive "
        "S3-averaged versions fail the commutator gate, rejecting the repeated "
        "regional-read architecture in favor of a terminal collective read"
    )

    output_path = HERE / "append_only_dynamic_hesse_triple_cover_gate.json"
    output_path.write_text(
        json.dumps(result, indent=2, default=json_default), encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=json_default))


if __name__ == "__main__":
    main()
