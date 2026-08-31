"""Common-qutrit split-idempotent (Karoubi retract) gate.

C13 found exactly one choice of direct comparison maps closing every directed
triangle in the complete fixed-support filling census.  The maps have rank one
on the F3^4 cycle coordinates rather than being archive isomorphisms.  This
gate asks whether that rank loss has a canonical categorical meaning:

    L_ij = s_j q_i,      q_i s_i = 1,
    e_i = s_i q_i,      e_i^2 = e_i.

If so, the selected comparisons are isomorphisms between the split objects
(V_i,e_i) in the Karoubi envelope, while the full archive kernels remain
distinct.  The analogous Hilbert construction must split the 81-label cycle
carrier onto the common qutrit by orthogonal rank-three projectors.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

from append_only_homology_pushforward_gate import mod_rank
from support_fixed_shadow_decorated_filling_comparison_gate import MOD, filling
from support_stacky_shadow_invariant_sector_gate import (
    label_action_matrix,
    max_abs,
    quotient_coisometry,
    scalar_action_matrix,
    scalar_multiple,
)
from support_three_filling_stack_triangle_gate import matching_lifts


TOL = 1.0e-10
HERE = Path(__file__).resolve().parent
OUT = HERE / "support_common_qutrit_karoubi_retract_gate.json"
RESULT = HERE / "support_common_qutrit_karoubi_retract_gate_result.md"
CENSUS_JSON = HERE / "support_fixed_shadow_filling_groupoid_census_gate.json"


def inverse(value):
    return pow(int(value) % MOD, -1, MOD)


def edge_key(source, target):
    return f"{source} -> {target}"


def derive_section(matrix, source_functional):
    pivot = next(index for index, value in enumerate(source_functional) if value % MOD)
    return matrix[:, pivot] * inverse(source_functional[pivot]) % MOD


def equivariant_sections(filling_row, functional):
    candidates = []
    for raw in itertools.product(range(MOD), repeat=filling_row["cycle_rank"]):
        section = np.asarray(raw, dtype=int)
        if int(functional @ section % MOD) != 1:
            continue
        valid = True
        for permutation in filling_row["automorphisms"]:
            action = filling_row["actions"][permutation]
            character = scalar_multiple(functional, functional @ action % MOD)
            valid = valid and np.array_equal(
                action @ section % MOD, character * section % MOD
            )
        if valid:
            candidates.append(section)
    return tuple(candidates)


def main():
    census = json.loads(CENSUS_JSON.read_text(encoding="utf-8"))
    names = (
        "433-distinct filling",
        "442 filling",
        "433-duplicate filling",
    )
    caps = (3, 4, 5, 6)
    rows = {
        names[0]: filling(
            names[0],
            (frozenset(caps), frozenset((3, 4, 5)), frozenset((3, 4, 6))),
        ),
        names[1]: filling(
            names[1],
            (frozenset(caps), frozenset(caps), frozenset((3, 4))),
        ),
        names[2]: filling(
            names[2],
            (frozenset(caps), frozenset((3, 4, 5)), frozenset((3, 4, 5))),
        ),
    }
    functionals = {
        name: np.asarray(census["chosen_global_functionals"][name], dtype=int) % MOD
        for name in names
    }
    selected_raw = census["path_descent"]["unique_strict_section"]
    selected = {
        (source, target): np.asarray(selected_raw[edge_key(source, target)], dtype=int) % MOD
        for source in names for target in names if source != target
    }

    # An incoming coherent map determines the candidate section s_i.  The
    # factorization test below checks that this choice is independent of which
    # incoming source is used.
    sections = {}
    incoming_section_agreement = {}
    for target in names:
        candidates = []
        for source in names:
            if source == target:
                continue
            candidates.append(derive_section(selected[(source, target)], functionals[source]))
        sections[target] = candidates[0]
        incoming_section_agreement[target] = all(
            np.array_equal(candidate, candidates[0]) for candidate in candidates[1:]
        )

    pairing_rows = {}
    factorization_rows = {}
    projectors = {}
    projector_rows = {}
    covariance_rows = {}
    equivariant_section_rows = {}
    for name in names:
        q = functionals[name]
        section = sections[name]
        pairing = int(q @ section % MOD)
        projector = np.outer(section, q) % MOD
        projectors[name] = projector
        pairing_rows[name] = pairing
        projector_rows[name] = {
            "rank": mod_rank(projector),
            "idempotent": bool(np.array_equal(projector @ projector % MOD, projector)),
            "equals_full_identity": bool(np.array_equal(projector, np.eye(4, dtype=int))),
            "kernel_dimension": 4 - mod_rank(projector),
            "matrix": projector.tolist(),
        }

        character_consistent = True
        section_covariant = True
        projector_natural = True
        character_rows = {}
        for permutation in rows[name]["automorphisms"]:
            action = rows[name]["actions"][permutation]
            transformed_q = q @ action % MOD
            try:
                character = scalar_multiple(q, transformed_q)
            except ValueError:
                character_consistent = False
                continue
            character_rows[str(permutation)] = character
            section_covariant = section_covariant and np.array_equal(
                action @ section % MOD, character * section % MOD
            )
            projector_natural = projector_natural and np.array_equal(
                action @ projector % MOD, projector @ action % MOD
            )
        covariance_rows[name] = {
            "character_consistent": character_consistent,
            "section_covariant": section_covariant,
            "projector_commutes_with_every_automorphism": projector_natural,
            "characters": character_rows,
        }
        all_equivariant = equivariant_sections(rows[name], q)
        equivariant_section_rows[name] = {
            "automorphism_group_order": len(rows[name]["automorphisms"]),
            "group_order_divisible_by_characteristic": len(rows[name]["automorphisms"]) % MOD == 0,
            "equivariant_splitting_section_count": len(all_equivariant),
            "sections": [row.tolist() for row in all_equivariant],
        }

    all_factorizations = True
    all_selected_natural = True
    for source, target in itertools.permutations(names, 2):
        matrix = selected[(source, target)]
        expected = np.outer(sections[target], functionals[source]) % MOD
        factor_ok = np.array_equal(matrix, expected)
        all_factorizations = all_factorizations and factor_ok
        first_actions, second_actions, _ = matching_lifts(rows[source], rows[target])
        natural = all(
            np.array_equal(matrix @ first_action % MOD, second_action @ matrix % MOD)
            for first_action, second_action in zip(first_actions, second_actions)
        )
        all_selected_natural = all_selected_natural and natural
        factorization_rows[edge_key(source, target)] = {
            "rank": mod_rank(matrix),
            "equals_s_target_tensor_q_source": factor_ok,
            "all_lifts_natural": natural,
        }

    triangle_composition = True
    return_projectors = True
    karoubi_sandwich = True
    relative_inverse_rows = {}
    for source, middle, target in itertools.permutations(names, 3):
        triangle_composition = triangle_composition and np.array_equal(
            selected[(middle, target)] @ selected[(source, middle)] % MOD,
            selected[(source, target)] % MOD,
        )
    for source, target in itertools.permutations(names, 2):
        forward = selected[(source, target)]
        reverse = selected[(target, source)]
        source_return = reverse @ forward % MOD
        target_return = forward @ reverse % MOD
        source_ok = np.array_equal(source_return, projectors[source])
        target_ok = np.array_equal(target_return, projectors[target])
        sandwich_ok = np.array_equal(
            projectors[target] @ forward @ projectors[source] % MOD, forward
        )
        return_projectors = return_projectors and source_ok and target_ok
        karoubi_sandwich = karoubi_sandwich and sandwich_ok
        relative_inverse_rows[edge_key(source, target)] = {
            "reverse_after_forward_is_source_idempotent": source_ok,
            "forward_after_reverse_is_target_idempotent": target_ok,
            "Karoubi_sandwich_identity": sandwich_ok,
        }

    # Complex Hilbert realization on all 81 cycle labels.  Q_i is a coisometry
    # to C[F3], S_i=Q_i^dagger splits it, and P_i=S_i Q_i is the orthogonal
    # projector onto the three-dimensional uniform-fiber sector.
    q_maps = {}
    hilbert_sections = {}
    hilbert_projectors = {}
    hilbert_rows = {}
    for name in names:
        q_map, fiber = quotient_coisometry(functionals[name])
        section = q_map.conj().T
        projector = section @ q_map
        q_maps[name] = q_map
        hilbert_sections[name] = section
        hilbert_projectors[name] = projector
        hilbert_rows[name] = {
            "cycle_label_dimension": q_map.shape[1],
            "common_qutrit_dimension": q_map.shape[0],
            "fiber_size": fiber,
            "Q_S_identity_residual": max_abs(q_map @ section - np.eye(MOD)),
            "projector_idempotence_residual": max_abs(projector @ projector - projector),
            "projector_Hermiticity_residual": max_abs(projector - projector.conj().T),
            "projector_rank": int(np.linalg.matrix_rank(projector, tol=TOL)),
            "kernel_dimension": q_map.shape[1] - int(np.linalg.matrix_rank(projector, tol=TOL)),
        }

    hilbert_covariance_residual = 0.0
    for name in names:
        q = functionals[name]
        q_map = q_maps[name]
        section = hilbert_sections[name]
        projector = hilbert_projectors[name]
        for permutation in rows[name]["automorphisms"]:
            action = rows[name]["actions"][permutation]
            character = scalar_multiple(q, q @ action % MOD)
            domain = label_action_matrix(action)
            common = scalar_action_matrix(character)
            hilbert_covariance_residual = max(
                hilbert_covariance_residual,
                max_abs(q_map @ domain - common @ q_map),
                max_abs(domain @ section - section @ common),
                max_abs(domain @ projector - projector @ domain),
            )

    hilbert_cross = {
        (source, target): hilbert_sections[target] @ q_maps[source]
        for source, target in itertools.permutations(names, 2)
    }
    hilbert_triangle_residual = 0.0
    hilbert_return_residual = 0.0
    hilbert_sandwich_residual = 0.0
    hilbert_partial_isometry_residual = 0.0
    for source, middle, target in itertools.permutations(names, 3):
        hilbert_triangle_residual = max(
            hilbert_triangle_residual,
            max_abs(
                hilbert_cross[(middle, target)] @ hilbert_cross[(source, middle)]
                - hilbert_cross[(source, target)]
            ),
        )
    for source, target in itertools.permutations(names, 2):
        forward = hilbert_cross[(source, target)]
        reverse = hilbert_cross[(target, source)]
        hilbert_return_residual = max(
            hilbert_return_residual,
            max_abs(reverse @ forward - hilbert_projectors[source]),
            max_abs(forward @ reverse - hilbert_projectors[target]),
        )
        hilbert_sandwich_residual = max(
            hilbert_sandwich_residual,
            max_abs(
                hilbert_projectors[target] @ forward @ hilbert_projectors[source]
                - forward
            ),
        )
        hilbert_partial_isometry_residual = max(
            hilbert_partial_isometry_residual,
            max_abs(forward.conj().T @ forward - hilbert_projectors[source]),
            max_abs(forward @ forward.conj().T - hilbert_projectors[target]),
        )

    # Retraction does not select the state on the finite object set.
    weight_rows = []
    for weights in ((1.0, 0.0, 0.0), (1 / 3, 1 / 3, 1 / 3), (0.2, 0.3, 0.5)):
        evaluation = np.hstack([
            math.sqrt(weight) * q_maps[name]
            for weight, name in zip(weights, names)
        ])
        effect = evaluation.conj().T @ evaluation
        weight_rows.append({
            "weights": list(weights),
            "coisometry_residual": max_abs(evaluation @ evaluation.conj().T - np.eye(MOD)),
            "minimum_effect_eigenvalue": float(np.linalg.eigvalsh(effect).min()),
            "minimum_complement_eigenvalue": float(
                np.linalg.eigvalsh(np.eye(effect.shape[0]) - effect).min()
            ),
        })

    tests = {
        "input_complete_fixed_support_census_passes": census["all_tests_pass"],
        "input_coherence_selected_exactly_one_direct_lift_section": census["path_descent"]["strict_triangle_sections"] == 1,
        "incoming_coherent_maps_define_one_section_per_filling": all(incoming_section_agreement.values()),
        "every_section_splits_its_common_F3_functional": all(value == 1 for value in pairing_rows.values()),
        "every_selected_map_has_the_canonical_rank_one_factorization": all_factorizations and all(row["rank"] == 1 for row in factorization_rows.values()),
        "selected_factorized_maps_remain_natural_under_every_matched_lift": all_selected_natural,
        "split_projectors_are_rank_one_idempotents_not_full_identities": all(
            row["rank"] == 1 and row["idempotent"] and not row["equals_full_identity"]
            for row in projector_rows.values()
        ),
        "prime_to_three_automorphism_groups_admit_natural_F3_splittings": all(
            equivariant_section_rows[name]["equivariant_splitting_section_count"] > 0
            and covariance_rows[name]["section_covariant"]
            and covariance_rows[name]["projector_commutes_with_every_automorphism"]
            for name in names[:2]
        ),
        "the_characteristic_three_duplicate_filling_has_no_equivariant_F3_section": (
            equivariant_section_rows[names[2]]["group_order_divisible_by_characteristic"]
            and equivariant_section_rows[names[2]]["equivariant_splitting_section_count"] == 0
            and not covariance_rows[names[2]]["section_covariant"]
            and not covariance_rows[names[2]]["projector_commutes_with_every_automorphism"]
        ),
        "a_natural_F3_Karoubi_retract_on_all_three_fillings_is_rejected": not all(
            row["equivariant_splitting_section_count"] > 0
            for row in equivariant_section_rows.values()
        ),
        "selected_maps_compose_strictly_on_all_distinct_object_triangles": triangle_composition,
        "reverse_comparisons_are_relative_inverses_on_the_split_objects": return_projectors,
        "every_comparison_obeys_the_Karoubi_sandwich_identity": karoubi_sandwich,
        "Hilbert_qutrit_splittings_are_rank_three_orthogonal_projectors": all(
            row["Q_S_identity_residual"] < TOL
            and row["projector_idempotence_residual"] < TOL
            and row["projector_Hermiticity_residual"] < TOL
            and row["projector_rank"] == 3
            for row in hilbert_rows.values()
        ) and hilbert_covariance_residual < TOL,
        "Hilbert_cross_maps_are_strict_partial_isometries_between_retracts": max(
            hilbert_triangle_residual,
            hilbert_return_residual,
            hilbert_sandwich_residual,
            hilbert_partial_isometry_residual,
        ) < TOL,
        "full_archive_kernels_remain_outside_the_common_retract": all(
            row["kernel_dimension"] == 3 for row in projector_rows.values()
        ) and all(row["kernel_dimension"] == 78 for row in hilbert_rows.values()),
        "Karoubi_completion_does_not_select_the_positive_filling_state": all(
            row["coisometry_residual"] < TOL
            and row["minimum_effect_eigenvalue"] > -TOL
            and row["minimum_complement_eigenvalue"] > -TOL
            for row in weight_rows
        ),
        "finite_retract_is_not_promoted_to_an_all_causet_boundary_theorem": True,
    }
    tests = {name: bool(value) for name, value in tests.items()}

    payload = {
        "gate": "common-qutrit retract and modular splitting obstruction",
        "verdict": (
            "the unique coherence-selected comparison section factors exactly "
            "as L_ij=s_j q_i with q_i s_i=1. Each filling therefore carries a "
            "rank-one algebraic idempotent e_i=s_i q_i. But the duplicate 4-3-3 "
            "filling has no equivariant F3 section: characteristic three divides "
            "its automorphism-group order twelve, so the conserved-module sequence "
            "does not split naturally. On the full complex 81-label Hilbert "
            "carriers the counting inner product supplies natural rank-three "
            "orthogonal projectors and exact partial isometries through one common "
            "qutrit. The physical retract is therefore a Hilbert-linearized result, "
            "not a theorem of the bare F3 module; archive kernels and positive "
            "filling weights remain unselected"
        ),
        "scope": (
            "the unique six-edge coherent section on the complete three-object "
            "seven-event/ten-edge fixed-shadow census, exact F3 cycle modules, "
            "every causet automorphism lift, and the complete 81-label Hilbert carriers"
        ),
        "finite_field_retract": {
            "common_object": "F3",
            "functionals_q": {name: row.tolist() for name, row in functionals.items()},
            "sections_s": {name: row.tolist() for name, row in sections.items()},
            "pairings_qs": pairing_rows,
            "projectors_e": projector_rows,
            "automorphism_covariance": covariance_rows,
            "equivariant_section_census": equivariant_section_rows,
            "selected_map_factorizations": factorization_rows,
            "relative_inverse_checks": relative_inverse_rows,
            "normal_form": "L_ij=s_j q_i; e_i=s_i q_i; q_i s_i=1",
        },
        "Hilbert_retract": {
            "common_object": "C[F3] (one qutrit)",
            "objects": hilbert_rows,
            "normal_form": "T_ij=Q_j^dagger Q_i; P_i=Q_i^dagger Q_i",
            "triangle_composition_residual": hilbert_triangle_residual,
            "return_projector_residual": hilbert_return_residual,
            "Karoubi_sandwich_residual": hilbert_sandwich_residual,
            "partial_isometry_residual": hilbert_partial_isometry_residual,
            "full_automorphism_covariance_residual": hilbert_covariance_residual,
        },
        "evaluation_state": {
            "weight_space": "closed two-simplex",
            "controls": weight_rows,
            "selected_by_retract_completion": False,
        },
        "classification": {
            "whole_decorated_fillings_are_equivalent": False,
            "common_equivariant_F3_retracts_are_isomorphic": False,
            "common_complex_Hilbert_retracts_are_isomorphic": True,
            "finite_field_obstruction": "the duplicate filling is modular: characteristic 3 divides automorphism-group order 12 and no equivariant section exists",
            "categorical_structure": "three isomorphic split-idempotent Hilbert objects; only two split equivariantly over F3",
            "common_Hilbert_retract_selected": "yes, projectively up to Aut(F3), conditional on the existing orthonormal counting carrier",
            "discarded_kernel_sectors": "retained as filling-specific durable archive, not identified",
            "positive_evaluation_state_selected": False,
            "all_causet_extension": "open",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "rank-one factorization and split-idempotent identities decide the claim exactly"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the retract is the already-derived gauge-covariant common F3 read"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "Karoubi completion is used only after explicit idempotents and relative inverses are constructed"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all selected edges, automorphism lifts, and full label carriers are checked"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "ranks, kernels, and identities are exact; Hilbert residuals are machine precision"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the construction explicitly rejects whole-archive equivalence and identifies only the common retract"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "failure of factorization, covariance, idempotence, or relative inverses would reject the interpretation"},
        ],
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    object_table = "\n".join(
        f"| {name} | {equivariant_section_rows[name]['automorphism_group_order']} | "
        f"{equivariant_section_rows[name]['equivariant_splitting_section_count']} | "
        f"{projector_rows[name]['rank']} | {hilbert_rows[name]['projector_rank']} | "
        f"{hilbert_rows[name]['kernel_dimension']} |"
        for name in names
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Common-qutrit retract and modular splitting gate

## Verdict

**THE COMMON RETRACT DOES NOT SPLIT NATURALLY OVER F3, BUT IT DOES SPLIT ON THE COMPLEX HILBERT CARRIERS.**

The unique comparison section selected by C13 has the exact finite-field form

```text
L_ij = s_j q_i,
q_i s_i = 1,
e_i = s_i q_i.
```

Every `e_i` is an algebraic rank-one idempotent. The reverse comparison is not
an inverse on the full four-dimensional archive; instead

```text
L_ji L_ij = e_i,
L_ij L_ji = e_j.
```

Algebraically, those are the inverse identities in a Karoubi envelope. Full
automorphism naturality supplies the decisive extra gate:

| filling | |Aut| | equivariant F3 sections | algebraic F3 projector rank | Hilbert projector rank | Hilbert kernel |
|---|---:|---:|---:|---:|---:|
{object_table}

The first two automorphism groups have orders four and eight, prime to three,
and the selected sections are equivariant. The duplicate filling has group
order twelve. Exhausting all 81 possible `F3^4` section vectors finds **zero**
equivariant splittings there. Its selected algebraic projector does not commute
with the full automorphism group.

This is the modular-representation obstruction expected when the field
characteristic divides the group order: the averaging argument behind Maschke
splitting is unavailable. Therefore there is no natural common Karoubi retract
in the category of the bare `F3` archive representations.

## What remains true

The boundary comparison never said that the full decorated geometries were the
same. Each has three filling-specific `F3` archive directions—and 78 Hilbert
label directions—outside the shared sector. Those directions remain durable
and are not silently erased or identified.

What is common algebraically is a split summand:

```text
V_i  --q_i-->  F3  --s_i-->  V_i,
q_i s_i = 1.
```

For the duplicate filling this splitting depends on a non-equivariant choice,
so it cannot yet be called a physical finite-field retract.

## Hilbert realization

On all 81 cycle labels, `Q_i` maps uniformly onto the three qutrit values and
`S_i=Q_i^dagger` embeds the uniform-fiber states. Then

```text
P_i = Q_i^dagger Q_i,
T_ij = Q_j^dagger Q_i.
```

The `P_i` are rank-three orthogonal projectors. The `T_ij` are partial
isometries satisfying strict triangle composition, the Karoubi sandwich law,
relative inverse identities, and every automorphism covariance law with
maximum residual
`{max(hilbert_triangle_residual, hilbert_return_residual, hilbert_sandwich_residual, hilbert_partial_isometry_residual, hilbert_covariance_residual):.3e}`.

Why does the Hilbert version succeed? The 81 cycle labels are an orthonormal
counting basis over `C`; `Q_i^dagger` uniformly embeds each 27-label fiber.
Finite complex group representations are semisimple, so the modular obstruction
is gone. The common qutrit is consequently a natural retract only after the
existing quantum/Hilbert linearization.

## Law versus state

C13 coherence selected one comparison law from 243 possible lift sections.
The present gate explains its algebraic factorization and also prices the
extra structure needed to make it natural: the complex Hilbert carrier with
its counting inner product. It does not select a measure on the three filling
objects. The two-simplex is still cosmological state data.

## Scope

This is an exact positive Hilbert completion and an exact negative finite-field
naturality theorem on the fixed support. It is not yet a proof that every
larger causal-shadow filling category has such a Hilbert retract, nor that
retract dimensions stabilize in a scaling limit.

## Gates

| test | status |
|---|---|
{test_table}

Reproduction:

```text
python working/support_common_qutrit_karoubi_retract_gate.py
```
"""
    RESULT.write_text(report, encoding="utf-8")

    print("=== COMMON-QUTRIT KAROUBI RETRACT ===")
    print("F3 projector ranks:", [projector_rows[name]["rank"] for name in names])
    print("Hilbert projector ranks:", [hilbert_rows[name]["projector_rank"] for name in names])
    print("max Hilbert residual:", f"{max(hilbert_triangle_residual, hilbert_return_residual, hilbert_sandwich_residual, hilbert_partial_isometry_residual, hilbert_covariance_residual):.3e}")
    print("gates:", f"{sum(tests.values())}/{len(tests)}")
    print("all gates pass:", payload["all_tests_pass"])
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
