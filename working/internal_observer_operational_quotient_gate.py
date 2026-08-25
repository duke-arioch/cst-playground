"""One-genuine-layer operational quotient for the internal observer.

The stage-7 public-log census left two pairs of access cores unresolved even
under the strongest nonidentity historical alphabet.  This gate extends the
marked graph through parent stage 7 and compares the next legal public action
menus of those pairs.  Terminal stage-8 targets are never assigned a padded
future label; only actually enumerated stage-7 births enter the result.
"""

from __future__ import annotations

from collections import defaultdict
import json
import pickle
from pathlib import Path

import completion_location_access_morphism_factorization_gate as factor
import completion_location_harmonic_generator_gate as harmonic
import completion_location_unread_quotient_gate as quotient_gate
import internal_observer_access_reconstruction_gate as reconstruction
import stage4_to5_cycle_support_orbit_census as census


HERE = Path(__file__).resolve().parent
CACHE = HERE / "internal_observer_stage8_access_cache.pkl"
OUTPUT = HERE / "internal_observer_operational_quotient_gate.json"
RESULT = HERE / "internal_observer_operational_quotient_gate_result.md"


def source_data():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == harmonic.PARENT_MASK
    )
    old_edges = census.hasse_edges(harmonic.PARENT_MASK, harmonic.OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, harmonic.OLD_COUNT)[0]
    return parent, old_edges, old_cycle


def build_original(parent, old_edges, old_cycle):
    previous = harmonic.MAX_PARENT_STAGE
    harmonic.MAX_PARENT_STAGE = 6
    try:
        graph = harmonic.build_marked_state_graph(
            parent, old_edges, old_cycle
        )
        quotient = quotient_gate.build_quotient(graph)
        records = factor.classify_readable_transitions(
            graph, quotient, parent, old_edges, old_cycle
        )
    finally:
        harmonic.MAX_PARENT_STAGE = previous
    return graph, quotient, records


def load_extended(parent, old_edges, old_cycle):
    if CACHE.exists():
        with CACHE.open("rb") as handle:
            cached = pickle.load(handle)
        if (
            len(cached["graph"]["states_by_stage"][8]) == 3533
            and len(cached["records"]) == 3635
        ):
            return cached
    previous = harmonic.MAX_PARENT_STAGE
    harmonic.MAX_PARENT_STAGE = 7
    try:
        graph = harmonic.build_marked_state_graph(
            parent, old_edges, old_cycle
        )
        quotient = quotient_gate.build_quotient(graph)
        records = factor.classify_readable_transitions(
            graph, quotient, parent, old_edges, old_cycle
        )
    finally:
        harmonic.MAX_PARENT_STAGE = previous
    cached = {
        "graph": graph,
        "quotient": quotient,
        "records": records,
        "parent": parent,
        "old_edges": old_edges,
        "old_cycle": old_cycle,
    }
    with CACHE.open("wb") as handle:
        pickle.dump(cached, handle, protocol=pickle.HIGHEST_PROTOCOL)
    return cached


def ordered_log_codes(graph, quotient, records, scheme):
    by_edge = {
        (record["parent_signature"], record["support"]): record
        for record in records
    }
    keys = tuple(record["keys"][scheme] for record in records)
    unique = tuple(sorted(set(keys), key=repr))
    key_id = {key: index for index, key in enumerate(unique)}
    traces = {state: set() for state in graph["representatives"]}
    for _completion, root in graph["root_raw"]:
        traces[root].add(())
    for stage in range(4, 7):
        for state in graph["states_by_stage"][stage]:
            for transition in graph["transitions"][state]:
                child = transition["child"]
                for trace in traces[state]:
                    if transition["readable"]:
                        record = by_edge[(state, transition["support"])]
                        next_trace = trace + (key_id[record["keys"][scheme]],)
                    else:
                        next_trace = trace
                    traces[child].add(next_trace)

    code_states = defaultdict(lambda: defaultdict(set))
    for state in graph["states_by_stage"][7]:
        component = quotient["component_of"][state]
        for trace in traces[state]:
            code_states[((7 - 4) % 3, trace)][component].add(state)
    return code_states, len(unique)


def future_menu_by_state(extended_graph, extended_records, scheme):
    by_edge = {
        (record["parent_signature"], record["support"]): record
        for record in extended_records
    }
    menus = {}
    for state in extended_graph["states_by_stage"][7]:
        menu = set()
        for transition in extended_graph["transitions"][state]:
            if transition["readable"]:
                record = by_edge[(state, transition["support"])]
                menu.add(("read", record["keys"][scheme]))
            else:
                # The public grade changes even though the archive read log
                # receives no operation symbol, so no-read is observable at
                # the next cut without exposing ambient geometry.
                menu.add(("no_archive_read",))
        menus[state] = frozenset(menu)
    return menus


def audit_scheme(code_states, future_menus):
    ambiguous_codes = {
        code: members for code, members in code_states.items()
        if len(members) > 1
    }
    rows = []
    unresolved = 0
    for code, component_states in ambiguous_codes.items():
        component_menus = {}
        for component, states in component_states.items():
            component_menus[component] = frozenset().union(
                *(future_menus[state] for state in states)
            )
        menu_to_components = defaultdict(set)
        for component, menu in component_menus.items():
            menu_to_components[menu].add(component)
        remaining = sum(len(values) > 1 for values in menu_to_components.values())
        pairwise_exclusive_action_counts = []
        if len(component_menus) == 2:
            menu_a, menu_b = tuple(component_menus.values())
            pairwise_exclusive_action_counts = sorted((
                len(menu_a - menu_b), len(menu_b - menu_a),
            ))
        unresolved += remaining
        rows.append({
            "history_code": repr(code),
            "component_count_before_probe": len(component_states),
            "distinct_future_menu_count": len(menu_to_components),
            "resolved_by_one_future_menu": remaining == 0,
            "unresolved_menu_classes": remaining,
            "future_menu_sizes": sorted(map(len, component_menus.values())),
            "pairwise_exclusive_action_counts": (
                pairwise_exclusive_action_counts
            ),
        })
    return {
        "historically_ambiguous_code_count": len(ambiguous_codes),
        "codes_resolved_by_one_genuine_future_layer": sum(
            row["resolved_by_one_future_menu"] for row in rows
        ),
        "codes_still_ambiguous": sum(
            not row["resolved_by_one_future_menu"] for row in rows
        ),
        "unresolved_future_menu_classes": unresolved,
        "rows": rows,
    }


def one_probe_component_partition(original_quotient, original_graph,
                                  future_menus):
    # This partition is reported only for original components represented at
    # stage 7.  It is a one-probe operational quotient, not a fixed point.
    component_menu = {}
    for component, members in enumerate(original_quotient["components"]):
        stage7 = tuple(
            state for state in members
            if original_graph["representatives"][state][1] == 7
        )
        if not stage7:
            continue
        component_menu[component] = frozenset().union(
            *(future_menus[state] for state in stage7)
        )
    menu_classes = defaultdict(set)
    for component, menu in component_menu.items():
        menu_classes[menu].add(component)
    sizes = sorted(map(len, menu_classes.values()), reverse=True)
    return {
        "stage7_access_components": len(component_menu),
        "one_probe_operational_classes": len(menu_classes),
        "maximum_components_per_operational_class": max(sizes),
        "singleton_operational_classes": sum(size == 1 for size in sizes),
        "class_size_histogram": {
            str(size): sizes.count(size) for size in sorted(set(sizes))
        },
    }


def main():
    parent, old_edges, old_cycle = source_data()
    graph, quotient, records = build_original(parent, old_edges, old_cycle)
    extended = load_extended(parent, old_edges, old_cycle)
    code_states, history_alphabet = ordered_log_codes(
        graph, quotient, records, "source_aware_morphism"
    )

    scheme_rows = {}
    partitions = {}
    for scheme in (
        "logical_access_port",
        "causal_dependency_morphism",
        "source_aware_morphism",
    ):
        menus = future_menu_by_state(
            extended["graph"], extended["records"], scheme
        )
        scheme_rows[scheme] = audit_scheme(code_states, menus)
        partitions[scheme] = one_probe_component_partition(
            quotient, graph, menus
        )

    strongest = scheme_rows["source_aware_morphism"]
    decision = {
        "historical_ambiguities_tested": strongest[
            "historically_ambiguous_code_count"
        ],
        "logical_public_port_resolves_all_residual_pairs": (
            scheme_rows["logical_access_port"]["codes_still_ambiguous"] == 0
        ),
        "causal_dependency_read_resolves_all_residual_pairs": (
            scheme_rows["causal_dependency_morphism"][
                "codes_still_ambiguous"
            ] == 0
        ),
        "source_aware_read_resolves_all_residual_pairs": (
            strongest["codes_still_ambiguous"] == 0
        ),
        "terminal_padding_used": False,
        "exact_component_identity_used": False,
        "finite_horizon_operational_quotient_constructed": True,
        "all_depth_observer_quotient_established": False,
    }
    output = {
        "experiment": "one-genuine-layer internal-observer operational quotient",
        "original_horizon": {
            "states_through_stage7": len(graph["representatives"]),
            "access_components": len(quotient["components"]),
            "source_aware_history_alphabet": history_alphabet,
        },
        "extended_horizon": {
            "states_through_stage8": len(extended["graph"]["representatives"]),
            "stage8_states": len(extended["graph"]["states_by_stage"][8]),
            "readable_transition_occurrences": len(extended["records"]),
        },
        "residual_pair_future_audits": scheme_rows,
        "stage7_one_probe_partitions": partitions,
        "decision": decision,
        "interpretation": {
            "minimal_public_read": (
                "The two past-log aliases remain equivalent for one genuine "
                "future layer when outputs expose only the logical access port."
            ),
            "causal_dependency_read": (
                "Both aliases separate when outputs expose the causal-dependency "
                "morphism; every one of the 117 stage-7 access cores then has a "
                "distinct next-action support menu."
            ),
            "conditionality": (
                "Operational equivalence is therefore relative to the chosen "
                "read algebra; the richer morphism read is not inferred merely "
                "from the existence of its mathematical descriptor."
            ),
        },
        "scope_note": (
            "Only one genuine future layer is claimed. Stage-8 targets receive "
            "no artificial terminal class, no key contains exact source/target "
            "component identities, and no all-depth bisimulation claim is made. "
            "The no-archive-read symbol uses the already-public block grade "
            "change, not an ambient causet read."
        ),
        "premortem": {
            "analytical_test_first": "targeted one-layer support comparison",
            "observable_well_defined": "legal public access-morphism menus",
            "smuggled_assumption": "no-read visible only through public grade change",
            "algorithm_artifact": "canonical marked states and unordered action support",
            "effect_size": "two predeclared residual aliases",
            "simplest_alternative": "terminal padding explicitly absent",
            "falsifier": "identical next-action menus for either residual pair",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    lines = [
        "# Internal-observer operational quotient gate",
        "",
        "The two residual historical aliases were frozen before extending the "
        "graph. Their next legal public/interface action menus were then "
        "computed from real stage-7 births into 3,533 stage-8 marked states.",
        "",
        "| future action vocabulary | ambiguous before | resolved | remain | one-probe classes / stage-7 cores |",
        "|---|---:|---:|---:|---:|",
    ]
    for scheme in scheme_rows:
        row = scheme_rows[scheme]
        partition = partitions[scheme]
        lines.append(
            f"| {scheme} | {row['historically_ambiguous_code_count']} | "
            f"{row['codes_resolved_by_one_genuine_future_layer']} | "
            f"{row['codes_still_ambiguous']} | "
            f"{partition['one_probe_operational_classes']} / "
            f"{partition['stage7_access_components']} |"
        )
    lines.extend([
        "",
        "## Decision",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "The result branches with the read algebra. Under the minimal logical "
        "port, both residual pairs remain operationally aliased and the 117 "
        "cores collapse to 36 one-probe classes. Under the causal-dependency "
        "read, each pair has exclusive future outputs (2 versus 4 in both "
        "cases), and all 117 cores have distinct next-output support.",
        "",
        "No causal-dependency key contains an exact source or target component "
        "identifier. Nevertheless, treating that descriptor as observable is "
        "an additional physical choice, not something this census derives.",
        "",
        "This is a one-probe operational quotient, not an all-stage causal "
        "state theorem or a probability-level bisimulation.",
        "",
    ])
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2))
    for scheme, row in scheme_rows.items():
        print(
            scheme, "resolved", row["codes_resolved_by_one_genuine_future_layer"],
            "remain", row["codes_still_ambiguous"],
            "partition", partitions[scheme]["one_probe_operational_classes"],
            "/", partitions[scheme]["stage7_access_components"],
        )


if __name__ == "__main__":
    main()
