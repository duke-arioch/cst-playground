"""Append-only decorated growth with a terminal Hesse comparison quotient.

Each event appends an immutable record g in G=Z3^2.  No Hesse instrument acts
during growth.  At a boundary, the durable log is folded by the abelian group
law and only then passed through the certified Hesse coisometry.

For n records define

    A_n |g1,...,gn> = |sum_i gi> / sqrt(|G|^(n-1)).

A_n is a coisometry and permutation invariant.  Q_n=R_Hesse A_n is therefore
a normalized CP comparison quotient.  The finite test covers n=1,2,3 and exact
append/translation naturality between adjacent n.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402


MOD = 3
GROUP_SIZE = 9
TOL = 1.0e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def json_default(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"cannot serialize {type(value).__name__}")


def add(*labels):
    return tuple(sum(label[index] for label in labels) % MOD for index in range(2))


def record_tuples(labels, count):
    return tuple(itertools.product(labels, repeat=count))


def raw_fold(labels, count):
    tuples = record_tuples(labels, count)
    label_index = {label: index for index, label in enumerate(labels)}
    fold = np.zeros((GROUP_SIZE, GROUP_SIZE ** count), dtype=complex)
    for column, entries in enumerate(tuples):
        fold[label_index[add(*entries)], column] = 1.0
    return tuples, fold


def normalized_fold(labels, count):
    tuples, fold = raw_fold(labels, count)
    return tuples, fold / math.sqrt(GROUP_SIZE ** (count - 1))


def fiber_embedding(labels, count):
    tuples = record_tuples(labels, count)
    label_index = {label: index for index, label in enumerate(labels)}
    multiplicity = GROUP_SIZE ** (count - 1)
    embedding = np.zeros((GROUP_SIZE ** count, GROUP_SIZE), dtype=complex)
    for row, entries in enumerate(tuples):
        embedding[row, label_index[add(*entries)]] = 1.0 / math.sqrt(multiplicity)
    return embedding


def permutation_mapping(tuples, permutation):
    index = {entries: position for position, entries in enumerate(tuples)}
    return np.asarray([
        index[tuple(entries[position] for position in permutation)]
        for entries in tuples
    ], dtype=int)


def translation_matrix(labels, translation):
    index = {label: position for position, label in enumerate(labels)}
    mapping = [index[add(label, translation)] for label in labels]
    return hesse.permutation_matrix(mapping)


def append_embedding(labels, count, appended):
    old_tuples = record_tuples(labels, count)
    new_tuples = record_tuples(labels, count + 1)
    new_index = {entries: position for position, entries in enumerate(new_tuples)}
    embedding = np.zeros((len(new_tuples), len(old_tuples)), dtype=complex)
    for column, entries in enumerate(old_tuples):
        embedding[new_index[entries + (appended,)], column] = 1.0
    return embedding


def magnetic_translation_data(labels, comparison, shift, clock, translation):
    index = {label: position for position, label in enumerate(labels)}
    mapping = [index[add(label, translation)] for label in labels]
    history_translation = hesse.permutation_matrix(mapping)
    output_translation = (
        np.linalg.matrix_power(shift, translation[0])
        @ np.linalg.matrix_power(clock, translation[1])
    )
    shifted = comparison @ history_translation
    transported = output_translation @ comparison
    phases = np.asarray([
        np.vdot(transported[:, column], shifted[:, column])
        / np.vdot(transported[:, column], transported[:, column])
        for column in range(GROUP_SIZE)
    ])
    phase_section = np.diag(phases)
    residual = max_abs(shifted - transported @ phase_section)
    return history_translation, output_translation, phase_section, residual


def main():
    labels, states, shift, clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    base_effect = comparison.conj().T @ comparison
    base_coisometry = max_abs(comparison @ comparison.conj().T - np.eye(3))

    rows = []
    folds = {}
    raw_folds = {}
    tuples_by_n = {}
    for count in (1, 2, 3):
        tuples, fold = normalized_fold(labels, count)
        _raw_tuples, raw = raw_fold(labels, count)
        fiber = fiber_embedding(labels, count)
        quotient = comparison @ fold
        folds[count] = fold
        raw_folds[count] = raw
        tuples_by_n[count] = tuples

        permutation_residual = 0.0
        for permutation in itertools.permutations(range(count)):
            mapping = permutation_mapping(tuples, permutation)
            permutation_residual = max(
                permutation_residual,
                max_abs(fold[:, mapping] - fold),
            )

        fiber_effect = (
            fiber.conj().T @ quotient.conj().T @ quotient @ fiber
        )
        # Three fixed microhistories with noncollinear aggregate labels.
        selected_labels = ((0, 0), (1, 0), (0, 1))
        selected_fiber_indices = [
            {label: index for index, label in enumerate(labels)}[label]
            for label in selected_labels
        ]
        tuple_index = {entries: index for index, entries in enumerate(tuples)}
        selected_indices = [
            tuple_index[(label,) + ((0, 0),) * (count - 1)]
            for label in selected_labels
        ]
        micro_bargmann = np.prod([
            np.vdot(
                quotient[:, selected_indices[left]],
                quotient[:, selected_indices[right]],
            )
            for left, right in ((0, 1), (1, 2), (2, 0))
        ])
        fiber_bargmann = np.prod([
            fiber_effect[selected_fiber_indices[left], selected_fiber_indices[right]]
            for left, right in ((0, 1), (1, 2), (2, 0))
        ])
        expected_micro_magnitude = (
            abs(base_effect[0, 3] * base_effect[3, 1] * base_effect[1, 0])
            / GROUP_SIZE ** (3 * (count - 1))
        )

        rows.append({
            "record_count": count,
            "log_dimension": GROUP_SIZE ** count,
            "fiber_multiplicity": GROUP_SIZE ** (count - 1),
            "fold_coisometry_residual": max_abs(fold @ fold.conj().T - np.eye(9)),
            "fiber_isometry_residual": max_abs(fiber.conj().T @ fiber - np.eye(9)),
            "fold_fiber_inverse_residual": max_abs(fold @ fiber - np.eye(9)),
            "permutation_invariance_residual": permutation_residual,
            "Hesse_quotient_coisometry_residual": max_abs(
                quotient @ quotient.conj().T - np.eye(3)
            ),
            "fiber_Hesse_effect_residual": max_abs(fiber_effect - base_effect),
            "microhistory_Bargmann_phase": float(np.angle(micro_bargmann)),
            "microhistory_Bargmann_magnitude": float(abs(micro_bargmann)),
            "expected_microhistory_Bargmann_magnitude": float(expected_micro_magnitude),
            "fiber_Bargmann_phase": float(np.angle(fiber_bargmann)),
            "fiber_Bargmann_magnitude": float(abs(fiber_bargmann)),
        })

    # Exact naturality of appending a definite immutable record.  The raw fold
    # commutes exactly; normalized coisometries differ by the known factor 1/3.
    extension_rows = []
    maximum_translation_section_residual = 0.0
    for count in (1, 2):
        for appended in labels:
            embedding = append_embedding(labels, count, appended)
            translation = translation_matrix(labels, appended)
            raw_residual = max_abs(
                raw_folds[count + 1] @ embedding
                - translation @ raw_folds[count]
            )
            normalized_residual = max_abs(
                folds[count + 1] @ embedding
                - translation @ folds[count] / 3.0
            )
            (_history_translation, _output_translation,
             _phase_section, section_residual) = magnetic_translation_data(
                labels, comparison, shift, clock, appended
            )
            maximum_translation_section_residual = max(
                maximum_translation_section_residual, section_residual
            )
            extension_rows.append({
                "from_record_count": count,
                "appended_record": appended,
                "raw_fold_translation_residual": raw_residual,
                "normalized_projective_residual": normalized_residual,
                "Hesse_translation_section_residual": section_residual,
            })

    # Coherent incomparable appends commute after the canonical factor swap.
    rng = np.random.default_rng(271828)
    amplitude_a = rng.normal(size=9) + 1j * rng.normal(size=9)
    amplitude_b = rng.normal(size=9) + 1j * rng.normal(size=9)
    amplitude_a /= np.linalg.norm(amplitude_a)
    amplitude_b /= np.linalg.norm(amplitude_b)
    path_ab = np.kron(amplitude_a, amplitude_b)
    path_ba = np.kron(amplitude_b, amplitude_a)
    swap_mapping = permutation_mapping(tuples_by_n[2], (1, 0))
    coherent_append_swap_residual = max_abs(path_ab - path_ba[swap_mapping])
    folded_order_residual = max_abs(
        folds[2] @ path_ab - folds[2] @ path_ba
    )

    checks = {
        "base_Hesse_map_is_coisometry": base_coisometry < TOL,
        "all_append_folds_are_coisometries": max(
            row["fold_coisometry_residual"] for row in rows
        ) < TOL,
        "all_record_orders_are_identified": max(
            row["permutation_invariance_residual"] for row in rows
        ) < TOL,
        "definite_append_is_translation_natural": max(
            max(row["raw_fold_translation_residual"],
                row["normalized_projective_residual"])
            for row in extension_rows
        ) < TOL,
        "Hesse_translation_transport_is_exact": maximum_translation_section_residual < TOL,
        "coherent_incomparable_appends_swap_exactly": coherent_append_swap_residual < TOL,
        "folded_boundary_is_order_independent": folded_order_residual < TOL,
        "Hesse_phase_survives_on_every_aggregate_fiber": max(
            abs(row["fiber_Bargmann_phase"] - math.pi / 3.0) for row in rows
        ) < TOL,
        "aggregate_fiber_effect_is_exactly_Hesse": max(
            row["fiber_Hesse_effect_residual"] for row in rows
        ) < TOL,
    }

    result = {
        "experiment": "append-only Z3^2 log with terminal Hesse boundary quotient",
        "definition": {
            "growth_record": "immutable g in Z3^2 appended to an event-indexed tensor factor",
            "growth_backreaction": "none from the Hesse observable",
            "boundary_fold": "permutation-invariant group sum of durable records",
            "boundary_read": "certified Hesse coisometry applied once after the fold",
        },
        "stage_rows": rows,
        "extension_rows": extension_rows,
        "controls": {
            "base_Hesse_coisometry_residual": base_coisometry,
            "coherent_append_swap_residual": coherent_append_swap_residual,
            "folded_order_residual": folded_order_residual,
            "maximum_Hesse_translation_section_residual": maximum_translation_section_residual,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "finite group-fold and tight-frame identities through three records",
            "observable": (
                "the Hesse phase is read only on the permutation-invariant aggregate "
                "fiber at a boundary"
            ),
            "smuggled_assumption": (
                "FLAG: different event records are assumed to share a canonical Z3^2 "
                "chart and to combine by group addition; arbitrary-causet homology "
                "pushforwards have not been derived"
            ),
            "algorithm_artifact": "all record permutations through n=3 are exhausted",
            "effect_size": (
                "individual microhistory matrix elements dilute with fiber size, "
                "while the coherent aggregate fiber retains the full Hesse effect"
            ),
            "simplest_alternative": (
                "this is a consistent boundary coarse graining, not a derived growth force"
            ),
            "falsifier": (
                "failure to construct functorial homology pushforwards between real "
                "causet cores would block extension beyond the shared-chart toy"
            ),
        },
        "decision": {
            "append_like_growth_and_terminal_Hesse_read_are_compatible": all(checks.values()),
            "Hesse_growth_backreaction_restored": False,
            "relative_core_rates_selected": False,
            "next_gate": (
                "replace the assumed common Z3^2 chart by explicit incidence/homology "
                "pushforwards on the smallest changing-core causet diamond"
            ),
        },
    }
    output = HERE / "append_only_hesse_boundary_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=json_default) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, default=json_default))
    if not all(checks.values()):
        raise AssertionError("append-only Hesse boundary gate failed")


if __name__ == "__main__":
    main()
