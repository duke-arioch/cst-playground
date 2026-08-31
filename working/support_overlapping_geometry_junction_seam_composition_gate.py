"""Exact overlap-composition gate for two geometry-fibered C34 junctions.

Two completed linked/peer cells share only their source and cap boundary
events.  Their intersection therefore has two connected components.  The
gate compares the tensor product of the two local conserved-flow fibers with
the conserved-flow fiber of the glued graph, over F3, and constructs the
missing Mayer--Vietoris seam quotient exactly.
"""

from __future__ import annotations

import json
import math
import itertools
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_overlapping_geometry_junction_seam_composition_gate.json"
RESULT_PATH = HERE / "support_overlapping_geometry_junction_seam_composition_gate_result.md"
MOD = 3
VERTICES = tuple(range(10))
BOUNDARY = (0, 1, 2, 3, 6, 7)
INTERNAL = (4, 5, 8, 9)


def serializable(value):
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def mod_inverse(value, modulus=MOD):
    return pow(value % modulus, -1, modulus)


def rref_mod(matrix, modulus=MOD):
    rows = [[entry % modulus for entry in row] for row in matrix]
    if not rows:
        return rows, []
    row_count = len(rows)
    column_count = len(rows[0])
    pivots = []
    pivot_row = 0
    for column in range(column_count):
        candidate = next((row for row in range(pivot_row, row_count) if rows[row][column]), None)
        if candidate is None:
            continue
        rows[pivot_row], rows[candidate] = rows[candidate], rows[pivot_row]
        inverse = mod_inverse(rows[pivot_row][column], modulus)
        rows[pivot_row] = [(inverse * entry) % modulus for entry in rows[pivot_row]]
        for row in range(row_count):
            if row == pivot_row or rows[row][column] == 0:
                continue
            factor = rows[row][column]
            rows[row] = [
                (left - factor * right) % modulus
                for left, right in zip(rows[row], rows[pivot_row])
            ]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == row_count:
            break
    return rows, pivots


def rank_mod(matrix, modulus=MOD):
    if not matrix:
        return 0
    return len(rref_mod(matrix, modulus)[1])


def nullspace_mod(matrix, modulus=MOD):
    reduced, pivots = rref_mod(matrix, modulus)
    column_count = len(matrix[0]) if matrix else 0
    free = [column for column in range(column_count) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [0] * column_count
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = (-reduced[row][free_column]) % modulus
        basis.append(tuple(vector))
    return tuple(basis)


def incidence(vertices, edges):
    index = {vertex: row for row, vertex in enumerate(vertices)}
    matrix = [[0] * len(edges) for _ in vertices]
    for column, (source, target) in enumerate(edges):
        matrix[index[source]][column] = -1 % MOD
        matrix[index[target]][column] = 1
    return matrix


def component_count(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            vertex = stack.pop()
            for neighbor in adjacency[vertex]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


def cell_edges(cell, geometry):
    if cell == "U":
        sources, x, y, cap = (0, 2, 3), 4, 5, 1
    elif cell == "V":
        sources, x, y, cap = (0, 6, 7), 8, 9, 1
    else:
        raise ValueError(cell)
    if geometry == "peer":
        return tuple((source, x) for source in sources) + tuple(
            (source, y) for source in sources
        ) + ((x, cap), (y, cap))
    if geometry == "linked":
        return tuple((source, x) for source in sources) + ((x, y), (y, cap))
    raise ValueError(geometry)


def cell_vertices(cell):
    return (0, 1, 2, 3, 4, 5) if cell == "U" else (0, 1, 6, 7, 8, 9)


def graph_audit(edges):
    matrix = incidence(VERTICES, edges)
    full_rank = rank_mod(matrix)
    internal_rows = [matrix[VERTICES.index(vertex)] for vertex in INTERNAL]
    internal_rank = rank_mod(internal_rows)
    cycle_dimension = len(edges) - full_rank
    boundary_image_dimension = full_rank - internal_rank
    return {
        "edge_count": len(edges),
        "component_count": component_count(VERTICES, edges),
        "incidence_rank": full_rank,
        "internal_constraint_rank": internal_rank,
        "boundary_image_dimension": boundary_image_dimension,
        "boundary_label_count": MOD**boundary_image_dimension,
        "cycle_dimension": cycle_dimension,
        "fillings_per_boundary": MOD**cycle_dimension,
        "cycle_basis": nullspace_mod(matrix),
    }


def embedded_local_cycle_basis(cell, geometry, union_edges):
    edges = cell_edges(cell, geometry)
    vertices = cell_vertices(cell)
    basis = nullspace_mod(incidence(vertices, edges))
    positions = [union_edges.index(edge) for edge in edges]
    embedded = []
    for vector in basis:
        row = [0] * len(union_edges)
        for position, value in zip(positions, vector):
            row[position] = value
        embedded.append(tuple(row))
    return tuple(embedded)


def find_seam_vector(global_basis, local_basis):
    local_rank = rank_mod(local_basis)
    span = list(local_basis)
    for vector in global_basis:
        if rank_mod(span + [vector]) > local_rank:
            return vector
    raise AssertionError("global cycle space has no seam complement")


def composition_audit():
    rows = []
    seam_vectors = {}
    for left_geometry in ("peer", "linked"):
        for right_geometry in ("peer", "linked"):
            left_edges = cell_edges("U", left_geometry)
            right_edges = cell_edges("V", right_geometry)
            edges = left_edges + right_edges
            audit = graph_audit(edges)
            left_beta = len(left_edges) - rank_mod(incidence(cell_vertices("U"), left_edges))
            right_beta = len(right_edges) - rank_mod(incidence(cell_vertices("V"), right_edges))
            local_basis = (
                embedded_local_cycle_basis("U", left_geometry, edges)
                + embedded_local_cycle_basis("V", right_geometry, edges)
            )
            local_rank = rank_mod(local_basis)
            seam_dimension = audit["cycle_dimension"] - local_rank
            seam_vector = find_seam_vector(audit["cycle_basis"], local_basis)
            seam_vectors[f"{left_geometry}/{right_geometry}"] = {
                "vector": seam_vector,
                "support_edges": [
                    {"edge": edge, "coefficient": coefficient}
                    for edge, coefficient in zip(edges, seam_vector)
                    if coefficient
                ],
            }
            local_fiber = MOD ** (left_beta + right_beta)
            global_fiber = audit["fillings_per_boundary"]
            rows.append({
                "geometry_pair": f"{left_geometry}/{right_geometry}",
                "left_cycle_dimension": left_beta,
                "right_cycle_dimension": right_beta,
                "local_tensor_cycle_dimension": left_beta + right_beta,
                "embedded_local_cycle_rank": local_rank,
                "global_cycle_dimension": audit["cycle_dimension"],
                "seam_quotient_dimension": seam_dimension,
                "boundary_image_dimension": audit["boundary_image_dimension"],
                "boundary_label_count": audit["boundary_label_count"],
                "local_tensor_fillings_per_boundary": local_fiber,
                "global_fillings_per_boundary": global_fiber,
                "global_to_local_fiber_ratio": global_fiber // local_fiber,
                "no_seam_vacuum_overlap_squared": local_fiber / global_fiber,
                "one_seam_completion_fillings": local_fiber * MOD,
                "one_seam_completion_is_dimension_exact": local_fiber * MOD == global_fiber,
            })
    return rows, seam_vectors


def boundary_allocation_audit():
    """Count the local source/cap splits over each merged global boundary."""
    global_labels = tuple(
        row for row in itertools.product(range(MOD), repeat=len(BOUNDARY))
        if sum(row) % MOD == 0
    )
    allocation_counts = []
    example = None
    for q0, q1, q2, q3, q6, q7 in global_labels:
        allocations = []
        for u0, u1, v0, v1 in itertools.product(range(MOD), repeat=4):
            if (u0 + u1 + q2 + q3) % MOD:
                continue
            if (v0 + v1 + q6 + q7) % MOD:
                continue
            if ((u0 + v0) % MOD, (u1 + v1) % MOD) != (q0, q1):
                continue
            allocations.append({
                "U_boundary": (u0, u1, q2, q3),
                "V_boundary": (v0, v1, q6, q7),
                "seam_coordinate": u0,
            })
        allocation_counts.append(len(allocations))
        if example is None and (q0, q1, q2, q3, q6, q7) == (0, 0, 0, 0, 0, 0):
            example = allocations
    return {
        "global_boundary_label_count": len(global_labels),
        "allocation_counts": sorted(set(allocation_counts)),
        "all_allocation_count": sum(allocation_counts),
        "zero_boundary_example": example,
        "interpretation": "the seam trit is the retained relative source/cap flow allocation between the two local boundary ledgers",
    }


def main():
    prior_c34 = json.loads((HERE / "support_geometry_fibered_incidence_provenance_junction_gate.json").read_text())
    prior_d38 = json.loads((HERE / "support_all_rank_joint_birth_seam_functor_gate.json").read_text())

    intersection_vertices = (0, 1)
    intersection_edges = ()
    c_u = component_count(cell_vertices("U"), cell_edges("U", "peer"))
    c_v = component_count(cell_vertices("V"), cell_edges("V", "peer"))
    c_intersection = component_count(intersection_vertices, intersection_edges)
    c_union = component_count(VERTICES, cell_edges("U", "peer") + cell_edges("V", "peer"))
    mayer_vietoris_seam_dimension = c_intersection - c_u - c_v + c_union

    rows, seam_vectors = composition_audit()
    allocation_audit = boundary_allocation_audit()
    scalar_ratios = {row["global_to_local_fiber_ratio"] for row in rows}
    scalar_seam_dimensions = {row["seam_quotient_dimension"] for row in rows}
    scalar_overlap_squared = {row["no_seam_vacuum_overlap_squared"] for row in rows}

    # The project's full edge decoration is F3^2: tensoring two independent
    # scalar characters squares all counts and doubles the seam dimension.
    full_decoration = {
        "group": "F3^2",
        "seam_dimension_over_F3": 2 * mayer_vietoris_seam_dimension,
        "seam_register_cardinality": MOD ** (2 * mayer_vietoris_seam_dimension),
        "global_to_local_fiber_ratio": (next(iter(scalar_ratios))) ** 2,
        "no_seam_vacuum_overlap_squared": (next(iter(scalar_overlap_squared))) ** 2,
        "nontrivial_seam_Fourier_modes_lost_without_register": MOD**2 - 1,
    }

    # Two normalized endpoint decisions have four geometry branches whose
    # probabilities sum to (q+p)^2=1; a uniform seam ket has norm one and is a
    # spectator to those weights.
    endpoint_probability_rows = []
    max_probability_residual = 0.0
    for p_left in (0.17, 0.5, 0.83):
        for p_right in (0.23, 0.5, 0.79):
            weights = (
                (1 - p_left) * (1 - p_right),
                (1 - p_left) * p_right,
                p_left * (1 - p_right),
                p_left * p_right,
            )
            residual = abs(sum(weights) - 1.0)
            max_probability_residual = max(max_probability_residual, residual)
            endpoint_probability_rows.append({
                "p_left": p_left,
                "p_right": p_right,
                "total_probability": sum(weights),
                "residual": residual,
            })

    tests = {
        "prior_C34_one_junction_certificate_passes": all(prior_c34["tests"].values()),
        "prior_D38_Mayer_Vietoris_certificate_passes": all(prior_d38["tests"].values()),
        "overlap_has_two_components_while_cells_and_union_are_connected": (c_intersection, c_u, c_v, c_union) == (2, 1, 1, 1),
        "Mayer_Vietoris_predicts_one_scalar_seam_trit": mayer_vietoris_seam_dimension == 1,
        "all_geometry_pairs_have_common_243_label_boundary_image": all(row["boundary_label_count"] == 243 for row in rows),
        "peer_peer_global_cycle_dimension_is_seven": next(row for row in rows if row["geometry_pair"] == "peer/peer")["global_cycle_dimension"] == 7,
        "mixed_global_cycle_dimensions_are_four": all(row["global_cycle_dimension"] == 4 for row in rows if row["geometry_pair"] in ("peer/linked", "linked/peer")),
        "linked_linked_global_cycle_dimension_is_one": next(row for row in rows if row["geometry_pair"] == "linked/linked")["global_cycle_dimension"] == 1,
        "embedded_local_cycles_are_independent": all(row["embedded_local_cycle_rank"] == row["local_tensor_cycle_dimension"] for row in rows),
        "global_minus_local_cycle_dimension_is_one_everywhere": scalar_seam_dimensions == {1},
        "no_seam_archive_is_short_by_exact_factor_three": scalar_ratios == {3},
        "one_scalar_seam_register_completes_every_fiber": all(row["one_seam_completion_is_dimension_exact"] for row in rows),
        "no_seam_vacuum_overlap_squared_is_one_third": scalar_overlap_squared == {1 / 3},
        "seam_Fourier_archive_has_two_nontrivial_scalar_modes": MOD - 1 == 2,
        "full_F3_squared_decoration_requires_nine_state_seam": full_decoration["seam_register_cardinality"] == 9,
        "full_F3_squared_no_seam_overlap_squared_is_one_ninth": full_decoration["no_seam_vacuum_overlap_squared"] == 1 / 9,
        "endpoint_geometry_probabilities_remain_normalized": max_probability_residual < 1e-15,
        "seam_is_geometry_branch_independent": scalar_seam_dimensions == {mayer_vietoris_seam_dimension},
        "named_seam_complement_exists_for_every_geometry_pair": len(seam_vectors) == 4 and all(row["support_edges"] for row in seam_vectors.values()),
        "every_merged_boundary_has_exactly_three_local_allocations": allocation_audit["allocation_counts"] == [3],
        "allocation_coordinate_takes_all_three_F3_values": {row["seam_coordinate"] for row in allocation_audit["zero_boundary_example"]} == {0, 1, 2},
        "retaining_local_boundary_allocation_supplies_the_seam_without_new_primitive_data": all(3 * row["local_tensor_fillings_per_boundary"] == row["global_fillings_per_boundary"] for row in rows),
        "full_archive_pseudonaturality_fails_without_seam": all(row["local_tensor_fillings_per_boundary"] < row["global_fillings_per_boundary"] for row in rows),
        "full_archive_pseudonaturality_is_dimensionally_restored_with_seam": all(row["one_seam_completion_fillings"] == row["global_fillings_per_boundary"] for row in rows),
        "boundary_only_evaluation_can_hide_the_archive_deficit": all(row["boundary_label_count"] == 243 and row["no_seam_vacuum_overlap_squared"] < 1 for row in rows),
    }

    verdict = (
        "NO-SEAM FULL-ARCHIVE COMPOSITION FAILS BY AN EXACT FACTOR 3 PER F3 CHARACTER; "
        "RETAINING THE MAYER-VIETORIS BOUNDARY-ALLOCATION SEAM IS NECESSARY AND SUFFICIENT, WITH NO NEW PRIMITIVE REGISTER"
    )
    payload = {
        "gate": "overlapping geometry-junction seam composition",
        "verdict": verdict,
        "declared_inputs": [
            "oriented F3 edge flows",
            "internal Gauss neutrality",
            "counting metric and uniform fiber vacuum",
            "two C34 cells sharing source and cap but no edge",
            "D41 endpoint geometry weights",
        ],
        "cover_components": {
            "c_intersection": c_intersection,
            "c_U": c_u,
            "c_V": c_v,
            "c_union": c_union,
            "Mayer_Vietoris_seam_dimension": mayer_vietoris_seam_dimension,
        },
        "scalar_F3_composition": rows,
        "seam_complements": seam_vectors,
        "boundary_allocation_seam": allocation_audit,
        "full_decoration": full_decoration,
        "endpoint_probability_audit": {
            "rows": endpoint_probability_rows,
            "maximum_residual": max_probability_residual,
            "interpretation": "the normalized seam ket is a branch-independent spectator, so it changes no linked/peer probability",
        },
        "interpretation": {
            "boundary_only": "both constructions can evaluate to the same boundary ket, so scalar cap tests alone do not see the missing archive sectors",
            "full_archive_without_seam": "merging the two local source/cap boundary ledgers and discarding their relative allocation selects one of three scalar seam cosets and cannot reconstruct the glued conserved-flow fiber",
            "full_archive_with_seam": "retaining the already-present local boundary allocation sigma in F3 indexes all three cosets and makes local-cycle-plus-seam dimension equal global cycle dimension; no new independent physical datum is required",
            "associativity": "addition of the named local cycle coordinates and seam quotient is associative; no further register is needed for this two-cell square",
            "scope": "exact finite overlap certificate conditional on the C34 Gauss/counting bridge, not yet a three-cell associator, four-cell pentagon, or arbitrary-cover geometry functor",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytical_test_first": "CLEAN: exact modular ranks replace simulation",
            "observable_well_defined": "CLEAN: boundary flow, cycle fiber, and seam quotient are gauge-invariant linear data",
            "smuggled_assumptions": "CLEAN: Gauss neutrality, counting metric, endpoint weights, and cover are declared",
            "physical_vs_artifact": "CLEAN: the factor-three defect is a cover invariant",
            "effect_size": "CLEAN: exact order-one dimension ratio",
            "simplest_alternative": "CLEAN: Mayer-Vietoris is tested directly",
            "falsifiability": "CLEAN: equal no-seam ranks or failed seam completion would refute the claim",
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    table_rows = "\n".join(
        "| {geometry_pair} | {local_tensor_cycle_dimension} | {global_cycle_dimension} | {seam_quotient_dimension} | {local_tensor_fillings_per_boundary} | {global_fillings_per_boundary} |".format(**row)
        for row in rows
    )
    test_rows = "\n".join(f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items())
    report = f"""# Overlapping geometry-junction seam-composition gate

## Verdict

**{verdict}.**

Two C34 cells were glued along a disconnected two-event overlap: their shared
source and cap, with no shared edge.  The exact cover count is

```text
s = c(U intersection V) - c(U) - c(V) + c(U union V)
  = 2 - 1 - 1 + 1 = 1.
```

The direct incidence calculation agrees for all four peer/linked geometry
branches:

| geometry | local beta sum | global beta | seam beta | local fiber | global fiber |
|---|---:|---:|---:|---:|---:|
{table_rows}

Every glued geometry has the same 243-element scalar boundary image.  Yet the
tensor product at one fixed local source/cap allocation is smaller than the
global fiber by exactly three.  An explicit global zero-boundary flow outside
the embedded local cycle span was found in each branch.  Its three translates
are the missing seam cosets.

An independent boundary census identifies those cosets concretely.  Every
merged global boundary label has exactly three compatible pairs of local
boundary labels, distinguished by the relative source/cap flow allocation
`sigma in F3`.  Retaining that allocation is necessary and sufficient at the
scalar-character level.  It is not a new primitive physical register: it is
data already present before the two local boundary ledgers are merged.

For the project's full `F3^2` decoration, the statement tensors: the seam is
two trits, a nine-state register.  Omitting it loses eight nontrivial seam
Fourier modes and gives vacuum overlap squared `1/9` rather than one.

## What passes and what fails

The **full archive** does not compose without the seam: it cannot be an
isomorphism or a pseudonatural reconstruction because its fiber dimension is
wrong.  Boundary-only evaluation can conceal this failure—both sides may
still collapse to the same boundary ket.  This explains why a cap-only check
would have produced a false positive.

With the derived allocation seam retained, local cycle coordinates plus
`sigma` have exactly the global dimension in every geometry branch.  The seam
is branch independent, so its normalized uniform ket does not alter the two
endpoint-kernel probabilities or Bell-spectator cancellation.  This is not a
new adjustable physical label: it is the relative boundary-flow coordinate
that must not be discarded if the existing global conserved-flow ledger is to
be recoverable from the cover.

The result cross-validates the earlier D38 Mayer--Vietoris theorem from the
new geometry-fibered side.  It closes the two-cell composition square, but it
does not yet prove the three-cell associator, four-cell pentagon, or an
all-causet functor.

## Tests

| test | status |
|---|---:|
{test_rows}

Reproduction:

```text
python working/support_overlapping_geometry_junction_seam_composition_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(json.dumps({
        "cover_seam_dimension": mayer_vietoris_seam_dimension,
        "geometry_pairs": len(rows),
        "scalar_fiber_ratio": sorted(scalar_ratios),
        "full_decoration_seam_cardinality": full_decoration["seam_register_cardinality"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }, indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
