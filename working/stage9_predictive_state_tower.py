"""Minimal finite-horizon predictive refinement forced by stage-9 failure.

The terminal predicate marks exactly those canonical stage-8 histories that
root one of the 60 conflicts surviving exact read and full-potential controls.
Moving backward, two states are equivalent when they have the same public
full response potential and the same set of Bell-local labelled transitions
into the same child equivalence classes.

Two action alphabets are kept separate:

* the bounded four-field mod-6 incidence histogram used by the exact stage-8
  transducer;
* the complete canonical register-aware read class as a control.

This is a support-language/Myhill--Nerode lower bound.  Transition
multiplicities and absent-input bookkeeping are not interpreted as quantum
memory, and no all-depth claim is made.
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
import stage9_decorated_zero_sector_gate as zero_gate
import stage9_frozen_interface_census as frozen_census
import stage9_full_potential_memory_separator_gate as full_memory


HERE = Path(__file__).resolve().parent
SEPARATOR_CACHE = HERE / "stage9_conflict_separator_cache.pkl"
OUTPUT = HERE / "stage9_predictive_state_tower.json"
STAGES = tuple(range(4, 9))


def fraction_key(value):
    value = Fraction(value)
    return value.numerator, value.denominator


def public_key(potential):
    return full_memory.coherent_labels(potential)["full_polynomial"]


def bounded_action(read_class, frontiers):
    return ablation.project_histogram(
        frontiers[read_class]["local_type_histogram"],
        frozen_census.MINIMAL_INDICES,
        frozen_census.MODULUS,
    )


def assign_classes(signatures):
    labels = {}
    classes = {}
    for state in sorted(signatures, key=repr):
        signature = signatures[state]
        if signature not in labels:
            labels[signature] = len(labels)
        classes[state] = labels[signature]
    return classes


def class_stats(states, public, classes):
    class_sizes = Counter(classes[state] for state in states)
    by_public = defaultdict(set)
    public_sizes = Counter()
    for state in states:
        by_public[public[state]].add(classes[state])
        public_sizes[public[state]] += 1
    fiber_sizes = [len(values) for values in by_public.values()]
    return {
        "state_count": len(states),
        "public_block_count": len(by_public),
        "predictive_class_count": len(class_sizes),
        "maximum_conditioned_fiber_class_count": max(fiber_sizes),
        "split_public_block_count": sum(value > 1 for value in fiber_sizes),
        "maximum_predictive_class_size": max(class_sizes.values()),
        "merged_state_count": len(states) - len(class_sizes),
        "largest_public_block_state_count": max(public_sizes.values()),
    }


def refinement_delta(states, coarse, refined):
    splits = defaultdict(set)
    for state in states:
        splits[coarse[state]].add(refined[state])
    sizes = [len(values) for values in splits.values()]
    return {
        "coarse_classes_split_by_obstruction": sum(value > 1 for value in sizes),
        "maximum_obstruction_splits_of_one_coarse_class": max(sizes),
        "additional_predictive_classes": (
            len(set(refined.values())) - len(set(coarse.values()))
        ),
    }


def build_rows(graph, frontiers, mode):
    rows = defaultdict(set)
    raw_count = 0
    canonical_records = set()
    for edge in graph["edges"]:
        if edge["stage"] >= 8:
            continue
        raw_count += 1
        action = (
            bounded_action(edge["read_class"], frontiers)
            if mode == "bounded_histogram"
            else edge["read_class"]
        )
        output = (
            fraction_key(edge["q"][1]),
            fraction_key(edge["q"][2]),
        )
        record = edge["parent"], action, output, edge["child"]
        canonical_records.add(record)
    for parent, action, output, child in canonical_records:
        rows[parent].add((action, output, child))
    return rows, raw_count, len(canonical_records)


def refine(states_by_stage, public, rows, terminal_marks):
    signatures = {
        state: (public[state], int(state in terminal_marks))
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
                for action, output, child in rows.get(state, set())
            }, key=repr))
            stage_signatures[state] = public[state], future
        signatures_by_stage[stage] = stage_signatures
        classes[stage] = assign_classes(stage_signatures)
    return classes, signatures_by_stage


def lumpability_audit(states_by_stage, classes, signatures):
    violations = 0
    for stage in STAGES:
        representatives = {}
        for state in states_by_stage[stage]:
            label = classes[stage][state]
            signature = signatures[stage][state]
            if label in representatives:
                violations += int(representatives[label] != signature)
            else:
                representatives[label] = signature
    return violations


def main():
    joint = transducer.load_joint_data()
    graph = joint["graph"]
    marked = potential_gate.build_or_load_graph()
    with SEPARATOR_CACHE.open("rb") as handle:
        cached = pickle.load(handle)
    with frontier.FRONTIER_CACHE.open("rb") as handle:
        frontiers = pickle.load(handle)

    residual = zero_gate.residual_conflicts(
        cached["conflicts"], cached["arm_atoms"], joint, marked, frontiers
    )
    if len(residual) != 60:
        raise AssertionError(f"expected 60 residual conflicts, found {len(residual)}")

    states_by_stage = {
        stage: tuple(sorted(graph["stage_states"][stage], key=repr))
        for stage in STAGES
    }
    stage8_states = states_by_stage[8]
    marked_parent_numbers = {
        conflict["parent_number"] for conflict in residual
    }
    terminal_marks = {
        stage8_states[number] for number in marked_parent_numbers
    }
    if len(terminal_marks) != len(marked_parent_numbers):
        raise AssertionError("stage-8 parent indexing is not injective")

    public = {
        state: public_key(joint["potentials"][state])
        for stage in STAGES for state in states_by_stage[stage]
    }
    terminal_mark_public_counts = Counter(
        public[state] for state in terminal_marks
    )

    modes = {}
    for mode in ("bounded_histogram", "exact_read_class"):
        rows, raw_edges, canonical_edges = build_rows(graph, frontiers, mode)
        baseline, baseline_signatures = refine(
            states_by_stage, public, rows, set()
        )
        obstructed, obstructed_signatures = refine(
            states_by_stage, public, rows, terminal_marks
        )
        stage_rows = []
        for stage in STAGES:
            stage_rows.append({
                "stage": stage,
                "lookahead_births_to_terminal_predicate": 8 - stage,
                "baseline": class_stats(
                    states_by_stage[stage], public, baseline[stage]
                ),
                "obstruction_refined": class_stats(
                    states_by_stage[stage], public, obstructed[stage]
                ),
                "refinement_delta": refinement_delta(
                    states_by_stage[stage], baseline[stage], obstructed[stage]
                ),
            })
        modes[mode] = {
            "raw_transition_occurrence_count_stages4_to7": raw_edges,
            "canonical_support_transition_count_stages4_to7": canonical_edges,
            "stage_rows": stage_rows,
            "baseline_lumpability_violations": lumpability_audit(
                states_by_stage, baseline, baseline_signatures
            ),
            "obstruction_lumpability_violations": lumpability_audit(
                states_by_stage, obstructed, obstructed_signatures
            ),
        }

    bounded_counts = [
        row["obstruction_refined"]["predictive_class_count"]
        for row in modes["bounded_histogram"]["stage_rows"]
    ]
    exact_counts = [
        row["obstruction_refined"]["predictive_class_count"]
        for row in modes["exact_read_class"]["stage_rows"]
    ]
    bounded_deltas = [
        row["refinement_delta"]["additional_predictive_classes"]
        for row in modes["bounded_histogram"]["stage_rows"]
    ]
    exact_deltas = [
        row["refinement_delta"]["additional_predictive_classes"]
        for row in modes["exact_read_class"]["stage_rows"]
    ]

    output = {
        "experiment": "support-conditioned predictive tower forced by stage-9 obstruction",
        "stages": list(STAGES),
        "state_counts": {
            str(stage): len(states_by_stage[stage]) for stage in STAGES
        },
        "terminal_stage": 8,
        "residual_stage9_conflict_count": len(residual),
        "distinct_marked_stage8_parent_count": len(terminal_marks),
        "marked_parent_public_block_count": len(terminal_mark_public_counts),
        "largest_marked_population_in_one_public_block": max(
            terminal_mark_public_counts.values()
        ),
        "terminal_predicate": (
            "canonical stage-8 parent roots at least one stage-9 conflict "
            "surviving exact-read and full-potential controls"
        ),
        "equivalence": (
            "same public full response potential and same set of labelled "
            "future transitions into the same child predictive classes"
        ),
        "modes": modes,
        "decision": {
            "bounded_tower_is_exactly_lumpable": all(
                modes["bounded_histogram"][key] == 0
                for key in (
                    "baseline_lumpability_violations",
                    "obstruction_lumpability_violations",
                )
            ),
            "exact_read_tower_is_exactly_lumpable": all(
                modes["exact_read_class"][key] == 0
                for key in (
                    "baseline_lumpability_violations",
                    "obstruction_lumpability_violations",
                )
            ),
            "obstruction_forces_additional_predictive_state": any(
                value > 0 for value in bounded_deltas
            ),
            "bounded_and_exact_refinement_deltas_agree": (
                bounded_deltas == exact_deltas
            ),
            "bounded_and_exact_total_class_counts_agree": (
                bounded_counts == exact_counts
            ),
            "unbounded_growth_established": False,
            "quantum_archive_constructed": False,
        },
        "scope_note": (
            "This is the coarsest exact finite-horizon support-language "
            "refinement for the declared terminal obstruction predicate. It "
            "is a lower bound on missing causal state, not a proof that all "
            "future ranks grow, and not yet a CP/positive quantum memory. "
            "Canonical transition multiplicities are deliberately excluded."
        ),
        "premortem": {
            "analytical_test_first": "exact backward partition refinement",
            "observable_well_defined": "Bell-local bounded input and exact-read control",
            "smuggled_assumption": "terminal predicate is labelled as an obstruction lower bound",
            "algorithm_artifact": "canonical joint states; no natural birth labels in signatures",
            "effect_size": "exact class and split counts",
            "simplest_alternative": "public full potential is conditioned out explicitly",
            "falsifier": "zero additional classes or bounded/exact disagreement",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
