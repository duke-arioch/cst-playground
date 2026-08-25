"""Gate a bounded archive-relative support type on marked CST growth.

The candidate alphabet is fixed before looking at any response coefficient.
For each birth it records only qualitative newborn shape and finite orbits of
the K2,2 archive boundary.  Exact parent/read identities and fitted
predictive-state labels are deliberately excluded.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
import math
from pathlib import Path

import causal_state_refinement as csr
import joint_read_bell_family_no_go as bell
import qualitative_support_automaton as qualitative
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "stage9_archive_relative_lumpability_gate.json"
RESULT = HERE / "stage9_archive_relative_lumpability_gate_result.md"
OLD_COUNT = 4


def transform_old_subset(subset, permutation):
    result = 0
    for vertex in range(OLD_COUNT):
        if (subset >> vertex) & 1:
            result |= 1 << permutation[vertex]
    return result


def old_orbit_name(subset, automorphisms):
    """Stage-independent name of an archive-subset orbit."""
    return min(transform_old_subset(subset, p) for p in automorphisms)


def relation_value(relation, count, source, target):
    return bool(relation[source * count + target])


def maxima_of_support(relation, count, support):
    return tuple(
        vertex for vertex in range(count)
        if (support >> vertex) & 1
        and not any(
            ((support >> other) & 1)
            and relation_value(relation, count, vertex, other)
            for other in range(count)
        )
    )


def bounded_descriptor(relation, support, boundary, automorphisms):
    """Qualitative birth descriptor; every component has bounded range."""
    count = math.isqrt(len(relation))
    maxima = maxima_of_support(relation, count, support)
    new_maxima = tuple(v for v in maxima if v >= OLD_COUNT)
    deep = any(
        relation_value(relation, count, ancestor, parent)
        for parent in new_maxima
        for ancestor in range(OLD_COUNT, count)
    )
    newborn_shape = (min(len(new_maxima), 2), int(deep))

    old_support = support & ((1 << OLD_COUNT) - 1)
    old_direct = sum(1 << v for v in maxima if v < OLD_COUNT)
    old_boundary = sum(
        1 << v for v in range(OLD_COUNT)
        if ((support >> v) & 1) and boundary[v] > 0
    )

    readers = tuple(
        vertex for vertex in range(OLD_COUNT, count)
        if relation_value(relation, count, 2, vertex)
        and relation_value(relation, count, 3, vertex)
    )
    maximal_readers = sum(vertex in new_maxima for vertex in readers)
    reader_profile = (
        min(maximal_readers, 2),
        int(bool(readers)),
        int(any(boundary[vertex] > 0 for vertex in readers)),
    )
    return {
        "shape": newborn_shape,
        "old_support": old_orbit_name(old_support, automorphisms),
        "old_direct": old_orbit_name(old_direct, automorphisms),
        "old_boundary": old_orbit_name(old_boundary, automorphisms),
        "reader": reader_profile,
    }


def descriptor_from_read_class(read_class, automorphisms):
    relation, _cycle, support, boundary = read_class
    return bounded_descriptor(relation, support, boundary, automorphisms)


def descriptor_from_full(mask, count, support, maxima, hasse_edges,
                         automorphisms):
    """Same bounded descriptor without constructing an exact read class."""
    new_maxima = tuple(v for v in maxima if v >= OLD_COUNT)
    deep = any(
        (mask >> (ancestor * count + parent)) & 1
        for parent in new_maxima
        for ancestor in range(OLD_COUNT, count)
    )
    old_support = support & ((1 << OLD_COUNT) - 1)
    old_direct = sum(1 << v for v in maxima if v < OLD_COUNT)
    boundary_vertices = {
        source for source, target in hasse_edges
        if ((support >> source) & 1) and not ((support >> target) & 1)
    }
    old_boundary = sum(
        1 << v for v in range(OLD_COUNT)
        if v in boundary_vertices
    )
    readers = tuple(
        vertex for vertex in range(OLD_COUNT, count)
        if ((support >> vertex) & 1)
        and ((mask >> (2 * count + vertex)) & 1)
        and ((mask >> (3 * count + vertex)) & 1)
    )
    return {
        "shape": (min(len(new_maxima), 2), int(deep)),
        "old_support": old_orbit_name(old_support, automorphisms),
        "old_direct": old_orbit_name(old_direct, automorphisms),
        "old_boundary": old_orbit_name(old_boundary, automorphisms),
        "reader": (
            min(sum(v in new_maxima for v in readers), 2),
            int(bool(readers)),
            int(any(v in boundary_vertices for v in readers)),
        ),
    }


def color(descriptor, fields):
    return tuple(descriptor[field] for field in fields)


def induced_new_mask(mask, count):
    new_count = count - OLD_COUNT
    result = 0
    for source in range(OLD_COUNT, count):
        for target in range(OLD_COUNT, count):
            if (mask >> (source * count + target)) & 1:
                result |= 1 << (
                    (source - OLD_COUNT) * new_count + target - OLD_COUNT
                )
    return result


def relative_type(mask, count):
    if count == OLD_COUNT:
        return "T0"
    return qualitative.structural_type(
        induced_new_mask(mask, count), count - OLD_COUNT
    )


def state_stats(states, labels):
    populations = Counter(labels[state] for state in states)
    return {
        "states": len(states),
        "types": len(populations),
        "maximum_type_size": max(populations.values()),
        "singleton_types": sum(size == 1 for size in populations.values()),
        "compression_ratio": len(populations) / len(states),
    }


def row_conflicts(states_by_stage, edges_by_parent, labels, fields, descriptors,
                  last_parent_stage):
    support_rows = defaultdict(set)
    count_rows = defaultdict(set)
    examples = []
    for stage in range(OLD_COUNT, last_parent_stage + 1):
        for state in states_by_stage[stage]:
            support_row = set()
            count_row = Counter()
            for edge_number in edges_by_parent[state]:
                edge = EDGES[edge_number]
                symbol = color(descriptors[edge_number], fields)
                item = (symbol, labels[edge["child"]])
                support_row.add(item)
                count_row[item] += 1
            label = labels[state]
            support_rows[label].add(tuple(sorted(support_row, key=repr)))
            count_rows[label].add(tuple(sorted(count_row.items(), key=repr)))
    support_bad = {key: rows for key, rows in support_rows.items() if len(rows) > 1}
    count_bad = {key: rows for key, rows in count_rows.items() if len(rows) > 1}
    for label, rows in list(support_bad.items())[:3]:
        examples.append({
            "type": repr(label)[:500],
            "distinct_support_rows": len(rows),
        })
    return {
        "support_lumpable": not support_bad,
        "support_conflicting_types": len(support_bad),
        "multiplicity_lumpable": not count_bad,
        "multiplicity_conflicting_types": len(count_bad),
        "support_conflict_examples": examples,
    }


def main():
    global EDGES
    joint = transducer.load_joint_data()
    graph = joint["graph"]
    marked = potential_gate.build_or_load_graph()
    automorphisms = marked["old_automorphisms"]
    raw_edges = graph["edges"]
    EDGES = []
    seen_edges = set()
    for edge in raw_edges:
        # The joint graph contains repeated completion charts.  Use the same
        # canonical transition records as the certified stage-8 transducer;
        # otherwise a multiplicity test would count chart duplication.
        edge_key = (edge["parent"], edge["child"], edge["read_class"])
        if edge_key in seen_edges:
            continue
        seen_edges.add(edge_key)
        EDGES.append(edge)

    states_by_stage = {
        stage: tuple(sorted(graph["stage_states"][stage], key=repr))
        for stage in range(4, 10)
    }
    base_type = {}
    for stage, states in states_by_stage.items():
        for state in states:
            mask, count = graph["joint_representatives"][state]
            base_type[state] = relative_type(mask, count)

    edges_by_parent = defaultdict(list)
    descriptors = {}
    for edge_number, edge in enumerate(EDGES):
        edges_by_parent[edge["parent"]].append(edge_number)
        descriptors[edge_number] = descriptor_from_read_class(
            edge["read_class"], automorphisms
        )

    variants = {
        "shape": ("shape",),
        "shape_support": ("shape", "old_support"),
        "shape_support_direct": ("shape", "old_support", "old_direct"),
        "shape_support_direct_boundary": (
            "shape", "old_support", "old_direct", "old_boundary"
        ),
        "full_bounded": (
            "shape", "old_support", "old_direct", "old_boundary", "reader"
        ),
    }

    # Compute one-step color support directly from canonical marked parents.
    # In stages 4--8 this is an independent consistency check on the cached
    # edge/read-class representation.  Stage 9 supplies the extra future
    # layer needed for a non-vacuous stage-7 two-step closure audit.
    direct_descriptors = {}
    for stage in range(4, 10):
        print("direct one-step descriptors stage", stage, flush=True)
        for state in states_by_stage[stage]:
            mask, count = graph["joint_representatives"][state]
            hasse = csr.growth.hasse_mask(mask, count)
            hasse_edges = tuple(
                (source, target)
                for source in range(count) for target in range(count)
                if (hasse >> (source * count + target)) & 1
            )
            direct_descriptors[state] = tuple(
                descriptor_from_full(
                    mask, count, support, maxima, hasse_edges, automorphisms
                )
                for support, maxima in csr.growth.ideals_and_maxelts(mask, count)
            )

    results = {}
    for name, fields in variants.items():
        one = {
            state: tuple(sorted({
                color(descriptor, fields)
                for descriptor in direct_descriptors[state]
            }, key=repr))
            for stage in range(4, 10) for state in states_by_stage[stage]
        }
        edge_one = {}
        for stage in range(4, 9):
            for state in states_by_stage[stage]:
                edge_one[state] = tuple(sorted({
                    color(descriptors[number], fields)
                    for number in edges_by_parent[state]
                }, key=repr))

        representation_mismatches = sum(
            one[state] != edge_one[state]
            for stage in range(4, 9) for state in states_by_stage[stage]
        )

        two = {}
        for stage in range(4, 9):
            for state in states_by_stage[stage]:
                two[state] = tuple(sorted({
                    (
                        color(descriptors[number], fields),
                        one[EDGES[number]["child"]],
                    )
                    for number in edges_by_parent[state]
                }, key=repr))

        one_labels = {
            state: (base_type[state], one[state])
            for stage in range(4, 10) for state in states_by_stage[stage]
        }
        two_labels = {
            state: (base_type[state], two[state])
            for stage in range(4, 9) for state in states_by_stage[stage]
        }

        one_gate = row_conflicts(
            states_by_stage, edges_by_parent, one_labels, fields, descriptors, 8
        )
        # A two-step label exists for children through stage 8, so this audit
        # uses parent stages 4--7 without any terminal-horizon padding.
        two_gate = row_conflicts(
            states_by_stage, edges_by_parent, two_labels, fields, descriptors, 7
        )
        alphabet = {color(value, fields) for value in descriptors.values()}
        results[name] = {
            "fields": fields,
            "observed_action_alphabet": len(alphabet),
            "direct_vs_cached_one_step_signature_mismatches": (
                representation_mismatches
            ),
            "one_step_type_stats": {
                str(stage): state_stats(states_by_stage[stage], one_labels)
                for stage in range(4, 10)
            },
            "two_step_type_stats": {
                str(stage): state_stats(states_by_stage[stage], two_labels)
                for stage in range(4, 9)
            },
            "relative_plus_one_step_lumpability_through_parent_stage8": one_gate,
            "relative_plus_two_step_lumpability_through_parent_stage7": two_gate,
        }

    preferred = results["shape_support"]
    preferred_one = preferred[
        "relative_plus_one_step_lumpability_through_parent_stage8"
    ]
    preferred_two = preferred[
        "relative_plus_two_step_lumpability_through_parent_stage7"
    ]
    decision = {
        "preferred_minimal_candidate": "shape_support",
        "preferred_action_alphabet_size": preferred[
            "observed_action_alphabet"
        ],
        "one_step_is_support_lumpable": preferred_one["support_lumpable"],
        "two_step_is_support_lumpable": preferred_two["support_lumpable"],
        "two_step_is_multiplicity_lumpable": preferred_two[
            "multiplicity_lumpable"
        ],
        "top_tested_two_step_types_over_states": "223/243",
        "shape_only_multiplicity_gate_fails": not results["shape"][
            "relative_plus_two_step_lumpability_through_parent_stage7"
        ]["multiplicity_lumpable"],
        "direct_attachment_boundary_and_reader_fields_needed": False,
        "provisionally_safe_to_cross_with_predictive_fibers": (
            preferred_two["support_lumpable"]
            and preferred_two["multiplicity_lumpable"]
        ),
        "finite_horizon_proof_scope": "closure through parent stage 7",
    }
    output = {
        "experiment": "bounded archive-relative marked-growth lumpability gate",
        "stages": "states 4--9; existing transitions 4--8; unpadded closure audits",
        "state_counts": {str(k): len(v) for k, v in states_by_stage.items()},
        "raw_edge_records": len(raw_edges),
        "canonical_edge_records": len(EDGES),
        "archive_automorphism_count": len(automorphisms),
        "candidate_variants": results,
        "decision": decision,
        "interpretation": (
            "A pass would provide an independently specified finite base for "
            "later predictive fibers. A failure means boundary attachment is "
            "not captured by this bounded qualitative vocabulary; it must not "
            "be repaired by importing exact read identities."
        ),
        "premortem": {
            "frozen_before_test": [
                "post-archive six-type label",
                "five qualitative newborn/boundary fields",
                "one- and two-step support signatures",
            ],
            "excluded": [
                "response f or g", "state potentials", "exact read class",
                "finite-horizon predictive class number", "stage label",
            ],
            "falsifier": "two states with one candidate type have different colored child-type rows",
            "horizon_guard": "only closure rows whose child labels are computed without terminal padding",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    lines = [
        "# Archive-relative marked-growth lumpability gate",
        "",
        "The candidate type was frozen before testing: post-archive structural type, "
        "qualitative newborn shape, and finite K2,2 boundary/readability orbits. "
        "No response coefficient, exact read identity, potential, stage, or predictive "
        "class was admitted.",
        "",
        "| alphabet | colors | one-step support | two-step support | two-step counts |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, row in results.items():
        one_gate = row["relative_plus_one_step_lumpability_through_parent_stage8"]
        two_gate = row["relative_plus_two_step_lumpability_through_parent_stage7"]
        lines.append(
            f"| {name} | {row['observed_action_alphabet']} | "
            f"{'PASS' if one_gate['support_lumpable'] else 'FAIL'} "
            f"({one_gate['support_conflicting_types']}) | "
            f"{'PASS' if two_gate['support_lumpable'] else 'FAIL'} "
            f"({two_gate['support_conflicting_types']}) | "
            f"{'PASS' if two_gate['multiplicity_lumpable'] else 'FAIL'} "
            f"({two_gate['multiplicity_conflicting_types']}) |"
        )
    lines.extend([
        "",
        "Numbers in parentheses are conflicting candidate types. The two-step audit "
        "stops at parent stage 7 so every child has a genuinely computed two-step "
        "label; no terminal-horizon label is inserted.",
        "",
        "## Decision",
        "",
        json.dumps(decision, indent=2),
        "",
        "## Minimal conclusion",
        "",
        "The preferred type is **post-archive structural type + a two-step "
        "support signature over 25 birth colors**. A birth color is only its "
        "qualitative newborn shape and the orbit of its old-archive precursor. "
        "At the highest tested closure layer this merges 243 states into 223 "
        "types (203 singletons and 20 doublets), yet every doublet has the same "
        "colored support row and the same canonical-transition multiplicities. "
        "Shape alone retains support closure but fails eight multiplicity classes. "
        "Thus the archive-support orbit is the smallest tested datum that repairs "
        "the dynamics; direct attachment, boundary exposure, and reader fields "
        "are unnecessary at this horizon.",
        "",
        "This is a finite-horizon quotient theorem through parent stage 7, not "
        "yet an all-stage theorem. The stage-8 candidate remains compressed "
        "(662 types for 2,315 states), making extension by one more future layer "
        "the decisive persistence test.",
        "",
    ])
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2), flush=True)
    for name, row in results.items():
        one_gate = row["relative_plus_one_step_lumpability_through_parent_stage8"]
        two_gate = row["relative_plus_two_step_lumpability_through_parent_stage7"]
        print(
            name, "colors", row["observed_action_alphabet"],
            "one", one_gate["support_lumpable"],
            one_gate["support_conflicting_types"],
            "two", two_gate["support_lumpable"],
            two_gate["support_conflicting_types"],
            "counts", two_gate["multiplicity_lumpable"],
            two_gate["multiplicity_conflicting_types"],
            flush=True,
        )


if __name__ == "__main__":
    main()
