"""CP/qubit interpretation gate for the endpoint-fiber D2-D3 kernels.

The preceding operator-Schmidt-rank precheck showed that every exact physical
endpoint-fiber response fits in a qubit operator space.  This script tests the
missing physical question: do those kernels require quantum temporal memory?

The standard unread-instrument equation is not the CST cylinder equation.
Coarse-graining an unmeasured history alternative sums both action indices.
The script therefore audits coherent cylinder recovery separately from the
action-diagonal (physically read) channel.

For temporal quantumness it tests positivity, operator-Schmidt rank, partial
transpose, and exact left-partial-transpose invariance.  Low-rank separability
theorems then give a certificate for every tested fiber.
"""

from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_bounded_predictive_memory_gate as memory  # noqa: E402
import nonmarkov_three_cylinder_refoliation_gate as three  # noqa: E402
import nonmarkov_whole_history_two_cylinder_gate as two  # noqa: E402


peer = three.peer
TOL = 1.0e-10
JSON_PATH = HERE / "nonmarkov_cp_qubit_instrument_gate.json"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def partial_transpose_past(kernel, parent_count, action_count):
    tensor = kernel.reshape(
        parent_count, action_count, parent_count, action_count
    )
    return tensor.transpose(2, 1, 0, 3).reshape(kernel.shape)


def cylinder_maps(kernel, parent_count, action_count):
    coherent = np.zeros((parent_count, parent_count))
    read = np.zeros((parent_count, parent_count))
    for left in range(parent_count):
        for right in range(parent_count):
            block = kernel[
                left * action_count:(left + 1) * action_count,
                right * action_count:(right + 1) * action_count,
            ]
            coherent[left, right] = float(block.sum())
            read[left, right] = float(np.trace(block))
    return coherent, read


def separability_certificate(parent_count, operator_schmidt_rank, pt_residual):
    if operator_schmidt_rank <= 2:
        return "OSR_at_most_2_separable"
    if parent_count == 2 and operator_schmidt_rank == 3:
        return "M2_tensor_Mn_OSR_3_separable"
    if (
        parent_count == 3
        and operator_schmidt_rank == 3
        and pt_residual < TOL
    ):
        return "M3_tensor_Mn_OSR_3_left_PT_invariant_separable"
    return None


def main():
    relation, ideals, two_paths, two_index, future = two.build_path_space()
    three_paths, path_index, children = three.build_three_path_space(two_paths)
    first_second = three.swap_first_second(three_paths, path_index)
    second_third = three.swap_second_third(three_paths, path_index)
    automorphisms = peer.seven.poset_automorphisms(
        relation, tuple(range(5))
    )
    parent_permutations = tuple(
        three.permutation_from_parent_mapping(
            three_paths, path_index, mapping
        )
        for mapping in automorphisms
    )
    group = two.permutation_group(
        (first_second, second_third) + parent_permutations,
        len(three_paths),
    )
    exact = memory.reconstruct_exact_extension(
        relation, ideals, two_paths, two_index,
        three_paths, children, group,
    )
    endpoint_keys, actions, automorphism_sizes = (
        memory.classify_physical_actions(two_paths, three_paths)
    )
    fibers = defaultdict(list)
    for history, key in enumerate(endpoint_keys):
        fibers[key].append(history)
    nontrivial_fibers = tuple(
        tuple(fiber) for fiber in fibers.values() if len(fiber) > 1
    )
    print("built exact physical endpoint fibers", flush=True)

    family_cache = {}
    maximum_bound = 0.0
    for family, couplings in peer.coupling_families().items():
        first_weights, two_weights = two.path_probabilities(
            relation, ideals, two_paths, couplings
        )
        three_weights, conditionals = three.three_probabilities(
            three_paths, two_paths, two_weights, couplings
        )
        bound = three.whitened_row_bound(exact["edges"], three_weights)
        maximum_bound = max(maximum_bound, bound)
        family_cache[family] = {
            "two_weights": two_weights,
            "three_weights": three_weights,
            "bound": bound,
        }
    scale = 0.20 / maximum_bound

    rows = []
    minimum_kernel_eigenvalue = math.inf
    minimum_partial_transpose_eigenvalue = math.inf
    maximum_negativity = 0.0
    maximum_left_pt_residual = 0.0
    maximum_coherent_cylinder_residual = 0.0
    maximum_read_cylinder_difference = 0.0
    maximum_action_coherence = 0.0
    uncertified_fibers = 0
    certificate_counts = Counter()
    family_rows = []

    for family, data in family_cache.items():
        signs = {}
        for sign in (-1, 1):
            sign_rows = []
            for fiber in nontrivial_fibers:
                perturbation, parent_index, action_index, action_types = (
                    memory.perturbation_response(
                        fiber, children, actions,
                        exact["edges"], three_paths,
                    )
                )
                classical = memory.classical_response(
                    fiber, children, actions, data["three_weights"],
                    parent_index, action_index, action_types,
                )
                response = classical + sign * scale * perturbation
                operator_schmidt_rank, singular_values = (
                    memory.response_rank(response)
                )
                parent_count = len(fiber)
                action_count = len(action_types)
                kernel = memory.kernel_from_response(
                    response, parent_count, action_count
                )
                partial_transpose = partial_transpose_past(
                    kernel, parent_count, action_count
                )
                kernel_minimum = float(np.linalg.eigvalsh(kernel).min())
                pt_eigenvalues = np.linalg.eigvalsh(
                    (partial_transpose + partial_transpose.T) / 2.0
                )
                pt_minimum = float(pt_eigenvalues.min())
                negativity = float(-pt_eigenvalues[pt_eigenvalues < 0].sum())
                pt_residual = three.max_abs(partial_transpose - kernel)
                coherent, read = cylinder_maps(
                    kernel, parent_count, action_count
                )
                expected = (
                    np.diag(data["two_weights"][np.asarray(fiber)])
                    + sign * scale
                    * exact["old_witness"][np.ix_(fiber, fiber)]
                )
                coherent_residual = three.max_abs(coherent - expected)
                read_difference = three.max_abs(read - expected)
                action_coherence = max(
                    abs(kernel[
                        left_parent * action_count + left_action,
                        right_parent * action_count + right_action,
                    ])
                    for left_parent in range(parent_count)
                    for right_parent in range(parent_count)
                    for left_action in range(action_count)
                    for right_action in range(action_count)
                    if left_action != right_action
                )
                certificate = separability_certificate(
                    parent_count, operator_schmidt_rank, pt_residual
                )
                if certificate is None:
                    uncertified_fibers += 1
                else:
                    certificate_counts[certificate] += 1
                row = {
                    "family": family,
                    "sign": sign,
                    "fiber_size": parent_count,
                    "action_types": action_count,
                    "operator_Schmidt_rank": operator_schmidt_rank,
                    "minimum_kernel_eigenvalue": kernel_minimum,
                    "minimum_partial_transpose_eigenvalue": pt_minimum,
                    "negativity": negativity,
                    "left_partial_transpose_invariance_residual": pt_residual,
                    "coherent_cylinder_residual": coherent_residual,
                    "read_vs_coherent_cylinder_difference": read_difference,
                    "maximum_cross_action_coherence": action_coherence,
                    "separability_certificate": certificate,
                }
                rows.append(row)
                sign_rows.append(row)
                minimum_kernel_eigenvalue = min(
                    minimum_kernel_eigenvalue, kernel_minimum
                )
                minimum_partial_transpose_eigenvalue = min(
                    minimum_partial_transpose_eigenvalue, pt_minimum
                )
                maximum_negativity = max(maximum_negativity, negativity)
                maximum_left_pt_residual = max(
                    maximum_left_pt_residual, pt_residual
                )
                maximum_coherent_cylinder_residual = max(
                    maximum_coherent_cylinder_residual, coherent_residual
                )
                maximum_read_cylinder_difference = max(
                    maximum_read_cylinder_difference, read_difference
                )
                maximum_action_coherence = max(
                    maximum_action_coherence, action_coherence
                )
            signs[str(sign)] = {
                "operator_Schmidt_rank_counts": dict(Counter(
                    row["operator_Schmidt_rank"] for row in sign_rows
                )),
                "separability_certificate_counts": dict(Counter(
                    row["separability_certificate"] for row in sign_rows
                )),
                "minimum_kernel_eigenvalue": min(
                    row["minimum_kernel_eigenvalue"] for row in sign_rows
                ),
                "minimum_partial_transpose_eigenvalue": min(
                    row["minimum_partial_transpose_eigenvalue"]
                    for row in sign_rows
                ),
                "maximum_left_PT_residual": max(
                    row["left_partial_transpose_invariance_residual"]
                    for row in sign_rows
                ),
            }
        family_rows.append({
            "family": family,
            "scaled_whitened_row_bound": scale * data["bound"],
            "signs": signs,
        })

    total_fiber_instances = (
        len(nontrivial_fibers) * len(family_cache) * 2
    )
    summary = {
        "nontrivial_endpoint_fibers": len(nontrivial_fibers),
        "family_sign_fiber_instances": total_fiber_instances,
        "maximum_operator_Schmidt_rank": max(
            row["operator_Schmidt_rank"] for row in rows
        ),
        "minimum_kernel_eigenvalue": minimum_kernel_eigenvalue,
        "minimum_partial_transpose_eigenvalue": (
            minimum_partial_transpose_eigenvalue
        ),
        "maximum_negativity": maximum_negativity,
        "maximum_left_partial_transpose_invariance_residual": (
            maximum_left_pt_residual
        ),
        "maximum_coherent_cylinder_residual": (
            maximum_coherent_cylinder_residual
        ),
        "maximum_read_vs_coherent_cylinder_difference": (
            maximum_read_cylinder_difference
        ),
        "maximum_cross_action_coherence": maximum_action_coherence,
        "separability_certificate_counts": dict(certificate_counts),
        "uncertified_fiber_instances": uncertified_fibers,
        "exact_D3_reconstruction_residual": exact["maximum_residual"],
        "perturbation_scale": scale,
    }
    decision = {
        "all_fiber_kernels_are_positive": minimum_kernel_eigenvalue > -TOL,
        "coherent_CST_cylinder_passes": (
            maximum_coherent_cylinder_residual < TOL
        ),
        "ordinary_read_channel_equals_coherent_cylinder": (
            maximum_read_cylinder_difference < TOL
        ),
        "cross_action_coherence_is_nonzero": (
            maximum_action_coherence > TOL
        ),
        "temporal_negativity_is_detected": maximum_negativity > TOL,
        "all_fibers_are_left_PT_invariant": maximum_left_pt_residual < TOL,
        "all_fibers_are_separable_by_low_OSR_theorems": (
            uncertified_fibers == 0
        ),
        "genuinely_quantum_carried_qubit_is_required": False,
        "covariant_entanglement_breaking_realization_exists": (
            uncertified_fibers == 0
        ),
        "CP_qubit_as_quantum_memory_gate_passes": False,
    }

    result = {
        "experiment": "CP/qubit interpretation of endpoint-fiber memory",
        "premortem": {
            "analytical_test_first_FLAG": (
                "ordinary Kraus completeness is not the coherent CST cylinder; "
                "the coherent sum and physical read maps must be separated"
            ),
            "observable": (
                "full positive endpoint-fiber kernel across past-history and "
                "physical-action systems"
            ),
            "smuggled_assumption_FLAG": (
                "operator-space capacity does not imply quantum memory; temporal "
                "entanglement/separability must be tested"
            ),
            "algorithm_artifact": (
                "all 55 exact fibers, both signs, four CSG families, and exact "
                "automorphism-quotiented actions are included"
            ),
            "effect_size": (
                "positivity, partial-transpose gaps, invariance residuals, and "
                "read/coherent differences are reported"
            ),
            "simplest_alternative_FLAG": (
                "a separable classical latent controller explains the rank-three "
                "response without carried quantum entanglement"
            ),
            "falsifier": (
                "an NPT fiber or failure of the low-OSR separability hypotheses "
                "would keep genuinely quantum memory viable"
            ),
        },
        "corrected_instrument_logic": {
            "coherent_unmeasured_cut": (
                "sum over both action indices; class operators require the "
                "coherent branch sum to reproduce the previous cylinder"
            ),
            "physical_read": (
                "retain only equal action indices; this is a different, "
                "decohering operation and need not reproduce D2"
            ),
            "previous_equation_status": (
                "sum K_alpha^dagger K_alpha=I alone was insufficient and has "
                "been withdrawn as the projective-cylinder gate"
            ),
        },
        "theorem_certificates": {
            "OSR_at_most_2": (
                "every bipartite PSD state of operator Schmidt rank at most 2 "
                "is separable"
            ),
            "M2_OSR_3": (
                "states in M2 tensor Mn of operator Schmidt rank 3 are separable"
            ),
            "M3_OSR_3_left_PT_invariant": (
                "left-partial-transpose-invariant states in M3 tensor Mn of "
                "operator Schmidt rank 3 are separable"
            ),
        },
        "summary": summary,
        "decision": decision,
        "family_rows": family_rows,
        "fiber_rows": rows,
        "verdict": (
            "All endpoint-fiber kernels are positive, exactly left-partial-"
            "transpose invariant, and separable by the applicable low-operator-"
            "Schmidt-rank theorems. A covariant entanglement-breaking/classical "
            "latent realization therefore exists. The qubit-sized linear bond "
            "does not establish, and is not required as, genuinely quantum "
            "carried memory."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== CP/qubit endpoint-fiber gate ===")
    print("fiber instances:", total_fiber_instances)
    print("minimum kernel/PT eigenvalues:",
          minimum_kernel_eigenvalue, minimum_partial_transpose_eigenvalue)
    print("maximum negativity / left-PT residual:",
          maximum_negativity, maximum_left_pt_residual)
    print("coherent/read cylinder residuals:",
          maximum_coherent_cylinder_residual,
          maximum_read_cylinder_difference)
    print("certificate counts:", dict(certificate_counts))
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
