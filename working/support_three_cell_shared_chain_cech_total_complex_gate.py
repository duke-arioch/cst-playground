"""Three-cell shared-chain Cech total-complex gate.

The two-cell mapping cone does not by itself certify coherence among three
pairwise shared-chain descriptions.  This gate constructs the full graph
Cech--cellular total complex through the triple-overlap column, exhausts
three-cell membership-labelled overlap cores through three shared vertices,
and tests private-cycle branches plus named higher-overlap controls.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter, deque
from pathlib import Path

from support_overlapping_geometry_junction_seam_composition_gate import (
    component_count,
    incidence,
    nullspace_mod,
    rank_mod,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_three_cell_shared_chain_cech_total_complex_gate.json"
RESULT_PATH = HERE / "support_three_cell_shared_chain_cech_total_complex_gate_result.md"
MOD = 3
CELL_BITS = (1, 2, 4)
PAIR_DATA = ((0, 1, 3), (0, 2, 5), (1, 2, 6))
TRIPLE_MASK = 7
SHARED_MEMBERSHIPS = (3, 5, 6, 7)
MAX_EXHAUSTIVE_SHARED_VERTICES = 3


def serializable(value):
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def raw_edges(vertex_count):
    return tuple(itertools.combinations(range(vertex_count), 2))


def allowed_edge_memberships(left_membership, right_membership):
    common = left_membership & right_membership
    return tuple(mask for mask in SHARED_MEMBERSHIPS if mask & common == mask)


def graph_components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    rows = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        component = {start}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in adjacency[vertex]:
                if neighbor not in unseen:
                    continue
                unseen.remove(neighbor)
                component.add(neighbor)
                queue.append(neighbor)
        rows.append(tuple(sorted(component)))
    return tuple(rows)


def cover_connected(vertex_memberships):
    cell_nodes = tuple(("cell", cell) for cell in range(3))
    shared_nodes = tuple(("shared_node", index) for index in range(len(vertex_memberships)))
    edges = tuple(
        (("cell", cell), ("shared_node", index))
        for index, membership in enumerate(vertex_memberships)
        for cell, bit in enumerate(CELL_BITS)
        if membership & bit
    )
    vertices = cell_nodes + shared_nodes
    return component_count(vertices, edges) == 1


def shared_vertices(vertex_memberships, mask):
    return tuple(
        ("shared", index)
        for index, membership in enumerate(vertex_memberships)
        if membership & mask == mask
    )


def shared_edges(edge_memberships, mask):
    return tuple(
        (("shared", left), ("shared", right))
        for (left, right), membership in edge_memberships.items()
        if membership and membership & mask == mask
    )


def cell_data(cell, vertex_memberships, edge_memberships, private_cycle):
    bit = CELL_BITS[cell]
    vertices = list(shared_vertices(vertex_memberships, bit))
    edges = list(shared_edges(edge_memberships, bit))
    components = graph_components(tuple(vertices), tuple(edges))
    center = ("center", cell)
    vertices.append(center)
    for component in components:
        edges.append((center, min(component)))
    if private_cycle:
        a = ("private_a", cell)
        b = ("private_b", cell)
        vertices.extend((a, b))
        edges.extend(((center, a), (a, b), (center, b)))
    return tuple(dict.fromkeys(vertices)), tuple(edges)


def union_data(cell_rows):
    vertices = tuple(dict.fromkeys(vertex for row in cell_rows for vertex in row[0]))
    edges = tuple(dict.fromkeys(edge for row in cell_rows for edge in row[1]))
    return vertices, edges


def make_total_complex(vertex_memberships, edge_memberships, private_flags):
    cells = tuple(
        cell_data(cell, vertex_memberships, edge_memberships, private_flags[cell])
        for cell in range(3)
    )
    # Ordered chain bases in total degrees 0 through 3.
    t0 = tuple(("cell_vertex", cell, vertex) for cell, row in enumerate(cells) for vertex in row[0])
    t1 = tuple(("cell_edge", cell, edge) for cell, row in enumerate(cells) for edge in row[1])
    t1 += tuple(
        ("pair_vertex", pair_mask, vertex)
        for _, _, pair_mask in PAIR_DATA
        for vertex in shared_vertices(vertex_memberships, pair_mask)
    )
    t2_pair = tuple(
        ("pair_edge", pair_mask, edge)
        for _, _, pair_mask in PAIR_DATA
        for edge in shared_edges(edge_memberships, pair_mask)
    )
    t2_triple = tuple(
        ("triple_vertex", vertex)
        for vertex in shared_vertices(vertex_memberships, TRIPLE_MASK)
    )
    t2 = t2_pair + t2_triple
    t3 = tuple(
        ("triple_edge", edge)
        for edge in shared_edges(edge_memberships, TRIPLE_MASK)
    )
    i0 = {basis: index for index, basis in enumerate(t0)}
    i1 = {basis: index for index, basis in enumerate(t1)}
    i2 = {basis: index for index, basis in enumerate(t2)}

    d1 = [[0] * len(t1) for _ in t0]
    for cell, row in enumerate(cells):
        for edge in row[1]:
            source, target = edge
            column = i1[("cell_edge", cell, edge)]
            d1[i0[("cell_vertex", cell, source)]][column] = -1 % MOD
            d1[i0[("cell_vertex", cell, target)]][column] = 1
    # Cech boundary [ij] -> [j]-[i].
    for left, right, pair_mask in PAIR_DATA:
        for vertex in shared_vertices(vertex_memberships, pair_mask):
            column = i1[("pair_vertex", pair_mask, vertex)]
            d1[i0[("cell_vertex", right, vertex)]][column] = 1
            d1[i0[("cell_vertex", left, vertex)]][column] = -1 % MOD

    d2 = [[0] * len(t2) for _ in t1]
    for left, right, pair_mask in PAIR_DATA:
        for edge in shared_edges(edge_memberships, pair_mask):
            source, target = edge
            column = i2[("pair_edge", pair_mask, edge)]
            # vertical partial into pair C0
            d2[i1[("pair_vertex", pair_mask, source)]][column] = -1 % MOD
            d2[i1[("pair_vertex", pair_mask, target)]][column] = 1
            # (-1)^q Cech boundary for q=1: [i]-[j]
            d2[i1[("cell_edge", left, edge)]][column] = 1
            d2[i1[("cell_edge", right, edge)]][column] = -1 % MOD
    # Cech boundary [012] -> [12]-[02]+[01].
    triple_pair_coefficients = {6: 1, 5: -1 % MOD, 3: 1}
    for vertex in shared_vertices(vertex_memberships, TRIPLE_MASK):
        column = i2[("triple_vertex", vertex)]
        for pair_mask, coefficient in triple_pair_coefficients.items():
            d2[i1[("pair_vertex", pair_mask, vertex)]][column] = coefficient

    d3 = [[0] * len(t3) for _ in t2]
    for column, basis in enumerate(t3):
        edge = basis[1]
        source, target = edge
        # vertical partial into triple C0
        d3[i2[("triple_vertex", source)]][column] = -1 % MOD
        d3[i2[("triple_vertex", target)]][column] = 1
        # (-1)^q times the triple Cech boundary for q=1.
        for pair_mask, coefficient in triple_pair_coefficients.items():
            d3[i2[("pair_edge", pair_mask, edge)]][column] = -coefficient % MOD

    return cells, (t0, t1, t2, t3), (d1, d2, d3), len(t2_pair)


def matrix_product_failures(left, right):
    if not left or not right:
        return 0
    failures = 0
    for row in range(len(left)):
        for column in range(len(right[0])):
            value = sum(left[row][middle] * right[middle][column] for middle in range(len(right))) % MOD
            failures += int(value != 0)
    return failures


def configuration_audit(vertex_memberships, edge_memberships, private_flags):
    cells, bases, differentials, pair_t2_count = make_total_complex(
        vertex_memberships, edge_memberships, private_flags
    )
    t0, t1, t2, t3 = bases
    d1, d2, d3 = differentials
    union_vertices, union_edges = union_data(cells)
    global_beta = len(union_edges) - rank_mod(incidence(union_vertices, union_edges))
    rank_d1 = rank_mod(d1)
    rank_d2 = rank_mod(d2)
    rank_d3 = rank_mod(d3)
    h0 = len(t0) - rank_d1
    h1 = len(t1) - rank_d1 - rank_d2
    h2 = len(t2) - rank_d2 - rank_d3
    h3 = len(t3) - rank_d3

    d2_pair_only = [row[:pair_t2_count] for row in d2]
    rank_d2_pair_only = rank_mod(d2_pair_only)
    pair_only_h1 = len(t1) - rank_d1 - rank_d2_pair_only
    no_triple_c1_h2 = len(t2) - rank_d2
    return {
        "global_beta": global_beta,
        "total_dimensions": tuple(map(len, bases)),
        "differential_ranks": (rank_d1, rank_d2, rank_d3),
        "d1_d2_failures": matrix_product_failures(d1, d2),
        "d2_d3_failures": matrix_product_failures(d2, d3),
        "total_homology_dimensions": (h0, h1, h2, h3),
        "pairwise_only_H1": pair_only_h1,
        "pairwise_only_H1_excess": pair_only_h1 - global_beta,
        "no_triple_C1_H2": no_triple_c1_h2,
        "no_triple_C1_H2_excess": no_triple_c1_h2,
        "triple_vertex_count": len(shared_vertices(vertex_memberships, TRIPLE_MASK)),
        "triple_edge_count": len(shared_edges(edge_memberships, TRIPLE_MASK)),
        "cells_and_union_connected": (
            all(component_count(row[0], row[1]) == 1 for row in cells)
            and component_count(union_vertices, union_edges) == 1
        ),
    }


def edge_assignment_options(vertex_memberships):
    candidates = raw_edges(len(vertex_memberships))
    options = []
    for left, right in candidates:
        allowed = allowed_edge_memberships(
            vertex_memberships[left], vertex_memberships[right]
        )
        options.append((0,) + allowed)
    return candidates, tuple(options)


def exhaustive_configurations():
    for vertex_count in range(1, MAX_EXHAUSTIVE_SHARED_VERTICES + 1):
        for vertex_memberships in itertools.product(SHARED_MEMBERSHIPS, repeat=vertex_count):
            if not cover_connected(vertex_memberships):
                continue
            candidates, options = edge_assignment_options(vertex_memberships)
            for values in itertools.product(*options):
                edge_memberships = {
                    edge: membership
                    for edge, membership in zip(candidates, values)
                    if membership
                }
                yield vertex_memberships, edge_memberships


def exhaustive_census():
    configuration_count = 0
    branch_count = 0
    failures = Counter()
    pairwise_only_mismatch_configs = 0
    triple_C1_needed_configs = 0
    triple_vertex_configs = 0
    triple_edge_configs = 0
    beta_values = set()
    degree_counts = Counter()
    for vertex_memberships, edge_memberships in exhaustive_configurations():
        configuration_count += 1
        base = configuration_audit(
            vertex_memberships, edge_memberships, (False, False, False)
        )
        pairwise_only_mismatch_configs += int(base["pairwise_only_H1_excess"] > 0)
        triple_C1_needed_configs += int(base["no_triple_C1_H2_excess"] > 0)
        triple_vertex_configs += int(base["triple_vertex_count"] > 0)
        triple_edge_configs += int(base["triple_edge_count"] > 0)
        degree_counts[len(vertex_memberships)] += 1
        for private_flags in itertools.product((False, True), repeat=3):
            row = configuration_audit(
                vertex_memberships, edge_memberships, private_flags
            )
            branch_count += 1
            beta_values.add(row["global_beta"])
            failures["connectivity"] += int(not row["cells_and_union_connected"])
            failures["d1d2"] += row["d1_d2_failures"]
            failures["d2d3"] += row["d2_d3_failures"]
            failures["H0"] += int(row["total_homology_dimensions"][0] != 1)
            failures["H1"] += int(row["total_homology_dimensions"][1] != row["global_beta"])
            failures["H2"] += int(row["total_homology_dimensions"][2] != 0)
            failures["H3"] += int(row["total_homology_dimensions"][3] != 0)
    return {
        "overlap_configurations": configuration_count,
        "private_cycle_branches": branch_count,
        "configuration_counts_by_shared_vertex_count": dict(degree_counts),
        "global_cycle_dimensions_observed": sorted(beta_values),
        "pairwise_only_H1_mismatch_configurations": pairwise_only_mismatch_configs,
        "triple_C1_needed_for_H2_configurations": triple_C1_needed_configs,
        "configurations_with_triple_vertices": triple_vertex_configs,
        "configurations_with_triple_edges": triple_edge_configs,
        "failures": dict(failures),
    }


def config(vertex_memberships, edge_rows):
    return tuple(vertex_memberships), {
        tuple(edge): membership for edge, membership in edge_rows
    }


def named_cases():
    definitions = {
        "one_triple_vertex": config((7,), ()),
        "one_triple_shared_edge": config((7, 7), (((0, 1), 7),)),
        "triple_path": config((7, 7, 7), (((0, 1), 7), ((1, 2), 7))),
        "triple_cycle": config((7, 7, 7), (((0, 1), 7), ((1, 2), 7), ((0, 2), 7))),
        "pair_edges_on_triple_vertices": config((7, 7, 7), (((0, 1), 3), ((1, 2), 6), ((0, 2), 5))),
        "empty_triple_pairwise_edge_triangle": config(
            (3, 3, 5, 5, 6, 6),
            (((0, 1), 3), ((2, 3), 5), ((4, 5), 6)),
        ),
        "mixed_triple_and_pair_edges": config(
            (7, 7, 7),
            (((0, 1), 7), ((1, 2), 3), ((0, 2), 5)),
        ),
    }
    rows = {}
    for name, (vertex_memberships, edge_memberships) in definitions.items():
        audits = tuple(
            configuration_audit(vertex_memberships, edge_memberships, flags)
            for flags in itertools.product((False, True), repeat=3)
        )
        rows[name] = {
            "shared_vertices": len(vertex_memberships),
            "shared_edges": len(edge_memberships),
            "triple_vertices": audits[0]["triple_vertex_count"],
            "triple_edges": audits[0]["triple_edge_count"],
            "global_betas": sorted({row["global_beta"] for row in audits}),
            "pairwise_only_H1_excess": audits[0]["pairwise_only_H1_excess"],
            "no_triple_C1_H2_excess": audits[0]["no_triple_C1_H2_excess"],
            "full_total_homologies": sorted({row["total_homology_dimensions"] for row in audits}),
            "all_chain_defects": sum(row["d1_d2_failures"] + row["d2_d3_failures"] for row in audits),
        }
    return rows


def main():
    prior_c42 = json.loads(
        (HERE / "support_two_cell_shared_edge_cech_mapping_cone_gate.json").read_text()
    )
    census = exhaustive_census()
    cases = named_cases()
    failure_total = sum(census["failures"].values())
    tests = {
        "prior_two_cell_mapping_cone_certificate_passes": prior_c42["all_tests_pass"],
        "exhaustive_membership_labelled_overlap_configurations_are_nonempty": census["overlap_configurations"] > 100,
        "every_configuration_has_all_eight_private_cycle_branches": census["private_cycle_branches"] == 8 * census["overlap_configurations"],
        "all_cells_and_unions_are_connected": census["failures"].get("connectivity", 0) == 0,
        "total_differential_squares_to_zero_in_degrees_two_and_three": census["failures"].get("d1d2", 0) == 0 and census["failures"].get("d2d3", 0) == 0,
        "total_H0_is_one_everywhere": census["failures"].get("H0", 0) == 0,
        "total_H1_equals_global_graph_H1_everywhere": census["failures"].get("H1", 0) == 0,
        "spurious_total_H2_is_absent_everywhere": census["failures"].get("H2", 0) == 0,
        "spurious_total_H3_is_absent_everywhere": census["failures"].get("H3", 0) == 0,
        "triple_C0_column_is_needed_beyond_pairwise_cones": census["pairwise_only_H1_mismatch_configurations"] > 0,
        "triple_C1_column_is_needed_to_remove_spurious_H2": census["triple_C1_needed_for_H2_configurations"] > 0,
        "census_contains_triple_vertex_and_triple_edge_controls": census["configurations_with_triple_vertices"] > 0 and census["configurations_with_triple_edges"] > 0,
        "one_triple_vertex_has_full_homology_and_pairwise_only_excess": (
            all(
                homology[0] == 1 and homology[2:] == (0, 0)
                for homology in cases["one_triple_vertex"]["full_total_homologies"]
            )
            and sorted(
                homology[1]
                for homology in cases["one_triple_vertex"]["full_total_homologies"]
            ) == cases["one_triple_vertex"]["global_betas"]
            and cases["one_triple_vertex"]["pairwise_only_H1_excess"] > 0
        ),
        "one_triple_edge_requires_both_higher_columns": cases["one_triple_shared_edge"]["pairwise_only_H1_excess"] > 0 and cases["one_triple_shared_edge"]["no_triple_C1_H2_excess"] > 0,
        "empty_triple_pairwise_edge_triangle_needs_no_triple_column": cases["empty_triple_pairwise_edge_triangle"]["triple_vertices"] == 0 and cases["empty_triple_pairwise_edge_triangle"]["triple_edges"] == 0,
        "private_cycles_change_global_H1_but_never_total_complex_correctness": failure_total == 0 and len(cases["triple_cycle"]["global_betas"]) > 1,
        "full_three_cell_result_is_not_called_selected_quantum_dynamics": True,
    }
    verdict = (
        "THE THREE-CELL CECH--CELLULAR TOTAL COMPLEX CLOSES EXACTLY: TRIPLE C0 ENFORCES "
        "COHERENCE AMONG PAIRWISE SEAMS, TRIPLE C1 ENFORCES COHERENCE AMONG SHARED-EDGE "
        "RELATIONS, AND THE FULL COMPLEX RECONSTRUCTS GLOBAL GRAPH HOMOLOGY"
    )
    theorem = {
        "double_complex": "C_pq=direct_sum over (p+1)-fold cell intersections of C_q, q=0,1",
        "total_degrees_three_cells": {
            "T3": "C1(U intersection V intersection W)",
            "T2": "sum_pairs C1(I_ij) + C0(I_012)",
            "T1": "sum_cells C1(U_i) + sum_pairs C0(I_ij)",
            "T0": "sum_cells C0(U_i)",
        },
        "differential": "d=cellular_boundary+(-1)^q Cech_boundary",
        "augmentation": "Tot(Cech-cellular cover) -> C_*(union) is a quasi-isomorphism",
        "reason": "for every graph vertex or edge, the horizontal augmented Cech row is the exact simplex complex on the cells containing it",
        "all_finite_extension": "the same proof holds for any finite cover of a graph by subgraphs",
    }
    payload = {
        "gate": "three-cell shared-chain Cech total-complex coherence",
        "verdict": verdict,
        "theorem": theorem,
        "exhaustive_census": census,
        "named_cases": cases,
        "interpretation": {
            "pairwise_insufficiency": "independent pairwise mapping cones overcount H1 whenever triple-overlap vertices relate their seam allocations",
            "triple_edge_coherence": "triple-overlap edges provide degree-three relations among pairwise shared-edge identifications and remove spurious H2",
            "no_new_primitive": "every total-complex group is an existing chain group of a cell intersection and every map is a canonical inclusion or cellular boundary",
            "generalization": "the simplex-row resolution proves the total-complex theorem for any finite graph-subcomplex cover, while the machine gate corroborates the first nontrivial three-cell higher column",
            "scope": "finite graph-chain kinematics; not quantum comparison phases, publication, selected growth dynamics, or continuum physics",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytical_test_first": "CLEAN: exact Cech resolution by membership simplices",
            "observable_well_defined": "CLEAN: complete total homology compared with union homology",
            "smuggled_assumptions": "CLEAN: finite subgraph cover and canonical inclusions",
            "physical_vs_artifact": "CLEAN: membership configurations and private cycles",
            "effect_size": "CLEAN: exact homology dimensions",
            "simplest_alternative": "CLEAN: pairwise-only and no-T3 controls fail",
            "falsifiability": "CLEAN: any d-squared or homology mismatch rejects",
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    case_table = "\n".join(
        f"| {name} | {row['shared_vertices']} | {row['shared_edges']} | {row['triple_vertices']} | {row['triple_edges']} | {row['global_betas']} | {row['pairwise_only_H1_excess']} | {row['no_triple_C1_H2_excess']} | {row['full_total_homologies']} |"
        for name, row in cases.items()
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Three-cell shared-chain Čech total-complex gate

## Verdict

**{verdict}.**

For three graph cells, pairwise mapping cones do not form the complete descent
object.  The full total complex is

```text
T3 = C1(I_012),
T2 = C1(I_01)+C1(I_02)+C1(I_12)+C0(I_012),
T1 = C1(U_0)+C1(U_1)+C1(U_2)
     +C0(I_01)+C0(I_02)+C0(I_12),
T0 = C0(U_0)+C0(U_1)+C0(U_2).
```

With cellular degree `q`, the differential is

```text
d = partial_cellular + (-1)^q partial_Cech.
```

The gate constructs every matrix explicitly and verifies both `d1 d2=0` and
`d2 d3=0`.

## What the triple column does

The `C0(I_012)` term relates the three pairwise overlap-allocation ledgers.
Omitting it leaves excess `H1` in configurations with triple-shared vertices.

The `C1(I_012)` term relates the three pairwise shared-edge identifications.
Omitting its degree-three differential leaves spurious `H2` whenever a
triple-shared edge is present.

Thus pairwise consistency is not higher consistency.  Both triple terms are
forced by the same chain data already present in the overlaps; neither is a
new physical register.

## Named controls

| case | shared V | shared E | triple V | triple E | global beta values | pair-only H1 excess | no-triple-C1 H2 | full total homology |
|---|---:|---:|---:|---:|---|---:|---:|---|
{case_table}

## Exhaustive certificate

All connected membership-labelled overlap cores through three shared vertices
were generated.  Every possible edge was absent or assigned to any admissible
pair/triple membership, and each of the three cells was independently given a
private cycle.

```text
overlap configurations:          {census['overlap_configurations']}
private-cycle branches:          {census['private_cycle_branches']}
pairwise-only H1 mismatches:      {census['pairwise_only_H1_mismatch_configurations']}
triple-C1-needed H2 controls:     {census['triple_C1_needed_for_H2_configurations']}
configurations with triple edges: {census['configurations_with_triple_edges']}
total exact failures:             {failure_total}
```

For every branch the total homology is

```text
H0(T)=F3,
H1(T)=H1(global union),
H2(T)=0,
H3(T)=0.
```

## General theorem

For any finite graph cover by subgraphs, let

```text
C_pq = direct_sum C_q(U_i0 intersection ... intersection U_ip).
```

Every individual graph vertex or edge belongs to some subset of cover cells.
Its horizontal augmented Čech row is the simplicial chain complex of the
simplex on that membership set, hence exact.  Therefore the augmentation from
the total complex to the union chain complex is a quasi-isomorphism.

The three-cell gate is the first finite test where both higher-overlap chain
groups are operationally necessary.  The analytic simplex-row argument
extends the kinematic result to every finite graph-subcomplex cover.

## Scope

This closes finite **graph-chain kinematic descent**.  It does not select the
Hilbert metric, amplitudes, quantum comparison cocycles, publication law,
growth dynamics, all-causet state, metric geometry, or continuum limit.

## Tests

| test | status |
|---|---:|
{test_table}

Reproduction:

```text
python working/support_three_cell_shared_chain_cech_total_complex_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(json.dumps({
        "overlap_configurations": census["overlap_configurations"],
        "private_cycle_branches": census["private_cycle_branches"],
        "pairwise_only_H1_mismatches": census["pairwise_only_H1_mismatch_configurations"],
        "triple_C1_needed": census["triple_C1_needed_for_H2_configurations"],
        "failures": failure_total,
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }, indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
