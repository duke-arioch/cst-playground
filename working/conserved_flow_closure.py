"""Analytic precheck for neutral Hasse-link flows on reachable CST sectors."""

import json
from pathlib import Path

import local_kernel_group_scan as growth
import joint_geometry_charge_cp as joint


GROUP = joint.GROUP


def group_sum(charges):
    total = 0
    for charge in charges:
        total = int(GROUP.add[total, charge])
    return total


def hasse_edges(mask, n):
    hasse = growth.hasse_mask(mask, n)
    return [(i, j) for i in range(n) for j in range(n)
            if (hasse >> (i * n + j)) & 1]


def flow_target(mask, charges, edge, element, mode):
    n = len(charges)
    _, _, automorphisms = growth.canon_poset(mask, n)
    raw = list(charges)
    i, j = edge
    raw[i] = int(GROUP.add[raw[i], element])
    second = GROUP.neg[element] if mode == "neutral" else element
    raw[j] = int(GROUP.add[raw[j], second])
    canonical = growth.canonical_charge(
        raw, tuple(range(n)), automorphisms, GROUP.order)
    return canonical


def stage_audit(states, mode):
    by_mask = {}
    for mask, charges in states:
        by_mask.setdefault(mask, set()).add(charges)
    attempted = closed = conserved = 0
    blocks_without_edges = 0
    for mask, charges_set in by_mask.items():
        edges = hasse_edges(mask, len(next(iter(charges_set))))
        if not edges:
            blocks_without_edges += 1
        for charges in charges_set:
            before = group_sum(charges)
            for edge in edges:
                for element in range(1, GROUP.order):
                    attempted += 1
                    target = flow_target(mask, charges, edge, element, mode)
                    conserved += int(group_sum(target) == before)
                    closed += int(target in charges_set)
    return dict(
        state_count=len(states), geometry_blocks=len(by_mask),
        blocks_without_hasse_edges=blocks_without_edges,
        attempted_flows=attempted, closed_flows=closed,
        closure_fraction=(closed / attempted if attempted else 1.0),
        conservation_fraction=(conserved / attempted if attempted else 1.0))


def main():
    states, _, _ = growth.build_growth(GROUP, 4)
    modes = {}
    for mode in ("neutral", "incidence"):
        rows = {str(n): stage_audit(states[n], mode) for n in range(1, 5)}
        passed = all(row["closure_fraction"] > 0.999999
                     for row in rows.values())
        modes[mode] = dict(stages=rows, closure_pass=passed)
        for n, row in rows.items():
            print("%s stage %s: closure %.6f, group-sum conservation %.6f, flows %d" %
                  (mode, n, row["closure_fraction"],
                   row["conservation_fraction"], row["attempted_flows"]))
    output = dict(
        experiment="reachable-sector flow closure",
        group="Z3 x Z3", modes=modes,
        verdict=("neutral flow invalid; incidence flow is the growth-law motion"
                 if modes["incidence"]["closure_pass"] else
                 "neither proposed flow closes"))
    path = Path(__file__).with_name("conserved_flow_closure.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(output["verdict"])
    print("saved", path)


if __name__ == "__main__":
    main()
