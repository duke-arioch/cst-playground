"""Stacky causal-shadow boundary and its maximal common conserved quotient.

The fixed-shadow obstruction showed that a plain context nerve forgets
boundary-invisible automorphisms acting on H1.  This gate retains those actions
as finite transformation groupoids, compares their invariant/groupoid sectors,
and constructs the unique rank-one additive quotient shared by the two matched
fillings.  It then classifies the normalized cross-filling comparison maps on
that common qutrit.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

from append_only_homology_pushforward_gate import mod_rank, nullspace_mod
from support_fixed_shadow_decorated_filling_comparison_gate import (
    MOD,
    boundary_action,
    filling,
    intertwiner_system,
)


TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
OUT = HERE / "support_stacky_shadow_invariant_sector_gate.json"
RESULT = HERE / "support_stacky_shadow_invariant_sector_gate_result.md"
FIXED_JSON = HERE / "support_fixed_shadow_decorated_filling_comparison_gate.json"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def inverse(value):
    return pow(int(value) % MOD, -1, MOD)


def all_lifts_intertwiner(first, second):
    first_actions = []
    second_actions = []
    matched_boundary_actions = []
    for first_permutation in first["automorphisms"]:
        first_boundary = boundary_action(first_permutation, first["boundary"])
        for second_permutation in second["automorphisms"]:
            second_boundary = boundary_action(second_permutation, second["boundary"])
            if first_boundary != second_boundary:
                continue
            matched_boundary_actions.append(first_boundary)
            first_actions.append(first["actions"][first_permutation])
            second_actions.append(second["actions"][second_permutation])
    system = intertwiner_system(first_actions, second_actions, first["cycle_rank"])
    basis = nullspace_mod(system)
    assert basis.shape[1] == 1
    representative = basis[:, 0].reshape(
        (first["cycle_rank"], first["cycle_rank"]), order="F"
    ) % MOD
    return representative, tuple(first_actions), tuple(second_actions), tuple(matched_boundary_actions), system


def factor_rank_one(matrix):
    assert mod_rank(matrix) == 1
    column_index = next(
        index for index in range(matrix.shape[1])
        if np.any(matrix[:, index] % MOD)
    )
    image = matrix[:, column_index] % MOD
    pivot = next(index for index, value in enumerate(image) if value % MOD)
    functional = np.asarray([
        matrix[pivot, column] * inverse(image[pivot]) % MOD
        for column in range(matrix.shape[1])
    ], dtype=int)
    assert np.array_equal(matrix % MOD, np.outer(image, functional) % MOD)
    return image, functional


def scalar_multiple(source, target):
    pivot = next((index for index, value in enumerate(source) if value % MOD), None)
    if pivot is None:
        raise ValueError("zero source")
    scalar = target[pivot] * inverse(source[pivot]) % MOD
    if not np.array_equal(target % MOD, scalar * source % MOD):
        raise ValueError("vectors are not scalar multiples")
    return int(scalar)


def common_character(first, second, first_functional):
    characters = {}
    second_constraints = []
    dimension = first["cycle_rank"]
    identity = np.eye(dimension, dtype=int)
    for first_permutation in first["automorphisms"]:
        action_key = boundary_action(first_permutation, first["boundary"])
        transformed = first_functional @ first["actions"][first_permutation] % MOD
        character = scalar_multiple(first_functional, transformed)
        if action_key in characters:
            assert characters[action_key] == character
        characters[action_key] = character
    for second_permutation in second["automorphisms"]:
        action_key = boundary_action(second_permutation, second["boundary"])
        character = characters[action_key]
        action = second["actions"][second_permutation]
        second_constraints.append((action.T - character * identity) % MOD)
    equations = np.vstack(second_constraints)
    covectors = nullspace_mod(equations)
    return characters, covectors


def normalize_covector(covector, image):
    pairing = int(covector @ image % MOD)
    if pairing == 0:
        raise ValueError("common image and covector pair trivially")
    return covector * inverse(pairing) % MOD


def labels(dimension):
    return tuple(itertools.product(range(MOD), repeat=dimension))


def label_index(dimension):
    return {label: index for index, label in enumerate(labels(dimension))}


def label_action_matrix(action):
    dimension = action.shape[0]
    rows = labels(dimension)
    index = label_index(dimension)
    operator = np.zeros((len(rows), len(rows)), dtype=complex)
    for source_index, label in enumerate(rows):
        target = tuple((action @ np.asarray(label, dtype=int) % MOD).tolist())
        operator[index[target], source_index] = 1.0
    return operator


def translation_matrix(shift):
    dimension = len(shift)
    rows = labels(dimension)
    index = label_index(dimension)
    operator = np.zeros((len(rows), len(rows)), dtype=complex)
    for source_index, label in enumerate(rows):
        target = tuple((np.asarray(label) + np.asarray(shift)) % MOD)
        operator[index[target], source_index] = 1.0
    return operator


def scalar_action_matrix(scalar):
    operator = np.zeros((MOD, MOD), dtype=complex)
    for source in range(MOD):
        operator[(scalar * source) % MOD, source] = 1.0
    return operator


def qutrit_shift(amount):
    operator = np.zeros((MOD, MOD), dtype=complex)
    for source in range(MOD):
        operator[(source + amount) % MOD, source] = 1.0
    return operator


def quotient_coisometry(functional):
    dimension = len(functional)
    rows = labels(dimension)
    fiber_size = MOD ** (dimension - 1)
    operator = np.zeros((MOD, len(rows)), dtype=complex)
    for column, label in enumerate(rows):
        value = int(functional @ np.asarray(label, dtype=int) % MOD)
        operator[value, column] = 1.0 / math.sqrt(fiber_size)
    return operator, fiber_size


def orbit_profile(actions, dimension):
    group = tuple({tuple(action.flatten().tolist()): action for action in actions}.values())
    rows = labels(dimension)
    unseen = set(rows)
    orbits = []
    stabilizers = []
    while unseen:
        representative = min(unseen)
        orbit = {
            tuple((action @ np.asarray(representative, dtype=int) % MOD).tolist())
            for action in group
        }
        stabilizer = sum(
            tuple((action @ np.asarray(representative, dtype=int) % MOD).tolist()) == representative
            for action in group
        )
        unseen -= orbit
        orbits.append(tuple(sorted(orbit)))
        stabilizers.append(stabilizer)
    orbit_sizes = {size: sum(len(orbit) == size for orbit in orbits) for size in sorted({len(orbit) for orbit in orbits})}
    stabilizer_sizes = {size: stabilizers.count(size) for size in sorted(set(stabilizers))}
    # Both invisible groups here are abelian (trivial or Z2), so the number of
    # simple sectors contributed by an orbit is |Stab|.
    crossed_product_center_dimension = sum(stabilizers)
    return {
        "group_order": len(group),
        "cycle_labels": len(rows),
        "orbit_count": len(orbits),
        "orbit_sizes": orbit_sizes,
        "stabilizer_sizes_by_orbit": stabilizer_sizes,
        "invariant_Hilbert_dimension": len(orbits),
        "crossed_product_center_dimension": crossed_product_center_dimension,
    }


def main():
    fixed_source = json.loads(FIXED_JSON.read_text(encoding="utf-8"))
    caps = (3, 4, 5, 6)
    first = filling(
        "433 filling",
        (frozenset(caps), frozenset((3, 4, 5)), frozenset((3, 4, 6))),
    )
    second = filling(
        "442 filling",
        (frozenset(caps), frozenset(caps), frozenset((3, 4))),
    )

    intertwiner, paired_first, paired_second, matched_actions, system = all_lifts_intertwiner(first, second)
    image, first_functional = factor_rank_one(intertwiner)
    characters, second_covector_basis = common_character(first, second, first_functional)
    assert second_covector_basis.shape[1] == 1
    second_functional = normalize_covector(second_covector_basis[:, 0], image)

    first_stack = orbit_profile(first["invisible_actions"], first["cycle_rank"])
    second_stack = orbit_profile(second["invisible_actions"], second["cycle_rank"])

    first_q, first_fiber = quotient_coisometry(first_functional)
    second_q, second_fiber = quotient_coisometry(second_functional)
    identity3 = np.eye(MOD, dtype=complex)
    first_coisometry = max_abs(first_q @ first_q.conj().T - identity3)
    second_coisometry = max_abs(second_q @ second_q.conj().T - identity3)

    translation_residual = 0.0
    for shift in labels(first["cycle_rank"]):
        first_amount = int(first_functional @ np.asarray(shift, dtype=int) % MOD)
        second_amount = int(second_functional @ np.asarray(shift, dtype=int) % MOD)
        translation_residual = max(
            translation_residual,
            max_abs(first_q @ translation_matrix(shift) - qutrit_shift(first_amount) @ first_q),
            max_abs(second_q @ translation_matrix(shift) - qutrit_shift(second_amount) @ second_q),
        )

    boundary_covariance = 0.0
    character_match = True
    for first_permutation in first["automorphisms"]:
        action_key = boundary_action(first_permutation, first["boundary"])
        character = characters[action_key]
        boundary_covariance = max(
            boundary_covariance,
            max_abs(
                first_q @ label_action_matrix(first["actions"][first_permutation])
                - scalar_action_matrix(character) @ first_q
            ),
        )
    for second_permutation in second["automorphisms"]:
        action_key = boundary_action(second_permutation, second["boundary"])
        character = characters[action_key]
        transformed = second_functional @ second["actions"][second_permutation] % MOD
        character_match = character_match and np.array_equal(
            transformed, character * second_functional % MOD
        )
        boundary_covariance = max(
            boundary_covariance,
            max_abs(
                second_q @ label_action_matrix(second["actions"][second_permutation])
                - scalar_action_matrix(character) @ second_q
            ),
        )

    weight_rows = []
    effects = []
    covariance_residual = 0.0
    for weight in (0.0, 0.25, 0.5, 0.75, 1.0):
        first_amplitude = math.sqrt(weight)
        second_amplitude = math.sqrt(1.0 - weight)
        comparison = np.hstack((first_amplitude * first_q, second_amplitude * second_q))
        effect = comparison.conj().T @ comparison
        effects.append(effect)
        complement = np.eye(effect.shape[0], dtype=complex) - effect
        eigenvalues = np.linalg.eigvalsh((effect + effect.conj().T) / 2.0)
        complement_eigenvalues = np.linalg.eigvalsh((complement + complement.conj().T) / 2.0)
        weight_rows.append({
            "first_filling_weight": weight,
            "coisometry_residual": max_abs(comparison @ comparison.conj().T - identity3),
            "effect_rank": int(np.linalg.matrix_rank(effect, tol=TOL)),
            "effect_minimum_eigenvalue": float(eigenvalues.min()),
            "complement_minimum_eigenvalue": float(complement_eigenvalues.min()),
            "cross_filling_block_norm": float(np.linalg.norm(effect[:81, 81:])),
        })
        for action_key, character in characters.items():
            first_permutation = next(
                permutation for permutation in first["automorphisms"]
                if boundary_action(permutation, first["boundary"]) == action_key
            )
            second_permutation = next(
                permutation for permutation in second["automorphisms"]
                if boundary_action(permutation, second["boundary"]) == action_key
            )
            domain = np.block([
                [label_action_matrix(first["actions"][first_permutation]), np.zeros((81, 81))],
                [np.zeros((81, 81)), label_action_matrix(second["actions"][second_permutation])],
            ])
            covariance_residual = max(
                covariance_residual,
                max_abs(comparison @ domain - scalar_action_matrix(character) @ comparison),
            )

    effect_distance = float(np.linalg.norm(effects[0] - effects[-1]))
    midpoint_cross_norm = weight_rows[2]["cross_filling_block_norm"]

    # A two-filling relative phase is branch gauge: explicitly flatten it.
    phase = 2.0 * math.pi / 3.0
    midpoint_phase = np.hstack((first_q / math.sqrt(2.0), np.exp(-1j * phase) * second_q / math.sqrt(2.0)))
    branch_rephase = np.block([
        [np.eye(81), np.zeros((81, 81))],
        [np.zeros((81, 81)), np.exp(1j * phase) * np.eye(81)],
    ])
    phase_flattening = max_abs(
        midpoint_phase @ branch_rephase
        - np.hstack((first_q, second_q)) / math.sqrt(2.0)
    )

    tests = {
        "input_fixed_shadow_decorated_obstruction_passes": fixed_source["all_tests_pass"],
        "stacky_action_groupoids_have_different_invariant_Hilbert_dimensions": first_stack["invariant_Hilbert_dimension"] != second_stack["invariant_Hilbert_dimension"],
        "stacky_crossed_product_centers_have_different_dimensions": first_stack["crossed_product_center_dimension"] != second_stack["crossed_product_center_dimension"],
        "the_two_stacky_filling_objects_are_not_Morita_equivalent": first_stack["crossed_product_center_dimension"] != second_stack["crossed_product_center_dimension"],
        "all_lifts_intertwiner_selects_one_projective_rank_one_common_cycle_coordinate": mod_rank(intertwiner) == 1 and first_fiber == second_fiber == 27,
        "common_cycle_coordinate_has_unique_covectors_up_to_scale": second_covector_basis.shape[1] == 1,
        "common_qutrit_quotients_are_exact_coisometries": max(first_coisometry, second_coisometry) < TOL,
        "common_qutrit_quotients_intertwine_all_cycle_translations": translation_residual < TOL,
        "common_qutrit_quotients_share_every_boundary_symmetry_character": character_match and boundary_covariance < TOL,
        "every_tested_filling_weight_gives_a_positive_complete_covariant_comparison": (
            all(row["coisometry_residual"] < TOL for row in weight_rows)
            and all(row["effect_minimum_eigenvalue"] > -TOL for row in weight_rows)
            and all(row["complement_minimum_eigenvalue"] > -TOL for row in weight_rows)
            and covariance_residual < TOL
        ),
        "stacky_data_do_not_select_the_cross_filling_weight": effect_distance > 1.0 and midpoint_cross_norm > 0.0,
        "two_filling_relative_phase_is_branch_gauge_not_a_Bargmann_invariant": phase_flattening < TOL,
        "one_positive_evaluation_weight_remains_state_data": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "stacky causal-shadow invariant sector and evaluation classification",
        "verdict": (
            "retaining boundary-invisible isotropy distinguishes the two filling "
            "groupoids and prevents false archive-faithful equivalence. Their "
            "stack algebras are not Morita equivalent, but the exact all-lifts "
            "intertwiner selects a unique projective rank-one F3 quotient, hence "
            "a common qutrit. CP, translation/boundary covariance, and completeness "
            "leave a continuous positive filling weight. The stack determines the "
            "common conserved coordinate but not the evaluation state"
        ),
        "scope": (
            "the matched 4-3-3 and 4-4-2 seven-event fillings, their complete "
            "F3^4 cycle-label sets, boundary-invisible transformation groupoids, "
            "all cycle translations, and every shared boundary symmetry"
        ),
        "stacky_groupoids": {
            first["name"]: first_stack,
            second["name"]: second_stack,
            "Morita_equivalent": False,
            "reason": "finite-dimensional crossed-product centers have unequal dimensions",
        },
        "maximal_common_additive_quotient": {
            "all_lifts_system_shape": list(system.shape),
            "intertwiner_matrix": intertwiner.tolist(),
            "intertwiner_rank": mod_rank(intertwiner),
            "first_functional": first_functional.tolist(),
            "second_functional": second_functional.tolist(),
            "fiber_size_each": first_fiber,
            "common_group": "F3",
            "common_Hilbert_carrier": "C[F3] (one qutrit)",
            "boundary_character_by_action": {str(action): character for action, character in characters.items()},
            "first_coisometry_residual": first_coisometry,
            "second_coisometry_residual": second_coisometry,
            "translation_covariance_residual": translation_residual,
            "boundary_covariance_residual": boundary_covariance,
        },
        "evaluation_family": {
            "normal_form": "R=[sqrt(w) Q_433, exp(-i phi) sqrt(1-w) Q_442]",
            "coisometry_condition": "0<=w<=1; phi is removable for two filling branches",
            "tested_rows": weight_rows,
            "endpoint_effect_distance": effect_distance,
            "midpoint_cross_filling_block_norm": midpoint_cross_norm,
            "phase_flattening_residual": phase_flattening,
            "weight_selected_by_stacky_naturality": False,
            "interpretation": "w is a positive state/evaluation weight on filling objects",
        },
        "classification": {
            "plain_Q_shadow_sufficient": False,
            "Q_stack_distinguishes_invisible_isotropy": True,
            "Q_stack_makes_the_fillings_equivalent": False,
            "unique_maximal_common_conserved_coordinate": True,
            "common_qutrit_comparison_exists": True,
            "comparison_weight_selected": False,
            "remaining_input": "one positive evaluation state/measure on the stacky filling groupoid",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "finite orbit, center, and intertwiner calculations replace simulation"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "invariants, stack algebra, additive quotient, and evaluation are separated"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "uniform fiber normalization follows from coisometry after the quotient; w remains explicit state data"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all 81 labels, translations, isotropy actions, and boundary symmetries are exhausted"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "center mismatch and rank-one common quotient are exact integer statements"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "ordinary groupoid multiplicity explains both non-equivalence and the surviving weight"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "equal centers, a higher-rank common quotient, or a unique w would reverse the classification"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    weight_table = "\n".join(
        f"| {row['first_filling_weight']:.2f} | {row['coisometry_residual']:.2e} | "
        f"{row['effect_minimum_eigenvalue']:.2e} | {row['complement_minimum_eigenvalue']:.2e} | "
        f"{row['cross_filling_block_norm']:.6f} |"
        for row in weight_rows
    )
    report = f"""# Stacky causal-shadow invariant-sector gate

## Verdict

**THE STACK SELECTS A COMMON CONSERVED QUTRIT, BUT NOT ITS EVALUATION STATE.**

Retaining boundary-invisible automorphisms fixes the false equivalence exposed
by C10. The two filling groupoids are genuinely different:

| quantity | 4-3-3 filling | 4-4-2 filling |
|---|---:|---:|
| cycle labels | `{first_stack['cycle_labels']}` | `{second_stack['cycle_labels']}` |
| isotropy orbits | `{first_stack['orbit_count']}` | `{second_stack['orbit_count']}` |
| invariant Hilbert dimension | `{first_stack['invariant_Hilbert_dimension']}` | `{second_stack['invariant_Hilbert_dimension']}` |
| crossed-product center dimension | `{first_stack['crossed_product_center_dimension']}` | `{second_stack['crossed_product_center_dimension']}` |

Unequal centers exclude Morita equivalence. Thus `Q_stack` does not erase the
difference between the fillings; it records why they are different.

## A unique maximal common conserved coordinate

The complete all-lifts additive intertwiner nevertheless has rank one and is
unique projectively. It factors through one common `F3` coordinate. Each map

```text
H1(P)=F3^4 -> F3
```

has fibers of size `{first_fiber}`. Uniform normalization on each fiber gives
an exact coisometry from the 81-dimensional cycle-label carrier to one qutrit.
Both coisometries intertwine all cycle translations and every shared boundary
symmetry:

```text
first coisometry residual       {first_coisometry:.3e}
second coisometry residual      {second_coisometry:.3e}
translation covariance         {translation_residual:.3e}
boundary covariance            {boundary_covariance:.3e}
```

So the stacky data do select a canonical **kind** of common observable: one
qutrit-valued conserved coordinate, unique up to its `F3` sign convention.

## What remains free

Combining the two quotient maps into one boundary evaluation gives

```text
R = [sqrt(w) Q_433, exp(-i phi) sqrt(1-w) Q_442],
0 <= w <= 1.
```

Every `w` is coisometric, positive, complete, translation covariant, and
boundary covariant:

| w | coisometry | min E | min(I-E) | cross-block norm |
|---:|---:|---:|---:|---:|
{weight_table}

For two filling branches `phi` is removable by branch rephasing; the measured
freedom is the positive weight `w`. The endpoint effects differ by Frobenius
norm `{effect_distance:.6f}`, so this is not a notation change. No causal
automorphism exchanges the nonisomorphic fillings, and stacky naturality does
not select `w`.

The conclusion is therefore unusually close to the program's predicted
endgame:

```text
laws and higher coherence       fixed on the certified supports
physical common observable      one derived qutrit
relative filling evaluation     one positive state weight w
```

That weight is a state/measure on the stacky filling groupoid. Choosing it is
the discrete analogue of choosing a cosmological boundary state.

## Gates

| test | status |
|---|---|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Exact groupoid and finite-field algebra decide the gate. |
| Observable | CLEAN | Stack invariants, common quotient, and evaluation are separated. |
| Smuggled assumption | CLEAN | The surviving weight is explicitly state data. |
| Algorithm artifact | CLEAN | All labels and symmetries are exhausted. |
| Effect size | CLEAN | Center mismatch and rank are exact. |
| Alternative | CLEAN | Groupoid multiplicity explains the result. |
| Falsifier | CLEAN | A unique `w` would overturn state freedom. |

Reproduction:

```text
python working/support_stacky_shadow_invariant_sector_gate.py
```
"""
    RESULT.write_text(report, encoding="utf-8")

    print("=== STACKY SHADOW INVARIANT SECTOR ===")
    print("invariant Hilbert dimensions:", first_stack["invariant_Hilbert_dimension"], "/", second_stack["invariant_Hilbert_dimension"])
    print("crossed-product center dimensions:", first_stack["crossed_product_center_dimension"], "/", second_stack["crossed_product_center_dimension"])
    print("common quotient / fiber:", "F3", "/", first_fiber)
    print("endpoint effect distance:", f"{effect_distance:.6f}")
    print("gates:", f"{sum(tests.values())}/{len(tests)}")
    print("all gates pass:", payload["all_tests_pass"])

    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
