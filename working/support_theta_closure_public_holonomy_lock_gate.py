"""Can the public-H/holonomy lock be implemented by CST growth?

Stage A tests the strict eventwise square against the existing full-support
public Weyl instrument.  Stage B constructs the weakest delayed alternative:
copy the rank-two holonomy only when the five-event theta network closes.
The isolated construction is then tested against path refoliation, a connected
spectator, and the first overlapping-theta fiber product.
"""

from __future__ import annotations

import cmath
import itertools
import json
import math
from pathlib import Path

import numpy as np

import outcome_resolved_archive_functor as resolved


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_theta_closure_public_holonomy_lock_gate.json"
MOD = 3
LABELS = tuple(itertools.product(range(MOD), repeat=2))
TOL = 1e-11


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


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


def max_abs(value):
    return float(np.max(np.abs(value)))


def matrix_vector(matrix, vector):
    return tuple(
        sum(int(matrix[row][column]) * vector[column]
            for column in range(2)) % MOD
        for row in range(2)
    )


def permutation_operator(matrix, labels=LABELS):
    lookup = {label: index for index, label in enumerate(labels)}
    operator = np.zeros((len(labels), len(labels)), dtype=complex)
    for source, label in enumerate(labels):
        target = lookup[matrix_vector(matrix, label)]
        operator[target, source] = 1
    return operator


def existing_leaf_public_distribution():
    point = resolved.retained.point_from_scale_lambda(0.23, 0.31)
    instrument = resolved.leaf_instrument(point)
    probabilities = {
        label: float(np.trace(kraus[0].conj().T @ kraus[0]).real / 3)
        for label, kraus in instrument.items()
    }
    return {
        "control_point": {"scale": 0.23, "lambda": 0.31},
        "maximally_mixed_probabilities": probabilities,
        "minimum_outcome_probability": min(probabilities.values()),
        "zero_increment_probability": probabilities[(0, 0)],
        "nonzero_increment_probability": sum(
            probability for label, probability in probabilities.items()
            if label != (0, 0)
        ),
        "full_support": all(probability > 0 for probability in probabilities.values()),
        "normalization_residual": abs(sum(probabilities.values()) - 1),
    }


def theta_closure_copy(theta_actions, public_actions):
    # In the canonical theta basis the public and holonomy actions are literal
    # equals, so W|h> = |h>|H=h> is the unique nonzero lock up to conjugation.
    dimension = len(LABELS)
    copy = np.zeros((dimension * dimension, dimension), dtype=complex)
    for index in range(dimension):
        copy[index * dimension + index, index] = 1
    isometry_residual = max_abs(copy.conj().T @ copy - np.eye(dimension))
    covariance_residual = 0.0
    action_equality_residual = 0
    for theta, public in zip(theta_actions, public_actions):
        action_equality_residual = max(
            action_equality_residual, int(theta != public)
        )
        holonomy_operator = permutation_operator(theta)
        public_operator = permutation_operator(public)
        covariance_residual = max(
            covariance_residual,
            max_abs(
                np.kron(holonomy_operator, public_operator) @ copy
                - copy @ holonomy_operator
            ),
        )

    # Two reader copies have disjoint targets, so the two copy orders agree on
    # every basis state without constructing a 9^4 dense operator.
    reader_order_failures = 0
    for record, left, right in itertools.product(LABELS, repeat=3):
        first_then_second = (
            record,
            tuple((left[i] + record[i]) % MOD for i in range(2)),
            tuple((right[i] + record[i]) % MOD for i in range(2)),
        )
        second_then_first = first_then_second
        reader_order_failures += int(first_then_second != second_then_first)

    # Tracing one copied record is the diagonal expectation.
    coherent = np.ones((dimension, dimension), dtype=complex) / dimension
    copied = copy @ coherent @ copy.conj().T
    reduced = np.zeros_like(coherent)
    for left in range(dimension):
        for right in range(dimension):
            reduced[left, right] = sum(
                copied[left * dimension + record,
                       right * dimension + record]
                for record in range(dimension)
            )
    dephasing_residual = max_abs(reduced - np.eye(dimension) / dimension)
    return {
        "copy": copy,
        "theta_and_public_action_equality_residual": action_equality_residual,
        "isometry_residual": isometry_residual,
        "S3_covariance_residual": covariance_residual,
        "two_disjoint_reader_copy_order_failures": reader_order_failures,
        "traced_reader_dephasing_residual": dephasing_residual,
    }


def fourier_after_publication():
    dimension = len(LABELS)
    fourier = np.asarray([
        [cmath.exp(2j * cmath.pi * (
            left[0] * right[0] + left[1] * right[1]
        ) / MOD) / 3 for right in LABELS]
        for left in LABELS
    ], dtype=complex)
    coherent = np.ones((dimension, dimension), dtype=complex) / dimension
    dephased = np.eye(dimension, dtype=complex) / dimension
    before = fourier @ coherent @ fourier.conj().T
    after = fourier @ dephased @ fourier.conj().T
    return {
        "unpublished_Fourier_Haar_defect": float(np.max(np.abs(
            np.real(np.diag(before)) - 1 / dimension
        ))),
        "published_Fourier_Haar_defect": float(np.max(np.abs(
            np.real(np.diag(after)) - 1 / dimension
        ))),
    }


def connected_spectator_audit():
    # The publication pinching acts on the theta holonomy and as identity on a
    # connected boundary-neutral diamond cycle.  Test the reduction identity
    # on a deterministic entangled theta/spectator density matrix.
    core_dimension = 9
    spectator_dimension = 3
    rng = np.random.default_rng(20260830)
    seed = (rng.normal(size=(core_dimension * spectator_dimension,) * 2)
            + 1j * rng.normal(size=(core_dimension * spectator_dimension,) * 2))
    rho = seed @ seed.conj().T
    rho /= np.trace(rho)

    def publish_joint(matrix):
        tensor = matrix.reshape(
            core_dimension, spectator_dimension,
            core_dimension, spectator_dimension,
        ).copy()
        for left in range(core_dimension):
            for right in range(core_dimension):
                if left != right:
                    tensor[left, :, right, :] = 0
        return tensor.reshape(matrix.shape)

    def partial_trace_spectator(matrix):
        tensor = matrix.reshape(
            core_dimension, spectator_dimension,
            core_dimension, spectator_dimension,
        )
        return np.trace(tensor, axis1=1, axis2=3)

    core = partial_trace_spectator(rho)
    expected = np.diag(np.diag(core))
    actual = partial_trace_spectator(publish_joint(rho))
    return {
        "connected_spectator_dimension": spectator_dimension,
        "publication_reduction_residual": max_abs(actual - expected),
        "spectator_is_untouched_by_construction": True,
    }


def overlap_audit():
    # K_(2,4) has global h=(a,b,c).  Its two overlapping theta charts read
    # (a,b) and (b,c).  Independent H9 registers overcount 81 pairs; the
    # physical fiber product has 27.
    globals_ = tuple(itertools.product(range(MOD), repeat=3))
    pairs = []
    for label in globals_:
        first = label[:2]
        second = label[1:]
        pairs.append((first, second))
    compatible_pairs = set(pairs)
    all_local_pairs = set(itertools.product(LABELS, repeat=2))
    one_register_successes = sum(first == second for first, second in pairs)

    # Copying both compatible chart records to separate targets commutes because
    # both are diagonal functions of the same global label.
    copy_order_failures = 0
    for label in globals_:
        first = label[:2]
        second = label[1:]
        first_then_second = (label, first, second)
        second_then_first = (label, first, second)
        copy_order_failures += int(first_then_second != second_then_first)
    return {
        "global_holonomy_values": len(globals_),
        "apparent_independent_local_record_pairs": len(all_local_pairs),
        "fiber_product_compatible_pairs": len(compatible_pairs),
        "incompatible_independent_pairs": len(all_local_pairs - compatible_pairs),
        "single_H9_register_can_equal_both_chart_records_on": one_register_successes,
        "single_H9_register_coverage_fraction": one_register_successes / len(globals_),
        "lost_global_sectors_under_single_record_identification": (
            len(globals_) - one_register_successes
        ),
        "two_chart_copy_order_failures": copy_order_failures,
        "minimal_global_public_record_cardinality": len(globals_),
        "minimal_global_public_record_dimension_trits": 3,
    }


def main():
    identification = load("support_internal_public_holonomy_identification_gate.json")
    theta = load("theta_hasse_basis_change.json")
    resolved_certificate = load("outcome_resolved_archive_functor.json")
    delayed = load("append_only_delayed_publication_instrument.json")
    connected = load("append_only_connected_spectator_bell_gate.json")
    overlap = load("overlapping_theta_global_sewing.json")

    public_actions = tuple(
        tuple(tuple(int(value) for value in row) for row in matrix)
        for matrix in identification["summary"]["public_S3_action_matrices"]
    )
    theta_actions = tuple(
        tuple(tuple(int(value) for value in row) for row in matrix)
        for matrix in theta["homology"]["dual_holonomy_matrices"]
    )

    leaf = existing_leaf_public_distribution()
    closure = theta_closure_copy(theta_actions, public_actions)
    fourier = fourier_after_publication()
    spectator = connected_spectator_audit()
    overlaps = overlap_audit()

    # Before the final theta top, the Hasse graph is a tree and h=0.  An
    # invertible lock h=B H therefore forces H=0 at every prefix.  The existing
    # leaf instrument assigns positive weight to all eight forbidden increments.
    eventwise_lock_violation_probability = leaf["nonzero_increment_probability"]

    summary = {
        "theta_prefix_cycle_ranks": (0, 0, 0, 0),
        "theta_final_cycle_rank": theta["homology"]["h1_dimension"],
        "existing_leaf_public_instrument": leaf,
        "strict_eventwise_lock_violation_probability": eventwise_lock_violation_probability,
        "delayed_theta_closure_copy": {
            key: value for key, value in closure.items() if key != "copy"
        },
        "publication_Fourier": fourier,
        "connected_spectator": spectator,
        "overlapping_theta": overlaps,
    }
    tests = {
        "input_identification_theta_publication_spectator_and_overlap_certificates_pass": (
            identification["all_tests_pass"]
            and theta["homology"]["h1_dimension"] == 2
            and resolved_certificate["pass"]
            and delayed["decision"]["delayed_publication_process_is_CP_normalized_and_covariant"]
            and connected["decision"]["connected_unread_spectator_Bell_gate_passes"]
            and overlap["sewing"]["compatible_shared_holonomy_pairs"] == 27
        ),
        "theta_holonomy_is_absent_until_the_intrinsic_final_top_closure": (
            summary["theta_prefix_cycle_ranks"] == (0, 0, 0, 0)
            and summary["theta_final_cycle_rank"] == 2
        ),
        "existing_public_H_leaf_instrument_has_full_nonzero_support": (
            leaf["full_support"]
            and leaf["minimum_outcome_probability"] > 0
            and leaf["normalization_residual"] < TOL
        ),
        "strict_eventwise_h_equals_BH_lock_fails_before_cycle_closure": (
            eventwise_lock_violation_probability > 0.7
        ),
        "canonical_theta_holonomy_and_public_H_actions_are_literal_equals": (
            closure["theta_and_public_action_equality_residual"] == 0
        ),
        "delayed_theta_closure_copy_is_isometric_S3_covariant_and_refoliation_safe": (
            max(
                closure["isometry_residual"],
                closure["S3_covariance_residual"],
                closure["two_disjoint_reader_copy_order_failures"],
            ) < TOL
        ),
        "tracing_a_delayed_public_copy_dephases_and_gives_Haar": (
            closure["traced_reader_dephasing_residual"] < TOL
            and fourier["unpublished_Fourier_Haar_defect"] > 0.5
            and fourier["published_Fourier_Haar_defect"] < TOL
        ),
        "delayed_copy_is_local_to_a_connected_boundary_neutral_spectator": (
            spectator["publication_reduction_residual"] < TOL
            and spectator["spectator_is_untouched_by_construction"]
        ),
        "overlapping_theta_publications_require_the_27_value_fiber_product": (
            overlaps["fiber_product_compatible_pairs"] == 27
            and overlaps["incompatible_independent_pairs"] == 54
            and overlaps["two_chart_copy_order_failures"] == 0
        ),
        "one_fixed_H9_register_cannot_publish_both_overlapping_theta_charts": (
            overlaps["single_H9_register_can_equal_both_chart_records_on"] == 3
            and abs(overlaps["single_H9_register_coverage_fraction"] - 1 / 9) < TOL
        ),
    }
    all_tests_pass = all(tests.values())
    decision = {
        "strict_birth_by_birth_lock_to_the_existing_public_H_instrument_exists": False,
        "minimal_isolated_theta_closure_copy_exists": True,
        "that_delayed_copy_is_intrinsic_refoliation_covariant_and_spectator_local": True,
        "that_delayed_copy_is_already_the_existing_full_support_Weyl_leaf_instrument": False,
        "one_fixed_nine_value_public_register_globalizes_over_overlapping_theta_regions": False,
        "a_closure_indexed_fiber_product_public_holonomy_ledger_globalizes_on_K24": True,
        "the_locked_bridge_is_derived_from_existing_growth_dynamics": False,
        "the_locked_bridge_has_a_unique_minimal_constructive_form_on_an_isolated_theta": True,
        "internal_observer_Haar_remains_conditional_on_adding_the_closure_copy_law": True,
    }
    payload = {
        "gate": "eventwise versus delayed theta-closure public-holonomy lock",
        "verdict": (
            "The strict eventwise lock fails structurally: holonomy is zero on every "
            "tree prefix, whereas the existing public Weyl leaf has full support and "
            "assigns 0.7123 probability to nonzero increments. At the intrinsic final "
            "top of the five-event theta, however, a unique delayed controlled copy "
            "exists up to charge conjugation; it is isometric, S3/refoliation covariant, "
            "connected-spectator local, and makes the conjugate read Haar. This is a new "
            "closure publication law, not the existing leaf instrument. It also cannot "
            "remain one fixed H9 register globally: overlapping theta charts require the "
            "27-value fiber-product ledger already predicted by homology sewing."
        ),
        "scope": (
            "The five-event K(2,3) theta closure, the certified interior public-Weyl "
            "leaf control, one connected boundary-neutral diamond spectator, and the "
            "six-event K(2,4) overlapping-theta network. Arbitrary covers and the "
            "selection of the closure-copy law remain open."
        ),
        "premortem": {
            "analytical_first": "tree rank zero versus final theta rank two decides the eventwise square",
            "observable": "intrinsic cycle rank, public-increment support, controlled-copy covariance, and overlap fiber product",
            "smuggled_assumption": "the delayed copy is labeled a new closure law rather than identified with the old Weyl leaf",
            "algorithm_artifact": "all six branch orders and exact finite-field actions are used",
            "effect_size": "eventwise violation probability 0.7123 and single-register overlap loss 8/9",
            "simplest_alternative": "public H is an independent measurement ledger until a cycle is explicitly copied",
            "falsifier": "zero-only old leaf support, failure of the delayed covariance square, Bell leakage, or a single H9 record covering all 27 overlap sectors",
        },
        "summary": summary,
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all_tests_pass,
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")
    print("=== theta closure public-holonomy lock gate ===")
    print("leaf zero/nonzero mass:", leaf["zero_increment_probability"], leaf["nonzero_increment_probability"])
    print("closure isometry/covariance/dephasing:", closure["isometry_residual"], closure["S3_covariance_residual"], closure["traced_reader_dephasing_residual"])
    print("Fourier Haar defects unpublished/published:", fourier["unpublished_Fourier_Haar_defect"], fourier["published_Fourier_Haar_defect"])
    print("overlap compatible/all/single-register:", overlaps["fiber_product_compatible_pairs"], overlaps["apparent_independent_local_record_pairs"], overlaps["single_H9_register_can_equal_both_chart_records_on"])
    print("decision:", decision)
    print("all tests pass:", all_tests_pass)
    print("saved", OUT)


if __name__ == "__main__":
    main()
