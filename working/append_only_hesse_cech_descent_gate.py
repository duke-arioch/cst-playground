"""Descent of a terminal Hesse read through the triple-cover Cech quotient.

For the three-component cut and three incomparable top births, the closed
ledger is

    W = {(k0,k1,k2) in K^3 : k0+k1+k2=0},  K=F3^2.

This script first rejects the marked product read that chooses two top
coordinates.  It then tests the characteristic-three alternating quotient

    d(k0,k1,k2) = k0-k1.

On W over F3, all cyclic pair differences coincide and odd top permutations
reverse d.  The quotient is therefore S3-covariant without choosing a top,
pair, or spanning tree.  A Hesse boundary frame is applied only after coherent
folding over the diagonal kernel.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 1.0e-10


def permutation_parity(permutation):
    inversions = sum(
        permutation[first] > permutation[second]
        for first in range(len(permutation))
        for second in range(first + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def permutation_matrix(mapping):
    operator = np.zeros((len(mapping), len(mapping)), dtype=complex)
    operator[mapping, np.arange(len(mapping))] = 1.0
    return operator


def hesse_frame():
    labels = tuple(itertools.product(range(MOD), repeat=2))
    shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    clock = np.diag((1.0, OMEGA, OMEGA ** 2))
    fiducial = np.asarray((0.0, 1.0, -1.0), dtype=complex) / np.sqrt(2.0)
    states = tuple(
        np.linalg.matrix_power(shift, first)
        @ np.linalg.matrix_power(clock, second)
        @ fiducial
        for first, second in labels
    )
    comparison = np.column_stack(states) / np.sqrt(3.0)
    parity = np.zeros((3, 3), dtype=complex)
    for old in range(3):
        parity[-old % MOD, old] = 1.0
    return labels, states, comparison, parity


def add(first, second):
    return tuple((np.asarray(first) + np.asarray(second)) % MOD)


def negate(label):
    return tuple((-np.asarray(label)) % MOD)


def subtract(first, second):
    return tuple((np.asarray(first) - np.asarray(second)) % MOD)


def closed_histories(labels):
    return tuple(
        (first, second, negate(add(first, second)))
        for first in labels
        for second in labels
    )


def permute_history(history, permutation):
    return tuple(history[permutation[index]] for index in range(3))


def top_action(histories, permutation):
    index = {history: position for position, history in enumerate(histories)}
    mapping = [
        index[permute_history(history, permutation)] for history in histories
    ]
    return permutation_matrix(mapping)


def quotient_fold(histories, labels):
    label_index = {label: index for index, label in enumerate(labels)}
    fold = np.zeros((len(labels), len(histories)), dtype=complex)
    quotient_labels = []
    for column, history in enumerate(histories):
        quotient = subtract(history[0], history[1])
        quotient_labels.append(quotient)
        fold[label_index[quotient], column] = 1.0 / 3.0
    return fold, tuple(quotient_labels)


def marked_product_read(histories, labels, comparison):
    history_index = {history: index for index, history in enumerate(histories)}
    coordinate_order = tuple(
        (first, second, negate(add(first, second)))
        for first in labels for second in labels
    )
    reorder = permutation_matrix([
        history_index[history] for history in coordinate_order
    ])
    return np.kron(comparison, comparison) @ reorder.conj().T


def mod_rank(matrix, modulus):
    array = np.asarray(matrix, dtype=int).copy() % modulus
    row = 0
    rank = 0
    for column in range(array.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, array.shape[0])
             if array[candidate, column] % modulus),
            None,
        )
        if pivot is None:
            continue
        array[[row, pivot]] = array[[pivot, row]]
        inverse = pow(int(array[row, column]), -1, modulus)
        array[row] = array[row] * inverse % modulus
        for other in range(array.shape[0]):
            if other != row and array[other, column] % modulus:
                array[other] = (
                    array[other] - array[other, column] * array[row]
                ) % modulus
        row += 1
        rank += 1
        if row == array.shape[0]:
            break
    return rank


def hom_standard_to_sign_dimension(modulus):
    # Coordinates (x0,x1) represent (x0,x1,-x0-x1) in the zero-sum top module.
    basis = np.asarray(((1, 0), (0, 1), (-1, -1)), dtype=int) % modulus
    constraints = []
    for permutation in itertools.permutations(range(3)):
        action = np.zeros((2, 2), dtype=int)
        for column in range(2):
            transformed = basis[list(permutation), column] % modulus
            action[:, column] = transformed[:2]
        sign = permutation_parity(permutation) % modulus
        constraints.append((action.T - sign * np.eye(2, dtype=int)) % modulus)
    constraint = np.row_stack(constraints)
    return 2 - mod_rank(constraint, modulus)


def gl2():
    matrices = []
    for entries in itertools.product(range(MOD), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        if mod_rank(matrix, MOD) == 2:
            matrices.append(matrix)
    return tuple(matrices)


def edge_chain_audit(histories):
    # Each top is a three-edge star.  For cut k=(-a,-b,a+b), the unique star
    # chain with that boundary is -k.  The nine-edge union closes iff sum k=0.
    def cut_vector(label):
        first, second = label
        return np.asarray((-first, -second, first + second), dtype=int) % MOD

    edge_chains = []
    boundary_residual = 0
    for history in histories:
        cuts = [cut_vector(label) for label in history]
        star_chains = [(-cut) % MOD for cut in cuts]
        edge_chain = np.concatenate(star_chains) % MOD
        # At each minimum, incidence is the sum of star cut boundaries; at each
        # top it vanishes because every cut has component sum zero.
        minimum_boundary = sum(cuts, np.zeros(3, dtype=int)) % MOD
        top_boundary = np.asarray(
            [int(np.sum(chain) % MOD) for chain in star_chains], dtype=int
        )
        boundary_residual = max(
            boundary_residual,
            int(np.max(minimum_boundary)),
            int(np.max(top_boundary)),
        )
        edge_chains.append(tuple(edge_chain.tolist()))
    return len(set(edge_chains)), boundary_residual


def main():
    labels, states, comparison, parity = hesse_frame()
    histories = closed_histories(labels)
    history_index = {history: index for index, history in enumerate(histories)}
    top_permutations = tuple(itertools.permutations(range(3)))
    top_actions = {
        permutation: top_action(histories, permutation)
        for permutation in top_permutations
    }

    fold, quotient_labels = quotient_fold(histories, labels)
    quotient = comparison @ fold
    effect = quotient.conj().T @ quotient
    fold_coisometry = float(np.max(np.abs(fold @ fold.conj().T - np.eye(9))))
    quotient_coisometry = float(np.max(np.abs(
        quotient @ quotient.conj().T - np.eye(3)
    )))

    # The quotient label is cyclically invariant and reverses under every odd
    # permutation.  Hesse parity supplies the output intertwiner.
    quotient_label_residual = 0
    covariance_rows = []
    effect_invariance_residual = 0.0
    for permutation, action in top_actions.items():
        sign = permutation_parity(permutation)
        for history, quotient_label in zip(histories, quotient_labels):
            transformed = subtract(
                permute_history(history, permutation)[0],
                permute_history(history, permutation)[1],
            )
            expected = quotient_label if sign == 1 else negate(quotient_label)
            if transformed != expected:
                quotient_label_residual = 1
        output_action = np.eye(3, dtype=complex) if sign == 1 else -parity
        covariance_residual = float(np.max(np.abs(
            quotient @ action - output_action @ quotient
        )))
        invariant_residual = float(np.max(np.abs(
            action.conj().T @ effect @ action - effect
        )))
        effect_invariance_residual = max(
            effect_invariance_residual, invariant_residual
        )
        covariance_rows.append({
            "permutation": permutation,
            "parity": "even" if sign == 1 else "odd",
            "output": "identity" if sign == 1 else "minus qutrit parity",
            "intertwining_residual": covariance_residual,
            "effect_invariance_residual": invariant_residual,
        })

    # Audit the rejected marked alternative Q_Hesse tensor Q_Hesse.  It is a
    # valid coisometry, but its row space remembers the selected two top slots.
    marked = marked_product_read(histories, labels, comparison)
    marked_effect = marked.conj().T @ marked
    marked_coisometry = float(np.max(np.abs(
        marked @ marked.conj().T - np.eye(9)
    )))
    marked_rows = []
    marked_max_defect = 0.0
    for permutation, action in top_actions.items():
        best_output = marked @ action @ marked.conj().T
        intertwining = float(np.max(np.abs(
            marked @ action - best_output @ marked
        )))
        effect_defect = float(np.max(np.abs(
            action.conj().T @ marked_effect @ action - marked_effect
        )))
        unitarity_defect = float(np.max(np.abs(
            best_output.conj().T @ best_output - np.eye(9)
        )))
        marked_max_defect = max(marked_max_defect, intertwining, effect_defect)
        marked_rows.append({
            "permutation": permutation,
            "intertwining_residual": intertwining,
            "effect_invariance_residual": effect_defect,
            "best_output_unitarity_defect": unitarity_defect,
        })

    # The kernel is exactly the nine diagonal common-mode histories (t,t,t).
    zero = (0, 0)
    quotient_kernel = tuple(
        history for history, label in zip(histories, quotient_labels)
        if label == zero
    )
    diagonal_kernel = tuple((label, label, label) for label in labels)
    fiber_sizes = {
        label: sum(quotient_label == label for quotient_label in quotient_labels)
        for label in labels
    }

    # Diagonal common-mode translations leave the quotient fold unchanged.
    diagonal_translation_residual = 0.0
    for translation in labels:
        mapping = []
        for history in histories:
            translated = tuple(add(entry, translation) for entry in history)
            mapping.append(history_index[translated])
        translation_operator = permutation_matrix(mapping)
        diagonal_translation_residual = max(
            diagonal_translation_residual,
            float(np.max(np.abs(fold @ translation_operator - fold))),
        )

    # A change of basis in K changes the displayed quotient label, not the
    # physical edge-supported read, when the Hesse frame is transported back.
    label_index = {label: index for index, label in enumerate(labels)}
    chart_residual = 0.0
    for change in gl2():
        label_change = permutation_matrix([
            label_index[tuple((change @ np.asarray(label, dtype=int) % MOD).tolist())]
            for label in labels
        ])
        changed_fold = label_change @ fold
        changed_comparison = comparison @ label_change.conj().T
        chart_residual = max(
            chart_residual,
            float(np.max(np.abs(
                changed_comparison @ changed_fold - quotient
            ))),
        )

    # On normalized coherent quotient fibers, the full Hesse effect and its
    # gauge-invariant triangular phase are recovered exactly.
    fiber_isometry = fold.conj().T
    pulled_effect = fiber_isometry.conj().T @ effect @ fiber_isometry
    hesse_effect = comparison.conj().T @ comparison
    pulled_effect_residual = float(np.max(np.abs(pulled_effect - hesse_effect)))
    chosen = ((0, 0), (1, 0), (0, 1))
    chosen_indices = [label_index[label] for label in chosen]
    bargmann = (
        pulled_effect[chosen_indices[0], chosen_indices[1]]
        * pulled_effect[chosen_indices[1], chosen_indices[2]]
        * pulled_effect[chosen_indices[2], chosen_indices[0]]
    )

    edge_record_count, edge_boundary_residual = edge_chain_audit(histories)
    field_table = [
        {
            "prime": prime,
            "dimension_Hom(top_zero_sum, sign)": hom_standard_to_sign_dimension(prime),
        }
        for prime in (2, 3, 5, 7)
    ]

    checks = {
        "all_81_closed_histories_are_distinct_edge_cycles": (
            edge_record_count == 81 and edge_boundary_residual == 0
        ),
        "marked_product_Hesse_is_coisometry_but_not_S3_covariant": (
            marked_coisometry < TOL and marked_max_defect > 1.0e-3
        ),
        "alternating_fold_is_coisometry": fold_coisometry < TOL,
        "alternating_Hesse_quotient_is_coisometry": quotient_coisometry < TOL,
        "quotient_label_transforms_only_by_top_parity": quotient_label_residual == 0,
        "all_S3_top_actions_have_exact_boundary_intertwiners": all(
            row["intertwining_residual"] < TOL for row in covariance_rows
        ),
        "unlabeled_Hesse_effect_is_S3_invariant": effect_invariance_residual < TOL,
        "kernel_is_exactly_diagonal_common_mode": (
            set(quotient_kernel) == set(diagonal_kernel)
            and all(size == 9 for size in fiber_sizes.values())
        ),
        "diagonal_common_mode_is_coherently_quotiented": (
            diagonal_translation_residual < TOL
        ),
        "all_48_decoration_charts_give_same_physical_read": chart_residual < TOL,
        "Hesse_effect_and_pi_over_3_phase_survive_on_fibers": (
            pulled_effect_residual < TOL
            and abs(float(np.angle(bargmann)) - np.pi / 3.0) < TOL
        ),
        "sign_quotient_is_characteristic_three_specific_in_prime_scan": (
            [row["dimension_Hom(top_zero_sum, sign)"] for row in field_table]
            == [0, 1, 0, 0]
        ),
    }

    result = {
        "experiment": (
            "S3-natural descent of a terminal Hesse comparison through the "
            "triple-cover Cech quotient"
        ),
        "closed_ledger": {
            "definition": "(k0,k1,k2) in (F3^2)^3 with k0+k1+k2=0",
            "history_count": len(histories),
            "edge_cycle_count": edge_record_count,
            "edge_boundary_residual": edge_boundary_residual,
        },
        "rejected_marked_product_read": {
            "definition": "Q_Hesse(k0) tensor Q_Hesse(k1), selecting top 2 as dependent",
            "coisometry_residual": marked_coisometry,
            "maximum_S3_covariance_defect": marked_max_defect,
            "symmetry_rows": marked_rows,
        },
        "alternating_quotient": {
            "definition": "d(k0,k1,k2)=k0-k1; cyclic differences coincide in F3",
            "kernel": "diagonal common mode {(t,t,t): t in F3^2}",
            "kernel_size": len(quotient_kernel),
            "fiber_sizes": {
                f"{label[0]},{label[1]}": size
                for label, size in fiber_sizes.items()
            },
            "fold_coisometry_residual": fold_coisometry,
            "diagonal_translation_residual": diagonal_translation_residual,
            "decoration_chart_count": len(gl2()),
            "maximum_chart_transport_residual": chart_residual,
        },
        "Hesse_descent": {
            "quotient_coisometry_residual": quotient_coisometry,
            "maximum_effect_invariance_residual": effect_invariance_residual,
            "symmetry_rows": covariance_rows,
            "fiber_pulled_effect_residual": pulled_effect_residual,
            "Bargmann_phase": float(np.angle(bargmann)),
            "Bargmann_magnitude": float(abs(bargmann)),
        },
        "coefficient_field_audit": field_table,
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "exact S3 module map plus finite coisometry/intertwiner identities"
            ),
            "observable": (
                "S3 invariance of the pulled-back effect and exact output covariance"
            ),
            "smuggled_assumption": (
                "the Hesse fiducial remains additional boundary structure; only its "
                "domain and symmetry transport are derived"
            ),
            "algorithm_artifact": (
                "all 81 histories, six top permutations, 48 decoration charts, and "
                "four prime fields are exhausted"
            ),
            "effect_size": "exact coisometry and full pi/3 aggregate-fiber phase",
            "simplest_alternative": (
                "modular S3 representation theory explains the descent"
            ),
            "falsifier": (
                "a nonzero S3 intertwining residual or failure of the diagonal-kernel fold"
            ),
        },
        "decision": {
            "terminal_Hesse_read_descends_without_preferred_top_pair_or_tree": all(
                checks.values()
            ),
            "descent_uses_characteristic_three_alternating_quotient": all(
                checks.values()
            ),
            "Hesse_fiducial_derived_from_CST": False,
            "contradicts_prior_sharp_parent_pullback_obstruction": False,
            "next_gate": (
                "test the alternating quotient on four or more automorphic tops; "
                "determine whether characteristic/top-count matching generalizes or "
                "whether the S3 success is exceptional"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        if isinstance(value, tuple):
            return list(value)
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_hesse_cech_descent_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("Hesse Cech descent gate failed")


if __name__ == "__main__":
    main()
