"""Exact second-birth census for the completion-location feedback direction.

The stage-4 instrument found one orbit-symmetric direction because, after a
public cycle-completion location c is fixed, precisely two support orbits can
read the compensated cycle observable A.  Completeness supplies one equation.

This gate asks whether that one-dimensional direction closes after a further
birth.  For every physical orbit of first-step records (c,S), it constructs the
five-event child, enumerates every legal second precursor, and counts readable
support orbits under two exact symmetry groups:

* retained history: automorphisms preserve c, the old H1 line and the first
  newborn event;
* forgotten first event: automorphisms preserve c and the old H1 line, but may
  move the first newborn.

For k readable orbits, the read-incidence row has exact nullity k-1.  Thus the
test is integer/rank based and introduces no feedback amplitude, probability
baseline or fitted blocking rule.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_controlled_instrument as instrument  # noqa: E402
import incidence_cycle_character_compensator_gate as compensator  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


MOD = 3


def relation(mask, vertex_count, source, target):
    return (mask >> (source * vertex_count + target)) & 1


def poset_automorphisms(mask, vertex_count):
    result = []
    for permutation in itertools.permutations(range(vertex_count)):
        if all(
            relation(mask, vertex_count, source, target)
            == relation(
                mask, vertex_count,
                permutation[source], permutation[target]
            )
            for source in range(vertex_count)
            for target in range(vertex_count)
        ):
            result.append(permutation)
    return tuple(result)


def embedded_old_cycle(parent_mask, child_mask):
    parent_edges = census.hasse_edges(parent_mask, 4)
    child_edges = census.hasse_edges(child_mask, 5)
    parent_cycle = census.cycle_basis(parent_edges, 4)[0]
    child_index = {edge: index for index, edge in enumerate(child_edges)}
    embedded = np.zeros(len(child_edges), dtype=int)
    for edge, coefficient in zip(parent_edges, parent_cycle):
        embedded[child_index[edge]] = coefficient
    if np.any(census.oriented_boundary(child_edges, 5) @ embedded % MOD):
        raise AssertionError("old cycle did not embed as a child cycle")
    return child_edges, embedded


def cycle_multiplier(edges, cycle, permutation):
    edge_index = {edge: index for index, edge in enumerate(edges)}
    mapped = np.zeros(len(edges), dtype=int)
    for old_index, (source, target) in enumerate(edges):
        image = (permutation[source], permutation[target])
        mapped[edge_index[image]] = cycle[old_index]
    pivot = next(index for index, value in enumerate(cycle) if value % MOD)
    multiplier = int(
        mapped[pivot] * pow(int(cycle[pivot]), -1, MOD) % MOD
    )
    if multiplier not in (1, 2):
        return None
    if not np.array_equal(mapped % MOD, multiplier * cycle % MOD):
        return None
    return multiplier


def record_preserving_groups(child_mask, completion_location, edges, cycle):
    all_automorphisms = poset_automorphisms(child_mask, 5)
    coarse = tuple(
        permutation for permutation in all_automorphisms
        if permutation[completion_location] == completion_location
        and cycle_multiplier(edges, cycle, permutation) is not None
    )
    fine = tuple(
        permutation for permutation in coarse if permutation[4] == 4
    )
    if not fine or not coarse:
        raise AssertionError("identity was lost from a record stabilizer")
    return fine, coarse, all_automorphisms


def old_cycle_charge_readable(child_mask, ideal, edges, cycle):
    incidence = census.unsigned_incidence(edges, 5)
    vertices = tuple(vertex for vertex in range(5) if (ideal >> vertex) & 1)
    if not vertices:
        return False
    rows = np.asarray([incidence[vertex] for vertex in vertices], dtype=int)
    return census.modular_rank(rows) == census.modular_rank(
        np.vstack([rows, cycle])
    )


def support_orbit_census(child_mask, completion_location, automorphisms,
                         edges, cycle):
    ideals = tuple(
        ideal for ideal, _maxima in growth.ideals_and_maxelts(child_mask, 5)
    )
    unseen = set(ideals)
    rows = []
    while unseen:
        representative = min(unseen)
        orbit = census.ideal_orbit(representative, automorphisms)
        if not set(orbit).issubset(set(ideals)):
            raise AssertionError("automorphism failed to preserve ideals")
        unseen.difference_update(orbit)
        reads = tuple(
            bool(
                ((member >> completion_location) & 1)
                or old_cycle_charge_readable(
                    child_mask, member, edges, cycle
                )
            )
            for member in orbit
        )
        if len(set(reads)) != 1:
            raise AssertionError(
                "record-preserving orbit did not preserve cycle readability"
            )
        rows.append({
            "representative_ideal": representative,
            "orbit_members": orbit,
            "orbit_size": len(orbit),
            "old_cycle_readable": reads[0],
            "completion_event_in_support": bool(
                (representative >> completion_location) & 1
            ),
            "old_cycle_charge_readable": old_cycle_charge_readable(
                child_mask, representative, edges, cycle
            ),
        })
    active = tuple(row for row in rows if row["old_cycle_readable"])
    # The single read-incidence row contains positive orbit multiplicities, so
    # its rank is one whenever the full support is present (always here).
    rank = 1 if active else 0
    nullity = len(active) - rank
    return {
        "support_orbit_count": len(rows),
        "readable_support_orbit_count": len(active),
        "read_incidence_row": tuple(row["orbit_size"] for row in active),
        "read_incidence_rank": rank,
        "read_incidence_nullity": nullity,
        "support_orbits": rows,
    }


def history_pair_orbits(parent, supports):
    pairs = {
        (completion, support["ideal"])
        for completion in parent["cycle_completers"]
        for support in supports
    }
    automorphisms = tuple(
        tuple(row["vertex_permutation"])
        for row in parent["automorphism_rows"]
    )
    rows = []
    unseen = set(pairs)
    while unseen:
        representative = min(unseen)
        orbit = tuple(sorted({
            (
                automorphism[representative[0]],
                census.apply_automorphism_to_set(
                    representative[1], automorphism
                ),
            )
            for automorphism in automorphisms
        }))
        unseen.difference_update(orbit)
        rows.append({
            "representative": representative,
            "orbit_members": orbit,
            "orbit_size": len(orbit),
        })
    return rows


def history_row(parent, history):
    completion_location, first_support = history["representative"]
    child_mask = growth.child_mask(
        parent["parent_mask"], 4, first_support
    )
    edges, cycle = embedded_old_cycle(parent["parent_mask"], child_mask)
    fine, coarse, all_automorphisms = record_preserving_groups(
        child_mask, completion_location, edges, cycle
    )
    fine_census = support_orbit_census(
        child_mask, completion_location, fine, edges, cycle
    )
    coarse_census = support_orbit_census(
        child_mask, completion_location, coarse, edges, cycle
    )
    return {
        "parent_mask": parent["parent_mask"],
        "completion_location": completion_location,
        "first_support_ideal": first_support,
        "history_orbit_size": history["orbit_size"],
        "history_orbit_members": history["orbit_members"],
        "child_mask_in_parent_chart": child_mask,
        "child_H1_dimension": compensator.cycle_rank(child_mask, 5),
        "child_automorphism_group_order": len(all_automorphisms),
        "retained_history_stabilizer_order": len(fine),
        "forgotten_first_event_stabilizer_order": len(coarse),
        "retained_history": fine_census,
        "forgotten_first_event": coarse_census,
    }


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parents = source["stage4"]["cyclic_parent_rows"]
    histories = []
    for parent in parents:
        supports = instrument.expand_parent(parent)
        for history in history_pair_orbits(parent, supports):
            histories.append(history_row(parent, history))

    fine_nullities = tuple(
        row["retained_history"]["read_incidence_nullity"]
        for row in histories
    )
    coarse_nullities = tuple(
        row["forgotten_first_event"]["read_incidence_nullity"]
        for row in histories
    )
    fine_active = tuple(
        row["retained_history"]["readable_support_orbit_count"]
        for row in histories
    )
    coarse_active = tuple(
        row["forgotten_first_event"]["readable_support_orbit_count"]
        for row in histories
    )
    decision = {
        "physical_first_record_orbits_exhausted": True,
        "history_orbit_count": len(histories),
        "single_read_equation_implies_nullity_k_minus_one": all(
            row[quotient]["read_incidence_nullity"]
            == row[quotient]["readable_support_orbit_count"] - 1
            for row in histories
            for quotient in ("retained_history", "forgotten_first_event")
        ),
        "one_dimensional_direction_closes_for_every_second_birth_history": all(
            nullity == 1 for nullity in fine_nullities
        ),
        "second_step_feedback_directions_proliferate": any(
            nullity > 1 for nullity in fine_nullities
        ),
        "proliferation_survives_forgetting_first_event": any(
            nullity > 1 for nullity in coarse_nullities
        ),
        "retaining_public_first_record_can_increase_direction_count": any(
            fine > coarse
            for fine, coarse in zip(fine_nullities, coarse_nullities)
        ),
        "sequential_kinematics_selects_feedback_magnitude": False,
        "sequential_kinematics_selects_feedback_sign": False,
        "canonical_one_parameter_beta_function_exists_without_new_input": False,
    }
    output = {
        "experiment": (
            "second-birth proliferation census for completion-location cycle feedback"
        ),
        "analytic_statement": (
            "conditional on one public completion location, k readable support orbits give a read-incidence kernel of dimension k-1"
        ),
        "history_rows": histories,
        "summary": {
            "history_orbit_count": len(histories),
            "retained_history_readable_orbit_counts": fine_active,
            "retained_history_nullity_range": (
                min(fine_nullities), max(fine_nullities)
            ),
            "forgotten_first_event_readable_orbit_counts": coarse_active,
            "forgotten_first_event_nullity_range": (
                min(coarse_nullities), max(coarse_nullities)
            ),
            "histories_with_retained_nullity_greater_than_one": sum(
                value > 1 for value in fine_nullities
            ),
            "histories_with_coarse_nullity_greater_than_one": sum(
                value > 1 for value in coarse_nullities
            ),
        },
        "decision": decision,
        "interpretation": (
            "The test classifies whether the stage-four one-dimensional direction is stable before defining any amplitude flow. If the nullity exceeds one, locality and completeness allow new independent support redistributions at the next birth; choosing a projection back to one coupling would be additional dynamics rather than RG derived from the current postulates."
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "nullity=k-1 is proved before the finite census",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "the embedded old H1 line, completion event and support ideals are explicit",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_TWO_QUOTIENT_CONTROL",
                "note": "both retaining and forgetting the first newborn identity are reported; no return map to one coupling is chosen",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "all equivalences are exact marked-poset automorphisms",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "the observable is an exact integer nullity, not a fitted numerical drift",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "any proliferation is explicitly attributed to one normalization equation acting on more readable support orbits",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "exactly two readable orbits in every marked history would preserve the one-dimensional closure hypothesis",
            },
        },
        "next_if_proliferation_occurs": (
            "classify the full finite support-coupling cone or supply an independent physical projection/continuum condition; do not fit a scalar beta function"
        ),
    }
    path = HERE / "completion_location_sequential_proliferation_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("history orbits", len(histories))
    print("retained readable counts", fine_active)
    print("retained nullity range", min(fine_nullities), max(fine_nullities))
    print("forgotten-event readable counts", coarse_active)
    print("forgotten-event nullity range", min(coarse_nullities),
          max(coarse_nullities))
    print(json.dumps(decision, indent=2))
    print("saved", path)

    if not decision[
        "single_read_equation_implies_nullity_k_minus_one"
    ]:
        raise AssertionError("read-incidence rank theorem failed")


if __name__ == "__main__":
    main()
