"""Trace-preserving real-space RG on the affine-covariant append CP cone.

The local append channel preserves the old boundary label B and appends g.
Two copies therefore produce B,g,h.  Tracing the shared internal ledger g
defines an honest CPTP coarse-graining on the basis-preserving Choi body:

  R(X)_{B,B'}(h,h') = sum_g X_{B,B'}(g,g) X_{g,g}(h,h').

For a pure CP1 kernel, resolving g in the Fourier basis gives nine complete
syndrome branches.  The uniform branch is the conditional A^2/3 fold studied
previously; the other eight branches restore trace preservation.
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
    closed_histories,
    gl2,
    hesse_frame,
    permutation_matrix,
    quotient_fold,
)
from append_only_kernel_rg_gate import normalize_coupling  # noqa: E402


TOL = 1.0e-10
N = 9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def amplitude_matrix(u, v):
    off_diagonal = v / np.sqrt(8.0)
    matrix = np.full((N, N), off_diagonal, dtype=complex)
    np.fill_diagonal(matrix, u)
    return matrix


def cp1_choi(u, v):
    amplitudes = amplitude_matrix(u, v)
    vector = amplitudes.reshape(N * N)
    return np.outer(vector, vector.conj())


def rg_compose(first, second):
    """Compose two homogeneous append kernels and trace their shared label."""
    first4 = np.asarray(first).reshape(N, N, N, N)
    second4 = np.asarray(second).reshape(N, N, N, N)
    shared_diagonal = np.einsum("igjg->ijg", first4)
    conditional_outputs = np.einsum("ghgk->ghk", second4)
    result4 = np.einsum(
        "ijg,ghk->ihjk", shared_diagonal, conditional_outputs
    )
    return result4.reshape(N * N, N * N)


def rg_square(choi):
    return rg_compose(choi, choi)


def diagonal_output_blocks(choi):
    choi4 = np.asarray(choi).reshape(N, N, N, N)
    return np.asarray([choi4[b, :, b, :] for b in range(N)])


def conserved_marginals(choi):
    choi4 = np.asarray(choi).reshape(N, N, N, N)
    boundary_correlation = np.einsum("igjg->ij", choi4)
    mean_output = np.mean(diagonal_output_blocks(choi), axis=0)
    return boundary_correlation, mean_output


def product_fixed_point(boundary_correlation, mean_output):
    result4 = np.einsum(
        "ij,hk->ihjk", boundary_correlation, mean_output
    )
    return result4.reshape(N * N, N * N)


def invariant_output(q):
    plus = np.ones(N, dtype=complex) / np.sqrt(N)
    uniform = np.outer(plus, plus.conj())
    contrast = np.eye(N, dtype=complex) - uniform
    return q * uniform + ((1.0 - q) / 8.0) * contrast


def invariant_boundary_correlation(t):
    return (1.0 - t) * np.eye(N, dtype=complex) + t * np.ones(
        (N, N), dtype=complex
    )


def trace_preservation_residual(choi):
    return max(
        abs(np.trace(block) - 1.0)
        for block in diagonal_output_blocks(choi)
    )


def normalized_frobenius_distance(first, second):
    scale = max(np.linalg.norm(first), np.linalg.norm(second), TOL)
    return float(np.linalg.norm(first - second) / scale)


def affine_mapping(labels, matrix, translation):
    index = {label: position for position, label in enumerate(labels)}
    return tuple(
        index[tuple((matrix @ np.asarray(label, dtype=int)
                     + np.asarray(translation, dtype=int)) % MOD)]
        for label in labels
    )


def pair_mappings(labels):
    mappings = []
    for matrix in gl2():
        for translation in labels:
            mapping = affine_mapping(labels, matrix, translation)
            mappings.append(tuple(
                mapping[first] * N + mapping[second]
                for first in range(N) for second in range(N)
            ))
    return tuple(mappings)


def covariance_residual(choi, mappings):
    return max(
        max_abs(choi[np.ix_(mapping, mapping)] - choi)
        for mapping in mappings
    )


def twirled_random_choi(rng, mappings, seed_rank):
    factor = (
        rng.normal(size=(N * N, seed_rank))
        + 1j * rng.normal(size=(N * N, seed_rank))
    )
    seed = factor @ factor.conj().T
    twirled = sum(
        seed[np.ix_(mapping, mapping)] for mapping in mappings
    ) / len(mappings)
    normalization = float(np.trace(
        twirled.reshape(N, N, N, N)[0, :, 0, :]
    ).real)
    return (twirled / normalization + twirled.conj().T / normalization) / 2.0


def terminal_hesse_probability(choi, closer, terminal_effect):
    pair_density = choi / N
    history_density = closer @ pair_density @ closer.conj().T
    return float(np.trace(terminal_effect @ history_density).real)


def fourier_syndrome_instrument(labels, u, v):
    amplitudes = amplitude_matrix(u, v)
    omega = np.exp(2j * np.pi / MOD)
    fourier = np.asarray([
        [omega ** ((sx * yx + sy * yy) % MOD) / np.sqrt(N)
         for yx, yy in labels]
        for sx, sy in labels
    ], dtype=complex)
    branches = np.einsum(
        "sy,xy,yz->sxz", fourier.conj(), amplitudes, amplitudes
    )
    # The old x label is retained, so distinct input columns are orthogonal.
    dilation = np.zeros((N * N * N, N), dtype=complex)
    for syndrome in range(N):
        for old in range(N):
            for new in range(N):
                row = (old * N + new) * N + syndrome
                dilation[row, old] = branches[syndrome, old, new]
    return branches, dilation


def choi_from_syndrome_branches(branches):
    result4 = np.einsum("sih,sjk->ihjk", branches, branches.conj())
    return result4.reshape(N * N, N * N)


def scalar_invariants(choi):
    boundary, output = conserved_marginals(choi)
    plus = np.ones(N, dtype=complex) / np.sqrt(N)
    q = float(np.vdot(plus, output @ plus).real)
    t = float(np.mean(boundary[~np.eye(N, dtype=bool)]).real)
    return t, q


def main():
    labels, _states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    history_index = {history: position for position, history in enumerate(histories)}
    pair_labels = tuple((first, second) for first in labels for second in labels)

    # Exact incidence-conserving closer for the effective append.
    closer = np.zeros((len(histories), N * N), dtype=complex)
    for column, (first, second) in enumerate(pair_labels):
        closing = tuple((-(a + b)) % MOD for a, b in zip(first, second))
        closer[history_index[(first, second, closing)], column] = 1.0
    fold, _quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    terminal_effect = terminal_map.conj().T @ terminal_map

    mappings = pair_mappings(labels)
    plus = np.ones(N, dtype=complex) / np.sqrt(N)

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

    # Complete syndrome audit for every pure kernel.
    syndrome_rows = []
    maximum_instrument_tp_residual = 0.0
    maximum_branch_reconstruction_residual = 0.0
    maximum_uniform_branch_residual = 0.0
    maximum_failure_orbit_spread = 0.0
    for name, (u, v) in cp1_samples.items():
        branches, dilation = fourier_syndrome_instrument(labels, u, v)
        choi = cp1_choi(u, v)
        renormalized = rg_square(choi)
        reconstructed = choi_from_syndrome_branches(branches)
        probabilities = np.sum(abs(branches) ** 2, axis=2)
        syndrome_probabilities = np.mean(probabilities, axis=1)
        old_label_spread = max_abs(
            probabilities - syndrome_probabilities[:, None]
        )
        failure_spread = max_abs(
            syndrome_probabilities[1:] - np.mean(syndrome_probabilities[1:])
        )
        amplitudes = amplitude_matrix(u, v)
        uniform_expected = amplitudes @ amplitudes / np.sqrt(N)
        maximum_instrument_tp_residual = max(
            maximum_instrument_tp_residual,
            max_abs(dilation.conj().T @ dilation - np.eye(N)),
        )
        maximum_branch_reconstruction_residual = max(
            maximum_branch_reconstruction_residual,
            max_abs(reconstructed - renormalized),
        )
        maximum_uniform_branch_residual = max(
            maximum_uniform_branch_residual,
            max_abs(branches[0] - uniform_expected),
        )
        maximum_failure_orbit_spread = max(
            maximum_failure_orbit_spread, old_label_spread, failure_spread
        )
        syndrome_rows.append({
            "kernel": name,
            "uniform_fold_probability": float(syndrome_probabilities[0]),
            "each_nonzero_syndrome_probability": float(
                np.mean(syndrome_probabilities[1:])
            ),
            "total_probability": float(np.sum(syndrome_probabilities)),
        })

    # Exact invariant checks and iterations from pure and generic mixed inputs.
    rng = np.random.default_rng(20260825)
    samples = {
        f"CP1_{name}": cp1_choi(*coupling)
        for name, coupling in cp1_samples.items()
    }
    for rank in (1, 3, 12, 81):
        samples[f"twirled_random_rank_{rank}"] = twirled_random_choi(
            rng, mappings, rank
        )

    flow_rows = []
    maximum_tp_residual = 0.0
    maximum_psd_violation = 0.0
    maximum_covariance_residual = 0.0
    maximum_boundary_invariant_residual = 0.0
    maximum_output_invariant_residual = 0.0
    maximum_fixed_manifold_residual = 0.0
    generic_final_product_distance = 0.0
    for name, initial in samples.items():
        initial_boundary, initial_output = conserved_marginals(initial)
        target = product_fixed_point(initial_boundary, initial_output)
        fixed_residual = normalized_frobenius_distance(
            rg_square(target), target
        )
        maximum_fixed_manifold_residual = max(
            maximum_fixed_manifold_residual, fixed_residual
        )
        current = initial
        iterations = []
        for step in range(9):
            boundary, output = conserved_marginals(current)
            blocks = diagonal_output_blocks(current)
            block_spread = max(
                normalized_frobenius_distance(block, output)
                for block in blocks
            )
            t, q = scalar_invariants(current)
            eigenvalues = np.linalg.eigvalsh(current)
            iterations.append({
                "step": step,
                "boundary_coherence_t": t,
                "mean_output_uniform_weight_q": q,
                "distance_to_marginal_product_fixed_point": (
                    normalized_frobenius_distance(current, target)
                ),
                "conditional_output_block_spread": block_spread,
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
            maximum_boundary_invariant_residual = max(
                maximum_boundary_invariant_residual,
                max_abs(boundary - initial_boundary),
            )
            maximum_output_invariant_residual = max(
                maximum_output_invariant_residual,
                max_abs(output - initial_output),
            )
            if step < 8:
                current = rg_square(current)
        is_copy_exception = name == "CP1_copy"
        if not is_copy_exception:
            generic_final_product_distance = max(
                generic_final_product_distance,
                iterations[-1]["distance_to_marginal_product_fixed_point"],
            )
        flow_rows.append({
            "kernel": name,
            "copy_nonmixing_exception": is_copy_exception,
            "iterations": iterations,
        })

    # Exhibit the exact two-parameter fixed rectangle T(t) tensor sigma(q).
    fixed_grid_rows = []
    for t in (-1.0 / 8.0, 0.0, 0.4, 1.0):
        for q in (0.0, 1.0 / 9.0, 0.5, 1.0):
            fixed = product_fixed_point(
                invariant_boundary_correlation(t), invariant_output(q)
            )
            fixed_grid_rows.append({
                "t": t,
                "q": q,
                "RG_residual": normalized_frobenius_distance(
                    rg_square(fixed), fixed
                ),
                "TP_residual": trace_preservation_residual(fixed),
                "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(fixed))),
            })

    maximum_fixed_grid_residual = max(
        row["RG_residual"] for row in fixed_grid_rows
    )
    minimum_fixed_grid_eigenvalue = min(
        row["minimum_eigenvalue"] for row in fixed_grid_rows
    )

    result = {
        "experiment": (
            "complete syndrome and trace-preserving RG on the 26-dimensional "
            "affine-covariant append CP cone"
        ),
        "exact_RG": {
            "formula": (
                "R(X)_[B,B'](h,h') = sum_g X_[B,B'](g,g) "
                "X_[g,g](h,h')"
            ),
            "physical_operation": (
                "compose two append channels while retaining old B, then trace "
                "only the shared internal ledger g"
            ),
            "uniform_syndrome_branch": "B_0=A^2/3",
            "full_instrument": "nine Fourier syndromes s in F3^2",
        },
        "complete_syndrome_audit": {
            "samples": syndrome_rows,
            "maximum_isometry_TP_residual": maximum_instrument_tp_residual,
            "maximum_branch_reconstruction_residual": (
                maximum_branch_reconstruction_residual
            ),
            "maximum_uniform_A2_over_3_residual": maximum_uniform_branch_residual,
            "maximum_nonzero_syndrome_orbit_spread": (
                maximum_failure_orbit_spread
            ),
        },
        "conserved_marginals": {
            "boundary_correlation": "T_[B,B']=Tr X_[B,B']",
            "mean_output": "sigma_bar=(1/9) sum_B X_[B,B]",
            "covariant_scalar_coordinates": {
                "t": "common off-diagonal entry of T, -1/8 <= t <= 1",
                "q": "<+|sigma_bar|+>, 0 <= q <= 1",
            },
            "reason": (
                "trace preservation conserves T; affine covariance makes the "
                "classical diagonal kernel doubly stochastic and conserves sigma_bar"
            ),
            "maximum_boundary_conservation_residual": (
                maximum_boundary_invariant_residual
            ),
            "maximum_mean_output_conservation_residual": (
                maximum_output_invariant_residual
            ),
        },
        "fixed_manifold": {
            "family": "X_[B,B'] = T(t)_[B,B'] sigma(q)",
            "dimension_exhibited": 2,
            "parameter_rectangle": "-1/8 <= t <= 1 and 0 <= q <= 1",
            "maximum_symbolic_family_numeric_residual": (
                maximum_fixed_grid_residual
            ),
            "minimum_grid_eigenvalue": minimum_fixed_grid_eigenvalue,
            "grid": fixed_grid_rows,
        },
        "full_cone_flows": {
            "samples": flow_rows,
            "maximum_TP_residual": maximum_tp_residual,
            "maximum_PSD_violation": maximum_psd_violation,
            "maximum_affine_covariance_residual": maximum_covariance_residual,
            "maximum_target_fixed_residual": maximum_fixed_manifold_residual,
            "maximum_noncopy_final_product_distance": (
                generic_final_product_distance
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "the exact Choi composition law and two invariants are derived "
                "before iteration"
            ),
            "observable": (
                "TP/PSD/covariance, conserved channel marginals, distance to a "
                "fixed channel, and the terminal Hesse response"
            ),
            "smuggled_assumption": (
                "homogeneous binary blocking and tracing the shared append ledger "
                "are the declared coarse-graining choice"
            ),
            "algorithm_artifact": (
                "random cone points only test the exact identities and convergence; "
                "the fixed manifold is analytic"
            ),
            "effect_size": (
                "the surviving invariants span their full order-one positivity ranges"
            ),
            "simplest_alternative": (
                "the flow is channel mixing with conserved marginals, not evidence "
                "for emergent gravity"
            ),
            "falsifier": (
                "drift of T or sigma_bar, CP/TP failure, or failure of mixing "
                "noncopying samples toward their marginal product"
            ),
        },
    }

    result["gates"] = {
        "all_nine_syndromes_form_a_complete_instrument": (
            maximum_instrument_tp_residual < TOL
            and maximum_branch_reconstruction_residual < TOL
            and maximum_uniform_branch_residual < TOL
            and maximum_failure_orbit_spread < TOL
        ),
        "RG_preserves_the_full_covariant_CP_cone": (
            maximum_tp_residual < TOL
            and maximum_psd_violation < TOL
            and maximum_covariance_residual < TOL
        ),
        "two_channel_marginals_are_exactly_conserved": (
            maximum_boundary_invariant_residual < TOL
            and maximum_output_invariant_residual < TOL
        ),
        "at_least_a_two_parameter_fixed_manifold_exists": (
            maximum_fixed_grid_residual < TOL
            and minimum_fixed_grid_eigenvalue > -TOL
        ),
        "generic_tested_noncopying_channels_mix_to_their_marginal_product": (
            generic_final_product_distance < 1.0e-6
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "the conditional r->r^2 phase selection is postselection: the complete "
        "trace-preserving RG conserves two order-one channel marginals and has "
        "at least a two-parameter fixed manifold; generic mixing channels erase "
        "correlations but cannot flow to a unique Haar kernel"
    )

    output_path = HERE / "append_only_trace_preserving_rg_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
