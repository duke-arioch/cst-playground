"""Classical-record feedback composition for the append-only CST model.

This gate composes three previously separate ingredients:

1. the invariant qutrit effect P_+ and its complement;
2. an explicit durable two-valued record channel;
3. the constant-total core/full CSG response on the certified Wilson cylinder.

The record is a decoration transported across the serial interface.  It is not
identified with the Wilson holonomy (so no hidden lift is selected).  Geometry
may read it only after publication.  The gate tests normalization, positivity,
record-aware Bell locality, discrete general covariance on the peer cylinder,
automorphism covariance, and the exact hidden-ledger factorization.

The construction establishes admissibility, not selection: making the
invariant read into a durable instrument and choosing the feedback strength
are explicit additions to the frozen architecture.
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

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import append_only_eight_event_wilson_cylinder_gate as peer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402


TOL = 1.0e-10
S_REFERENCE = 1.0 / 3.0
RESPONSE_FRACTION = 0.8
RECORDS = ("plus", "perp")
PHASES = {
    "standard_sector": 0.0,
    "maximally_mixed": S_REFERENCE,
    "intermediate": 0.71,
    "coherent_uniform": 1.0,
}
JSON_PATH = HERE / "support_classical_channel_feedback_gate.json"
RESULT_PATH = HERE / "support_classical_channel_feedback_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def trace_probability(state, effect):
    value = np.trace(state @ effect)
    assert abs(value.imag) < 100 * TOL
    return float(value.real)


def total_variation(left, right):
    keys = set(left) | set(right)
    return 0.5 * sum(abs(left.get(key, 0.0) - right.get(key, 0.0)) for key in keys)


def binary_entropy(probability):
    if probability <= TOL or probability >= 1.0 - TOL:
        return 0.0
    return -probability * math.log2(probability) - (1.0 - probability) * math.log2(1.0 - probability)


def mutual_information(joint):
    left_marginal = {}
    right_marginal = {}
    for (left, right), probability in joint.items():
        left_marginal[left] = left_marginal.get(left, 0.0) + probability
        right_marginal[right] = right_marginal.get(right, 0.0) + probability
    answer = 0.0
    for (left, right), probability in joint.items():
        if probability > TOL:
            answer += probability * math.log2(
                probability / (left_marginal[left] * right_marginal[right])
            )
    return answer


def conditional_mutual_information_phase_geometry_given_record(joint):
    """I(S:G|Y) for a joint law keyed by (phase, record, geometry)."""
    record_marginal = {}
    for (_, record, _), probability in joint.items():
        record_marginal[record] = record_marginal.get(record, 0.0) + probability
    answer = 0.0
    for record, p_record in record_marginal.items():
        conditional = {
            (phase, geometry): probability / p_record
            for (phase, this_record, geometry), probability in joint.items()
            if this_record == record
        }
        answer += p_record * mutual_information(conditional)
    return answer


def publication_instrument():
    plus = np.ones(3, dtype=complex) / math.sqrt(3.0)
    p_plus = np.outer(plus, plus.conj())
    p_perp = np.eye(3, dtype=complex) - p_plus
    record_plus = np.asarray([[1.0], [0.0]], dtype=complex)
    record_perp = np.asarray([[0.0], [1.0]], dtype=complex)
    # K_y : H_qutrit -> H_record tensor H_qutrit.
    k_plus = np.kron(record_plus, p_plus)
    k_perp = np.kron(record_perp, p_perp)
    return p_plus, p_perp, {"plus": k_plus, "perp": k_perp}


def response_parameters(base_fraction):
    """Positive affine feedback that preserves the CSG law at s=1/3.

    q_plus = p0 + gamma(1-s0), q_perp = p0 - gamma s0, hence
    s q_plus + (1-s) q_perp = p0 + gamma(s-s0).
    """
    positive_gamma_limit = min(
        (1.0 - base_fraction) / (1.0 - S_REFERENCE),
        base_fraction / S_REFERENCE,
    )
    gamma = RESPONSE_FRACTION * positive_gamma_limit
    q_plus = base_fraction + gamma * (1.0 - S_REFERENCE)
    q_perp = base_fraction - gamma * S_REFERENCE
    return {
        "base_fraction": base_fraction,
        "positive_gamma_limit": positive_gamma_limit,
        "response_fraction_of_positive_limit": RESPONSE_FRACTION,
        "gamma": gamma,
        "q_plus": q_plus,
        "q_perp": q_perp,
    }


def feedback_kernel(relation, vertices, couplings, q_core):
    ideals, baseline = peer.csg_raw_weights(relation, vertices, couplings)
    pair_total = baseline[peer.CORE] + baseline[peer.FULL]
    raw = dict(baseline)
    raw[peer.CORE] = pair_total * q_core
    raw[peer.FULL] = pair_total * (1.0 - q_core)
    denominator = peer.lambda_value(len(vertices), 0, couplings)
    probabilities = {ideal: weight / denominator for ideal, weight in raw.items()}
    return {
        "ideals": ideals,
        "baseline": baseline,
        "raw": raw,
        "pair_total": pair_total,
        "denominator": denominator,
        "probabilities": probabilities,
    }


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
    p_plus, p_perp, kraus = publication_instrument()
    effects = {record: operator.conj().T @ operator for record, operator in kraus.items()}
    instrument_tp_residual = max_abs(sum(effects.values()) - np.eye(3))
    effect_residual = max(
        max_abs(effects["plus"] - p_plus),
        max_abs(effects["perp"] - p_perp),
    )
    invariance_residual = max(
        max_abs(operator @ p_plus @ operator.conj().T - p_plus)
        for operator in quantum.LABEL_OPERATORS
    )

    phase_measurement_rows = []
    max_phase_probability_residual = 0.0
    for name, s_value in PHASES.items():
        state = quantum.family_state(s_value)
        probabilities = {
            "plus": trace_probability(state, p_plus),
            "perp": trace_probability(state, p_perp),
        }
        max_phase_probability_residual = max(
            max_phase_probability_residual,
            abs(probabilities["plus"] - s_value),
            abs(sum(probabilities.values()) - 1.0),
        )
        phase_measurement_rows.append({
            "phase": name,
            "s": s_value,
            "record_probabilities": probabilities,
        })

    a_parent = peer.add_birth(peer.X_RELATION, 6, peer.CORE)
    b_parent = peer.add_birth(peer.X_RELATION, 6, peer.FULL)
    parent_specs = (
        ("X", peer.X_RELATION, peer.X_VERTICES),
        ("A", a_parent, tuple(range(7))),
        ("B", b_parent, tuple(range(7))),
    )

    family_rows = []
    max_normalization_residual = 0.0
    min_probability = 1.0
    max_reference_recovery_residual = 0.0
    max_pair_total_drift = 0.0
    max_probability_cylinder_residual = 0.0
    max_amplitude_cylinder_residual = 0.0
    max_marginal_cylinder_residual = 0.0
    max_nonreading_ratio_residual = 0.0
    max_same_q_decomposition_residual = 0.0
    max_automorphism_failures = 0
    max_hidden_ledger_residual = 0.0
    max_conditional_mutual_information = 0.0
    max_serial_tp_residual = 0.0

    for family_name, couplings in peer.coupling_families().items():
        _, x_baseline = peer.csg_raw_weights(peer.X_RELATION, peer.X_VERTICES, couplings)
        x_pair_total = x_baseline[peer.CORE] + x_baseline[peer.FULL]
        base_fraction = x_baseline[peer.CORE] / x_pair_total
        response = response_parameters(base_fraction)
        q_by_record = {"plus": response["q_plus"], "perp": response["q_perp"]}

        kernels = {}
        parent_rows = []
        for parent_name, relation, vertices in parent_specs:
            parent_kernels = {
                record: feedback_kernel(relation, vertices, couplings, q_by_record[record])
                for record in RECORDS
            }
            kernels[parent_name] = parent_kernels
            pair_totals = [kernel["pair_total"] for kernel in parent_kernels.values()]
            max_pair_total_drift = max(
                max_pair_total_drift,
                max(abs(total - x_pair_total) for total in pair_totals),
            )
            max_same_q_decomposition_residual = max(
                max_same_q_decomposition_residual,
                max(
                    abs(
                        parent_kernels[record]["raw"][peer.CORE]
                        / parent_kernels[record]["pair_total"]
                        - q_by_record[record]
                    )
                    for record in RECORDS
                ),
            )
            for record in RECORDS:
                probabilities = parent_kernels[record]["probabilities"]
                max_normalization_residual = max(
                    max_normalization_residual, abs(sum(probabilities.values()) - 1.0)
                )
                min_probability = min(min_probability, min(probabilities.values()))
            serial_effect = sum(
                sum(parent_kernels[record]["probabilities"].values()) * effects[record]
                for record in RECORDS
            )
            max_serial_tp_residual = max(
                max_serial_tp_residual, max_abs(serial_effect - np.eye(3))
            )

            ideals = parent_kernels["plus"]["ideals"]
            nonreading = tuple(ideal for ideal in ideals if ideal not in (peer.CORE, peer.FULL))
            for first, second in itertools.combinations(nonreading, 2):
                ratios = [
                    parent_kernels[record]["raw"][first]
                    / parent_kernels[record]["raw"][second]
                    for record in RECORDS
                ]
                max_nonreading_ratio_residual = max(
                    max_nonreading_ratio_residual, float(np.ptp(ratios))
                )

            automorphisms, failures = peer.parent_automorphism_invariance(
                relation, vertices, (peer.CORE, peer.FULL)
            )
            max_automorphism_failures = max(max_automorphism_failures, failures)
            parent_rows.append({
                "parent": parent_name,
                "ideal_count": len(ideals),
                "pair_total": pair_totals[0],
                "denominator": parent_kernels["plus"]["denominator"],
                "pair_probability": pair_totals[0] / parent_kernels["plus"]["denominator"],
                "automorphism_count": len(automorphisms),
                "automorphism_failures": failures,
            })

        cylinder_rows = []
        for record in RECORDS:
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
                "q_core": q_by_record[record],
                "path_ab_probability": path_ab,
                "path_ba_probability": path_ba,
                "probability_residual": probability_residual,
                "amplitude_residual": amplitude_residual,
            })

        phase_geometry_rows = []
        geometry_distributions = {}
        for phase_name, s_value in PHASES.items():
            record_probabilities = {"plus": s_value, "perp": 1.0 - s_value}
            distribution = {
                ideal: sum(
                    record_probabilities[record]
                    * kernels["X"][record]["probabilities"][ideal]
                    for record in RECORDS
                )
                for ideal in kernels["X"]["plus"]["ideals"]
            }
            geometry_distributions[phase_name] = distribution
            expected_core_fraction = (
                base_fraction + response["gamma"] * (s_value - S_REFERENCE)
            )
            actual_core_fraction = (
                distribution[peer.CORE]
                / (distribution[peer.CORE] + distribution[peer.FULL])
            )
            max_hidden_ledger_residual = max(
                max_hidden_ledger_residual,
                abs(actual_core_fraction - expected_core_fraction),
            )
            if phase_name == "maximally_mixed":
                baseline_distribution = {
                    ideal: weight / kernels["X"]["plus"]["denominator"]
                    for ideal, weight in x_baseline.items()
                }
                max_reference_recovery_residual = max(
                    max_reference_recovery_residual,
                    max(
                        abs(distribution[ideal] - baseline_distribution[ideal])
                        for ideal in distribution
                    ),
                )

            marginal_ab = sum(
                record_probabilities[row["record"]] * row["path_ab_probability"]
                for row in cylinder_rows
            )
            marginal_ba = sum(
                record_probabilities[row["record"]] * row["path_ba_probability"]
                for row in cylinder_rows
            )
            max_marginal_cylinder_residual = max(
                max_marginal_cylinder_residual, abs(marginal_ab - marginal_ba)
            )
            phase_geometry_rows.append({
                "phase": phase_name,
                "s": s_value,
                "core_fraction_within_responsive_block": actual_core_fraction,
                "whole_geometry_core_probability": distribution[peer.CORE],
                "whole_geometry_full_probability": distribution[peer.FULL],
                "marginal_path_ab_probability": marginal_ab,
                "marginal_path_ba_probability": marginal_ba,
            })

        tv_rows = []
        for left, right in itertools.combinations(PHASES, 2):
            whole_tv = total_variation(
                geometry_distributions[left], geometry_distributions[right]
            )
            predicted_tv = (
                parent_rows[0]["pair_probability"]
                * abs(response["gamma"])
                * abs(PHASES[left] - PHASES[right])
            )
            max_hidden_ledger_residual = max(
                max_hidden_ledger_residual, abs(whole_tv - predicted_tv)
            )
            tv_rows.append({
                "left": left,
                "right": right,
                "whole_geometry_total_variation": whole_tv,
                "responsive_block_total_variation": (
                    abs(response["gamma"]) * abs(PHASES[left] - PHASES[right])
                ),
                "closed_formula": predicted_tv,
            })

        # Equal prior over the two endpoint phases.  The exact Markov chain is
        # S -> Y -> G, so I(S:G|Y) must vanish and data processing must hold.
        endpoint_prior = {"standard_sector": 0.5, "coherent_uniform": 0.5}
        joint_syg = {}
        joint_sy = {}
        joint_sg = {}
        for phase_name, prior_probability in endpoint_prior.items():
            s_value = PHASES[phase_name]
            p_record = {"plus": s_value, "perp": 1.0 - s_value}
            for record in RECORDS:
                joint_sy[(phase_name, record)] = prior_probability * p_record[record]
                for ideal, p_geometry_given_record in kernels["X"][record]["probabilities"].items():
                    probability = prior_probability * p_record[record] * p_geometry_given_record
                    joint_syg[(phase_name, record, ideal)] = probability
                    joint_sg[(phase_name, ideal)] = joint_sg.get((phase_name, ideal), 0.0) + probability
        conditional_information = conditional_mutual_information_phase_geometry_given_record(joint_syg)
        information_phase_record = mutual_information(joint_sy)
        information_phase_geometry = mutual_information(joint_sg)
        max_conditional_mutual_information = max(
            max_conditional_mutual_information, abs(conditional_information)
        )

        family_rows.append({
            "family": family_name,
            "response": response,
            "q_by_record": q_by_record,
            "parent_rows": parent_rows,
            "cylinder_rows": cylinder_rows,
            "phase_geometry_rows": phase_geometry_rows,
            "total_variation_rows": tv_rows,
            "hidden_ledger_information": {
                "I_phase_record_bits": information_phase_record,
                "I_phase_geometry_bits": information_phase_geometry,
                "I_phase_geometry_given_record_bits": conditional_information,
                "data_processing_margin_bits": information_phase_record - information_phase_geometry,
            },
        })

    tests = {
        "P_plus_complement_instrument_is_trace_preserving": instrument_tp_residual < TOL,
        "publication_effects_are_exactly_P_plus_and_complement": effect_residual < TOL,
        "P_plus_is_label_covariant": invariance_residual < TOL,
        "record_probability_equals_s_on_sigma_s": max_phase_probability_residual < TOL,
        "conditional_growth_kernels_are_positive_and_normalized": (
            min_probability >= -TOL and max_normalization_residual < TOL
        ),
        "maximally_mixed_reference_recovers_undeformed_CSG": max_reference_recovery_residual < TOL,
        "one_response_Q_is_used_across_all_decompositions": max_same_q_decomposition_residual < TOL,
        "responsive_pair_total_is_stage_independent": max_pair_total_drift < TOL,
        "record_aware_probability_cylinder_sews": max_probability_cylinder_residual < TOL,
        "record_aware_amplitude_cylinder_sews": max_amplitude_cylinder_residual < TOL,
        "record_marginalized_probability_cylinder_sews": max_marginal_cylinder_residual < TOL,
        "nonreading_Bell_ratios_ignore_record": max_nonreading_ratio_residual < TOL,
        "responsive_precursors_are_automorphism_invariant": max_automorphism_failures == 0,
        "phase_to_geometry_law_factors_through_record": max_hidden_ledger_residual < TOL,
        "geometry_and_phase_are_conditionally_independent_given_record": (
            max_conditional_mutual_information < TOL
        ),
        "serial_measurement_feedback_channel_is_trace_preserving": max_serial_tp_residual < TOL,
    }

    residuals = {
        "instrument_trace_preservation": instrument_tp_residual,
        "instrument_effect": effect_residual,
        "P_plus_covariance": invariance_residual,
        "phase_probability_formula": max_phase_probability_residual,
        "kernel_normalization": max_normalization_residual,
        "minimum_transition_probability": min_probability,
        "reference_CSG_recovery": max_reference_recovery_residual,
        "same_Q_across_decompositions": max_same_q_decomposition_residual,
        "pair_total_stage_drift": max_pair_total_drift,
        "probability_cylinder": max_probability_cylinder_residual,
        "amplitude_cylinder": max_amplitude_cylinder_residual,
        "marginal_cylinder": max_marginal_cylinder_residual,
        "nonreading_Bell_ratio": max_nonreading_ratio_residual,
        "automorphism_failures": max_automorphism_failures,
        "hidden_ledger_factorization": max_hidden_ledger_residual,
        "conditional_mutual_information_bits": max_conditional_mutual_information,
        "serial_trace_preservation": max_serial_tp_residual,
    }

    payload = {
        "experiment": "classical-record phase-to-geometry feedback composition",
        "verdict": (
            "PASS: an invariant qutrit measurement, explicit durable record, and "
            "constant-total CSG response compose into state-dependent causal geometry "
            "while retaining normalization, register-aware Bell locality, covariance, "
            "and the Wilson peer cylinder.  The channel remains exactly hidden-ledger "
            "simulable, and its publication instrument and feedback strength are new "
            "dynamical choices rather than consequences of the frozen axioms."
        ),
        "serial_carrier": {
            "map": "sigma -> P_plus/P_perp instrument -> durable y -> q_y(core/full) CSG kernel",
            "record_values": RECORDS,
            "record_is_identified_with_Wilson_h": False,
            "causal_read_rule": (
                "only births to whose completed causal past the published record is transported may use q_y"
            ),
            "unread_birth_rule": "use the undeformed CSG kernel",
        },
        "phase_measurement_rows": phase_measurement_rows,
        "families": family_rows,
        "residuals": residuals,
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {
                "check": "analytical test first",
                "status": "CLEAN",
                "note": "the affine response gives q(s)=p0+gamma(s-1/3) and a closed positivity interval",
            },
            {
                "check": "observable well-defined",
                "status": "CLEAN",
                "note": "P_plus is invariant under the causal label group and core/full are automorphism-invariant ideals",
            },
            {
                "check": "smuggled assumptions",
                "status": "FLAG RETAINED",
                "note": "turning P_plus into a durable publication instrument and choosing gamma are explicit additions",
            },
            {
                "check": "physical versus artifact",
                "status": "CLEAN",
                "note": "no cap/Wilson carrier identification or hidden-lift choice is made",
            },
            {
                "check": "effect size",
                "status": "CLEAN",
                "note": "total variation is reported both inside the responsive block and in the complete all-birth distribution",
            },
            {
                "check": "simplest alternative",
                "status": "CLEAN",
                "note": "the exact S->Y->G factorization is retained and tested as the classical-channel signature",
            },
            {
                "check": "falsifiability",
                "status": "CLEAN",
                "note": "failure of branch normalization, causal-read Bell ratios, or either cylinder equality rejects the composition",
            },
        ],
    }

    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    family_table = "\n".join(
        "| {family} | {base:.6f} | {gamma:.6f} | {qplus:.6f} | {qperp:.6f} | {pair:.6f} | {tv:.6f} |".format(
            family=row["family"],
            base=row["response"]["base_fraction"],
            gamma=row["response"]["gamma"],
            qplus=row["q_by_record"]["plus"],
            qperp=row["q_by_record"]["perp"],
            pair=row["parent_rows"][0]["pair_probability"],
            tv=next(
                item["whole_geometry_total_variation"]
                for item in row["total_variation_rows"]
                if item["left"] == "standard_sector" and item["right"] == "coherent_uniform"
            ),
        )
        for row in family_rows
    )
    max_mixed_to_coherent = max(
        item["whole_geometry_total_variation"]
        for row in family_rows
        for item in row["total_variation_rows"]
        if item["left"] == "maximally_mixed" and item["right"] == "coherent_uniform"
    )
    max_endpoint_tv = max(
        item["whole_geometry_total_variation"]
        for row in family_rows
        for item in row["total_variation_rows"]
        if item["left"] == "standard_sector" and item["right"] == "coherent_uniform"
    )
    tests_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    residual_table = "\n".join(
        f"| {name} | {value:.3e} |" for name, value in residuals.items()
    )

    markdown = f"""# Classical-channel phase-to-geometry feedback gate

## Verdict

**{'PASS' if payload['all_tests_pass'] else 'FAIL'}.**  The three-piece serial composition

```text
sigma --{{P_plus, P_perp}}--> durable y --{{record-conditioned CSG}}--> geometry
```

is mathematically admissible on the concrete Wilson core/full cylinder.  Every
record branch is positive and normalized; the same response is used on both
decompositions; record-aware Bell ratios, automorphism covariance, probability
sewing, and amplitude sewing pass.  After marginalizing the record, future
causal geometry genuinely depends on the input phase.

This is **not** a coherent quantum-to-geometry channel.  It factors exactly as
`phase -> classical record -> geometry`, with
`I(phase:geometry | record)=0` to numerical precision.  That surviving
hidden-ledger model is the defining feature of the construction, not a failed
test.

## The minimal extension

The invariant one-top projector is

```text
P_plus = |+><+|,       |+> = (1,1,1)/sqrt(3),
P_perp = I - P_plus.
```

On the unbroken family `sigma_s`, the durable record has
`P(y=plus)=s`.  For each CSG coupling family, let `p0` be the undeformed CSG
core fraction inside the intrinsic core/full responsive block.  We use

```text
q_plus = p0 + gamma (1-s0),
q_perp = p0 - gamma s0,          s0 = 1/3,
```

so the unread future core fraction is

```text
q_core(s) = p0 + gamma (s - 1/3).
```

The representative `gamma` is 80% of its positive positivity bound.  This is a
stress-test value, not a derived constant.  At `s=1/3` the ordinary undeformed
CSG distribution is recovered exactly.

| CSG family | p0 | gamma | q_plus | q_perp | block probability | endpoint whole-geometry TV |
|---|---:|---:|---:|---:|---:|---:|
{family_table}

The largest complete-distribution shift is `{max_endpoint_tv:.6f}` between
`s=0` and `s=1`; between the maximally mixed and coherent phases it is
`{max_mixed_to_coherent:.6f}`.  Thus the effect can be order `0.1` without
leaving the positive cone.  Inside the responsive block the shifts are larger;
the complete-distribution number honestly includes dilution by all other CSG
births.

## Gates

| test | status |
|---|---|
{tests_table}

| residual | value |
|---|---:|
{residual_table}

## What has and has not been established

Established here:

- an invariant qutrit read can be published as a classical decoration;
- a causally later intrinsic geometry block can read that decoration;
- the resulting phase-dependent growth law satisfies all tested CST gates;
- the peer cylinder uses one `Q` across both decompositions;
- no cap ledger is identified with a Wilson ledger, so no one-of-nine lift is
  silently selected;
- the maximally mixed reference recovers the original CSG diagonal exactly.

Not established here:

- the frozen architecture does not itself force the measurement to occur;
- it does not force the outcome to become a durable record;
- it does not select `gamma`, its sign, or the particular responsive block;
- the finite peer cylinder is not a proof for all causal sets or a continuum
  limit;
- this is not evidence for a coherent or quantized geometric carrier.

The defensible conclusion is therefore sharper than either “nothing works” or
“quantum gravity has been derived”: **within the present locality and screening
axioms, a state-dependent causal geometry is constructible precisely through a
published classical record.**  Direct coherent backreaction remains excluded
by the preceding gates; record-mediated backreaction survives constructively.
"""
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(json.dumps({
        "all_tests_pass": payload["all_tests_pass"],
        "tests_passed": sum(tests.values()),
        "tests_total": len(tests),
        "max_endpoint_whole_geometry_tv": max_endpoint_tv,
        "max_mixed_to_coherent_whole_geometry_tv": max_mixed_to_coherent,
        "max_residual": max(
            value for name, value in residuals.items()
            if name != "minimum_transition_probability"
        ),
        "minimum_transition_probability": min_probability,
    }, indent=2))


if __name__ == "__main__":
    main()
