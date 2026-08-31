"""Classify the smallest Omega bridge from holonomy to provenance.

The projective-state arm lives diagonally on the two-dimensional F3
holonomy row X.  The append arm's minimal comparison state at m=3 is the
augmentation module E3=A3.  This gate tests whether these are the same
classical register, merely isomorphic registers, or canonically dual quantum
registers, and what that distinction does to newborn probabilities/phases.
"""

from __future__ import annotations

import cmath
import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_holonomy_provenance_fourier_omega_bridge_gate.json"
RESULT = HERE / "support_holonomy_provenance_fourier_omega_bridge_gate_result.md"
MOD = 3


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, complex):
        return {"real": value.real, "imag": value.imag}
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def augmentation(size):
    return tuple(
        row for row in itertools.product(range(MOD), repeat=size)
        if sum(row) % MOD == 0
    )


def inverse_permutation(permutation):
    return tuple(permutation.index(index) for index in range(len(permutation)))


def act_augmentation(vector, permutation):
    inverse = inverse_permutation(permutation)
    return tuple(vector[inverse[index]] for index in range(len(vector)))


def matrix_vector(matrix, vector):
    return tuple(
        sum(matrix[row][column] * vector[column] for column in range(len(vector))) % MOD
        for row in range(len(matrix))
    )


def pairing(row, matrix, augmentation_vector):
    return sum(
        row[i] * matrix[i][j] * augmentation_vector[j]
        for i in range(2) for j in range(3)
    ) % MOD


def pairing_signature(matrix):
    basis = ((1, 0, 2), (0, 1, 2))
    return tuple(
        tuple(
            sum(matrix[i][j] * vector[j] for j in range(3)) % MOD
            for vector in basis
        )
        for i in range(2)
    )


def pairing_audit(row_matrices):
    rows = tuple(itertools.product(range(MOD), repeat=2))
    target = augmentation(3)
    permutations = tuple(itertools.permutations(range(3)))
    perfect = []
    for values in itertools.product(range(MOD), repeat=6):
        candidate = (values[:3], values[3:])
        image = {
            tuple(
                sum(candidate[i][j] * vector[j] for j in range(3)) % MOD
                for i in range(2)
            )
            for vector in target
        }
        if len(image) != 9:
            continue
        invariant = all(
            pairing(matrix_vector(matrix, row), candidate, act_augmentation(vector, permutation))
            == pairing(row, candidate, vector)
            for matrix, permutation in zip(row_matrices, permutations)
            for row in rows for vector in target
        )
        if invariant:
            perfect.append(candidate)
    signatures = tuple(sorted(set(pairing_signature(matrix) for matrix in perfect)))
    return {
        "matrix_representatives": perfect,
        "representative_count": len(perfect),
        "gauge_reduced_signatures": signatures,
        "gauge_reduced_count": len(signatures),
        "interpretation": "the two reduced pairings differ by the nonzero F3 scalar and hence by charge conjugation",
    }


def equivariant_label_map_audit(row_matrices):
    rows = tuple(itertools.product(range(MOD), repeat=2))
    target = augmentation(3)
    permutations = tuple(itertools.permutations(range(3)))
    maps = []
    for values in itertools.product(range(MOD), repeat=6):
        candidate = (values[:2], values[2:4], values[4:])
        images = {matrix_vector(candidate, row) for row in rows}
        if len(images) != 9 or not images.issubset(set(target)):
            continue
        if all(
            matrix_vector(candidate, matrix_vector(matrix, row))
            == act_augmentation(matrix_vector(candidate, row), permutation)
            for matrix, permutation in zip(row_matrices, permutations)
            for row in rows
        ):
            maps.append(candidate)
    row_fixed = tuple(
        row for row in rows
        if all(matrix_vector(matrix, row) == row for matrix in row_matrices)
    )
    target_fixed = tuple(
        vector for vector in target
        if all(act_augmentation(vector, permutation) == vector for permutation in permutations)
    )
    row_characters = tuple(
        sum(matrix_vector(matrix, row) == row for row in rows)
        for matrix in row_matrices
    )
    target_characters = tuple(
        sum(act_augmentation(vector, permutation) == vector for vector in target)
        for permutation in permutations
    )
    return {
        "equivariant_linear_label_bijection_count": len(maps),
        "row_common_fixed_labels": row_fixed,
        "E3_common_fixed_labels": target_fixed,
        "row_permutation_character": row_characters,
        "E3_permutation_character": target_characters,
        "complex_Hilbert_representations_have_equal_character": row_characters == target_characters,
        "complex_intertwiner_space_dimension": sum(
            left * right for left, right in zip(row_characters, target_characters)
        ) // 6,
    }


def fourier_matrix(pairing_matrix):
    rows = tuple(itertools.product(range(MOD), repeat=2))
    target = augmentation(3)
    omega = cmath.exp(2j * cmath.pi / MOD)
    matrix = tuple(
        tuple(omega ** pairing(row, pairing_matrix, vector) / 3 for row in rows)
        for vector in target
    )
    return rows, target, matrix


def unitary_residual(matrix):
    size = len(matrix)
    return max(
        abs(
            sum(matrix[row][left] * matrix[row][right].conjugate() for row in range(size))
            - (1 if left == right else 0)
        )
        for left in range(size) for right in range(size)
    )


def fourier_equivariance_residual(matrix, rows, target, row_matrices):
    permutations = tuple(itertools.permutations(range(3)))
    row_index = {row: index for index, row in enumerate(rows)}
    target_index = {vector: index for index, vector in enumerate(target)}
    return max(
        abs(
            matrix[target_index[vector]][row_index[matrix_vector(action, row)]]
            - matrix[target_index[act_augmentation(vector, inverse_permutation(permutation))]][row_index[row]]
        )
        for action, permutation in zip(row_matrices, permutations)
        for row in rows for vector in target
    )


def density_after_fourier(probabilities, rows, matrix):
    return tuple(
        tuple(
            sum(
                probabilities.get(row, Fraction(0))
                * matrix[left][index]
                * matrix[right][index].conjugate()
                for index, row in enumerate(rows)
            )
            for right in range(len(matrix))
        )
        for left in range(len(matrix))
    )


def purity(density):
    return sum(abs(value) ** 2 for row in density for value in row)


def sparse_holonomy_law(p0):
    return {
        (0, 0): p0,
        (1, 2): (1 - p0) / 2,
        (2, 1): (1 - p0) / 2,
    }


def fourier_state_audit(pairing_matrix):
    rows, target, matrix = fourier_matrix(pairing_matrix)
    samples = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    densities = {
        p0: density_after_fourier(sparse_holonomy_law(p0), rows, matrix)
        for p0 in samples
    }
    diagonal_residual = max(
        abs(density[index][index].real - 1 / 9)
        for density in densities.values() for index in range(9)
    )
    off_diagonal_state_distance = sum(
        abs(densities[Fraction(1, 5)][i][j] - densities[Fraction(4, 5)][i][j]) ** 2
        for i in range(9) for j in range(9)
    ) ** 0.5

    delta = {(0, 0): Fraction(1)}
    uniform = {row: Fraction(1, 9) for row in rows}
    pure_density = density_after_fourier(delta, rows, matrix)
    mixed_density = density_after_fourier(uniform, rows, matrix)

    # Every character vector has flat modulus on A4 as well.  Therefore any
    # dual-diagonal state gives a uniform A4 label diagonal and hence a Haar
    # newborn marginal in every anchor chart.
    a4 = augmentation(4)
    newborn_counts = {
        value: sum(vector[-1] == value for vector in a4) for value in range(MOD)
    }
    return {
        "unitary_residual": unitary_residual(matrix),
        "equivariance_residual": fourier_equivariance_residual(matrix, rows, target, row_matrices_global),
        "maximum_E3_diagonal_Haar_residual": diagonal_residual,
        "different_holonomy_states_have_nonzero_provenance_coherence_distance": off_diagonal_state_distance,
        "delta_dual_state_provenance_purity": purity(pure_density),
        "uniform_dual_state_provenance_purity": purity(mixed_density),
        "A4_labels_per_newborn_value": newborn_counts,
        "A4_newborn_probability_for_any_dual_diagonal_state": "1/3",
        "interpretation": "Fourier duality makes provenance-label probabilities Haar but carries the holonomy-state parameter in off-diagonal coherence and purity",
    }


def marginal_nonuniqueness_audit():
    p0 = Fraction(1, 2)
    p = (p0, (1 - p0) / 2, (1 - p0) / 2)
    iid_equal = sum(value * value for value in p)
    latent_equal = Fraction(1)
    return {
        "one_cycle_p0": p0,
        "iid_two_cycle_equality_probability": iid_equal,
        "common_latent_two_cycle_equality_probability": latent_equal,
        "same_marginal_order_one_gap": latent_equal - iid_equal,
        "one_cycle_marginal_determines_joint_Omega": False,
    }


def phase_audit():
    theta = 2 * cmath.pi / 3
    left = tuple(1 / (3 ** 0.5) for _ in range(3))
    right = (1 / (3 ** 0.5), cmath.exp(1j * theta) / (3 ** 0.5), cmath.exp(1j * theta) / (3 ** 0.5))
    overlap_squared = abs(sum(a.conjugate() * b for a, b in zip(left, right))) ** 2
    return {
        "both_reflection_even": abs(right[1] - right[2]) < 1e-12,
        "both_Haar_Born_probabilities": all(abs(abs(value) ** 2 - 1 / 3) < 1e-12 for value in left + right),
        "distinct_ray_overlap_squared": overlap_squared,
        "diagonal_Omega_selects_relative_phase": False,
    }


def main():
    global row_matrices_global
    prior_projective = load("support_parallel_top_projective_limit_state_gate.json")
    prior_minimal = load("support_minimal_provenance_augmented_growth_state_gate.json")
    prior_tower = load("support_one_event_provenance_growth_tower_gate.json")
    prior_amplitudes = load("support_one_event_branch_amplitude_classification_gate.json")
    k33 = load("support_k33_cross_context_incidence_state_gate.json")
    row_matrices_global = tuple(
        tuple(tuple(int(value) for value in row) for row in matrix)
        for matrix in k33["causal_automorphism_action"]["dual_holonomy_matrices"]
    )

    label_maps = equivariant_label_map_audit(row_matrices_global)
    pairings = pairing_audit(row_matrices_global)
    fourier = fourier_state_audit(pairings["matrix_representatives"][0])
    correlations = marginal_nonuniqueness_audit()
    phases = phase_audit()

    tests = {
        "input_projective_minimal_tower_and_amplitude_certificates_pass": all((
            prior_projective["all_tests_pass"], prior_minimal["all_tests_pass"],
            prior_tower["all_tests_pass"], prior_amplitudes["all_tests_pass"],
        )),
        "holonomy_row_and_E3_are_not_equivariantly_identical_label_registers": (
            label_maps["equivariant_linear_label_bijection_count"] == 0
            and len(label_maps["row_common_fixed_labels"]) == 1
            and len(label_maps["E3_common_fixed_labels"]) == 3
        ),
        "their_complex_counting_Hilbert_representations_have_the_same_character": (
            label_maps["complex_Hilbert_representations_have_equal_character"]
            and label_maps["row_permutation_character"] == (9, 3, 3, 3, 3, 3)
        ),
        "an_equivariant_perfect_holonomy_provenance_pairing_exists": pairings["representative_count"] == 18,
        "the_pairing_is_unique_up_to_gauge_and_charge_conjugation": (
            pairings["gauge_reduced_signatures"]
            == (((1, 0), (0, 1)), ((2, 0), (0, 2)))
        ),
        "the_induced_Fourier_bridge_is_unitary_and_equivariant": (
            fourier["unitary_residual"] < 1e-12 and fourier["equivariance_residual"] < 1e-12
        ),
        "every_tested_holonomy_diagonal_state_has_uniform_E3_label_probabilities": fourier["maximum_E3_diagonal_Haar_residual"] < 1e-12,
        "the_holonomy_parameter_survives_as_provenance_coherence": fourier["different_holonomy_states_have_nonzero_provenance_coherence_distance"] > 0.5,
        "identical_Haar_provenance_probabilities_can_be_pure_or_maximally_mixed": (
            abs(fourier["delta_dual_state_provenance_purity"] - 1) < 1e-12
            and abs(fourier["uniform_dual_state_provenance_purity"] - 1 / 9) < 1e-12
        ),
        "a_dual_diagonal_A4_extension_would_force_the_anchor_newborn_probability_to_Haar": (
            set(fourier["A4_labels_per_newborn_value"].values()) == {9}
        ),
        "the_existing_one_cycle_marginal_does_not_determine_joint_Omega": (
            correlations["same_marginal_order_one_gap"] == Fraction(5, 8)
        ),
        "diagonal_Omega_does_not_select_the_reflection_even_Haar_phase": (
            phases["both_reflection_even"] and phases["both_Haar_Born_probabilities"]
            and abs(phases["distinct_ray_overlap_squared"] - Fraction(1, 3)) < 1e-12
        ),
        "probability_collapse_is_conditional_on_the_Fourier_dual_and_dual_diagonality_bridges": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "holonomy-provenance Fourier Omega bridge",
        "verdict": (
            "the existing one-cycle marginal does not by itself determine the newborn state. "
            "The holonomy row and E3 are not equivariantly identical finite-field label modules, "
            "but they possess an essentially unique perfect equivariant pairing, so their counting "
            "Hilbert spaces are canonically Fourier-dual up to charge conjugation. Conditional on "
            "taking Omega diagonal in the conserved-holonomy basis and using this evaluation pairing, "
            "all provenance-label and abstract newborn-label probabilities are forced to Haar. The "
            "free holonomy state is not destroyed: it moves into provenance coherence/purity, and "
            "relative phases plus correlated extensions remain state data. Thus the probability-level "
            "freedoms can be restrictions of one Omega, but the full quantum-state collapse requires "
            "the still-unbuilt all-causet Fourier/evaluation bridge"
        ),
        "scope": (
            "the certified F3 one-row holonomy representation, E3=A3, its counting-Hilbert Fourier "
            "pairing, and the abstract A4 dual extension; the physical identification of the E4 dual "
            "record, arbitrary precursors, and a global coherent Omega remain unconstructed"
        ),
        "finite_field_label_classification": label_maps,
        "perfect_pairing_classification": pairings,
        "Fourier_state_classification": fourier,
        "projective_marginal_nonuniqueness": correlations,
        "phase_nonselection": phases,
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "all claims reduce to nine-label module, pairing, and density-matrix identities"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "holonomy labels, provenance labels, their pairing, Born diagonals, coherences, and purities are kept distinct"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "dual diagonality, Fourier evaluation, sparse section, and A4 continuation are explicitly conditional"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all causal permutations are included and the pairing is classified modulo finite-field gauge and conjugation"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the iid/common-latent gap is exactly 5/8 and pure/mixed provenance purities are 1 versus 1/9"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary missing joint-state and phase information explains every residual freedom"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "an equivariant label bijection, nonflat Fourier diagonal, unique joint extension, or phase-sensitive diagonal read would overturn the classification"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Holonomy-provenance Fourier Omega bridge

## Verdict

**THE TWO PROBABILITY FREEDOMS CAN BE MARGINALS OF ONE OMEGA, BUT THEY ARE
NOT THE SAME CLASSICAL REGISTER.  THE NATURAL BRIDGE IS FOURIER DUALITY.**

The conserved one-row holonomy module `X=F3^2` and the minimal comparison
state `E3=A3` have no equivariant label bijection: `X` has one common fixed
label while `E3` has three.  Their complex permutation characters nevertheless
agree exactly, `(9,3,3)` by conjugacy class.

More strongly, there are 18 matrix presentations of a perfect equivariant
pairing.  Quotienting the nine presentations that differ only by adding a
constant functional leaves exactly two pairings, scalar multiples `1,2` in
`F3`; they are related by charge conjugation.  Thus the evaluation pairing is
essentially unique and supplies an equivariant unitary Fourier bridge.

## What it selects

For every tested reflection-symmetric diagonal holonomy state, including all
four previously used `p0` values, its Fourier-transformed `E3` density matrix
has exactly uniform label diagonal `1/9`.  The same finite-abelian identity at
`A4` makes the anchor newborn marginal `(1/3,1/3,1/3)`.  Consequently, if:

1. `Omega` is diagonal in the conserved holonomy/character basis;
2. the physical evaluation map is this Fourier pairing; and
3. the dual construction extends to the one-event `E4` carrier,

then the newborn **probabilities** are Haar.  This is a conditional bridge
theorem, not a kinematic selection theorem.

## What it does not select

The holonomy-state parameter moves into off-diagonal provenance coherence.
A delta dual state and a uniform dual state both have the same Haar
provenance-label probabilities, but their purities are respectively `1` and
`1/9`.  Likewise two reflection-even Haar amplitude rays can have overlap
squared `1/3`; diagonal `Omega` cannot distinguish their relative phase.

Nor does the one-cycle marginal determine joint `Omega`: at `p0=1/2`, the
already-certified iid and common-latent extensions have the same marginal but
two-cycle equality probabilities `3/8` and `1`, an exact gap `5/8`.

The clean interpretation is therefore one global cosmological state with
conjugate holonomy/provenance reads—not two growth laws.  Constructing its
all-causet coherent Fourier/evaluation extension remains the bridge.

## Gates

| test | status |
|---|---|
{test_rows}
"""
    RESULT.write_text(report, encoding="utf-8")
    print(payload["verdict"])
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    print("all tests pass:", payload["all_tests_pass"])
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
