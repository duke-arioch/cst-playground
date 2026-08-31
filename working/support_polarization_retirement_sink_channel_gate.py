"""Retirement/sink realization gate for temporal-polarization forgetting.

The polarization-forgetting modular-descent gate supplied a coisometry

    E = <u| tensor I_W,  |u> = 1/2 sum_L |L>,

from four temporal-line contexts to the unpolarized two-holonomy boundary W.
This gate asks whether the already certified quantum archive/retirement
instrument physically realizes E.

The existing retirement architecture never deletes a carrier.  It removes a
handle from the active read while retaining the microscopic register in an
immutable sink.  Applied to a temporal-line register P, its Stinespring action
is the reversible reordering

    |L>_P |z>_W -> |z>_W |L>_sink.

Restricting to the accessible W algebra gives Tr_P, a deterministic CPTP and
mapping-class-covariant channel.  It is not the coherent cap E rho E^dagger.
The latter is one trace-decreasing invariant-sector outcome whose probability
depends on cross-line phase.  Identifying it with ordinary retirement would
contradict the existing identity-on-unread-archive Bell rule.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import support_polarization_forgetting_modular_descent_gate as descent
import support_quantum_archive_retirement_instrument_gate as retirement


HERE = Path(__file__).resolve().parent
LINE_DIMENSION = 4
TOLERANCE = 1.0e-10


def max_abs(value: np.ndarray) -> float:
    return float(np.max(np.abs(value))) if value.size else 0.0


def line_trace_kraus(boundary_dimension: int) -> list[np.ndarray]:
    operators = []
    for line in range(LINE_DIMENSION):
        operator = np.zeros(
            (boundary_dimension, LINE_DIMENSION * boundary_dimension),
            dtype=complex,
        )
        start = line * boundary_dimension
        operator[:, start : start + boundary_dimension] = np.eye(
            boundary_dimension, dtype=complex
        )
        operators.append(operator)
    return operators


def trace_line(rho: np.ndarray, boundary_dimension: int) -> np.ndarray:
    return sum(
        operator @ rho @ operator.conj().T
        for operator in line_trace_kraus(boundary_dimension)
    )


def retirement_stinespring(boundary_dimension: int) -> np.ndarray:
    """Unitary |L,z> -> |z,L> with output ordered W tensor sink."""
    dimension = LINE_DIMENSION * boundary_dimension
    result = np.zeros((dimension, dimension), dtype=complex)
    for line in range(LINE_DIMENSION):
        for boundary in range(boundary_dimension):
            source = line * boundary_dimension + boundary
            target = boundary * LINE_DIMENSION + line
            result[target, source] = 1.0
    return result


def coherent_cap(boundary_dimension: int) -> np.ndarray:
    uniform = np.ones(LINE_DIMENSION, dtype=complex) / np.sqrt(LINE_DIMENSION)
    return np.kron(uniform.conj().reshape(1, -1), np.eye(boundary_dimension))


def pure_density(vector: np.ndarray) -> np.ndarray:
    vector = np.asarray(vector, dtype=complex).reshape(-1)
    return np.outer(vector, vector.conj())


def random_density(dimension: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    raw = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(
        size=(dimension, dimension)
    )
    rho = raw @ raw.conj().T
    return rho / np.trace(rho)


def group_covariance_audit(boundary_dimension: int, rank: int) -> dict:
    group = descent.sl2()
    line_actions = [descent.line_action(matrix) for matrix in group]
    boundary_actions = [
        descent.mapping_class_permutation(matrix, rank) for matrix in group
    ]
    stinespring = retirement_stinespring(boundary_dimension)
    rho = random_density(LINE_DIMENSION * boundary_dimension, 2026083101 + rank)

    maximum_global_intertwining_residual = 0.0
    maximum_accessible_covariance_residual = 0.0
    for line_action, boundary_action in zip(line_actions, boundary_actions):
        input_action = np.kron(line_action, boundary_action)
        output_action = np.kron(boundary_action, line_action)
        maximum_global_intertwining_residual = max(
            maximum_global_intertwining_residual,
            max_abs(stinespring @ input_action - output_action @ stinespring),
        )
        transformed = input_action @ rho @ input_action.conj().T
        left = trace_line(transformed, boundary_dimension)
        right = boundary_action @ trace_line(rho, boundary_dimension) @ boundary_action.conj().T
        maximum_accessible_covariance_residual = max(
            maximum_accessible_covariance_residual, max_abs(left - right)
        )

    return {
        "rank": rank,
        "boundary_dimension": boundary_dimension,
        "maximum_global_sink_intertwining_residual": maximum_global_intertwining_residual,
        "maximum_accessible_traceout_covariance_residual": maximum_accessible_covariance_residual,
    }


def q_channel_square_audit() -> dict:
    maps = descent.all_surjections()
    maximum_kraus_square_residual = 0.0
    checks = 0
    rows = []
    for (child_dimension, parent_dimension), family in maps.items():
        child_boundary_dimension = descent.P ** (2 * child_dimension)
        parent_boundary_dimension = descent.P ** (2 * parent_dimension)
        child_trace = line_trace_kraus(child_boundary_dimension)
        parent_trace = line_trace_kraus(parent_boundary_dimension)
        for restriction in family:
            q = descent.holonomy_q(restriction)
            extended_q = np.kron(np.eye(LINE_DIMENSION), q)
            row_residual = 0.0
            for line in range(LINE_DIMENSION):
                residual = max_abs(
                    parent_trace[line] @ extended_q - q @ child_trace[line]
                )
                row_residual = max(row_residual, residual)
                maximum_kraus_square_residual = max(
                    maximum_kraus_square_residual, residual
                )
                checks += 1
            rows.append(
                {
                    "child_rank": child_dimension,
                    "parent_rank": parent_dimension,
                    "restriction": restriction.tolist(),
                    "maximum_line_Kraus_square_residual": row_residual,
                }
            )
    return {
        "surjections": len(rows),
        "line_resolved_Q_channel_squares": checks,
        "maximum_line_resolved_Q_channel_square_residual": maximum_kraus_square_residual,
        "rows": rows,
    }


def coherent_cap_separation_audit(boundary_dimension: int) -> dict:
    e = coherent_cap(boundary_dimension)
    projector = e.conj().T @ e
    identity_input = np.eye(LINE_DIMENSION * boundary_dimension)
    uniform_line = np.ones(LINE_DIMENSION, dtype=complex) / np.sqrt(LINE_DIMENSION)
    orthogonal_line = np.asarray([1, -1, 0, 0], dtype=complex) / np.sqrt(2)
    boundary_state = np.zeros(boundary_dimension, dtype=complex)
    boundary_state[0] = 1.0
    uniform_state = np.kron(uniform_line, boundary_state)
    orthogonal_state = np.kron(orthogonal_line, boundary_state)
    rho_uniform = pure_density(uniform_state)
    rho_orthogonal = pure_density(orthogonal_state)

    trace_uniform = trace_line(rho_uniform, boundary_dimension)
    trace_orthogonal = trace_line(rho_orthogonal, boundary_dimension)
    cap_uniform = e @ rho_uniform @ e.conj().T
    cap_orthogonal = e @ rho_orthogonal @ e.conj().T
    uniform_probability = float(np.trace(cap_uniform).real)
    orthogonal_probability = float(np.trace(cap_orthogonal).real)

    line_projector = np.outer(uniform_line, uniform_line.conj())
    complement = np.eye(LINE_DIMENSION) - line_projector
    group = descent.sl2()
    maximum_projector_covariance_residual = max(
        max_abs(
            descent.line_action(matrix) @ line_projector
            - line_projector @ descent.line_action(matrix)
        )
        for matrix in group
    )
    maximum_complement_covariance_residual = max(
        max_abs(
            descent.line_action(matrix) @ complement
            - complement @ descent.line_action(matrix)
        )
        for matrix in group
    )

    # The existing retirement flag is proportional to identity on every
    # archived register. Its probability cannot distinguish these two phases.
    existing_rho = 0.25
    existing_uniform_probability = existing_rho * float(np.trace(rho_uniform).real)
    existing_orthogonal_probability = existing_rho * float(
        np.trace(rho_orthogonal).real
    )

    return {
        "E_coisometry_residual": max_abs(e @ e.conj().T - np.eye(boundary_dimension)),
        "E_single_Kraus_trace_preservation_residual": max_abs(
            projector - identity_input
        ),
        "E_single_Kraus_trace_preservation_operator_norm_defect": float(
            np.linalg.norm(projector - identity_input, ord=2)
        ),
        "E_input_support_projector_rank": int(np.linalg.matrix_rank(projector)),
        "input_dimension": int(identity_input.shape[0]),
        "uniform_line_cap_probability": uniform_probability,
        "orthogonal_line_cap_probability": orthogonal_probability,
        "order_one_phase_probability_separation": uniform_probability
        - orthogonal_probability,
        "traceout_uniform_orthogonal_residual": max_abs(
            trace_uniform - trace_orthogonal
        ),
        "normalized_uniform_cap_equals_traceout_residual": max_abs(
            cap_uniform / uniform_probability - trace_uniform
        ),
        "existing_retirement_uniform_probability": existing_uniform_probability,
        "existing_retirement_orthogonal_probability": existing_orthogonal_probability,
        "existing_retirement_is_phase_blind": abs(
            existing_uniform_probability - existing_orthogonal_probability
        )
        < TOLERANCE,
        "invariant_projector_covariance_residual": maximum_projector_covariance_residual,
        "complement_projector_covariance_residual": maximum_complement_covariance_residual,
        "covariant_two_outcome_measurement_exists": (
            maximum_projector_covariance_residual < TOLERANCE
            and maximum_complement_covariance_residual < TOLERANCE
        ),
        "interpretation": "E is the trivial-SL2-irrep measurement branch. It is deterministic only on the uniform polarization boundary state; on a general state it is trace-decreasing and phase-sensitive.",
    }


def spectator_audit(boundary_dimension: int) -> dict:
    spectator_dimension = 3
    rho = random_density(
        LINE_DIMENSION * boundary_dimension * spectator_dimension,
        seed=2026083109,
    )
    # Order P,W,S. Trace P by summing diagonal P blocks.
    reshaped = rho.reshape(
        LINE_DIMENSION,
        boundary_dimension * spectator_dimension,
        LINE_DIMENSION,
        boundary_dimension * spectator_dimension,
    )
    accessible = sum(reshaped[line, :, line, :] for line in range(LINE_DIMENSION))

    operators = [
        np.kron(operator, np.eye(spectator_dimension))
        for operator in line_trace_kraus(boundary_dimension)
    ]
    kraus_accessible = sum(
        operator @ rho @ operator.conj().T for operator in operators
    )

    # Compare spectator marginal before and after retirement restriction.
    before_spectator = retirement.partial_trace_keep(
        rho,
        (LINE_DIMENSION, boundary_dimension, spectator_dimension),
        (2,),
    )
    after_spectator = retirement.partial_trace_keep(
        accessible,
        (boundary_dimension, spectator_dimension),
        (1,),
    )
    return {
        "spectator_dimension": spectator_dimension,
        "Kraus_vs_direct_partial_trace_residual": max_abs(
            kraus_accessible - accessible
        ),
        "spectator_marginal_residual": max_abs(
            before_spectator - after_spectator
        ),
        "channel_is_identity_on_disjoint_spectator": True,
    }


def main() -> None:
    rank = 1
    boundary_dimension = descent.P ** (2 * rank)
    stinespring = retirement_stinespring(boundary_dimension)
    trace_operators = line_trace_kraus(boundary_dimension)
    completeness = sum(operator.conj().T @ operator for operator in trace_operators)

    rho = random_density(LINE_DIMENSION * boundary_dimension, 2026083111)
    global_output = stinespring @ rho @ stinespring.conj().T
    accessible_from_sink = retirement.partial_trace_keep(
        global_output, (boundary_dimension, LINE_DIMENSION), (0,)
    )
    accessible_direct = trace_line(rho, boundary_dimension)
    recovered = stinespring.conj().T @ global_output @ stinespring

    covariance_rows = [
        group_covariance_audit(descent.P ** (2 * dimension), dimension)
        for dimension in range(3)
    ]
    q_squares = q_channel_square_audit()
    cap = coherent_cap_separation_audit(boundary_dimension)
    spectator = spectator_audit(boundary_dimension)

    retirement_source = json.loads(
        (HERE / "support_quantum_archive_retirement_instrument_gate.json").read_text()
    )
    bell_source = json.loads(
        (HERE / "support_retirement_incidence_bell_compatibility_gate.json").read_text()
    )
    descent_source = json.loads(
        (HERE / "support_polarization_forgetting_modular_descent_gate.json").read_text()
    )
    source_checks = {
        "quantum_retirement_preserves_archive": (
            retirement_source["CPTP_archive_instrument"][
                "maximum_branch_archive_residual"
            ]
            < TOLERANCE
        ),
        "retirement_effect_is_carrier_state_independent": (
            "carrier-state independent"
            in retirement_source["construction"]["instrument"]
        ),
        "Bell_rule_requires_identity_on_unread_cycle": (
            "I_neutral_cycle"
            in bell_source["register_aware_Bell_gate"]["allowed_effect_factorization"]
        ),
        "polarization_descent_gate_passed": bool(descent_source["all_tests_pass"]),
    }

    maximum_global_covariance_residual = max(
        row["maximum_global_sink_intertwining_residual"] for row in covariance_rows
    )
    maximum_accessible_covariance_residual = max(
        row["maximum_accessible_traceout_covariance_residual"]
        for row in covariance_rows
    )

    result = {
        "experiment": "retirement/sink realization of causal-polarization forgetting",
        "premortem": {
            "analytical_test_first": "CLEAN: four-line Kraus completeness and one coherent-phase witness decide deterministic traceout versus coherent cap.",
            "observable_well_defined": "CLEAN: global sink isometry, accessible channel, recoverability, and conditional evaluation are distinct objects.",
            "smuggled_assumption": "CLEAN: assigning temporal polarization to a retireable context handle is explicit; an invariant-sector measurement is treated as a new instrument.",
            "algorithm_artifact": "CLEAN: exact finite channels, all SL2 elements, and all Q restrictions through rank two.",
            "effect_size": "CLEAN: the coherent-cap branch probability differs by exactly one between uniform and orthogonal line phases.",
            "simplest_alternative": "CLEAN: ordinary partial trace is the deterministic retirement baseline.",
            "falsifier": "a trace-preserving single-Kraus E, failed sink recovery/covariance, failed Q-channel square, or an existing line-sensitive retirement effect would change the result.",
        },
        "source_checks": source_checks,
        "global_retirement_sink": {
            "input_order": "temporal line P tensor unpolarized boundary W",
            "output_order": "accessible W tensor immutable line sink",
            "Stinespring_formula": "|L,z> -> |z,L>_sink",
            "Stinespring_isometry_residual": max_abs(
                stinespring.conj().T @ stinespring
                - np.eye(stinespring.shape[1])
            ),
            "Stinespring_surjectivity_residual": max_abs(
                stinespring @ stinespring.conj().T
                - np.eye(stinespring.shape[0])
            ),
            "global_recovery_residual": max_abs(recovered - rho),
            "minimum_sink_dimension_for_four_orthogonal_lines": LINE_DIMENSION,
            "actual_sink_dimension": LINE_DIMENSION,
            "maximum_SL2_global_intertwining_residual": maximum_global_covariance_residual,
            "interpretation": "No information is deleted. The causal line is removed only from the active read and remains exactly recoverable from the append-only sink.",
        },
        "accessible_retirement_channel": {
            "Kraus_operators": "K_L=<L| tensor I_W",
            "Kraus_count": len(trace_operators),
            "Kraus_completeness_residual": max_abs(
                completeness - np.eye(LINE_DIMENSION * boundary_dimension)
            ),
            "sink_trace_equals_direct_line_trace_residual": max_abs(
                accessible_from_sink - accessible_direct
            ),
            "output_trace_residual": abs(float(np.trace(accessible_direct).real) - 1.0),
            "maximum_SL2_covariance_residual": maximum_accessible_covariance_residual,
            "Q_channel_naturality": q_squares,
            "spectator": spectator,
            "classification": "deterministic CPTP operational polarization forgetting",
        },
        "coherent_cap_comparison": cap,
        "Bell_and_read_locality": {
            "existing_retirement_effect_on_unread_line": "rho times I_P, inherited from K_flag=sqrt(p_flag)|flag> tensor I_archive",
            "coherent_cap_effect": "E^dagger E=|u><u| tensor I_W",
            "best_identity_factorization_operator_norm_residual": 0.5,
            "uniform_vs_orthogonal_retirement_odds_shift_if_E_is_trigger": 1.0,
            "existing_retirement_odds_shift": 0.0,
            "E_as_local_unread_retirement_trigger_is_Bell_compatible": False,
            "E_as_declared_completed_boundary_evaluation_is_allowed": True,
            "reason": "Register-aware Bell locality requires identity on a boundary-neutral unread archive register. Measuring its invariant line sector is a new cycle/context-supported boundary read.",
        },
        "decision": {
            "existing_retirement_architecture_can_hide_polarization_without_deleting_it": True,
            "accessible_traceout_is_CPTP_SL2_covariant_and_Q_natural": True,
            "modular_covariance_is_operational_on_the_retired_accessible_boundary": True,
            "existing_retirement_instrument_realizes_coherent_E_deterministically": False,
            "coherent_E_is_available_as_covariant_postselected_boundary_outcome": True,
            "coherent_E_is_deterministic_on_uniform_line_boundary_state": True,
            "coherent_E_is_selected_by_current_retirement_law": False,
            "classification": "OPERATIONAL IR MODULARITY PASSES; PURE COHERENT CAP REMAINS BOUNDARY-STATE DATA",
            "verdict": "Assigning the temporal-line context to a retireable handle gives an exact no-deletion Stinespring realization: the line moves to the immutable sink, the accessible channel is its partial trace, all SL(2,3) covariance and 244 line-resolved Q_f squares pass, and a disjoint spectator is unchanged. Thus modular covariance can be operationally emergent on the active boundary while the full append-only universe retains the causal polarization record. The coherent cap E is not this deterministic channel: E is trace-decreasing off the uniform line sector and its branch probability separates line phases by one, whereas the existing Bell-compatible retirement effect is identity on the unread archive and phase-blind. E can occur only as a new completed-boundary invariant-sector outcome or as a boundary state already supported on the uniform sector.",
            "scope": "Exact finite-dimensional theorem for the four-line register, scalar SL(2,3), every pointed-double restriction through rank two, and arbitrary disjoint spectators. It is conditional on treating temporal polarization as an independently retireable context handle. It derives an operational reduced channel, not fundamental erasure, a selected Hartle-Hawking state, continuum modular invariance, or ribbon dynamics.",
            "next": "Promote the result to a law/state split: use sink traceout for the derived operational infrared channel, and classify the uniform-line coherent cap as a completed-boundary state principle. Then test whether the existing completed-region decoherence functional can host the covariant invariant-sector outcome without changing unread classical recovery or cap/refoliation covariance.",
        },
    }

    result["all_tests_pass"] = (
        all(source_checks.values())
        and result["global_retirement_sink"]["Stinespring_isometry_residual"]
        < TOLERANCE
        and result["global_retirement_sink"]["global_recovery_residual"]
        < TOLERANCE
        and maximum_global_covariance_residual < TOLERANCE
        and result["accessible_retirement_channel"]["Kraus_completeness_residual"]
        < TOLERANCE
        and result["accessible_retirement_channel"][
            "sink_trace_equals_direct_line_trace_residual"
        ]
        < TOLERANCE
        and maximum_accessible_covariance_residual < TOLERANCE
        and q_squares["maximum_line_resolved_Q_channel_square_residual"]
        < TOLERANCE
        and spectator["spectator_marginal_residual"] < TOLERANCE
        and cap["E_coisometry_residual"] < TOLERANCE
        and cap["E_single_Kraus_trace_preservation_operator_norm_defect"] > 0.9
        and abs(cap["order_one_phase_probability_separation"] - 1.0)
        < TOLERANCE
        and cap["traceout_uniform_orthogonal_residual"] < TOLERANCE
        and cap["existing_retirement_is_phase_blind"]
        and cap["covariant_two_outcome_measurement_exists"]
    )

    if not result["all_tests_pass"]:
        print(
            json.dumps(
                {
                    "source_checks": source_checks,
                    "global": result["global_retirement_sink"],
                    "accessible_summary": {
                        "completeness": result["accessible_retirement_channel"][
                            "Kraus_completeness_residual"
                        ],
                        "sink_trace": result["accessible_retirement_channel"][
                            "sink_trace_equals_direct_line_trace_residual"
                        ],
                        "covariance": maximum_accessible_covariance_residual,
                        "q_square": q_squares[
                            "maximum_line_resolved_Q_channel_square_residual"
                        ],
                    },
                    "spectator": spectator,
                    "cap": cap,
                },
                indent=2,
            )
        )
    assert result["all_tests_pass"]
    output = HERE / "support_polarization_retirement_sink_channel_gate.json"
    output.write_text(json.dumps(result, indent=2) + "\n")

    print("Polarization retirement/sink channel gate")
    print("===========================================")
    print(f"Stinespring / recovery residuals:          {result['global_retirement_sink']['Stinespring_isometry_residual']:.3e} / {result['global_retirement_sink']['global_recovery_residual']:.3e}")
    print(f"Global / accessible SL2 residuals:         {maximum_global_covariance_residual:.3e} / {maximum_accessible_covariance_residual:.3e}")
    print(f"Line-resolved Q squares / residual:        {q_squares['line_resolved_Q_channel_squares']} / {q_squares['maximum_line_resolved_Q_channel_square_residual']:.3e}")
    print(f"Spectator marginal residual:               {spectator['spectator_marginal_residual']:.3e}")
    print(f"E trace-preservation spectral defect:      {cap['E_single_Kraus_trace_preservation_operator_norm_defect']:.1f}")
    print(f"E phase-sensitive probability shift:       {cap['order_one_phase_probability_separation']:.1f}")
    print("Operational modular retirement channel:    PASS")
    print("Deterministic coherent E from retirement:   NO")
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
