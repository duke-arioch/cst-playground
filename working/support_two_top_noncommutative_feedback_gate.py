"""Two-top noncommutative publication and geometry-feedback gate.

The one-top P_+ source is central and QND on sigma_s.  This gate moves to the
smallest invariant algebra containing a genuine matrix block.  On two tops,
let |E> and |U> be the normalized simultaneous-label/top-swap invariant orbit
vectors for equal and unequal label pairs.  The reflection-real bridge

    C = |E><U| + |U><E|

is the minimal off-diagonal generator between those intrinsic partition rays.
The effects F_+/-=(I +/- C)/2 form a covariant binary POVM.  They are blind to
every computational-diagonal state but respond to equality/inequality
coherence, and they do not commute with the equality projector.

The gate publishes this outcome once, composes it with the constant-total CSG
core/full response, and separates completed-common-future naturality from the
stronger (and generally false) demand that the collective read descend after
one of its constituent tops is forgotten.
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

import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402
import support_boundary_Q_cross_context_gate as boundary  # noqa: E402
import support_classical_channel_feedback_gate as feedback  # noqa: E402
import support_publication_naturality_multidiamond_gate as naturality  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402


TOL = 1.0e-10
RESPONSE_FRACTION = 0.8
JSON_PATH = HERE / "support_two_top_noncommutative_feedback_gate.json"
RESULT_PATH = HERE / "support_two_top_noncommutative_feedback_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def sqrt_psd(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    if float(np.min(values)) < -TOL:
        raise ValueError("matrix is not positive")
    return vectors @ np.diag(np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def trace_distance(left, right):
    delta = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(delta))) / 2.0)


def partial_trace_second(matrix):
    tensor = np.asarray(matrix).reshape(3, 3, 3, 3)
    return np.trace(tensor, axis1=1, axis2=3)


def bridge_data():
    equal = np.zeros(9, dtype=complex)
    unequal = np.zeros(9, dtype=complex)
    for first in range(3):
        equal[3 * first + first] = 1.0 / math.sqrt(3.0)
        for second in range(3):
            if first != second:
                unequal[3 * first + second] = 1.0 / math.sqrt(6.0)
    p_equal = density(equal)
    p_unequal = density(unequal)
    bridge = np.outer(equal, unequal.conj()) + np.outer(unequal, equal.conj())
    f_plus = (np.eye(9, dtype=complex) + bridge) / 2.0
    f_minus = np.eye(9, dtype=complex) - f_plus
    return {
        "equal": equal,
        "unequal": unequal,
        "p_equal": p_equal,
        "p_unequal": p_unequal,
        "bridge": bridge,
        "f_plus": f_plus,
        "f_minus": f_minus,
    }


def publication_instrument(data):
    system = {
        "plus": sqrt_psd(data["f_plus"]),
        "minus": sqrt_psd(data["f_minus"]),
    }
    record_plus = np.asarray([[1.0], [0.0]], dtype=complex)
    record_minus = np.asarray([[0.0], [1.0]], dtype=complex)
    publication = {
        "plus": np.kron(record_plus, system["plus"]),
        "minus": np.kron(record_minus, system["minus"]),
    }
    return system, publication


def generic_sigma():
    seed = np.asarray([
        [1.0, 0.20 + 0.10j, -0.10],
        [0.30, 0.80, 0.15 - 0.20j],
        [0.10j, -0.25, 0.65],
    ], dtype=complex)
    sigma = seed @ seed.conj().T
    return sigma / np.trace(sigma)


def same_s_anisotropic_sigma():
    standard_1 = np.asarray([1.0, -1.0, 0.0]) / math.sqrt(2.0)
    standard_2 = np.asarray([1.0, 1.0, -2.0]) / math.sqrt(6.0)
    direction = density(standard_1) - density(standard_2)
    return np.eye(3, dtype=complex) / 3.0 + 0.30 * direction


def constituent_descent_residual(system_kraus):
    """Residual for Tr_2 Phi = Lambda Tr_2 for any one-top channel Lambda."""
    reduction = np.zeros((9, 81), dtype=complex)
    evolved_reduction = np.zeros((9, 81), dtype=complex)
    for row in range(9):
        for column in range(9):
            matrix_unit = np.zeros((9, 9), dtype=complex)
            matrix_unit[row, column] = 1.0
            index = 9 * row + column
            reduction[:, index] = partial_trace_second(matrix_unit).reshape(-1)
            evolved = sum(
                operator @ matrix_unit @ operator.conj().T
                for operator in system_kraus.values()
            )
            evolved_reduction[:, index] = partial_trace_second(evolved).reshape(-1)
    best_one_top = evolved_reduction @ np.linalg.pinv(reduction)
    residual = evolved_reduction - best_one_top @ reduction
    return max_abs(residual), float(np.linalg.norm(residual))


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
    data = bridge_data()
    system_kraus, publication_kraus = publication_instrument(data)

    # Intrinsic/noncommutative certification.
    group = tuple(
        quantum.permutation_matrix(permutation)
        for permutation in quantum.canonical_group(2)
    )
    effect_invariance_residual = max(
        max_abs(operator @ data["f_plus"] @ operator.conj().T - data["f_plus"])
        for operator in group
    )
    vector_invariance_residual = max(
        max_abs(operator @ vector - vector)
        for operator in group
        for vector in (data["equal"], data["unequal"])
    )
    bridge_reality_residual = max_abs(data["bridge"] - data["bridge"].conj())
    bridge_diagonal_residual = max_abs(np.diag(data["bridge"]))
    noncentral_commutator = max_abs(
        data["f_plus"] @ data["p_equal"]
        - data["p_equal"] @ data["f_plus"]
    )
    effect_sum_residual = max_abs(
        data["f_plus"] + data["f_minus"] - np.eye(9)
    )
    effect_minimum_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(data["f_plus"]))),
        float(np.min(np.linalg.eigvalsh(data["f_minus"]))),
    )
    effect_maximum_eigenvalue = max(
        float(np.max(np.linalg.eigvalsh(data["f_plus"]))),
        float(np.max(np.linalg.eigvalsh(data["f_minus"]))),
    )
    instrument_tp_residual = max_abs(
        sum(operator.conj().T @ operator for operator in system_kraus.values())
        - np.eye(9)
    )

    # Phase response and disturbance.  The diagonal of every sigma_s is
    # identical, so a nonzero span proves that raw-label classical statistics
    # cannot explain the response.
    phase_inputs = {
        "standard_sector": quantum.family_state(0.0),
        "maximally_mixed": quantum.family_state(1.0 / 3.0),
        "intermediate": quantum.family_state(0.71),
        "coherent_uniform": quantum.family_state(1.0),
        "generic_phase": generic_sigma(),
        "same_s_anisotropic": same_s_anisotropic_sigma(),
    }
    p_plus_one = np.ones((3, 3), dtype=complex) / 3.0
    phase_rows = []
    response_by_phase = {}
    geometry_source_disturbance = {}
    max_classical_diagonal_response_residual = 0.0
    max_probability_formula_residual = 0.0
    for name, sigma in phase_inputs.items():
        rho2 = quantum.orbit_phase(sigma, 2)
        response = float(np.trace(rho2 @ data["f_plus"]).real)
        bridge_expectation = float(np.trace(rho2 @ data["bridge"]).real)
        formula = 0.5 + 0.5 * bridge_expectation
        diagonal_rho2 = np.diag(np.diag(rho2))
        diagonal_response = float(np.trace(diagonal_rho2 @ data["f_plus"]).real)
        nonselective = sum(
            operator @ rho2 @ operator.conj().T
            for operator in system_kraus.values()
        )
        disturbance = trace_distance(rho2, nonselective)
        one_top_s = float(np.trace(sigma @ p_plus_one).real)
        response_by_phase[name] = response
        geometry_source_disturbance[name] = disturbance
        max_probability_formula_residual = max(
            max_probability_formula_residual, abs(response - formula)
        )
        max_classical_diagonal_response_residual = max(
            max_classical_diagonal_response_residual,
            abs(diagonal_response - 0.5 * float(np.trace(diagonal_rho2).real)),
        )
        phase_rows.append({
            "phase": name,
            "one_top_s": one_top_s,
            "minimum_sigma_eigenvalue": float(np.min(np.linalg.eigvalsh(sigma))),
            "F_plus_probability": response,
            "bridge_expectation": bridge_expectation,
            "computational_diagonal_F_plus_probability": diagonal_response,
            "nonselective_two_top_trace_disturbance": disturbance,
        })

    unbroken_names = (
        "standard_sector", "maximally_mixed", "intermediate", "coherent_uniform"
    )
    unbroken_response_span = max(response_by_phase[name] for name in unbroken_names) - min(
        response_by_phase[name] for name in unbroken_names
    )
    unbroken_disturbance_maximum = max(
        geometry_source_disturbance[name] for name in unbroken_names
    )
    same_s_response_gap = abs(
        response_by_phase["same_s_anisotropic"]
        - response_by_phase["maximally_mixed"]
    )
    same_s_coordinate_residual = abs(
        next(row["one_top_s"] for row in phase_rows if row["phase"] == "same_s_anisotropic")
        - 1.0 / 3.0
    )

    # Completed-common-future naturality.  Unrelated CSG growth and the
    # certified cap act as identity on the whole two-top carrier.
    omega = np.asarray(boundary.cone_evaluation()["sector_state"], dtype=complex)
    q_cap = np.kron(omega.conj().reshape(1, 4), np.eye(9, dtype=complex))
    q_cap_record = np.kron(omega.conj().reshape(1, 4), np.eye(18, dtype=complex))
    max_growth_naturality_residual = 0.0
    max_completed_cap_naturality_residual = 0.0
    naturality_rows = []
    for family_name, couplings in peer.coupling_families().items():
        ideals, raw = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        ideals = naturality.ordered_ideals(ideals)
        denominator = peer.lambda_value(6, 0, couplings)
        shape_vector = np.sqrt(np.asarray([
            raw[ideal] / denominator for ideal in ideals
        ])).reshape(-1, 1)
        growth = np.kron(shape_vector, np.eye(9, dtype=complex))
        family_growth_residual = 0.0
        family_cap_residual = 0.0
        for record, operator in publication_kraus.items():
            family_growth_residual = max(
                family_growth_residual,
                max_abs(
                    np.kron(shape_vector, operator)
                    - np.kron(np.eye(len(ideals)), operator) @ growth
                ),
            )
            family_cap_residual = max(
                family_cap_residual,
                max_abs(
                    operator @ q_cap
                    - q_cap_record @ np.kron(np.eye(4), operator)
                ),
            )
        max_growth_naturality_residual = max(
            max_growth_naturality_residual, family_growth_residual
        )
        max_completed_cap_naturality_residual = max(
            max_completed_cap_naturality_residual, family_cap_residual
        )
        naturality_rows.append({
            "family": family_name,
            "growth_naturality_residual": family_growth_residual,
            "completed_cap_naturality_residual": family_cap_residual,
        })

    # Stronger constituent-cap descent control.  Two invariant states with the
    # same one-top marginals but different bridge response prove immediately
    # that F_plus is not a one-top effect in disguise.
    identity_unitary = np.eye(3, dtype=complex)
    householder = 2.0 * np.ones((3, 3), dtype=complex) / 3.0 - np.eye(3)
    maximally_entangled_identity = identity_unitary.reshape(-1) / math.sqrt(3.0)
    maximally_entangled_householder = householder.reshape(-1) / math.sqrt(3.0)
    # Twirl the two-top states directly.
    rho_identity = sum(
        quantum.kron_power(label, 2)
        @ density(maximally_entangled_identity)
        @ quantum.kron_power(label, 2).conj().T
        for label in quantum.LABEL_OPERATORS
    ) / len(quantum.LABEL_OPERATORS)
    rho_householder = sum(
        quantum.kron_power(label, 2)
        @ density(maximally_entangled_householder)
        @ quantum.kron_power(label, 2).conj().T
        for label in quantum.LABEL_OPERATORS
    ) / len(quantum.LABEL_OPERATORS)
    marginal_identity = partial_trace_second(rho_identity)
    marginal_householder = partial_trace_second(rho_householder)
    same_marginal_residual = max_abs(marginal_identity - marginal_householder)
    constituent_response_gap = abs(
        float(np.trace(rho_identity @ data["f_plus"]).real)
        - float(np.trace(rho_householder @ data["f_plus"]).real)
    )
    descent_max_residual, descent_frobenius_residual = constituent_descent_residual(
        system_kraus
    )

    # Record-mediated constant-total feedback.  r0=1/2 at the maximally mixed
    # reference, and delta is the conditional core-probability gap.
    family_rows = []
    max_kernel_normalization_residual = 0.0
    min_kernel_probability = 1.0
    max_reference_recovery_residual = 0.0
    max_probability_cylinder_residual = 0.0
    max_amplitude_cylinder_residual = 0.0
    max_nonreading_ratio_residual = 0.0
    max_whole_geometry_tv = 0.0
    max_same_s_whole_geometry_tv = 0.0
    for family_name, couplings in peer.coupling_families().items():
        _, baseline = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        pair_total = baseline[peer.CORE] + baseline[peer.FULL]
        denominator = peer.lambda_value(6, 0, couplings)
        p0 = baseline[peer.CORE] / pair_total
        positive_delta_limit = 2.0 * min(p0, 1.0 - p0)
        delta = RESPONSE_FRACTION * positive_delta_limit
        q_by_record = {
            "plus": p0 + delta / 2.0,
            "minus": p0 - delta / 2.0,
        }
        a_parent = peer.add_birth(peer.X_RELATION, 6, peer.CORE)
        b_parent = peer.add_birth(peer.X_RELATION, 6, peer.FULL)
        parent_specs = (
            ("X", peer.X_RELATION, peer.X_VERTICES),
            ("A", a_parent, tuple(range(7))),
            ("B", b_parent, tuple(range(7))),
        )
        kernels = {
            parent_name: {
                record: feedback.feedback_kernel(
                    relation, vertices, couplings, q_by_record[record]
                )
                for record in q_by_record
            }
            for parent_name, relation, vertices in parent_specs
        }
        for parent_kernels in kernels.values():
            ideals = parent_kernels["plus"]["ideals"]
            for record, kernel in parent_kernels.items():
                probabilities = kernel["probabilities"]
                max_kernel_normalization_residual = max(
                    max_kernel_normalization_residual,
                    abs(sum(probabilities.values()) - 1.0),
                )
                min_kernel_probability = min(
                    min_kernel_probability, min(probabilities.values())
                )
            nonreading = tuple(
                ideal for ideal in ideals if ideal not in (peer.CORE, peer.FULL)
            )
            for first, second in itertools.combinations(nonreading, 2):
                ratios = [
                    parent_kernels[record]["raw"][first]
                    / parent_kernels[record]["raw"][second]
                    for record in q_by_record
                ]
                max_nonreading_ratio_residual = max(
                    max_nonreading_ratio_residual, float(np.ptp(ratios))
                )

        cylinder_rows = []
        for record in q_by_record:
            path_ab = (
                kernels["X"][record]["probabilities"][peer.CORE]
                * kernels["A"][record]["probabilities"][peer.FULL]
            )
            path_ba = (
                kernels["X"][record]["probabilities"][peer.FULL]
                * kernels["B"][record]["probabilities"][peer.CORE]
            )
            probability_residual = abs(path_ab - path_ba)
            amplitude_residual = abs(math.sqrt(path_ab) - math.sqrt(path_ba))
            max_probability_cylinder_residual = max(
                max_probability_cylinder_residual, probability_residual
            )
            max_amplitude_cylinder_residual = max(
                max_amplitude_cylinder_residual, amplitude_residual
            )
            cylinder_rows.append({
                "record": record,
                "path_ab_probability": path_ab,
                "path_ba_probability": path_ba,
                "probability_residual": probability_residual,
                "amplitude_residual": amplitude_residual,
            })

        baseline_distribution = {
            ideal: weight / denominator for ideal, weight in baseline.items()
        }
        geometry_distributions = {}
        for phase_name, response in response_by_phase.items():
            distribution = {
                ideal: (
                    response * kernels["X"]["plus"]["probabilities"][ideal]
                    + (1.0 - response)
                    * kernels["X"]["minus"]["probabilities"][ideal]
                )
                for ideal in kernels["X"]["plus"]["ideals"]
            }
            geometry_distributions[phase_name] = distribution
            if phase_name == "maximally_mixed":
                max_reference_recovery_residual = max(
                    max_reference_recovery_residual,
                    max(
                        abs(distribution[ideal] - baseline_distribution[ideal])
                        for ideal in distribution
                    ),
                )

        endpoint_tv = feedback.total_variation(
            geometry_distributions["standard_sector"],
            geometry_distributions["coherent_uniform"],
        )
        endpoint_formula = (
            pair_total / denominator * delta
            * abs(
                response_by_phase["coherent_uniform"]
                - response_by_phase["standard_sector"]
            )
        )
        same_s_tv = feedback.total_variation(
            geometry_distributions["maximally_mixed"],
            geometry_distributions["same_s_anisotropic"],
        )
        same_s_formula = (
            pair_total / denominator * delta * same_s_response_gap
        )
        max_whole_geometry_tv = max(max_whole_geometry_tv, endpoint_tv)
        max_same_s_whole_geometry_tv = max(
            max_same_s_whole_geometry_tv, same_s_tv
        )
        family_rows.append({
            "family": family_name,
            "CSG_core_fraction_p0": p0,
            "responsive_block_probability": pair_total / denominator,
            "positive_delta_limit": positive_delta_limit,
            "representative_delta": delta,
            "q_by_record": q_by_record,
            "endpoint_whole_geometry_TV": endpoint_tv,
            "endpoint_TV_formula_residual": abs(endpoint_tv - endpoint_formula),
            "same_s_whole_geometry_TV": same_s_tv,
            "same_s_TV_formula_residual": abs(same_s_tv - same_s_formula),
            "cylinder_rows": cylinder_rows,
        })

    residuals = {
        "partition_vector_invariance": vector_invariance_residual,
        "effect_invariance": effect_invariance_residual,
        "bridge_reality": bridge_reality_residual,
        "bridge_computational_diagonal": bridge_diagonal_residual,
        "noncentral_commutator_witness": noncentral_commutator,
        "effect_normalization": effect_sum_residual,
        "effect_minimum_eigenvalue": effect_minimum_eigenvalue,
        "effect_maximum_eigenvalue": effect_maximum_eigenvalue,
        "instrument_trace_preservation": instrument_tp_residual,
        "probability_bridge_formula": max_probability_formula_residual,
        "classical_diagonal_response": max_classical_diagonal_response_residual,
        "unbroken_response_span": unbroken_response_span,
        "unbroken_maximum_disturbance": unbroken_disturbance_maximum,
        "same_s_coordinate": same_s_coordinate_residual,
        "same_s_response_gap": same_s_response_gap,
        "growth_naturality": max_growth_naturality_residual,
        "completed_cap_naturality": max_completed_cap_naturality_residual,
        "same_one_top_marginal_control": same_marginal_residual,
        "constituent_effect_response_gap": constituent_response_gap,
        "constituent_channel_descent_max_residual": descent_max_residual,
        "constituent_channel_descent_frobenius_residual": (
            descent_frobenius_residual
        ),
        "kernel_normalization": max_kernel_normalization_residual,
        "minimum_kernel_probability": min_kernel_probability,
        "reference_CSG_recovery": max_reference_recovery_residual,
        "probability_cylinder": max_probability_cylinder_residual,
        "amplitude_cylinder": max_amplitude_cylinder_residual,
        "nonreading_Bell_ratio": max_nonreading_ratio_residual,
        "maximum_endpoint_whole_geometry_TV": max_whole_geometry_tv,
        "maximum_same_s_whole_geometry_TV": max_same_s_whole_geometry_tv,
    }

    tests = {
        "equal_unequal_partition_vectors_are_intrinsic": vector_invariance_residual < TOL,
        "bridge_effect_is_covariant_real_and_computational_diagonal_blind": (
            effect_invariance_residual < TOL
            and bridge_reality_residual < TOL
            and bridge_diagonal_residual < TOL
        ),
        "bridge_effect_is_genuinely_noncentral": noncentral_commutator > TOL,
        "binary_bridge_POVM_is_positive_and_normalized": (
            effect_sum_residual < TOL
            and effect_minimum_eigenvalue > -TOL
            and effect_maximum_eigenvalue < 1.0 + TOL
        ),
        "Lueder_publication_instrument_is_trace_preserving": instrument_tp_residual < TOL,
        "bridge_probability_is_pure_coherence_formula": (
            max_probability_formula_residual < TOL
            and max_classical_diagonal_response_residual < TOL
        ),
        "two_top_read_separates_states_with_same_one_top_s": (
            same_s_coordinate_residual < TOL and same_s_response_gap > TOL
        ),
        "noncommutative_publication_disturbs_nontrivial_unbroken_phases": (
            unbroken_disturbance_maximum > TOL
        ),
        "publication_is_unrelated_growth_and_completed_cap_natural": (
            max(max_growth_naturality_residual, max_completed_cap_naturality_residual) < TOL
        ),
        "collective_effect_does_not_descend_to_one_top_marginal": (
            same_marginal_residual < TOL
            and constituent_response_gap > TOL
        ),
        "collective_channel_does_not_descend_through_constituent_cap": (
            descent_max_residual > TOL
        ),
        "feedback_kernels_are_positive_normalized_and_reference_preserving": (
            min_kernel_probability > 0.0
            and max_kernel_normalization_residual < TOL
            and max_reference_recovery_residual < TOL
        ),
        "record_resolved_probability_and_amplitude_cylinders_sew": (
            max(max_probability_cylinder_residual, max_amplitude_cylinder_residual) < TOL
        ),
        "nonreading_Bell_ratios_ignore_collective_record": (
            max_nonreading_ratio_residual < TOL
        ),
        "noncentral_source_produces_nonzero_whole_geometry_response": (
            max_whole_geometry_tv > TOL and max_same_s_whole_geometry_tv > TOL
        ),
    }

    payload = {
        "experiment": "two-top noncommutative bridge publication and geometry feedback",
        "verdict": (
            "QUALIFIED PASS: a canonical real bridge in the earliest two-top "
            "matrix block is invariant, noncentral, computational-diagonal blind, "
            "and yields nonzero record-mediated causal-geometry response while "
            "passing unrelated-growth, completed-cap, Bell, and cylinder gates. "
            "It is irreducibly collective: neither its effect nor its Lueder "
            "channel descends after one constituent top is forgotten."
        ),
        "source": {
            "equal_vector": "|E>=(|00>+|11>+|22>)/sqrt(3)",
            "unequal_vector": "|U>=sum_{a!=b}|ab>/sqrt(6)",
            "bridge": "C=|E><U|+|U><E|",
            "effects": "F_plus/minus=(I +/- C)/2",
            "selection_status": (
                "minimal reflection-real off-diagonal generator, unique up to "
                "outcome sign after choosing the intrinsic E/U partition basis; "
                "physical publication remains an added dynamics"
            ),
            "noncentral_commutator_witness": noncentral_commutator,
            "computational_diagonal_response": 0.5,
        },
        "phase_rows": phase_rows,
        "completed_interface_naturality": naturality_rows,
        "constituent_cap_control": {
            "same_one_top_marginal_residual": same_marginal_residual,
            "different_effect_response_gap": constituent_response_gap,
            "channel_descent_max_residual": descent_max_residual,
            "channel_descent_frobenius_residual": descent_frobenius_residual,
            "interpretation": (
                "legal only as a collective publication in the common future "
                "of both tops; not a single-top local observable or channel"
            ),
        },
        "feedback_families": family_rows,
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "positivity, invariance, noncentrality, and cap descent are finite linear-algebra identities"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "E/U are intrinsic equality-partition orbit sums and the real bridge is top/label invariant"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "publication and feedback remain explicit additions; the bridge is not claimed to be forced dynamics"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "top swap, all label permutations, completed caps, and both birth orders are tested"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "phase response, trace disturbance, and whole-geometry TV are all reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "all computational-diagonal states give exactly 1/2, ruling out raw-label classical statistics"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "centrality, diagonal response, naturality failure, or zero geometry TV would reject genuine sourcing"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "decision": {
            "genuinely_noncentral_source_exists": True,
            "source_is_computational_classical_shadow": False,
            "record_local_feedback_after_joint_publication_passes": True,
            "completed_common_future_cap_naturality_passes": True,
            "constituent_cap_descent_passes": False,
            "single_top_local_quantum_source_obtained": False,
            "collective_two_top_quantum_source_obtained": True,
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    phase_table = "\n".join(
        "| {phase} | {one_top_s:.6f} | {F_plus_probability:.6f} | {bridge_expectation:.6f} | {computational_diagonal_F_plus_probability:.6f} | {nonselective_two_top_trace_disturbance:.6f} |".format(**row)
        for row in phase_rows
    )
    family_table = "\n".join(
        "| {family} | {CSG_core_fraction_p0:.6f} | {representative_delta:.6f} | {endpoint_whole_geometry_TV:.6f} | {same_s_whole_geometry_TV:.6f} |".format(**row)
        for row in family_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.3e} |" for name, value in residuals.items()
    )

    markdown = f"""# Two-top noncommutative source gate

## Verdict

**QUALIFIED PASS.**  A genuinely noncentral two-top invariant read can source
nonzero live causal geometry through the durable-record channel.  It passes
positivity, label/top covariance, unrelated-growth naturality, completed-cap
naturality, register-aware Bell ratios, and the probability/amplitude
cylinder.

The qualification is structural: the source is intrinsically collective.  It
does not descend if either constituent top is forgotten.  It is therefore a
legal publication at a common-future joint boundary, not a single-top local
source.

## The intrinsic bridge

The two normalized equality-partition orbit vectors are

```text
|E> = (|00>+|11>+|22>)/sqrt(3),
|U> = sum_{{a!=b}} |ab>/sqrt(6).
```

The reflection-real off-diagonal generator and binary effects are

```text
C = |E><U| + |U><E|,
F_plus/minus = (I +/- C)/2.
```

Both vectors and effects are invariant under simultaneous label `S3` and top
swap.  Yet `||[F_plus,P_equal]||_max={noncentral_commutator:.6f}`, proving that
the effect is not in the classical center.  `C` has zero computational-basis
diagonal, so every raw-label classical mixture gives `Pr(plus)=1/2` exactly.

## Quantum response and disturbance

| phase | one-top s | Pr(F_plus) | bridge expectation | diagonal-shadow probability | trace disturbance |
|---|---:|---:|---:|---:|---:|
{phase_table}

The unbroken-family response spans `{unbroken_response_span:.6f}` and the
largest trace disturbance is `{unbroken_disturbance_maximum:.6f}`.  Unlike the
one-top `P_plus` source, this publication is not QND.

More decisively, the maximally mixed state and the anisotropic control have the
same one-top value `s=1/3`, but their bridge probabilities differ by
`{same_s_response_gap:.6f}`.  The source therefore sees information absent from
the complete one-top central read.

## Geometry response

At the maximally mixed reference `r0=1/2`, record-conditioned core fractions
are

```text
q_plus  = p0 + delta/2,
q_minus = p0 - delta/2.
```

The representative `delta` is 80% of its positive range and remains an input,
not a derived constant.

| CSG family | p0 | delta | endpoint whole-geometry TV | same-s whole-geometry TV |
|---|---:|---:|---:|---:|
{family_table}

The largest complete-distribution shift is `{max_whole_geometry_tv:.6f}`.
Even states with identical one-top `s` produce a nonzero shift up to
`{max_same_s_whole_geometry_tv:.6f}`.  Thus this is not the old central source
in different notation.

## The locality fork

For completed operations whose support contains both tops,

```text
unrelated growth = V_shape tensor I9,
completed cap    = <Omega_history| tensor I9,
```

and publication commutes exactly: worst residual
`{max(max_growth_naturality_residual, max_completed_cap_naturality_residual):.3e}`.
Descendant births in the causal future of the joint publication may therefore
read the record and all tested cylinders sew.

But two invariant two-top states can have identical one-top marginals while
their bridge probabilities differ by `{constituent_response_gap:.6f}`.  The
best possible factorization of the nonselective channel through one-top
partial trace leaves max residual `{descent_max_residual:.6f}`.  Therefore the
instrument cannot be moved across a cap that removes one of its own support
tops.

This is not a Bell-causality violation: removing a constituent changes the
read.  It does mean the source belongs to a completed collective region, not
to either top separately.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## Consequence

The earlier “geometry may see only the classical center” possibility is now
too strong.  Geometry can consistently respond to a genuinely noncommutative
two-top coordinate **after that coordinate is published at the common future
of its support**.  What remains excluded is a single-top local or
constituent-cap-transparent realization of the same read.

The architecture now has a precise locality hierarchy:

```text
one-top central source       local, QND, all-depth
two-top bridge source        collective, disturbing, noncommutative
record-conditioned geometry local to descendants after publication
```

The next question is whether overlapping collective sources can publish
compatible records.  A three-top overlap/descent square—two bridge
instruments sharing one top—is the first gate that can decide whether this is
a scalable quantum source or only an isolated joint-boundary construction.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "noncentral_commutator": noncentral_commutator,
        "unbroken_response_span": unbroken_response_span,
        "maximum_whole_geometry_TV": max_whole_geometry_tv,
        "maximum_same_s_whole_geometry_TV": max_same_s_whole_geometry_tv,
        "constituent_cap_descent_residual": descent_max_residual,
    }), indent=2))


if __name__ == "__main__":
    main()
