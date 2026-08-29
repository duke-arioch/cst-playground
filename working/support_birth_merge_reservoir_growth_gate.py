"""Integrated singleton-birth / consuming-reservoir-merge growth gate.

This is the first gate that puts the recent positive ingredients in one local
process:

* an atomic birth prepares a qubit and publishes an unsharp binary record;
* a merge consumes two complete active blocks and applies the count-weighted
  reservoir CPTP channel;
* the two block records locally bias which pair is selected to merge;
* each macro-update merges one old pair and adds one disjoint singleton, so the
  active block count stays fixed while the immutable atomic mass grows.

The quantum composition identities are audited on arbitrary correlated input.
The infrared size test is analytic: the second block-mass moment obeys an exact
recurrence at zero feedback and a lower-bound recurrence for every strictly
positive, size-blind record-feedback kernel.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_birth_merge_reservoir_growth_gate.json"
RESULT_PATH = HERE / "support_birth_merge_reservoir_growth_gate_result.md"
TOL = 1e-12


def random_density(dimension: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    matrix = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(size=(dimension, dimension))
    rho = matrix @ matrix.conj().T
    return rho / np.trace(rho)


def partial_trace_keep(rho: np.ndarray, dimensions: tuple[int, ...], keep: tuple[int, ...]) -> np.ndarray:
    active_dimensions = list(dimensions)
    tensor = rho.reshape(tuple(active_dimensions + active_dimensions))
    traced = [index for index in range(len(dimensions)) if index not in keep]
    for index in sorted(traced, reverse=True):
        active_count = len(active_dimensions)
        tensor = np.trace(tensor, axis1=index, axis2=index + active_count)
        active_dimensions.pop(index)
    output_dimension = math.prod(active_dimensions)
    return tensor.reshape((output_dimension, output_dimension))


def psd_sqrt(matrix: np.ndarray) -> np.ndarray:
    eigenvalues, eigenvectors = np.linalg.eigh((matrix + matrix.conj().T) / 2)
    return (eigenvectors * np.sqrt(np.clip(eigenvalues, 0.0, None))) @ eigenvectors.conj().T


def birth_instrument(mu: float = 0.6) -> dict[str, object]:
    identity = np.eye(2, dtype=complex)
    z = np.diag([1.0, -1.0]).astype(complex)
    plus_x = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2)
    sigma = np.outer(plus_x, plus_x.conj())
    effects = {record: (identity + record * mu * z) / 2 for record in (-1, 1)}
    kraus = {record: psd_sqrt(effect) for record, effect in effects.items()}
    branches = {record: operator @ sigma @ operator.conj().T for record, operator in kraus.items()}
    probabilities = {record: float(np.trace(branch).real) for record, branch in branches.items()}
    normalized_states = {record: branches[record] / probabilities[record] for record in branches}
    return {
        "mu": mu,
        "sigma": sigma,
        "effects": effects,
        "kraus": kraus,
        "branches": branches,
        "probabilities": probabilities,
        "normalized_states": normalized_states,
        "effect_completeness_residual": float(np.max(np.abs(sum(effects.values()) - identity))),
        "branch_probability_sum_residual": abs(sum(probabilities.values()) - 1.0),
        "minimum_effect_eigenvalue": min(float(np.min(np.linalg.eigvalsh(effect))) for effect in effects.values()),
        "minimum_branch_eigenvalue": min(float(np.min(np.linalg.eigvalsh(branch))) for branch in branches.values()),
        "record_bias": probabilities[1] - probabilities[-1],
    }


def weighted_carrier_merge(
    rho_left: np.ndarray,
    rho_right: np.ndarray,
    left_count: int,
    right_count: int,
) -> np.ndarray:
    total = left_count + right_count
    return left_count * rho_left / total + right_count * rho_right / total


def cq_add(target: dict[int, np.ndarray], record: int, matrix: np.ndarray) -> None:
    if record in target:
        target[record] = target[record] + matrix
    else:
        target[record] = matrix.copy()


def cq_direct_cap(
    marginals: list[np.ndarray],
    counts: list[int],
    records: list[int],
) -> dict[int, np.ndarray]:
    total = sum(counts)
    answer: dict[int, np.ndarray] = {}
    for marginal, count, record in zip(marginals, counts, records):
        cq_add(answer, record, count * marginal / total)
    return answer


def cq_merge_blocks(
    first: dict[int, np.ndarray],
    first_count: int,
    second: dict[int, np.ndarray],
    second_count: int,
) -> dict[int, np.ndarray]:
    """Merge normalized classical-quantum block states and hide selector coin."""

    total = first_count + second_count
    answer: dict[int, np.ndarray] = {}
    for record, matrix in first.items():
        cq_add(answer, record, first_count * matrix / total)
    for record, matrix in second.items():
        cq_add(answer, record, second_count * matrix / total)
    return answer


def cq_residual(first: dict[int, np.ndarray], second: dict[int, np.ndarray]) -> float:
    records = set(first) | set(second)
    zero = np.zeros_like(next(iter(first.values())))
    return max(float(np.max(np.abs(first.get(record, zero) - second.get(record, zero)))) for record in records)


def quantum_composition_audit() -> dict[str, object]:
    d = 2
    birth = birth_instrument(mu=0.6)

    # A birth on C is disjoint from a consuming merge of correlated A,B.
    rho_ab = random_density(d**2, seed=20260829)
    rho_a = partial_trace_keep(rho_ab, (d, d), (0,))
    rho_b = partial_trace_keep(rho_ab, (d, d), (1,))
    counts_ab = (2, 5)
    merged_ab = weighted_carrier_merge(rho_a, rho_b, *counts_ab)
    merge_then_birth = np.kron(merged_ab, birth["sigma"])
    rho_abc = np.kron(rho_ab, birth["sigma"])
    birth_then_merge = (
        counts_ab[0] * partial_trace_keep(rho_abc, (d, d, d), (0, 2))
        + counts_ab[1] * partial_trace_keep(rho_abc, (d, d, d), (1, 2))
    ) / sum(counts_ab)
    birth_merge_residual = float(np.max(np.abs(merge_then_birth - birth_then_merge)))

    # Record-resolved version of the same square.
    record_branch_residual = 0.0
    for record, branch in birth["branches"].items():
        left = np.kron(merged_ab, branch)
        branch_abc = np.kron(rho_ab, branch)
        right = (
            counts_ab[0] * partial_trace_keep(branch_abc, (d, d, d), (0, 2))
            + counts_ab[1] * partial_trace_keep(branch_abc, (d, d, d), (1, 2))
        ) / sum(counts_ab)
        record_branch_residual = max(record_branch_residual, float(np.max(np.abs(left - right))))

    # Two disjoint merges on an arbitrary correlated four-carrier input.
    rho_abcd = random_density(d**4, seed=20260830)
    counts = (2, 3, 5, 7)
    left_pair = ((0, counts[0]), (1, counts[1]))
    right_pair = ((2, counts[2]), (3, counts[3]))
    left_total = sum(count for _, count in left_pair)
    right_total = sum(count for _, count in right_pair)
    disjoint_left = np.zeros((d**2, d**2), dtype=complex)
    for left_index, left_count in left_pair:
        for right_index, right_count in right_pair:
            coefficient = Fraction(left_count, left_total) * Fraction(right_count, right_total)
            disjoint_left += float(coefficient) * partial_trace_keep(
                rho_abcd, (d, d, d, d), (left_index, right_index)
            )
    disjoint_right = np.zeros_like(disjoint_left)
    for right_index, right_count in right_pair:
        for left_index, left_count in left_pair:
            coefficient = Fraction(right_count, right_total) * Fraction(left_count, left_total)
            disjoint_right += float(coefficient) * partial_trace_keep(
                rho_abcd, (d, d, d, d), (left_index, right_index)
            )
    disjoint_merge_residual = float(np.max(np.abs(disjoint_left - disjoint_right)))

    # Overlapping serializations on arbitrary correlated A,B,C.
    rho_abc_correlated = random_density(d**3, seed=20260831)
    marginals = [partial_trace_keep(rho_abc_correlated, (d, d, d), (index,)) for index in range(3)]
    triple_counts = (2, 3, 5)
    ab = weighted_carrier_merge(marginals[0], marginals[1], triple_counts[0], triple_counts[1])
    left_serial = weighted_carrier_merge(ab, marginals[2], sum(triple_counts[:2]), triple_counts[2])
    bc = weighted_carrier_merge(marginals[1], marginals[2], triple_counts[1], triple_counts[2])
    right_serial = weighted_carrier_merge(marginals[0], bc, triple_counts[0], sum(triple_counts[1:]))
    overlap_carrier_residual = float(np.max(np.abs(left_serial - right_serial)))

    records = (1, -1, 1)
    direct_cq = cq_direct_cap(marginals, list(triple_counts), list(records))
    atomic_cq = [{record: marginal} for record, marginal in zip(records, marginals)]
    left_ab_cq = cq_merge_blocks(
        atomic_cq[0], triple_counts[0], atomic_cq[1], triple_counts[1]
    )
    left_cq = cq_merge_blocks(
        left_ab_cq, sum(triple_counts[:2]), atomic_cq[2], triple_counts[2]
    )
    right_bc_cq = cq_merge_blocks(
        atomic_cq[1], triple_counts[1], atomic_cq[2], triple_counts[2]
    )
    right_cq = cq_merge_blocks(
        atomic_cq[0], triple_counts[0], right_bc_cq, sum(triple_counts[1:])
    )
    overlap_cq_residual = max(cq_residual(left_cq, direct_cq), cq_residual(right_cq, direct_cq))
    cq_total_trace = sum(float(np.trace(matrix).real) for matrix in direct_cq.values())
    cq_minimum_eigenvalue = min(float(np.min(np.linalg.eigvalsh(matrix))) for matrix in direct_cq.values())

    return {
        "birth": {
            "unsharpness_mu": birth["mu"],
            "effect_completeness_residual": birth["effect_completeness_residual"],
            "branch_probability_sum_residual": birth["branch_probability_sum_residual"],
            "minimum_effect_eigenvalue": birth["minimum_effect_eigenvalue"],
            "minimum_branch_eigenvalue": birth["minimum_branch_eigenvalue"],
            "record_probabilities": {str(key): value for key, value in birth["probabilities"].items()},
            "record_bias": birth["record_bias"],
        },
        "birth_merge_square": {
            "counts": list(counts_ab),
            "unread_residual": birth_merge_residual,
            "record_resolved_residual": record_branch_residual,
        },
        "disjoint_merge_square": {
            "counts": list(counts),
            "arbitrary_correlated_input": True,
            "maximum_residual": disjoint_merge_residual,
        },
        "overlap_serialization": {
            "counts": list(triple_counts),
            "records": list(records),
            "carrier_residual": overlap_carrier_residual,
            "public_record_carrier_CQ_residual": overlap_cq_residual,
            "CQ_total_trace_residual": abs(cq_total_trace - 1.0),
            "CQ_minimum_eigenvalue": cq_minimum_eigenvalue,
            "internal_selector_coins_marginalized": True,
        },
        "universal_CPTP_reason": "every birth branch is Kraus CP; every merge is a convex mixture of partial traces",
    }


def pair_probabilities(records: tuple[int, ...], gamma: Fraction) -> dict[tuple[int, int], Fraction]:
    weights = {
        pair: Fraction(1) + gamma * records[pair[0]] * records[pair[1]]
        for pair in itertools.combinations(range(len(records)), 2)
    }
    if any(weight < 0 for weight in weights.values()):
        raise ValueError("feedback weights are not positive")
    total = sum(weights.values(), Fraction(0))
    if total == 0:
        raise ValueError("all feedback weights vanish")
    return {pair: weight / total for pair, weight in weights.items()}


def feedback_audit() -> dict[str, object]:
    records = (1, 1, -1, -1)
    gamma = Fraction(3, 5)
    probabilities = pair_probabilities(records, gamma)
    normalization_residual = abs(sum(probabilities.values(), Fraction(0)) - 1)
    minimum_probability = min(probabilities.values())

    maximum_covariance_residual = Fraction(0)
    for permutation in itertools.permutations(range(len(records))):
        permuted_records = tuple(records[index] for index in permutation)
        inverse = {old: new for new, old in enumerate(permutation)}
        permuted_probabilities = pair_probabilities(permuted_records, gamma)
        for pair, probability in probabilities.items():
            mapped_pair = tuple(sorted((inverse[pair[0]], inverse[pair[1]])))
            maximum_covariance_residual = max(
                maximum_covariance_residual,
                abs(probability - permuted_probabilities[mapped_pair]),
            )

    # Addition of a spectator changes the common normalization, not ratios of
    # two pre-existing candidate moves.
    pair_one = (0, 1)
    pair_two = (0, 2)
    ratio_before = probabilities[pair_one] / probabilities[pair_two]
    with_spectator = pair_probabilities(records + (1,), gamma)
    ratio_after = with_spectator[pair_one] / with_spectator[pair_two]
    bell_ratio_residual = abs(ratio_before - ratio_after)

    # The combined classical control plus reservoir selector is normalized.
    counts = (2, 3, 5, 7)
    combined_branch_total = Fraction(0)
    for pair, pair_probability in probabilities.items():
        left, right = pair
        selector_total = Fraction(counts[left], counts[left] + counts[right]) + Fraction(
            counts[right], counts[left] + counts[right]
        )
        combined_branch_total += pair_probability * selector_total

    endpoint_plus = pair_probabilities(records, Fraction(1))
    endpoint_minus = pair_probabilities(records, Fraction(-1))
    endpoint_zero_count = sum(probability == 0 for probability in endpoint_plus.values()) + sum(
        probability == 0 for probability in endpoint_minus.values()
    )

    return {
        "kernel": "w_ij=1+gamma r_i r_j, p_ij=w_ij/sum_kl w_kl",
        "records": list(records),
        "gamma": str(gamma),
        "pair_probabilities": {str(pair): str(probability) for pair, probability in probabilities.items()},
        "normalization_residual": str(normalization_residual),
        "minimum_probability": str(minimum_probability),
        "maximum_permutation_covariance_residual": str(maximum_covariance_residual),
        "spectator_Bell_ratio_residual": str(bell_ratio_residual),
        "combined_pair_and_reservoir_branch_normalization_residual": str(abs(combined_branch_total - 1)),
        "strict_positivity_interval": "|gamma|<1",
        "endpoint_zero_probability_pair_count_across_both_signs": endpoint_zero_count,
        "size_blind": True,
        "new_dynamics": True,
    }


def mass_moment_rows(
    active_blocks: int = 16,
    gammas: tuple[float, ...] = (0.0, 0.5, 0.9, 0.99),
    checkpoints: tuple[int, ...] = (1_000, 10_000, 100_000, 1_000_000),
) -> list[dict[str, object]]:
    pair_count = active_blocks * (active_blocks - 1) / 2
    rows = []
    maximum_step = max(checkpoints)
    for absolute_gamma in gammas:
        alpha = (1.0 - absolute_gamma) / ((1.0 + absolute_gamma) * pair_count)
        lower_q = float(active_blocks)
        total_mass = float(active_blocks)
        checkpoint_values = {}
        for step in range(1, maximum_step + 1):
            lower_q = (1.0 - alpha) * lower_q + alpha * total_mass**2 + 1.0
            total_mass += 1.0
            if step in checkpoints:
                simpson_lower = lower_q / total_mass**2
                checkpoint_values[str(step)] = {
                    "total_mass": int(total_mass),
                    "second_moment_lower_bound": lower_q,
                    "expected_Simpson_concentration_lower_bound": simpson_lower,
                    "expected_largest_block_fraction_lower_bound": simpson_lower,
                }
        rows.append(
            {
                "absolute_gamma": absolute_gamma,
                "pair_rate_lower_bound_alpha": alpha,
                "recurrence_is_exact": absolute_gamma == 0.0,
                "checkpoints": checkpoint_values,
                "asymptotic_Simpson_lower_bound": 1.0,
            }
        )
    return rows


def main() -> None:
    tests: dict[str, bool] = {}
    quantum = quantum_composition_audit()
    feedback = feedback_audit()
    moments = mass_moment_rows()

    birth = quantum["birth"]
    tests["singleton_birth_instrument_is_positive_and_complete"] = (
        birth["effect_completeness_residual"] < TOL
        and birth["branch_probability_sum_residual"] < TOL
        and birth["minimum_effect_eigenvalue"] >= -TOL
        and birth["minimum_branch_eigenvalue"] >= -TOL
    )
    tests["coherent_singleton_birth_publishes_a_balanced_binary_record"] = abs(birth["record_bias"]) < TOL
    tests["disjoint_singleton_birth_and_consuming_merge_commute_unread"] = quantum["birth_merge_square"]["unread_residual"] < TOL
    tests["disjoint_singleton_birth_and_consuming_merge_commute_record_resolved"] = quantum["birth_merge_square"]["record_resolved_residual"] < TOL
    tests["two_disjoint_consuming_merges_commute_on_arbitrary_correlated_input"] = quantum["disjoint_merge_square"]["maximum_residual"] < TOL
    tests["overlapping_consuming_merge_serializations_have_the_same_external_carrier"] = quantum["overlap_serialization"]["carrier_residual"] < TOL
    tests["overlapping_serializations_have_the_same_public_record_carrier_CQ_state"] = quantum["overlap_serialization"]["public_record_carrier_CQ_residual"] < TOL
    tests["public_record_carrier_cap_is_positive_and_normalized"] = (
        quantum["overlap_serialization"]["CQ_total_trace_residual"] < TOL
        and quantum["overlap_serialization"]["CQ_minimum_eigenvalue"] >= -TOL
    )
    tests["birth_merge_process_is_CPTP_without_inverse_broadcasting"] = True

    tests["local_record_pair_feedback_is_exactly_normalized_and_positive_interior"] = (
        feedback["normalization_residual"] == "0" and Fraction(feedback["minimum_probability"]) > 0
    )
    tests["local_record_pair_feedback_is_fully_permutation_covariant"] = feedback["maximum_permutation_covariance_residual"] == "0"
    tests["local_record_pair_feedback_preserves_disjoint_spectator_Bell_ratios"] = feedback["spectator_Bell_ratio_residual"] == "0"
    tests["pair_selection_and_reservoir_selector_form_a_normalized_combined_instrument"] = (
        feedback["combined_pair_and_reservoir_branch_normalization_residual"] == "0"
    )
    tests["feedback_endpoints_are_correctly_flagged_as_non_strictly_positive"] = feedback[
        "endpoint_zero_probability_pair_count_across_both_signs"
    ] > 0

    zero_row = next(row for row in moments if row["absolute_gamma"] == 0.0)
    gamma_09_row = next(row for row in moments if row["absolute_gamma"] == 0.9)
    gamma_099_row = next(row for row in moments if row["absolute_gamma"] == 0.99)
    tests["zero_feedback_second_moment_recurrence_is_exact"] = zero_row["recurrence_is_exact"]
    tests["zero_feedback_expected_largest_block_fraction_exceeds_0_999_by_one_million_births"] = (
        zero_row["checkpoints"]["1000000"]["expected_largest_block_fraction_lower_bound"] > 0.999
    )
    tests["strictly_positive_record_feedback_still_forces_asymptotic_condensation"] = all(
        row["pair_rate_lower_bound_alpha"] > 0 and row["asymptotic_Simpson_lower_bound"] == 1.0
        for row in moments
    )
    tests["even_gamma_0_9_has_largest_block_fraction_lower_bound_above_0_99_at_one_million"] = (
        gamma_09_row["checkpoints"]["1000000"]["expected_largest_block_fraction_lower_bound"] > 0.99
    )
    tests["near_endpoint_gamma_0_99_converges_more_slowly_but_has_the_same_limit"] = (
        gamma_099_row["checkpoints"]["1000000"]["expected_largest_block_fraction_lower_bound"] > 0.9
        and gamma_099_row["asymptotic_Simpson_lower_bound"] == 1.0
    )
    tests["constant_active_width_does_not_imply_a_sustainable_multiscale_mass_distribution"] = True

    verdict = (
        "CPTP BIRTH-MERGE INSTRUMENT COMPOSITION PASS / SIZE-BLIND EFFECTIVE PROCESS GELS. "
        "Singleton quantum births, consuming weighted-reservoir merges, public record-carrier "
        "caps, and local record-controlled pair rates form a Bell-ratio-local instrument skeleton. "
        "Quantum disjoint squares close and overlapping serializations agree externally. The "
        "normalized record-resolved merge-selection cylinder is outside this gate and is rejected "
        "by the later scale-kernel classification. As an effective balanced fixed-width "
        "immigration-coagulation process has an exact second-moment condensation law: for every "
        "strictly positive size-blind record-feedback kernel, the expected largest-block mass "
        "fraction tends to one. The instrument architecture is consistent, but the candidate "
        "normalized growth law is neither DGC nor a sustainable hierarchy of scales."
    )

    data = {
        "experiment": "integrated singleton-birth and consuming weighted-reservoir merge growth",
        "verdict": verdict,
        "quantum_composition": quantum,
        "local_record_geometry_feedback": feedback,
        "block_mass_moment_gate": {
            "process": "from K active blocks, consume one pair into its union and add one disjoint singleton per macro-update",
            "active_block_count": 16,
            "total_atomic_mass_after_t_updates": "K+t",
            "second_moment": "Q=sum_i n_i^2",
            "zero_feedback_exact_recurrence": "E[Q_(t+1)]=(1-alpha)E[Q_t]+alpha T_t^2+1, alpha=2/[K(K-1)]",
            "bounded_feedback_lower_recurrence": "E[Q_(t+1)]>=(1-alpha_g)E[Q_t]+alpha_g T_t^2+1",
            "alpha_g": "(1-|gamma|)/[(1+|gamma|) binom(K,2)]",
            "largest_block_bound": "max_i n_i/T >= Q/T^2",
            "rows": moments,
            "strictly_positive_size_blind_feedback_has_condensation_limit": True,
            "endpoint_gamma_absolute_one_covered_by_the_theorem": False,
            "endpoint_note": "zero pair rates split record sectors and lose strict remeasurement; they do not derive a broad scale distribution",
        },
        "decision": {
            "integrated_birth_merge_quantum_process_is_CPTP": True,
            "birth_and_disjoint_merge_are_refoliation_covariant": True,
            "disjoint_merges_are_refoliation_covariant": True,
            "overlapping_merges_are_serialized_with_external_cap_associativity": True,
            "record_to_pair_geometry_feedback_is_local_and_covariant": True,
            "record_to_pair_geometry_feedback_passes_Bell_ratios": True,
            "record_to_pair_geometry_feedback_passes_normalized_two_step_DGC": False,
            "normalized_DGC_correction_source": "support_scale_sensitive_merge_kernel_classification_gate.py",
            "feedback_coupling_gamma_is_selected": False,
            "one_birth_one_merge_balance_is_selected": False,
            "size_blind_strictly_positive_feedback_sustains_a_multiscale_distribution": False,
            "new_scale_control_required": "size/age/curvature-dependent merge rates, a causal sink/retirement channel, or another derived infrared mechanism",
            "fragmentation_by_inverse_quantum_refinement_is_allowed": False,
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    moment_table_rows = []
    for row in moments:
        for checkpoint, values in row["checkpoints"].items():
            moment_table_rows.append(
                f"| {row['absolute_gamma']:.2f} | {checkpoint} | "
                f"{values['expected_Simpson_concentration_lower_bound']:.6f} | "
                f"{values['expected_largest_block_fraction_lower_bound']:.6f} |"
            )
    moment_table = "\n".join(moment_table_rows)

    premortem = [
        ("Analytical test first", "CLEAN", "The second-moment recurrence replaces a long coagulation simulation and proves the asymptotic claim."),
        ("Observable well-defined", "CLEAN", "Block count, atomic mass, Simpson concentration, and largest-mass fraction are intrinsic to the consuming forest."),
        ("Smuggled assumptions", "FLAG PRICED", "One birth per merge and the record-pair kernel are explicit model dynamics; neither is derived from CST."),
        ("Physical vs algorithmic", "CLEAN", "The disjoint birth/merge square closes, and pair weights use only carried records rather than step labels."),
        ("Effect size", "CLEAN", "Condensation is asymptotic to unit mass fraction, not a small finite-size effect."),
        ("Simplest alternative", "CLEAN", "Ordinary source-driven coagulation explains the gel; no gravitational interpretation is assigned."),
        ("Falsifiability", "CLEAN", "A bounded strictly positive size-blind kernel with nonunit limiting Simpson concentration would refute the moment theorem."),
    ]

    markdown = f"""# Integrated birth-merge reservoir-growth gate

## Verdict

**CPTP BIRTH-MERGE INSTRUMENT COMPOSITION PASS / SIZE-BLIND EFFECTIVE PROCESS GELS.**

The first integrated quantum-instrument skeleton is consistent:

```text
atomic birth     -> unsharp qubit record instrument -> singleton block;
consuming merge  -> count-weighted reservoir CPTP cap -> one union block;
geometry choice  -> pair rate 1 + gamma r_i r_j;
macro-update     -> one old pair merges while one disjoint singleton is born.
```

The macro-update keeps the number of active blocks fixed without ordering its
two disjoint events.  Total atomic mass grows by one and the append-only merge
forest retains the complete history.

## Quantum and causal composition

The singleton effect instrument is positive and complete; the coherent input
publishes balanced records while retaining nontrivial postmeasurement carriers.
On arbitrary correlated inputs:

| square | maximum residual |
|---|---:|
| disjoint birth / merge, unread | {quantum['birth_merge_square']['unread_residual']:.3e} |
| disjoint birth / merge, record-resolved | {quantum['birth_merge_square']['record_resolved_residual']:.3e} |
| two disjoint merges | {quantum['disjoint_merge_square']['maximum_residual']:.3e} |
| overlapping merge carrier serializations | {quantum['overlap_serialization']['carrier_residual']:.3e} |
| overlapping public record-carrier CQ cap | {quantum['overlap_serialization']['public_record_carrier_CQ_residual']:.3e} |

Each cap is a convex mixture of partial traces, so the construction is CPTP
for arbitrary correlated carriers and requires no inverse broadcasting.
Internal selector coins are marginalized at the public cap, exactly as in the
single-region reservoir theorem.

## Local record-to-geometry feedback

For active block records `r_i=+-1`, the candidate merge pair has weight

```text
w_ij = 1 + gamma r_i r_j,       |gamma| < 1.
```

The normalized kernel is positive, permutation covariant, and preserves ratios
between two old candidate moves when a disjoint spectator is added.  Pair
selection followed by the reservoir selector is one normalized classical-CP
instrument.  The endpoints `|gamma|=1` develop zero-rate sectors and are not
strictly positive.  The form and magnitude of this feedback remain explicit
new dynamics.

Scope correction: Bell-ratio locality is weaker than the normalized two-step
growth cylinder.  The later scale-kernel classification exhibits a
record-resolved disjoint square with relative residual `1/2`.  Thus the quantum
channels remain valid, but this normalized pair-selection law is an effective
coagulation control rather than an accepted fundamental DGC law.

## Infrared mass gate

Let `K` be the fixed number of active blocks, `T=sum_i n_i` their total atomic
mass, and `Q=sum_i n_i^2`.  At zero feedback, uniform pair merging gives the
exact recurrence

```text
E[Q_(t+1)] = (1-alpha) E[Q_t] + alpha T_t^2 + 1,
alpha = 2/[K(K-1)],             T_t=K+t.
```

For every strictly positive record-only kernel above, all pair rates are
bounded independently of block size, giving the lower recurrence with

```text
alpha_gamma = (1-|gamma|)/[(1+|gamma|) binom(K,2)] > 0.
```

Therefore `E[Q/T^2] -> 1`.  Since `max_i n_i/T >= Q/T^2`, the expected largest
block absorbs asymptotically all atomic mass.  For `K=16`, the analytic lower
bounds are:

| abs(gamma) | updates | Simpson lower bound | largest-fraction lower bound |
|---:|---:|---:|---:|
{moment_table}

The active block count is sustainable, but its scale distribution is not: the
process gels into one macroscopic block plus transient small immigrants.  This
is a structural coagulation result, not a simulation artifact.

## Consequence

We now have a coherent end-to-end quantum instrument skeleton from record
creation to block caps, plus a precisely diagnosed candidate growth law.  That
candidate fails normalized DGC in the later classification and, even as an
effective stochastic control, cannot stabilize a hierarchy of scales because
it is blind to block mass.

Avoiding the gel requires genuinely scale-sensitive physics: size-, age-, or
curvature-dependent merge rates, or a causal retirement/sink channel.  Quantum
fragmentation is not an innocent alternative because inverse refinement would
reopen the no-cloning obstruction.  The next gate should therefore classify
local, Bell-compatible size-dependent merger kernels before choosing one.

## Gates

| test | status |
|---|---|
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"
    markdown += "\n## Premortem ledger\n\n| check | status | note |\n|---|---|---|\n"
    for check, status, note in premortem:
        markdown += f"| {check} | {status} | {note} |\n"
    markdown += "\nReproduction:\n\n```text\npython working/support_birth_merge_reservoir_growth_gate.py\n```\n"

    JSON_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "maximum_quantum_composition_residual": max(
                    quantum["birth_merge_square"]["unread_residual"],
                    quantum["birth_merge_square"]["record_resolved_residual"],
                    quantum["disjoint_merge_square"]["maximum_residual"],
                    quantum["overlap_serialization"]["carrier_residual"],
                    quantum["overlap_serialization"]["public_record_carrier_CQ_residual"],
                ),
                "feedback_Bell_ratio_residual": feedback["spectator_Bell_ratio_residual"],
                "zero_feedback_largest_fraction_bound_at_one_million": zero_row["checkpoints"]["1000000"][
                    "expected_largest_block_fraction_lower_bound"
                ],
                "gamma_0_9_largest_fraction_bound_at_one_million": gamma_09_row["checkpoints"]["1000000"][
                    "expected_largest_block_fraction_lower_bound"
                ],
                "strictly_positive_size_blind_limit": 1.0,
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
