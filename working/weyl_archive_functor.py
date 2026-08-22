"""Functorial M9 archive compression for the retained qutrit instrument."""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
LABELS = tuple(itertools.product(range(MOD), repeat=2))
TOL = 1e-8


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


retained = load_module("weyl_retained", "retained_information_rg.py")
closure = retained.closure


def max_abs(value):
    return float(np.max(np.abs(value)))


def add(first, second):
    return tuple((first[index] + second[index]) % MOD for index in range(2))


def weyl_operators():
    omega = np.exp(2j * np.pi / 3.0)
    shift = np.zeros((3, 3), dtype=complex)
    for column in range(3):
        shift[(column + 1) % 3, column] = 1.0
    clock = np.diag((1.0, omega, omega**2))
    return tuple(
        np.linalg.matrix_power(shift, first)
        @ np.linalg.matrix_power(clock, second)
        for first, second in LABELS
    )


WEYL = weyl_operators()


def multiplication_phase(left_label, right_label):
    """Phase in W_left W_right = phase W_(left+right)."""
    product = WEYL[LABELS.index(left_label)] @ WEYL[LABELS.index(right_label)]
    target = WEYL[LABELS.index(add(left_label, right_label))]
    return np.trace(target.conj().T @ product) / 3.0


def channel_weyl_analysis(kraus):
    stacked = np.column_stack([
        item.reshape(-1, order="F") for item in kraus
    ])
    choi = stacked @ stacked.conj().T
    bell = np.column_stack([
        item.reshape(-1, order="F") / np.sqrt(3.0) for item in WEYL
    ])
    coordinates = bell.conj().T @ choi @ bell / 3.0
    probabilities = np.diag(coordinates).real
    reconstructed = tuple(
        np.sqrt(max(probability, 0.0)) * operator
        for probability, operator in zip(probabilities, WEYL)
        if probability > 1e-14
    )
    return {
        "probabilities": probabilities,
        "off_diagonal_residual": max_abs(
            coordinates - np.diag(np.diag(coordinates))
        ),
        "minimum_probability": float(np.min(probabilities)),
        "normalization_residual": abs(float(np.sum(probabilities)) - 1.0),
        "channel_reconstruction_residual": max_abs(
            retained.superoperator(kraus)
            - retained.superoperator(reconstructed)
        ),
    }


def clean_probabilities(probabilities):
    result = np.maximum(np.asarray(probabilities, dtype=float), 0.0)
    return result / np.sum(result)


def convolution(first, second):
    output = np.zeros(9)
    for first_label, first_probability in zip(LABELS, first):
        for second_label, second_probability in zip(LABELS, second):
            output[LABELS.index(add(first_label, second_label))] += (
                first_probability * second_probability
            )
    return output


def archive_coisometry(first, second):
    """C_{p,q}: C9 tensor C9 -> C9 on the occupied Weyl-history span."""
    combined = convolution(first, second)
    operator = np.zeros((9, 81), dtype=complex)
    for first_index, first_label in enumerate(LABELS):
        for second_index, second_label in enumerate(LABELS):
            target_label = add(first_label, second_label)
            target = LABELS.index(target_label)
            if combined[target] <= 1e-15:
                continue
            phase = multiplication_phase(second_label, first_label)
            operator[target, 9 * first_index + second_index] = (
                np.sqrt(first[first_index] * second[second_index])
                * phase.conjugate() / np.sqrt(combined[target])
            )
    return combined, operator


def random_weyl_kraus(probabilities):
    return tuple(
        np.sqrt(probability) * operator
        for probability, operator in zip(probabilities, WEYL)
        if probability > 1e-15
    )


def compression_residual(first, second):
    combined, compressor = archive_coisometry(first, second)
    paths = []
    for first_probability, first_operator in zip(first, WEYL):
        for second_probability, second_operator in zip(second, WEYL):
            paths.append(
                np.sqrt(first_probability * second_probability)
                * second_operator @ first_operator
            )
    compressed = []
    for target in range(9):
        compressed.append(sum(
            compressor[target, path] * paths[path]
            for path in range(81)
        ))
    target = tuple(np.sqrt(probability) * operator
                   for probability, operator in zip(combined, WEYL))
    kraus_residual = max(
        max_abs(left - right) for left, right in zip(compressed, target)
    )
    active = combined > 1e-14
    coisometry_residual = max_abs(
        (compressor @ compressor.conj().T)[np.ix_(active, active)]
        - np.eye(int(np.sum(active)))
    )
    direct_channel = retained.superoperator(tuple(paths))
    compressed_channel = retained.superoperator(target)
    return combined, compressor, {
        "compressed_Kraus_residual": kraus_residual,
        "active_coisometry_residual": coisometry_residual,
        "direct_channel_residual": max_abs(
            direct_channel - compressed_channel
        ),
    }


def cocycle_residual():
    worst = 0.0
    for first in LABELS:
        for second in LABELS:
            for third in LABELS:
                left = (multiplication_phase(second, first)
                        * multiplication_phase(third, add(first, second)))
                right = (multiplication_phase(third, second)
                         * multiplication_phase(add(second, third), first))
                worst = max(worst, abs(left - right))
    return worst


def tree_compressor(tree, leaf_probabilities):
    if isinstance(tree, int):
        return leaf_probabilities[tree], np.eye(9, dtype=complex)
    left_probability, left_map = tree_compressor(tree[0], leaf_probabilities)
    right_probability, right_map = tree_compressor(tree[1], leaf_probabilities)
    probability, binary = archive_coisometry(
        left_probability, right_probability
    )
    return probability, binary @ np.kron(left_map, right_map)


def bracketing_audit(probabilities):
    triple_trees = (((0, 1), 2), (0, (1, 2)))
    triple = [tree_compressor(tree, probabilities[:3])
              for tree in triple_trees]
    triple_probability = max_abs(triple[0][0] - triple[1][0])
    triple_map = max_abs(triple[0][1] - triple[1][1])

    four_trees = (
        (((0, 1), 2), 3),
        ((0, (1, 2)), 3),
        ((0, 1), (2, 3)),
        (0, ((1, 2), 3)),
        (0, (1, (2, 3))),
    )
    four = [tree_compressor(tree, probabilities) for tree in four_trees]
    four_probability = max(
        max_abs(row[0] - four[0][0]) for row in four[1:]
    )
    four_map = max(
        max_abs(row[1] - four[0][1]) for row in four[1:]
    )
    return {
        "triple_probability_associator": triple_probability,
        "triple_compressor_associator": triple_map,
        "four_leaf_probability_pentagon": four_probability,
        "four_leaf_compressor_pentagon": four_map,
    }


def archive_symmetry_data(probability):
    _permutations, _duals, unitaries = closure.rg.group_data()
    rows = []
    worst_weyl = 0.0
    worst_addition = 0.0
    worst_probability = 0.0
    worst_naturality = 0.0
    combined, compressor = archive_coisometry(probability, probability)
    for unitary in unitaries:
        permutation = []
        phases = []
        for operator in WEYL:
            transformed = unitary @ operator @ unitary.conj().T
            overlaps = np.asarray([
                np.trace(target.conj().T @ transformed) / 3.0
                for target in WEYL
            ])
            target = int(np.argmax(np.abs(overlaps)))
            permutation.append(target)
            phases.append(overlaps[target])
            worst_weyl = max(
                worst_weyl,
                max_abs(transformed - overlaps[target] * WEYL[target]),
            )
        archive_action = np.zeros((9, 9), dtype=complex)
        for source, target in enumerate(permutation):
            archive_action[target, source] = np.conjugate(phases[source])
            worst_probability = max(
                worst_probability,
                abs(probability[source] - probability[target]),
            )
        for first_index, first_label in enumerate(LABELS):
            for second_index, second_label in enumerate(LABELS):
                target_sum = permutation[LABELS.index(add(
                    first_label, second_label
                ))]
                permuted_sum = LABELS.index(add(
                    LABELS[permutation[first_index]],
                    LABELS[permutation[second_index]],
                ))
                worst_addition = max(
                    worst_addition, float(target_sum != permuted_sum)
                )
        naturality = (
            archive_action @ compressor
            - compressor @ np.kron(archive_action, archive_action)
        )
        worst_naturality = max(worst_naturality, max_abs(naturality))
        inverse_two = [
            LABELS.index(tuple((2 * value) % MOD for value in label))
            for label in LABELS
        ]
        rows.append({
            "permutation": permutation,
            "phases": [[float(value.real), float(value.imag)]
                       for value in phases],
            "is_inverse_two_label_rescaling": permutation == inverse_two,
            "compressor_naturality_residual": max_abs(naturality),
        })
    return rows, {
        "Weyl_conjugation_residual": worst_weyl,
        "label_addition_covariance_residual": worst_addition,
        "probability_invariance_residual": worst_probability,
        "compressor_naturality_residual": worst_naturality,
    }


def spectator_intertwiner_residual(compressor):
    rng = np.random.default_rng(12345)
    spectator = (rng.normal(size=(3, 3))
                 + 1j * rng.normal(size=(3, 3)))
    return max_abs(
        np.kron(compressor, spectator)
        - np.kron(np.eye(9), spectator)
        @ np.kron(compressor, np.eye(3))
    )


def outcome_resolved_weyl_audit(point):
    """Test whether each canonical coarse-growth outcome is Weyl diagonal."""
    fine = retained.kraus_from_point(point)
    groups = [[] for _ in LABELS]
    for first_label, first_kraus in zip(LABELS, fine):
        for second_label, second_kraus in zip(LABELS, fine):
            raw = add(first_label, second_label)
            coarse = tuple((2 * value) % MOD for value in raw)
            groups[LABELS.index(coarse)].append(second_kraus @ first_kraus)
    bell = np.column_stack([
        operator.reshape(-1, order="F") / np.sqrt(3.0)
        for operator in WEYL
    ])
    rows = []
    worst_off_diagonal = 0.0
    maximum_rank = 0
    for label, kraus in zip(LABELS, groups):
        stacked = np.column_stack([
            item.reshape(-1, order="F") for item in kraus
        ])
        choi = stacked @ stacked.conj().T
        coordinates = bell.conj().T @ choi @ bell / 3.0
        off_diagonal = max_abs(
            coordinates - np.diag(np.diag(coordinates))
        )
        rank = int(np.linalg.matrix_rank(choi, tol=1e-10))
        worst_off_diagonal = max(worst_off_diagonal, off_diagonal)
        maximum_rank = max(maximum_rank, rank)
        rows.append({
            "coarse_outcome": label,
            "Choi_rank": rank,
            "Weyl_off_diagonal_residual": off_diagonal,
        })
    return {
        "rows": rows,
        "maximum_outcome_conditioned_Choi_rank": maximum_rank,
        "worst_outcome_conditioned_Weyl_off_diagonal_residual": (
            worst_off_diagonal
        ),
        "fixed_M9_capacity_pass": maximum_rank <= 9,
        "outcome_conditioned_random_Weyl_pass": worst_off_diagonal < TOL,
    }


def main():
    parameter_rows = []
    for scale in (0.1, 0.4, 0.7, 1.3, 3.0):
        for lam in (0.0, 0.2, 0.6, 0.9, 1.0):
            point = retained.point_from_scale_lambda(scale, lam)
            kraus = retained.compress_kraus(retained.kraus_from_point(point))
            audit = channel_weyl_analysis(kraus)
            parameter_rows.append({
                "scale": scale,
                "lambda": lam,
                **{key: value.tolist() if isinstance(value, np.ndarray)
                   else value for key, value in audit.items()},
            })

    fixed_rows = []
    for name, point in (
        ("uniform", (2/9, 1/9, 4/9, 2/9)),
        ("flat scalar", (2/3, 1/3, 0.0, 0.0)),
        ("flat sharp", (0.0, 1.0, 0.0, 0.0)),
        ("uniform-curvature sharp", (0.0, 1/3, 0.0, 2/3)),
    ):
        audit = channel_weyl_analysis(
            retained.compress_kraus(retained.kraus_from_point(point))
        )
        fixed_rows.append({
            "name": name,
            **{key: value.tolist() if isinstance(value, np.ndarray)
               else value for key, value in audit.items()},
        })

    rng = np.random.default_rng(260700096)
    tetrahedron_audits = []
    for point in rng.dirichlet(np.ones(4), size=512):
        tetrahedron_audits.append(channel_weyl_analysis(
            retained.compress_kraus(retained.kraus_from_point(point))
        ))
    tetrahedron_off_diagonal = max(
        row["off_diagonal_residual"] for row in tetrahedron_audits
    )
    tetrahedron_reconstruction = max(
        row["channel_reconstruction_residual"] for row in tetrahedron_audits
    )
    tetrahedron_minimum_probability = min(
        row["minimum_probability"] for row in tetrahedron_audits
    )

    worst_off_diagonal = max(
        row["off_diagonal_residual"]
        for row in parameter_rows + fixed_rows
    )
    worst_reconstruction = max(
        row["channel_reconstruction_residual"]
        for row in parameter_rows + fixed_rows
    )
    minimum_probability = min(
        row["minimum_probability"]
        for row in parameter_rows + fixed_rows
    )
    interior_rows = [row for row in parameter_rows if row["lambda"] < 1.0]
    interior_off_diagonal = max(
        row["off_diagonal_residual"] for row in interior_rows
    )
    interior_reconstruction = max(
        row["channel_reconstruction_residual"] for row in interior_rows
    )

    def probability(scale, lam):
        point = retained.point_from_scale_lambda(scale, lam)
        audit = channel_weyl_analysis(
            retained.compress_kraus(retained.kraus_from_point(point))
        )
        return clean_probabilities(audit["probabilities"])

    probabilities = (
        probability(0.23, 0.31),
        probability(0.57, 0.52),
        probability(1.11, 0.73),
        probability(2.03, 0.44),
    )
    _combined, compressor, compression = compression_residual(
        probabilities[0], probabilities[1]
    )
    cocycle = cocycle_residual()
    bracketings = bracketing_audit(probabilities)
    symmetry_rows, symmetry = archive_symmetry_data(probabilities[1])
    inverse_two_rows = [row for row in symmetry_rows
                        if row["is_inverse_two_label_rescaling"]]
    inverse_two_naturality = max(
        row["compressor_naturality_residual"]
        for row in inverse_two_rows
    ) if inverse_two_rows else np.inf
    spectator = spectator_intertwiner_residual(compressor)
    outcome_resolved = outcome_resolved_weyl_audit(
        retained.point_from_scale_lambda(0.57, 0.52)
    )

    maximum_functor_defect = max(
        max(compression.values()),
        cocycle,
        max(bracketings.values()),
        max(symmetry.values()),
        inverse_two_naturality,
        spectator,
    )
    result = {
        "experiment": "fixed Weyl M9 archive gate",
        "weyl_labels": LABELS,
        "worst_Weyl_Choi_off_diagonal_residual": worst_off_diagonal,
        "worst_random_Weyl_channel_reconstruction_residual": (
            worst_reconstruction
        ),
        "minimum_Weyl_probability": minimum_probability,
        "interior_Weyl_off_diagonal_residual": interior_off_diagonal,
        "interior_channel_reconstruction_residual": interior_reconstruction,
        "random_tetrahedron_control": {
            "points": len(tetrahedron_audits),
            "Weyl_off_diagonal_residual": tetrahedron_off_diagonal,
            "channel_reconstruction_residual": tetrahedron_reconstruction,
            "minimum_Weyl_probability": tetrahedron_minimum_probability,
        },
        "parameter_rows": parameter_rows,
        "fixed_rows": fixed_rows,
        "binary_archive_compression": compression,
        "Weyl_cocycle_residual": cocycle,
        "bracketing_coherence": bracketings,
        "archive_S3_symmetry": symmetry,
        "archive_S3_actions": symmetry_rows,
        "inverse_two_label_rescaling": {
            "representatives_found": len(inverse_two_rows),
            "compressor_naturality_residual": inverse_two_naturality,
        },
        "Bell_spectator_intertwiner_residual": spectator,
        "outcome_resolved_instrument_control": outcome_resolved,
        "maximum_functor_defect": maximum_functor_defect,
        "weyl_gate_pass": (
            worst_off_diagonal < TOL
            and worst_reconstruction < TOL
            and minimum_probability > -TOL
            and tetrahedron_off_diagonal < TOL
            and tetrahedron_reconstruction < TOL
            and tetrahedron_minimum_probability > -TOL
        ),
        "functor_gate_pass": maximum_functor_defect < TOL,
        "interpretation": (
            "The retained channel selects a fixed random-Weyl M9 archive. "
            "Its binary compression is twisted group addition with the Weyl "
            "2-cocycle, and is associative, S3-natural and Bell-local."
        ),
    }
    output = HERE / "weyl_archive_functor.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== fixed Weyl archive gate ===")
    print("worst Choi off diagonal      : %.3e" % worst_off_diagonal)
    print("worst channel reconstruction : %.3e" % worst_reconstruction)
    print("minimum Weyl probability     : %.3e" % minimum_probability)
    print("interior offdiag/reconstruct : %.3e / %.3e" %
          (interior_off_diagonal, interior_reconstruction))
    print("tetra offdiag/reconstruct/min: %.3e / %.3e / %.3e" %
          (tetrahedron_off_diagonal, tetrahedron_reconstruction,
           tetrahedron_minimum_probability))
    for row in fixed_rows:
        print(row["name"], np.round(row["probabilities"], 6))
    print("Weyl gate:", result["weyl_gate_pass"])
    print("binary compression residuals :", compression)
    print("cocycle residual              : %.3e" % cocycle)
    print("bracketing residuals          :", bracketings)
    print("symmetry residuals            :", symmetry)
    print("inverse-two naturality        : %.3e (%d representatives)" %
          (inverse_two_naturality, len(inverse_two_rows)))
    print("spectator intertwiner         : %.3e" % spectator)
    print("outcome-conditioned rank/offdiag: %d / %.3e" %
          (outcome_resolved["maximum_outcome_conditioned_Choi_rank"],
           outcome_resolved[
               "worst_outcome_conditioned_Weyl_off_diagonal_residual"
           ]))
    print("outcome-conditioned random Weyl:",
          outcome_resolved["outcome_conditioned_random_Weyl_pass"])
    print("functor gate:", result["functor_gate_pass"])
    print("saved", output)
    if not result["weyl_gate_pass"]:
        raise AssertionError("instrument channel is not fixed-Weyl random unitary")
    if not result["functor_gate_pass"]:
        raise AssertionError("Weyl archive compression is not functorial")
    print("FIXED WEYL ARCHIVE FUNCTOR PASSES")


if __name__ == "__main__":
    main()
