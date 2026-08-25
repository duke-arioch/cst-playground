"""Relative-time and peripheral-framing gate for a timelike causal core.

The causal crown annulus is treated as the lateral boundary S1 x I of a
timelike core tube.  Its past and future boundary circles determine a canonical
relative H1 class via the connecting homomorphism, without choosing a rank
function or linear extension.  After barycentric subdivision, the two circles
are glued by every crown frame map and the relative class is tested for descent
to absolute cohomology of the closed surface.

The gate asks whether causal order selects a meridian/longitude split and, if
so, how much framing and mutual-linking freedom remains.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np

import annular_cylinder_composition_gate as composition
import crown3_annular_twist_gate as crown


HERE = Path(__file__).resolve().parent
MOD = 3


def rref_mod(matrix):
    """Vectorized row reduction over F3."""
    out = np.asarray(matrix, dtype=np.int16).copy() % MOD
    rows, cols = out.shape
    pivots = []
    pivot_row = 0
    for col in range(cols):
        candidates = np.flatnonzero(out[pivot_row:, col])
        if not len(candidates):
            continue
        selected = pivot_row + int(candidates[0])
        if selected != pivot_row:
            out[[pivot_row, selected]] = out[[selected, pivot_row]]
        if out[pivot_row, col] == 2:
            out[pivot_row] = (2 * out[pivot_row]) % MOD
        row_value = out[pivot_row].copy()
        factors = out[:, col].copy()
        factors[pivot_row] = 0
        out = (out - factors[:, None] * row_value[None, :]) % MOD
        pivots.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break
    return out.astype(int), pivots


def rank_mod(matrix):
    return len(rref_mod(matrix)[1])


def nullspace_mod(matrix):
    reduced, pivots = rref_mod(matrix)
    columns = matrix.shape[1]
    free = [col for col in range(columns) if col not in pivots]
    basis = []
    for free_col in free:
        vector = np.zeros(columns, dtype=int)
        vector[free_col] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row, free_col] % MOD
        basis.append(vector)
    return basis


def column_basis(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    if matrix.shape[1] == 0:
        return []
    _, pivots = rref_mod(matrix)
    return [matrix[:, col] for col in pivots]


def quotient_complement(kernel_basis, image_basis):
    image_count = len(image_basis)
    columns = list(image_basis) + list(kernel_basis)
    combined = np.column_stack(columns)
    _, pivots = rref_mod(combined)
    return [
        kernel_basis[pivot - image_count]
        for pivot in pivots
        if pivot >= image_count
    ]


def boundary_matrix(higher, lower):
    lower_index = {simplex: i for i, simplex in enumerate(lower)}
    matrix = np.zeros((len(lower), len(higher)), dtype=int)
    for column, simplex in enumerate(higher):
        for removed in range(len(simplex)):
            face = simplex[:removed] + simplex[removed + 1 :]
            matrix[lower_index[face], column] = (-1) ** removed % MOD
    return matrix % MOD


def chain_data(simplices):
    vertices = tuple(simplices[0])
    edges = tuple(simplices[1])
    triangles = tuple(simplices.get(2, ()))
    b1 = boundary_matrix(edges, vertices)
    b2 = (
        boundary_matrix(triangles, edges)
        if triangles
        else np.zeros((len(edges), 0), dtype=int)
    )
    return vertices, edges, triangles, b1, b2


def solve_mod(matrix, target):
    matrix = np.asarray(matrix, dtype=int) % MOD
    target = np.asarray(target, dtype=int).reshape(-1, 1) % MOD
    augmented = np.column_stack([matrix, target])
    reduced, pivots = rref_mod(augmented)
    variables = matrix.shape[1]
    for row in range(reduced.shape[0]):
        if not np.any(reduced[row, :variables] % MOD) and reduced[row, variables] % MOD:
            return None
    solution = np.zeros(variables, dtype=int)
    for row, pivot in enumerate(pivots):
        if pivot < variables:
            solution[pivot] = reduced[row, variables] % MOD
    return solution


def solve_many_mod(matrix, targets):
    """Solve A x = b for many b columns with one elimination."""
    left = np.asarray(matrix, dtype=np.int16).copy() % MOD
    right = np.asarray(targets, dtype=np.int16).copy() % MOD
    rows, variables = left.shape
    pivots = []
    pivot_row = 0
    for col in range(variables):
        candidates = np.flatnonzero(left[pivot_row:, col])
        if not len(candidates):
            continue
        selected = pivot_row + int(candidates[0])
        if selected != pivot_row:
            left[[pivot_row, selected]] = left[[selected, pivot_row]]
            right[[pivot_row, selected]] = right[[selected, pivot_row]]
        if left[pivot_row, col] == 2:
            left[pivot_row] = 2 * left[pivot_row] % MOD
            right[pivot_row] = 2 * right[pivot_row] % MOD
        row_left = left[pivot_row].copy()
        row_right = right[pivot_row].copy()
        factors = left[:, col].copy()
        factors[pivot_row] = 0
        left = (left - factors[:, None] * row_left[None, :]) % MOD
        right = (right - factors[:, None] * row_right[None, :]) % MOD
        pivots.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break

    zero_rows = ~np.any(left, axis=1)
    solutions = []
    for target_col in range(right.shape[1]):
        if np.any(right[zero_rows, target_col] % MOD):
            solutions.append(None)
            continue
        solution = np.zeros(variables, dtype=int)
        for row, pivot in enumerate(pivots):
            solution[pivot] = right[row, target_col] % MOD
        solutions.append(solution)
    return solutions


def barycentric_subdivision(simplices):
    faces = tuple(
        simplex
        for dimension in sorted(simplices)
        for simplex in simplices[dimension]
    )
    face_index = {face: index for index, face in enumerate(faces)}
    by_dimension = {
        dimension: tuple(simplices[dimension]) for dimension in simplices
    }
    bary = {0: tuple((face_index[face],) for face in faces)}
    bary[1] = tuple(
        sorted(
            {
                tuple(sorted((face_index[lower], face_index[upper])))
                for lower in faces
                for upper in faces
                if len(lower) < len(upper) and set(lower).issubset(upper)
            }
        )
    )
    bary[2] = tuple(
        sorted(
            {
                tuple(
                    sorted(
                        (
                            face_index[vertex],
                            face_index[edge],
                            face_index[triangle],
                        )
                    )
                )
                for vertex in by_dimension[0]
                for edge in by_dimension[1]
                for triangle in by_dimension[2]
                if set(vertex).issubset(edge) and set(edge).issubset(triangle)
            }
        )
    )
    return faces, face_index, bary


def boundary_face_sets(simplices, past_vertices, future_vertices):
    past = set()
    future = set()
    for dimension in (0, 1):
        for simplex in simplices[dimension]:
            if set(simplex).issubset(past_vertices):
                past.add(simplex)
            if set(simplex).issubset(future_vertices):
                future.add(simplex)
    return past, future


def quotient_closure(faces, face_index, bary, gluing, future_faces, past_faces):
    representative = {index: index for index in range(len(faces))}
    for face in future_faces:
        mapped = tuple(sorted(gluing[vertex] for vertex in face))
        if mapped not in past_faces:
            raise AssertionError("future boundary face did not map to past boundary")
        representative[face_index[face]] = face_index[mapped]

    surviving = sorted(set(representative.values()))
    renumber = {old: new for new, old in enumerate(surviving)}
    vertex_map = {
        old: renumber[representative[old]] for old in range(len(faces))
    }

    quotient = {}
    collapsed = 0
    for dimension, rows in bary.items():
        images = set()
        for simplex in rows:
            image = tuple(sorted(vertex_map[vertex] for vertex in simplex))
            if len(set(image)) != len(simplex):
                collapsed += 1
                continue
            images.add(image)
        quotient[dimension] = tuple(sorted(images))

    return quotient, vertex_map, collapsed


def cohomology_basis(b1, b2):
    d0 = b1.T % MOD
    d1 = b2.T % MOD
    kernel = nullspace_mod(d1)
    image = column_basis(d0)
    return quotient_complement(kernel, image)


def homology_basis(b1, b2):
    cycles = nullspace_mod(b1)
    boundaries = column_basis(b2)
    return quotient_complement(cycles, boundaries)


def pullback_cochain(source_edges, quotient_edges, vertex_map, cochain):
    quotient_index = {edge: index for index, edge in enumerate(quotient_edges)}
    pulled = np.zeros(len(source_edges), dtype=int)
    for index, (left, right) in enumerate(source_edges):
        mapped_left = vertex_map[left]
        mapped_right = vertex_map[right]
        if mapped_left == mapped_right:
            raise AssertionError("barycentric closure collapsed an edge")
        target = tuple(sorted((mapped_left, mapped_right)))
        sign = 1 if mapped_left < mapped_right else -1
        pulled[index] = sign * cochain[quotient_index[target]] % MOD
    return pulled


def temporal_descent_audit(
    bary,
    quotient,
    vertex_map,
    past_bary_vertices,
    future_bary_vertices,
):
    source_vertices, source_edges, _, source_b1, _ = chain_data(bary)
    q_vertices, q_edges, _, q_b1, q_b2 = chain_data(quotient)
    cohom_basis = cohomology_basis(q_b1, q_b2)
    hom_basis = homology_basis(q_b1, q_b2)

    if not cohom_basis:
        return {
            "H1_dimension": 0,
            "temporal_classes_by_jump": {"1": [], "2": []},
            "temporal_class_exists": False,
        }

    source_vertex_ids = [simplex[0] for simplex in source_vertices]
    source_vertex_position = {vertex: i for i, vertex in enumerate(source_vertex_ids)}
    # A quotient cohomology class is represented only modulo q_d0 g.  The
    # descent equation must therefore solve
    #
    #     P(alpha + q_d0 g) = delta f
    #
    # together with the past/future boundary values of f.  Testing one fixed
    # representative alpha would impose an artificial gauge condition and,
    # in particular, falsely rejects rotated seam closures.
    delta = source_b1.T % MOD
    q_d0 = q_b1.T % MOD
    quotient_edge_index = {edge: index for index, edge in enumerate(q_edges)}
    pullback = np.zeros((len(source_edges), len(q_edges)), dtype=int)
    for row_index, (left, right) in enumerate(source_edges):
        mapped_left = vertex_map[left]
        mapped_right = vertex_map[right]
        if mapped_left == mapped_right:
            raise AssertionError("barycentric closure collapsed an edge")
        target = tuple(sorted((mapped_left, mapped_right)))
        sign = 1 if mapped_left < mapped_right else -1
        pullback[row_index, quotient_edge_index[target]] = sign % MOD

    boundary_rows = []
    boundary_targets = {1: [], 2: []}
    for vertex in sorted(past_bary_vertices):
        row = np.zeros(len(source_vertices), dtype=int)
        row[source_vertex_position[vertex]] = 1
        boundary_rows.append(row)
        boundary_targets[1].append(0)
        boundary_targets[2].append(0)
    for vertex in sorted(future_bary_vertices):
        row = np.zeros(len(source_vertices), dtype=int)
        row[source_vertex_position[vertex]] = 1
        boundary_rows.append(row)
        boundary_targets[1].append(1)
        boundary_targets[2].append(2)
    boundary_matrix = np.asarray(boundary_rows, dtype=int) % MOD
    class_system = np.block(
        [
            [pullback @ q_d0 % MOD, -delta % MOD],
            [
                np.zeros((len(boundary_rows), len(q_vertices)), dtype=int),
                boundary_matrix,
            ],
        ]
    ) % MOD

    temporal_by_jump = {1: [], 2: []}
    candidates = []
    target_columns = []
    for coefficients in itertools.product(range(MOD), repeat=len(cohom_basis)):
        cochain = sum(
            (coefficient * basis for coefficient, basis in zip(coefficients, cohom_basis)),
            start=np.zeros(len(q_edges), dtype=int),
        ) % MOD
        for jump in (1, 2):
            target = np.concatenate(
                [
                    -(pullback @ cochain) % MOD,
                    np.asarray(boundary_targets[jump], dtype=int),
                ]
            )
            candidates.append((jump, coefficients, cochain))
            target_columns.append(target)
    solutions = solve_many_mod(class_system, np.column_stack(target_columns))
    for (jump, coefficients, cochain), solution in zip(candidates, solutions):
        if solution is not None:
            gauge = solution[: len(q_vertices)]
            potential = solution[len(q_vertices) :]
            descended_cochain = (cochain + q_d0 @ gauge) % MOD
            temporal_by_jump[jump].append(
                {
                    "cohomology_coordinates": list(coefficients),
                    "cochain": descended_cochain.tolist(),
                    "potential": potential.tolist(),
                }
            )

    chosen = temporal_by_jump[1][0] if len(temporal_by_jump[1]) == 1 else None
    meridian_coefficients = []
    longitude_coefficients = []
    temporal_evaluations = []
    if chosen is not None:
        tau = np.asarray(chosen["cochain"], dtype=int)
        temporal_evaluations = [int(tau @ cycle % MOD) for cycle in hom_basis]
        for coefficients in itertools.product(range(MOD), repeat=len(hom_basis)):
            value = sum(
                coefficient * evaluation
                for coefficient, evaluation in zip(coefficients, temporal_evaluations)
            ) % MOD
            if value == 0:
                meridian_coefficients.append(list(coefficients))
            if value == 1:
                longitude_coefficients.append(list(coefficients))

    return {
        "H1_dimension": len(cohom_basis),
        "homology_H1_dimension": len(hom_basis),
        "temporal_classes_by_jump": {
            str(jump): [
                {"cohomology_coordinates": row["cohomology_coordinates"]}
                for row in rows
            ]
            for jump, rows in temporal_by_jump.items()
        },
        "temporal_class_exists": chosen is not None,
        "temporal_class_unique_at_unit_jump": len(temporal_by_jump[1]) == 1,
        "temporal_cohomology_coordinates": (
            None if chosen is None else chosen["cohomology_coordinates"]
        ),
        "temporal_evaluations_on_H1_basis": temporal_evaluations,
        "meridian_kernel_coefficients": meridian_coefficients,
        "nonzero_meridian_representatives": [
            row for row in meridian_coefficients if any(row)
        ],
        "unit_longitude_torsor_coefficients": longitude_coefficients,
        "unit_longitude_torsor_size": len(longitude_coefficients),
    }


def relative_time_audit(bary, past_bary_vertices, future_bary_vertices):
    vertices, edges, triangles, b1, b2 = chain_data(bary)
    vertex_ids = [simplex[0] for simplex in vertices]
    edge_ids = [tuple(edge) for edge in edges]
    boundary_vertices = set(past_bary_vertices) | set(future_bary_vertices)
    boundary_edges = {
        edge
        for edge in edges
        if set(edge).issubset(past_bary_vertices)
        or set(edge).issubset(future_bary_vertices)
    }
    nonboundary_vertex_indices = [
        i for i, vertex in enumerate(vertex_ids) if vertex not in boundary_vertices
    ]
    nonboundary_edge_indices = [
        i for i, edge in enumerate(edge_ids) if edge not in boundary_edges
    ]
    d0 = b1.T % MOD
    d1 = b2.T % MOD
    relative_d0 = d0[np.ix_(nonboundary_edge_indices, nonboundary_vertex_indices)]
    relative_d1 = d1[:, nonboundary_edge_indices]
    relative_h1 = (
        len(nonboundary_edge_indices)
        - rank_mod(relative_d1)
        - rank_mod(relative_d0)
    )

    # Connecting cocycle from boundary constants, independent of interior extension.
    extension = np.zeros(len(vertices), dtype=int)
    vertex_position = {vertex: i for i, vertex in enumerate(vertex_ids)}
    for vertex in future_bary_vertices:
        extension[vertex_position[vertex]] = 1
    connecting = d0 @ extension % MOD
    boundary_residual = max(
        (int(connecting[edges.index(edge)] % MOD) for edge in boundary_edges),
        default=0,
    )
    relative_connecting = connecting[nonboundary_edge_indices]
    cocycle_residual = int(np.max(relative_d1 @ relative_connecting % MOD))
    augmented_rank = rank_mod(
        np.column_stack([relative_d0, relative_connecting])
    )
    nontrivial = augmented_rank > rank_mod(relative_d0)

    return {
        "relative_H1_dimension": relative_h1,
        "connecting_boundary_edge_residual": boundary_residual,
        "connecting_cocycle_residual": cocycle_residual,
        "connecting_class_nontrivial": nontrivial,
        "extension_independence": (
            "Changing interior values adds a column combination of relative delta0, so the class is unchanged."
        ),
    }


def main():
    base, _, analysis = crown.build_crown_annulus()
    simplices = composition.order_complex(base["vertices"], base["relations"])
    past_set = set(crown.PAST_PATH)
    future_set = set(crown.FUTURE_PATH)
    past_faces, future_faces = boundary_face_sets(simplices, past_set, future_set)
    first_faces, first_face_index, first_bary = barycentric_subdivision(simplices)
    first_past_vertices = {first_face_index[face] for face in past_faces}
    first_future_vertices = {first_face_index[face] for face in future_faces}

    # A second subdivision makes every boundary identification admissible as a
    # simplicial quotient.  After only one subdivision, two collar triangles
    # can acquire the same vertex set under the identity closure.
    second_past_faces, second_future_faces = boundary_face_sets(
        first_bary, first_past_vertices, first_future_vertices
    )
    faces, face_index, bary = barycentric_subdivision(first_bary)
    past_bary_vertices = {face_index[face] for face in second_past_faces}
    future_bary_vertices = {face_index[face] for face in second_future_faces}

    relative = relative_time_audit(
        bary, past_bary_vertices, future_bary_vertices
    )

    closure_rows = []
    for index, gluing in enumerate(crown.interface_isomorphisms()):
        signature = crown.orientation_signature(gluing)
        first_boundary_gluing = {}
        for face in future_faces:
            mapped = tuple(sorted(gluing[vertex] for vertex in face))
            first_boundary_gluing[first_face_index[face]] = first_face_index[mapped]
        quotient, vertex_map, collapsed = quotient_closure(
            faces,
            face_index,
            bary,
            first_boundary_gluing,
            second_future_faces,
            second_past_faces,
        )
        q_vertices, q_edges, q_triangles, q_b1, q_b2 = chain_data(quotient)
        rank_b1 = rank_mod(q_b1)
        rank_b2 = rank_mod(q_b2)
        quotient_betti = [
            len(q_vertices) - rank_b1,
            len(q_edges) - rank_b1 - rank_b2,
            len(q_triangles) - rank_b2,
        ]
        descent = temporal_descent_audit(
            bary,
            quotient,
            vertex_map,
            past_bary_vertices,
            future_bary_vertices,
        )
        closure_rows.append(
            {
                "gluing_index": index,
                "orientation_sign": signature[0],
                "boundary_shift": signature[1],
                "collapsed_barycentric_simplices": collapsed,
                "quotient_simplex_counts": [
                    len(quotient[dimension]) for dimension in range(3)
                ],
                "quotient_betti": quotient_betti,
                "quotient_euler_characteristic": (
                    len(q_vertices) - len(q_edges) + len(q_triangles)
                ),
                "temporal_descent": descent,
            }
        )

    oriented = [row for row in closure_rows if row["orientation_sign"] == 1]
    reflected = [row for row in closure_rows if row["orientation_sign"] == -1]

    # Two timelike components inherit two individually marked peripheral tori,
    # but their mutual linking number remains a symmetric off-diagonal datum.
    linking_options = []
    for linking in range(MOD):
        matrix = np.asarray([[0, linking], [linking, 0]], dtype=int)
        linking_options.append(
            {
                "linking_residue": linking,
                "matrix": matrix.tolist(),
                "reflection_partner": (-linking) % MOD,
                "trivial": linking == 0,
            }
        )

    # Hard exact gates.
    assert analysis["chain_data"]["betti_numbers"] == [1, 1, 0]
    assert relative["relative_H1_dimension"] == 1
    assert relative["connecting_boundary_edge_residual"] == 0
    assert relative["connecting_cocycle_residual"] == 0
    assert relative["connecting_class_nontrivial"]
    assert len(oriented) == 3 and len(reflected) == 3
    assert all(row["collapsed_barycentric_simplices"] == 0 for row in closure_rows)
    assert all(row["quotient_betti"] == [1, 2, 1] for row in oriented)
    assert all(row["temporal_descent"]["temporal_class_unique_at_unit_jump"] for row in oriented)
    assert all(
        len(row["temporal_descent"]["nonzero_meridian_representatives"]) == 2
        and row["temporal_descent"]["unit_longitude_torsor_size"] == 3
        for row in oriented
    )
    assert all(row["quotient_betti"] == [1, 1, 0] for row in reflected)

    previous_linked = json.loads(
        (HERE / "linked_cst_cylinder_monodromy_gate.json").read_text()
    )

    output = {
        "experiment": "timelike-core relative temporal cohomology and peripheral marking",
        "causal_annulus": {
            "interpretation": "lateral tube boundary S1 x I of one distinguished timelike core",
            "order_complex_betti": analysis["chain_data"]["betti_numbers"],
            "barycentric_simplex_counts": [
                len(bary[dimension]) for dimension in range(3)
            ],
            "subdivision_depth": 2,
            "past_boundary_face_count": len(second_past_faces),
            "future_boundary_face_count": len(second_future_faces),
        },
        "canonical_relative_time": {
            **relative,
            "definition": (
                "connecting homomorphism of boundary constants: 0 on the past circle, 1 on the future circle"
            ),
            "uses_rank_function": False,
            "uses_linear_extension": False,
            "order_intrinsic_given_past_future_boundary": True,
        },
        "frame_groupoid_closures": {
            "rows": closure_rows,
            "oriented_closure_count": len(oriented),
            "reflected_closure_count": len(reflected),
            "oriented_closures_are_tori": all(
                row["quotient_betti"] == [1, 2, 1] for row in oriented
            ),
            "reflected_closures_are_Klein_bottles_mod3": all(
                row["quotient_betti"] == [1, 1, 0] for row in reflected
            ),
        },
        "peripheral_result": {
            "temporal_class_descends_on_every_oriented_closure": all(
                row["temporal_descent"]["temporal_class_unique_at_unit_jump"]
                for row in oriented
            ),
            "meridian_is_kernel_of_temporal_class": True,
            "nonzero_meridian_orientation_representatives": 2,
            "longitude_is_affine_torsor_over_meridian": True,
            "longitude_torsor_size_over_F3": 3,
            "framing_shear": "lambda -> lambda + n mu, n in Z3",
            "GL2_ambiguity_collapses_to_orientation_and_Z3_shear": True,
            "interpretation": (
                "Causal past/future structure canonically distinguishes the meridian line "
                "from longitudinal progression after closure. It does not select one framed longitude."
            ),
        },
        "two_core_linking": {
            "individual_peripheral_markings_available": True,
            "mutual_linking_options": linking_options,
            "causal_boundary_annuli_select_offdiagonal_linking": False,
            "reason": (
                "Two independently closed timelike tubes determine their meridian/longitude "
                "splittings but contain no cross-core braid or complement relation. The "
                "off-diagonal linking residue remains 0,+1,-1."
            ),
            "needed_next_structure": (
                "a causally generated two-core braid complement whose temporal monodromy, "
                "not an imposed peripheral swap, fixes the off-diagonal linking"
            ),
        },
        "cross_check": {
            "previous_T2_times_I_order_selected_Hopf_marking": previous_linked[
                "decision"
            ]["unmarked_causal_order_selects_Hopf_peripheral_framing"],
            "correction": (
                "Adding distinguished timelike boundary components recovers the peripheral "
                "split that the purely spatial T2 x I product erased, but not mutual linking or self-framing."
            ),
        },
        "decision": {
            "relative_temporal_class_is_canonical": True,
            "relative_time_descends_after_oriented_groupoid_closure": True,
            "causal_order_recovers_meridian_line": True,
            "causal_order_recovers_unique_longitude": False,
            "remaining_self_framing_choices": 3,
            "causal_order_recovers_mutual_linking": False,
            "timelike_core_proposal_partially_passes": True,
            "faithful_Wilson_winding_derived": False,
            "physical_Dehn_twist_fully_derived": False,
            "verdict": (
                "The other chat's central geometric insight is half right. Timelike-core "
                "causal boundaries canonically reduce peripheral GL2 ambiguity to an "
                "orientation line and a Z3 longitude shear. But neither the shear nor the "
                "off-diagonal linking of two cores is fixed by the one-core causal annuli."
            ),
            "next_gate": (
                "Build a genuine two-core pure-braid causal complement and test whether its "
                "relative temporal monodromy fixes linking residue +/-1 rather than 0. This "
                "is the only remaining noncircular geometry test."
            ),
        },
        "premortem": {
            "analytical_test_first": "CLEAN: relative and absolute cohomology are exact finite-field calculations.",
            "observable_well_defined": (
                "CLEAN: time is the connecting class of ordered boundary components, not birth rank or a linear extension."
            ),
            "smuggled_assumption": (
                "CLEAN: timelike core boundaries are explicitly distinguished; mutual braiding is not inserted."
            ),
            "algorithm_artifact": "CLEAN: all six boundary gluings are exhausted and no sampling is used.",
            "effect_size": "CLEAN: cohomology dimensions and torsor sizes are exact.",
            "simplest_alternative": (
                "CLEAN: two unlinked cores have the same individual peripheral data and remain an explicit control."
            ),
            "falsifiability": (
                "CLEAN: failed descent, a nonunique temporal class, or absence of a one-dimensional kernel would reject the proposal."
            ),
        },
    }

    out_path = HERE / "timelike_core_peripheral_gate.json"
    out_path.write_text(json.dumps(output, indent=2) + "\n")

    print("TIMELIKE-CORE PERIPHERAL GATE")
    print("relative H1 / connecting nontrivial:", relative["relative_H1_dimension"], relative["connecting_class_nontrivial"])
    print("oriented closure betti:", [row["quotient_betti"] for row in oriented])
    print("reflected closure betti:", [row["quotient_betti"] for row in reflected])
    print("temporal descent:", [row["temporal_descent"]["temporal_class_unique_at_unit_jump"] for row in oriented])
    print("longitude torsor sizes:", [row["temporal_descent"]["unit_longitude_torsor_size"] for row in oriented])
    print("mutual linking selected:", output["decision"]["causal_order_recovers_mutual_linking"])
    print(out_path)


if __name__ == "__main__":
    main()
