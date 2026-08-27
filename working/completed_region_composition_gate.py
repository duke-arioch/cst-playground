"""Composition gate for completed-region decorated-CST instruments.

The one-region cap effect fixes probabilities but not state update.  This gate
tests the canonical durable (Lueders) completion on every certified cap and
record.  It treats two cases:

1. causally nested reads of the same carrier across a neutral future extension;
2. spacelike/disjoint completed regions, including a shared durable record.

An outcome-reset instrument with the same one-region effects is included as a
negative control.  It demonstrates that composition is not a consequence of
the effects alone: neutral-repeatability is the extra operational axiom.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import bond2_cap_covariance_gate as cap  # noqa: E402
import completed_region_decoherence_functional_gate as completed  # noqa: E402


peer = cap.peer
TOL = 1.0e-10
JSON_PATH = HERE / "completed_region_composition_gate.json"
OUTCOMES = ("yes", "no")


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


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


def minimum_eigenvalue(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    return float(np.linalg.eigvalsh(hermitian).min())


def sqrt_psd(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    values, vectors = np.linalg.eigh(hermitian)
    values = np.clip(values, 0.0, None)
    return (vectors * np.sqrt(values)) @ vectors.conj().T


def effects(effect):
    return {
        "yes": effect,
        "no": np.eye(effect.shape[0], dtype=complex) - effect,
    }


def lueders_kraus(effect):
    return {name: sqrt_psd(value) for name, value in effects(effect).items()}


def reset_kraus(effect):
    """Efficient instrument with the right effects but flipped output rays."""
    values, vectors = np.linalg.eigh((effect + effect.conj().T) / 2.0)
    yes_vector = vectors[:, int(np.argmax(values))]
    no_vector = vectors[:, int(np.argmin(values))]
    return {
        "yes": np.outer(no_vector, yes_vector.conj()),
        "no": np.outer(yes_vector, no_vector.conj()),
    }


def kernel_from_effect(effect, state):
    diagonal = np.diag(state)
    return diagonal.conj().T @ effect @ diagonal


def quantum_measure(kernel):
    return float(np.real_if_close(np.sum(kernel)))


def sequential_kernels(first_kraus, second_kraus, state):
    diagonal = np.diag(state)
    result = {}
    for first in OUTCOMES:
        for second in OUTCOMES:
            class_operator = second_kraus[second] @ first_kraus[first]
            joint_effect = class_operator.conj().T @ class_operator
            result[(first, second)] = (
                diagonal.conj().T @ joint_effect @ diagonal
            )
    return result


def sum_kernels(kernels, predicate=lambda _key: True):
    selected = [value for key, value in kernels.items() if predicate(key)]
    return sum(selected, np.zeros_like(selected[0]))


def nested_instance(size, future, chain, vee, family, couplings, record):
    rows = cap.pair_cap_rows(chain, vee, future["relation"], couplings)
    first_effect = cap.normalized_effect(rows["representative"])
    extended = completed.extended_cap_effect(
        future["relation"], size, chain, vee, couplings, steps=1
    )
    second_effect = extended[1]
    state = completed.carrier(record)
    first_effects = effects(first_effect)
    second_effects = effects(second_effect)
    first_lueders = lueders_kraus(first_effect)
    second_lueders = lueders_kraus(second_effect)
    forward = sequential_kernels(first_lueders, second_lueders, state)
    reverse = sequential_kernels(second_lueders, first_lueders, state)

    first_marginal_residual = 0.0
    second_marginal_residual = 0.0
    order_residual = 0.0
    for first in OUTCOMES:
        marginal = sum_kernels(forward, lambda key: key[0] == first)
        direct = kernel_from_effect(first_effects[first], state)
        first_marginal_residual = max(
            first_marginal_residual, max_abs(marginal - direct)
        )
    for second in OUTCOMES:
        marginal = sum_kernels(forward, lambda key: key[1] == second)
        direct = kernel_from_effect(second_effects[second], state)
        second_marginal_residual = max(
            second_marginal_residual, max_abs(marginal - direct)
        )
    for first in OUTCOMES:
        for second in OUTCOMES:
            order_residual = max(
                order_residual,
                max_abs(forward[(first, second)] - reverse[(second, first)]),
            )

    mismatch_probability = sum(
        quantum_measure(forward[key])
        for key in (("yes", "no"), ("no", "yes"))
    )
    unread = sum_kernels(forward)
    expected_unread = np.diag(np.abs(state) ** 2)

    reset = reset_kraus(first_effect)
    reset_joint = sequential_kernels(reset, reset, state)
    reset_effect_residual = max(
        max_abs(reset[name].conj().T @ reset[name] - first_effects[name])
        for name in OUTCOMES
    )
    reset_mismatch_probability = sum(
        quantum_measure(reset_joint[key])
        for key in (("yes", "no"), ("no", "yes"))
    )
    reset_second_marginal_residual = max(
        max_abs(
            sum_kernels(reset_joint, lambda key: key[1] == outcome)
            - kernel_from_effect(first_effects[outcome], state)
        )
        for outcome in OUTCOMES
    )

    return {
        "size": size,
        "family": family,
        "record": record,
        "effect_projector_residual": max_abs(
            first_effect @ first_effect - first_effect
        ),
        "neutral_cap_effect_residual": max_abs(second_effect - first_effect),
        "minimum_joint_eigenvalue": min(
            minimum_eigenvalue(value) for value in forward.values()
        ),
        "normalization_residual": abs(quantum_measure(unread) - 1.0),
        "unread_classical_residual": max_abs(unread - expected_unread),
        "first_marginal_residual": first_marginal_residual,
        "second_marginal_residual": second_marginal_residual,
        "order_residual": order_residual,
        "repeat_mismatch_probability": mismatch_probability,
        "reset_effect_residual": reset_effect_residual,
        "reset_repeat_mismatch_probability": reset_mismatch_probability,
        "reset_second_marginal_residual": reset_second_marginal_residual,
    }


def coarse_grainers():
    left = np.zeros((2, 4), dtype=complex)
    right = np.zeros((2, 4), dtype=complex)
    swap = np.zeros((4, 4), dtype=complex)
    for first in range(2):
        for second in range(2):
            index = 2 * first + second
            left[first, index] = 1.0
            right[second, index] = 1.0
            swap[2 * second + first, index] = 1.0
    return left, right, swap


LEFT_COARSE, RIGHT_COARSE, SWAP = coarse_grainers()


def mutual_information(probabilities):
    probabilities = np.asarray(probabilities, dtype=float)
    left = probabilities.sum(axis=1)
    right = probabilities.sum(axis=0)
    information = 0.0
    for first in range(2):
        for second in range(2):
            probability = probabilities[first, second]
            if probability > 0.0:
                information += probability * math.log2(
                    probability / (left[first] * right[second])
                )
    return information


def disjoint_pair(first_effect, second_effect, first_record, second_record):
    first_state = completed.carrier(first_record)
    second_state = completed.carrier(second_record)
    first_kernels = {
        name: kernel_from_effect(value, first_state)
        for name, value in effects(first_effect).items()
    }
    second_kernels = {
        name: kernel_from_effect(value, second_state)
        for name, value in effects(second_effect).items()
    }
    joint = {
        (first, second): np.kron(
            first_kernels[first], second_kernels[second]
        )
        for first in OUTCOMES for second in OUTCOMES
    }
    unread_second = sum(
        joint[(first, second)]
        for first in OUTCOMES for second in OUTCOMES
    )
    first_marginal_residual = 0.0
    second_marginal_residual = 0.0
    swap_residual = 0.0
    for first in OUTCOMES:
        marginal = sum(joint[(first, second)] for second in OUTCOMES)
        recovered = LEFT_COARSE @ marginal @ LEFT_COARSE.conj().T
        first_marginal_residual = max(
            first_marginal_residual,
            max_abs(recovered - first_kernels[first]),
        )
    for second in OUTCOMES:
        marginal = sum(joint[(first, second)] for first in OUTCOMES)
        recovered = RIGHT_COARSE @ marginal @ RIGHT_COARSE.conj().T
        second_marginal_residual = max(
            second_marginal_residual,
            max_abs(recovered - second_kernels[second]),
        )
    for first in OUTCOMES:
        for second in OUTCOMES:
            reversed_kernel = np.kron(
                second_kernels[second], first_kernels[first]
            )
            swap_residual = max(
                swap_residual,
                max_abs(SWAP @ joint[(first, second)] @ SWAP.T
                        - reversed_kernel),
            )
    probabilities = np.asarray([
        [quantum_measure(joint[(first, second)]) for second in OUTCOMES]
        for first in OUTCOMES
    ])
    return {
        "minimum_joint_eigenvalue": min(
            minimum_eigenvalue(value) for value in joint.values()
        ),
        "normalization_residual": abs(probabilities.sum() - 1.0),
        "first_marginal_residual": first_marginal_residual,
        "second_marginal_residual": second_marginal_residual,
        "spacelike_swap_residual": swap_residual,
        "unread_classical_residual": max_abs(
            unread_second - np.diag(np.abs(np.kron(
                first_state, second_state
            )) ** 2)
        ),
        "probabilities": probabilities,
    }


def shared_record_information(first_effect, second_effect):
    joint = np.zeros((2, 2), dtype=float)
    first_marginal = np.zeros(2, dtype=float)
    second_marginal = np.zeros(2, dtype=float)
    conditional_factorization_residual = 0.0
    for record in peer.GROUP:
        row = disjoint_pair(first_effect, second_effect, record, record)
        probabilities = row["probabilities"]
        first = probabilities.sum(axis=1)
        second = probabilities.sum(axis=0)
        conditional_factorization_residual = max(
            conditional_factorization_residual,
            max_abs(probabilities - np.outer(first, second)),
        )
        joint += probabilities / len(peer.GROUP)
        first_marginal += first / len(peer.GROUP)
        second_marginal += second / len(peer.GROUP)
    independent = np.outer(first_marginal, second_marginal)
    return {
        "shared_record_mutual_information_bits": mutual_information(joint),
        "independent_record_mutual_information_bits": mutual_information(
            independent
        ),
        "conditional_factorization_residual": (
            conditional_factorization_residual
        ),
        "shared_joint": joint,
        "independent_joint": independent,
    }


def cap_rows():
    result = []
    for size in (5, 6):
        census = cap.common_future_representatives(size)
        for future_index, future in enumerate(census["rows"]):
            chains = [row for row in future["stems"] if row["kind"] == "chain"]
            vees = [row for row in future["stems"] if row["kind"] == "vee"]
            for chain_index, chain in enumerate(chains):
                for vee_index, vee in enumerate(vees):
                    for family, couplings in peer.coupling_families().items():
                        pair_rows = cap.pair_cap_rows(
                            chain, vee, future["relation"], couplings
                        )
                        result.append({
                            "size": size,
                            "future_index": future_index,
                            "chain_index": chain_index,
                            "vee_index": vee_index,
                            "future": future,
                            "chain": chain,
                            "vee": vee,
                            "family": family,
                            "couplings": couplings,
                            "effect": cap.normalized_effect(
                                pair_rows["representative"]
                            ),
                        })
    return result


def main():
    caps = cap_rows()
    nested = []
    for row in caps:
        for record in peer.GROUP:
            nested.append(nested_instance(
                row["size"], row["future"], row["chain"], row["vee"],
                row["family"], row["couplings"], record,
            ))

    disjoint_summary_rows = []
    shared_rows = []
    for family in peer.coupling_families():
        family_caps = [row for row in caps if row["family"] == family]
        # Cap-shape covariance has already certified that all effects in one
        # family agree projectively.  Pair every embedding with the canonical
        # family representative; the swap audit covers the reverse ordering.
        # This retains every cap and every record pair without repeating 15^2
        # algebraically identical matrix calculations.
        second = family_caps[0]
        for first in family_caps:
            shared_rows.append({
                "family": family,
                **shared_record_information(
                    first["effect"], second["effect"]
                ),
            })
            maximums = {
                    "minimum_joint_eigenvalue": float("inf"),
                    "maximum_normalization_residual": 0.0,
                    "maximum_first_marginal_residual": 0.0,
                    "maximum_second_marginal_residual": 0.0,
                    "maximum_spacelike_swap_residual": 0.0,
                    "maximum_unread_classical_residual": 0.0,
            }
            for first_record in peer.GROUP:
                for second_record in peer.GROUP:
                    audit = disjoint_pair(
                        first["effect"], second["effect"],
                        first_record, second_record,
                    )
                    maximums["minimum_joint_eigenvalue"] = min(
                        maximums["minimum_joint_eigenvalue"],
                        audit["minimum_joint_eigenvalue"],
                    )
                    for source, target in (
                        ("normalization_residual", "maximum_normalization_residual"),
                        ("first_marginal_residual", "maximum_first_marginal_residual"),
                        ("second_marginal_residual", "maximum_second_marginal_residual"),
                        ("spacelike_swap_residual", "maximum_spacelike_swap_residual"),
                        ("unread_classical_residual", "maximum_unread_classical_residual"),
                    ):
                        maximums[target] = max(maximums[target], audit[source])
            disjoint_summary_rows.append({
                "family": family,
                **maximums,
            })

    summary = {
        "cap_instances": len(caps),
        "nested_record_instances": len(nested),
        "disjoint_cap_pair_instances": len(disjoint_summary_rows),
        "disjoint_record_pair_instances": (
            len(disjoint_summary_rows) * len(peer.GROUP) ** 2
        ),
        "maximum_effect_projector_residual": max(
            row["effect_projector_residual"] for row in nested
        ),
        "maximum_neutral_cap_effect_residual": max(
            row["neutral_cap_effect_residual"] for row in nested
        ),
        "minimum_nested_joint_eigenvalue": min(
            row["minimum_joint_eigenvalue"] for row in nested
        ),
        "maximum_nested_normalization_residual": max(
            row["normalization_residual"] for row in nested
        ),
        "maximum_nested_unread_classical_residual": max(
            row["unread_classical_residual"] for row in nested
        ),
        "maximum_nested_first_marginal_residual": max(
            row["first_marginal_residual"] for row in nested
        ),
        "maximum_nested_second_marginal_residual": max(
            row["second_marginal_residual"] for row in nested
        ),
        "maximum_nested_order_residual": max(
            row["order_residual"] for row in nested
        ),
        "maximum_repeat_mismatch_probability": max(
            row["repeat_mismatch_probability"] for row in nested
        ),
        "maximum_reset_effect_residual": max(
            row["reset_effect_residual"] for row in nested
        ),
        "minimum_reset_repeat_mismatch_probability": min(
            row["reset_repeat_mismatch_probability"] for row in nested
        ),
        "maximum_reset_second_marginal_residual": max(
            row["reset_second_marginal_residual"] for row in nested
        ),
        "minimum_disjoint_joint_eigenvalue": min(
            row["minimum_joint_eigenvalue"] for row in disjoint_summary_rows
        ),
        "maximum_disjoint_normalization_residual": max(
            row["maximum_normalization_residual"]
            for row in disjoint_summary_rows
        ),
        "maximum_disjoint_first_marginal_residual": max(
            row["maximum_first_marginal_residual"]
            for row in disjoint_summary_rows
        ),
        "maximum_disjoint_second_marginal_residual": max(
            row["maximum_second_marginal_residual"]
            for row in disjoint_summary_rows
        ),
        "maximum_spacelike_swap_residual": max(
            row["maximum_spacelike_swap_residual"]
            for row in disjoint_summary_rows
        ),
        "maximum_disjoint_unread_classical_residual": max(
            row["maximum_unread_classical_residual"]
            for row in disjoint_summary_rows
        ),
        "minimum_shared_record_mutual_information_bits": min(
            row["shared_record_mutual_information_bits"] for row in shared_rows
        ),
        "maximum_shared_record_mutual_information_bits": max(
            row["shared_record_mutual_information_bits"] for row in shared_rows
        ),
        "maximum_independent_record_mutual_information_bits": max(
            abs(row["independent_record_mutual_information_bits"])
            for row in shared_rows
        ),
        "maximum_conditional_factorization_residual": max(
            row["conditional_factorization_residual"] for row in shared_rows
        ),
    }
    decision = {
        "cap_effects_are_projective": (
            summary["maximum_effect_projector_residual"] < TOL
        ),
        "neutral_extension_repeats_same_observable": (
            summary["maximum_neutral_cap_effect_residual"] < TOL
        ),
        "nested_joint_is_strongly_positive_and_normalized": (
            summary["minimum_nested_joint_eigenvalue"] > -TOL
            and summary["maximum_nested_normalization_residual"] < TOL
        ),
        "nested_marginals_and_direct_staged_reads_agree": max(
            summary["maximum_nested_first_marginal_residual"],
            summary["maximum_nested_second_marginal_residual"],
            summary["maximum_nested_order_residual"],
        ) < TOL,
        "durable_read_is_repeatable": (
            summary["maximum_repeat_mismatch_probability"] < TOL
        ),
        "unread_nested_boundary_recovers_classical_growth": (
            summary["maximum_nested_unread_classical_residual"] < TOL
        ),
        "disjoint_joint_is_strongly_positive_and_normalized": (
            summary["minimum_disjoint_joint_eigenvalue"] > -TOL
            and summary["maximum_disjoint_normalization_residual"] < TOL
        ),
        "disjoint_marginals_are_no_signalling": max(
            summary["maximum_disjoint_first_marginal_residual"],
            summary["maximum_disjoint_second_marginal_residual"],
        ) < TOL,
        "spacelike_order_independence_passes": (
            summary["maximum_spacelike_swap_residual"] < TOL
        ),
        "shared_record_correlations_are_common_cause": (
            summary["minimum_shared_record_mutual_information_bits"] > TOL
            and summary["maximum_conditional_factorization_residual"] < TOL
            and summary["maximum_independent_record_mutual_information_bits"] < TOL
        ),
        "effects_alone_do_not_determine_composition": (
            summary["maximum_reset_effect_residual"] < TOL
            and summary["minimum_reset_repeat_mismatch_probability"] > 1.0 - TOL
            and summary["maximum_reset_second_marginal_residual"] > TOL
        ),
        "durable_completed_region_composition_passes": False,
    }
    decision["durable_completed_region_composition_passes"] = all(
        value for key, value in decision.items()
        if key != "durable_completed_region_composition_passes"
    )
    result = {
        "experiment": "two completed-region composition gate",
        "premortem": {
            "analytical_test_first": (
                "completeness fixes first marginals; rank-one repeatability "
                "selects the Lueders update up to outcome phases"
            ),
            "observable": (
                "joint outcome decoherence functional and its one-region marginals"
            ),
            "smuggled_assumption_FLAG": (
                "an effect does not fix state update; durable nondemolition is "
                "an explicit operational axiom, not yet derived from CST"
            ),
            "algorithm_artifact": (
                "all cap embeddings, CSG families, and record values are censused"
            ),
            "effect_size": (
                "repeat mismatch, marginal residuals, and record mutual information"
            ),
            "simplest_alternative": (
                "independent tensor products are a control; shared-record and "
                "nested cases carry the discriminating content"
            ),
            "falsifier": (
                "negative joint kernel, failed marginal, spacelike order effect, "
                "or neutral read mismatch"
            ),
        },
        "construction": {
            "nested_update": "K_a=sqrt(E_a), D_ab=C^* K_a^* K_b^* K_b K_a C",
            "disjoint_update": "D_ab=D_a tensor D_b",
            "shared_record": (
                "regions are conditionally independent given h but use one "
                "classical durable record block"
            ),
            "negative_control": (
                "outcome-reset Kraus maps have identical effects but flip the "
                "carrier before the second neutral read"
            ),
        },
        "summary": summary,
        "decision": decision,
        "nested_rows": nested,
        "disjoint_summary_rows": disjoint_summary_rows,
        "shared_record_rows": shared_rows,
        "verdict": (
            "The rank-one cap effects admit a composable durable Lueders "
            "instrument. Nested neutral reads are nondemolition; disjoint "
            "regions are no-signalling and order-independent; a shared durable "
            "record creates only conditional common-cause correlations. The "
            "reset control proves that the effects alone do not derive this "
            "composition law."
            if decision["durable_completed_region_composition_passes"] else
            "At least one two-region operational consistency gate fails."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== completed-region composition gate ===")
    print("nested/disjoint record instances:",
          summary["nested_record_instances"],
          summary["disjoint_record_pair_instances"])
    print("nested marginal/order residuals:",
          summary["maximum_nested_first_marginal_residual"],
          summary["maximum_nested_second_marginal_residual"],
          summary["maximum_nested_order_residual"])
    print("durable/reset mismatch probabilities:",
          summary["maximum_repeat_mismatch_probability"],
          summary["minimum_reset_repeat_mismatch_probability"])
    print("disjoint marginal/swap residuals:",
          summary["maximum_disjoint_first_marginal_residual"],
          summary["maximum_disjoint_second_marginal_residual"],
          summary["maximum_spacelike_swap_residual"])
    print("shared-record mutual information range (bits):",
          summary["minimum_shared_record_mutual_information_bits"],
          summary["maximum_shared_record_mutual_information_bits"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
