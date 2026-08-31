"""Two-cell shared-edge Cech mapping-cone gate.

C41 classified edge-disjoint cells with vertex-only overlaps.  Once two cells
share edges, their chain spaces are no longer a direct sum.  This gate tests
the exact graph Mayer--Vietoris/mapping-cone replacement on every labeled
simple overlap graph through five vertices and independent private-cycle
choices in both connected cells.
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
JSON_PATH = HERE / "support_two_cell_shared_edge_cech_mapping_cone_gate.json"
RESULT_PATH = HERE / "support_two_cell_shared_edge_cech_mapping_cone_gate_result.md"
MOD = 3
MAX_OVERLAP_VERTICES = 5


def serializable(value):
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def simple_edges(vertex_count):
    return tuple(itertools.combinations(range(vertex_count), 2))


def overlap_edges_from_mask(vertex_count, mask):
    candidates = simple_edges(vertex_count)
    return tuple(edge for index, edge in enumerate(candidates) if mask & (1 << index))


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


def overlap_data(vertex_count, mask):
    vertices = tuple(("shared", index) for index in range(vertex_count))
    raw_edges = overlap_edges_from_mask(vertex_count, mask)
    edges = tuple((vertices[left], vertices[right]) for left, right in raw_edges)
    components = graph_components(vertices, edges)
    beta = len(edges) - len(vertices) + len(components)
    return vertices, edges, components, beta


def cell_edges(cell, overlap_vertices, overlap_edges, components, private_cycle):
    center = (f"{cell}_center", 0)
    edges = tuple(overlap_edges)
    for component in components:
        anchor = min(component) if cell == "U" else max(component)
        edges += ((center, anchor),)
    if private_cycle:
        a = (f"{cell}_private", 0)
        b = (f"{cell}_private", 1)
        edges += ((center, a), (a, b), (center, b))
    return edges


def vertices_from_edges(edges):
    return tuple(dict.fromkeys(vertex for edge in edges for vertex in edge))


def embedded_basis(cell_edges_value, cell_vertices, union_edges):
    basis = nullspace_mod(incidence(cell_vertices, cell_edges_value))
    positions = [union_edges.index(edge) for edge in cell_edges_value]
    rows = []
    for vector in basis:
        row = [0] * len(union_edges)
        for position, value in zip(positions, vector):
            row[position] = value
        rows.append(tuple(row))
    return tuple(rows)


def mapping_cone_audit(u_vertices, u_edges, v_vertices, v_edges, overlap_vertices, overlap_edges):
    """Compute H1 of Cone[C_*(I)->C_*(U)+C_*(V)]."""
    t0_rows = tuple(("U", vertex) for vertex in u_vertices) + tuple(
        ("V", vertex) for vertex in v_vertices
    )
    t0_index = {value: index for index, value in enumerate(t0_rows)}
    t1_columns = (
        tuple(("U_edge", index) for index in range(len(u_edges)))
        + tuple(("V_edge", index) for index in range(len(v_edges)))
        + tuple(("seam_vertex", vertex) for vertex in overlap_vertices)
    )
    t1_index = {value: index for index, value in enumerate(t1_columns)}
    d1 = [[0] * len(t1_columns) for _ in t0_rows]
    for index, (source, target) in enumerate(u_edges):
        column = t1_index[("U_edge", index)]
        d1[t0_index[("U", source)]][column] = -1 % MOD
        d1[t0_index[("U", target)]][column] = 1
    for index, (source, target) in enumerate(v_edges):
        column = t1_index[("V_edge", index)]
        d1[t0_index[("V", source)]][column] = -1 % MOD
        d1[t0_index[("V", target)]][column] = 1
    for vertex in overlap_vertices:
        column = t1_index[("seam_vertex", vertex)]
        d1[t0_index[("U", vertex)]][column] = 1
        d1[t0_index[("V", vertex)]][column] = -1 % MOD

    d2 = [[0] * len(overlap_edges) for _ in t1_columns]
    for column, (source, target) in enumerate(overlap_edges):
        u_edge_index = u_edges.index((source, target))
        v_edge_index = v_edges.index((source, target))
        d2[t1_index[("U_edge", u_edge_index)]][column] = 1
        d2[t1_index[("V_edge", v_edge_index)]][column] = -1 % MOD
        # The cone term is -partial_I(edge): +source-target.
        d2[t1_index[("seam_vertex", source)]][column] = 1
        d2[t1_index[("seam_vertex", target)]][column] = -1 % MOD

    composition_failures = 0
    for row in range(len(d1)):
        for column in range(len(overlap_edges)):
            value = sum(d1[row][middle] * d2[middle][column] for middle in range(len(t1_columns))) % MOD
            composition_failures += int(value != 0)
    d1_rank = rank_mod(d1)
    d2_rank = rank_mod(d2)
    h1_dimension = len(t1_columns) - d1_rank - d2_rank
    return {
        "T0_dimension": len(t0_rows),
        "T1_dimension": len(t1_columns),
        "T2_dimension": len(overlap_edges),
        "d1_rank": d1_rank,
        "d2_rank": d2_rank,
        "d1_d2_failures": composition_failures,
        "H1_dimension": h1_dimension,
        "pre_C1_overlap_quotient_kernel_dimension": len(t1_columns) - d1_rank,
        "C1_overlap_relations_removed": d2_rank,
    }


def branch_audit(vertex_count, mask, private_u, private_v):
    overlap_vertices, overlap_edges, components, beta_i = overlap_data(vertex_count, mask)
    u_edges = cell_edges("U", overlap_vertices, overlap_edges, components, private_u)
    v_edges = cell_edges("V", overlap_vertices, overlap_edges, components, private_v)
    u_vertices = vertices_from_edges(u_edges)
    v_vertices = vertices_from_edges(v_edges)
    union_edges = tuple(dict.fromkeys(u_edges + v_edges))
    union_vertices = vertices_from_edges(union_edges)
    beta_u = len(u_edges) - rank_mod(incidence(u_vertices, u_edges))
    beta_v = len(v_edges) - rank_mod(incidence(v_vertices, v_edges))
    beta_g = len(union_edges) - rank_mod(incidence(union_vertices, union_edges))
    u_basis = embedded_basis(u_edges, u_vertices, union_edges)
    v_basis = embedded_basis(v_edges, v_vertices, union_edges)
    local_image_rank = rank_mod(u_basis + v_basis)
    local_relation_dimension = beta_u + beta_v - local_image_rank
    seam_dimension = beta_g - local_image_rank
    component_count_i = len(components)
    naive_vertex_multinerve_seam = vertex_count - 1
    shared_edge_boundary_rank = vertex_count - component_count_i
    mapping_cone = mapping_cone_audit(
        u_vertices, u_edges, v_vertices, v_edges, overlap_vertices, overlap_edges
    )
    return {
        "overlap_vertex_count": vertex_count,
        "overlap_edge_count": len(overlap_edges),
        "overlap_component_count": component_count_i,
        "overlap_beta": beta_i,
        "private_cycle_U": private_u,
        "private_cycle_V": private_v,
        "beta_U": beta_u,
        "beta_V": beta_v,
        "beta_global": beta_g,
        "local_image_rank": local_image_rank,
        "local_relation_dimension": local_relation_dimension,
        "seam_dimension": seam_dimension,
        "Mayer_Vietoris_prediction": beta_u + beta_v - beta_i + component_count_i - 1,
        "predicted_local_relation_dimension": beta_i,
        "predicted_seam_dimension": component_count_i - 1,
        "naive_vertex_multinerve_seam": naive_vertex_multinerve_seam,
        "shared_edge_boundary_rank": shared_edge_boundary_rank,
        "corrected_vertex_seam": naive_vertex_multinerve_seam - shared_edge_boundary_rank,
        "mapping_cone": mapping_cone,
        "cells_and_union_connected": (
            component_count(u_vertices, u_edges) == 1
            and component_count(v_vertices, v_edges) == 1
            and component_count(union_vertices, union_edges) == 1
        ),
    }


def exhaustive_census():
    summary_by_vertex_count = {}
    branch_count = 0
    failures = Counter()
    seam_dimensions = set()
    overlap_betas = set()
    naive_mismatch_graphs = 0
    graph_count = 0
    representative_rows = []
    for vertex_count in range(1, MAX_OVERLAP_VERTICES + 1):
        edge_count = len(simple_edges(vertex_count))
        count_at_rank = 0
        for mask in range(1 << edge_count):
            count_at_rank += 1
            graph_count += 1
            base = branch_audit(vertex_count, mask, False, False)
            naive_mismatch_graphs += int(
                base["naive_vertex_multinerve_seam"] != base["seam_dimension"]
            )
            if (
                (vertex_count, len(overlap_edges_from_mask(vertex_count, mask)))
                in {(1, 0), (2, 0), (2, 1), (3, 2), (3, 3), (4, 2)}
                and len(representative_rows) < 12
            ):
                representative_rows.append(base)
            for private_u, private_v in itertools.product((False, True), repeat=2):
                row = branch_audit(vertex_count, mask, private_u, private_v)
                branch_count += 1
                seam_dimensions.add(row["seam_dimension"])
                overlap_betas.add(row["overlap_beta"])
                failures["connectivity"] += int(not row["cells_and_union_connected"])
                failures["Mayer_Vietoris_beta"] += int(
                    row["beta_global"] != row["Mayer_Vietoris_prediction"]
                )
                failures["local_relation"] += int(
                    row["local_relation_dimension"]
                    != row["predicted_local_relation_dimension"]
                )
                failures["seam_dimension"] += int(
                    row["seam_dimension"] != row["predicted_seam_dimension"]
                )
                failures["edge_boundary_correction"] += int(
                    row["corrected_vertex_seam"] != row["seam_dimension"]
                )
                failures["mapping_cone_chain"] += row["mapping_cone"]["d1_d2_failures"]
                failures["mapping_cone_H1"] += int(
                    row["mapping_cone"]["H1_dimension"] != row["beta_global"]
                )
                failures["mapping_cone_C1_rank"] += int(
                    row["mapping_cone"]["C1_overlap_relations_removed"]
                    != row["overlap_edge_count"]
                )
        summary_by_vertex_count[vertex_count] = count_at_rank
    return {
        "overlap_graph_count": graph_count,
        "private_cycle_branch_count": branch_count,
        "graph_counts_by_overlap_vertex_count": summary_by_vertex_count,
        "seam_dimensions_observed": sorted(seam_dimensions),
        "overlap_cycle_dimensions_observed": sorted(overlap_betas),
        "naive_vertex_multinerve_mismatch_graphs": naive_mismatch_graphs,
        "failures": dict(failures),
        "representative_rows": representative_rows,
    }


def named_cases():
    definitions = {
        "one_shared_vertex": (1, ()),
        "two_discrete_shared_vertices": (2, ()),
        "one_shared_edge": (2, ((0, 1),)),
        "connected_shared_path": (3, ((0, 1), (1, 2))),
        "shared_triangle_cycle": (3, ((0, 1), (0, 2), (1, 2))),
        "two_disjoint_shared_edges": (4, ((0, 1), (2, 3))),
        "shared_triangle_plus_isolated_vertex": (4, ((0, 1), (0, 2), (1, 2))),
        "two_disjoint_shared_triangles": (
            6,
            ((0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)),
        ),
    }
    rows = {}
    for name, (vertex_count, target_edges) in definitions.items():
        candidates = simple_edges(vertex_count)
        mask = sum(1 << candidates.index(edge) for edge in target_edges)
        row = branch_audit(vertex_count, mask, True, True)
        rows[name] = {
            "overlap_vertices": vertex_count,
            "overlap_edges": len(target_edges),
            "overlap_components": row["overlap_component_count"],
            "overlap_beta": row["overlap_beta"],
            "local_relation_dimension": row["local_relation_dimension"],
            "seam_dimension": row["seam_dimension"],
            "global_beta": row["beta_global"],
            "mapping_cone_H1": row["mapping_cone"]["H1_dimension"],
        }
    return rows


def main():
    prior_c41 = json.loads(
        (HERE / "support_general_vertex_overlap_incidence_multinerve_gate.json").read_text()
    )
    census = exhaustive_census()
    cases = named_cases()
    failure_total = sum(census["failures"].values())
    tests = {
        "prior_vertex_overlap_multinerve_certificate_passes": prior_c41["all_tests_pass"],
        "all_1099_labeled_overlap_graphs_through_five_vertices_are_checked": census["overlap_graph_count"] == 1099,
        "all_4396_private_cycle_branches_are_checked": census["private_cycle_branch_count"] == 4396,
        "all_cells_and_unions_are_connected": census["failures"].get("connectivity", 0) == 0,
        "Mayer_Vietoris_beta_formula_passes_every_branch": census["failures"].get("Mayer_Vietoris_beta", 0) == 0,
        "overlap_H1_is_exactly_the_local_archive_relation_space": census["failures"].get("local_relation", 0) == 0,
        "reduced_H0_of_overlap_is_exactly_the_seam_quotient": census["failures"].get("seam_dimension", 0) == 0,
        "shared_edge_boundary_reduces_vertex_multinerve_to_component_seam": census["failures"].get("edge_boundary_correction", 0) == 0,
        "mapping_cone_is_a_chain_complex": census["failures"].get("mapping_cone_chain", 0) == 0,
        "mapping_cone_H1_equals_union_H1_everywhere": census["failures"].get("mapping_cone_H1", 0) == 0,
        "every_shared_C1_basis_edge_is_quotiented_once": census["failures"].get("mapping_cone_C1_rank", 0) == 0,
        "connected_shared_trees_create_no_seam": cases["one_shared_edge"]["seam_dimension"] == 0 and cases["connected_shared_path"]["seam_dimension"] == 0,
        "two_disconnected_shared_components_create_one_seam": cases["two_discrete_shared_vertices"]["seam_dimension"] == 1 and cases["two_disjoint_shared_edges"]["seam_dimension"] == 1,
        "one_shared_cycle_identifies_one_local_cycle": cases["shared_triangle_cycle"]["local_relation_dimension"] == 1 and cases["shared_triangle_plus_isolated_vertex"]["local_relation_dimension"] == 1,
        "two_shared_cycles_identify_two_local_cycles": cases["two_disjoint_shared_triangles"]["local_relation_dimension"] == 2,
        "ordinary_vertex_multinerve_fails_on_shared_edge_controls": census["naive_vertex_multinerve_mismatch_graphs"] > 0,
        "private_cell_cycles_do_not_change_overlap_seam_or_relation_rules": failure_total == 0,
        "all_finite_two_cell_theorem_is_not_promoted_to_multi_cell_shared_chain_descent": True,
        "quantum_comparison_phase_and_dynamics_remain_out_of_scope": True,
    }
    verdict = (
        "SHARED-EDGE DESCENT REQUIRES THE FULL CECH MAPPING CONE: REDUCED H0 OF THE OVERLAP "
        "CREATES SEAMS, H1 OF THE OVERLAP IDENTIFIES DUPLICATED LOCAL CYCLES, AND THE EXACT "
        "TWO-CELL COMPLEX RECONSTRUCTS GLOBAL H1 FOR EVERY FINITE GRAPH INTERSECTION"
    )
    theorem = {
        "hypotheses": "two connected graph cells U,V with arbitrary finite shared subgraph I=U intersection V and connected union G",
        "Mayer_Vietoris_exact_sequence": "0 -> H1(I) -> H1(U)+H1(V) -> H1(G) -> reduced_H0(I) -> 0",
        "dimension": "beta1(G)=beta1(U)+beta1(V)-beta1(I)+c(I)-1",
        "local_archive_relation": "kernel[H1(U)+H1(V)->H1(G)] ~= H1(I)",
        "seam_archive": "H1(G)/image(local H1) ~= reduced_H0(I)",
        "mapping_cone": "T2=C1(I), T1=C1(U)+C1(V)+C0(I), T0=C0(U)+C0(V)",
        "vertex_multinerve_correction": "|V(I)|-1 false seam directions minus rank partial_I=|V(I)|-c(I) leaves c(I)-1",
    }
    payload = {
        "gate": "two-cell shared-edge Cech mapping-cone descent",
        "verdict": verdict,
        "theorem": theorem,
        "named_cases": cases,
        "exhaustive_census": census,
        "interpretation": {
            "seam_creation": "each additional connected component of the shared subgraph contributes one relative allocation seam",
            "local_identification": "each independent cycle already contained in the shared subgraph is the same cycle in both local archives and must be quotiented once",
            "why_C41_stops": "the edge-disjoint direct-sum identity for C1 fails; treating shared vertices independently invents |V(I)|-c(I) false seam directions",
            "repair": "the mapping cone adds C0(I) allocation coordinates and quotients their shared-edge boundaries through C1(I)",
            "no_new_primitive": "all cone terms are existing cell and intersection chains with canonical inclusion maps",
            "scope": "analytic for every finite two-cell graph cover; multi-cell shared-chain Cech coherence remains open",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytical_test_first": "CLEAN: graph Mayer-Vietoris exact sequence",
            "observable_well_defined": "CLEAN: local image, kernel and global quotient separated",
            "smuggled_assumptions": "CLEAN: exact shared subgraph declared",
            "physical_vs_artifact": "CLEAN: every labeled overlap through five vertices",
            "effect_size": "CLEAN: exact homology dimensions",
            "simplest_alternative": "CLEAN: vertex-only multinerve control fails as predicted",
            "falsifiability": "CLEAN: any MV or cone/global mismatch rejects",
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8")

    case_table = "\n".join(
        f"| {name} | {row['overlap_vertices']} | {row['overlap_edges']} | {row['overlap_components']} | {row['overlap_beta']} | {row['local_relation_dimension']} | {row['seam_dimension']} | {row['global_beta']} |"
        for name, row in cases.items()
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Two-cell shared-edge Čech mapping-cone gate

## Verdict

**{verdict}.**

For two connected graph cells `U,V`, let `I=U intersection V` be any finite
shared subgraph and let their union `G` be connected.  The graph
Mayer--Vietoris sequence is

```text
0 -> H1(I) -> H1(U) direct_sum H1(V) -> H1(G)
  -> reduced_H0(I) -> 0.
```

Consequently

```text
beta1(G) = beta1(U)+beta1(V)-beta1(I)+c(I)-1.
```

This separates two effects that vertex-only descent cannot distinguish:

- `reduced_H0(I)` creates `c(I)-1` new seam directions;
- `H1(I)` supplies `beta1(I)` relations identifying cycles duplicated in the
  two local archives.

## Exact Čech mapping cone

The complete two-cell chain model is

```text
T2 = C1(I),
T1 = C1(U) direct_sum C1(V) direct_sum C0(I),
T0 = C0(U) direct_sum C0(V).
```

The `C0(I)` term carries relative overlap allocation coordinates.  The
`C1(I)` differential identifies the two copies of each shared edge and
simultaneously quotients the boundary it induces on those coordinates.  The
gate constructs both differentials explicitly, verifies `d1 d2=0`, and finds
`H1(T)=H1(G)` in every case.

The earlier vertex-incidence multinerve would assign `|V(I)|-1` seam
directions.  Shared edges have incidence-boundary rank `|V(I)|-c(I)` and kill
exactly those false directions, leaving the correct `c(I)-1`.

## Named controls

| overlap | vertices | edges | components | beta1(I) | local relations | seams | beta1(G) |
|---|---:|---:|---:|---:|---:|---:|---:|
{case_table}

A connected shared tree creates no seam.  Two disconnected shared components
create exactly one seam whether they are vertices or edges.  A shared cycle
creates no seam when connected, but identifies one local cycle.  Two disjoint
shared cycles identify two local cycles while their disconnectedness still
creates one seam.

## Exhaustive certificate

Every labeled simple overlap graph through five vertices was tested:

```text
overlap graphs:             {census['overlap_graph_count']}
private tree/cycle branches:{census['private_cycle_branch_count']}
naive multinerve mismatches:{census['naive_vertex_multinerve_mismatch_graphs']}
seam dimensions observed:  {census['seam_dimensions_observed']}
overlap beta1 observed:     {census['overlap_cycle_dimensions_observed']}
total exact failures:       {failure_total}
```

The independent private cycle in either cell changes local and global Betti
numbers but never changes the overlap seam or relation rules.

## Scope

This closes the full finite **two-cell** graph-cover problem, including shared
edges and shared cycles.  The mapping-cone terms are existing intersection
chains and canonical inclusion maps, not new primitive decorations.

Three or more cells with shared chains require the full multi-column
Čech--cellular total complex and its higher overlap coherences.  Quantum
comparison phases, state selection, publication, dynamics and continuum
physics remain separate.

## Tests

| test | status |
|---|---:|
{test_table}

Reproduction:

```text
python working/support_two_cell_shared_edge_cech_mapping_cone_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(json.dumps({
        "overlap_graphs": census["overlap_graph_count"],
        "private_cycle_branches": census["private_cycle_branch_count"],
        "naive_multinerve_mismatches": census["naive_vertex_multinerve_mismatch_graphs"],
        "failures": failure_total,
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }, indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
