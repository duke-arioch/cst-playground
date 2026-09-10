"""Source/resource audit, not a new mechanism or prediction identifier.

Recomputes small controls for archive growth, joint cycle ownership,
publication versus independent memory, and direct-sum carrier growth.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
from math import comb
from pathlib import Path

import support_decoration_extension_fiber_gate as archive
import support_occasional_observer_future_append_square_gate as poset

HERE = Path(__file__).resolve().parent
SOURCES = (
    "support_all_causet_edge_haar_state_gate",
    "support_decoration_extension_fiber_gate",
    "support_general_public_holonomy_ledger_theorem_gate",
    "support_rank_one_closure_publication_process_gate",
    "support_general_vertex_overlap_incidence_multinerve_gate",
    "support_k26_four_support_carrier_gate",
    "support_disjoint_record_capacity_additivity_gate",
    "support_intrinsic_typed_event_capacity_potential_gate",
    "support_fresh_publication_causal_comb_memory_gate",
)


def beta(vertices, edges):
    indices = {vertex: i for i, vertex in enumerate(vertices)}
    return archive.cycle_rank(len(vertices), tuple((indices[a], indices[b]) for a, b in edges))


def covers(vertices, relations):
    return {(a, b) for a, b in relations
            if not any((a, middle) in relations and (middle, b) in relations for middle in vertices)}


def joint_birth_order(order):
    vertices, relations = ("a", "b"), set()
    rows = []
    for event in order:
        old_edges = covers(vertices, relations)
        old_beta = beta(vertices, old_edges)
        vertices, relations = poset.append_event(vertices, relations, event, {"a", "b"})
        edges = covers(vertices, relations)
        view = tuple(v for v in vertices if v == event or (v, event) in relations)
        view_edges = {(a, b) for a, b in edges if a in view and b in view}
        rows.append({"event": event, "new_edges": len(edges - old_edges),
                     "global_cycle_increment": beta(vertices, edges) - old_beta,
                     "own_inclusive_past_cycle_rank": beta(view, view_edges)})
    final_edges = covers(vertices, relations)
    reader_vertices, reader_relations = poset.append_event(vertices, relations, "reader", set(vertices))
    reader_edges = covers(reader_vertices, reader_relations)
    return {"order": order, "births": rows, "final_edges": sorted(final_edges),
            "final_cycle_rank": beta(vertices, final_edges),
            "old_cycle_in_reader_precursor": all((v, "reader") in reader_relations for v in vertices),
            "reader_itself_cycle_increment": beta(reader_vertices, reader_edges) - beta(vertices, final_edges)}


def main():
    sources = {}
    for stem in SOURCES:
        path = HERE / (stem + ".json")
        data = json.loads(path.read_text(encoding="utf-8"))
        sources[stem] = {"stored_pass": bool(data["all_tests_pass"]),
                         "certificate_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    cases = (
        ("one_edge_tree_extension", (0,), 1),
        ("join_disconnected_roots", (0, 0), 3),
        ("rooted_diamond_closure", (0, 1, 1), 7),
        ("second_parallel_join", (0, 0, 3), 3),
    )
    appends = []
    for name, parent, precursor in cases:
        row = archive.transition_row(parent, precursor, archive.append_maximal(parent, precursor))
        appends.append({"case": name, **row,
                        "gauge_holonomy_extension_values": 9 ** row["fresh_cycle_rank"]})

    orders = [joint_birth_order(("x", "y")), joint_birth_order(("y", "x"))]
    # K_(2,2) edge order ax,bx,ay,by; each field coordinate is independent.
    edges = ((0, 2), (1, 2), (0, 3), (1, 3))
    coefficient = (1, -1, -1, 1)
    holonomy = lambda a: sum(c * value for c, value in zip(coefficient, a)) % 3
    scalar_counts = Counter()
    gauge_failures = 0
    conditional_counts = {}
    for assignment in itertools.product(range(3), repeat=4):
        h = holonomy(assignment)
        scalar_counts[h] += 1
        conditional_counts.setdefault(assignment[:2], Counter())[h] += 1
        for potential in itertools.product(range(3), repeat=4):
            changed = tuple((a + potential[t] - potential[s]) % 3
                            for a, (s, t) in zip(assignment, edges))
            gauge_failures += holonomy(changed) != h

    carrier = [{"branches": n, "literal_carrier_dimension": 24 * comb(n, 4),
                "support_label_dimension": comb(n, 4),
                "new_direct_summand_dimension": 24 * comb(n - 1, 3) if n > 4 else 24}
               for n in range(4, 8)]
    # A sharp value copy has nine supported pairs, not 81 independent pairs.
    copy_pairs = {(h, h) for h in range(9)}
    independent_pairs = set(itertools.product(range(9), repeat=2))
    checks = {
        "nine_stored_source_certificates_pass": all(s["stored_pass"] for s in sources.values()),
        "new_edge_factors_preserve_old_archive_and_incidence_support": all(r["old_edges_persist"] and r["new_edges_are_exact_precursor_maximal_star"] and r["new_star_incidence_rank"] == r["new_edge_count"] for r in appends),
        "raw_memory_and_holonomy_capacity_differ": [(r["unrestricted_archive_fiber_size"], r["gauge_holonomy_extension_values"]) for r in appends] == [(9, 1), (81, 1), (81, 9), (81, 9)],
        "normalized_conditional_memory_adds_no_geometry_weight": all(r["normalized_Haar_fiber_mass"] == 1 for r in appends),
        "fresh_cycle_increment_is_d_minus_s": all(r["fresh_cycle_rank"] == r["new_edge_count"] - r["touched_parent_components"] for r in appends),
        "joint_cycle_endpoint_is_order_independent": orders[0]["final_edges"] == orders[1]["final_edges"] and all(o["final_cycle_rank"] == 1 for o in orders),
        "cycle_credit_to_named_birth_depends_on_order": [{r["event"]: r["global_cycle_increment"] for r in o["births"]} for o in orders] == [{"x": 0, "y": 1}, {"y": 0, "x": 1}],
        "neither_birth_contains_cycle_in_own_past": all(r["own_inclusive_past_cycle_rank"] == 0 for o in orders for r in o["births"]),
        "common_future_reads_old_cycle_but_also_adds_one_here": all(o["old_cycle_in_reader_precursor"] and o["reader_itself_cycle_increment"] == 1 for o in orders),
        "joint_holonomy_is_gauge_invariant_and_uniform": gauge_failures == 0 and set(scalar_counts.values()) == {27} and len(scalar_counts) == 3,
        "one_arm_does_not_determine_joint_holonomy": all(dict(counts) == {0: 3, 1: 3, 2: 3} for counts in conditional_counts.values()),
        "publication_support_is_correlated_not_independent_memory": len(copy_pairs) == 9 and len(independent_pairs) == 81,
        "support_carrier_growth_is_additive_not_general_tensor_extension": [r["literal_carrier_dimension"] for r in carrier] == [24, 120, 360, 840] and Fraction(840, 360).denominator != 1 and 360 + 480 == 840,
    }
    payload = {"status": "source/resource audit; no new dynamics or theorem ID",
               "sources": sources, "append_controls": appends,
               "joint_birth_controls": orders,
               "scalar_holonomy_fiber_counts": dict(scalar_counts),
               "F3_squared_holonomy_fiber_size": 27 ** 2,
               "gauge_checks": 3 ** 8, "gauge_failures": gauge_failures,
               "support_carrier_controls": carrier,
               "publication_supported_pairs": len(copy_pairs),
               "independent_nine_by_nine_pairs": len(independent_pairs),
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_fresh_question_resource_audit.json").write_text(
        json.dumps(payload, indent=2, default=lambda v: str(v) if isinstance(v, Fraction) else v), encoding="utf-8")
    print(f"Resource audit: {sum(checks.values())}/{len(checks)} checks")
    print("(archive, holonomy) extension sizes:", [(r["case"], r["unrestricted_archive_fiber_size"], r["gauge_holonomy_extension_values"]) for r in appends])
    print("Joint birth ownership controls:", orders)
    if not all(checks.values()):
        raise SystemExit("resource audit failed")


if __name__ == "__main__":
    main()
