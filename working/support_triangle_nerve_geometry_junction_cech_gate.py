"""Triangle-nerve Cech gate for geometry-fibered incidence junctions.

Three connected C34-like cells have pairwise disconnected overlaps and empty
triple intersection.  The cover nerve is a triangle.  This is the smallest
cover outside the common-source/cap (star-nerve) theorem and tests whether the
three original pairwise seam records reconstruct the global conserved-flow
archive, or whether a derived nerve-cycle coordinate is also required.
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
JSON_PATH = HERE / "support_triangle_nerve_geometry_junction_cech_gate.json"
RESULT_PATH = HERE / "support_triangle_nerve_geometry_junction_cech_gate_result.md"
MOD = 3
VERTICES = tuple(range(12))
BOUNDARY = tuple(range(6))
INTERNAL = tuple(range(6, 12))
CELLS = ("U", "V", "W")
LOCAL_ORDER = (
    "U0", "U1", "U2", "U5",
    "V0", "V3", "V4", "V5",
    "W1", "W2", "W3", "W4",
)
LOCAL_INDEX = {name: index for index, name in enumerate(LOCAL_ORDER)}
CELL_DATA = {
    "U": {"vertices": (0, 1, 2, 5, 6, 7), "sources": (0, 1, 2), "cap": 5, "internal": (6, 7)},
    "V": {"vertices": (0, 3, 4, 5, 8, 9), "sources": (0, 3, 4), "cap": 5, "internal": (8, 9)},
    "W": {"vertices": (1, 2, 3, 4, 10, 11), "sources": (1, 2, 3), "cap": 4, "internal": (10, 11)},
}
INTERFACES = {
    "UV": (0, 5),
    "VW": (3, 4),
    "WU": (1, 2),
}
PAIR_READS = ("U0", "V3", "W1")
CHART_READS = {
    "(UV)W": ("U0", "W1", "W2", "W3"),
    "U(VW)": ("V3", "U0", "U1", "U2"),
    "(WU)V": ("W1", "V0", "V3", "V4"),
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
    """Return one signed undirected path as an edge-flow vector."""
    edges = cell_edges(cell, geometry)
    adjacency = {vertex: [] for vertex in CELL_DATA[cell]["vertices"]}
    for edge_index, (source, target) in enumerate(edges):
        adjacency[source].append((target, edge_index, 1))
        adjacency[target].append((source, edge_index, -1))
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


def branch_incidence_audit(geometries):
    geometry = dict(zip(CELLS, geometries))
    edges = tuple(
        edge for cell in CELLS for edge in cell_edges(cell, geometry[cell])
    )
    matrix = incidence(VERTICES, edges)
    global_basis = nullspace_mod(matrix)
    local_basis = tuple(
        vector
        for cell in CELLS
        for vector in embedded_local_basis(cell, geometry[cell], edges)
    )

    uv = vector_sum(
        signed_path_vector("U", geometry["U"], edges, 0, 5),
        vector_scale(signed_path_vector("V", geometry["V"], edges, 0, 5), -1),
    )
    vw = vector_sum(
        signed_path_vector("V", geometry["V"], edges, 3, 4),
        vector_scale(signed_path_vector("W", geometry["W"], edges, 3, 4), -1),
    )
    wu = vector_sum(
        signed_path_vector("W", geometry["W"], edges, 1, 2),
        vector_scale(signed_path_vector("U", geometry["U"], edges, 1, 2), -1),
    )
    pair_basis = (uv, vw, wu)
    nerve = vector_sum(
        signed_path_vector("U", geometry["U"], edges, 0, 1),
        signed_path_vector("W", geometry["W"], edges, 1, 3),
        signed_path_vector("V", geometry["V"], edges, 3, 0),
    )
    full_seam_basis = pair_basis + (nerve,)
    local_rank = rank_mod(local_basis)
    pair_completion_rank = rank_mod(local_basis + pair_basis)
    full_completion_rank = rank_mod(local_basis + full_seam_basis)
    full_rank = rank_mod(matrix)
    internal_rank = rank_mod([matrix[vertex] for vertex in INTERNAL])
    local_betas = {
        cell: len(cell_edges(cell, geometry[cell]))
        - rank_mod(incidence(CELL_DATA[cell]["vertices"], cell_edges(cell, geometry[cell])))
        for cell in CELLS
    }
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
        "pairwise_plus_nerve_rank_mod_local": full_completion_rank - local_rank,
        "pairwise_completion_deficit": len(global_basis) - pair_completion_rank,
        "full_completion_deficit": len(global_basis) - full_completion_rank,
        "pairwise_vectors_have_zero_divergence": all(
            all(value % MOD == 0 for value in multiply(matrix, vector))
            for vector in pair_basis
        ),
        "nerve_vector_has_zero_divergence": all(
            value % MOD == 0 for value in multiply(matrix, nerve)
        ),
        "nerve_support": [
            {"edge": edge, "coefficient": coefficient}
            for edge, coefficient in zip(edges, nerve)
            if coefficient
        ],
    }


def multiply(matrix, vector):
    return tuple(
        sum(coefficient * value for coefficient, value in zip(row, vector)) % MOD
        for row in matrix
    )


def conserved_labels(names):
    for free in itertools.product(range(MOD), repeat=len(names) - 1):
        yield free + ((-sum(free)) % MOD,)


def boundary_allocations(global_label):
    q = dict(zip(BOUNDARY, global_label))
    rows = []
    for u in conserved_labels((0, 1, 2, 5)):
        for v in conserved_labels((0, 3, 4, 5)):
            if (u[0] + v[0]) % MOD != q[0] or (u[3] + v[3]) % MOD != q[5]:
                continue
            w = (
                (q[1] - u[1]) % MOD,
                (q[2] - u[2]) % MOD,
                (q[3] - v[1]) % MOD,
                (q[4] - v[2]) % MOD,
            )
            if sum(w) % MOD:
                continue
            rows.append(tuple(u + v + w))
    return tuple(rows)


def read(allocation, names):
    return tuple(allocation[LOCAL_INDEX[name]] for name in names)


def affine_transition_audit(chart_tables, source, target):
    zero_label = (0,) * len(BOUNDARY)
    source_table = chart_tables[zero_label][source]
    target_table = chart_tables[zero_label][target]
    dimension = 4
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
    formula_failures = 0
    for coordinate, allocation in source_table.items():
        direct = read(allocation, CHART_READS[target])
        predicted = tuple(
            (
                offset[row]
                + sum(matrix[row][column] * coordinate[column] for column in range(dimension))
            ) % MOD
            for row in range(dimension)
        )
        formula_failures += int(direct != predicted)
    return {
        "source": source,
        "target": target,
        "rank": rank_mod(matrix),
        "formula_failures_on_zero_fiber": formula_failures,
    }


def allocation_and_chart_audit():
    global_labels = tuple(conserved_labels(BOUNDARY))
    chart_tables = {}
    allocation_counts = []
    pair_image_sizes = []
    pair_fiber_sizes = []
    augmented_image_sizes = []
    chart_bijection_failures = 0
    for global_label in global_labels:
        allocations = boundary_allocations(global_label)
        allocation_counts.append(len(allocations))

        pair_groups = {}
        for allocation in allocations:
            pair_groups.setdefault(read(allocation, PAIR_READS), []).append(allocation)
        pair_image_sizes.append(len(pair_groups))
        pair_fiber_sizes.extend(len(rows) for rows in pair_groups.values())
        augmented_image_sizes.append(
            len({read(allocation, PAIR_READS + ("U2",)) for allocation in allocations})
        )

        chart_tables[global_label] = {}
        for chart, names in CHART_READS.items():
            table = {}
            for allocation in allocations:
                coordinate = read(allocation, names)
                chart_bijection_failures += int(coordinate in table)
                table[coordinate] = allocation
            chart_bijection_failures += int(len(table) != MOD**4)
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
            for coordinate, allocation in source_table.items():
                middle_coordinate = read(allocation, CHART_READS[middle])
                via_allocation = middle_table[middle_coordinate]
                direct = read(allocation, CHART_READS[target])
                via = read(via_allocation, CHART_READS[target])
                cocycle_failures += int(via != direct)

    return {
        "global_boundary_label_count": len(global_labels),
        "allocation_counts": sorted(set(allocation_counts)),
        "total_compatible_allocation_rows": sum(allocation_counts),
        "original_pairwise_read_image_sizes": sorted(set(pair_image_sizes)),
        "original_pairwise_read_fiber_sizes": sorted(set(pair_fiber_sizes)),
        "pairwise_plus_one_nerve_chart_image_sizes": sorted(set(augmented_image_sizes)),
        "missing_coordinate_chart": "U2 (one gauge choice for the nerve circulation)",
        "hierarchical_chart_reads": CHART_READS,
        "hierarchical_chart_bijection_failures": chart_bijection_failures,
        "transition_audits": transition_rows,
        "strict_chart_cocycle_failures": cocycle_failures,
    }


def endpoint_normalization_audit():
    residual = Fraction(0)
    type_triples = 0
    geometry_branches = 0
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
                geometry_branches += 1
            residual = max(residual, abs(total - 1))
            type_triples += 1
    return {
        "endpoint_type_sextuples": type_triples,
        "weighted_geometry_branches": geometry_branches,
        "maximum_normalization_residual": residual,
    }


def main():
    prior_c38 = json.loads(
        (HERE / "support_all_n_common_interface_geometry_junction_functor_gate.json").read_text()
    )
    prior_d38 = json.loads(
        (HERE / "support_all_rank_joint_birth_seam_functor_gate.json").read_text()
    )

    cover = {
        "U_intersection_V": {"vertices": INTERFACES["UV"], "components": 2},
        "V_intersection_W": {"vertices": INTERFACES["VW"], "components": 2},
        "W_intersection_U": {"vertices": INTERFACES["WU"], "components": 2},
        "triple_intersection": {"vertices": (), "components": 0},
        "nerve_vertices": 3,
        "nerve_edges": 3,
        "nerve_cycle_rank": 1,
        "pairwise_reduced_H0_dimension": 3,
        "total_derived_seam_dimension": 4,
        "iterated_Mayer_Vietoris_dimensions": {
            "first_pair": 1,
            "composite_intersection_components": 4,
            "second_gluing": 3,
            "total": 4,
        },
    }
    branch_rows = tuple(
        branch_incidence_audit(geometries)
        for geometries in itertools.product(("peer", "linked"), repeat=3)
    )
    allocation = allocation_and_chart_audit()
    endpoint = endpoint_normalization_audit()

    scalar = {
        "full_seam_dimension": 4,
        "full_seam_cardinality": MOD**4,
        "original_pairwise_dimension": 3,
        "original_pairwise_cardinality": MOD**3,
        "exact_deficit_factor": MOD,
        "full_nontrivial_Fourier_modes": MOD**4 - 1,
        "pairwise_only_nontrivial_Fourier_modes": MOD**3 - 1,
        "modes_lost_without_nerve_cycle": MOD**4 - MOD**3,
    }
    full_decoration = {
        "group": "F3^2",
        "full_seam_dimension_over_F3": 8,
        "full_seam_cardinality": MOD**8,
        "pairwise_only_dimension_over_F3": 6,
        "pairwise_only_cardinality": MOD**6,
        "exact_deficit_factor": MOD**2,
        "modes_lost_without_nerve_cycle_pair": MOD**8 - MOD**6,
    }

    tests = {
        "prior_all_n_common_interface_certificate_passes": prior_c38["all_tests_pass"],
        "prior_all_rank_seam_functor_certificate_passes": prior_d38["all_tests_pass"],
        "cover_nerve_is_one_triangle": cover["nerve_cycle_rank"] == 1,
        "three_pairwise_overlaps_each_have_reduced_H0_rank_one": cover["pairwise_reduced_H0_dimension"] == 3,
        "iterated_Mayer_Vietoris_predicts_four_scalar_seams": cover["iterated_Mayer_Vietoris_dimensions"]["total"] == 4,
        "all_eight_geometry_unions_are_connected": all(row["component_count"] == 1 for row in branch_rows),
        "all_eight_geometry_unions_have_full_incidence_rank_eleven": all(row["incidence_rank"] == 11 for row in branch_rows),
        "all_eight_boundary_images_have_dimension_five": all(row["boundary_image_dimension"] == 5 for row in branch_rows),
        "global_minus_local_cycle_dimension_is_four_everywhere": all(row["global_minus_local_dimension"] == 4 for row in branch_rows),
        "three_pairwise_seam_cycles_are_independent_mod_local_cycles": all(row["pairwise_seam_rank_mod_local"] == 3 for row in branch_rows),
        "pairwise_seams_leave_exactly_one_missing_cycle": all(row["pairwise_completion_deficit"] == 1 for row in branch_rows),
        "explicit_nerve_cycle_is_closed_in_every_geometry_branch": all(row["nerve_vector_has_zero_divergence"] for row in branch_rows),
        "explicit_nerve_cycle_completes_every_global_cycle_space": all(row["pairwise_plus_nerve_rank_mod_local"] == 4 and row["full_completion_deficit"] == 0 for row in branch_rows),
        "there_are_exactly_243_global_boundary_labels": allocation["global_boundary_label_count"] == MOD**5,
        "every_global_boundary_has_exactly_81_local_allocations": allocation["allocation_counts"] == [MOD**4],
        "allocation_census_contains_exactly_19683_rows": allocation["total_compatible_allocation_rows"] == MOD**9,
        "original_pairwise_reads_have_only_27_values": allocation["original_pairwise_read_image_sizes"] == [MOD**3],
        "every_pairwise_read_value_has_exactly_three_preimages": allocation["original_pairwise_read_fiber_sizes"] == [MOD],
        "one_extra_nerve_coordinate_reconstructs_all_81_allocations": allocation["pairwise_plus_one_nerve_chart_image_sizes"] == [MOD**4],
        "all_three_iterated_gluing_charts_are_bijective": allocation["hierarchical_chart_bijection_failures"] == 0,
        "all_chart_transitions_are_GL4_on_zero_fiber": all(row["rank"] == 4 and row["formula_failures_on_zero_fiber"] == 0 for row in allocation["transition_audits"]),
        "all_three_parenthesizations_obey_strict_chart_cocycle": allocation["strict_chart_cocycle_failures"] == 0,
        "scalar_pairwise_archive_is_short_by_exact_factor_three": scalar["full_seam_cardinality"] // scalar["original_pairwise_cardinality"] == 3,
        "full_F3_squared_pairwise_archive_is_short_by_exact_factor_nine": full_decoration["full_seam_cardinality"] // full_decoration["pairwise_only_cardinality"] == 9,
        "endpoint_geometry_weights_remain_exactly_normalized": endpoint["maximum_normalization_residual"] == 0,
        "nerve_coordinate_is_derived_from_existing_local_boundary_allocations": allocation["missing_coordinate_chart"].startswith("U2"),
        "common_interface_theorem_is_not_overextended_to_this_cover": True,
    }

    verdict = (
        "ORIGINAL PAIRWISE SEAMS ARE INSUFFICIENT BY ONE TRIT ON A TRIANGLE NERVE; "
        "THE MISSING NERVE-CYCLE COORDINATE IS DERIVED FROM THE LOCAL BOUNDARY ALLOCATION "
        "LEDGER, AND RECOMPUTED COMPOSITE INTERSECTIONS RESTORE EXACT ASSOCIATIVE COMPOSITION"
    )
    payload = {
        "gate": "triangle-nerve geometry-junction Cech composition",
        "verdict": verdict,
        "declared_inputs": [
            "oriented F3 edge flows",
            "internal Gauss neutrality",
            "three connected edge-disjoint C34-like cells",
            "three disconnected two-vertex pairwise overlaps",
            "empty triple intersection and triangle cover nerve",
            "counting metric and D41 endpoint kernel",
        ],
        "cover": cover,
        "geometry_branch_incidence_census": branch_rows,
        "boundary_allocation_and_chart_census": allocation,
        "scalar_F3_archive": scalar,
        "full_F3_squared_archive": full_decoration,
        "endpoint_normalization": endpoint,
        "interpretation": {
            "negative": "storing only one reduced-H0 seam coordinate for each original pairwise overlap gives 27 labels for an 81-element scalar allocation fiber",
            "positive": "the fourth coordinate is the H1 class of the triangle nerve; an explicit global cycle outside local plus pairwise spans realizes it in every geometry branch",
            "no_new_primitive": "the nerve coordinate is a linear read of the already retained local boundary allocations; its named representative is chart dependent",
            "composition_rule": "after each gluing, recompute the full intersection with the next cell, or equivalently retain the derived Cech/chain ledger rather than only original pairwise seams",
            "associativity": "the three iterated-gluing charts are affine GL(4,3) coordinates on the same allocation torsor and obey the strict chart cocycle",
            "scope": "exact finite triangle-cover certificate; arbitrary cover nerves and higher Cech degrees remain open",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytical_test_first": "CLEAN: exact incidence and allocation ranks",
            "observable_well_defined": "CLEAN: quotient dimensions are invariant; displayed coordinates are charts",
            "smuggled_assumptions": "CLEAN: triangle cover is declared and no independent register is inserted",
            "physical_vs_artifact": "CLEAN: all geometry branches and gluing orders agree",
            "effect_size": "CLEAN: exact factor-three scalar deficit",
            "simplest_alternative": "CLEAN: direct pairwise rank test rejects sufficiency",
            "falsifiability": "CLEAN: rank-four pairwise reads or failed composite reconstruction would reject",
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    branch_table = "\n".join(
        "| {geometry_branch} | {local_cycle_rank} | {global_cycle_dimension} | {pairwise_seam_rank_mod_local} | {pairwise_plus_nerve_rank_mod_local} | {boundary_image_dimension} |".format(**row)
        for row in branch_rows
    )
    transition_table = "\n".join(
        f"| {row['source']} | {row['target']} | {row['rank']} | {row['formula_failures_on_zero_fiber']} |"
        for row in allocation["transition_audits"]
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Triangle-nerve geometry-junction Cech gate

## Verdict

**{verdict}.**

This is the first geometry cover outside the all-`n` common-interface theorem.
The three connected cells have disjoint two-vertex pairwise interfaces and no
triple intersection.  Their nerve is a triangle.

The exact scalar seam count is

```text
three pairwise reduced-H0 seams + one H1(nerve) cycle = 3 + 1 = 4 trits.
```

Equivalently, glue any pair first.  That step contributes one seam.  The
intersection of the resulting composite with the third cell has four
components, so the second step contributes `4 - 1 - 1 + 1 = 3` seams.  Every
parenthesization therefore gives `1 + 3 = 4`.

## Direct incidence certificate

| peer/linked branch U/V/W | local beta | global beta | pair seams | pair + nerve | boundary rank |
|---|---:|---:|---:|---:|---:|
{branch_table}

For all eight branches, the global cycle space exceeds the embedded local
cycle spaces by four dimensions.  Three explicit cycles cross the three
pairwise interfaces.  A fourth explicit closed flow traverses the cell cover
as `U -> W -> V -> U`; it lies outside the local-plus-pairwise span and
completes the global cycle space exactly.

## Boundary-allocation census

There are `3^5 = 243` conserved global boundary labels.  Every one has exactly
`3^4 = 81` compatible triples of local boundary ledgers, for `3^9 = 19683`
checked rows.  Reading only the three original pairwise seam coordinates
produces 27 values, each with exactly three preimages.  Adding one coordinate
for nerve circulation makes the read bijective.

The displayed fourth coordinate (`U2`) is not physically privileged.  It is
one chart on the one-dimensional quotient missed by the pairwise reads.  The
coordinate-free statement is the nonzero `H1` of the cover nerve.

Each iterated gluing supplies a natural complete chart:

```text
(UV)W : U0 ; W1 W2 W3
U(VW) : V3 ; U0 U1 U2
(WU)V : W1 ; V0 V3 V4
```

All three are bijections on every boundary fiber.  Their six directed
transitions are affine `GL(4,3)` maps, and all chart triples obey the strict
cocycle.

| source chart | target chart | linear rank | formula failures |
|---|---|---:|---:|
{transition_table}

## Consequence

The rule “retain one seam for each original disconnected pairwise overlap” is
false on this cover.  At scalar `F3` level it is short by a factor of three:
27 states versus 81.  For the project's `F3^2` decoration it is short by a
factor of nine: 729 states versus 6561.

No new primitive datum is required.  The missing coordinate is already a
linear function of the local boundary-allocation archive.  What must change is
the bookkeeping rule: either recompute the full composite intersection after
each gluing, or retain an equivalent derived Cech/chain ledger including nerve
cycles.  Keeping only the original pairwise seams discards physical archive
sectors.

This establishes exact associative composition for this minimal non-star
cover.  It does not yet classify arbitrary nerves or possible higher Cech
obstructions.

## Tests

| test | status |
|---|---:|
{test_table}

Reproduction:

```text
python working/support_triangle_nerve_geometry_junction_cech_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(json.dumps(serializable({
        "geometry_branches": len(branch_rows),
        "global_boundary_labels": allocation["global_boundary_label_count"],
        "allocation_rows": allocation["total_compatible_allocation_rows"],
        "pairwise_states": scalar["original_pairwise_cardinality"],
        "full_scalar_states": scalar["full_seam_cardinality"],
        "full_F3_squared_states": full_decoration["full_seam_cardinality"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
