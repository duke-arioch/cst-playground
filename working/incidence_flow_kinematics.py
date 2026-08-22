"""Kinematic and local-covariance gates for the corrected incidence flow."""

import itertools
import json
from pathlib import Path

import numpy as np

import conserved_flow_closure as closure
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


GROUP = joint.GROUP


def rank_mod3(matrix):
    work = np.asarray(matrix, dtype=int).copy() % 3
    row = 0
    for column in range(work.shape[1]):
        pivot = next((r for r in range(row, work.shape[0])
                      if work[r, column] % 3), None)
        if pivot is None:
            continue
        work[[row, pivot]] = work[[pivot, row]]
        work[row] = work[row] * pow(int(work[row, column]), -1, 3) % 3
        for r in range(work.shape[0]):
            if r != row and work[r, column]:
                work[r] = (work[r] - work[r, column] * work[row]) % 3
        row += 1
        if row == work.shape[0]:
            break
    return row


def incidence_invariants(mask, n):
    edges = closure.hasse_edges(mask, n)
    matrix = np.zeros((n, len(edges)), dtype=int)
    for column, (i, j) in enumerate(edges):
        matrix[i, column] = 1
        matrix[j, column] = 1
    rank = rank_mod3(matrix)
    coker_dimension = n - rank
    kernel_dimension = len(edges) - rank
    return dict(
        vertices=n, edges=len(edges), rank_over_f3=rank,
        coker_dimension_per_z3=coker_dimension,
        edge_kernel_dimension_per_z3=kernel_dimension,
        vertex_conserved_character_count=3 ** (2 * coker_dimension),
        edge_cycle_character_count=3 ** (2 * kernel_dimension))


def flow_target(group, mask, charges, edge, element, mode):
    n = len(charges)
    _, _, automorphisms = growth.canon_poset(mask, n)
    raw = list(charges)
    i, j = edge
    raw[i] = int(group.add[raw[i], element])
    if mode == "incidence":
        raw[j] = int(group.add[raw[j], element])
    elif mode == "neutral":
        raw[j] = int(group.add[raw[j], group.neg[element]])
    return growth.canonical_charge(raw, tuple(range(n)), automorphisms,
                                   group.order)


def single_target(group, mask, charges, vertex, element):
    n = len(charges)
    _, _, automorphisms = growth.canon_poset(mask, n)
    raw = list(charges)
    raw[vertex] = int(group.add[raw[vertex], element])
    return growth.canonical_charge(raw, tuple(range(n)), automorphisms,
                                   group.order)


def closure_audit(group, states):
    by_mask = {}
    for mask, charges in states:
        by_mask.setdefault(mask, set()).add(charges)
    counts = {mode: [0, 0] for mode in ("neutral", "incidence", "single")}
    for mask, charge_set in by_mask.items():
        n = len(next(iter(charge_set)))
        edges = closure.hasse_edges(mask, n)
        for charges in charge_set:
            for edge in edges:
                for element in range(1, group.order):
                    for mode in ("neutral", "incidence"):
                        counts[mode][1] += 1
                        counts[mode][0] += int(
                            flow_target(group, mask, charges, edge, element, mode)
                            in charge_set)
            for vertex in range(n):
                for element in range(1, group.order):
                    counts["single"][1] += 1
                    counts["single"][0] += int(
                        single_target(group, mask, charges, vertex, element)
                        in charge_set)
    return {mode: dict(closed=closed, attempted=attempted,
                       fraction=(closed / attempted if attempted else 1.0))
            for mode, (closed, attempted) in counts.items()}


def local_weight_covariance(states):
    disjoint_max = 0.0
    overlap_max = 0.0
    overlap_changed = overlap_total = disjoint_total = 0
    for mask, charges in states:
        n = len(charges)
        for edge in closure.hasse_edges(mask, n):
            for element in range(1, GROUP.order):
                shifted = list(charges)
                for vertex in edge:
                    shifted[vertex] = int(GROUP.add[shifted[vertex], element])
                for _, maxima in growth.ideals_and_maxelts(mask, n):
                    for decorations in itertools.product(
                            range(GROUP.order), repeat=len(maxima)):
                        before = growth.event_weight(
                            GROUP, charges, maxima, decorations)
                        after = growth.event_weight(
                            GROUP, shifted, maxima, decorations)
                        relative = abs(after - before) / max(abs(before), 1e-30)
                        if set(edge).isdisjoint(maxima):
                            disjoint_total += 1
                            disjoint_max = max(disjoint_max, float(relative))
                        else:
                            overlap_total += 1
                            overlap_max = max(overlap_max, float(relative))
                            overlap_changed += int(relative > 1e-12)
    return dict(
        disjoint_comparisons=disjoint_total,
        disjoint_max_relative_residual=disjoint_max,
        overlap_comparisons=overlap_total,
        overlap_changed_fraction=(overlap_changed / overlap_total
                                  if overlap_total else 0.0),
        overlap_max_relative_change=overlap_max)


def main():
    states, _, _ = growth.build_growth(GROUP, 4)
    z2 = growth.cyclic_group(2)
    states_z2, _, _ = growth.build_growth(z2, 4)
    closure_rows = {str(n): closure_audit(GROUP, states[n])
                    for n in range(2, 5)}
    z2_rows = {str(n): closure_audit(z2, states_z2[n])
               for n in range(2, 5)}

    invariants = {}
    for n in range(2, 5):
        invariants[str(n)] = []
        for mask in sorted({state[0] for state in states[n]}):
            row = incidence_invariants(mask, n)
            row["mask"] = mask
            invariants[str(n)].append(row)

    covariance = {str(n): local_weight_covariance(states[n])
                  for n in (2, 3)}
    single_attempted = sum(row["single"]["attempted"]
                           for row in closure_rows.values())
    single_closed = sum(row["single"]["closed"]
                        for row in closure_rows.values())
    coker_h1_counterexample = invariants["2"][1 if len(invariants["2"]) > 1 else 0]
    # Select the one-edge geometry explicitly when present.
    for row in invariants["2"]:
        if row["edges"] == 1:
            coker_h1_counterexample = row
            break

    gates = dict(
        incidence_closure=all(row["incidence"]["fraction"] == 1
                              for row in closure_rows.values()),
        neutral_rejected=all(row["neutral"]["fraction"] == 0
                             for row in closure_rows.values()),
        single_vertex_rejected=(single_closed == 0),
        exponent2_degeneracy=all(
            row["neutral"]["fraction"] == row["incidence"]["fraction"]
            for row in z2_rows.values()),
        disjoint_weight_covariance=all(
            row["disjoint_max_relative_residual"] < 1e-12
            for row in covariance.values()),
        overlap_defect_exists=all(row["overlap_changed_fraction"] > 0
                                  for row in covariance.values()),
        coker_not_ordinary_h1=(
            coker_h1_counterexample["vertex_conserved_character_count"] !=
            coker_h1_counterexample["edge_cycle_character_count"]))

    print("single-site closure: %d/%d" % (single_closed, single_attempted))
    print("Z2 neutral/incidence closure equal:", gates["exponent2_degeneracy"])
    for n, row in covariance.items():
        print("stage %s weights: disjoint residual %.2e; overlap changed %.3f, max %.3g" %
              (n, row["disjoint_max_relative_residual"],
               row["overlap_changed_fraction"], row["overlap_max_relative_change"]))
    print("one-edge coker/H1 character counts: %d / %d" %
          (coker_h1_counterexample["vertex_conserved_character_count"],
           coker_h1_counterexample["edge_cycle_character_count"]))
    for name, passed in gates.items():
        print("PASS" if passed else "FAIL", name)

    output = dict(
        experiment="incidence-flow kinematics and local covariance",
        group="Z3 x Z3", closure=closure_rows, z2_control=z2_rows,
        single_vertex_totals=dict(closed=single_closed, attempted=single_attempted),
        incidence_invariants=invariants, local_weight_covariance=covariance,
        one_edge_coker_vs_h1=coker_h1_counterexample, gates=gates,
        all_gates_pass=all(gates.values()))
    path = Path(__file__).with_name("incidence_flow_kinematics.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("ALL GATES", all(gates.values()))
    print("saved", path)


if __name__ == "__main__":
    main()
