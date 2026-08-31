"""Completed-region integration of polarization and geometry outcomes.

The existing completed-region functional has geometry/provenance outcomes
E_geom and I-E_geom.  The polarization-retirement gate identified the coherent
cap as the invariant-line outcome Pi_u=|u><u| and ordinary operational
retirement as the unread line channel.  This gate forms the outcome-complete
product instrument

    {Pi_u, I-Pi_u} tensor {E_geom, I-E_geom}

at the completed boundary.

All four outcomes are retained.  Summing the line outcome must recover the
old completed-region geometry functional and the sink-trace channel.  Summing
all outcomes must recover the classical decorated-CSG diagonal.  Conditioning
on Pi_u for a uniform-line state must reproduce the coherent E cap.  The
instrument must remain strongly positive, SL(2,3)-covariant, cap/refoliation
covariant, and spectator local without changing bulk or retirement weights.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import completed_region_decoherence_functional_gate as completed
import support_polarization_forgetting_modular_descent_gate as descent
import support_polarization_retirement_sink_channel_gate as sink


HERE = Path(__file__).resolve().parent
TOLERANCE = 1.0e-10
LINE_DIMENSION = 4
GEOMETRY_DIMENSION = 2


def max_abs(value: np.ndarray) -> float:
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def minimum_eigenvalue(matrix: np.ndarray) -> float:
    hermitian = (matrix + matrix.conj().T) / 2.0
    return float(np.linalg.eigvalsh(hermitian).min())


def quantum_measure(kernel: np.ndarray) -> float:
    return float(np.real_if_close(np.sum(kernel)))


def normalized(vector) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex)
    return vector / np.linalg.norm(vector)


def line_data() -> dict:
    uniform = np.ones(LINE_DIMENSION, dtype=complex) / 2.0
    complement_basis = (
        normalized([1, -1, 0, 0]),
        normalized([1, 1, -2, 0]),
        normalized([1, 1, 1, -3]),
    )
    basis = tuple(np.eye(LINE_DIMENSION, dtype=complex)[index] for index in range(LINE_DIMENSION))
    random_state = normalized([1.0, 1.0j, -0.7, 0.2 - 0.4j])
    states = {
        "uniform": uniform,
        **{f"fixed_line_{index}": state for index, state in enumerate(basis)},
        **{
            f"complement_basis_{index}": state
            for index, state in enumerate(complement_basis)
        },
        "generic_coherent": random_state,
    }
    projector = np.outer(uniform, uniform.conj())
    complement = np.eye(LINE_DIMENSION) - projector
    return {
        "uniform": uniform,
        "complement_basis": complement_basis,
        "states": states,
        "projector": projector,
        "complement": complement,
    }


def combined_kernel(line_state, geometry_state, line_effect, geometry_effect):
    state = np.kron(line_state, geometry_state)
    effect = np.kron(line_effect, geometry_effect)
    diagonal = np.diag(state)
    return diagonal.conj().T @ effect @ diagonal


def geometry_coarse_map() -> np.ndarray:
    result = np.zeros(
        (GEOMETRY_DIMENSION, LINE_DIMENSION * GEOMETRY_DIMENSION),
        dtype=complex,
    )
    for line in range(LINE_DIMENSION):
        start = line * GEOMETRY_DIMENSION
        result[:, start : start + GEOMETRY_DIMENSION] = np.eye(
            GEOMETRY_DIMENSION
        )
    return result


def cap_effect_rows() -> list[dict]:
    cap = completed.cap
    peer = completed.peer
    rows = []
    for size in (5, 6):
        census = cap.common_future_representatives(size)
        for future_index, future in enumerate(census["rows"]):
            chain_stems = [row for row in future["stems"] if row["kind"] == "chain"]
            vee_stems = [row for row in future["stems"] if row["kind"] == "vee"]
            for chain_index, chain in enumerate(chain_stems):
                for vee_index, vee in enumerate(vee_stems):
                    for family, couplings in peer.coupling_families().items():
                        pair_rows = cap.pair_cap_rows(
                            chain, vee, future["relation"], couplings
                        )
                        effect = cap.normalized_effect(pair_rows["representative"])
                        rows.append(
                            {
                                "size": size,
                                "future_index": future_index,
                                "chain_index": chain_index,
                                "vee_index": vee_index,
                                "family": family,
                                "effect": effect,
                                "maximum_DGC_residual": max(
                                    pair_rows["chain_amplitudes"][
                                        "maximum_completion_DGC_residual"
                                    ],
                                    pair_rows["vee_amplitudes"][
                                        "maximum_completion_DGC_residual"
                                    ],
                                ),
                            }
                        )
    return rows


def product_functional_census() -> dict:
    line = line_data()
    coarse = geometry_coarse_map()
    cap_rows = cap_effect_rows()
    outcome_names = (
        ("line_invariant", "geometry_yes"),
        ("line_invariant", "geometry_no"),
        ("line_complement", "geometry_yes"),
        ("line_complement", "geometry_no"),
    )
    minimum_outcome_eigenvalue = 1.0
    maximum_full_unread_diagonal_residual = 0.0
    maximum_probability_normalization_residual = 0.0
    maximum_line_unread_geometry_recovery_residual = 0.0
    maximum_all_unread_classical_recovery_residual = 0.0
    maximum_uniform_invariant_geometry_recovery_residual = 0.0
    maximum_uniform_complement_raw_kernel_norm = 0.0
    maximum_uniform_complement_coarse_residual = 0.0
    maximum_uniform_complement_probability = 0.0
    maximum_geometry_marginal_probability_residual = 0.0
    maximum_line_probability_state_spread = 0.0
    maximum_line_probability_record_dependence = 0.0
    minimum_conditioned_geometry_interference = float("inf")
    maximum_DGC_residual = 0.0
    instance_count = 0
    detailed_rows = []

    for cap_index, cap_row in enumerate(cap_rows):
        geometry_yes = np.asarray(cap_row["effect"], dtype=complex)
        geometry_no = np.eye(GEOMETRY_DIMENSION) - geometry_yes
        maximum_DGC_residual = max(
            maximum_DGC_residual, cap_row["maximum_DGC_residual"]
        )
        for record in completed.peer.GROUP:
            geometry_state = completed.carrier(record)
            base_yes = completed.decoherence_kernel(geometry_yes, geometry_state)
            base_no = completed.decoherence_kernel(geometry_no, geometry_state)
            base_classical = np.diag(np.abs(geometry_state) ** 2)
            line_probabilities_for_record = []
            for state_name, line_state in line["states"].items():
                kernels = {
                    ("line_invariant", "geometry_yes"): combined_kernel(
                        line_state,
                        geometry_state,
                        line["projector"],
                        geometry_yes,
                    ),
                    ("line_invariant", "geometry_no"): combined_kernel(
                        line_state,
                        geometry_state,
                        line["projector"],
                        geometry_no,
                    ),
                    ("line_complement", "geometry_yes"): combined_kernel(
                        line_state,
                        geometry_state,
                        line["complement"],
                        geometry_yes,
                    ),
                    ("line_complement", "geometry_no"): combined_kernel(
                        line_state,
                        geometry_state,
                        line["complement"],
                        geometry_no,
                    ),
                }
                full_unread = sum(kernels.values())
                expected_diagonal = np.diag(
                    np.abs(np.kron(line_state, geometry_state)) ** 2
                )
                line_unread_yes = (
                    kernels[("line_invariant", "geometry_yes")]
                    + kernels[("line_complement", "geometry_yes")]
                )
                line_unread_no = (
                    kernels[("line_invariant", "geometry_no")]
                    + kernels[("line_complement", "geometry_no")]
                )
                recovered_yes = coarse @ line_unread_yes @ coarse.conj().T
                recovered_no = coarse @ line_unread_no @ coarse.conj().T
                recovered_all = coarse @ full_unread @ coarse.conj().T

                minimum_outcome_eigenvalue = min(
                    minimum_outcome_eigenvalue,
                    *(minimum_eigenvalue(kernel) for kernel in kernels.values()),
                )
                maximum_full_unread_diagonal_residual = max(
                    maximum_full_unread_diagonal_residual,
                    max_abs(full_unread - expected_diagonal),
                )
                maximum_probability_normalization_residual = max(
                    maximum_probability_normalization_residual,
                    abs(sum(quantum_measure(kernel) for kernel in kernels.values()) - 1.0),
                )
                maximum_line_unread_geometry_recovery_residual = max(
                    maximum_line_unread_geometry_recovery_residual,
                    max_abs(recovered_yes - base_yes),
                    max_abs(recovered_no - base_no),
                )
                maximum_all_unread_classical_recovery_residual = max(
                    maximum_all_unread_classical_recovery_residual,
                    max_abs(recovered_all - base_classical),
                )
                geometry_yes_probability = quantum_measure(base_yes)
                geometry_no_probability = quantum_measure(base_no)
                maximum_geometry_marginal_probability_residual = max(
                    maximum_geometry_marginal_probability_residual,
                    abs(
                        quantum_measure(line_unread_yes)
                        - geometry_yes_probability
                    ),
                    abs(
                        quantum_measure(line_unread_no)
                        - geometry_no_probability
                    ),
                )
                invariant_probability = quantum_measure(
                    kernels[("line_invariant", "geometry_yes")]
                    + kernels[("line_invariant", "geometry_no")]
                )
                line_probabilities_for_record.append(invariant_probability)

                if state_name == "uniform":
                    invariant_yes = coarse @ kernels[
                        ("line_invariant", "geometry_yes")
                    ] @ coarse.conj().T
                    invariant_no = coarse @ kernels[
                        ("line_invariant", "geometry_no")
                    ] @ coarse.conj().T
                    complement_total = (
                        kernels[("line_complement", "geometry_yes")]
                        + kernels[("line_complement", "geometry_no")]
                    )
                    maximum_uniform_invariant_geometry_recovery_residual = max(
                        maximum_uniform_invariant_geometry_recovery_residual,
                        max_abs(invariant_yes - base_yes),
                        max_abs(invariant_no - base_no),
                    )
                    maximum_uniform_complement_raw_kernel_norm = max(
                        maximum_uniform_complement_raw_kernel_norm,
                        max_abs(complement_total),
                    )
                    maximum_uniform_complement_coarse_residual = max(
                        maximum_uniform_complement_coarse_residual,
                        max_abs(coarse @ complement_total @ coarse.conj().T),
                    )
                    maximum_uniform_complement_probability = max(
                        maximum_uniform_complement_probability,
                        abs(quantum_measure(complement_total)),
                    )
                    minimum_conditioned_geometry_interference = min(
                        minimum_conditioned_geometry_interference,
                        abs(2.0 * float(np.real(base_yes[0, 1]))),
                    )

                if len(detailed_rows) < 24:
                    detailed_rows.append(
                        {
                            "cap_index": cap_index,
                            "record": list(record),
                            "line_state": state_name,
                            "line_invariant_probability": invariant_probability,
                            "geometry_yes_probability": geometry_yes_probability,
                            "maximum_outcome_minimum_eigenvalue": min(
                                minimum_eigenvalue(kernel)
                                for kernel in kernels.values()
                            ),
                            "full_unread_diagonal_residual": max_abs(
                                full_unread - expected_diagonal
                            ),
                            "line_unread_geometry_recovery_residual": max(
                                max_abs(recovered_yes - base_yes),
                                max_abs(recovered_no - base_no),
                            ),
                        }
                    )
                instance_count += 1

            # For a fixed named line state, the line-sector probability must
            # not depend on the geometry record. We collect by state below;
            # here all entries refer to one record and are retained only as a
            # bounded implementation control.
            maximum_line_probability_state_spread = max(
                maximum_line_probability_state_spread,
                max(line_probabilities_for_record) - min(line_probabilities_for_record),
            )

    # Correct record-independence audit grouped by cap and line state.
    for cap_row in cap_rows:
        geometry_yes = np.asarray(cap_row["effect"], dtype=complex)
        geometry_no = np.eye(GEOMETRY_DIMENSION) - geometry_yes
        for line_state in line["states"].values():
            probabilities = []
            for record in completed.peer.GROUP:
                geometry_state = completed.carrier(record)
                invariant_total = combined_kernel(
                    line_state,
                    geometry_state,
                    line["projector"],
                    geometry_yes + geometry_no,
                )
                probabilities.append(quantum_measure(invariant_total))
            maximum_line_probability_record_dependence = max(
                maximum_line_probability_record_dependence,
                max(probabilities) - min(probabilities),
            )

    return {
        "cap_family_instances": len(cap_rows),
        "records": len(completed.peer.GROUP),
        "line_state_controls": len(line["states"]),
        "four_outcome_state_instances": instance_count,
        "outcomes": [list(row) for row in outcome_names],
        "minimum_outcome_eigenvalue": minimum_outcome_eigenvalue,
        "maximum_full_unread_diagonal_residual": maximum_full_unread_diagonal_residual,
        "maximum_probability_normalization_residual": maximum_probability_normalization_residual,
        "maximum_line_unread_geometry_recovery_residual": maximum_line_unread_geometry_recovery_residual,
        "maximum_all_unread_classical_recovery_residual": maximum_all_unread_classical_recovery_residual,
        "maximum_uniform_invariant_geometry_recovery_residual": maximum_uniform_invariant_geometry_recovery_residual,
        "maximum_uniform_complement_raw_null_kernel_norm": maximum_uniform_complement_raw_kernel_norm,
        "maximum_uniform_complement_coarse_residual": maximum_uniform_complement_coarse_residual,
        "maximum_uniform_complement_probability": maximum_uniform_complement_probability,
        "maximum_geometry_marginal_probability_residual": maximum_geometry_marginal_probability_residual,
        "maximum_line_probability_state_spread": maximum_line_probability_state_spread,
        "maximum_line_probability_record_dependence": maximum_line_probability_record_dependence,
        "minimum_uniform_invariant_conditioned_geometry_interference": minimum_conditioned_geometry_interference,
        "maximum_inherited_DGC_residual": maximum_DGC_residual,
        "sample_rows": detailed_rows,
    }


def line_channel_instrument_audit() -> dict:
    line = line_data()
    boundary_dimension = descent.P**2
    basis_vectors = (line["uniform"],) + line["complement_basis"]
    kraus = [
        np.kron(vector.conj().reshape(1, -1), np.eye(boundary_dimension))
        for vector in basis_vectors
    ]
    completeness = sum(operator.conj().T @ operator for operator in kraus)
    rho = sink.random_density(LINE_DIMENSION * boundary_dimension, 2026083121)
    invariant_output = kraus[0] @ rho @ kraus[0].conj().T
    complement_output = sum(
        operator @ rho @ operator.conj().T for operator in kraus[1:]
    )
    unread_output = invariant_output + complement_output
    sink_trace = sink.trace_line(rho, boundary_dimension)

    group = descent.sl2()
    maximum_invariant_covariance_residual = 0.0
    maximum_complement_covariance_residual = 0.0
    maximum_unread_covariance_residual = 0.0
    for matrix in group:
        line_action = descent.line_action(matrix)
        boundary_action = descent.mapping_class_permutation(matrix, 1)
        joint_action = np.kron(line_action, boundary_action)
        transformed = joint_action @ rho @ joint_action.conj().T
        transformed_invariant = kraus[0] @ transformed @ kraus[0].conj().T
        transformed_complement = sum(
            operator @ transformed @ operator.conj().T for operator in kraus[1:]
        )
        transformed_unread = transformed_invariant + transformed_complement
        maximum_invariant_covariance_residual = max(
            maximum_invariant_covariance_residual,
            max_abs(
                transformed_invariant
                - boundary_action @ invariant_output @ boundary_action.conj().T
            ),
        )
        maximum_complement_covariance_residual = max(
            maximum_complement_covariance_residual,
            max_abs(
                transformed_complement
                - boundary_action @ complement_output @ boundary_action.conj().T
            ),
        )
        maximum_unread_covariance_residual = max(
            maximum_unread_covariance_residual,
            max_abs(
                transformed_unread
                - boundary_action @ unread_output @ boundary_action.conj().T
            ),
        )

    maps = descent.all_surjections()
    maximum_q_kraus_square_residual = 0.0
    q_kraus_square_checks = 0
    for (child_dimension, parent_dimension), family in maps.items():
        child_boundary_dimension = descent.P ** (2 * child_dimension)
        parent_boundary_dimension = descent.P ** (2 * parent_dimension)
        child_kraus = [
            np.kron(vector.conj().reshape(1, -1), np.eye(child_boundary_dimension))
            for vector in basis_vectors
        ]
        parent_kraus = [
            np.kron(vector.conj().reshape(1, -1), np.eye(parent_boundary_dimension))
            for vector in basis_vectors
        ]
        for restriction in family:
            q = descent.holonomy_q(restriction)
            extended_q = np.kron(np.eye(LINE_DIMENSION), q)
            for child_operator, parent_operator in zip(child_kraus, parent_kraus):
                maximum_q_kraus_square_residual = max(
                    maximum_q_kraus_square_residual,
                    max_abs(parent_operator @ extended_q - q @ child_operator),
                )
                q_kraus_square_checks += 1

    return {
        "fine_line_Kraus_outcomes": len(kraus),
        "coarse_outcomes": ["invariant", "complement"],
        "Kraus_completeness_residual": max_abs(
            completeness - np.eye(LINE_DIMENSION * boundary_dimension)
        ),
        "unread_channel_equals_sink_trace_residual": max_abs(
            unread_output - sink_trace
        ),
        "invariant_output_equals_E_rho_Edagger_residual": max_abs(
            invariant_output
            - sink.coherent_cap(boundary_dimension)
            @ rho
            @ sink.coherent_cap(boundary_dimension).conj().T
        ),
        "maximum_invariant_outcome_SL2_covariance_residual": maximum_invariant_covariance_residual,
        "maximum_complement_outcome_SL2_covariance_residual": maximum_complement_covariance_residual,
        "maximum_unread_SL2_covariance_residual": maximum_unread_covariance_residual,
        "Q_Kraus_squares": q_kraus_square_checks,
        "maximum_Q_Kraus_square_residual": maximum_q_kraus_square_residual,
        "complement_fine_basis_is_physical": False,
        "interpretation": "The three complement Kraus operators are one arbitrary resolution of the canonical rank-three complement effect. Only the aggregated complement outcome is basis independent and SL2 covariant.",
    }


def spectator_audit() -> dict:
    line = line_data()
    geometry_state = completed.carrier(completed.peer.ZERO)
    effect = np.asarray([[0.7, 0.2], [0.2, 0.3]], dtype=complex)
    base = combined_kernel(
        line["uniform"], geometry_state, line["projector"], effect
    )
    maximum_residual = 0.0
    minimum_extended_eigenvalue = 1.0
    for spectator in (
        np.diag([0.2, 0.8]),
        np.outer(normalized([1, 1j]), normalized([1, 1j]).conj()),
        np.outer(normalized([1, 1, 1]), normalized([1, 1, 1]).conj()),
    ):
        extended = np.kron(base, spectator)
        recovered = completed.partial_trace_spectator(
            extended, base.shape[0], spectator.shape[0]
        )
        maximum_residual = max(maximum_residual, max_abs(recovered - base))
        minimum_extended_eigenvalue = min(
            minimum_extended_eigenvalue, minimum_eigenvalue(extended)
        )
    return {
        "maximum_pullback_residual": maximum_residual,
        "minimum_extended_eigenvalue": minimum_extended_eigenvalue,
    }


def main() -> None:
    census = product_functional_census()
    channel = line_channel_instrument_audit()
    spectator = spectator_audit()

    base_source = json.loads(
        (HERE / "completed_region_decoherence_functional_gate.json").read_text()
    )
    sink_source = json.loads(
        (HERE / "support_polarization_retirement_sink_channel_gate.json").read_text()
    )
    descent_source = json.loads(
        (HERE / "support_polarization_forgetting_modular_descent_gate.json").read_text()
    )
    source_checks = {
        "completed_region_functional_passed": bool(
            base_source["decision"][
                "completed_region_decoherence_functional_passes"
            ]
        ),
        "retirement_sink_channel_passed": bool(sink_source["all_tests_pass"]),
        "modular_descent_passed": bool(descent_source["all_tests_pass"]),
        "base_cap_shape_covariance_passed": bool(
            base_source["decision"]["cap_shape_covariance_passes"]
        ),
        "base_neutral_region_enlargement_passed": bool(
            base_source["decision"]["neutral_region_enlargement_passes"]
        ),
        "base_DGC_passed": base_source["summary"]["maximum_DGC_residual"]
        < TOLERANCE,
    }

    result = {
        "experiment": "completed-region polarization-sector and geometry-outcome instrument",
        "premortem": {
            "analytical_test_first": "CLEAN: product-effect completeness fixes unread normalization before the census.",
            "observable_well_defined": "CLEAN: line outcome, geometry outcome, durable record, and provenance are separate indices.",
            "smuggled_assumption": "CLEAN: the invariant/complement measurement is declared only at a completed boundary and is not added to bulk retirement.",
            "algorithm_artifact": "CLEAN: every existing cap, record, coupling family, SL2 action, and spectator control is reused.",
            "effect_size": "CLEAN: positivity and normalization are exact; coherent line sensitivity has an order-one witness inherited from the retirement gate.",
            "simplest_alternative": "CLEAN: unread outcomes must reduce to sink traceout and the old classical decorated-CSG kernel.",
            "falsifier": "negativity, incomplete outcome sum, altered geometry/bulk marginal, failed covariance, or spectator leakage rejects the integration.",
        },
        "source_checks": source_checks,
        "construction": {
            "line_effects": ["Pi_u=|u><u|", "Pi_perp=I-Pi_u"],
            "geometry_effects": ["E_geom", "I-E_geom"],
            "joint_outcomes": census["outcomes"],
            "unread_line_identity": "Pi_u+Pi_perp=I_line",
            "unread_geometry_identity": "E_geom+(I-E_geom)=I_provenance",
            "scope": "completed-region boundary only; bulk CSG and local retirement effects are unchanged",
        },
        "functional_census": census,
        "line_channel_instrument": channel,
        "spectator": spectator,
        "cap_and_bulk_inheritance": {
            "maximum_base_cap_shape_projective_diameter": base_source[
                "summary"
            ]["maximum_cap_shape_projective_diameter"],
            "maximum_base_region_enlargement_effect_residual": base_source[
                "summary"
            ]["maximum_region_enlargement_effect_residual"],
            "maximum_base_region_enlargement_kernel_residual": base_source[
                "summary"
            ]["maximum_region_enlargement_kernel_residual"],
            "maximum_product_DGC_residual": census[
                "maximum_inherited_DGC_residual"
            ],
            "bulk_CSG_transition_probabilities_modified": False,
            "local_retirement_probabilities_modified": False,
        },
        "decision": {
            "four_outcome_completed_boundary_instrument_is_strongly_positive": census[
                "minimum_outcome_eigenvalue"
            ]
            > -TOLERANCE,
            "all_outcomes_normalize": census[
                "maximum_probability_normalization_residual"
            ]
            < TOLERANCE,
            "unread_line_outcome_recovers_sink_trace_and_old_geometry_functional": max(
                census["maximum_line_unread_geometry_recovery_residual"],
                channel["unread_channel_equals_sink_trace_residual"],
            )
            < TOLERANCE,
            "all_unread_outcomes_recover_classical_decorated_CSG": census[
                "maximum_all_unread_classical_recovery_residual"
            ]
            < TOLERANCE,
            "uniform_invariant_outcome_reproduces_coherent_E_and_geometry_cap": max(
                census["maximum_uniform_invariant_geometry_recovery_residual"],
                channel["invariant_output_equals_E_rho_Edagger_residual"],
            )
            < TOLERANCE,
            "complement_outcome_is_required_for_normalization": True,
            "coarse_line_outcomes_are_SL2_covariant": max(
                channel["maximum_invariant_outcome_SL2_covariance_residual"],
                channel["maximum_complement_outcome_SL2_covariance_residual"],
            )
            < TOLERANCE,
            "Q_naturality_survives_outcome_resolution": channel[
                "maximum_Q_Kraus_square_residual"
            ]
            < TOLERANCE,
            "cap_refoliation_DGC_and_spectator_controls_survive": (
                all(source_checks.values())
                and spectator["maximum_pullback_residual"] < TOLERANCE
                and census["maximum_inherited_DGC_residual"] < TOLERANCE
            ),
            "bulk_or_retirement_law_is_modified": False,
            "completed_region_hosts_coherent_cap_as_selected_outcome": True,
            "coherent_cap_trigger_or_uniform_boundary_state_is_derived": False,
            "classification": "OUTCOME-COMPLETE COMPLETED-BOUNDARY INTEGRATION PASSES; SELECTION REMAINS STATE DATA",
            "verdict": "The invariant/complement polarization measurement and the existing yes/no geometry cap form one normalized strongly positive four-outcome completed-region instrument. Across every old cap, record, coupling family, and nine line-state controls, summing the line outcome exactly recovers the sink-trace channel and the previous geometry functional; summing all outcomes recovers the classical decorated-CSG diagonal. The invariant outcome on the uniform line state reproduces the coherent E cap, while the complement outcome restores normalization for general states. Both coarse line outcomes are SL(2,3)-covariant, all 244 Q_f Kraus squares close, and cap/refoliation, DGC, and spectator controls remain unchanged. The architecture can therefore host operational retirement and coherent topological evaluation in one instrument without changing the bulk law, but it still does not select the invariant outcome or the uniform-line cosmological state.",
            "scope": "Exact finite completed-region theorem on 60 cap-family instances, all nine F3^2 records, nine polarization-state controls, scalar SL(2,3), every Q_f through rank two, and disjoint spectators. It is conditional on admitting the completed-boundary line-sector measurement and does not derive its trigger, outcome, cosmological state, continuum limit, or ribbon dynamics.",
            "next": "The modular/coherent branch is now consistently integrated. Stop adding instruments and update the prediction passport: operational modularity is a derived retirement/read-algebra effect conditional on a retireable line handle, while coherent modular evaluation is a state-dependent completed-boundary outcome. The remaining genuinely new physics target is whether a continuum/critical limit makes polarization retirement inevitable rather than optional.",
        },
    }

    result["all_tests_pass"] = (
        all(source_checks.values())
        and result["decision"][
            "four_outcome_completed_boundary_instrument_is_strongly_positive"
        ]
        and result["decision"]["all_outcomes_normalize"]
        and result["decision"][
            "unread_line_outcome_recovers_sink_trace_and_old_geometry_functional"
        ]
        and result["decision"][
            "all_unread_outcomes_recover_classical_decorated_CSG"
        ]
        and result["decision"][
            "uniform_invariant_outcome_reproduces_coherent_E_and_geometry_cap"
        ]
        and result["decision"]["coarse_line_outcomes_are_SL2_covariant"]
        and result["decision"]["Q_naturality_survives_outcome_resolution"]
        and result["decision"][
            "cap_refoliation_DGC_and_spectator_controls_survive"
        ]
        and census["maximum_full_unread_diagonal_residual"] < TOLERANCE
        and census["maximum_uniform_complement_coarse_residual"] < TOLERANCE
        and census["maximum_uniform_complement_probability"] < TOLERANCE
        and census["maximum_geometry_marginal_probability_residual"]
        < TOLERANCE
    )

    if not result["all_tests_pass"]:
        print(
            json.dumps(
                completed.serializable({
                    "source_checks": source_checks,
                    "census": {
                        key: value
                        for key, value in census.items()
                        if key != "sample_rows"
                    },
                    "channel": channel,
                    "spectator": spectator,
                    "decision": result["decision"],
                }),
                indent=2,
            )
        )
    assert result["all_tests_pass"]

    output = HERE / "support_completed_region_polarization_instrument_gate.json"
    output.write_text(
        json.dumps(completed.serializable(result), indent=2) + "\n",
        encoding="utf-8",
    )

    print("Completed-region polarization instrument gate")
    print("================================================")
    print(f"Cap families / records / line states:       {census['cap_family_instances']} / {census['records']} / {census['line_state_controls']}")
    print(f"Four-outcome state instances:               {census['four_outcome_state_instances']}")
    print(f"Minimum outcome eigenvalue:                 {census['minimum_outcome_eigenvalue']:.3e}")
    print(f"Outcome normalization residual:             {census['maximum_probability_normalization_residual']:.3e}")
    print(f"Unread line -> old geometry residual:       {census['maximum_line_unread_geometry_recovery_residual']:.3e}")
    print(f"All unread -> classical residual:           {census['maximum_all_unread_classical_recovery_residual']:.3e}")
    print(f"Invariant uniform -> coherent cap residual: {census['maximum_uniform_invariant_geometry_recovery_residual']:.3e}")
    print(f"SL2 invariant/complement residuals:         {channel['maximum_invariant_outcome_SL2_covariance_residual']:.3e} / {channel['maximum_complement_outcome_SL2_covariance_residual']:.3e}")
    print(f"Q Kraus squares / residual:                 {channel['Q_Kraus_squares']} / {channel['maximum_Q_Kraus_square_residual']:.3e}")
    print("Verdict: OUTCOME-COMPLETE INTEGRATION PASSES")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
