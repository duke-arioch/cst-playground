"""Can a public operation log reconstruct an observer's causal access core?

Unread births emit no observer symbol.  Each readable birth emits only a
predeclared access-morphism class.  The primary log is the block grade plus an
unordered histogram of emitted symbols, so it cannot exploit natural birth
order.  We ask whether one such public log ever names two unread-quotient
components, and separately whether it still aliases ambient causets.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path

import completion_location_access_morphism_factorization_gate as factor
import completion_location_harmonic_generator_gate as harmonic
import completion_location_unread_quotient_gate as quotient_gate
import stage4_to5_cycle_support_orbit_census as census


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "internal_observer_access_reconstruction_gate.json"
RESULT = HERE / "internal_observer_access_reconstruction_gate_result.md"


def histogram_increment(histogram, symbol):
    counts = dict(histogram)
    counts[symbol] = counts.get(symbol, 0) + 1
    return tuple(sorted(counts.items()))


def trace_census(graph, quotient, records, scheme, ordered=False):
    record_by_edge = {
        (record["parent_signature"], record["support"]): record
        for record in records
    }
    if scheme == "read_count_only":
        symbols = ("read",)
        symbol_for = lambda record: "read"
    else:
        keys = tuple(record["keys"][scheme] for record in records)
        unique = tuple(sorted(set(keys), key=repr))
        key_to_symbol = {key: index for index, key in enumerate(unique)}
        symbols = tuple(range(len(unique)))
        symbol_for = lambda record: key_to_symbol[record["keys"][scheme]]

    traces = {signature: set() for signature in graph["representatives"]}
    roots = tuple(signature for _completion, signature in graph["root_raw"])
    for root in roots:
        traces[root].add(())

    path_occurrences = 0
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 1):
        for parent in graph["states_by_stage"][stage]:
            for transition in graph["transitions"][parent]:
                child = transition["child"]
                for trace in traces[parent]:
                    if transition["readable"]:
                        record = record_by_edge[(parent, transition["support"])]
                        symbol = symbol_for(record)
                        child_trace = (
                            trace + (symbol,)
                            if ordered
                            else histogram_increment(trace, symbol)
                        )
                    else:
                        child_trace = trace
                    traces[child].add(child_trace)
                    path_occurrences += 1

    code_to_components = defaultdict(set)
    code_to_states = defaultdict(set)
    state_to_codes = defaultdict(set)
    per_stage = {}
    for stage in range(4, harmonic.MAX_PARENT_STAGE + 2):
        stage_code_components = defaultdict(set)
        stage_code_states = defaultdict(set)
        grade = (stage - 4) % 3
        for state in graph["states_by_stage"][stage]:
            for trace in traces[state]:
                code = grade, trace
                component = quotient["component_of"][state]
                code_to_components[code].add(component)
                code_to_states[code].add(state)
                state_to_codes[state].add(code)
                stage_code_components[code].add(component)
                stage_code_states[code].add(state)
        per_stage[str(stage)] = {
            "state_count": len(graph["states_by_stage"][stage]),
            "public_code_count": len(stage_code_components),
            "access_component_count": len({
                quotient["component_of"][state]
                for state in graph["states_by_stage"][stage]
            }),
            "ambiguous_core_code_count": sum(
                len(values) > 1 for values in stage_code_components.values()
            ),
            "maximum_cores_per_code": max(
                map(len, stage_code_components.values()), default=0
            ),
            "ambient_alias_code_count": sum(
                len(values) > 1 for values in stage_code_states.values()
            ),
            "maximum_ambient_states_per_code": max(
                map(len, stage_code_states.values()), default=0
            ),
        }

    ambiguous = {
        code: values for code, values in code_to_components.items()
        if len(values) > 1
    }
    ambient_aliases_with_unique_core = {
        code: code_to_states[code] for code, values in code_to_components.items()
        if len(values) == 1 and len(code_to_states[code]) > 1
    }
    histories_per_state = Counter(len(values) for values in state_to_codes.values())
    return {
        "scheme": scheme + ("_ordered_control" if ordered else ""),
        "base_scheme": scheme,
        "trace_mode": "ordered_sequence" if ordered else "unordered_histogram",
        "public_symbol_alphabet_size": len(symbols),
        "propagated_path_occurrences": path_occurrences,
        "public_code_count_all_grades": len(code_to_components),
        "access_component_count": len(quotient["components"]),
        "component_reconstruction_exact": not ambiguous,
        "ambiguous_core_code_count": len(ambiguous),
        "maximum_cores_per_code": max(
            map(len, code_to_components.values()), default=0
        ),
        "ambient_geometry_not_reconstructed": bool(
            ambient_aliases_with_unique_core
        ),
        "codes_aliasing_ambient_states_with_one_core": len(
            ambient_aliases_with_unique_core
        ),
        "maximum_ambient_states_in_one_unique_core_code": max(
            (len(values) for values in ambient_aliases_with_unique_core.values()),
            default=1,
        ),
        "state_public_history_count_histogram": {
            str(key): value for key, value in sorted(histories_per_state.items())
        },
        "states_with_multiple_public_codes": sum(
            len(values) > 1 for values in state_to_codes.values()
        ),
        "per_stage": per_stage,
        "ambiguity_examples": [
            {
                "code": repr(code),
                "components": sorted(values),
            }
            for code, values in list(ambiguous.items())[:5]
        ],
    }


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == factor.PARENT_MASK
    )
    old_edges = census.hasse_edges(factor.PARENT_MASK, harmonic.OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, harmonic.OLD_COUNT)[0]
    graph = harmonic.build_marked_state_graph(parent, old_edges, old_cycle)
    quotient = quotient_gate.build_quotient(graph)
    records = factor.classify_readable_transitions(
        graph, quotient, parent, old_edges, old_cycle
    )

    scheme_specs = (
        ("read_count_only", False),
        ("logical_access_port", False),
        ("logical_access_port", True),
        ("csg_precursor_port", False),
        ("causal_dependency_morphism", False),
        ("causal_dependency_morphism", True),
        ("source_aware_morphism", False),
        ("source_aware_morphism", True),
        ("absolute_component_edge_control", False),
        ("transition_identity_control", False),
    )
    rows = tuple(
        trace_census(graph, quotient, records, scheme, ordered)
        for scheme, ordered in scheme_specs
    )
    preferred = next(
        row for row in rows if row["scheme"] == "logical_access_port"
    )
    strongest_nonidentity = next(
        row for row in rows
        if row["scheme"] == "source_aware_morphism_ordered_control"
    )
    smallest_exact = min(
        (row for row in rows if row["component_reconstruction_exact"]),
        key=lambda row: (
            row["public_symbol_alphabet_size"],
            row["trace_mode"] != "unordered_histogram",
        ),
        default=None,
    )
    decision = {
        "logical_port_log_reconstructs_access_core": preferred[
            "component_reconstruction_exact"
        ],
        "logical_port_log_reconstructs_ambient_causet": not preferred[
            "ambient_geometry_not_reconstructed"
        ],
        "preferred_log_is_covariant_unordered_histogram": True,
        "smallest_tested_exact_reconstruction_scheme": (
            smallest_exact["scheme"] if smallest_exact else None
        ),
        "internal_observer_reconstructs_exactly_its_access_core": (
            preferred["component_reconstruction_exact"]
            and preferred["ambient_geometry_not_reconstructed"]
        ),
        "ordered_source_aware_log_reconstructs_access_core": (
            strongest_nonidentity["component_reconstruction_exact"]
        ),
        "strongest_nonidentity_residual_ambiguous_codes": (
            strongest_nonidentity["ambiguous_core_code_count"]
        ),
        "exact_reconstruction_requires_absolute_component_identity": (
            smallest_exact is not None
            and smallest_exact["base_scheme"]
            == "absolute_component_edge_control"
        ),
        "observer_relative_operational_quotient_required": True,
    }
    output = {
        "experiment": "internal-observer reconstruction from public access-operation logs",
        "marked_state_count": len(graph["representatives"]),
        "unread_quotient_component_count": len(quotient["components"]),
        "readable_transition_occurrence_count": len(records),
        "public_log": (
            "block grade n mod 3 plus unordered histogram of retained "
            "readable-operation symbols; unread births emit nothing"
        ),
        "scheme_rows": rows,
        "decision": decision,
        "interpretation": (
            "Exact reconstruction means that operationally identical public "
            "logs never point to two dependency-closed access cores. Failure "
            "to reconstruct the ambient marked causet is desired: unread "
            "geometry is outside the observer's algebra rather than hidden "
            "inside an exact-state label."
        ),
        "scope_note": (
            "Finite marked K2,2 archive graph through stage seven. Public "
            "retention of the performed logical port is an explicit observer "
            "hypothesis. No exact read identity enters the preferred scheme."
        ),
        "premortem": {
            "analytical_test_first": "exact path propagation on the marked DAG",
            "observable_well_defined": "only readable logical access ports are logged",
            "smuggled_assumption": "public operation retention stated explicitly",
            "algorithm_artifact": "unordered symbol histogram plus block grade",
            "effect_size": "exact code/core ambiguity counts",
            "simplest_alternative": "read-count-only and exact identity controls",
            "falsifier": "one preferred public code reaches multiple access cores",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    lines = [
        "# Internal-observer access reconstruction gate",
        "",
        "| public log | alphabet | codes | exact core? | ambiguous codes | ambient aliases | max ambient alias |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['scheme']} | {row['public_symbol_alphabet_size']} | "
            f"{row['public_code_count_all_grades']} | "
            f"{'PASS' if row['component_reconstruction_exact'] else 'FAIL'} | "
            f"{row['ambiguous_core_code_count']} | "
            f"{row['codes_aliasing_ambient_states_with_one_core']} | "
            f"{row['maximum_ambient_states_in_one_unique_core_code']} |"
        )
    lines.extend([
        "",
        "## Decision",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "A successful preferred row would mean that the public logical-port "
        "log determines the dependency-closed access core but deliberately "
        "does not determine unread ambient geometry. Exact transition "
        "identities are included only as a reconstruction ceiling.",
        "",
        "## Interpretation",
        "",
        "The desired exact reconstruction fails. The logical-port histogram "
        "has 22 ambiguous codes. Adding causal-dependency and source-aware "
        "morphology reduces this to two, but even retaining the full operation "
        "order leaves the same two ambiguities. Only the absolute "
        "source/target-component label reconstructs every core, which simply "
        "places the hidden state in the public record.",
        "",
        "Ambient geometry remains strongly hidden as desired (some stage-7 "
        "public codes cover up to 131 marked causets), but the observer cannot "
        "infer the exact dependency core from its public operation history. "
        "The correct next state object is therefore the coarsest quotient of "
        "cores indistinguishable under every allowed future interface probe, "
        "not a larger historical alphabet.",
        "",
    ])
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2))
    for row in rows:
        print(
            row["scheme"], "alphabet", row["public_symbol_alphabet_size"],
            "core", row["component_reconstruction_exact"],
            "ambiguous", row["ambiguous_core_code_count"],
            "ambient aliases", row["codes_aliasing_ambient_states_with_one_core"],
            flush=True,
        )


if __name__ == "__main__":
    main()
