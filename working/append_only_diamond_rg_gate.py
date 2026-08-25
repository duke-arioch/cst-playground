"""Trace-preserving RG for the minimal append-only causal diamond.

From an old boundary label B, two incomparable append channels independently
write g and h.  The affine-natural, branch-symmetric incidence closer is the
torsor/heap operation

    k = g + h - B,

equivalently B-g-h+k=0.  The durable g,h records are traced, never coherently
identified or postselected.  For a basis-preserving Choi matrix X this gives

  D(X)_[B,B'](k,k') = sum_{g,h}
      X_[B,B'](g,g) X_[B,B'](h,h)
      1[k=g+h-B] 1[k'=g+h-B'].
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    gl2,
    hesse_frame,
)
from append_only_kernel_rg_gate import normalize_coupling  # noqa: E402
from append_only_trace_preserving_rg_gate import (  # noqa: E402
    N,
    TOL,
    affine_mapping,
    covariance_residual,
    cp1_choi,
    diagonal_output_blocks,
    pair_mappings,
    terminal_hesse_probability,
    trace_preservation_residual,
    twirled_random_choi,
)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def label_add(first, second):
    return tuple((a + b) % MOD for a, b in zip(first, second))


def label_subtract(first, second):
    return tuple((a - b) % MOD for a, b in zip(first, second))


def heap_join(base, first, second):
    return label_subtract(label_add(first, second), base)


def diamond_rg(choi, labels):
    """Fork twice from B, join by k=g+h-B, and trace durable g,h."""
    index = {label: position for position, label in enumerate(labels)}
    choi4 = np.asarray(choi).reshape(N, N, N, N)
    diagonal = np.einsum("igjg->ijg", choi4)
    result4 = np.zeros((N, N, N, N), dtype=complex)
    for old in range(N):
        for old_prime in range(N):
            for first in range(N):
                for second in range(N):
                    new = index[heap_join(
                        labels[old], labels[first], labels[second]
                    )]
                    new_prime = index[heap_join(
                        labels[old_prime], labels[first], labels[second]
                    )]
                    result4[old, new, old_prime, new_prime] += (
                        diagonal[old, old_prime, first]
                        * diagonal[old, old_prime, second]
                    )
    return result4.reshape(N * N, N * N)


def amplitude_matrix(u, v):
    off_diagonal = v / np.sqrt(8.0)
    result = np.full((N, N), off_diagonal, dtype=complex)
    np.fill_diagonal(result, u)
    return result


def pure_diamond_dilation(labels, u, v, reverse_branches=False):
    """Keep B,g,h,k; only g,h are later traced."""
    index = {label: position for position, label in enumerate(labels)}
    amplitudes = amplitude_matrix(u, v)
    # Output order is B,k,g,h so tracing the final two registers is immediate.
    dilation = np.zeros((N ** 4, N), dtype=complex)
    for old in range(N):
        for first in range(N):
            for second in range(N):
                branch_one, branch_two = (
                    (second, first) if reverse_branches else (first, second)
                )
                new = index[heap_join(
                    labels[old], labels[first], labels[second]
                )]
                row = ((old * N + new) * N + first) * N + second
                dilation[row, old] = (
                    amplitudes[old, branch_one]
                    * amplitudes[old, branch_two]
                )
    return dilation


def trace_branch_records(dilation):
    tensor = dilation.reshape(N, N, N, N, N)
    # W[B,k,g,h,input]; old B equals input on support.
    result4 = np.zeros((N, N, N, N), dtype=complex)
    for old in range(N):
        for old_prime in range(N):
            for new in range(N):
                for new_prime in range(N):
                    result4[old, new, old_prime, new_prime] = np.vdot(
                        tensor[old_prime, new_prime, :, :, old_prime],
                        tensor[old, new, :, :, old],
                    )
    return result4.reshape(N * N, N * N)


def trace_marginals(choi):
    choi4 = np.asarray(choi).reshape(N, N, N, N)
    boundary = np.einsum("igjg->ij", choi4)
    mean_output = np.mean(diagonal_output_blocks(choi), axis=0)
    return boundary, mean_output


def classical_parameters(choi):
    choi4 = np.asarray(choi).reshape(N, N, N, N)
    alpha = float(np.mean([
        choi4[old, old, old, old].real for old in range(N)
    ]))
    beta = (1.0 - alpha) / 8.0
    contrast = alpha - beta
    return alpha, beta, contrast


def offdiagonal_output_residual(choi):
    blocks = diagonal_output_blocks(choi)
    return max_abs(blocks - blocks * np.eye(N)[None, :, :])


def offboundary_block_residual(choi):
    choi4 = np.asarray(choi).reshape(N, N, N, N)
    maximum = 0.0
    for old in range(N):
        for old_prime in range(N):
            if old != old_prime:
                maximum = max(maximum, max_abs(choi4[old, :, old_prime, :]))
    return maximum


def classical_uniform_choi():
    return np.eye(N * N, dtype=complex) / N


def dephased_copy_choi():
    result4 = np.zeros((N, N, N, N), dtype=complex)
    for old in range(N):
        result4[old, old, old, old] = 1.0
    return result4.reshape(N * N, N * N)


def normalized_frobenius_distance(first, second):
    scale = max(np.linalg.norm(first), np.linalg.norm(second), TOL)
    return float(np.linalg.norm(first - second) / scale)


def classical_mutual_information_bits(alpha):
    probabilities = [alpha] + [(1.0 - alpha) / 8.0] * 8
    entropy = -sum(
        probability * np.log2(probability)
        for probability in probabilities if probability > TOL
    )
    return float(np.log2(N) - entropy)


def build_closer(labels, histories):
    history_index = {history: position for position, history in enumerate(histories)}
    closer = np.zeros((len(histories), N * N), dtype=complex)
    for old in range(N):
        for new in range(N):
            closing = tuple(
                (-(a + b)) % MOD for a, b in zip(labels[old], labels[new])
            )
            closer[history_index[(labels[old], labels[new], closing)],
                   old * N + new] = 1.0
    return closer


def main():
    labels, _states, comparison, _parity = hesse_frame()
    from append_only_hesse_cech_descent_gate import (  # noqa: E402
        closed_histories,
        quotient_fold,
    )
    histories = closed_histories(labels)
    closer = build_closer(labels, histories)
    fold, _quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    terminal_effect = terminal_map.conj().T @ terminal_map
    mappings = pair_mappings(labels)

    # The join is an exact affine torsor morphism and has zero diamond flux.
    maximum_flux_residual = 0
    maximum_join_affine_residual = 0
    maximum_branch_swap_residual = 0
    for base in labels:
        for first in labels:
            for second in labels:
                joined = heap_join(base, first, second)
                flux = tuple(
                    (a - b - c + d) % MOD
                    for a, b, c, d in zip(base, first, second, joined)
                )
                maximum_flux_residual = max(maximum_flux_residual, max(flux))
                maximum_branch_swap_residual = max(
                    maximum_branch_swap_residual,
                    max(abs(a - b) for a, b in zip(
                        joined, heap_join(base, second, first)
                    )),
                )
                for matrix in gl2():
                    for translation in labels:
                        mapping = affine_mapping(labels, matrix, translation)
                        index = {label: position for position, label in enumerate(labels)}
                        mapped_join = labels[mapping[index[joined]]]
                        join_of_mapped = heap_join(
                            labels[mapping[index[base]]],
                            labels[mapping[index[first]]],
                            labels[mapping[index[second]]],
                        )
                        maximum_join_affine_residual = max(
                            maximum_join_affine_residual,
                            max(abs(a - b) for a, b in zip(
                                mapped_join, join_of_mapped
                            )),
                        )

    sqrt72 = np.sqrt(72.0)
    cp1_samples = {
        "copy": (1.0 + 0j, 0.0 + 0j),
        "all_distinct": (0.0 + 0j, 1.0 + 0j),
        "Haar": (1.0 / 3.0, np.sqrt(8.0) / 3.0),
        "generic_real": normalize_coupling(np.sqrt(0.4), np.sqrt(0.6)),
        "phase_twisted": normalize_coupling(
            1.0 / np.sqrt(2.0), 1j / np.sqrt(2.0)
        ),
        "contrast_complement": (-8.0 / sqrt72, np.sqrt(8.0) / sqrt72),
    }

    # Pure dilation audit: no branch is selected and both branch orders agree.
    dilation_rows = []
    maximum_dilation_isometry_residual = 0.0
    maximum_dilation_reconstruction_residual = 0.0
    maximum_dilation_swap_residual = 0.0
    for name, coupling in cp1_samples.items():
        dilation = pure_diamond_dilation(labels, *coupling)
        reverse = pure_diamond_dilation(
            labels, *coupling, reverse_branches=True
        )
        reconstructed = trace_branch_records(dilation)
        expected = diamond_rg(cp1_choi(*coupling), labels)
        isometry_residual = max_abs(
            dilation.conj().T @ dilation - np.eye(N)
        )
        reconstruction_residual = max_abs(reconstructed - expected)
        swap_residual = max_abs(dilation - reverse)
        maximum_dilation_isometry_residual = max(
            maximum_dilation_isometry_residual, isometry_residual
        )
        maximum_dilation_reconstruction_residual = max(
            maximum_dilation_reconstruction_residual,
            reconstruction_residual,
        )
        maximum_dilation_swap_residual = max(
            maximum_dilation_swap_residual, swap_residual
        )
        dilation_rows.append({
            "kernel": name,
            "isometry_residual": isometry_residual,
            "branch_swap_residual": swap_residual,
            "traced_channel_reconstruction_residual": reconstruction_residual,
        })

    rng = np.random.default_rng(20260825)
    samples = {
        f"CP1_{name}": cp1_choi(*coupling)
        for name, coupling in cp1_samples.items()
    }
    for rank in (1, 3, 12, 81):
        samples[f"twirled_random_rank_{rank}"] = twirled_random_choi(
            rng, mappings, rank
        )

    uniform_target = classical_uniform_choi()
    copy_target = dephased_copy_choi()
    flow_rows = []
    maximum_tp_residual = 0.0
    maximum_psd_violation = 0.0
    maximum_covariance_residual = 0.0
    maximum_first_step_boundary_reset_residual = 0.0
    maximum_first_step_output_reset_residual = 0.0
    maximum_first_step_output_dephasing_residual = 0.0
    maximum_second_step_classicalization_residual = 0.0
    maximum_contrast_squaring_residual = 0.0
    maximum_noncopy_final_uniform_distance = 0.0
    for name, initial in samples.items():
        current = initial
        iterations = []
        previous_contrast = None
        for step in range(9):
            boundary, mean_output = trace_marginals(current)
            alpha, beta, contrast = classical_parameters(current)
            eigenvalues = np.linalg.eigvalsh(current)
            iterations.append({
                "step": step,
                "alpha_equal_output_probability": alpha,
                "classical_contrast_s": contrast,
                "boundary_offdiagonal_trace_norm": max_abs(
                    boundary - np.diag(np.diag(boundary))
                ),
                "mean_output_uniform_weight_q": float(np.vdot(
                    np.ones(N) / np.sqrt(N),
                    mean_output @ (np.ones(N) / np.sqrt(N)),
                ).real),
                "output_coherence_residual": offdiagonal_output_residual(current),
                "offboundary_block_residual": offboundary_block_residual(current),
                "distance_to_classical_uniform": (
                    normalized_frobenius_distance(current, uniform_target)
                ),
                "distance_to_dephased_copy": (
                    normalized_frobenius_distance(current, copy_target)
                ),
                "boundary_output_mutual_information_bits": (
                    classical_mutual_information_bits(alpha)
                ),
                "terminal_Hesse_probability": terminal_hesse_probability(
                    current, closer, terminal_effect
                ),
                "Choi_rank": int(np.sum(eigenvalues > TOL)),
                "minimum_eigenvalue": float(np.min(eigenvalues)),
            })
            maximum_tp_residual = max(
                maximum_tp_residual, trace_preservation_residual(current)
            )
            maximum_psd_violation = max(
                maximum_psd_violation, max(0.0, float(-np.min(eigenvalues)))
            )
            maximum_covariance_residual = max(
                maximum_covariance_residual,
                covariance_residual(current, mappings),
            )
            if previous_contrast is not None and step >= 3:
                maximum_contrast_squaring_residual = max(
                    maximum_contrast_squaring_residual,
                    abs(contrast - previous_contrast ** 2),
                )
            if step == 8:
                break
            current = diamond_rg(current, labels)
            if step == 0:
                reset_boundary, reset_output = trace_marginals(current)
                maximum_first_step_boundary_reset_residual = max(
                    maximum_first_step_boundary_reset_residual,
                    max_abs(reset_boundary - np.eye(N)),
                )
                maximum_first_step_output_reset_residual = max(
                    maximum_first_step_output_reset_residual,
                    max_abs(reset_output - np.eye(N) / N),
                )
                maximum_first_step_output_dephasing_residual = max(
                    maximum_first_step_output_dephasing_residual,
                    offdiagonal_output_residual(current),
                )
            if step == 1:
                maximum_second_step_classicalization_residual = max(
                    maximum_second_step_classicalization_residual,
                    offboundary_block_residual(current),
                    offdiagonal_output_residual(current),
                )
            previous_contrast = contrast

        is_copy = name == "CP1_copy"
        final_target = copy_target if is_copy else uniform_target
        final_distance = normalized_frobenius_distance(current, final_target)
        if not is_copy:
            maximum_noncopy_final_uniform_distance = max(
                maximum_noncopy_final_uniform_distance, final_distance
            )
        flow_rows.append({
            "kernel": name,
            "copy_exception": is_copy,
            "final_target": (
                "dephased_copy" if is_copy else "classical_uniform"
            ),
            "final_target_distance": final_distance,
            "iterations": iterations,
        })

    uniform_fixed_residual = normalized_frobenius_distance(
        diamond_rg(uniform_target, labels), uniform_target
    )
    copy_fixed_residual = normalized_frobenius_distance(
        diamond_rg(copy_target, labels), copy_target
    )

    result = {
        "experiment": (
            "minimal fork-and-join causal-diamond RG on the complete "
            "affine-covariant append CP cone"
        ),
        "diamond_geometry": {
            "fork": "two fresh Bell-local appends g,h conditioned on common B",
            "join": "k=g+h-B",
            "incidence_equation": "B-g-h+k=0",
            "records_traced": "durable internal branch records g,h",
            "maximum_flux_residual": maximum_flux_residual,
            "maximum_affine_naturality_residual": maximum_join_affine_residual,
            "maximum_branch_swap_residual": maximum_branch_swap_residual,
        },
        "exact_channel_map": {
            "formula": (
                "D(X)_[B,B'](k,k')=sum_[g,h] X_[B,B'](g,g) "
                "X_[B,B'](h,h) delta_[k,g+h-B] delta_[k',g+h-B']"
            ),
            "analytic_consequences": [
                "after one diamond T=I and mean_output=I/9",
                "after one diamond every diagonal output block is classical",
                "after two diamonds every off-boundary Choi block vanishes",
                "thereafter the full channel is in the classical covariant interval",
                "classical contrast obeys s->s^2",
            ],
        },
        "pure_dilation_audit": {
            "samples": dilation_rows,
            "maximum_isometry_residual": maximum_dilation_isometry_residual,
            "maximum_branch_order_residual": maximum_dilation_swap_residual,
            "maximum_channel_reconstruction_residual": (
                maximum_dilation_reconstruction_residual
            ),
        },
        "full_cone_flow": {
            "samples": flow_rows,
            "maximum_TP_residual": maximum_tp_residual,
            "maximum_PSD_violation": maximum_psd_violation,
            "maximum_affine_covariance_residual": maximum_covariance_residual,
            "maximum_first_step_boundary_reset_residual": (
                maximum_first_step_boundary_reset_residual
            ),
            "maximum_first_step_mean_output_reset_residual": (
                maximum_first_step_output_reset_residual
            ),
            "maximum_first_step_output_dephasing_residual": (
                maximum_first_step_output_dephasing_residual
            ),
            "maximum_second_step_classicalization_residual": (
                maximum_second_step_classicalization_residual
            ),
            "maximum_classical_contrast_squaring_residual": (
                maximum_contrast_squaring_residual
            ),
            "maximum_noncopy_final_uniform_distance": (
                maximum_noncopy_final_uniform_distance
            ),
        },
        "fixed_points": {
            "classical_uniform": {
                "RG_residual": uniform_fixed_residual,
                "stability": "globally attracting within every tested noncopying sector",
            },
            "dephased_copy": {
                "RG_residual": copy_fixed_residual,
                "stability": "isolated nonmixing endpoint",
            },
        },
        "premortem": {
            "analytical_test_first": (
                "the heap join and two-step classicalization are exact finite identities"
            ),
            "observable": (
                "channel CP/TP/covariance, channel marginals, Choi coherence, "
                "mutual information, and terminal Hesse response"
            ),
            "smuggled_assumption": (
                "fresh independent branch environments and homogeneous diamond "
                "blocking are the declared Bell-local sewing rule"
            ),
            "algorithm_artifact": (
                "branch orders and all affine maps are exhausted; random points "
                "only supplement exact channel identities"
            ),
            "effect_size": (
                "both serial marginals reset exactly and the full channel becomes "
                "classical after two blocks"
            ),
            "simplest_alternative": (
                "durable which-branch records cause ordinary environment-induced "
                "decoherence, not emergent quantum gravity"
            ),
            "falsifier": (
                "nonzero reset residual, surviving second-step Choi coherence, "
                "or failure of s->s^2 would refute the classification"
            ),
        },
    }

    result["gates"] = {
        "diamond_join_is_incidence_conserving_symmetric_and_affine_natural": (
            maximum_flux_residual == 0
            and maximum_join_affine_residual == 0
            and maximum_branch_swap_residual == 0
        ),
        "fork_join_has_a_complete_order_independent_dilation": (
            maximum_dilation_isometry_residual < TOL
            and maximum_dilation_swap_residual < TOL
            and maximum_dilation_reconstruction_residual < TOL
        ),
        "diamond_RG_preserves_the_covariant_CP_cone": (
            maximum_tp_residual < TOL
            and maximum_psd_violation < TOL
            and maximum_covariance_residual < TOL
        ),
        "one_diamond_resets_both_serial_marginals": (
            maximum_first_step_boundary_reset_residual < TOL
            and maximum_first_step_output_reset_residual < TOL
            and maximum_first_step_output_dephasing_residual < TOL
        ),
        "two_diamonds_force_the_full_channel_classical": (
            maximum_second_step_classicalization_residual < TOL
        ),
        "remaining_classical_flow_is_squaring": (
            maximum_contrast_squaring_residual < TOL
        ),
        "every_tested_noncopying_channel_flows_to_classical_uniform": (
            maximum_noncopy_final_uniform_distance < 1.0e-6
        ),
        "copy_and_uniform_are_the_two_classical_fixed_endpoints": (
            uniform_fixed_residual < TOL and copy_fixed_residual < TOL
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "genuine causal branching supplies a universal selector, but it selects "
        "the classical uniform append channel: durable which-branch memory resets "
        "both serial RG invariants and removes all channel coherence after two "
        "diamonds; exact copying is the sole nonmixing exception"
    )

    output_path = HERE / "append_only_diamond_rg_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
