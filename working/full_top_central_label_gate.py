"""Can legal parallel-top CST growth select the center label m?

The directed growth category has no literal closed histories; its coherence
loops are pairs of birth orders around Boolean-cube faces.  This script audits
their Z3 scalar cohomology, the parallel-top relabeling phases, and the three
full-flux center extensions separately.
"""

import itertools
import json
import math
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
OMEGA = np.exp(2j * np.pi / MOD)
TOL = 2.0e-9


def mod_rank(matrix):
    matrix = np.asarray(matrix, dtype=int).copy() % MOD
    rows, columns = matrix.shape
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows)
                      if matrix[row, column] % MOD), None)
        if pivot is None:
            continue
        matrix[[rank, pivot]] = matrix[[pivot, rank]]
        matrix[rank] = (
            pow(int(matrix[rank, column]), -1, MOD) * matrix[rank]
        ) % MOD
        for row in range(rows):
            if row != rank and matrix[row, column]:
                matrix[row] = (
                    matrix[row] - matrix[row, column] * matrix[rank]
                ) % MOD
        rank += 1
        if rank == rows:
            break
    return rank


def subsets(size):
    return tuple(
        frozenset(index for index in range(size) if mask & (1 << index))
        for mask in range(1 << size)
    )


def boolean_growth_cohomology(size):
    vertices = subsets(size)
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    edges = tuple((vertex, birth) for vertex in vertices
                  for birth in range(size) if birth not in vertex)
    edge_index = {edge: index for index, edge in enumerate(edges)}

    coboundary = np.zeros((len(edges), len(vertices)), dtype=int)
    for row, (vertex, birth) in enumerate(edges):
        target = vertex | {birth}
        coboundary[row, vertex_index[vertex]] = -1
        coboundary[row, vertex_index[target]] = 1

    faces = tuple((vertex, first, second) for vertex in vertices
                  for first in range(size) for second in range(first + 1, size)
                  if first not in vertex and second not in vertex)
    flatness = np.zeros((len(faces), len(edges)), dtype=int)
    for row, (vertex, first, second) in enumerate(faces):
        flatness[row, edge_index[(vertex, first)]] += 1
        flatness[row, edge_index[(vertex | {first}, second)]] += 1
        flatness[row, edge_index[(vertex, second)]] -= 1
        flatness[row, edge_index[(vertex | {second}, first)]] -= 1
    flatness %= MOD

    flatness_rank = mod_rank(flatness)
    cocycle_dimension = len(edges) - flatness_rank
    coboundary_rank = mod_rank(coboundary)
    chain_residual = int(np.max((flatness @ coboundary) % MOD))
    return {
        "parallel_births": size,
        "vertices": len(vertices),
        "growth_edges": len(edges),
        "commuting_diamonds": len(faces),
        "flatness_rank": flatness_rank,
        "flat_edge_phase_dimension": cocycle_dimension,
        "vertex_gauge_dimension": coboundary_rank,
        "H1_dimension": cocycle_dimension - coboundary_rank,
        "boundary_of_boundary_residual": chain_residual,
    }


def permutation_phase_audit(size):
    # A Z3-valued scalar character on adjacent transpositions s_i must obey
    # 2 x_i=0 from s_i^2=e and x_i=x_(i+1) from the braid relation.
    generators = size - 1
    relations = []
    for index in range(generators):
        row = np.zeros(generators, dtype=int)
        row[index] = 2
        relations.append(row)
    for index in range(generators - 1):
        row = np.zeros(generators, dtype=int)
        row[index] = 1
        row[index + 1] = -1
        relations.append(row)
    matrix = np.asarray(relations, dtype=int) % MOD
    rank = mod_rank(matrix)
    return {
        "tops": size,
        "adjacent_swap_generators": generators,
        "relation_rank": rank,
        "Z3_character_nullity": generators - rank,
        "nontrivial_Z3_relabel_characters": 3 ** (generators - rank) - 1,
    }


def append_isometry(old_dimension):
    plus = np.ones(3, dtype=complex) / np.sqrt(3.0)
    return np.kron(np.eye(old_dimension, dtype=complex), plus[:, None])


def phase_invisibility_audit():
    rng = np.random.default_rng(93017)
    rows = []
    for old_dimension in (1, 3, 9, 27):
        embedding = append_isometry(old_dimension)
        raw = rng.normal(size=(3 * old_dimension, 3 * old_dimension))
        raw = raw + 1j * rng.normal(
            size=(3 * old_dimension, 3 * old_dimension)
        )
        observable = raw + raw.conjugate().T
        baseline = embedding.conjugate().T @ observable @ embedding
        residuals = []
        for label in range(MOD):
            phased = OMEGA ** label * embedding
            inherited = phased.conjugate().T @ observable @ phased
            residuals.append(float(np.max(np.abs(inherited - baseline))))
        rows.append({
            "old_dimension": old_dimension,
            "phase_labels": [0, 1, 2],
            "maximum_inherited_observable_residual": max(residuals),
        })
    return rows


def birth_order_audit():
    rows = []
    # In the product construction every path appends the same |+> factor once
    # per named birth.  Canonical factor reordering leaves eta^n I tensor
    # |+>^tensor-n for all n! paths.
    for births in range(2, 7):
        order_count = math.factorial(births)
        label_residuals = []
        for label in range(MOD):
            path_phases = [OMEGA ** (label * births)
                           for _ in itertools.permutations(range(births))]
            label_residuals.append(max(abs(value - path_phases[0])
                                       for value in path_phases))
        rows.append({
            "parallel_births": births,
            "birth_orders_checked": order_count,
            "path_residual_by_phase_label": label_residuals,
        })
    return rows


def raw_swap_phase_audit():
    swap = np.zeros((9, 9), dtype=complex)
    for first in range(3):
        for second in range(3):
            source = 3 * first + second
            target = 3 * second + first
            swap[target, source] = 1.0
    identity = np.eye(9, dtype=complex)
    rows = []
    for label in range(MOD):
        raw = OMEGA ** label * swap
        raw_involution = float(np.max(np.abs(raw @ raw - identity)))
        gauge_fixed = OMEGA ** (-label) * raw
        gauge_fixed_involution = float(
            np.max(np.abs(gauge_fixed @ gauge_fixed - identity))
        )
        observable_residual = 0.0
        for first in range(9):
            projector = np.zeros((9, 9), dtype=complex)
            projector[first, first] = 1.0
            observable_residual = max(
                observable_residual,
                float(np.max(np.abs(
                    raw @ projector @ raw.conjugate().T
                    - gauge_fixed @ projector @ gauge_fixed.conjugate().T
                ))),
            )
        rows.append({
            "phase_label": label,
            "raw_swap_involution_residual": raw_involution,
            "gauge_fixed_involution_residual": gauge_fixed_involution,
            "conjugated_observable_residual": observable_residual,
        })
    return rows


def center_extension_audit():
    center = runpy.run_path(str(HERE / "support_twisted_center.py"),
                            run_name="support_center_module")
    group = center["GROUP"]
    full = (1, 0, 0)
    support = [element for element in group if element[0] == 0]
    rows = []
    for orientation in (1, 2):
        sectors = [center["TwistedSector"](orientation, full, label)
                   for label in range(MOD)]
        restriction_residual = 0.0
        for element in support:
            for first in sectors:
                for second in sectors:
                    restriction_residual = max(
                        restriction_residual,
                        float(np.max(np.abs(
                            first.operator(element) - second.operator(element)
                        ))),
                    )
        extensions = []
        for sector in sectors:
            full_operator = sector.operator(full)
            extensions.append({
                "label": sector.label,
                "topological_spin_real": float(np.real(sector.twist())),
                "topological_spin_imag": float(np.imag(sector.twist())),
                "F_cubed_residual": float(np.max(np.abs(
                    np.linalg.matrix_power(full_operator, 3)
                    - np.eye(3, dtype=complex)
                ))),
                "beta_F_F_exponent": center["beta_exponent"](
                    orientation, full, full, full
                ),
            })
        rows.append({
            "orientation": orientation,
            "support_restriction_residual": restriction_residual,
            "extensions": extensions,
            "all_three_labels_pass_F_cubed": all(
                row["F_cubed_residual"] < TOL for row in extensions
            ),
        })
    return rows


def run_test():
    cubes = [boolean_growth_cohomology(size) for size in range(2, 7)]
    permutations = [permutation_phase_audit(size) for size in range(2, 7)]
    return {
        "experiment": "full-top CST loop and hidden center-label gate",
        "boolean_growth_cohomology": cubes,
        "parallel_top_relabeling": permutations,
        "growth_embedding_phase_invisibility": phase_invisibility_audit(),
        "birth_order_audit": birth_order_audit(),
        "raw_versus_gauge_fixed_top_swap": raw_swap_phase_audit(),
        "center_extensions": center_extension_audit(),
        "verdict": (
            "Existing legal CST growth does not select m.  Every flat scalar "
            "birth connection is vertex-gauge exact, scalar embedding phases "
            "cancel from inherited observables, and all three center labels "
            "obey the full-flux Z3 relation.  Identifying a strict top-swap "
            "phase with topological spin would be a new ribbon axiom."
        ),
    }


def main():
    result = run_test()
    print("=== full-top central-label gate ===")
    for row in result["boolean_growth_cohomology"]:
        print("cube n=%d V/E/F=%d/%d/%d H1=%d" % (
            row["parallel_births"], row["vertices"], row["growth_edges"],
            row["commuting_diamonds"], row["H1_dimension"],
        ))
    for row in result["parallel_top_relabeling"]:
        print("S_%d Z3 character nullity          : %d" % (
            row["tops"], row["Z3_character_nullity"],
        ))
    for row in result["center_extensions"]:
        print("j=%d restriction / all m pass F^3 : %.3e / %s" % (
            row["orientation"], row["support_restriction_residual"],
            row["all_three_labels_pass_F_cubed"],
        ))

    failures = []
    failures.extend(row["H1_dimension"] != 0
                    or row["boundary_of_boundary_residual"] != 0
                    for row in result["boolean_growth_cohomology"])
    failures.extend(row["Z3_character_nullity"] != 0
                    for row in result["parallel_top_relabeling"])
    failures.extend(row["maximum_inherited_observable_residual"] > TOL
                    for row in result["growth_embedding_phase_invisibility"])
    failures.extend(max(row["path_residual_by_phase_label"]) > TOL
                    for row in result["birth_order_audit"])
    failures.extend(row["gauge_fixed_involution_residual"] > TOL
                    or row["conjugated_observable_residual"] > TOL
                    for row in result["raw_versus_gauge_fixed_top_swap"])
    failures.extend(row["support_restriction_residual"] > TOL
                    or not row["all_three_labels_pass_F_cubed"]
                    or any(extension["beta_F_F_exponent"] != 0
                           for extension in row["extensions"])
                    for row in result["center_extensions"])
    if any(failures):
        raise AssertionError("full-top central-label gate failed")

    output = HERE / "full_top_central_label_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("verdict:", result["verdict"])
    print("saved", output)


if __name__ == "__main__":
    main()
