"""Census the frozen four-field interface on every stage-9 parent.

This is the preflight for the projective extension gate.  It deliberately
avoids constructing or quotienting stage-10 states.  The minimal histogram is
label invariant, so it can be computed directly from each raw parent/support
pair.  The output records which stage-9 interface rows are already fixed by
the stage-8 transducer and which rows would be genuinely new variables.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
import multiprocessing as mp
import os
import pickle
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import completion_location_two_birth_sewing_gate as sewing
import higher_order_joint_read_pair_census as pair_census
import stage4_to5_cycle_support_orbit_census as census

import joint_read_bell_family_no_go as bell
import stage8_f_crdt_frontier_gate as frontier
import stage8_f_durable_memory_gate as durable
import stage8_f_frontier_field_ablation as ablation
import stage8_h2_finite_state_transducer_gate as transducer
import stage8_h2_state_potential_gate as potential_gate


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "stage9_frozen_interface_census.json"
CACHE = HERE / "stage9_frozen_interface_occurrences.pkl"
MINIMAL_INDICES = (0, 1, 2, 4)
MODULUS = 6
PARENT_STAGE = 9

_WORKER_OLD_EDGES = None
_WORKER_OLD_CYCLE = None
_WORKER_COMPLETIONS = None


def raw_minimal_histogram(mask, vertex_count, support, parent_hasse=None):
    """Return the invariant four-field histogram without canonicalization."""
    core_mask, core_count, _core_support = bell.core_transition(
        mask, vertex_count, support
    )
    selected_new = tuple(
        vertex for vertex in range(bell.OLD_COUNT, vertex_count)
        if (support >> vertex) & 1
    )
    selected = tuple(range(bell.OLD_COUNT)) + selected_new
    remap = {vertex: index for index, vertex in enumerate(selected)}
    boundary = [0] * core_count
    if parent_hasse is None:
        parent_hasse = census.hasse_edges(mask, vertex_count)
    for source, target in parent_hasse:
        if ((support >> source) & 1) and not ((support >> target) & 1):
            boundary[remap[source]] += 1

    new = tuple(range(bell.OLD_COUNT, core_count))
    new_edges = tuple(
        (source, target)
        for source, target in census.hasse_edges(core_mask, core_count)
        if source in new and target in new
    )
    incoming = Counter(target for _source, target in new_edges)
    outgoing = Counter(source for source, _target in new_edges)
    categories = []
    for vertex in new:
        categories.append((
            int(
                harmonic.relation(core_mask, core_count, 2, vertex)
                and harmonic.relation(core_mask, core_count, 3, vertex)
            ),
            incoming[vertex] % 2,
            outgoing[vertex] % 2,
            boundary[vertex] % 3,
        ))
    counts = Counter(categories)
    return tuple(sorted(
        (category, count % MODULUS)
        for category, count in counts.items() if count % MODULUS
    ))


def _init_worker(old_edges, old_cycle, completions):
    global _WORKER_OLD_EDGES, _WORKER_OLD_CYCLE, _WORKER_COMPLETIONS
    _WORKER_OLD_EDGES = old_edges
    _WORKER_OLD_CYCLE = old_cycle
    _WORKER_COMPLETIONS = completions


def _parent_row(task):
    state, mask, vertex_count, memory = task
    parent_hasse = census.hasse_edges(mask, vertex_count)
    outcomes = []
    for support, _maxima in sewing.transition_ideals(mask, vertex_count):
        histogram = raw_minimal_histogram(
            mask, vertex_count, support, parent_hasse
        )
        key = memory, histogram
        mechanism = pair_census.joint_read_mechanism(
            mask, vertex_count, support, _WORKER_OLD_EDGES,
            _WORKER_OLD_CYCLE, _WORKER_COMPLETIONS,
        )
        outcomes.append((support, key, bool(mechanism["both_readable"])))
    return state, mask, memory, tuple(outcomes)


def stage8_table(data):
    with frontier.FRONTIER_CACHE.open("rb") as handle:
        frontiers = pickle.load(handle)
    table = defaultdict(set)
    raw_crosscheck_failures = []
    cached = potential_gate.build_or_load_graph()
    marked_graph = cached["graph"]
    # One raw occurrence per canonical read class is enough to verify the
    # direct histogram construction.  The transducer table itself uses the
    # already audited canonical frontier cache.
    raw_by_class = {}
    for marked_parent, transitions in marked_graph["transitions"].items():
        mask, vertex_count, _completion = marked_graph["representatives"][
            marked_parent
        ]
        for transition in transitions:
            read_class = bell.read_class(
                mask, vertex_count, transition["support"],
                cached["old_edges"], cached["old_cycle"],
                cached["old_automorphisms"],
            )[0]
            raw_by_class.setdefault(
                read_class, (mask, vertex_count, transition["support"])
            )

    seen = set()
    for edge in data["graph"]["edges"]:
        edge_identity = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if edge_identity in seen:
            continue
        seen.add(edge_identity)
        parent_memory = transducer.state_labels(
            data["potentials"][edge["parent"]]
        )["log_pair"]
        child_memory = transducer.state_labels(
            data["potentials"][edge["child"]]
        )["log_pair"]
        histogram = ablation.project_histogram(
            frontiers[edge["read_class"]]["local_type_histogram"],
            MINIMAL_INDICES, MODULUS,
        )
        key = parent_memory, histogram
        table[key].add((
            durable.fraction_key(edge["q"][1]),
            durable.fraction_key(edge["q"][2]),
            child_memory,
        ))

    for read_class, (mask, vertex_count, support) in raw_by_class.items():
        cached_histogram = ablation.project_histogram(
            frontiers[read_class]["local_type_histogram"],
            MINIMAL_INDICES, MODULUS,
        )
        raw_histogram = raw_minimal_histogram(mask, vertex_count, support)
        if raw_histogram != cached_histogram:
            raw_crosscheck_failures.append({
                "read_class": repr(read_class)[:500],
                "cached": repr(cached_histogram),
                "raw": repr(raw_histogram),
            })
            if len(raw_crosscheck_failures) >= 10:
                break
    conflicts = {key: values for key, values in table.items() if len(values) > 1}
    if conflicts:
        raise AssertionError("stage-8 frozen table is not deterministic")
    if raw_crosscheck_failures:
        raise AssertionError("raw histogram disagrees with canonical cache")
    return {key: next(iter(values)) for key, values in table.items()}, len(seen)


def build_census():
    data = transducer.load_joint_data()
    fixed_table, stage8_edge_count = stage8_table(data)
    cached = potential_gate.build_or_load_graph()
    old_edges = cached["old_edges"]
    old_cycle = cached["old_cycle"]
    completions = tuple(cached["parent"]["cycle_completers"])
    graph = data["graph"]
    potentials = data["potentials"]
    stage9_states = tuple(sorted(graph["stage_states"][PARENT_STAGE], key=repr))

    tasks = tuple(
        (
            state,
            graph["joint_representatives"][state][0],
            graph["joint_representatives"][state][1],
            transducer.state_labels(potentials[state])["log_pair"],
        )
        for state in stage9_states
    )
    rows = []
    occurrence_counts = Counter()
    key_parent_counts = defaultdict(set)
    readable_counts = Counter()
    worker_count = min(max((os.cpu_count() or 2) - 1, 1), 12)
    print("census workers", worker_count, flush=True)
    context = mp.get_context("spawn")
    with context.Pool(
        worker_count,
        initializer=_init_worker,
        initargs=(old_edges, old_cycle, completions),
    ) as pool:
        iterator = pool.imap_unordered(_parent_row, tasks, chunksize=20)
        for number, row in enumerate(iterator, 1):
            state, mask, memory, outcomes = row
            for support, key, both_readable in outcomes:
                fixed = key in fixed_table
                occurrence_counts[("fixed" if fixed else "new", key)] += 1
                key_parent_counts[key].add(number - 1)
                readable_counts[
                    ("fixed" if fixed else "new", both_readable)
                ] += 1
            rows.append((state, mask, memory, outcomes))
            if number % 1000 == 0:
                print(
                    "stage9 parents", number, "/", len(stage9_states),
                    "occurrences", sum(occurrence_counts.values()), flush=True,
                )

    fixed_keys = {key for status, key in occurrence_counts if status == "fixed"}
    new_keys = {key for status, key in occurrence_counts if status == "new"}
    occurrence_total = sum(occurrence_counts.values())
    fixed_occurrences = sum(
        count for (status, _key), count in occurrence_counts.items()
        if status == "fixed"
    )
    result = {
        "rows": tuple(rows),
        "fixed_table": fixed_table,
        "metadata": {
            "parent_stage": PARENT_STAGE,
            "stage9_parent_state_count": len(stage9_states),
            "stage9_outcome_occurrence_count": occurrence_total,
            "stage8_deduplicated_edge_count": stage8_edge_count,
            "frozen_stage8_table_row_count": len(fixed_table),
            "reused_fixed_key_count": len(fixed_keys),
            "new_key_count": len(new_keys),
            "fixed_occurrence_count": fixed_occurrences,
            "new_occurrence_count": occurrence_total - fixed_occurrences,
            "keys_seen_in_multiple_parents": sum(
                len(parents) > 1 for parents in key_parent_counts.values()
            ),
            "maximum_parent_multiplicity_of_one_key": max(
                (len(parents) for parents in key_parent_counts.values()),
                default=0,
            ),
            "readability_occurrence_counts": {
                f"{status}_{'readable' if readable else 'unread'}": count
                for (status, readable), count in sorted(
                    readable_counts.items(), key=repr
                )
            },
        },
    }
    with CACHE.open("wb") as handle:
        pickle.dump(result, handle, protocol=pickle.HIGHEST_PROTOCOL)
    return result


def main():
    result = build_census()
    metadata = result["metadata"]
    output = {
        "experiment": "stage-9 frozen-interface boundary census",
        **metadata,
        "decision": {
            "raw_histogram_matches_canonical_stage8_register": True,
            "stage8_table_remains_frozen": True,
            "stage9_contains_reused_rows": bool(
                metadata["reused_fixed_key_count"]
            ),
            "stage9_requires_new_rows": bool(metadata["new_key_count"]),
            "full_extension_solve_required": bool(metadata["new_key_count"]),
        },
        "scope_note": (
            "This census covers every canonical joint stage-9 parent but does "
            "not construct stage-10 state classes. It is preflight for the "
            "exact locality, memory-update and two-birth sewing solve."
        ),
        "premortem": {
            "analytical_test_first": "direct invariant histogram construction",
            "observable_well_defined": "canonical joint parent and intrinsic incidence",
            "smuggled_assumption": "the selected stage-8 table is explicitly frozen",
            "algorithm_artifact": "no stage label enters the interface key",
            "effect_size": "exact occurrence and collision counts",
            "simplest_alternative": "finite-horizon key novelty is reported",
            "falsifier": "one stage-8 raw/canonical histogram disagreement",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
