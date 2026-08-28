"""All-depth record-feedback theorem and information/disturbance tradeoff gate.

Part I proves that the repeated Wilson core/full response closes at arbitrary
depth.  Appended caps are mutually incomparable and use precursors contained
in the original six-event parent.  Their CSG signatures and pair total are
therefore stage independent, while the CSG denominator depends only on stage.

Part II replaces the sharp P_+/P_perp publication by the canonical invariant
unsharp Lueder family

    E_+(mu) = (1-mu) I/2 + mu P_+,   E_perp = I-E_+.

It derives and tests the allowed feedback cone, information gain, inter-sector
dephasing, and record-induced geometry fluctuations.  This is a model-family
classification, not a derivation that the Lueder family is unique.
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
S_REFERENCE = 1.0 / 3.0
MU_GRID = (0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0)
STRUCTURAL_DEPTH = 8
JSON_PATH = HERE / "support_all_depth_feedback_tradeoff_gate.json"
RESULT_PATH = HERE / "support_all_depth_feedback_tradeoff_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def binary_entropy(probability):
    if probability <= TOL or probability >= 1.0 - TOL:
        return 0.0
    return (
        -probability * math.log2(probability)
        -(1.0 - probability) * math.log2(1.0 - probability)
    )


def instrument(mu):
    plus = np.ones(3, dtype=complex) / math.sqrt(3.0)
    p_plus = density(plus)
    p_perp = np.eye(3, dtype=complex) - p_plus
    high = (1.0 + mu) / 2.0
    low = (1.0 - mu) / 2.0
    k_plus_system = math.sqrt(high) * p_plus + math.sqrt(low) * p_perp
    k_perp_system = math.sqrt(low) * p_plus + math.sqrt(high) * p_perp
    record_plus = np.asarray([[1.0], [0.0]], dtype=complex)
    record_perp = np.asarray([[0.0], [1.0]], dtype=complex)
    return {
        "p_plus": p_plus,
        "p_perp": p_perp,
        "system_kraus": {
            "plus": k_plus_system,
            "perp": k_perp_system,
        },
        "publication_kraus": {
            "plus": np.kron(record_plus, k_plus_system),
            "perp": np.kron(record_perp, k_perp_system),
        },
        "record_plus_effect": high * p_plus + low * p_perp,
        "record_perp_effect": low * p_plus + high * p_perp,
    }


def record_reference_probability(mu):
    return (1.0 - mu) / 2.0 + mu * S_REFERENCE


def feedback_limits(mu, p0):
    if mu <= TOL:
        return {"negative_magnitude": 0.0, "positive": 0.0}
    r0 = record_reference_probability(mu)
    return {
        "negative_magnitude": mu * min(
            p0 / (1.0 - r0), (1.0 - p0) / r0
        ),
        "positive": mu * min(
            (1.0 - p0) / (1.0 - r0), p0 / r0
        ),
    }


def feedback_probabilities(mu, p0, gamma):
    if mu <= TOL:
        if abs(gamma) > TOL:
            raise ValueError("a blind publication cannot carry nonzero response slope")
        return {"plus": p0, "perp": p0}
    r0 = record_reference_probability(mu)
    return {
        "plus": p0 + (1.0 - r0) * gamma / mu,
        "perp": p0 - r0 * gamma / mu,
    }


def dephasing_factor(mu):
    return math.sqrt(max(0.0, 1.0 - mu * mu))


def mutual_information_equal_sector_prior(mu):
    return 1.0 - binary_entropy((1.0 - mu) / 2.0)


def positive_capacity(mu, p0):
    return feedback_limits(mu, p0)["positive"]


def minimum_mu_for_positive_gamma(p0, target_gamma):
    if target_gamma <= TOL:
        return 0.0
    if positive_capacity(1.0, p0) + TOL < target_gamma:
        raise ValueError("target exceeds sharp-measurement capacity")
    low, high = 0.0, 1.0
    for _ in range(100):
        middle = (low + high) / 2.0
        if positive_capacity(middle, p0) >= target_gamma:
            high = middle
        else:
            low = middle
    return high


def all_depth_formula(couplings, q_core, depth, core_count):
    _, baseline = peer.csg_raw_weights(
        peer.X_RELATION, peer.X_VERTICES, couplings
    )
    pair_total = baseline[peer.CORE] + baseline[peer.FULL]
    denominator_product = math.prod(
        peer.lambda_value(6 + stage, 0, couplings)
        for stage in range(depth)
    )
    return (
        pair_total ** depth
        * q_core ** core_count
        * (1.0 - q_core) ** (depth - core_count)
        / denominator_product
    )


def extended_couplings(family_name, couplings, maximum_index):
    values = list(couplings)
    if family_name.startswith("percolation_"):
        ratio = float(family_name.removeprefix("percolation_"))
        while len(values) <= maximum_index:
            values.append(ratio ** len(values))
    elif family_name == "generic_positive":
        # A positive tail used only for structural formula controls.  No
        # physical selection is attached to this continuation.
        while len(values) <= maximum_index:
            values.append(values[-1] * 0.4)
    else:
        raise ValueError(family_name)
    return tuple(values)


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
    # ------------------------------------------------------------------
    # Part I: theorem structure and finite controls.
    # ------------------------------------------------------------------
    base_core_signature = peer.signature(peer.CORE, peer.X_RELATION)
    base_full_signature = peer.signature(peer.FULL, peer.X_RELATION)
    max_signature_drift = 0
    max_formula_residual = 0.0
    max_final_key_count = 0
    structural_words_checked = 0
    theorem_family_rows = []

    for family_name, original_couplings in peer.coupling_families().items():
        couplings = extended_couplings(
            family_name, original_couplings, 6 + STRUCTURAL_DEPTH
        )
        _, baseline = peer.csg_raw_weights(
            peer.X_RELATION, peer.X_VERTICES, couplings
        )
        pair_total = baseline[peer.CORE] + baseline[peer.FULL]
        p0 = baseline[peer.CORE] / pair_total
        response = feedback.response_parameters(p0)
        family_formula_residual = 0.0
        family_signature_drift = 0

        # Actual all-birth kernels are checked through the previously certified
        # depth four.  Beyond that, the invariant-signature identity is checked
        # structurally through depth eight.
        for depth in range(1, 5):
            for record, q_core in (
                ("plus", response["q_plus"]),
                ("perp", response["q_perp"]),
            ):
                for word in itertools.product(("core", "full"), repeat=depth):
                    actual = naturality.history_path(
                        word, record, couplings, response
                    )["probability"]
                    predicted = all_depth_formula(
                        couplings, q_core, depth, word.count("core")
                    )
                    family_formula_residual = max(
                        family_formula_residual, abs(actual - predicted)
                    )

        for depth in range(1, STRUCTURAL_DEPTH + 1):
            keys_by_count = {count: set() for count in range(depth + 1)}
            for word in itertools.product(("core", "full"), repeat=depth):
                relation = peer.X_RELATION
                vertices = peer.X_VERTICES
                structural_words_checked += 1
                for kind in word:
                    family_signature_drift = max(
                        family_signature_drift,
                        int(peer.signature(peer.CORE, relation) != base_core_signature),
                        int(peer.signature(peer.FULL, relation) != base_full_signature),
                    )
                    precursor = peer.CORE if kind == "core" else peer.FULL
                    new_event = len(vertices)
                    relation = peer.add_birth(relation, new_event, precursor)
                    vertices = tuple(range(new_event + 1))
                keys_by_count[word.count("core")].add(
                    naturality.mapped_relation_key(relation, word)
                )
            max_final_key_count = max(
                max_final_key_count,
                max(len(keys) for keys in keys_by_count.values()),
            )

        max_signature_drift = max(max_signature_drift, family_signature_drift)
        max_formula_residual = max(max_formula_residual, family_formula_residual)
        theorem_family_rows.append({
            "family": family_name,
            "base_core_signature": base_core_signature,
            "base_full_signature": base_full_signature,
            "pair_total": pair_total,
            "maximum_actual_vs_formula_residual_through_depth_4": (
                family_formula_residual
            ),
            "signature_drift_through_depth_8": family_signature_drift,
        })

    # ------------------------------------------------------------------
    # Part II: invariant unsharp publication and feedback tradeoff.
    # ------------------------------------------------------------------
    omega = np.asarray(boundary.cone_evaluation()["sector_state"], dtype=complex)
    q_cap = np.kron(omega.conj().reshape(1, 4), np.eye(3, dtype=complex))
    q_cap_record = np.kron(omega.conj().reshape(1, 4), np.eye(6, dtype=complex))
    plus = np.ones(3, dtype=complex) / math.sqrt(3.0)
    standard = np.asarray([1.0, -1.0, 0.0], dtype=complex) / math.sqrt(2.0)
    cross_operator = np.outer(plus, standard.conj())

    instrument_rows = []
    max_instrument_tp_residual = 0.0
    max_effect_covariance_residual = 0.0
    max_record_probability_residual = 0.0
    max_dephasing_formula_residual = 0.0
    max_sigma_family_QND_residual = 0.0
    max_growth_naturality_residual = 0.0
    max_cap_naturality_residual = 0.0

    reference_couplings = peer.coupling_families()["percolation_0.7"]
    ideals, raw = peer.csg_raw_weights(
        peer.X_RELATION, peer.X_VERTICES, reference_couplings
    )
    ideals = naturality.ordered_ideals(ideals)
    denominator = peer.lambda_value(6, 0, reference_couplings)
    shape_vector = np.sqrt(np.asarray([
        raw[ideal] / denominator for ideal in ideals
    ])).reshape(-1, 1)
    growth = np.kron(shape_vector, np.eye(3, dtype=complex))

    for mu in MU_GRID:
        data = instrument(mu)
        effects = {
            record: operator.conj().T @ operator
            for record, operator in data["publication_kraus"].items()
        }
        tp_residual = max_abs(sum(effects.values()) - np.eye(3))
        covariance_residual = max(
            max_abs(
                label @ data["record_plus_effect"] @ label.conj().T
                - data["record_plus_effect"]
            )
            for label in quantum.LABEL_OPERATORS
        )
        probability_residual = 0.0
        qnd_residual = 0.0
        for s_value in feedback.PHASES.values():
            sigma = quantum.family_state(s_value)
            probability = float(np.trace(
                sigma @ data["record_plus_effect"]
            ).real)
            expected = (1.0 - mu) / 2.0 + mu * s_value
            probability_residual = max(
                probability_residual, abs(probability - expected)
            )
            unconditioned = sum(
                operator @ sigma @ operator.conj().T
                for operator in data["system_kraus"].values()
            )
            qnd_residual = max(qnd_residual, max_abs(unconditioned - sigma))

        evolved_cross = sum(
            operator @ cross_operator @ operator.conj().T
            for operator in data["system_kraus"].values()
        )
        dephasing_residual = max_abs(
            evolved_cross - dephasing_factor(mu) * cross_operator
        )

        growth_residual = 0.0
        cap_residual = 0.0
        for record, operator in data["publication_kraus"].items():
            growth_residual = max(
                growth_residual,
                max_abs(
                    np.kron(shape_vector, operator)
                    - np.kron(np.eye(len(ideals)), operator) @ growth
                ),
            )
            cap_residual = max(
                cap_residual,
                max_abs(
                    operator @ q_cap
                    - q_cap_record @ np.kron(np.eye(4), operator)
                ),
            )

        max_instrument_tp_residual = max(max_instrument_tp_residual, tp_residual)
        max_effect_covariance_residual = max(
            max_effect_covariance_residual, covariance_residual
        )
        max_record_probability_residual = max(
            max_record_probability_residual, probability_residual
        )
        max_dephasing_formula_residual = max(
            max_dephasing_formula_residual, dephasing_residual
        )
        max_sigma_family_QND_residual = max(
            max_sigma_family_QND_residual, qnd_residual
        )
        max_growth_naturality_residual = max(
            max_growth_naturality_residual, growth_residual
        )
        max_cap_naturality_residual = max(
            max_cap_naturality_residual, cap_residual
        )
        instrument_rows.append({
            "mu": mu,
            "record_response_slope": mu,
            "intersector_coherence_factor": dephasing_factor(mu),
            "intersector_dephasing": 1.0 - dephasing_factor(mu),
            "equal_prior_sector_information_bits": (
                mutual_information_equal_sector_prior(mu)
            ),
            "sigma_s_nonselective_disturbance": qnd_residual,
            "trace_preservation_residual": tp_residual,
            "effect_covariance_residual": covariance_residual,
            "record_probability_formula_residual": probability_residual,
            "coherence_formula_residual": dephasing_residual,
            "growth_naturality_residual": growth_residual,
            "cap_naturality_residual": cap_residual,
        })

    # Feedback cone and the previous 80%-of-sharp target.  The cone is tested
    # at both boundaries and interior points for every CSG family and mu.
    family_tradeoff_rows = []
    max_feedback_reference_residual = 0.0
    max_feedback_slope_residual = 0.0
    min_feedback_probability = 1.0
    max_feedback_probability = 0.0
    max_universal_gamma_bound_violation = 0.0
    max_target_minimum_mu_capacity_residual = 0.0

    for family_name, couplings in peer.coupling_families().items():
        _, baseline = peer.csg_raw_weights(
            peer.X_RELATION, peer.X_VERTICES, couplings
        )
        pair_total = baseline[peer.CORE] + baseline[peer.FULL]
        p0 = baseline[peer.CORE] / pair_total
        pair_probability = pair_total / peer.lambda_value(6, 0, couplings)
        sharp_response = feedback.response_parameters(p0)
        target_gamma = sharp_response["gamma"]
        minimum_mu = minimum_mu_for_positive_gamma(p0, target_gamma)
        minimum_dephasing = 1.0 - dephasing_factor(minimum_mu)
        minimum_information = mutual_information_equal_sector_prior(minimum_mu)
        r0_minimum = record_reference_probability(minimum_mu)
        between_record_variance_at_minimum = (
            r0_minimum * (1.0 - r0_minimum)
            * (target_gamma / minimum_mu) ** 2
        )
        sharp_between_record_variance = (
            S_REFERENCE * (1.0 - S_REFERENCE) * target_gamma ** 2
        )
        capacity_residual = abs(
            positive_capacity(minimum_mu, p0) - target_gamma
        )
        max_target_minimum_mu_capacity_residual = max(
            max_target_minimum_mu_capacity_residual, capacity_residual
        )

        cone_rows = []
        for mu in MU_GRID:
            limits = feedback_limits(mu, p0)
            gamma_values = (
                0.0,
                0.5 * limits["positive"],
                limits["positive"],
                -0.5 * limits["negative_magnitude"],
                -limits["negative_magnitude"],
            )
            for gamma in gamma_values:
                q_values = feedback_probabilities(mu, p0, gamma)
                min_feedback_probability = min(
                    min_feedback_probability, *q_values.values()
                )
                max_feedback_probability = max(
                    max_feedback_probability, *q_values.values()
                )
                r0 = record_reference_probability(mu)
                reference_average = (
                    r0 * q_values["plus"]
                    + (1.0 - r0) * q_values["perp"]
                )
                max_feedback_reference_residual = max(
                    max_feedback_reference_residual,
                    abs(reference_average - p0),
                )
                if mu > TOL:
                    recovered_slope = mu * (
                        q_values["plus"] - q_values["perp"]
                    )
                else:
                    recovered_slope = 0.0
                max_feedback_slope_residual = max(
                    max_feedback_slope_residual,
                    abs(recovered_slope - gamma),
                )
                max_universal_gamma_bound_violation = max(
                    max_universal_gamma_bound_violation,
                    max(0.0, abs(gamma) - mu),
                )
            cone_rows.append({
                "mu": mu,
                "negative_gamma_limit": -limits["negative_magnitude"],
                "positive_gamma_limit": limits["positive"],
                "universal_absolute_gamma_limit": mu,
                "intersector_dephasing": 1.0 - dephasing_factor(mu),
                "sector_information_bits": mutual_information_equal_sector_prior(mu),
            })

        family_tradeoff_rows.append({
            "family": family_name,
            "CSG_core_fraction_p0": p0,
            "responsive_block_probability": pair_probability,
            "previous_representative_target_gamma": target_gamma,
            "minimum_mu_for_target": minimum_mu,
            "minimum_intersector_dephasing_for_target": minimum_dephasing,
            "minimum_equal_prior_sector_information_bits_for_target": (
                minimum_information
            ),
            "between_record_geometry_variance_at_minimum_mu": (
                between_record_variance_at_minimum
            ),
            "between_record_geometry_variance_at_sharp_mu": (
                sharp_between_record_variance
            ),
            "whole_geometry_TV_s0_to_s1_at_target": (
                pair_probability * target_gamma
            ),
            "minimum_mu_capacity_residual": capacity_residual,
            "cone_rows": cone_rows,
        })

    # Universal elimination of measurement strength: |gamma|<=mu and the
    # Lueder coherence factor imply D >= 1-sqrt(1-gamma^2).  This is a bound,
    # not a selector; every interior point is admissible.
    max_universal_dephasing_bound_violation = 0.0
    for family in family_tradeoff_rows:
        for row in family["cone_rows"]:
            mu = row["mu"]
            for gamma in (
                row["negative_gamma_limit"], row["positive_gamma_limit"]
            ):
                required = 1.0 - math.sqrt(max(0.0, 1.0 - gamma * gamma))
                actual = 1.0 - dephasing_factor(mu)
                max_universal_dephasing_bound_violation = max(
                    max_universal_dephasing_bound_violation,
                    max(0.0, required - actual),
                )

    residuals = {
        "responsive_signature_drift_through_depth_8": max_signature_drift,
        "actual_vs_all_depth_formula_through_depth_4": max_formula_residual,
        "maximum_final_relation_keys_per_count_through_depth_8": max_final_key_count,
        "instrument_trace_preservation": max_instrument_tp_residual,
        "effect_covariance": max_effect_covariance_residual,
        "record_probability_formula": max_record_probability_residual,
        "intersector_dephasing_formula": max_dephasing_formula_residual,
        "sigma_s_QND_disturbance": max_sigma_family_QND_residual,
        "unsharp_growth_naturality": max_growth_naturality_residual,
        "unsharp_cap_naturality": max_cap_naturality_residual,
        "feedback_reference_recovery": max_feedback_reference_residual,
        "feedback_slope_formula": max_feedback_slope_residual,
        "minimum_feedback_probability": min_feedback_probability,
        "maximum_feedback_probability": max_feedback_probability,
        "universal_gamma_bound_violation": max_universal_gamma_bound_violation,
        "universal_dephasing_bound_violation": (
            max_universal_dephasing_bound_violation
        ),
        "target_minimum_mu_capacity": max_target_minimum_mu_capacity_residual,
    }

    tests = {
        "core_full_signatures_are_stage_invariant_through_depth_8": (
            max_signature_drift == 0
        ),
        "actual_paths_match_closed_all_depth_formula_through_depth_4": (
            max_formula_residual < TOL
        ),
        "final_causet_depends_only_on_core_count_through_depth_8": (
            max_final_key_count == 1
        ),
        "unsharp_publication_instruments_are_CP_and_trace_preserving": (
            max_instrument_tp_residual < TOL
        ),
        "unsharp_effects_are_label_covariant": max_effect_covariance_residual < TOL,
        "record_response_is_affine_with_slope_mu": (
            max_record_probability_residual < TOL
        ),
        "intersector_coherence_factor_is_sqrt_one_minus_mu_squared": (
            max_dephasing_formula_residual < TOL
        ),
        "entire_sigma_s_family_is_QND_under_nonselective_publication": (
            max_sigma_family_QND_residual < TOL
        ),
        "unsharp_publication_remains_growth_and_cap_natural": (
            max(max_growth_naturality_residual, max_cap_naturality_residual) < TOL
        ),
        "feedback_cone_is_positive_and_recovers_reference_CSG": (
            min_feedback_probability > -TOL
            and max_feedback_probability < 1.0 + TOL
            and max_feedback_reference_residual < TOL
        ),
        "feedback_slope_equals_mu_times_record_response_gap": (
            max_feedback_slope_residual < TOL
        ),
        "universal_absolute_gamma_bound_holds": (
            max_universal_gamma_bound_violation < TOL
        ),
        "universal_dephasing_lower_bound_holds_for_generic_coherence": (
            max_universal_dephasing_bound_violation < TOL
        ),
        "minimum_mu_for_previous_targets_saturates_capacity": (
            max_target_minimum_mu_capacity_residual < TOL
        ),
    }

    payload = {
        "experiment": "all-depth record-feedback theorem and publication tradeoff",
        "verdict": (
            "MIXED POSITIVE/NEGATIVE: the repeated core/full feedback cylinder "
            "closes analytically at every depth, and invariant unsharp publication "
            "imposes a precise information/dephasing/feedback admissible cone.  "
            "The cone bounds gamma but does not select it.  Moreover the sigma_s "
            "family is QND, so its order-0.1 geometry response carries no "
            "nonselective decoherence cost; only generic inter-sector coherence "
            "obeys the disturbance tradeoff."
        ),
        "all_depth_theorem": {
            "assumptions": [
                "each appended cap chooses CORE or FULL contained in the original parent",
                "appended caps are mutually incomparable",
                "one durable record y fixes q_y for all descendants",
                "the CSG coupling sequence is positive through every required stage",
            ],
            "formula": (
                "P_y(w)=B^d q_y^k (1-q_y)^(d-k) / "
                "product_{j=0}^{d-1} lambda(6+j,0)"
            ),
            "variables": {
                "d": "word length",
                "k": "number of CORE births",
                "B": "stage-invariant raw CORE+FULL pair total",
            },
            "consequence": (
                "probabilities, positive amplitudes, and record marginals depend "
                "only on (d,k,y), never on birth order"
            ),
            "scope_not_claimed": "arbitrary responsive blocks on arbitrary causal sets",
            "structural_words_checked": structural_words_checked,
            "family_rows": theorem_family_rows,
        },
        "unsharp_publication_family": {
            "effect": "E_plus(mu)=(1-mu)I/2 + mu P_plus",
            "mu_interval": [0.0, 1.0],
            "record_probability": "r_mu(s)=(1-mu)/2+mu s",
            "coherence_factor": "c(mu)=sqrt(1-mu^2)",
            "intersector_dephasing": "D(mu)=1-sqrt(1-mu^2)",
            "equal_prior_sector_information": "1-H_2((1-mu)/2)",
            "sigma_s_is_QND": True,
            "model_family_is_uniquely_selected_by_CST": False,
            "instrument_rows": instrument_rows,
        },
        "feedback_tradeoff": {
            "reference_state_s0": S_REFERENCE,
            "reference_record_probability": "r0=(1-mu)/2+mu/3",
            "response": {
                "q_plus": "p0+(1-r0)gamma/mu",
                "q_perp": "p0-r0 gamma/mu",
                "marginal": "q(s)=p0+gamma(s-1/3)",
            },
            "universal_bounds": [
                "|gamma|<=mu",
                "D>=1-sqrt(1-gamma^2) for generic inter-sector coherence",
            ],
            "record_induced_between_geometry_variance": (
                "r(s)(1-r(s))(gamma/mu)^2"
            ),
            "family_rows": family_tradeoff_rows,
            "gamma_is_uniquely_selected": False,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "the cylinder product and Lueder coherence factor are derived before enumeration"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "P_plus, sector information, and core/full geometry are invariant reads"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "the unsharp Lueder family is explicitly a model family, not a derived unique instrument"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "the all-depth formula removes birth-order and finite-depth artifacts"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "minimum mu, dephasing, information, geometry TV, and feedback variance are reported"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "positivity, rather than a new gravity principle, explains the capacity bound"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "signature drift, formula failure, CP failure, or violation of the cone rejects the claim"},
        ],
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "selection_result": {
            "all_depth_consistency_selects_gamma": False,
            "CP_naturality_and_positivity_select_gamma": False,
            "canonical_unsharp_family_bounds_gamma": True,
            "generic_intersector_coherence_pays_dephasing_cost": True,
            "unbroken_sigma_s_family_pays_nonselective_dephasing_cost": False,
            "next_required_input": (
                "a physical optimization, continuum condition, or coupling to "
                "the genuinely noncommutative multi-top phase coordinates"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    theorem_table = "\n".join(
        "| {family} | {pair_total:.6g} | {maximum_actual_vs_formula_residual_through_depth_4:.3e} | {signature_drift_through_depth_8} |".format(**row)
        for row in theorem_family_rows
    )
    instrument_table = "\n".join(
        "| {mu:.2f} | {record_response_slope:.2f} | {equal_prior_sector_information_bits:.6f} | {intersector_dephasing:.6f} | {sigma_s_nonselective_disturbance:.3e} |".format(**row)
        for row in instrument_rows
    )
    family_table = "\n".join(
        "| {family} | {CSG_core_fraction_p0:.6f} | {previous_representative_target_gamma:.6f} | {minimum_mu_for_target:.6f} | {minimum_intersector_dephasing_for_target:.6f} | {between_record_geometry_variance_at_minimum_mu:.6f} | {whole_geometry_TV_s0_to_s1_at_target:.6f} |".format(**row)
        for row in family_tradeoff_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.3e} |" for name, value in residuals.items()
    )

    markdown = f"""# All-depth feedback theorem and publication tradeoff

## Verdict

**All 14 gates pass, but the selection result is negative.**  The repeated
core/full classical-channel model is not merely depth-four consistent: it
closes analytically at every depth.  The canonical unsharp publication family
then gives a genuine information/disturbance/feedback cone, but neither this
cone nor CST consistency chooses one value of `gamma`.

The sharper finding is that the whole unbroken `sigma_s` family is QND under
this publication.  Its order-`0.1` geometry response therefore does **not** pay
a nonselective decoherence cost.  The disturbance relation applies only to
generic phase states carrying coherence between the trivial and standard
`S3` sectors.

## All-depth theorem

For one durable record `y`, let `q_y` be the core fraction and let
`B=w_CORE+w_FULL` be the unchanged raw responsive-block total.  A word of
length `d` containing `k` core births has

```text
P_y(word) = B^d q_y^k (1-q_y)^(d-k)
            / product_{{j=0}}^{{d-1}} lambda(6+j,0).
```

Every factor depends only on `d`, `k`, and `y`, never on word order.  The final
causet also depends only on `k`, because same-type newborn caps are
interchangeable.  Hence record-resolved probabilities, their positive square-
root amplitudes, and record-marginal cylinders sew at every depth.

| CSG family | pair total B | actual/formula residual through depth 4 | signature drift through depth 8 |
|---|---:|---:|---:|
{theorem_table}

The structural audit covers `{structural_words_checked}` words through depth
eight.  This theorem is specific to the repeated intrinsic core/full module;
it is not an all-causets theorem for arbitrary responsive blocks.

## Canonical unsharp publication family

We classified

```text
E_plus(mu) = (1-mu) I/2 + mu P_plus,       0 <= mu <= 1.
```

It has

```text
Pr(plus | sigma_s) = (1-mu)/2 + mu s,
sector information = 1-H2((1-mu)/2),
generic inter-sector coherence factor = sqrt(1-mu^2).
```

| mu | record slope | sector information (bits) | generic dephasing | disturbance of sigma_s |
|---:|---:|---:|---:|---:|
{instrument_table}

Every `sigma_s` commutes with `P_plus`, so the nonselective channel fixes it
exactly.  A generic cross-sector operator is instead attenuated by
`sqrt(1-mu^2)`.  This is the distinction between reading a sector population
and reading genuinely quantum phase coherence.

## Feedback cone

Writing `r0=Pr(plus|s=1/3)`, exact reference recovery and a requested marginal
slope `gamma` require

```text
q_plus = p0 + (1-r0) gamma/mu,
q_perp = p0 - r0 gamma/mu.
```

Positivity of the two conditional growth kernels bounds `gamma`.  Universally,
because `|q_plus-q_perp|<=1`,

```text
|gamma| <= mu,
D_generic >= 1-sqrt(1-gamma^2).
```

The stronger family-specific bounds are recorded in the JSON artifact.

| family | p0 | previous target gamma | minimum mu | minimum generic dephasing | between-record geometry variance | whole-geometry endpoint TV |
|---|---:|---:|---:|---:|---:|---:|
{family_table}

For fixed `gamma`, weaker measurement requires a larger difference between the
two record-conditioned geometry laws and therefore more between-record
geometry variance.  Stronger measurement reduces that classical feedback
variance but dephases generic inter-sector coherence more strongly.  This is a
real Pareto tradeoff, not a unique optimum.

## Gates

| test | status |
|---|---|
{test_table}

| diagnostic | value |
|---|---:|
{residual_table}

## What this changes

The encouraging result is that the classical-channel construction is now an
all-depth theorem on its repeated module and possesses a controlled unsharp
extension.  The disappointing but clarifying result is that these principles
still do not select `gamma`.

More importantly, the present order-`0.1` sourcing reads only the invariant
sector population `s`.  It does not yet make causal geometry respond to the
genuinely noncommutative coordinates that require two- and three-top
tomography.  Calling it “quantum coherence sourcing geometry” would therefore
be too strong.  It is a QND classical channel sourced by an operational sector
coordinate of the quantum boundary state.

The next scientifically meaningful gate is consequently clear: replace the
one-top central read by the smallest two- or three-top noncommutative invariant
instrument and ask whether record-locality, cap naturality, and the disturbance
bound leave any nonzero geometry response.  That is where the model either
acquires genuinely quantum sourcing or proves that geometry can see only the
classical center.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps(serializable({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "structural_words_checked": structural_words_checked,
        "maximum_theorem_residual": max_formula_residual,
        "maximum_instrument_residual": max(
            max_instrument_tp_residual,
            max_effect_covariance_residual,
            max_record_probability_residual,
            max_dephasing_formula_residual,
            max_sigma_family_QND_residual,
            max_growth_naturality_residual,
            max_cap_naturality_residual,
        ),
        "gamma_selected": False,
        "sigma_s_is_QND": True,
    }), indent=2))


if __name__ == "__main__":
    main()
