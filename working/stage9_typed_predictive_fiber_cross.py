"""Cross the stage-9 obstruction cone with the archive-relative control base.

The control base is the independently derived two-step type over the minimal
25-color alphabet (newborn shape x K2,2 precursor orbit).  Predictive
refinement is then performed inside each base type.  Three observation modes
separate the structural obstruction from bounded-response and exact-read
effects.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import pickle
from pathlib import Path

import stage8_f_crdt_frontier_gate as frontier
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate
import stage9_archive_relative_lumpability_gate as archive
import stage9_decorated_zero_sector_gate as zero_gate
import stage9_frozen_interface_census as frozen_census


HERE = Path(__file__).resolve().parent
BASE_CACHE = HERE / "stage9_archive_relative_base_cache.pkl"
SEPARATOR_CACHE = HERE / "stage9_conflict_separator_cache.pkl"
OUTPUT = HERE / "stage9_typed_predictive_fiber_cross.json"
RESULT = HERE / "stage9_typed_predictive_fiber_cross_result.md"
STAGES = tuple(range(4, 9))
FIELDS = ("shape", "old_support")


def fraction_key(value):
    value = Fraction(value)
    return value.numerator, value.denominator


def canonical_edges(graph):
    records = []
    seen = set()
    for edge in graph["edges"]:
        key = edge["parent"], edge["child"], edge["read_class"]
        if key in seen:
            continue
        seen.add(key)
        records.append(edge)
    return records


def build_base(graph, marked, edges, states_by_stage):
    expected = {
        "version": 1,
        "fields": FIELDS,
        "state_counts": {stage: len(states_by_stage[stage]) for stage in STAGES},
        "canonical_edge_count": len(edges),
    }
    if BASE_CACHE.exists():
        with BASE_CACHE.open("rb") as handle:
            cached = pickle.load(handle)
        if cached.get("metadata") == expected:
            print("loading archive-relative base cache", flush=True)
            return cached["labels"]

    automorphisms = marked["old_automorphisms"]
    descriptors = {
        id(edge): archive.descriptor_from_read_class(
            edge["read_class"], automorphisms
        )
        for edge in edges
    }
    edges_by_parent = defaultdict(list)
    for edge in edges:
        edges_by_parent[edge["parent"]].append(edge)

    one = {}
    for stage in range(4, 9):
        for state in states_by_stage[stage]:
            one[state] = tuple(sorted({
                archive.color(descriptors[id(edge)], FIELDS)
                for edge in edges_by_parent[state]
            }, key=repr))

    # A genuine stage-9 one-step layer is required to type stage-8 states.
    print("constructing stage-9 structural future layer", flush=True)
    for state in graph["stage_states"][9]:
        mask, count = graph["joint_representatives"][state]
        hasse = archive.csr.growth.hasse_mask(mask, count)
        hasse_edges = tuple(
            (source, target)
            for source in range(count) for target in range(count)
            if (hasse >> (source * count + target)) & 1
        )
        one[state] = tuple(sorted({
            archive.color(
                archive.descriptor_from_full(
                    mask, count, support, maxima, hasse_edges, automorphisms
                ),
                FIELDS,
            )
            for support, maxima in archive.csr.growth.ideals_and_maxelts(mask, count)
        }, key=repr))

    labels = {}
    for stage in STAGES:
        for state in states_by_stage[stage]:
            two = tuple(sorted({
                (
                    archive.color(descriptors[id(edge)], FIELDS),
                    one[edge["child"]],
                )
                for edge in edges_by_parent[state]
            }, key=repr))
            mask, count = graph["joint_representatives"][state]
            labels[state] = archive.relative_type(mask, count), two

    with BASE_CACHE.open("wb") as handle:
        pickle.dump(
            {"metadata": expected, "labels": labels},
            handle,
            protocol=pickle.HIGHEST_PROTOCOL,
        )
    return labels


def assign_classes(signatures):
    labels = {}
    classes = {}
    for state in sorted(signatures, key=repr):
        signature = signatures[state]
        labels.setdefault(signature, len(labels))
        classes[state] = labels[signature]
    return classes


def bounded_action(read_class, frontiers):
    return ablation.project_histogram(
        frontiers[read_class]["local_type_histogram"],
        frozen_census.MINIMAL_INDICES,
        frozen_census.MODULUS,
    )


def build_rows(edges, descriptors, frontiers, mode):
    rows = defaultdict(set)
    for edge in edges:
        if edge["stage"] >= 8:
            continue
        structural = archive.color(descriptors[id(edge)], FIELDS)
        if mode == "structural_only":
            item = structural, (), edge["child"]
        elif mode == "bounded_response":
            item = (
                structural,
                bounded_action(edge["read_class"], frontiers),
            ), (
                fraction_key(edge["q"][1]),
                fraction_key(edge["q"][2]),
            ), edge["child"]
        elif mode == "exact_read_control":
            item = (
                structural,
                edge["read_class"],
            ), (
                fraction_key(edge["q"][1]),
                fraction_key(edge["q"][2]),
            ), edge["child"]
        else:
            raise ValueError(mode)
        rows[edge["parent"]].add(item)
    return rows


def refine(states_by_stage, base, rows, terminal_marks):
    signatures = {
        state: (base[state], int(state in terminal_marks))
        for state in states_by_stage[8]
    }
    classes = {8: assign_classes(signatures)}
    signatures_by_stage = {8: signatures}
    for stage in range(7, 3, -1):
        child_classes = classes[stage + 1]
        stage_signatures = {}
        for state in states_by_stage[stage]:
            future = tuple(sorted({
                (action, output, child_classes[child])
                for action, output, child in rows[state]
            }, key=repr))
            stage_signatures[state] = base[state], future
        signatures_by_stage[stage] = stage_signatures
        classes[stage] = assign_classes(stage_signatures)
    return classes, signatures_by_stage


def fiber_stats(states, base, classes):
    class_sizes = Counter(classes[state] for state in states)
    by_base = defaultdict(set)
    base_sizes = Counter()
    for state in states:
        by_base[base[state]].add(classes[state])
        base_sizes[base[state]] += 1
    fiber_counts = Counter(len(values) for values in by_base.values())
    return {
        "state_count": len(states),
        "base_type_count": len(by_base),
        "predictive_class_count": len(class_sizes),
        "additional_fiber_classes_over_base": len(class_sizes) - len(by_base),
        "split_base_type_count": sum(len(values) > 1 for values in by_base.values()),
        "maximum_classes_in_one_base_fiber": max(map(len, by_base.values())),
        "fiber_class_count_histogram": dict(sorted(fiber_counts.items())),
        "maximum_base_type_state_count": max(base_sizes.values()),
        "maximum_predictive_class_state_count": max(class_sizes.values()),
        "compression_ratio_classes_per_state": len(class_sizes) / len(states),
    }


def refinement_delta(states, baseline, obstructed):
    splits = defaultdict(set)
    for state in states:
        splits[baseline[state]].add(obstructed[state])
    values = tuple(map(len, splits.values()))
    return {
        "baseline_classes_split_by_obstruction": sum(value > 1 for value in values),
        "maximum_obstruction_split": max(values),
        "additional_classes_for_obstruction": (
            len(set(obstructed.values())) - len(set(baseline.values()))
        ),
    }


def signature_audit(states_by_stage, classes, signatures):
    violations = 0
    for stage in STAGES:
        seen = {}
        for state in states_by_stage[stage]:
            label = classes[stage][state]
            signature = signatures[stage][state]
            if label in seen:
                violations += int(seen[label] != signature)
            else:
                seen[label] = signature
    return violations


def main():
    joint = transducer.load_joint_data()
    graph = joint["graph"]
    marked = potential_gate.build_or_load_graph()
    edges = canonical_edges(graph)
    states_by_stage = {
        stage: tuple(sorted(graph["stage_states"][stage], key=repr))
        for stage in STAGES
    }
    base = build_base(graph, marked, edges, states_by_stage)

    automorphisms = marked["old_automorphisms"]
    descriptors = {
        id(edge): archive.descriptor_from_read_class(
            edge["read_class"], automorphisms
        )
        for edge in edges
    }
    with frontier.FRONTIER_CACHE.open("rb") as handle:
        frontiers = pickle.load(handle)
    with SEPARATOR_CACHE.open("rb") as handle:
        cached = pickle.load(handle)
    residual = zero_gate.residual_conflicts(
        cached["conflicts"], cached["arm_atoms"], joint, marked, frontiers
    )
    if len(residual) != 60:
        raise AssertionError(f"expected 60 residual conflicts, found {len(residual)}")
    marked_numbers = {conflict["parent_number"] for conflict in residual}
    stage8_states = states_by_stage[8]
    terminal_marks = {stage8_states[number] for number in marked_numbers}

    terminal_by_base = defaultdict(lambda: [0, 0])
    for state in stage8_states:
        terminal_by_base[base[state]][int(state in terminal_marks)] += 1
    terminal_summary = {
        "marked_parent_count": len(terminal_marks),
        "base_types_containing_marks": sum(row[1] > 0 for row in terminal_by_base.values()),
        "mixed_marked_unmarked_base_types": sum(all(row) for row in terminal_by_base.values()),
        "pure_marked_base_types": sum(row[1] > 0 and row[0] == 0 for row in terminal_by_base.values()),
        "maximum_marks_in_one_base_type": max(row[1] for row in terminal_by_base.values()),
    }

    modes = {}
    for mode in ("structural_only", "bounded_response", "exact_read_control"):
        rows = build_rows(edges, descriptors, frontiers, mode)
        baseline, baseline_signatures = refine(states_by_stage, base, rows, set())
        obstructed, obstructed_signatures = refine(
            states_by_stage, base, rows, terminal_marks
        )
        stage_rows = []
        for stage in STAGES:
            stage_rows.append({
                "stage": stage,
                "baseline": fiber_stats(
                    states_by_stage[stage], base, baseline[stage]
                ),
                "obstruction_refined": fiber_stats(
                    states_by_stage[stage], base, obstructed[stage]
                ),
                "obstruction_delta": refinement_delta(
                    states_by_stage[stage], baseline[stage], obstructed[stage]
                ),
            })
        modes[mode] = {
            "stage_rows": stage_rows,
            "baseline_signature_violations": signature_audit(
                states_by_stage, baseline, baseline_signatures
            ),
            "obstruction_signature_violations": signature_audit(
                states_by_stage, obstructed, obstructed_signatures
            ),
        }

    structural_rows = modes["structural_only"]["stage_rows"]
    bounded_rows = modes["bounded_response"]["stage_rows"]
    exact_rows = modes["exact_read_control"]["stage_rows"]
    decision = {
        "structural_base_reproduced": [
            row["baseline"]["predictive_class_count"] for row in structural_rows
        ] == [1, 5, 32, 223, 662],
        "obstruction_adds_structural_fibers": any(
            row["obstruction_delta"]["additional_classes_for_obstruction"] > 0
            for row in structural_rows
        ),
        "bounded_response_cross_remains_compressed_before_terminal": any(
            row["obstruction_refined"]["predictive_class_count"]
            < row["obstruction_refined"]["state_count"]
            for row in bounded_rows[:-1]
        ),
        "exact_read_control_saturates_more_than_bounded": sum(
            row["obstruction_refined"]["predictive_class_count"]
            for row in exact_rows
        ) > sum(
            row["obstruction_refined"]["predictive_class_count"]
            for row in bounded_rows
        ),
        "all_refinements_exact": all(
            modes[mode][key] == 0
            for mode in modes
            for key in (
                "baseline_signature_violations",
                "obstruction_signature_violations",
            )
        ),
        "finite_typed_predictive_bridge_exists": False,
        "conditioned_rank_test_licensed": False,
    }
    decision["finite_typed_predictive_bridge_exists"] = (
        decision["structural_base_reproduced"]
        and decision["obstruction_adds_structural_fibers"]
        and decision["bounded_response_cross_remains_compressed_before_terminal"]
        and decision["all_refinements_exact"]
    )
    decision["conditioned_rank_test_licensed"] = decision[
        "finite_typed_predictive_bridge_exists"
    ]

    output = {
        "experiment": "archive-relative typed predictive-fiber cross",
        "base": (
            "post-archive structural type plus two-step support signature "
            "over newborn-shape x K2,2 precursor-orbit colors"
        ),
        "canonical_transition_count_all_stages4_to8": len(edges),
        "state_counts": {str(stage): len(states_by_stage[stage]) for stage in STAGES},
        "terminal_obstruction": terminal_summary,
        "modes": modes,
        "decision": decision,
        "scope_note": (
            "This is an exact finite-horizon support-language cross. It proves "
            "neither all-stage closure nor positivity/complete positivity of a "
            "quantum realization. The exact-read mode is only an overfitting control."
        ),
        "premortem": {
            "analytical_test_first": "exact canonical partition refinement",
            "observable_well_defined": "25-color archive base; bounded Bell-local response mode",
            "smuggled_assumption": "finite-horizon scope explicit",
            "algorithm_artifact": "65,461 canonical transitions; no chart duplicates",
            "effect_size": "exact conditional fiber populations",
            "simplest_alternative": "base-anchored refinement excludes full-potential anchoring",
            "falsifier": "zero obstruction fibers, non-lumpability, or singleton saturation",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    lines = [
        "# Archive-relative typed predictive-fiber cross",
        "",
        "| Mode | Stage | Base types | Baseline classes | Obstructed classes | Added by obstruction |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for mode, mode_data in modes.items():
        for row in mode_data["stage_rows"]:
            lines.append(
                f"| {mode} | {row['stage']} | "
                f"{row['baseline']['base_type_count']} | "
                f"{row['baseline']['predictive_class_count']} | "
                f"{row['obstruction_refined']['predictive_class_count']} | "
                f"{row['obstruction_delta']['additional_classes_for_obstruction']} |"
            )
    lines.extend([
        "",
        "## Terminal distribution",
        "",
        "```json",
        json.dumps(terminal_summary, indent=2),
        "```",
        "",
        "## Decision",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "## Interpretation",
        "",
        "The purely structural cross is real and small. At stage 7 the "
        "obstruction splits ten of the 223 base types into binary fibers, "
        "giving 233 classes; at stage 8 it splits 45 of 662 base types, "
        "giving 707 classes. No fiber has more than two classes.",
        "",
        "The response-conditioned bridge fails the compression gate. At "
        "stage 7 the bounded response action and `(f,g)` output split all "
        "twenty structural doublets, producing 243 classes for 243 states "
        "before the obstruction is applied. The exact-read control gives "
        "the identical count. The cross is therefore a causet identifier "
        "at this layer, not a compressed response memory.",
        "",
        "This does not refute the structural quotient or establish all-depth "
        "saturation. Testing stage 8 requires a genuine stage-10 future "
        "layer. It does reject the present cross as a license for a "
        "conditioned Hankel/CP-rank interpretation.",
        "",
    ])
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"terminal": terminal_summary, "decision": decision}, indent=2))
    for mode, data in modes.items():
        print(
            mode,
            [row["baseline"]["predictive_class_count"] for row in data["stage_rows"]],
            [row["obstruction_refined"]["predictive_class_count"] for row in data["stage_rows"]],
            flush=True,
        )


if __name__ == "__main__":
    main()
