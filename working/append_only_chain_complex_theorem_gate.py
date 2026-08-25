"""Finite certificate for the append--descent and Bell-locality theorem.

The proof is algebraic and lives in append_only_chain_complex_theorem.md.
This program audits every small F_3 presentation of the chosen dimensions and
checks the sharp counterexamples obtained by deleting individual hypotheses.
"""

from __future__ import annotations

import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_delayed_publication_instrument as delayed  # noqa: E402
from append_only_homology_pushforward_gate import mod_rank  # noqa: E402


MOD = 3
TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def points(dimension):
    return tuple(itertools.product(range(MOD), repeat=dimension))


def full_rank_maps(rows, columns):
    maps = []
    for entries in itertools.product(range(MOD), repeat=rows * columns):
        matrix = np.asarray(entries, dtype=int).reshape(rows, columns)
        if mod_rank(matrix) == rows:
            maps.append(matrix)
    return maps


def fold_for_map(matrix, domain, codomain):
    codomain_index = {value: position for position, value in enumerate(codomain)}
    fiber_size = MOD ** (matrix.shape[1] - matrix.shape[0])
    fold = np.zeros((len(codomain), len(domain)), dtype=complex)
    images = []
    for column, value in enumerate(domain):
        image = tuple((matrix @ np.asarray(value, dtype=int) % MOD).tolist())
        images.append(image)
        fold[codomain_index[image], column] = 1.0 / np.sqrt(fiber_size)
    return fold, tuple(images)


def partition_survival(orbit, label_function):
    counts = Counter(label_function(value) for value in orbit)
    size = len(orbit)
    return sum(count * count for count in counts.values()) / float(size * size)


def reduced_core(density, core_dim, spectator_dim):
    reshaped = density.reshape(core_dim, spectator_dim, core_dim, spectator_dim)
    return np.trace(reshaped, axis1=1, axis2=3)


def main():
    domain = points(3)
    codomain = points(2)
    domain_index = {value: position for position, value in enumerate(domain)}
    rank_two_maps = full_rank_maps(2, 3)

    # Chain-addition census.  Every rank-two boundary map F_3^3 -> F_3^2
    # has a three-element closed kernel and respects append/merge addition.
    addition_table = np.asarray([
        domain_index[tuple((np.asarray(left) + np.asarray(right)) % MOD)]
        for left in domain for right in domain
    ], dtype=int).reshape(len(domain), len(domain))
    boundary_kernel_sizes = set()
    boundary_additivity_residual = 0
    for boundary in rank_two_maps:
        images = np.asarray([
            boundary @ np.asarray(value, dtype=int) % MOD for value in domain
        ], dtype=int)
        boundary_kernel_sizes.add(int(np.sum(np.all(images == 0, axis=1))))
        summed_images = (
            images[:, None, :] + images[None, :, :]
        ) % MOD
        boundary_additivity_residual = max(
            boundary_additivity_residual,
            int(np.max(np.abs(images[addition_table] - summed_images))),
        )

    # A nontrivial physical effect used in every quotient presentation.
    _labels, _states, comparison, _parity = delayed.hesse_frame()
    hesse_projection = comparison.conj().T @ comparison
    physical_effect = 0.25 * np.eye(9) + 0.50 * hesse_projection
    complement_effect = np.eye(9) - physical_effect
    sqrt_effect = positive_sqrt(physical_effect)
    sqrt_complement = positive_sqrt(complement_effect)

    # Exhaust every surjection pi:F_3^3 -> F_3^2.  A linear read ell on the
    # presentation descends iff ell annihilates ker(pi), equivalently iff it
    # lies in the row space of pi.  Also audit the coherent quotient fold and
    # a trace-preserving lift of the physical two-outcome instrument.
    linear_reads = points(3)
    quotient_statistics = Counter()
    fold_coisometry_residual = 0.0
    pullback_residual = 0.0
    instrument_completeness_residual = 0.0
    gauge_effect_residual = 0.0
    wrong_read_undetected = 0
    for quotient in rank_two_maps:
        fold, images = fold_for_map(quotient, domain, codomain)
        embedding = fold.conj().T
        fold_coisometry_residual = max(
            fold_coisometry_residual,
            max_abs(fold @ embedding - np.eye(9)),
        )
        fibers = defaultdict(list)
        for value, image in zip(domain, images):
            fibers[image].append(value)
        kernel = tuple(value for value, image in zip(domain, images)
                       if image == (0, 0))

        descending = 0
        for read in linear_reads:
            read_array = np.asarray(read, dtype=int)
            constant_on_fibers = all(
                len({int(read_array @ np.asarray(value)) % MOD
                     for value in fiber}) == 1
                for fiber in fibers.values()
            )
            factors_algebraically = any(
                np.array_equal(
                    np.asarray(coefficient, dtype=int) @ quotient % MOD,
                    read_array,
                )
                for coefficient in codomain
            )
            if constant_on_fibers != factors_algebraically:
                wrong_read_undetected += 1
            descending += int(constant_on_fibers)
        quotient_statistics[descending] += 1

        raw_effect = embedding @ physical_effect @ fold
        pullback_residual = max(
            pullback_residual,
            max_abs(fold @ raw_effect @ embedding - physical_effect),
        )
        physical_projector = embedding @ fold
        raw_k0 = embedding @ sqrt_effect @ fold
        raw_k1 = (
            embedding @ sqrt_complement @ fold
            + np.eye(len(domain)) - physical_projector
        )
        instrument_completeness_residual = max(
            instrument_completeness_residual,
            max_abs(
                raw_k0.conj().T @ raw_k0
                + raw_k1.conj().T @ raw_k1
                - np.eye(len(domain))
            ),
        )
        for translation in kernel:
            mapping = np.asarray([
                domain_index[tuple((np.asarray(value)
                                    + np.asarray(translation)) % MOD)]
                for value in domain
            ], dtype=int)
            gauge_effect_residual = max(
                gauge_effect_residual,
                max_abs(raw_effect[np.ix_(mapping, mapping)] - raw_effect),
            )

    # Addition gives every order and parenthesization the same merged record.
    append_order_residual = 0
    parenthesization_residual = 0
    for first, second, third in itertools.product(domain, repeat=3):
        values = (np.asarray(first), np.asarray(second), np.asarray(third))
        canonical = sum(values, np.zeros(3, dtype=int)) % MOD
        left = ((values[0] + values[1]) % MOD + values[2]) % MOD
        right = (values[0] + (values[1] + values[2]) % MOD) % MOD
        parenthesization_residual = max(
            parenthesization_residual, int(np.max(np.abs(left - right)))
        )
        for order in itertools.permutations(range(3)):
            merged = sum((values[position] for position in order),
                         np.zeros(3, dtype=int)) % MOD
            append_order_residual = max(
                append_order_residual,
                int(np.max(np.abs(merged - canonical))),
            )

    # Removing associative chain addition fails immediately.
    bad_merge_witness = None
    for first, second, third in itertools.product(range(MOD), repeat=3):
        merge = lambda left, right: (left + 2 * right) % MOD
        left = merge(merge(first, second), third)
        right = merge(first, merge(second, third))
        if left != right:
            bad_merge_witness = {
                "records": [first, second, third],
                "left_parenthesization": left,
                "right_parenthesization": right,
            }
            break

    # Removing orbit constancy makes a publication destroy the coherent
    # quotient state.  The canonical quotient forgets the third coordinate.
    canonical_orbit = tuple((0, 0, value) for value in range(MOD))
    descended_publication_survival = partition_survival(
        canonical_orbit, lambda value: value[0]
    )
    representative_publication_survival = partition_survival(
        canonical_orbit, lambda value: value[2]
    )

    # Bell locality.  E tensor I depends only on the reduced core state for
    # arbitrary entangled inputs and is invariant under spectator unitaries.
    core_dim = 9
    spectator_dim = 3
    identity_spectator = np.eye(spectator_dim)
    good_joint_effect = np.kron(physical_effect, identity_spectator)
    rng = np.random.default_rng(260700096)
    bell_reduction_residual = 0.0
    spectator_unitary_residual = 0.0
    phases = np.diag(np.exp(2j * np.pi * np.arange(spectator_dim)
                            / spectator_dim))
    joint_unitary = np.kron(np.eye(core_dim), phases)
    for _ in range(40):
        vector = (rng.normal(size=core_dim * spectator_dim)
                  + 1j * rng.normal(size=core_dim * spectator_dim))
        vector /= np.linalg.norm(vector)
        density = np.outer(vector, vector.conj())
        probability = float(np.trace(good_joint_effect @ density).real)
        reduced_probability = float(np.trace(
            physical_effect @ reduced_core(density, core_dim, spectator_dim)
        ).real)
        bell_reduction_residual = max(
            bell_reduction_residual, abs(probability - reduced_probability)
        )
        transformed = joint_unitary @ density @ joint_unitary.conj().T
        spectator_unitary_residual = max(
            spectator_unitary_residual,
            abs(float(np.trace(good_joint_effect @ transformed).real)
                - probability),
        )

    # Removing effect factorization gives two extensions with the same core
    # state but different probabilities.  The perturbation remains a valid
    # effect, so this is not a positivity artefact.
    spectator_charge = np.diag((-1.0, 0.0, 1.0))
    epsilon = 0.10
    bad_joint_effect = (
        good_joint_effect
        + epsilon * np.kron(np.eye(core_dim), spectator_charge)
    )
    core_state = np.eye(core_dim) / core_dim
    spectator_minus = np.diag((1.0, 0.0, 0.0))
    spectator_plus = np.diag((0.0, 0.0, 1.0))
    bad_minus_probability = float(np.trace(
        bad_joint_effect @ np.kron(core_state, spectator_minus)
    ).real)
    bad_plus_probability = float(np.trace(
        bad_joint_effect @ np.kron(core_state, spectator_plus)
    ).real)
    bad_ratio_shift = abs(
        bad_minus_probability / (1.0 - bad_minus_probability)
        - bad_plus_probability / (1.0 - bad_plus_probability)
    )
    bad_effect_spectrum = np.linalg.eigvalsh(bad_joint_effect)
    bad_effect_validity_margin = min(
        float(np.min(bad_effect_spectrum)),
        float(1.0 - np.max(bad_effect_spectrum)),
    )
    reshaped_bad = bad_joint_effect.reshape(
        core_dim, spectator_dim, core_dim, spectator_dim
    )
    spectator_average = (
        np.einsum("asbs->ab", reshaped_bad) / spectator_dim
    )
    factorization_defect = float(np.linalg.norm(
        bad_joint_effect - np.kron(spectator_average, identity_spectator)
    ))

    result = {
        "model": {
            "field": "F3",
            "presentation_dimension": 3,
            "physical_dimension": 2,
            "presentation_states": len(domain),
            "physical_states": len(codomain),
        },
        "chain_addition": {
            "rank_two_boundary_maps_exhausted": len(rank_two_maps),
            "closed_kernel_sizes_seen": sorted(boundary_kernel_sizes),
            "boundary_additivity_residual": boundary_additivity_residual,
            "append_order_residual": append_order_residual,
            "parenthesization_residual": parenthesization_residual,
            "nonassociative_counterexample": bad_merge_witness,
        },
        "cech_descent": {
            "surjective_presentations_exhausted": len(rank_two_maps),
            "descending_linear_read_histogram": {
                str(key): value for key, value in sorted(quotient_statistics.items())
            },
            "expected_descending_reads_per_presentation": MOD ** 2,
            "factorization_equivalence_failures": wrong_read_undetected,
            "fold_coisometry_residual": fold_coisometry_residual,
            "physical_effect_pullback_residual": pullback_residual,
            "lifted_instrument_completeness_residual": (
                instrument_completeness_residual
            ),
            "gauge_effect_residual": gauge_effect_residual,
            "descended_publication_survival": descended_publication_survival,
            "representative_publication_survival": (
                representative_publication_survival
            ),
            "representative_publication_leakage": (
                1.0 - representative_publication_survival
            ),
        },
        "bell_locality": {
            "random_entangled_states_checked": 40,
            "reduced_state_probability_residual": bell_reduction_residual,
            "spectator_unitary_residual": spectator_unitary_residual,
            "nonfactor_effect_validity_margin": bad_effect_validity_margin,
            "same_core_probability_minus": bad_minus_probability,
            "same_core_probability_plus": bad_plus_probability,
            "same_core_probability_difference": abs(
                bad_plus_probability - bad_minus_probability
            ),
            "bell_ratio_shift": bad_ratio_shift,
            "factorization_defect_frobenius": factorization_defect,
        },
    }

    result["gates"] = {
        "chain_addition": (
            boundary_kernel_sizes == {3}
            and boundary_additivity_residual == 0
            and append_order_residual == 0
            and parenthesization_residual == 0
            and bad_merge_witness is not None
        ),
        "cech_descent": (
            quotient_statistics == Counter({9: len(rank_two_maps)})
            and wrong_read_undetected == 0
            and fold_coisometry_residual < TOL
            and pullback_residual < TOL
            and instrument_completeness_residual < TOL
            and gauge_effect_residual < TOL
            and abs(descended_publication_survival - 1.0) < TOL
            and representative_publication_survival < 1.0 - TOL
        ),
        "bell_locality": (
            bell_reduction_residual < TOL
            and spectator_unitary_residual < TOL
            and bad_effect_validity_margin > TOL
            and abs(bad_plus_probability - bad_minus_probability) > 0.1
            and bad_ratio_shift > 0.1
            and factorization_defect > 0.1
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())

    output_path = HERE / "append_only_chain_complex_theorem_gate.json"
    output_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
