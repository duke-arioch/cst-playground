"""Modular census for append-only memory with m automorphic top births.

For a coefficient field F_p, the scalar top-boundary module is

    V_m = {(x_1,...,x_m) : sum x_i = 0}.

The full decoration ledger uses K tensor V_m with K=F_p^2.  This script
enumerates invariant subspaces of V_m for m=3,4,5 and p=2,3,5,7, identifies
when the diagonal common mode lies in V_m, derives the canonical quotient,
and verifies its invariant symplectic form.  In the divisible cases p|m it
also constructs an explicit top-covariant Weyl tight frame.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1.0e-10


def mod_rank(matrix, modulus):
    array = np.asarray(matrix, dtype=int).copy() % modulus
    row = 0
    rank = 0
    for column in range(array.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, array.shape[0])
             if array[candidate, column] % modulus),
            None,
        )
        if pivot is None:
            continue
        array[[row, pivot]] = array[[pivot, row]]
        array[row] = (
            array[row] * pow(int(array[row, column]), -1, modulus)
        ) % modulus
        for other in range(array.shape[0]):
            if other != row and array[other, column] % modulus:
                array[other] = (
                    array[other] - array[other, column] * array[row]
                ) % modulus
        row += 1
        rank += 1
        if row == array.shape[0]:
            break
    return rank


def permutation_parity(permutation):
    inversions = sum(
        permutation[first] > permutation[second]
        for first in range(len(permutation))
        for second in range(first + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def standard_basis(top_count, modulus):
    dimension = top_count - 1
    basis = np.zeros((top_count, dimension), dtype=int)
    basis[:dimension, :] = np.eye(dimension, dtype=int)
    basis[-1, :] = -1
    return basis % modulus


def standard_action(top_count, modulus, permutation):
    basis = standard_basis(top_count, modulus)
    transformed = basis[list(permutation), :] % modulus
    # The first m-1 entries are coordinates in the displayed zero-sum basis.
    return transformed[:top_count - 1, :] % modulus


def adjacent_generators(top_count):
    generators = []
    for position in range(top_count - 1):
        permutation = list(range(top_count))
        permutation[position], permutation[position + 1] = (
            permutation[position + 1], permutation[position]
        )
        generators.append(tuple(permutation))
    return tuple(generators)


def rref_subspaces(dimension, modulus):
    """Yield the unique column basis transpose of every RREF row space."""
    for subspace_dimension in range(dimension + 1):
        if subspace_dimension == 0:
            yield np.zeros((dimension, 0), dtype=int)
            continue
        for pivots in itertools.combinations(range(dimension), subspace_dimension):
            free_positions = [
                (row, column)
                for row, pivot in enumerate(pivots)
                for column in range(pivot + 1, dimension)
                if column not in pivots
            ]
            for values in itertools.product(
                range(modulus), repeat=len(free_positions)
            ):
                rref = np.zeros((subspace_dimension, dimension), dtype=int)
                for row, pivot in enumerate(pivots):
                    rref[row, pivot] = 1
                for (row, column), value in zip(free_positions, values):
                    rref[row, column] = value
                yield rref.T % modulus


def invariant_subspace_census(top_count, modulus, generator_actions):
    dimension = top_count - 1
    counts = {subspace_dimension: 0 for subspace_dimension in range(dimension + 1)}
    total = 0
    for basis in rref_subspaces(dimension, modulus):
        subspace_dimension = basis.shape[1]
        invariant = all(
            mod_rank(np.column_stack((basis, action @ basis)), modulus)
            == subspace_dimension
            for action in generator_actions
        )
        if invariant:
            counts[subspace_dimension] += 1
        total += 1
    proper_dimensions = [
        dimension for dimension, count in counts.items()
        if dimension < top_count - 1 and count
    ]
    largest_proper = max(proper_dimensions)
    return {
        "all_subspaces_enumerated": total,
        "invariant_subspaces_by_dimension": counts,
        "largest_proper_invariant_dimension": largest_proper,
        "smallest_nonzero_quotient_dimension": (
            top_count - 1 - largest_proper
        ),
    }


def hom_dimension(actions, characters, modulus):
    dimension = actions[0].shape[0]
    constraints = np.row_stack([
        (action.T - character * np.eye(dimension, dtype=int)) % modulus
        for action, character in zip(actions, characters)
    ])
    return dimension - mod_rank(constraints, modulus)


def canonical_quotient(top_count, modulus, actions):
    dimension = top_count - 1
    basis = standard_basis(top_count, modulus)
    gram = basis.T @ basis % modulus
    diagonal_exists = top_count % modulus == 0
    if diagonal_exists:
        quotient_dimension = dimension - 1
        quotient_map = np.zeros((quotient_dimension, dimension), dtype=int)
        for row in range(quotient_dimension):
            quotient_map[row, row] = 1
            quotient_map[row, -1] = -1
        quotient_map %= modulus
        section = np.zeros((dimension, quotient_dimension), dtype=int)
        section[:quotient_dimension, :] = np.eye(quotient_dimension, dtype=int)
        quotient_gram = section.T @ gram @ section % modulus
        quotient_actions = [
            quotient_map @ action @ section % modulus for action in actions
        ]
        descent_residual = max(
            int(np.max((quotient_map @ action
                        - quotient_action @ quotient_map) % modulus))
            for action, quotient_action in zip(actions, quotient_actions)
        )
        gram_descent_residual = int(np.max(
            (gram - quotient_map.T @ quotient_gram @ quotient_map) % modulus
        ))
    else:
        quotient_dimension = dimension
        quotient_map = np.eye(dimension, dtype=int)
        quotient_gram = gram
        quotient_actions = actions
        descent_residual = 0
        gram_descent_residual = 0

    gram_rank = mod_rank(quotient_gram, modulus)
    orthogonal_residual = 0
    for action in quotient_actions:
        residual = (action.T @ quotient_gram @ action - quotient_gram) % modulus
        orthogonal_residual = max(orthogonal_residual, int(np.max(residual)))

    decoration_form = np.asarray(((0, 1), (-1, 0)), dtype=int) % modulus
    symplectic_form = np.kron(quotient_gram, decoration_form) % modulus
    symplectic_residual = 0
    for action in quotient_actions:
        phase_action = np.kron(action, np.eye(2, dtype=int)) % modulus
        residual = (
            phase_action.T @ symplectic_form @ phase_action - symplectic_form
        ) % modulus
        symplectic_residual = max(symplectic_residual, int(np.max(residual)))

    return {
        "diagonal_common_mode_exists": diagonal_exists,
        "top_quotient_dimension": quotient_dimension,
        "quotient_map": quotient_map,
        "quotient_gram": quotient_gram,
        "quotient_gram_rank": gram_rank,
        "quotient_actions": quotient_actions,
        "descent_residual": descent_residual,
        "gram_descent_residual": gram_descent_residual,
        "orthogonal_residual": orthogonal_residual,
        "phase_space_dimension": 2 * quotient_dimension,
        "symplectic_rank": mod_rank(symplectic_form, modulus),
        "symplectic_residual": symplectic_residual,
    }


def analyze_module(top_count, modulus):
    permutations = tuple(itertools.permutations(range(top_count)))
    actions = [
        standard_action(top_count, modulus, permutation)
        for permutation in permutations
    ]
    generator_actions = [
        standard_action(top_count, modulus, permutation)
        for permutation in adjacent_generators(top_count)
    ]
    census = invariant_subspace_census(
        top_count, modulus, generator_actions
    )
    trivial_characters = [1] * len(permutations)
    sign_characters = [
        permutation_parity(permutation) % modulus for permutation in permutations
    ]
    quotient = canonical_quotient(top_count, modulus, actions)
    expected_smallest = top_count - 2 if top_count % modulus == 0 else top_count - 1
    checks = {
        "invariant_subspace_census_matches_modular_prediction": (
            census["smallest_nonzero_quotient_dimension"] == expected_smallest
        ),
        "diagonal_mode_exists_exactly_when_characteristic_divides_top_count": (
            quotient["diagonal_common_mode_exists"] == (top_count % modulus == 0)
        ),
        "canonical_quotient_is_well_defined": (
            quotient["descent_residual"] == 0
            and quotient["gram_descent_residual"] == 0
        ),
        "quotient_form_is_nondegenerate_and_top_invariant": (
            quotient["quotient_gram_rank"] == quotient["top_quotient_dimension"]
            and quotient["orthogonal_residual"] == 0
        ),
        "decoration_tensor_quotient_is_symplectic": (
            quotient["symplectic_rank"] == quotient["phase_space_dimension"]
            and quotient["symplectic_residual"] == 0
        ),
    }
    return {
        "top_count": top_count,
        "prime": modulus,
        "zero_sum_top_dimension": top_count - 1,
        "invariant_subspace_census": census,
        "Hom_to_trivial_dimension": hom_dimension(
            actions, trivial_characters, modulus
        ),
        "Hom_to_sign_dimension": hom_dimension(
            actions, sign_characters, modulus
        ),
        "canonical_top_symmetric_register": {
            "diagonal_common_mode_quotiented": quotient[
                "diagonal_common_mode_exists"
            ],
            "top_quotient_dimension": quotient["top_quotient_dimension"],
            "phase_space_dimension_over_field": quotient["phase_space_dimension"],
            "Weyl_label_count": modulus ** quotient["phase_space_dimension"],
            "boundary_Hilbert_dimension": modulus ** quotient[
                "top_quotient_dimension"
            ],
            "quotient_gram": quotient["quotient_gram"],
            "descent_residual": quotient["descent_residual"],
            "orthogonal_residual": quotient["orthogonal_residual"],
            "symplectic_residual": quotient["symplectic_residual"],
        },
        "checks": checks,
        "_actions": quotient["quotient_actions"],
        "_gram": quotient["quotient_gram"],
    }


def vector_index_map(vectors):
    return {vector: index for index, vector in enumerate(vectors)}


def mat_vec(matrix, vector, modulus):
    return tuple((matrix @ np.asarray(vector, dtype=int) % modulus).tolist())


def invariant_weyl_frame(module):
    top_count = module["top_count"]
    modulus = module["prime"]
    gram = np.asarray(module["_gram"], dtype=int) % modulus
    actions = [np.asarray(action, dtype=int) % modulus
               for action in module["_actions"]]
    quotient_dimension = gram.shape[0]
    vectors = tuple(itertools.product(range(modulus), repeat=quotient_dimension))
    vector_index = vector_index_map(vectors)
    hilbert_dimension = len(vectors)
    zero = tuple(0 for _ in range(quotient_dimension))

    # Declared symmetric non-stabilizer seed: it distinguishes only zero from
    # nonzero quotient vectors, so every top action fixes it.  Its complex
    # relative amplitude is a modelling choice, not a derived phase.
    seed_phase = np.exp(1j * np.pi / 4.0)
    fiducial = np.asarray([
        1.0 if vector == zero else 2.0 * seed_phase for vector in vectors
    ], dtype=complex)
    fiducial /= np.linalg.norm(fiducial)

    omega = np.exp(2j * np.pi / modulus)
    phase_labels = tuple(itertools.product(vectors, vectors))
    states = np.zeros(
        (hilbert_dimension, len(phase_labels)), dtype=complex
    )
    for column, (shift, clock) in enumerate(phase_labels):
        shift_array = np.asarray(shift, dtype=int)
        clock_array = np.asarray(clock, dtype=int)
        for old, vector in enumerate(vectors):
            vector_array = np.asarray(vector, dtype=int)
            new_vector = tuple((vector_array + shift_array) % modulus)
            exponent = int(clock_array @ gram @ vector_array % modulus)
            states[vector_index[new_vector], column] = omega ** exponent * fiducial[old]

    comparison = states / np.sqrt(hilbert_dimension)
    coisometry_residual = float(np.max(np.abs(
        comparison @ comparison.conj().T - np.eye(hilbert_dimension)
    )))

    # Adjacent transpositions generate S_m.  Exact covariance for these
    # generators, together with the already-audited representation laws,
    # establishes covariance for the full top group.
    generator_count = top_count - 1
    generator_actions = actions[:0]
    all_permutations = tuple(itertools.permutations(range(top_count)))
    action_by_permutation = {
        permutation: action
        for permutation, action in zip(all_permutations, actions)
    }
    generator_actions = [
        action_by_permutation[permutation]
        for permutation in adjacent_generators(top_count)
    ]
    covariance_residual = 0.0
    fiducial_residual = 0.0
    phase_label_index = {label: index for index, label in enumerate(phase_labels)}
    for action in generator_actions:
        vector_mapping = [
            vector_index[mat_vec(action, vector, modulus)] for vector in vectors
        ]
        transformed_fiducial = np.zeros_like(fiducial)
        transformed_fiducial[vector_mapping] = fiducial
        fiducial_residual = max(
            fiducial_residual,
            float(np.max(np.abs(transformed_fiducial - fiducial))),
        )
        transformed_states = np.zeros_like(states)
        transformed_states[vector_mapping, :] = states
        label_mapping = [
            phase_label_index[(
                mat_vec(action, shift, modulus),
                mat_vec(action, clock, modulus),
            )]
            for shift, clock in phase_labels
        ]
        covariance_residual = max(
            covariance_residual,
            float(np.max(np.abs(
                transformed_states - states[:, label_mapping]
            ))),
        )

    # Search a deterministic finite block for a non-real, gauge-invariant
    # three-state Bargmann invariant.  The phase is evidence of capability;
    # its value is not claimed to be selected by CST.
    search_size = min(len(phase_labels), 256)
    gram_block = states[:, :search_size].conj().T @ states[:, :search_size]
    best_bargmann = 0.0 + 0.0j
    best_score = -1.0
    best_indices = None
    for first in range(1, search_size):
        for second in range(first + 1, search_size):
            bargmann = (
                gram_block[0, first]
                * gram_block[first, second]
                * gram_block[second, 0]
                / hilbert_dimension ** 3
            )
            score = abs(bargmann.imag)
            if score > best_score:
                best_score = score
                best_bargmann = bargmann
                best_indices = (0, first, second)

    checks = {
        "declared_seed_is_top_invariant": fiducial_residual < TOL,
        "Weyl_orbit_comparison_is_coisometry": coisometry_residual < TOL,
        "top_generators_have_exact_quantum_intertwiners": covariance_residual < TOL,
        "nonreal_Bargmann_phase_exists_in_search_block": (
            abs(best_bargmann.imag) > 1.0e-12
        ),
    }
    return {
        "top_count": top_count,
        "prime": modulus,
        "top_quotient_dimension": quotient_dimension,
        "boundary_Hilbert_dimension": hilbert_dimension,
        "Weyl_frame_label_count": len(phase_labels),
        "fiducial": (
            "normalized amplitudes 1 on zero and 2 exp(i pi/4) on every nonzero vector"
        ),
        "fiducial_is_derived": False,
        "generator_count": generator_count,
        "fiducial_invariance_residual": fiducial_residual,
        "coisometry_residual": coisometry_residual,
        "quantum_covariance_residual": covariance_residual,
        "Bargmann_search_size": search_size,
        "Bargmann_indices": best_indices,
        "Bargmann_phase": float(np.angle(best_bargmann)),
        "Bargmann_magnitude": float(abs(best_bargmann)),
        "checks": checks,
    }


def main():
    modules = [
        analyze_module(top_count, prime)
        for top_count in (3, 4, 5)
        for prime in (2, 3, 5, 7)
    ]
    divisible_modules = [
        module for module in modules
        if module["top_count"] % module["prime"] == 0
    ]
    weyl_frames = [invariant_weyl_frame(module) for module in divisible_modules]

    # Remove internal matrices from the public certificate.
    public_modules = []
    for module in modules:
        public_modules.append({
            key: value for key, value in module.items() if not key.startswith("_")
        })

    checks = {
        "all_12_module_censuses_pass": all(
            all(module["checks"].values()) for module in modules
        ),
        "divisible_cases_are_exactly_3_3__4_2__5_5": (
            [(module["top_count"], module["prime"])
             for module in divisible_modules]
            == [(3, 3), (4, 2), (5, 5)]
        ),
        "all_divisible_cases_support_covariant_Weyl_frames": all(
            all(frame["checks"].values()) for frame in weyl_frames
        ),
        "only_m3_p3_has_one_top_dimension_and_nine_labels": all(
            (module["top_count"], module["prime"]) == (3, 3)
            for module in divisible_modules
            if module["canonical_top_symmetric_register"][
                "top_quotient_dimension"
            ] == 1
        ) and sum(
            module["canonical_top_symmetric_register"][
                "top_quotient_dimension"
            ] == 1
            for module in divisible_modules
        ) == 1,
        "K_sized_sign_quotient_is_unique_to_m3_p3_in_census": [
            (module["top_count"], module["prime"])
            for module in modules if module["Hom_to_sign_dimension"] > 0
        ] == [(3, 3)],
    }

    result = {
        "experiment": (
            "automorphic-top modular quotient census and invariant Weyl-frame gate"
        ),
        "module_census": public_modules,
        "divisible_case_Weyl_frames": weyl_frames,
        "summary": {
            "modular_rule": (
                "a diagonal common mode exists iff characteristic p divides top "
                "multiplicity m; quotient top dimension is then m-2"
            ),
            "nondivisible_rule": (
                "the zero-sum top module has no proper invariant subspace in the census"
            ),
            "Hesse_speciality": (
                "m=3,p=3 is the unique divisible case with one top quotient "
                "dimension, hence K=F3^2 and nine Weyl labels"
            ),
            "larger_examples": {
                "m4_p2": "top quotient 2, phase space F2^4, 16 labels, Hilbert dimension 4",
                "m5_p5": "top quotient 3, phase space F5^6, 15625 labels, Hilbert dimension 125",
            },
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "complete invariant-subspace enumeration in dimensions at most four"
            ),
            "observable": (
                "top-module quotient, descended bilinear form, and quantum intertwining"
            ),
            "smuggled_assumption": (
                "the symmetric Weyl fiducial is declared, not derived; only existence "
                "of a covariant comparison is claimed"
            ),
            "algorithm_artifact": (
                "all subspaces and all top actions are exact; quantum covariance is "
                "checked on a generating set"
            ),
            "effect_size": (
                "exact algebraic quotients and machine-precision coisometries; the "
                "m5,p5 phase witness is tiny and only certifies existence"
            ),
            "simplest_alternative": (
                "modular permutation-module structure fully explains the pattern"
            ),
            "falsifier": (
                "an unexpected invariant submodule, degenerate descended form, or "
                "nonzero Weyl covariance residual"
            ),
        },
        "decision": {
            "characteristic_divides_top_count_rule_generalizes": all(checks.values()),
            "nine_state_Hesse_quotient_generalizes_unchanged": False,
            "m3_p3_is_uniquely_minimal_in_tested_family": all(checks.values()),
            "Weyl_fiducials_are_selected_by_CST": False,
            "next_gate": (
                "decide whether the causal growth dynamics can select or prepare the "
                "diagonal-coherent quotient fibers, rather than merely permitting "
                "a terminal comparison on them"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.ndarray):
            return value.tolist()
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_automorphic_top_modular_census.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("automorphic-top modular census failed")


if __name__ == "__main__":
    main()
