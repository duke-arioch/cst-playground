"""Full affine register-aware Bell gate for the sharp cycle compensator.

At a cycle-creating birth the old global holonomy u, newborn local read R,
and new global holonomy v obey v=Q+R-u.  The compensator uses the local cycle
shift X_R.  This script proves that its sharp effect and local Lueder
instrument factor as identity on u on every affine fibre, while a clock-based
wrong compensator fails.  It also checks every actual stage-3 -> stage-4
cycle-creating decorated birth for read-support locality.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import global_event_completeness_gate as global_gate  # noqa: E402
import incidence_cycle_character_compensator_gate as compensator  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


MOD = 3
TOL = 1.0e-10
IDENTITY2 = np.eye(2, dtype=complex)
IDENTITY3 = np.eye(3, dtype=complex)
IDENTITY6 = np.eye(6, dtype=complex)
IDENTITY18 = np.eye(18, dtype=complex)


def orientation_raising():
    value = np.zeros((2, 2), dtype=complex)
    value[0, 1] = 1.0
    return value


def hermitian_compensator(cycle_operator):
    charged = np.kron(orientation_raising(), cycle_operator)
    return charged + charged.conj().T


def sharp_effects(cycle_operator):
    observable = hermitian_compensator(cycle_operator)
    return (
        0.5 * (IDENTITY6 + observable),
        0.5 * (IDENTITY6 - observable),
    )


def affine_unitary(charge_difference):
    """Map |u,o,R> to |u,o,v=Q+R-u>."""
    unitary = np.zeros((18, 18), dtype=complex)
    for old in range(MOD):
        for orient in range(2):
            for read in range(MOD):
                new = (charge_difference + read - old) % MOD
                source = (old * 2 + orient) * MOD + read
                target = (old * 2 + orient) * MOD + new
                unitary[target, source] = 1.0
    return unitary


def spectator_factor_residual(operator):
    """Distance from I_old tensor B and operator-Schmidt rank."""
    tensor = operator.reshape(3, 6, 3, 6)
    local = sum(tensor[old, :, old, :] for old in range(3)) / 3.0
    reconstructed = np.kron(IDENTITY3, local)
    matrix = np.transpose(tensor, (0, 2, 1, 3)).reshape(9, 36)
    return {
        "maximum_identity_factor_residual": float(np.max(np.abs(
            operator - reconstructed
        ))),
        "frobenius_identity_factor_residual": float(np.linalg.norm(
            operator - reconstructed
        )),
        "operator_Schmidt_rank": int(np.linalg.matrix_rank(matrix, tol=TOL)),
        "local_factor": local,
    }


def affine_operator_gate():
    shift, clock = compensator.cycle_weyl()
    shift_effects = sharp_effects(shift)
    clock_effects = sharp_effects(clock)
    rows = []
    worst_shift_factor = 0.0
    worst_shift_schmidt = 0
    worst_clock_factor = 0.0
    clock_schmidt = set()
    shift_global_vs_local = 0.0
    for charge_difference in range(MOD):
        affine = affine_unitary(charge_difference)
        unitarity = float(np.max(np.abs(
            affine.conj().T @ affine - IDENTITY18
        )))
        for outcome in range(2):
            # The global-new shift is the same matrix X in the v chart. Pull
            # it back to (u,R) and test identity on u.
            global_shift_effect = np.kron(IDENTITY3, shift_effects[outcome])
            pulled_shift = (
                affine.conj().T @ global_shift_effect @ affine
            )
            expected_local = np.kron(IDENTITY3, shift_effects[outcome])
            shift_global_vs_local = max(
                shift_global_vs_local,
                float(np.max(np.abs(pulled_shift - expected_local))),
            )
            shift_factor = spectator_factor_residual(pulled_shift)
            worst_shift_factor = max(
                worst_shift_factor,
                shift_factor["maximum_identity_factor_residual"],
            )
            worst_shift_schmidt = max(
                worst_shift_schmidt,
                shift_factor["operator_Schmidt_rank"],
            )

            # Wrong control: a clock on v becomes a product containing the old
            # spectator clock on the affine (u,R) fibre.
            global_clock_effect = np.kron(IDENTITY3, clock_effects[outcome])
            pulled_clock = (
                affine.conj().T @ global_clock_effect @ affine
            )
            clock_factor = spectator_factor_residual(pulled_clock)
            worst_clock_factor = max(
                worst_clock_factor,
                clock_factor["maximum_identity_factor_residual"],
            )
            clock_schmidt.add(clock_factor["operator_Schmidt_rank"])
            rows.append({
                "charge_difference": charge_difference,
                "outcome": outcome,
                "affine_unitarity_residual": unitarity,
                "shift_global_to_local_residual": float(np.max(np.abs(
                    pulled_shift - expected_local
                ))),
                "shift_Bell_factor_residual": shift_factor[
                    "maximum_identity_factor_residual"
                ],
                "shift_operator_Schmidt_rank": shift_factor[
                    "operator_Schmidt_rank"
                ],
                "clock_negative_Bell_factor_residual": clock_factor[
                    "maximum_identity_factor_residual"
                ],
                "clock_negative_operator_Schmidt_rank": clock_factor[
                    "operator_Schmidt_rank"
                ],
            })

    # Local sharp Lueder instrument and retained-outcome Stinespring map.
    kraus = shift_effects
    completeness = float(np.max(np.abs(
        sum(matrix.conj().T @ matrix for matrix in kraus) - IDENTITY6
    )))
    stinespring = np.vstack(kraus)
    isometry_residual = float(np.max(np.abs(
        stinespring.conj().T @ stinespring - IDENTITY6
    )))

    # Normalized Choi state of the nonselective local channel. A nonzero
    # partial-transpose negativity proves it is not entanglement-breaking.
    dimension = 6
    choi = sum(
        np.outer(matrix.reshape(-1, order="F"),
                 matrix.reshape(-1, order="F").conj())
        for matrix in kraus
    ) / dimension
    partial_transpose = np.transpose(
        choi.reshape(dimension, dimension, dimension, dimension),
        (0, 3, 2, 1),
    ).reshape(dimension * dimension, dimension * dimension)
    pt_eigenvalues = np.linalg.eigvalsh(
        0.5 * (partial_transpose + partial_transpose.conj().T)
    )
    negativity = float(-np.sum(pt_eigenvalues[pt_eigenvalues < -TOL]))

    # The whole instrument factorizes on the old spectator after affine
    # pullback. Kraus rank-one factorization is checked for every Q/outcome.
    instrument_factor_residual = 0.0
    for charge_difference in range(MOD):
        affine = affine_unitary(charge_difference)
        for matrix in kraus:
            global_kraus = np.kron(IDENTITY3, matrix)
            pulled = affine.conj().T @ global_kraus @ affine
            instrument_factor_residual = max(
                instrument_factor_residual,
                spectator_factor_residual(pulled)[
                    "maximum_identity_factor_residual"
                ],
            )

    return {
        "affine_relation": "v=Q+R-u mod 3",
        "rows": rows,
        "maximum_shift_global_to_local_residual": shift_global_vs_local,
        "maximum_shift_Bell_factor_residual": worst_shift_factor,
        "shift_operator_Schmidt_rank": worst_shift_schmidt,
        "clock_negative_minimum_Bell_failure": worst_clock_factor,
        "clock_negative_operator_Schmidt_ranks": sorted(clock_schmidt),
        "local_Lueder_completeness_residual": completeness,
        "retained_outcome_Stinespring_isometry_residual": (
            isometry_residual
        ),
        "affine_Lueder_instrument_factor_residual": (
            instrument_factor_residual
        ),
        "local_channel_Choi_partial_transpose_negativity": negativity,
        "local_channel_is_not_entanglement_breaking": negativity > TOL,
    }


def undirected_hasse_edges(mask, vertex_count):
    hasse = growth.hasse_mask(mask, vertex_count)
    return tuple(
        (source, target)
        for source in range(vertex_count)
        for target in range(source + 1, vertex_count)
        if ((hasse >> (source * vertex_count + target)) & 1)
        or ((hasse >> (target * vertex_count + source)) & 1)
    )


def path_exists(edges, start, target, omitted):
    adjacency = {}
    for edge in edges:
        if edge == omitted:
            continue
        left, right = edge
        adjacency.setdefault(left, set()).add(right)
        adjacency.setdefault(right, set()).add(left)
    stack = [start]
    seen = {start}
    while stack:
        current = stack.pop()
        if current == target:
            return True
        for neighbor in adjacency.get(current, ()):
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    return False


def cycle_support(mask, vertex_count):
    edges = undirected_hasse_edges(mask, vertex_count)
    cycle_edges = tuple(
        edge for edge in edges
        if path_exists(edges, edge[0], edge[1], edge)
    )
    return set(itertools.chain.from_iterable(cycle_edges)), cycle_edges


def modular_rank(matrix, modulus=MOD):
    """Exact row rank over F_modulus."""
    value = np.asarray(matrix, dtype=int).copy() % modulus
    rank = 0
    for column in range(value.shape[1]):
        pivot = next(
            (row for row in range(rank, value.shape[0])
             if value[row, column] % modulus),
            None,
        )
        if pivot is None:
            continue
        value[[rank, pivot]] = value[[pivot, rank]]
        value[rank] = (
            pow(int(value[rank, column]), -1, modulus) * value[rank]
        ) % modulus
        for row in range(value.shape[0]):
            if row != rank and value[row, column] % modulus:
                value[row] = (
                    value[row] - value[row, column] * value[rank]
                ) % modulus
        rank += 1
        if rank == value.shape[0]:
            break
    return rank


def unique_cycle_vector(edges, vertex_count):
    """Return a nonzero oriented H1 vector over F3 for a rank-one graph."""
    boundary = np.zeros((vertex_count, len(edges)), dtype=int)
    for edge_index, (source, target) in enumerate(edges):
        boundary[source, edge_index] = -1
        boundary[target, edge_index] = 1
    candidates = []
    for values in itertools.product(range(MOD), repeat=len(edges)):
        vector = np.asarray(values, dtype=int)
        if np.any(vector) and np.all((boundary @ vector) % MOD == 0):
            candidates.append(vector)
    if not candidates:
        raise AssertionError("cycle-creating graph has no cycle vector")
    # Rank one has two nonzero representatives; choose lexicographically.
    return min(candidates, key=lambda vector: tuple(vector.tolist()))


def cycle_read_reconstruction(mask, ideal, vertex_count):
    """Test whether H1 is readable from precursor charges plus newborn links.

    Precursor charges are the same-sign incidence sums of all *old* Hasse-edge
    decorations.  Newborn Hasse-link decorations are direct event inputs.  A
    cycle character is register-local precisely when its edge functional lies
    in the row span of those reads over F3.
    """
    newborn = vertex_count - 1
    edges = undirected_hasse_edges(mask, vertex_count)
    cycle = unique_cycle_vector(edges, vertex_count)
    old_edges = [index for index, edge in enumerate(edges)
                 if newborn not in edge]
    newborn_edges = [index for index, edge in enumerate(edges)
                     if newborn in edge]

    read_rows = []
    read_names = []
    for vertex in range(newborn):
        if not ((ideal >> vertex) & 1):
            continue
        row = np.zeros(len(edges), dtype=int)
        for edge_index in old_edges:
            if vertex in edges[edge_index]:
                row[edge_index] = 1
        read_rows.append(row)
        read_names.append(f"q_{vertex}")
    for edge_index in newborn_edges:
        row = np.zeros(len(edges), dtype=int)
        row[edge_index] = 1
        read_rows.append(row)
        read_names.append(f"phi_{edges[edge_index][0]}_{edges[edge_index][1]}")
    read_matrix = np.asarray(read_rows, dtype=int)
    base_rank = modular_rank(read_matrix)
    augmented_rank = modular_rank(np.vstack([read_matrix, cycle]))

    coefficients = None
    for values in itertools.product(range(MOD), repeat=len(read_rows)):
        if np.all((np.asarray(values, dtype=int) @ read_matrix - cycle) % MOD == 0):
            coefficients = tuple(int(value) for value in values)
            break

    # Controls: newborn links alone cannot know the old half of the cycle;
    # dropping every precursor charge must therefore destroy reconstructibility.
    link_rows = read_matrix[-len(newborn_edges):]
    links_only = modular_rank(link_rows) == modular_rank(
        np.vstack([link_rows, cycle])
    )
    return {
        "edges": tuple(edges),
        "cycle_vector": tuple(int(value) for value in cycle),
        "read_names": tuple(read_names),
        "reconstruction_coefficients": coefficients,
        "register_reconstructible": base_rank == augmented_rank,
        "newborn_links_only_reconstructible": links_only,
    }


def event_support_census():
    states, _transfers, _events = growth.build_growth(joint.GROUP, 4)
    raw_cycle_events = 0
    geometric_moves = set()
    support_violations = 0
    missing_newborn = 0
    nonunique_cycle_rank = 0
    spectator_vertices_checked = 0
    register_reconstruction_failures = 0
    links_only_false_passes = 0
    reconstruction_classes = {}
    for state_index, state in enumerate(states[3]):
        parent_rank = compensator.cycle_rank(state[0], 3)
        for ideal, maxima, decorations, _weight in global_gate.events(state):
            raw_child_mask = growth.child_mask(state[0], 3, ideal)
            child_rank = compensator.cycle_rank(raw_child_mask, 4)
            if child_rank <= parent_rank:
                continue
            raw_cycle_events += 1
            geometric_moves.add((state_index, ideal))
            nonunique_cycle_rank += int(child_rank != 1)
            vertices, _edges = cycle_support(raw_child_mask, 4)
            allowed = {vertex for vertex in range(3)
                       if (ideal >> vertex) & 1}
            allowed.add(3)
            support_violations += int(not vertices.issubset(allowed))
            missing_newborn += int(3 not in vertices)
            spectator_vertices_checked += len(set(range(3)) - allowed)
            reconstruction = cycle_read_reconstruction(
                raw_child_mask, ideal, 4
            )
            register_reconstruction_failures += int(
                not reconstruction["register_reconstructible"]
            )
            links_only_false_passes += int(
                reconstruction["newborn_links_only_reconstructible"]
            )
            class_key = (
                state[0], ideal,
                reconstruction["edges"],
                reconstruction["cycle_vector"],
                reconstruction["read_names"],
                reconstruction["reconstruction_coefficients"],
                vertices.issubset(allowed),
            )
            reconstruction_classes[class_key] = (
                reconstruction_classes.get(class_key, 0) + 1
            )
    class_rows = []
    for key, count in sorted(reconstruction_classes.items(), key=str):
        (parent_mask, ideal, edges, cycle_vector, read_names,
         coefficients, raw_support_local) = key
        class_rows.append({
            "parent_mask": parent_mask,
            "ideal": ideal,
            "edges": edges,
            "cycle_vector": cycle_vector,
            "read_names": read_names,
            "reconstruction_coefficients": coefficients,
            "raw_Hasse_support_inside_ideal": raw_support_local,
            "raw_decorated_events": count,
        })
    return {
        "raw_decorated_cycle_creating_events": raw_cycle_events,
        "distinct_geometric_cycle_creating_moves": len(geometric_moves),
        "raw_Hasse_cycle_support_outside_newborn_past": support_violations,
        "cycles_not_containing_newborn": missing_newborn,
        "events_with_H1_dimension_other_than_one": nonunique_cycle_rank,
        "outside_ideal_spectator_vertices_checked": spectator_vertices_checked,
        "raw_Hasse_cycle_support_inside_newborn_past": bool(
            support_violations == 0 and missing_newborn == 0
            and nonunique_cycle_rank == 0
        ),
        "register_reconstruction_failures": register_reconstruction_failures,
        "newborn_links_only_false_passes": links_only_false_passes,
        "all_cycle_characters_reconstruct_from_event_registers": bool(
            register_reconstruction_failures == 0
            and links_only_false_passes == 0
            and missing_newborn == 0
            and nonunique_cycle_rank == 0
        ),
        "reconstruction_classes": class_rows,
    }


def main():
    affine = affine_operator_gate()
    support = event_support_census()
    inherited_census = json.loads(
        (HERE / "combined_charge_cycle_bell_census.json").read_text(
            encoding="utf-8"
        )
    )["census"]

    effect_pass = bool(
        affine["maximum_shift_global_to_local_residual"] < TOL
        and affine["maximum_shift_Bell_factor_residual"] < TOL
        and affine["shift_operator_Schmidt_rank"] == 1
    )
    instrument_pass = bool(
        affine["local_Lueder_completeness_residual"] < TOL
        and affine["retained_outcome_Stinespring_isometry_residual"] < TOL
        and affine["affine_Lueder_instrument_factor_residual"] < TOL
    )
    negative_sensitive = bool(
        affine["clock_negative_minimum_Bell_failure"] > 0.1
        and max(affine["clock_negative_operator_Schmidt_ranks"]) > 1
    )
    support_pass = support[
        "all_cycle_characters_reconstruct_from_event_registers"
    ]
    decision = {
        "affine_charge_cycle_relation_certified": (
            inherited_census["affine_relation_residual"] == 0
        ),
        "all_7290_cycle_creating_births_audited": (
            support["raw_decorated_cycle_creating_events"] == 7290
        ),
        "raw_Hasse_cycle_is_always_inside_event_past": support[
            "raw_Hasse_cycle_support_inside_newborn_past"
        ],
        "cycle_character_is_inside_register_aware_read_closure": support_pass,
        "sharp_shift_compensator_effect_is_Bell_local": effect_pass,
        "sharp_local_Lueder_instrument_is_Bell_local": instrument_pass,
        "retained_outcome_birth_is_isometric": (
            affine["retained_outcome_Stinespring_isometry_residual"] < TOL
        ),
        "nonselective_local_channel_preserves_quantum_entanglement": (
            affine["local_channel_is_not_entanglement_breaking"]
        ),
        "clock_negative_control_detects_spectator_leakage": negative_sensitive,
        "full_affine_register_aware_Bell_gate_passes": bool(
            effect_pass and instrument_pass and support_pass
            and negative_sensitive
        ),
        "sharpness_postulate_still_required_for_eta_one": True,
        "stage4_blocking_test_licensed": bool(
            effect_pass and instrument_pass and support_pass
        ),
        "fundamental_dynamics_completed": False,
    }
    output = {
        "experiment": "affine register-aware Bell gate for sharp cycle compensator",
        "effect": (
            "E_pm=(I +/- (|+><-| tensor X_R + h.c.))/2"
        ),
        "affine_operator_gate": affine,
        "actual_growth_event_support_census": support,
        "inherited_full_charge_cycle_census": inherited_census,
        "decision": decision,
        "scope": {
            "established": (
                "the sharp compensator effect and its read-local Lueder/Stinespring instrument are invisible to every unread affine old-holonomy spectator; on every cycle-creating stage-four birth the cycle character is reconstructible from precursor charge registers and newborn links"
            ),
            "conditional_input": (
                "eta=1 uses the additional sharp-read postulate; Bell locality does not select sharpness"
            ),
            "next": (
                "construct the first cycle-aware stage-four blocking/cylinder test with the local instrument frozen"
            ),
        },
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "operator factorization on the affine fibre is proved before any large-stage blocking",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "although half the raw Hasse cycles include a vertex outside the precursor ideal, exact F3 row-span tests show that their character is already compressed into the allowed precursor charge registers; newborn links alone fail as required",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "sharpness and the local Lueder update are explicit postulates, separately tested from the effect",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "raw graph support and register support are reported separately; the Bell verdict uses only the latter",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "exact residuals, operator-Schmidt ranks and Choi negativity are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "a clock compensator is run as a nontrivial spectator-leakage control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "any support violation, Schmidt rank above one or affine instrument residual rejects the Bell completion",
            },
        },
    }
    path = HERE / "cycle_compensator_affine_bell_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("affine", affine)
    print("support", support)
    print("inherited census", inherited_census)
    print(json.dumps(decision, indent=2))
    print("saved", path)
    if not decision["full_affine_register_aware_Bell_gate_passes"]:
        raise AssertionError("full affine register-aware Bell gate failed")
    if not decision["stage4_blocking_test_licensed"]:
        raise AssertionError("stage-four blocking was not licensed")


if __name__ == "__main__":
    main()
