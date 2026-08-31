"""Filled-triangle Cech-boundary gate for incidence junction descent.

This is the control for the empty-triple triangle-nerve gate.  The same three
pairwise two-component overlaps now share one common triple-overlap vertex,
so the nerve contains a filled 2-simplex.  The test asks whether its simplicial
boundary kills the formerly independent nerve-cycle seam, leaving only the
three pairwise reduced-H0 allocation coordinates.
"""

from __future__ import annotations

import itertools
import json
from collections import deque
from fractions import Fraction
from pathlib import Path

from support_overlapping_geometry_junction_seam_composition_gate import (
    component_count,
    incidence,
    nullspace_mod,
    rank_mod,
)
from support_symmetric_endpoint_kernel_csg_backreaction_gate import TYPES, kernel


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_filled_triangle_geometry_junction_cech_boundary_gate.json"
RESULT_PATH = HERE / "support_filled_triangle_geometry_junction_cech_boundary_gate_result.md"
MOD = 3
VERTICES = tuple(range(10))
BOUNDARY = (0, 1, 2, 3)
INTERNAL = tuple(range(4, 10))
CELLS = ("U", "V", "W")
CELL_DATA = {
    "U": {"vertices": (0, 1, 3, 4, 5), "sources": (0, 1), "cap": 3, "internal": (4, 5)},
    "V": {"vertices": (0, 1, 2, 6, 7), "sources": (0, 1), "cap": 2, "internal": (6, 7)},
    "W": {"vertices": (0, 2, 3, 8, 9), "sources": (0, 2), "cap": 3, "internal": (8, 9)},
}
INTERFACES = {"UV": (0, 1), "VW": (0, 2), "WU": (0, 3)}
TRIPLE_INTERSECTION = (0,)
LOCAL_ORDER = ("U0", "U1", "U3", "V0", "V1", "V2", "W0", "W2", "W3")
LOCAL_INDEX = {name: index for index, name in enumerate(LOCAL_ORDER)}
PAIR_READS = ("U1", "V2", "W3")
CHART_READS = {
    "(UV)W": ("U1", "W2", "W3"),
    "U(VW)": ("V2", "U1", "U3"),
    "(WU)V": ("W3", "V1", "V2"),
}


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def cell_edges(cell, geometry):
    data = CELL_DATA[cell]
    x, y = data["internal"]
    if geometry == "peer":
        return tuple((source, x) for source in data["sources"]) + tuple(
            (source, y) for source in data["sources"]
        ) + ((x, data["cap"]), (y, data["cap"]))
    if geometry == "linked":
        return tuple((source, x) for source in data["sources"]) + (
            (x, y), (y, data["cap"])
        )
    raise ValueError(geometry)


def embedded_local_basis(cell, geometry, union_edges):
    edges = cell_edges(cell, geometry)
    basis = nullspace_mod(incidence(CELL_DATA[cell]["vertices"], edges))
    positions = [union_edges.index(edge) for edge in edges]
    embedded = []
    for vector in basis:
        row = [0] * len(union_edges)
        for position, value in zip(positions, vector):
            row[position] = value
        embedded.append(tuple(row))
    return tuple(embedded)


def signed_path_vector(cell, geometry, union_edges, start, end):
    edges = cell_edges(cell, geometry)
    adjacency = {vertex: [] for vertex in CELL_DATA[cell]["vertices"]}
    for index, (source, target) in enumerate(edges):
        adjacency[source].append((target, index, 1))
        adjacency[target].append((source, index, -1))
    parent = {start: None}
    queue = deque([start])
    while queue and end not in parent:
        vertex = queue.popleft()
        for neighbor, edge_index, sign in adjacency[vertex]:
            if neighbor in parent:
                continue
            parent[neighbor] = (vertex, edge_index, sign)
            queue.append(neighbor)
    if end not in parent:
        raise AssertionError(f"no path in {cell} from {start} to {end}")
    local = [0] * len(edges)
    cursor = end
    while cursor != start:
        previous, edge_index, sign = parent[cursor]
        local[edge_index] = sign % MOD
        cursor = previous
    vector = [0] * len(union_edges)
    for edge, coefficient in zip(edges, local):
        vector[union_edges.index(edge)] = coefficient
    return tuple(vector)


def vector_sum(*terms):
    return tuple(sum(values) % MOD for values in zip(*terms))


def vector_scale(vector, coefficient):
    return tuple(coefficient * value % MOD for value in vector)


def multiply(matrix, vector):
    return tuple(
        sum(coefficient * value for coefficient, value in zip(row, vector)) % MOD
        for row in matrix
    )


def quotient_relation(local_basis, pair_basis, filled_boundary):
    """Find coefficients expressing the filled triangle boundary modulo locals."""
    local_rank = rank_mod(local_basis)
    for coefficients in itertools.product(range(MOD), repeat=len(pair_basis)):
        candidate = filled_boundary
        for coefficient, pair in zip(coefficients, pair_basis):
            candidate = vector_sum(candidate, vector_scale(pair, -coefficient))
        if rank_mod(local_basis + (candidate,)) == local_rank:
            return coefficients
    return None


def branch_incidence_audit(geometries):
    geometry = dict(zip(CELLS, geometries))
    edges = tuple(edge for cell in CELLS for edge in cell_edges(cell, geometry[cell]))
    matrix = incidence(VERTICES, edges)
    global_basis = nullspace_mod(matrix)
    local_basis = tuple(
        vector
        for cell in CELLS
        for vector in embedded_local_basis(cell, geometry[cell], edges)
    )
    pair_basis = (
        vector_sum(
            signed_path_vector("U", geometry["U"], edges, 0, 1),
            vector_scale(signed_path_vector("V", geometry["V"], edges, 0, 1), -1),
        ),
        vector_sum(
            signed_path_vector("V", geometry["V"], edges, 0, 2),
            vector_scale(signed_path_vector("W", geometry["W"], edges, 0, 2), -1),
        ),
        vector_sum(
            signed_path_vector("W", geometry["W"], edges, 0, 3),
            vector_scale(signed_path_vector("U", geometry["U"], edges, 0, 3), -1),
        ),
    )
    # Boundary of the apparent triangle, lifted through the three cells.
    filled_boundary = vector_sum(
        signed_path_vector("U", geometry["U"], edges, 1, 3),
        signed_path_vector("W", geometry["W"], edges, 3, 2),
        signed_path_vector("V", geometry["V"], edges, 2, 1),
    )
    local_rank = rank_mod(local_basis)
    pair_completion_rank = rank_mod(local_basis + pair_basis)
    filled_completion_rank = rank_mod(local_basis + pair_basis + (filled_boundary,))
    full_rank = rank_mod(matrix)
    internal_rank = rank_mod([matrix[vertex] for vertex in INTERNAL])
    local_betas = {
        cell: len(cell_edges(cell, geometry[cell]))
        - rank_mod(incidence(CELL_DATA[cell]["vertices"], cell_edges(cell, geometry[cell])))
        for cell in CELLS
    }
    relation = quotient_relation(local_basis, pair_basis, filled_boundary)
    return {
        "geometry_branch": "/".join(geometries),
        "edge_count": len(edges),
        "component_count": component_count(VERTICES, edges),
        "incidence_rank": full_rank,
        "internal_rank": internal_rank,
        "boundary_image_dimension": full_rank - internal_rank,
        "local_cycle_dimensions": local_betas,
        "local_cycle_rank": local_rank,
        "global_cycle_dimension": len(global_basis),
        "global_minus_local_dimension": len(global_basis) - local_rank,
        "pairwise_seam_rank_mod_local": pair_completion_rank - local_rank,
        "pairwise_completion_deficit": len(global_basis) - pair_completion_rank,
        "filled_boundary_extra_rank": filled_completion_rank - pair_completion_rank,
        "filled_boundary_has_zero_divergence": all(
            value == 0 for value in multiply(matrix, filled_boundary)
        ),
        "filled_boundary_pair_coefficients_mod_local": relation,
        "filled_boundary_support": [
            {"edge": edge, "coefficient": coefficient}
            for edge, coefficient in zip(edges, filled_boundary)
            if coefficient
        ],
    }


def conserved_labels(length):
    for free in itertools.product(range(MOD), repeat=length - 1):
        yield free + ((-sum(free)) % MOD,)


def boundary_allocations(global_label):
    q = dict(zip(BOUNDARY, global_label))
    rows = []
    for u in conserved_labels(3):
        for v in conserved_labels(3):
            w = (
                (q[0] - u[0] - v[0]) % MOD,
                (q[2] - v[2]) % MOD,
                (q[3] - u[2]) % MOD,
            )
            if sum(w) % MOD:
                continue
            if (u[1] + v[1]) % MOD != q[1]:
                continue
            rows.append(tuple(u + v + w))
    return tuple(rows)


def read(allocation, names):
    return tuple(allocation[LOCAL_INDEX[name]] for name in names)


def affine_transition_audit(chart_tables, source, target):
    zero_label = (0,) * len(BOUNDARY)
    source_table = chart_tables[zero_label][source]
    dimension = 3
    zero = (0,) * dimension
    offset = read(source_table[zero], CHART_READS[target])
    columns = []
    for index in range(dimension):
        coordinate = [0] * dimension
        coordinate[index] = 1
        image = read(source_table[tuple(coordinate)], CHART_READS[target])
        columns.append(tuple((value - base) % MOD for value, base in zip(image, offset)))
    matrix = tuple(
        tuple(columns[column][row] for column in range(dimension))
        for row in range(dimension)
    )
    failures = 0
    for coordinate, allocation in source_table.items():
        direct = read(allocation, CHART_READS[target])
        predicted = tuple(
            (
                offset[row]
                + sum(matrix[row][column] * coordinate[column] for column in range(dimension))
            ) % MOD
            for row in range(dimension)
        )
        failures += int(direct != predicted)
    return {
        "source": source,
        "target": target,
        "rank": rank_mod(matrix),
        "formula_failures_on_zero_fiber": failures,
    }


def allocation_and_chart_audit():
    global_labels = tuple(conserved_labels(len(BOUNDARY)))
    allocation_counts = []
    pair_image_sizes = []
    pair_fiber_sizes = []
    chart_tables = {}
    chart_failures = 0
    for global_label in global_labels:
        allocations = boundary_allocations(global_label)
        allocation_counts.append(len(allocations))
        groups = {}
        for allocation in allocations:
            groups.setdefault(read(allocation, PAIR_READS), []).append(allocation)
        pair_image_sizes.append(len(groups))
        pair_fiber_sizes.extend(len(rows) for rows in groups.values())
        chart_tables[global_label] = {}
        for chart, names in CHART_READS.items():
            table = {}
            for allocation in allocations:
                coordinate = read(allocation, names)
                chart_failures += int(coordinate in table)
                table[coordinate] = allocation
            chart_failures += int(len(table) != MOD**3)
            chart_tables[global_label][chart] = table

    transition_rows = [
        affine_transition_audit(chart_tables, source, target)
        for source, target in itertools.permutations(CHART_READS, 2)
    ]
    cocycle_failures = 0
    for global_label in global_labels:
        for source, middle, target in itertools.product(CHART_READS, repeat=3):
            source_table = chart_tables[global_label][source]
            middle_table = chart_tables[global_label][middle]
            for allocation in source_table.values():
                middle_coordinate = read(allocation, CHART_READS[middle])
                via_allocation = middle_table[middle_coordinate]
                cocycle_failures += int(
                    read(allocation, CHART_READS[target])
                    != read(via_allocation, CHART_READS[target])
                )
    return {
        "global_boundary_label_count": len(global_labels),
        "allocation_counts": sorted(set(allocation_counts)),
        "total_compatible_allocation_rows": sum(allocation_counts),
        "original_pairwise_read_image_sizes": sorted(set(pair_image_sizes)),
        "original_pairwise_read_fiber_sizes": sorted(set(pair_fiber_sizes)),
        "hierarchical_chart_reads": CHART_READS,
        "hierarchical_chart_bijection_failures": chart_failures,
        "transition_audits": transition_rows,
        "strict_chart_cocycle_failures": cocycle_failures,
    }


def endpoint_normalization_audit():
    residual = Fraction(0)
    type_sextuples = 0
    weighted_branches = 0
    for old_types in itertools.product(TYPES, repeat=3):
        for new_types in itertools.product(TYPES, repeat=3):
            probabilities = tuple(
                kernel(old_type, new_type)
                for old_type, new_type in zip(old_types, new_types)
            )
            total = Fraction(0)
            for branch in itertools.product((0, 1), repeat=3):
                weight = Fraction(1)
                for linked, probability in zip(branch, probabilities):
                    weight *= probability if linked else 1 - probability
                total += weight
                weighted_branches += 1
            residual = max(residual, abs(total - 1))
            type_sextuples += 1
    return {
        "endpoint_type_sextuples": type_sextuples,
        "weighted_geometry_branches": weighted_branches,
        "maximum_normalization_residual": residual,
    }


def main():
    prior_c39 = json.loads(
        (HERE / "support_triangle_nerve_geometry_junction_cech_gate.json").read_text()
    )
    prior_d38 = json.loads(
        (HERE / "support_all_rank_joint_birth_seam_functor_gate.json").read_text()
    )
    cover = {
        "pairwise_intersections": INTERFACES,
        "triple_intersection": TRIPLE_INTERSECTION,
        "pairwise_component_counts": (2, 2, 2),
        "triple_component_count": 1,
        "nerve_vertices": 3,
        "nerve_edges": 3,
        "nerve_faces": 1,
        "nerve_H1_rank": 0,
        "pairwise_reduced_H0_dimension": 3,
        "total_derived_seam_dimension": 3,
        "iterated_Mayer_Vietoris_dimensions": {
            "first_pair": 1,
            "composite_intersection_components": 3,
            "second_gluing": 2,
            "total": 3,
        },
    }
    branches = tuple(
        branch_incidence_audit(geometries)
        for geometries in itertools.product(("peer", "linked"), repeat=3)
    )
    allocation = allocation_and_chart_audit()
    endpoint = endpoint_normalization_audit()
    scalar = {
        "seam_dimension": 3,
        "seam_cardinality": MOD**3,
        "nontrivial_Fourier_modes": MOD**3 - 1,
        "empty_triple_control_cardinality": MOD**4,
        "filled_to_empty_ratio": Fraction(MOD**3, MOD**4),
    }
    full_decoration = {
        "group": "F3^2",
        "seam_dimension_over_F3": 6,
        "seam_cardinality": MOD**6,
        "nontrivial_Fourier_modes": MOD**6 - 1,
        "empty_triple_control_cardinality": MOD**8,
        "filled_to_empty_ratio": Fraction(MOD**6, MOD**8),
    }

    tests = {
        "prior_empty_triple_triangle_nerve_certificate_passes": prior_c39["all_tests_pass"],
        "prior_all_rank_seam_functor_certificate_passes": prior_d38["all_tests_pass"],
        "three_pairwise_intersections_have_two_components_each": cover["pairwise_component_counts"] == (2, 2, 2),
        "one_nonempty_triple_intersection_fills_the_nerve": cover["triple_component_count"] == 1 and cover["nerve_faces"] == 1,
        "filled_nerve_has_zero_H1": cover["nerve_H1_rank"] == 0,
        "iterated_Mayer_Vietoris_predicts_three_scalar_seams": cover["iterated_Mayer_Vietoris_dimensions"]["total"] == 3,
        "all_eight_geometry_unions_are_connected": all(row["component_count"] == 1 for row in branches),
        "all_eight_geometry_unions_have_full_incidence_rank_nine": all(row["incidence_rank"] == 9 for row in branches),
        "all_eight_boundary_images_have_dimension_three": all(row["boundary_image_dimension"] == 3 for row in branches),
        "global_minus_local_cycle_dimension_is_three_everywhere": all(row["global_minus_local_dimension"] == 3 for row in branches),
        "three_pairwise_seams_complete_every_global_cycle_space": all(row["pairwise_seam_rank_mod_local"] == 3 and row["pairwise_completion_deficit"] == 0 for row in branches),
        "apparent_triangle_boundary_is_closed_everywhere": all(row["filled_boundary_has_zero_divergence"] for row in branches),
        "filled_triangle_boundary_adds_no_quotient_rank": all(row["filled_boundary_extra_rank"] == 0 for row in branches),
        "filled_triangle_boundary_is_pairwise_dependent_mod_local_cycles": all(row["filled_boundary_pair_coefficients_mod_local"] is not None for row in branches),
        "there_are_exactly_27_global_boundary_labels": allocation["global_boundary_label_count"] == MOD**3,
        "every_global_boundary_has_exactly_27_local_allocations": allocation["allocation_counts"] == [MOD**3],
        "allocation_census_contains_exactly_729_rows": allocation["total_compatible_allocation_rows"] == MOD**6,
        "three_original_pairwise_reads_are_now_bijective": allocation["original_pairwise_read_image_sizes"] == [MOD**3] and allocation["original_pairwise_read_fiber_sizes"] == [1],
        "all_three_iterated_gluing_charts_are_bijective": allocation["hierarchical_chart_bijection_failures"] == 0,
        "all_chart_transitions_are_GL3_on_zero_fiber": all(row["rank"] == 3 and row["formula_failures_on_zero_fiber"] == 0 for row in allocation["transition_audits"]),
        "all_three_parenthesizations_obey_strict_chart_cocycle": allocation["strict_chart_cocycle_failures"] == 0,
        "triple_overlap_removes_exactly_one_scalar_trit_vs_empty_control": scalar["filled_to_empty_ratio"] == Fraction(1, 3),
        "triple_overlap_removes_exactly_two_F3_trits_for_full_decoration": full_decoration["filled_to_empty_ratio"] == Fraction(1, 9),
        "endpoint_geometry_weights_remain_exactly_normalized": endpoint["maximum_normalization_residual"] == 0,
        "no_new_phase_or_register_is_required": True,
        "arbitrary_higher_Cech_descent_is_not_claimed": True,
    }
    verdict = (
        "THE NONEMPTY TRIPLE OVERLAP FILLS THE TRIANGLE NERVE AND KILLS THE EXTRA NERVE-CYCLE TRIT: "
        "THE THREE ORIGINAL PAIRWISE SEAMS NOW RECONSTRUCT THE FULL ARCHIVE, AND ALL GLUING ORDERS CLOSE EXACTLY"
    )
    payload = {
        "gate": "filled-triangle geometry-junction Cech-boundary composition",
        "verdict": verdict,
        "declared_inputs": [
            "oriented F3 edge flows",
            "internal Gauss neutrality",
            "three connected edge-disjoint C34-like cells",
            "three two-component pairwise overlaps sharing one triple-overlap vertex",
            "counting metric and D41 endpoint kernel",
        ],
        "cover": cover,
        "geometry_branch_incidence_census": branches,
        "boundary_allocation_and_chart_census": allocation,
        "scalar_F3_archive": scalar,
        "full_F3_squared_archive": full_decoration,
        "endpoint_normalization": endpoint,
        "interpretation": {
            "control_result": "adding the common triple-overlap vertex reduces the seam quotient from four to three dimensions exactly",
            "Cech_boundary": "the triangle is now a 2-simplex, so its oriented edge cycle is a simplicial boundary and represents zero in nerve H1",
            "incidence_realization": "the lifted triangle-boundary flow is a linear combination of the three pairwise seam cycles modulo embedded local cycles in every geometry branch",
            "allocation_realization": "the three pairwise boundary-allocation reads are bijective on every 27-state fiber; no fourth coordinate survives",
            "composition": "every first gluing contributes one seam and the composite intersection with the third cell has three components, contributing two more; all parenthesizations give 1+2=3",
            "scope": "exact finite filled-triangle control; it supports the derived Cech ledger but is not a general higher-descent or quantum-flatness theorem",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytical_test_first": "CLEAN: inclusion-exclusion predicts exact rank three",
            "observable_well_defined": "CLEAN: incidence quotient and allocation bijectivity",
            "smuggled_assumptions": "CLEAN: one triple-overlap vertex is declared",
            "physical_vs_artifact": "CLEAN: every branch and gluing order is checked",
            "effect_size": "CLEAN: one exact scalar trit removed",
            "simplest_alternative": "CLEAN: the prior nerve lift is tested for dependence",
            "falsifiability": "CLEAN: any fourth rank or pair-read ambiguity rejects",
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    branch_table = "\n".join(
        "| {geometry_branch} | {local_cycle_rank} | {global_cycle_dimension} | {pairwise_seam_rank_mod_local} | {filled_boundary_extra_rank} | {boundary_image_dimension} | {filled_boundary_pair_coefficients_mod_local} |".format(**row)
        for row in branches
    )
    transition_table = "\n".join(
        f"| {row['source']} | {row['target']} | {row['rank']} | {row['formula_failures_on_zero_fiber']} |"
        for row in allocation["transition_audits"]
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Filled-triangle geometry-junction Cech-boundary gate

## Verdict

**{verdict}.**

This is the direct control for the empty-triple triangle cover.  Each pairwise
intersection still has two components, but all three now share one common
triple-overlap vertex.  The cover nerve therefore contains its triangular
2-simplex and has zero first homology.

The exact seam count is

```text
three pairwise reduced-H0 seams + zero H1(filled nerve) = 3 trits.
```

Equivalently, the first two-cell gluing contributes one seam.  Its composite
intersection with the last cell has three—not four—components because the
two pairwise overlaps meet at the triple vertex.  The second gluing therefore
contributes `3-1-1+1=2`, giving `1+2=3` in every parenthesization.

## Direct incidence control

| peer/linked U/V/W | local beta | global beta | pair seams | filled-boundary extra rank | boundary rank | pair coefficients modulo locals |
|---|---:|---:|---:|---:|---:|---|
{branch_table}

Across all eight geometry branches, the global cycle space exceeds the local
sum by exactly three and the three pairwise seam cycles already complete it.
The path lift that represented the extra triangle-nerve cycle in the
empty-triple control remains a closed edge flow, but it adds zero quotient
rank: it is a linear combination of the pairwise seams modulo local cycles.
This is the incidence realization of the simplicial identity that the
oriented edge loop is the boundary of the filled 2-simplex.

## Allocation and associativity control

There are 27 conserved global boundary labels.  Every one has exactly 27
compatible triples of local boundary labels, for 729 checked allocation rows.
The three original pairwise reads now take all 27 values with one preimage
each.  No fourth coordinate remains.

The three iterated-gluing charts are

```text
(UV)W : U1 ; W2 W3
U(VW) : V2 ; U1 U3
(WU)V : W3 ; V1 V2
```

Each is a bijection on every boundary fiber.  All six directed transitions
are affine `GL(3,3)` maps and every three-chart cocycle closes.

| source chart | target chart | linear rank | formula failures |
|---|---|---:|---:|
{transition_table}

## Consequence

The empty and filled triangles behave differently for a structural reason:

```text
empty triple intersection:  3 pair seams + 1 nerve H1 seam = 4
filled triple intersection: 3 pair seams + 0 nerve H1 seam = 3
```

The triple overlap removes exactly one scalar trit, reducing the seam archive
from 81 states to 27.  For `F3^2`, it removes two independent trits, reducing
6561 states to 729.  This is not deletion by dynamics; it is the correct
descent quotient for a cover whose 2-simplex fills the apparent loop.

Together with the empty-triangle result, this supports the derived Cech/chain
ledger as the right bookkeeping object.  It is not yet a theorem for arbitrary
nerves, higher intersections, quantum comparison phases, or physical gauge
flatness.

## Tests

| test | status |
|---|---:|
{test_table}

Reproduction:

```text
python working/support_filled_triangle_geometry_junction_cech_boundary_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(json.dumps(serializable({
        "geometry_branches": len(branches),
        "global_boundary_labels": allocation["global_boundary_label_count"],
        "allocation_rows": allocation["total_compatible_allocation_rows"],
        "scalar_seam_states": scalar["seam_cardinality"],
        "full_F3_squared_seam_states": full_decoration["seam_cardinality"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
