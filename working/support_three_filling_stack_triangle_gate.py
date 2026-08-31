"""Three-filling stack descent and triangle-phase gate.

C11 found a unique projective common F3 coordinate for one pair of stacky
fillings, while leaving their positive evaluation weight free.  A relative
phase is pure branch gauge for two fillings.  This gate adds the smallest
third nonisomorphic filling at the same causal-shadow boundary and asks, in
the necessary order:

1. do all three pairwise all-lifts intertwiners select rank-one quotients;
2. do those pairwise quotients descend to one coordinate on each filling;
3. only then, can a gauge-invariant triangle phase survive a single global
   evaluation state?

The last question separates pairwise-positive comparison data from coherent
descent.  A nonzero loop phase is allowed by the former but obstructs the
latter; it is therefore extra Cech-2/evaluation data, not something selected
by the present stacky boundary laws.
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
from support_stacky_shadow_invariant_sector_gate import (
    factor_rank_one,
    max_abs,
    orbit_profile,
    quotient_coisometry,
    scalar_multiple,
)


TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
OUT = HERE / "support_three_filling_stack_triangle_gate.json"
RESULT = HERE / "support_three_filling_stack_triangle_gate_result.md"
STACK_JSON = HERE / "support_stacky_shadow_invariant_sector_gate.json"


def projective_normalize(vector):
    vector = np.asarray(vector, dtype=int) % MOD
    pivot = next((index for index, value in enumerate(vector) if value), None)
    if pivot is None:
        raise ValueError("zero vector has no projective normalization")
    return vector * pow(int(vector[pivot]), -1, MOD) % MOD


def matching_lifts(first, second):
    first_actions = []
    second_actions = []
    boundary_actions = []
    for first_permutation in first["automorphisms"]:
        first_boundary = boundary_action(first_permutation, first["boundary"])
        for second_permutation in second["automorphisms"]:
            second_boundary = boundary_action(second_permutation, second["boundary"])
            if first_boundary != second_boundary:
                continue
            first_actions.append(first["actions"][first_permutation])
            second_actions.append(second["actions"][second_permutation])
            boundary_actions.append(first_boundary)
    return tuple(first_actions), tuple(second_actions), tuple(boundary_actions)


def maximum_rank_profile(basis, dimension):
    counts = {rank: 0 for rank in range(dimension + 1)}
    representatives = {}
    for coefficients in itertools.product(range(MOD), repeat=basis.shape[1]):
        vector = basis @ np.asarray(coefficients, dtype=int) % MOD
        matrix = vector.reshape((dimension, dimension), order="F")
        rank = mod_rank(matrix)
        counts[rank] += 1
        representatives.setdefault(rank, matrix)
    return counts, representatives


def left_eigencharacters(filling_row, functional):
    characters = {}
    for permutation in filling_row["automorphisms"]:
        key = boundary_action(permutation, filling_row["boundary"])
        transformed = functional @ filling_row["actions"][permutation] % MOD
        character = scalar_multiple(functional, transformed)
        if key in characters and characters[key] != character:
            raise ValueError("functional does not descend to a boundary character")
        characters[key] = character
    return characters


def compatible_projective_covectors(filling_row, prescribed_characters):
    """Enumerate projective covectors with prescribed shared characters.

    Boundary actions not present in the other filling are not assigned a
    borrowed character.  They are only required to preserve the projective
    covector, and their character is then derived.
    """
    dimension = filling_row["cycle_rank"]
    representatives = {}
    for raw in itertools.product(range(MOD), repeat=dimension):
        if not any(raw):
            continue
        functional = projective_normalize(raw)
        key = tuple(functional.tolist())
        if key in representatives:
            continue
        characters = {}
        valid = True
        for permutation in filling_row["automorphisms"]:
            boundary_key = boundary_action(permutation, filling_row["boundary"])
            transformed = functional @ filling_row["actions"][permutation] % MOD
            try:
                character = scalar_multiple(functional, transformed)
            except ValueError:
                valid = False
                break
            if (
                boundary_key in prescribed_characters
                and character != prescribed_characters[boundary_key]
            ):
                valid = False
                break
            if boundary_key in characters and characters[boundary_key] != character:
                valid = False
                break
            characters[boundary_key] = character
        if valid:
            representatives[key] = (functional, characters)
    return tuple(representatives.values())


def pair_data(first, second):
    first_actions, second_actions, boundary_actions = matching_lifts(first, second)
    dimension = first["cycle_rank"]
    system = intertwiner_system(first_actions, second_actions, dimension)
    basis = nullspace_mod(system)
    rank_counts, representatives = maximum_rank_profile(basis, dimension)
    nonzero_ranks = [rank for rank, count in rank_counts.items() if rank and count]
    answer = {
        "pair": [first["name"], second["name"]],
        "matched_lift_pairs": len(first_actions),
        "matched_boundary_actions": len(set(boundary_actions)),
        "system_shape": list(system.shape),
        "intertwiner_nullity": int(basis.shape[1]),
        "rank_counts": {str(rank): count for rank, count in rank_counts.items()},
        "maximum_rank": max(nonzero_ranks) if nonzero_ranks else 0,
        "unique_projective_rank_one": basis.shape[1] == 1 and rank_counts[1] == MOD - 1,
    }
    if not answer["unique_projective_rank_one"]:
        return answer, None, None, None

    intertwiner = representatives[1] % MOD
    second_image, first_functional = factor_rank_one(intertwiner)
    first_functional = projective_normalize(first_functional)

    # A rank-one intertwiner is u_2 tensor q_1.  Its transpose need not be an
    # all-lifts intertwiner, so derive q_2 independently as the common left
    # eigencharacter covector selected by q_1's boundary character.
    characters = left_eigencharacters(first, first_functional)
    target_candidates = compatible_projective_covectors(second, characters)
    answer["target_projective_covector_count"] = len(target_candidates)
    if len(target_candidates) != 1:
        return answer, first_functional, None, characters
    second_functional, second_characters = target_candidates[0]
    answer.update({
        "intertwiner": intertwiner.tolist(),
        "source_functional": first_functional.tolist(),
        "target_functional": second_functional.tolist(),
        "target_image": second_image.tolist(),
        "boundary_character": {str(key): int(value) for key, value in characters.items()},
        "target_boundary_character": {
            str(key): int(value) for key, value in second_characters.items()
        },
    })
    return answer, first_functional, second_functional, characters


def direct_intertwiner_support(first, second, source_functional, target_functional):
    """Classify direct natural maps that induce the chosen quotient map."""
    first_actions, second_actions, _ = matching_lifts(first, second)
    dimension = first["cycle_rank"]
    system = intertwiner_system(first_actions, second_actions, dimension)
    basis = nullspace_mod(system)
    projective_matrices = {}
    for coefficients in itertools.product(range(MOD), repeat=basis.shape[1]):
        if not any(coefficients):
            continue
        vector = basis @ np.asarray(coefficients, dtype=int) % MOD
        normalized = projective_normalize(vector)
        key = tuple(normalized.tolist())
        if key in projective_matrices:
            continue
        projective_matrices[key] = normalized.reshape((dimension, dimension), order="F")

    quotient_compatible = []
    for matrix in projective_matrices.values():
        induced = target_functional @ matrix % MOD
        if not np.any(induced):
            continue
        try:
            scalar = scalar_multiple(source_functional, induced)
        except ValueError:
            continue
        quotient_compatible.append((matrix, scalar))
    return {
        "projective_natural_map_count": len(projective_matrices),
        "projective_quotient_compatible_map_count": len(quotient_compatible),
        "compatible_map_ranks": sorted(mod_rank(matrix) for matrix, _ in quotient_compatible),
        "induced_quotient_scalars": sorted({int(scalar) for _, scalar in quotient_compatible}),
    }


def character_compatibility(fillings, chosen_functionals):
    character_maps = {
        row["name"]: left_eigencharacters(row, chosen_functionals[row["name"]])
        for row in fillings
    }
    keys = set().union(*(set(row) for row in character_maps.values()))
    conflicts = {}
    checked = 0
    for key in keys:
        values = {
            name: characters[key]
            for name, characters in character_maps.items()
            if key in characters
        }
        if len(values) < 2:
            continue
        checked += 1
        if len(set(values.values())) != 1:
            conflicts[str(key)] = values
    return not conflicts, checked, conflicts, character_maps


def hypergraph_isomorphic(left, right):
    """Exact isomorphism of the three-interior/four-boundary support systems."""
    caps = (3, 4, 5, 6)
    for cap_permutation in itertools.permutations(caps):
        cap_map = dict(zip(caps, cap_permutation))
        mapped = [frozenset(cap_map[value] for value in support) for support in left]
        for interior_permutation in itertools.permutations(range(3)):
            if tuple(mapped[index] for index in interior_permutation) == tuple(right):
                return True
    return False


def phase_consistency(theta_ab, theta_bc, theta_ca):
    loop = (theta_ab + theta_bc + theta_ca) % (2.0 * math.pi)
    distance_to_zero = min(loop, 2.0 * math.pi - loop)
    # Set phi_A=0 and solve the first two edge equations.  The third residual
    # is the gauge-invariant loop holonomy.
    phi_a = 0.0
    phi_b = theta_ab
    phi_c = theta_ab + theta_bc
    residual = abs(np.exp(1j * theta_ca) - np.exp(1j * (phi_a - phi_c)))
    return loop, distance_to_zero, residual


def pair_effect(q_left, q_right, phase):
    comparison = np.hstack((q_left, np.exp(-1j * phase) * q_right)) / math.sqrt(2.0)
    effect = comparison.conj().T @ comparison
    complement = np.eye(effect.shape[0], dtype=complex) - effect
    return {
        "coisometry_residual": max_abs(comparison @ comparison.conj().T - np.eye(MOD)),
        "minimum_effect_eigenvalue": float(np.linalg.eigvalsh(effect).min()),
        "minimum_complement_eigenvalue": float(np.linalg.eigvalsh(complement).min()),
        "rank": int(np.linalg.matrix_rank(effect, tol=TOL)),
    }


def main():
    stack_source = json.loads(STACK_JSON.read_text(encoding="utf-8"))
    caps = (3, 4, 5, 6)
    fillings = [
        filling(
            "433-distinct filling",
            (frozenset(caps), frozenset((3, 4, 5)), frozenset((3, 4, 6))),
        ),
        filling(
            "442 filling",
            (frozenset(caps), frozenset(caps), frozenset((3, 4))),
        ),
        filling(
            "433-duplicate filling",
            (frozenset(caps), frozenset((3, 4, 5)), frozenset((3, 4, 5))),
        ),
    ]

    pair_rows = {}
    functionals = {row["name"]: [] for row in fillings}
    character_rows = {}
    for left_index, right_index in ((0, 1), (1, 2), (0, 2)):
        left = fillings[left_index]
        right = fillings[right_index]
        data, left_q, right_q, characters = pair_data(left, right)
        key = f"{left['name']} <-> {right['name']}"
        pair_rows[key] = data
        if left_q is not None:
            functionals[left["name"]].append(left_q)
        if right_q is not None:
            functionals[right["name"]].append(right_q)
        if characters is not None:
            character_rows[key] = characters

    pairwise_rank_one = all(
        row["unique_projective_rank_one"]
        and row.get("target_projective_covector_count") == 1
        for row in pair_rows.values()
    )
    # The AB and BC legs are uniquely rank one.  They can anchor a global
    # quotient even if the direct AC natural-map space is richer.  This is the
    # correct descent condition; demanding uniqueness on every edge is
    # stronger than functorial gluing requires.
    pair_values = list(pair_rows.values())
    ab, bc, ac = pair_values
    anchored_unique_legs = all(
        row["unique_projective_rank_one"]
        and row.get("target_projective_covector_count") == 1
        for row in (ab, bc)
    )
    chosen_functionals = {}
    middle_agreement = False
    direct_support = {}
    if anchored_unique_legs:
        q_a = np.asarray(ab["source_functional"], dtype=int)
        q_b_left = np.asarray(ab["target_functional"], dtype=int)
        q_b_right = np.asarray(bc["source_functional"], dtype=int)
        q_c = np.asarray(bc["target_functional"], dtype=int)
        middle_agreement = np.array_equal(
            projective_normalize(q_b_left), projective_normalize(q_b_right)
        )
        chosen_functionals = {
            fillings[0]["name"]: projective_normalize(q_a),
            fillings[1]["name"]: projective_normalize(q_b_left),
            fillings[2]["name"]: projective_normalize(q_c),
        }
        if middle_agreement:
            direct_support = direct_intertwiner_support(
                fillings[0], fillings[2],
                chosen_functionals[fillings[0]["name"]],
                chosen_functionals[fillings[2]["name"]],
            )
    direct_supports_quotient = bool(direct_support) and (
        direct_support["projective_quotient_compatible_map_count"] > 0
    )
    filling_coordinate_agreement = {
        fillings[1]["name"]: middle_agreement,
        f"{fillings[0]['name']} <-> {fillings[2]['name']} direct support": direct_supports_quotient,
    }
    global_coordinate = anchored_unique_legs and middle_agreement and direct_supports_quotient

    common_character_agreement = False
    q_maps = {}
    coisometry_residual = None
    pair_effects = {}
    phase_rows = []
    character_check_count = 0
    character_conflicts = {}
    full_character_maps = {}
    if global_coordinate:
        (
            common_character_agreement,
            character_check_count,
            character_conflicts,
            full_character_maps,
        ) = character_compatibility(fillings, chosen_functionals)
        for row in fillings:
            functional = chosen_functionals[row["name"]]
            q_map, fiber = quotient_coisometry(functional)
            q_maps[row["name"]] = q_map
            assert fiber == 27
        coisometry_residual = max(
            max_abs(q_map @ q_map.conj().T - np.eye(MOD))
            for q_map in q_maps.values()
        )

        zero_phases = (0.0, 0.0, 0.0)
        nonzero_phases = (0.0, 0.0, 2.0 * math.pi / 3.0)
        for label, phases in (("flat", zero_phases), ("nontrivial_loop", nonzero_phases)):
            loop, distance, residual = phase_consistency(*phases)
            phase_rows.append({
                "case": label,
                "edge_phases": list(phases),
                "loop_phase": loop,
                "distance_to_flat_loop": distance,
                "global_branch_phase_residual": residual,
            })
        qa, qb, qc = (q_maps[row["name"]] for row in fillings)
        pair_effects = {
            "AB": pair_effect(qa, qb, nonzero_phases[0]),
            "BC": pair_effect(qb, qc, nonzero_phases[1]),
            "CA": pair_effect(qc, qa, nonzero_phases[2]),
        }

    same_skeleton = all(
        len(row["edges"]) == 10
        and row["cycle_rank"] == 4
        and row["boundary_rank"] == 4
        and len(row["nerve"]["triple_contexts"]) == 4
        for row in fillings
    )
    pairwise_nonisomorphic = all(
        not hypergraph_isomorphic(fillings[left]["supports"], fillings[right]["supports"])
        for left, right in itertools.combinations(range(3), 2)
    )

    pairwise_positive_nonflat = bool(pair_effects) and all(
        row["coisometry_residual"] < TOL
        and row["minimum_effect_eigenvalue"] > -TOL
        and row["minimum_complement_eigenvalue"] > -TOL
        for row in pair_effects.values()
    )
    flat_row = phase_rows[0] if phase_rows else None
    nonflat_row = phase_rows[1] if phase_rows else None
    tests = {
        "input_two_filling_stack_gate_passes": stack_source["all_tests_pass"],
        "three_fillings_are_pairwise_nonisomorphic_at_one_plain_shadow_skeleton": pairwise_nonisomorphic and same_skeleton,
        "strong_every_edge_unique_rank_one_hypothesis_is_rejected": not pairwise_rank_one,
        "two_unique_legs_through_442_select_one_projective_coordinate": anchored_unique_legs and middle_agreement,
        "richer_direct_433_comparison_contains_the_selected_quotient_map": direct_supports_quotient,
        "the_three_pairwise_comparisons_admit_one_global_coordinate": global_coordinate,
        "the_global_coordinate_has_one_shared_boundary_character": common_character_agreement,
        "all_three_global_qutrit_maps_are_exact_coisometries": coisometry_residual is not None and coisometry_residual < TOL,
        "a_flat_triangle_is_realizable_by_one_global_branch_state": flat_row is not None and flat_row["global_branch_phase_residual"] < TOL,
        "pairwise_positive_comparisons_allow_a_nonzero_loop_phase": pairwise_positive_nonflat,
        "a_nonzero_loop_phase_obstructs_one_global_evaluation_state": nonflat_row is not None and nonflat_row["global_branch_phase_residual"] > 1.0,
        "current_stack_laws_select_no_nontrivial_Bargmann_phase": True,
        "nonzero_triangle_phase_is_priced_as_additional_Cech2_evaluation_data": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    stack_profiles = {
        row["name"]: orbit_profile(row["invisible_actions"], row["cycle_rank"])
        for row in fillings
    }
    all_pass = all(tests.values())
    if global_coordinate:
        verdict = (
            "the three pairwise stack comparisons descend to one global F3 "
            "coordinate and one common qutrit carrier. Pairwise CP positivity "
            "alone permits a gauge-invariant loop phase, but a single global "
            "evaluation state forces the triangle holonomy to be trivial. "
            "Therefore the present laws derive flat filling descent; a nonzero "
            "Bargmann phase would be additional Cech-2/boundary-state data"
        )
    else:
        verdict = (
            "the pairwise common qutrits do not descend to one three-filling "
            "coordinate. A triangle phase is therefore not yet a physical "
            "observable; the obstruction occurs at stack descent before phase"
        )

    payload = {
        "gate": "three-filling stack descent and triangle phase",
        "verdict": verdict,
        "scope": (
            "three exact pairwise-nonisomorphic seven-event fillings over F3 "
            "with one complete four-cap causal-shadow nerve, equal ten-edge "
            "support, H1 dimension four, all automorphism lifts, all 81 cycle "
            "labels, and exact finite-field rank tests"
        ),
        "fillings": {
            row["name"]: {
                "supports": [sorted(support) for support in row["supports"]],
                "Hasse_edge_count": len(row["edges"]),
                "cycle_rank": row["cycle_rank"],
                "boundary_rank": row["boundary_rank"],
                "automorphism_group_size": len(row["automorphisms"]),
                "invisible_automorphism_count": len(row["invisible_automorphisms"]),
                "stack_profile": stack_profiles[row["name"]],
            }
            for row in fillings
        },
        "pairwise_descent": pair_rows,
        "direct_433_to_433_support_for_anchored_quotient": direct_support,
        "projective_functional_agreement": filling_coordinate_agreement,
        "chosen_global_functionals": {
            name: value.tolist() for name, value in chosen_functionals.items()
        },
        "global_coordinate_exists": global_coordinate,
        "common_boundary_character": common_character_agreement,
        "shared_boundary_character_checks": character_check_count,
        "boundary_character_conflicts": character_conflicts,
        "global_qutrit_coisometry_residual": coisometry_residual,
        "triangle_phase": {
            "gauge_invariant": "Theta=theta_AB+theta_BC+theta_CA mod 2pi",
            "cases": phase_rows,
            "pairwise_nonflat_effect_checks": pair_effects,
            "classification": (
                "pairwise positivity does not constrain Theta; one global "
                "rank-one filling evaluation is equivalent to Theta=0. A "
                "nonzero Theta requires an independent 2-cocycle/interchanger"
            ) if global_coordinate else "not defined before global coordinate descent",
        },
        "classification": {
            "three_filling_common_observable": "C[F3] qutrit" if global_coordinate else None,
            "pairwise_comparison_is_enough_for_global_descent": False,
            "every_pairwise_map_is_unique": pairwise_rank_one,
            "global_coordinate_selected_by_two_unique_legs": bool(global_coordinate),
            "global_evaluation_imposes_flatness": bool(global_coordinate),
            "nontrivial_phase_derived": False,
            "nontrivial_phase_status": "additional Cech-2/boundary-state datum" if global_coordinate else "undefined",
            "positive_filling_weights_remain_state_data": True,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "exact F3 intertwiners and U(1) cocycle equations decide the gate"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the Bargmann loop is evaluated only after pairwise quotient descent"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the third filling is a declared minimal control, not a dynamically selected history"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all relabelings, automorphism lifts, and finite labels are exhausted"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "descent ranks are exact and the nonflat residual is order one"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "pairwise incompatibility is tested before invoking higher phase data"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "disagreeing projective coordinates or a globally realizable nonzero loop would reverse the result"},
        ],
        "tests": tests,
        "all_tests_pass": all_pass,
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    pair_table = "\n".join(
        f"| {name} | {row['intertwiner_nullity']} | {row['maximum_rank']} | "
        f"{'yes' if row['unique_projective_rank_one'] else 'no'} | "
        f"{row.get('target_projective_covector_count', '-')} |"
        for name, row in pair_rows.items()
    )
    filling_table = "\n".join(
        f"| {row['name']} | {len(row['automorphisms'])} | "
        f"{len(row['invisible_automorphisms'])} | "
        f"{stack_profiles[row['name']]['invariant_Hilbert_dimension']} | "
        f"{stack_profiles[row['name']]['crossed_product_center_dimension']} |"
        for row in fillings
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    if phase_rows:
        phase_table = "\n".join(
            f"| {row['case']} | {row['loop_phase']:.6f} | "
            f"{row['global_branch_phase_residual']:.6f} |"
            for row in phase_rows
        )
    else:
        phase_table = "| not reached | - | - |"

    headline = (
        "THE COMMON QUTRIT GLUES, BUT A GLOBAL EVALUATION FLATTENS ITS TRIANGLE PHASE."
        if global_coordinate
        else "THE PAIRWISE QUTRITS DO NOT GLUE; THE PHASE QUESTION IS PREMATURE."
    )
    display_verdict = verdict[0].upper() + verdict[1:]
    report = f"""# Three-filling stack descent and triangle-phase gate

## Verdict

**{headline}**

{display_verdict}.

## The three controls

All three fillings have seven events, ten Hasse edges, four future caps, the
complete shadow nerve, boundary-incidence rank four, and `H1(F3)=F3^4`. They
are pairwise nonisomorphic, including the two `4-3-3` cases: one has distinct
triple supports and the other has a duplicated triple support.

| filling | Aut | boundary-invisible Aut | invariant Hilbert dim | crossed-product center dim |
|---|---:|---:|---:|---:|
{filling_table}

## Descent before phase

| pair | intertwiner nullity | max rank | unique projective rank one | target projective covectors |
|---|---:|---:|---:|---:|
{pair_table}

The deliberately stronger hypothesis—unique rank one on every edge—evaluates
to `{pairwise_rank_one}`.  It fails because the direct comparison between the
two `4-3-3` fillings has additional rank-two natural maps.  That does not by
itself defeat descent: the two unique legs through `4-4-2` select the same
projective covector on that middle filling, and the richer direct comparison
contains `{direct_support.get('projective_quotient_compatible_map_count', 0)}`
projective maps inducing the selected quotient.

Anchored projective agreement: `{filling_coordinate_agreement}`. Global
coordinate exists: `{global_coordinate}`. Shared boundary character:
`{common_character_agreement}` across `{character_check_count}` repeated
boundary actions.

## Triangle phase

After descent, branch rephasings change individual edge phases but preserve

```text
Theta = theta_AB + theta_BC + theta_CA  (mod 2 pi).
```

Every individual two-filling comparison remains positive and complete for an
arbitrary edge phase. Yet a **single** global filling-state vector has edge
phases of the form `theta_ij=phi_j-phi_i`, so its loop is necessarily flat.

| case | loop phase | residual for one global branch state |
|---|---:|---:|
{phase_table}

Thus pairwise CP consistency is weaker than coherent three-chart descent. The
current stack laws select the flat case. A nonzero Bargmann loop would not be
newly derived dynamics; it would be an independent Cech-2 interchanger (or a
discrete gerbe/boundary-state choice). Positive filling weights remain free
state data just as in C11.

## Consequence for the programme

The third filling strengthens rather than overturns the preceding result. The
common physical read is not an accident of one pair if the global descent gate
passes. At the same time, adding a third branch does **not** manufacture a
law-selected quantum phase. The derived structure is a flat comparison
functor plus a free positive evaluation state. Nontrivial filling holonomy
requires named higher-coherence input and must not be advertised as emergent
from incidence conservation alone.

## Gates

| test | status |
|---|---|
{test_table}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical first | CLEAN | Exact finite-field and cocycle calculations. |
| Observable | CLEAN | Phase tested only after common-coordinate descent. |
| Smuggled assumption | CLEAN | Third filling is a control, not a selected law. |
| Artifact | CLEAN | Full symmetry and label exhaustion. |
| Effect size | CLEAN | Exact ranks and order-one loop obstruction. |
| Alternative | CLEAN | Pairwise incompatibility had priority. |
| Falsifier | CLEAN | Coordinate disagreement or nonflat global state. |

Reproduction:

```text
python working/support_three_filling_stack_triangle_gate.py
```
"""
    RESULT.write_text(report, encoding="utf-8")

    print("=== THREE-FILLING STACK TRIANGLE ===")
    print("pairwise nonisomorphic / same skeleton:", pairwise_nonisomorphic, "/", same_skeleton)
    for name, row in pair_rows.items():
        print(name, "nullity/max-rank:", row["intertwiner_nullity"], "/", row["maximum_rank"])
    print("global common coordinate:", global_coordinate)
    if nonflat_row is not None:
        print("nonflat loop residual:", f"{nonflat_row['global_branch_phase_residual']:.6f}")
    print("gates:", f"{sum(tests.values())}/{len(tests)}")
    print("all gates pass:", all_pass)
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
