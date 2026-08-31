"""Does the certified completed-region cap itself read holonomy?

The completed-region decoherence functional was proved pointwise in a durable
record h and then assembled with a classical record prior.  This gate restores
the omitted off-diagonal h,h' blocks.  It compares two strongly-positive
extensions of exactly the same certified diagonal blocks:

* the Gram/coherent extension, which retains cross-record coherence;
* the direct-sum/read extension, which dephases the record.

It also tensors every certified cap effect with a coherent F3^2 archive and
checks directly whether the cap Lueder instrument changes that archive.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_completed_cap_holonomy_read_gate.json"
TOL = 1e-11
P = 3
RECORDS = tuple(itertools.product(range(P), repeat=2))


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


def as_complex_matrix(encoded):
    return np.asarray([
        [complex(value[0], value[1]) for value in row]
        for row in encoded
    ], dtype=complex)


def max_abs(matrix):
    return float(np.max(np.abs(matrix)))


def minimum_eigenvalue(matrix):
    hermitian = (matrix + matrix.conj().T) / 2
    return float(np.linalg.eigvalsh(hermitian).min())


def positive_sqrt(matrix):
    hermitian = (matrix + matrix.conj().T) / 2
    values, vectors = np.linalg.eigh(hermitian)
    values = np.maximum(values, 0.0)
    return (vectors * np.sqrt(values)) @ vectors.conj().T


def carrier(record):
    probability = 3 / 4 if record == (0, 0) else 1 / 4
    return np.diag((math.sqrt(probability), math.sqrt(1 - probability)))


def gl2_matrices():
    rows = []
    for entries in itertools.product(range(P), repeat=4):
        matrix = np.asarray(entries, dtype=int).reshape(2, 2)
        determinant = int(round(np.linalg.det(matrix))) % P
        if determinant:
            rows.append(matrix)
    assert len(rows) == 48
    return tuple(rows)


def act(matrix, record):
    vector = matrix @ np.asarray(record, dtype=int)
    return tuple(int(value % P) for value in vector)


def record_permutation(matrix, carrier_dimension=2):
    dimension = len(RECORDS) * carrier_dimension
    result = np.zeros((dimension, dimension), dtype=complex)
    lookup = {record: index for index, record in enumerate(RECORDS)}
    for source, record in enumerate(RECORDS):
        target = lookup[act(matrix, record)]
        for index in range(carrier_dimension):
            result[target * carrier_dimension + index,
                   source * carrier_dimension + index] = 1
    return result


def kernel_extensions(effect):
    outcomes = (effect, np.eye(2) - effect)
    coherent = []
    dephased = []
    diagonal_block_residual = 0.0
    for outcome in outcomes:
        root = positive_sqrt(outcome)
        amplitudes = [root @ carrier(record) for record in RECORDS]
        dimension = 2 * len(RECORDS)
        gram = np.zeros((dimension, dimension), dtype=complex)
        direct_sum = np.zeros_like(gram)
        for left, left_amplitude in enumerate(amplitudes):
            for right, right_amplitude in enumerate(amplitudes):
                block = left_amplitude.conj().T @ right_amplitude
                ls = slice(2 * left, 2 * left + 2)
                rs = slice(2 * right, 2 * right + 2)
                gram[ls, rs] = block
                if left == right:
                    direct_sum[ls, rs] = block
        for index in range(len(RECORDS)):
            block = slice(2 * index, 2 * index + 2)
            diagonal_block_residual = max(
                diagonal_block_residual,
                max_abs(gram[block, block] - direct_sum[block, block]),
            )
        coherent.append(gram)
        dephased.append(direct_sum)
    return coherent, dephased, diagonal_block_residual


def partial_trace_carrier(matrix, record_dimension=len(RECORDS), carrier_dimension=2):
    tensor = matrix.reshape(
        carrier_dimension, record_dimension,
        carrier_dimension, record_dimension,
    )
    return np.trace(tensor, axis1=0, axis2=2)


def fourier_f3_squared():
    omega = np.exp(2j * np.pi / P)
    return np.asarray([
        [omega ** ((x[0] * y[0] + x[1] * y[1]) % P) / 3
         for y in RECORDS]
        for x in RECORDS
    ], dtype=complex)


def archive_instrument_audit(effect):
    # Tensor order is carrier x archive here.
    roots = (positive_sqrt(effect), positive_sqrt(np.eye(2) - effect))
    carrier_ray = np.asarray((1, 1j), dtype=complex) / math.sqrt(2)
    archive_ray = np.ones(len(RECORDS), dtype=complex) / 3
    rho = np.kron(
        np.outer(carrier_ray, carrier_ray.conj()),
        np.outer(archive_ray, archive_ray.conj()),
    )
    identity_archive = np.eye(len(RECORDS), dtype=complex)
    projectors = []
    for index in range(len(RECORDS)):
        projector = np.zeros_like(identity_archive)
        projector[index, index] = 1
        projectors.append(projector)

    cap_kraus = [np.kron(root, identity_archive) for root in roots]
    read_kraus = [
        np.kron(root, projector)
        for root in roots for projector in projectors
    ]

    def apply(kraus):
        return sum(operator @ rho @ operator.conj().T for operator in kraus)

    cap_output = apply(cap_kraus)
    read_output = apply(read_kraus)
    cap_archive = partial_trace_carrier(cap_output)
    read_archive = partial_trace_carrier(read_output)
    input_archive = np.outer(archive_ray, archive_ray.conj())
    expected_read = np.eye(len(RECORDS), dtype=complex) / len(RECORDS)

    cap_effects = [operator.conj().T @ operator for operator in cap_kraus]
    read_effects = []
    for outcome_index in range(2):
        start = outcome_index * len(RECORDS)
        read_effects.append(sum(
            operator.conj().T @ operator
            for operator in read_kraus[start:start + len(RECORDS)]
        ))
    effect_match = max(
        max_abs(cap_effects[index] - read_effects[index])
        for index in range(2)
    )

    transform = fourier_f3_squared()
    cap_fourier = transform @ cap_archive @ transform.conj().T
    read_fourier = transform @ read_archive @ transform.conj().T
    return {
        "cap_and_read_extensions_have_same_cap_effects": effect_match,
        "cap_only_archive_state_residual": max_abs(cap_archive - input_archive),
        "read_archive_dephasing_residual": max_abs(read_archive - expected_read),
        "cap_only_archive_offdiagonal": max_abs(
            cap_archive - np.diag(np.diag(cap_archive))
        ),
        "read_archive_offdiagonal": max_abs(
            read_archive - np.diag(np.diag(read_archive))
        ),
        "cap_only_Fourier_Haar_defect": float(np.max(np.abs(
            np.real(np.diag(cap_fourier)) - 1 / len(RECORDS)
        ))),
        "read_then_Fourier_Haar_defect": float(np.max(np.abs(
            np.real(np.diag(read_fourier)) - 1 / len(RECORDS)
        ))),
        "read_then_Fourier_one_coordinate_marginal": [
            float(sum(np.real(read_fourier[index, index])
                      for index, label in enumerate(RECORDS) if label[0] == value))
            for value in range(P)
        ],
        "cap_instrument_completeness_residual": max_abs(
            sum(cap_effects) - np.eye(2 * len(RECORDS))
        ),
        "read_instrument_completeness_residual": max_abs(
            sum(read_effects) - np.eye(2 * len(RECORDS))
        ),
    }


def main():
    cap = load("bond2_cap_covariance_gate.json")
    region = load("completed_region_decoherence_functional_gate.json")
    composition = load("completed_region_composition_gate.json")
    dual = load("support_dual_diagonality_record_superselection_gate.json")
    tower = load("support_one_event_fourier_dual_tower_gate.json")

    effects = [as_complex_matrix(row["effect"]) for row in region["rows"]]
    transformations = gl2_matrices()
    min_coherent_eigenvalue = float("inf")
    min_dephased_eigenvalue = float("inf")
    maximum_diagonal_block_residual = 0.0
    minimum_coherent_cross_record = float("inf")
    maximum_dephased_cross_record = 0.0
    maximum_covariance_residual = 0.0
    instrument_rows = []

    for effect in effects:
        coherent, dephased, diagonal_residual = kernel_extensions(effect)
        maximum_diagonal_block_residual = max(
            maximum_diagonal_block_residual, diagonal_residual
        )
        for coherent_kernel, dephased_kernel in zip(coherent, dephased):
            min_coherent_eigenvalue = min(
                min_coherent_eigenvalue, minimum_eigenvalue(coherent_kernel)
            )
            min_dephased_eigenvalue = min(
                min_dephased_eigenvalue, minimum_eigenvalue(dephased_kernel)
            )
            cross_mask = np.ones_like(coherent_kernel, dtype=bool)
            for index in range(len(RECORDS)):
                block = slice(2 * index, 2 * index + 2)
                cross_mask[block, block] = False
            minimum_coherent_cross_record = min(
                minimum_coherent_cross_record,
                float(np.max(np.abs(coherent_kernel[cross_mask]))),
            )
            maximum_dephased_cross_record = max(
                maximum_dephased_cross_record,
                float(np.max(np.abs(dephased_kernel[cross_mask]))),
            )
            for transformation in transformations:
                permutation = record_permutation(transformation)
                maximum_covariance_residual = max(
                    maximum_covariance_residual,
                    max_abs(permutation @ coherent_kernel @ permutation.conj().T - coherent_kernel),
                    max_abs(permutation @ dephased_kernel @ permutation.conj().T - dephased_kernel),
                )
        instrument_rows.append(archive_instrument_audit(effect))

    summary = {
        "certified_cap_effects_tested": len(effects),
        "record_values": len(RECORDS),
        "GL2_record_charts_tested": len(transformations),
        "minimum_coherent_extension_eigenvalue": min_coherent_eigenvalue,
        "minimum_dephased_extension_eigenvalue": min_dephased_eigenvalue,
        "maximum_same_diagonal_block_residual": maximum_diagonal_block_residual,
        "minimum_nonzero_coherent_cross_record_block": minimum_coherent_cross_record,
        "maximum_dephased_cross_record_block": maximum_dephased_cross_record,
        "maximum_GL2_covariance_residual": maximum_covariance_residual,
        "maximum_cap_effect_match_residual": max(
            row["cap_and_read_extensions_have_same_cap_effects"]
            for row in instrument_rows
        ),
        "maximum_cap_only_archive_state_residual": max(
            row["cap_only_archive_state_residual"] for row in instrument_rows
        ),
        "minimum_cap_only_archive_offdiagonal": min(
            row["cap_only_archive_offdiagonal"] for row in instrument_rows
        ),
        "maximum_read_archive_dephasing_residual": max(
            row["read_archive_dephasing_residual"] for row in instrument_rows
        ),
        "maximum_read_archive_offdiagonal": max(
            row["read_archive_offdiagonal"] for row in instrument_rows
        ),
        "minimum_cap_only_Fourier_Haar_defect": min(
            row["cap_only_Fourier_Haar_defect"] for row in instrument_rows
        ),
        "maximum_read_then_Fourier_Haar_defect": max(
            row["read_then_Fourier_Haar_defect"] for row in instrument_rows
        ),
        "maximum_instrument_completeness_residual": max(
            max(row["cap_instrument_completeness_residual"],
                row["read_instrument_completeness_residual"])
            for row in instrument_rows
        ),
        "read_then_Fourier_one_coordinate_marginal": instrument_rows[0][
            "read_then_Fourier_one_coordinate_marginal"
        ],
    }

    tests = {
        "prior_cap_completed_region_and_dual_tower_certificates_pass": (
            cap["decision"]["all_cap_instruments_positive"]
            and region["decision"]["completed_region_decoherence_functional_passes"]
            and composition["decision"]["durable_completed_region_composition_passes"]
            and dual["all_tests_pass"]
            and tower["all_tests_pass"]
        ),
        "coherent_and_read_extensions_are_both_strongly_positive": min(
            summary["minimum_coherent_extension_eigenvalue"],
            summary["minimum_dephased_extension_eigenvalue"],
        ) > -TOL,
        "both_extensions_reproduce_every_certified_classical_record_block": (
            summary["maximum_same_diagonal_block_residual"] < TOL
        ),
        "coherent_extension_retains_cross_record_terms": (
            summary["minimum_nonzero_coherent_cross_record_block"] > 1e-3
        ),
        "direct_sum_extension_is_exactly_a_record_read": (
            summary["maximum_dephased_cross_record_block"] < TOL
        ),
        "both_extensions_are_GL2_record_covariant": (
            summary["maximum_GL2_covariance_residual"] < TOL
        ),
        "cap_and_read_extensions_have_identical_cap_POVM": (
            summary["maximum_cap_effect_match_residual"] < TOL
        ),
        "cap_only_Lueder_instrument_preserves_the_coherent_archive": (
            summary["maximum_cap_only_archive_state_residual"] < TOL
            and summary["minimum_cap_only_archive_offdiagonal"] > 0.1
        ),
        "adding_the_record_read_dephases_the_archive": (
            summary["maximum_read_archive_dephasing_residual"] < TOL
            and summary["maximum_read_archive_offdiagonal"] < TOL
        ),
        "cap_only_does_not_force_Haar_but_read_then_Fourier_does": (
            summary["minimum_cap_only_Fourier_Haar_defect"] > 0.5
            and summary["maximum_read_then_Fourier_Haar_defect"] < TOL
            and max(abs(value - 1 / 3) for value in
                    summary["read_then_Fourier_one_coordinate_marginal"]) < TOL
        ),
        "both_instruments_are_trace_preserving_when_outcomes_are_unread": (
            summary["maximum_instrument_completeness_residual"] < TOL
        ),
    }
    all_tests_pass = all(tests.values())
    decision = {
        "existing_cap_is_an_actual_holonomy_read": False,
        "existing_pointwise_record_functional_uniquely_fixes_coherent_record_extension": False,
        "completed_region_cap_and_holonomy_publication_are_distinct_instruments": True,
        "cap_covariance_alone_derives_dual_diagonality": False,
        "named_holonomy_publication_at_a_completed_boundary_is_sufficient_for_Haar": True,
        "Haar_for_completed_regions_is_conditional_on_the_publication_rule": True,
        "global_Omega_may_remain_coherent": True,
    }
    result = {
        "gate": "completed-cap versus holonomy-read separation",
        "verdict": (
            "The certified cap contracts the rank-two completed-boundary carrier, "
            "not the durable holonomy archive. Every previously certified classical "
            "record block admits both a GL(2,3)-covariant coherent Gram extension and "
            "a dephased direct-sum extension. The cap POVM cannot distinguish them. "
            "A named record-publication conditional expectation is therefore an "
            "additional completed-boundary instrument; once included, its conjugate "
            "Fourier provenance read is exactly Haar, while the global state may stay coherent."
        ),
        "scope": (
            "All 60 certified cap effects, all nine F3^2 record values, and all "
            "48 GL(2,3) record charts. The six-order Fourier endpoint theorem is "
            "inherited from its separately loaded exact certificate."
        ),
        "analytical_classification": {
            "existing_data": "positive kernels D_a(h) on diagonal record blocks",
            "coherent_extension": "D_a(h,h')=S_a(h)^* S_a(h')",
            "read_extension": "D_a(h,h')=delta_hh' S_a(h)^* S_a(h)",
            "same_cap_effects": "E_a tensor I_record",
            "missing_operation": (
                "the trace-preserving conditional expectation Delta_h onto the "
                "published diagonal record algebra"
            ),
        },
        "premortem": {
            "analytical_first": "two explicit Gram-positive extensions settle uniqueness",
            "observable": "off-diagonal durable-record kernel and conjugate Fourier statistics",
            "smuggled_assumption": (
                "a cap on the provenance carrier is not renamed a read of a spectator archive"
            ),
            "algorithm_artifact": "exhaustive certified cap rows and finite GL(2,3)",
            "effect_size": "retained archive off-diagonal 1/9; Fourier Haar defect 8/9",
            "simplest_alternative": "the cap contracts only its rank-two carrier",
            "falsifier": (
                "a unique positive covariant off-diagonal completion, or a cap Kraus "
                "operator that necessarily resolves h, would reject the separation"
            ),
        },
        "summary": summary,
        "sample_instrument_row": instrument_rows[0],
        "tests": tests,
        "decision": decision,
        "all_tests_pass": all_tests_pass,
    }
    OUT.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")
    print("=== completed cap / holonomy read gate ===")
    print("effects / records / GL2 charts:", len(effects), len(RECORDS), len(transformations))
    print("minimum eigenvalues:", min_coherent_eigenvalue, min_dephased_eigenvalue)
    print("coherent/dephased cross-record:", minimum_coherent_cross_record, maximum_dephased_cross_record)
    print("cap archive residual/offdiagonal:", summary["maximum_cap_only_archive_state_residual"], summary["minimum_cap_only_archive_offdiagonal"])
    print("Fourier Haar defects cap/read:", summary["minimum_cap_only_Fourier_Haar_defect"], summary["maximum_read_then_Fourier_Haar_defect"])
    print("decision:", decision)
    print("all tests pass:", all_tests_pass)
    print("saved", OUT)


if __name__ == "__main__":
    main()
