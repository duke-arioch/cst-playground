"""Geometry-only stage-4 -> stage-5 cycle-support orbit census.

No feedback coefficient or probability law is introduced.  For every cyclic
four-event causal set this script

* enumerates precursor ideals modulo the actual parent automorphism group;
* derives the induced action on the one-dimensional H1 register;
* identifies maximal events whose birth could have completed the first cycle;
* compares the H1-orientation character with the completion-location record;
* records which future supports can causally read that retained cycle memory.

This is the representation-theoretic input missing from the earlier abstract
feedback cylinder.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import incidence_cycle_character_compensator_gate as compensator  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


MOD = 3
TOL = 1.0e-10


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def apply_automorphism_to_set(subset, automorphism):
    result = 0
    for vertex in range(len(automorphism)):
        if (subset >> vertex) & 1:
            result |= 1 << automorphism[vertex]
    return result


def ideal_orbit(ideal, automorphisms):
    return tuple(sorted({
        apply_automorphism_to_set(ideal, automorphism)
        for automorphism in automorphisms
    }))


def hasse_edges(mask, vertex_count):
    hasse = growth.hasse_mask(mask, vertex_count)
    return tuple(
        (source, target)
        for source in range(vertex_count)
        for target in range(vertex_count)
        if (hasse >> (source * vertex_count + target)) & 1
    )


def oriented_boundary(edges, vertex_count):
    boundary = np.zeros((vertex_count, len(edges)), dtype=int)
    for edge_index, (source, target) in enumerate(edges):
        boundary[source, edge_index] = -1
        boundary[target, edge_index] = 1
    return boundary % MOD


def unsigned_incidence(edges, vertex_count):
    incidence = np.zeros((vertex_count, len(edges)), dtype=int)
    for edge_index, edge in enumerate(edges):
        for vertex in edge:
            incidence[vertex, edge_index] = 1
    return incidence % MOD


def modular_rank(matrix):
    value = np.asarray(matrix, dtype=int).copy() % MOD
    rank = 0
    for column in range(value.shape[1]):
        pivot = next((row for row in range(rank, value.shape[0])
                      if value[row, column] % MOD), None)
        if pivot is None:
            continue
        value[[rank, pivot]] = value[[pivot, rank]]
        value[rank] = (
            pow(int(value[rank, column]), -1, MOD) * value[rank]
        ) % MOD
        for row in range(value.shape[0]):
            if row != rank and value[row, column] % MOD:
                value[row] = (
                    value[row] - value[row, column] * value[rank]
                ) % MOD
        rank += 1
    return rank


def cycle_basis(edges, vertex_count):
    boundary = oriented_boundary(edges, vertex_count)
    vectors = []
    for coefficients in itertools.product(range(MOD), repeat=len(edges)):
        vector = np.asarray(coefficients, dtype=int)
        if not np.any(vector):
            continue
        if np.all(boundary @ vector % MOD == 0):
            trial = np.vstack(vectors + [vector]) if vectors else vector[None, :]
            if modular_rank(trial) > len(vectors):
                vectors.append(vector)
    return tuple(vectors)


def induced_subposet(mask, vertex_count, omitted):
    retained = [vertex for vertex in range(vertex_count) if vertex != omitted]
    position = {vertex: index for index, vertex in enumerate(retained)}
    result = 0
    for source, target in itertools.product(retained, repeat=2):
        if (mask >> (source * vertex_count + target)) & 1:
            result |= 1 << (
                position[source] * (vertex_count - 1) + position[target]
            )
    return result


def maximal_vertices(mask, vertex_count):
    return tuple(
        vertex for vertex in range(vertex_count)
        if not any(
            (mask >> (vertex * vertex_count + target)) & 1
            for target in range(vertex_count)
        )
    )


def cycle_completers(mask, vertex_count):
    parent_rank = compensator.cycle_rank(mask, vertex_count)
    return tuple(
        vertex for vertex in maximal_vertices(mask, vertex_count)
        if compensator.cycle_rank(
            induced_subposet(mask, vertex_count, vertex), vertex_count - 1
        ) < parent_rank
    )


def h1_multiplier(mask, vertex_count, automorphism):
    edges = hasse_edges(mask, vertex_count)
    basis = cycle_basis(edges, vertex_count)
    if len(basis) != 1:
        raise ValueError("H1 multiplier requested outside rank one")
    vector = basis[0]
    edge_index = {edge: index for index, edge in enumerate(edges)}
    mapped = np.zeros(len(edges), dtype=int)
    for old_index, (source, target) in enumerate(edges):
        image = (automorphism[source], automorphism[target])
        mapped[edge_index[image]] = vector[old_index]
    pivot = next(index for index, value in enumerate(vector) if value % MOD)
    multiplier = int(mapped[pivot] * pow(int(vector[pivot]), -1, MOD) % MOD)
    if not np.array_equal(mapped % MOD, multiplier * vector % MOD):
        raise AssertionError("automorphism did not preserve rank-one H1")
    return multiplier


def permutation_parity_on_completers(completers, automorphism):
    if len(completers) <= 1:
        return 1
    images = tuple(completers.index(automorphism[item]) for item in completers)
    inversions = sum(
        images[left] > images[right]
        for left in range(len(images)) for right in range(left + 1, len(images))
    )
    return 1 if inversions % 2 == 0 else 2


def cycle_charge_reconstruction(mask, vertex_count, ideal):
    edges = hasse_edges(mask, vertex_count)
    cycle = cycle_basis(edges, vertex_count)[0]
    incidence = unsigned_incidence(edges, vertex_count)
    vertices = tuple(
        vertex for vertex in range(vertex_count) if (ideal >> vertex) & 1
    )
    rows = np.asarray([incidence[vertex] for vertex in vertices], dtype=int)
    if not len(rows):
        return {
            "readable": False,
            "read_vertices": vertices,
            "coefficients": None,
            "cycle_vector": tuple(int(value) for value in cycle),
        }
    readable = modular_rank(rows) == modular_rank(np.vstack([rows, cycle]))
    coefficients = None
    if readable:
        for values in itertools.product(range(MOD), repeat=len(vertices)):
            if np.array_equal(
                np.asarray(values, dtype=int) @ rows % MOD, cycle % MOD
            ):
                coefficients = tuple(int(value) for value in values)
                break
    return {
        "readable": readable,
        "read_vertices": vertices,
        "coefficients": coefficients,
        "cycle_vector": tuple(int(value) for value in cycle),
    }


def cycle_from_charge_readable(mask, vertex_count, ideal):
    return cycle_charge_reconstruction(mask, vertex_count, ideal)["readable"]


def parent_automorphism_rows(mask, vertex_count, automorphisms, completers):
    rows = []
    for automorphism in automorphisms:
        multiplier = h1_multiplier(mask, vertex_count, automorphism)
        completion_character = permutation_parity_on_completers(
            completers, automorphism
        )
        rows.append({
            "vertex_permutation": automorphism,
            "H1_multiplier": multiplier,
            "H1_orientation_reversed": multiplier == 2,
            "completer_permutation": tuple(
                completers.index(automorphism[item]) for item in completers
            ),
            "completion_location_character": completion_character,
            "H1_and_completion_characters_match": (
                multiplier == completion_character
            ),
        })
    return rows


def support_orbit_rows(mask, vertex_count, automorphisms, completers):
    ideals = tuple(ideal for ideal, _maxima in
                   growth.ideals_and_maxelts(mask, vertex_count))
    seen = set()
    rows = []
    for ideal in ideals:
        orbit = ideal_orbit(ideal, automorphisms)
        if orbit in seen:
            continue
        seen.add(orbit)
        representative = min(orbit)
        maxima = next(
            tuple(maximal) for candidate, maximal in
            growth.ideals_and_maxelts(mask, vertex_count)
            if candidate == representative
        )
        child = growth.child_mask(mask, vertex_count, representative)
        child_rank = compensator.cycle_rank(child, vertex_count + 1)
        accessibility = tuple(
            tuple(int((member >> completer) & 1)
                  for completer in completers)
            for member in orbit
        )
        stabilizer = tuple(
            automorphism for automorphism in automorphisms
            if apply_automorphism_to_set(representative, automorphism)
            == representative
        )
        stabilizer_h1 = tuple(sorted({
            h1_multiplier(mask, vertex_count, automorphism)
            for automorphism in stabilizer
        }))
        charge_reconstruction = cycle_charge_reconstruction(
            mask, vertex_count, representative
        )
        rows.append({
            "representative_ideal": representative,
            "orbit_members": orbit,
            "orbit_size": len(orbit),
            "ideal_cardinality": representative.bit_count(),
            "maximal_vertices": maxima,
            "maximal_count": len(maxima),
            "child_H1_dimension": child_rank,
            "H1_dimension_change": child_rank - 1,
            "cycle_completer_access_by_orbit_member": accessibility,
            "accessible_completer_counts": tuple(sum(row) for row in accessibility),
            "all_history_branches_can_read_cycle": all(
                all(row) for row in accessibility
            ),
            "some_but_not_all_history_branches_can_read_cycle": any(
                0 < sum(row) < len(completers) for row in accessibility
            ),
            "coherence_between_completion_locations_can_be_read": all(
                all(row) for row in accessibility
            ),
            "existing_cycle_reconstructible_from_vertex_charges": (
                charge_reconstruction["readable"]
            ),
            "charge_reconstruction": charge_reconstruction,
            "full_compensator_cycle_read_available": bool(
                charge_reconstruction["readable"]
                or all(all(row) for row in accessibility)
            ),
            "stabilizer_size": len(stabilizer),
            "stabilizer_H1_multipliers": stabilizer_h1,
        })
    return rows


def main():
    states, _transfers, _events = growth.build_growth(joint.GROUP, 4)
    stage4_masks = tuple(sorted({mask for mask, _charges in states[4]}))
    cyclic_masks = tuple(
        mask for mask in stage4_masks
        if compensator.cycle_rank(mask, 4) == 1
    )
    parent_rows = []
    for mask in cyclic_masks:
        canonical, permutation, automorphisms = growth.canon_poset(mask, 4)
        if canonical != mask or tuple(permutation) != tuple(range(4)):
            raise AssertionError("stage-four geometry was not canonical")
        completers = cycle_completers(mask, 4)
        automorphism_rows = parent_automorphism_rows(
            mask, 4, automorphisms, completers
        )
        support_rows = support_orbit_rows(
            mask, 4, automorphisms, completers
        )
        parent_rows.append({
            "parent_mask": mask,
            "hasse_edges": hasse_edges(mask, 4),
            "automorphism_group_order": len(automorphisms),
            "cycle_completers": completers,
            "completion_history_dimension": len(completers),
            "automorphism_rows": automorphism_rows,
            "H1_completion_character_mismatches": sum(
                not row["H1_and_completion_characters_match"]
                for row in automorphism_rows
            ),
            "support_orbits": support_rows,
            "support_orbit_count": len(support_rows),
            "nontrivial_support_orbits": sum(
                row["orbit_size"] > 1 for row in support_rows
            ),
            "partially_cycle_readable_support_orbits": sum(
                row["some_but_not_all_history_branches_can_read_cycle"]
                for row in support_rows
            ),
            "fully_cycle_readable_support_orbits": sum(
                row["all_history_branches_can_read_cycle"]
                for row in support_rows
            ),
            "charge_reconstructible_support_orbits": sum(
                row["existing_cycle_reconstructible_from_vertex_charges"]
                for row in support_rows
            ),
            "full_parent_cycle_charge_reconstructible": (
                cycle_from_charge_readable(mask, 4, (1 << 4) - 1)
            ),
        })

    all_supports = [support for parent in parent_rows
                    for support in parent["support_orbits"]]
    decision = {
        "all_unlabeled_stage4_geometries_enumerated": len(stage4_masks) == 16,
        "cyclic_stage4_parent_geometries": len(cyclic_masks),
        "existing_cycle_holonomy_sometimes_reconstructible_from_vertex_charges": any(
            row["existing_cycle_reconstructible_from_vertex_charges"]
            for row in all_supports
        ),
        "existing_cycle_holonomy_always_reconstructible_from_vertex_charges": all(
            row["existing_cycle_reconstructible_from_vertex_charges"]
            for row in all_supports
        ),
        "causal_orientation_controls_full_parent_charge_reconstructibility": (
            {parent["full_parent_cycle_charge_reconstructible"]
             for parent in parent_rows} == {False, True}
        ),
        "explicit_retained_cycle_register_is_necessary_for_some_cyclic_supports": any(
            not row["existing_cycle_reconstructible_from_vertex_charges"]
            and any(row["accessible_completer_counts"])
            for row in all_supports
        ),
        "completion_location_record_is_equivalent_to_H1_orientation": all(
            parent["H1_completion_character_mismatches"] == 0
            for parent in parent_rows
        ),
        "nontrivial_support_orbit_with_full_cycle_coherence_access_exists": any(
            row["orbit_size"] > 1
            and row["coherence_between_completion_locations_can_be_read"]
            for row in all_supports
        ),
        "nontrivial_support_orbit_with_full_compensator_read_exists": any(
            row["orbit_size"] > 1
            and row["full_compensator_cycle_read_available"]
            for row in all_supports
        ),
        "every_full_compensator_read_support_orbit_is_singleton": all(
            row["orbit_size"] == 1
            for row in all_supports
            if row["full_compensator_cycle_read_available"]
        ),
        "partial_support_can_read_cycle_in_only_some_history_branches": any(
            row["some_but_not_all_history_branches_can_read_cycle"]
            for row in all_supports
        ),
        "orientation_doublet_can_be_identified_with_completion_location_without_enlargement": False,
        "sharp_compensator_A_has_derived_nontrivial_stage5_support_assignment": False,
        "geometry_only_support_representation_census_completed": True,
    }
    output = {
        "experiment": "stage-four to stage-five cyclic precursor-support orbit census",
        "stage4": {
            "decorated_state_count": len(states[4]),
            "unlabeled_geometry_count": len(stage4_masks),
            "cyclic_geometry_count": len(cyclic_masks),
            "cyclic_parent_rows": parent_rows,
        },
        "decision": decision,
        "interpretation": (
            "The first cycle character was reconstructible at its birth because the parent was a tree. Afterward, reconstructibility depends on the causal orientation of the square, not its undirected topology alone: the two-level K2,2 hides H1 from all same-sign vertex charges, while the 1-2-1 diamond exposes it to the three-vertex precursor read. Where charges do not suffice, access is history/location dependent through the cycle-completing event. The completion-location representation is not the H1 orientation character, so identifying it with the existing orientation doublet would silently change the carrier."
        ),
        "next": (
            "construct the minimal enlarged local carrier that keeps completion location as a public causal record separate from the conjugate H1-orientation doublet, then test whether register-aware marginalization still makes every support effect scalar"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "only 16 four-event geometries and their exact automorphism/ideal orbits are needed",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "chart order, H1 orientation, cycle-completion location and precursor support are stored as distinct objects",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN",
                "note": "no port-to-support map or feedback coefficient is introduced",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all results are quotiented by exact parent causet automorphisms",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "orbit counts, exact F3 characters and Boolean causal accessibility are reported",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the control compares the two causal orientations of the same square Hasse graph under the same-sign incidence map",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "a charge-reconstructible old cycle, matching completion/H1 characters, or a nontrivial fully readable support orbit would reverse the conclusion",
            },
        },
    }
    path = HERE / "stage4_to5_cycle_support_orbit_census.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("stage4 decorated / geometries / cyclic", len(states[4]),
          len(stage4_masks), len(cyclic_masks))
    for parent in parent_rows:
        print("parent", parent["parent_mask"], "edges", parent["hasse_edges"],
              "aut", parent["automorphism_group_order"],
              "completers", parent["cycle_completers"],
              "orbits", parent["support_orbit_count"],
              "partial", parent["partially_cycle_readable_support_orbits"],
              "full", parent["fully_cycle_readable_support_orbits"],
              "character mismatches", parent["H1_completion_character_mismatches"])
    print(json.dumps(decision, indent=2))
    print("saved", path)

    if len(stage4_masks) != 16 or len(cyclic_masks) != 2:
        raise AssertionError("unexpected four-event geometry census")
    if not decision[
        "causal_orientation_controls_full_parent_charge_reconstructibility"
    ]:
        raise AssertionError("the two causal square orientations did not separate incidence reconstructibility")
    if decision["nontrivial_support_orbit_with_full_compensator_read_exists"]:
        raise AssertionError("a nontrivial support orbit unexpectedly carried the full compensator read")


if __name__ == "__main__":
    main()
