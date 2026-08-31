"""Overlap gluing for provenance-resolved oriented triple module contexts.

Objects are retained three-cap contexts inside n caps.  An edge joins contexts
sharing two caps.  The unique public-label transition fixes the shared pair
and swaps the two nonshared labels.  These edge maps do not form a strict
1-cocycle: triangle holonomy can permute labels outside the literal common
intersection.  This gate tests whether the forced holonomy is a coherent
higher interchanger on the hidden orientation/module archive.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

from support_frame_povm_projective_tower_gate import frame_parent
from support_oriented_doublet_module_action_gate import (
    GROUP,
    MOD,
    OMEGA,
    associator_exponent,
    doublet_block,
    module_exponent,
    module_phase_matrix,
    sector_action,
    shift_matrix,
)
from support_postprocessed_projective_descent_gate import (
    permutation_representation,
)
from support_two_cycle_shared_pair_descent_gate import max_abs


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_module_overlap_context_gluing_gate.json"
INSTRUMENT_JSON = HERE / "support_module_frame_instrument_null_deletion_gate.json"
TOL = 1.0e-9
SUPPORT_VECTORS = (
    np.asarray((1, 0), dtype=int),
    np.asarray((0, 1), dtype=int),
    np.asarray((2, 2), dtype=int),
)


def contexts(n):
    return tuple(itertools.combinations(range(n), 3))


def adjacent(first, second):
    return len(set(first) & set(second)) == 2


def transition_permutation(source, target):
    """Local-position permutation induced by swapping nonshared high labels."""
    source_only = next(iter(set(source) - set(target)))
    target_only = next(iter(set(target) - set(source)))
    output = []
    for label in source:
        mapped = (
            target_only if label == source_only
            else source_only if label == target_only
            else label
        )
        output.append(target.index(mapped))
    return tuple(output)


def permutation_parity(permutation):
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(3) for right in range(left + 1, 3)
    )
    return 1 if inversions % 2 == 0 else 2


def support_coordinate_action(permutation):
    matrix = np.column_stack((
        SUPPORT_VECTORS[permutation[0]],
        SUPPORT_VECTORS[permutation[1]],
    )) % MOD
    assert np.array_equal(
        matrix @ SUPPORT_VECTORS[2] % MOD,
        SUPPORT_VECTORS[permutation[2]],
    )
    determinant = int(round(np.linalg.det(matrix))) % MOD
    assert determinant == permutation_parity(permutation)
    return matrix, determinant


def transform_group(permutation, element):
    matrix, _ = support_coordinate_action(permutation)
    support = matrix @ np.asarray(element[1:], dtype=int) % MOD
    return (element[0], int(support[0]), int(support[1]))


def module_reflection_clock():
    reflection = np.zeros((MOD, MOD), dtype=complex)
    for label in range(MOD):
        reflection[(-label) % MOD, label] = 1.0
    clock = np.diag([OMEGA ** label for label in range(MOD)])
    return np.linalg.matrix_power(clock, 2) @ reflection


def chart_transition_operator(frame, permutation):
    _, determinant = support_coordinate_action(permutation)
    carrier = permutation_representation(
        frame["rays"], permutation
    ).astype(complex)
    if determinant == 1:
        orientation = np.eye(2, dtype=complex)
        module = np.eye(MOD, dtype=complex)
    else:
        orientation = np.asarray(((0.0, 1.0), (1.0, 0.0)), dtype=complex)
        module = module_reflection_clock()
    return np.kron(orientation, np.kron(module, carrier))


def chart_history_action(frame, element):
    rotation = permutation_representation(
        frame["rays"], (1, 2, 0)
    ).astype(complex)
    return doublet_block(
        sector_action(1, element, rotation),
        sector_action(2, element, rotation),
    )


def chart_module_associator(first, second):
    plus = np.kron(module_phase_matrix(1, first, second), np.eye(3))
    minus = np.kron(module_phase_matrix(2, first, second), np.eye(3))
    return doublet_block(plus, minus)


def chart_bulk_associator(first, second, third):
    plus = OMEGA ** associator_exponent(1, first, second, third)
    minus = OMEGA ** associator_exponent(2, first, second, third)
    return np.diag([plus] * 9 + [minus] * 9)


def public_effect(frame, public):
    return np.kron(np.eye(2 * MOD), frame["effects"][public])


def compose_permutations(after, before):
    return tuple(after[before[index]] for index in range(3))


def inverse_permutation(permutation):
    output = [0] * 3
    for source, target in enumerate(permutation):
        output[target] = source
    return tuple(output)


def universal_chart_audit(frame):
    permutations = tuple(itertools.permutations(range(3)))
    maximum_operator_representation = 0.0
    maximum_coordinate_representation = 0
    for before in permutations:
        before_operator = chart_transition_operator(frame, before)
        before_coordinate, _ = support_coordinate_action(before)
        for after in permutations:
            composed = compose_permutations(after, before)
            after_operator = chart_transition_operator(frame, after)
            composed_operator = chart_transition_operator(frame, composed)
            after_coordinate, _ = support_coordinate_action(after)
            composed_coordinate, _ = support_coordinate_action(composed)
            maximum_operator_representation = max(
                maximum_operator_representation,
                max_abs(after_operator @ before_operator - composed_operator),
            )
            maximum_coordinate_representation = max(
                maximum_coordinate_representation,
                int(np.max(np.abs(
                    (after_coordinate @ before_coordinate - composed_coordinate)
                    % MOD
                ))),
            )

    # Every local coherence cell has at most four pairwise adjacent triple
    # contexts.  n=7 already contains every possible union pattern; the
    # observed maxima 4,5,6 are also the elementary set-theoretic bounds.
    objects = contexts(7)
    maximum_union = {}
    clique_counts = {}
    for size in (2, 3, 4):
        cliques = [
            clique for clique in itertools.combinations(objects, size)
            if all(
                adjacent(left, right)
                for left, right in itertools.combinations(clique, 2)
            )
        ]
        clique_counts[str(size)] = len(cliques)
        maximum_union[str(size)] = max(
            len(set().union(*(set(context) for context in clique)))
            for clique in cliques
        )
    return {
        "S3_permutations": len(permutations),
        "multiplication_pairs": len(permutations) ** 2,
        "maximum_operator_representation_residual": maximum_operator_representation,
        "maximum_coordinate_representation_mod3_residual": maximum_coordinate_representation,
        "n7_clique_counts": clique_counts,
        "maximum_union_size_by_clique_size": maximum_union,
    }


def context_complex_audit(n, frame, object_subset=None):
    """Audit the full triple tower or any causally extracted subcomplex."""
    objects = (
        contexts(n)
        if object_subset is None
        else tuple(sorted(tuple(context) for context in object_subset))
    )
    edges = [
        (source, target)
        for source in objects for target in objects
        if source != target and adjacent(source, target)
    ]
    edge_data = {}
    maximum_unitarity = 0.0
    maximum_inverse = 0.0
    maximum_public_covariance = 0.0
    maximum_action_intertwining = 0.0
    maximum_module_associator_intertwining = 0.0
    maximum_bulk_associator_intertwining = 0.0
    identity18 = np.eye(18, dtype=complex)

    for source, target in edges:
        permutation = transition_permutation(source, target)
        inverse = transition_permutation(target, source)
        operator = chart_transition_operator(frame, permutation)
        inverse_operator = chart_transition_operator(frame, inverse)
        coordinate, determinant = support_coordinate_action(permutation)
        edge_data[(source, target)] = {
            "permutation": permutation,
            "determinant": determinant,
            "coordinate": coordinate,
            "operator": operator,
        }
        maximum_unitarity = max(
            maximum_unitarity,
            max_abs(operator.conj().T @ operator - identity18),
        )
        maximum_inverse = max(
            maximum_inverse,
            max_abs(inverse_operator @ operator - identity18),
        )
        for public in range(4):
            target_public = 0 if public == 0 else permutation[public - 1] + 1
            maximum_public_covariance = max(
                maximum_public_covariance,
                max_abs(
                    operator @ public_effect(frame, public) @ operator.conj().T
                    - public_effect(frame, target_public)
                ),
            )
        for element in GROUP:
            transformed = transform_group(permutation, element)
            maximum_action_intertwining = max(
                maximum_action_intertwining,
                max_abs(
                    operator @ chart_history_action(frame, element)
                    - chart_history_action(frame, transformed) @ operator
                ),
            )
        # Exact exponent audit for every module label and pair of history labels.
        for first in GROUP:
            transformed_first = transform_group(permutation, first)
            for second in GROUP:
                transformed_second = transform_group(permutation, second)
                for orientation in (1, 2):
                    target_orientation = determinant * orientation % MOD
                    for label in range(MOD):
                        target_label = determinant * label % MOD
                        source_exponent = module_exponent(
                            orientation, label, first, second
                        )
                        target_exponent = module_exponent(
                            target_orientation,
                            target_label,
                            transformed_first,
                            transformed_second,
                        )
                        if source_exponent != target_exponent:
                            maximum_module_associator_intertwining = max(
                                maximum_module_associator_intertwining,
                                abs(OMEGA ** source_exponent - OMEGA ** target_exponent),
                            )
        # Matrix representatives catch the clock/reflection placement.
        representatives = (
            ((1, 1, 0), (0, 0, 1)),
            ((2, 0, 1), (1, 2, 0)),
        )
        for first, second in representatives:
            transformed_first = transform_group(permutation, first)
            transformed_second = transform_group(permutation, second)
            maximum_module_associator_intertwining = max(
                maximum_module_associator_intertwining,
                max_abs(
                    operator @ chart_module_associator(first, second)
                    - chart_module_associator(
                        transformed_first, transformed_second
                    ) @ operator
                ),
            )
        triples = (
            ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
            ((2, 1, 0), (1, 0, 1), (0, 2, 1)),
        )
        for first, second, third in triples:
            transformed = tuple(
                transform_group(permutation, element)
                for element in (first, second, third)
            )
            maximum_bulk_associator_intertwining = max(
                maximum_bulk_associator_intertwining,
                max_abs(
                    operator @ chart_bulk_associator(first, second, third)
                    - chart_bulk_associator(*transformed) @ operator
                ),
            )

    triangles = []
    nontrivial_triangle_holonomies = 0
    maximum_common_effect_holonomy = 0.0
    maximum_triangle_operator_representation = 0.0
    for triple in itertools.combinations(objects, 3):
        first, second, third = triple
        if not all(adjacent(left, right) for left, right in itertools.combinations(triple, 2)):
            continue
        first_second = edge_data[(first, second)]
        second_third = edge_data[(second, third)]
        first_third = edge_data[(first, third)]
        holonomy_permutation = compose_permutations(
            inverse_permutation(first_third["permutation"]),
            compose_permutations(
                second_third["permutation"],
                first_second["permutation"],
            ),
        )
        holonomy_operator = (
            first_third["operator"].conj().T
            @ second_third["operator"]
            @ first_second["operator"]
        )
        expected = chart_transition_operator(frame, holonomy_permutation)
        maximum_triangle_operator_representation = max(
            maximum_triangle_operator_representation,
            max_abs(holonomy_operator - expected),
        )
        nontrivial = holonomy_permutation != (0, 1, 2)
        nontrivial_triangle_holonomies += int(nontrivial)
        common_labels = sorted(set(first) & set(second) & set(third))
        for high_label in common_labels:
            local = first.index(high_label) + 1
            maximum_common_effect_holonomy = max(
                maximum_common_effect_holonomy,
                max_abs(
                    holonomy_operator
                    @ public_effect(frame, local)
                    @ holonomy_operator.conj().T
                    - public_effect(frame, local)
                ),
            )
        maximum_common_effect_holonomy = max(
            maximum_common_effect_holonomy,
            max_abs(
                holonomy_operator
                @ public_effect(frame, 0)
                @ holonomy_operator.conj().T
                - public_effect(frame, 0)
            ),
        )
        triangles.append({
            "contexts": triple,
            "common_labels": common_labels,
            "holonomy_permutation": holonomy_permutation,
            "holonomy_is_nontrivial": nontrivial,
        })

    quadruples = []
    maximum_tetrahedron_coherence = 0.0
    for quadruple in itertools.combinations(objects, 4):
        if not all(adjacent(left, right) for left, right in itertools.combinations(quadruple, 2)):
            continue
        a, b, c, d = quadruple

        def transition(target, source):
            return edge_data[(source, target)]["operator"]

        def correction(first, second, third):
            # K_(third,second,first)=J_(third,first)^-1 J_(third,second)J_(second,first)
            return (
                transition(third, first).conj().T
                @ transition(third, second)
                @ transition(second, first)
            )

        left = correction(a, c, d) @ correction(a, b, c)
        right = (
            correction(a, b, d)
            @ transition(b, a).conj().T
            @ correction(b, c, d)
            @ transition(b, a)
        )
        maximum_tetrahedron_coherence = max(
            maximum_tetrahedron_coherence, max_abs(left - right)
        )
        quadruples.append(quadruple)

    return {
        "n": n,
        "context_count": len(objects),
        "directed_edge_count": len(edges),
        "triangle_count": len(triangles),
        "four_clique_count": len(quadruples),
        "nontrivial_triangle_holonomies": nontrivial_triangle_holonomies,
        "maximum_residuals": {
            "transition_unitarity": maximum_unitarity,
            "transition_inverse": maximum_inverse,
            "public_effect_covariance": maximum_public_covariance,
            "history_action_intertwining": maximum_action_intertwining,
            "module_associator_intertwining": maximum_module_associator_intertwining,
            "bulk_associator_intertwining": maximum_bulk_associator_intertwining,
            "triangle_operator_representation": maximum_triangle_operator_representation,
            "common_public_effect_holonomy": maximum_common_effect_holonomy,
            "tetrahedron_coherence": maximum_tetrahedron_coherence,
        },
        "triangles": triangles,
        "four_cliques": quadruples,
    }


def main():
    instrument_source = json.loads(INSTRUMENT_JSON.read_text(encoding="utf-8"))
    frame = frame_parent(3, 0.9)
    universal = universal_chart_audit(frame)
    rows = [context_complex_audit(n, frame) for n in (4, 5, 6)]
    maximum_residuals = {
        key: max(row["maximum_residuals"][key] for row in rows)
        for key in rows[0]["maximum_residuals"]
    }
    total_triangles = sum(row["triangle_count"] for row in rows)
    total_four_cliques = sum(row["four_clique_count"] for row in rows)
    total_nontrivial = sum(row["nontrivial_triangle_holonomies"] for row in rows)
    gates = {
        "input_null_complete_module_instrument_passes": instrument_source["all_gates_pass"],
        "forced_shared_pair_transitions_are_unitary_invertible_and_publicly_covariant": (
            maximum_residuals["transition_unitarity"] < TOL
            and maximum_residuals["transition_inverse"] < TOL
            and maximum_residuals["public_effect_covariance"] < TOL
        ),
        "chart_transitions_intertwine_history_action": maximum_residuals["history_action_intertwining"] < TOL,
        "chart_transitions_intertwine_module_and_bulk_associators": (
            maximum_residuals["module_associator_intertwining"] < TOL
            and maximum_residuals["bulk_associator_intertwining"] < TOL
        ),
        "strict_context_one_cocycle_is_correctly_rejected": total_nontrivial > 0,
        "triangle_holonomy_is_the_forced_chart_representation": maximum_residuals["triangle_operator_representation"] < TOL,
        "triangle_holonomy_is_invisible_on_literal_common_public_overlap": maximum_residuals["common_public_effect_holonomy"] < TOL,
        "higher_context_interchangers_obey_tetrahedron_coherence": (
            total_four_cliques > 0
            and maximum_residuals["tetrahedron_coherence"] < TOL
        ),
        "complete_context_complexes_through_six_caps_are_included": (
            [row["context_count"] for row in rows] == [4, 10, 20]
            and total_triangles > 0
            and total_four_cliques > 0
        ),
        "universal_chart_representation_and_local_pattern_bound_extend_descent_to_all_n": (
            universal["maximum_operator_representation_residual"] < TOL
            and universal["maximum_coordinate_representation_mod3_residual"] == 0
            and universal["maximum_union_size_by_clique_size"]
            == {"2": 4, "3": 5, "4": 6}
        ),
    }
    gates = {name: bool(value) for name, value in gates.items()}
    payload = {
        "gate": "overlapping oriented-triple module context gluing",
        "verdict": (
            "forced shared-pair chart maps do not form a strict context "
            "1-cocycle, but their holonomy acts only on hidden/complement "
            "archive data, is covariant with the module and type-III "
            "associators, and obeys the tetrahedral higher-coherence law"
        ),
        "scope": (
            "all oriented three-subsets and shared-pair context complexes on "
            "the symmetric cap tower: n=4,5,6 exhaust every edge, triangle, "
            "and tetrahedron union type, while the exact S3 representation "
            "extends the local higher descent to every n; arbitrary causet "
            "fillings and a selector of context state remain open"
        ),
        "construction": {
            "edge_map": "unique high-label transposition fixing the shared pair",
            "history_chart_map": "the induced GL(2,F3) action on partial-support coordinates",
            "orientation_reversal_lift": "orientation-sector swap times Z^2 reflection on the module orbit times cap-chart reflection",
            "triangle_interchanger": "forced edge-map holonomy on the hidden/complement archive",
            "coherence": "nonabelian Cech tetrahedron identity for the triangle interchangers",
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "edge maps are forced by literal shared labels and all coherence checks are finite group identities"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "strict cocycle, common public overlap, hidden holonomy, action/associator covariance, and tetrahedron coherence are separate"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the GL(2,F3) chart transformation and doublet reflection lift are named bridge structure"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "all triple contexts, shared-pair edges, triangles, and four-cliques through six caps are exhausted"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "the strict failure is discrete nonidentity holonomy and the higher pass is a norm identity"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "strict one-cocycle gluing is explicitly tested and rejected rather than renamed"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "visible common-overlap holonomy or one failed tetrahedron identity rejects higher descent"},
        ],
        "context_rows": rows,
        "universal_chart_audit": universal,
        "totals": {
            "triangles": total_triangles,
            "four_cliques": total_four_cliques,
            "nontrivial_triangle_holonomies": total_nontrivial,
        },
        "maximum_residuals": maximum_residuals,
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("=== MODULE OVERLAP CONTEXT GLUING ===")
    print(
        "contexts/triangles/four-cliques: "
        f"{sum(row['context_count'] for row in rows)} / "
        f"{total_triangles} / {total_four_cliques}"
    )
    print(
        "nontrivial triangle holonomies: "
        f"{total_nontrivial}/{total_triangles}"
    )
    print(
        "maximum transition/action/associator residual: "
        f"{maximum_residuals['public_effect_covariance']:.3e} / "
        f"{maximum_residuals['history_action_intertwining']:.3e} / "
        f"{max(maximum_residuals['module_associator_intertwining'], maximum_residuals['bulk_associator_intertwining']):.3e}"
    )
    print(
        "common-overlap/tetrahedron residual: "
        f"{maximum_residuals['common_public_effect_holonomy']:.3e} / "
        f"{maximum_residuals['tetrahedron_coherence']:.3e}"
    )
    print(
        "universal S3 representation / union bounds: "
        f"{universal['maximum_operator_representation_residual']:.3e} / "
        f"{universal['maximum_union_size_by_clique_size']}"
    )
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
