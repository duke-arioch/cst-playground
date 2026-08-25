"""Can durable potential memory correct the stage-7 reader-current law?

The local quadratic incidence formula no longer equals the selected stage-8 f.
This gate treats that formula as the base operation and asks whether canonical
potential memory plus bounded incidence metadata deterministically predicts the
exact or signed-Z6 stage-8 first-order response.  No output-derived f data is
allowed in a candidate input.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
import pickle
from pathlib import Path

import stage7_intrinsic_formula_search as intrinsic
import stage8_h2_finite_state_transducer_gate as transducer


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
DESCRIPTOR_CACHE = HERE / "stage8_reader_current_descriptor_cache.pkl"
OUTPUT = HERE / "stage8_f_durable_memory_gate.json"


def fraction_key(value):
    value = Fraction(value)
    return value.numerator, value.denominator


def sign(value):
    return (value > 0) - (value < 0)


def signed_z6(value):
    value = Fraction(value)
    if value.denominator != 1:
        raise ValueError("signed-Z6 code requires integral f")
    return sign(value), abs(value.numerator) % 6


def zero_mod6(value):
    value = int(value)
    return int(value == 0), value % 6


def load_descriptors(keys):
    if DESCRIPTOR_CACHE.exists():
        with DESCRIPTOR_CACHE.open("rb") as handle:
            cached = pickle.load(handle)
        if keys <= cached.keys():
            return cached
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    result = {}
    for number, key in enumerate(keys, 1):
        if number % 2000 == 0:
            print("descriptors", number, "/", len(keys), flush=True)
        row = intrinsic.descriptor(key, problem["ledger"])
        result[key] = {
            "formula_f": intrinsic.compact_incidence_formula(row),
            "both_readable": row["both_readable"],
            "full_support": row["full_support"],
            "reader_count": row["joint_reader_count"],
            "reader_sinks": row["reader_sink_count"],
            "reader_hasse_in": row["reader_hasse_in"],
            "reader_hasse_out": row["reader_hasse_out"],
            "reader_boundary": row["reader_boundary"],
            "nonreader_boundary": row["nonreader_boundary"],
        }
    with DESCRIPTOR_CACHE.open("wb") as handle:
        pickle.dump(result, handle, protocol=pickle.HIGHEST_PROTOCOL)
    return result


def candidate_inputs(state, read_summary, descriptor, read_class):
    formula = descriptor["formula_f"]
    formula_sector = signed_z6(formula)
    l1 = state["log1"]
    log_pair = state["log_pair"]
    incidence = (
        int(read_summary["boundary_total"] > 0),
        read_summary["new_hasse_count"] % 2,
        int(read_summary["joint_reader_count"] == 0),
        read_summary["joint_reader_count"] % 3,
    )
    reader_residues = tuple(
        zero_mod6(descriptor[name])
        for name in (
            "reader_count", "reader_sinks", "reader_hasse_in",
            "reader_hasse_out", "reader_boundary", "nonreader_boundary",
        )
    )
    exact_reader_counts = tuple(
        descriptor[name]
        for name in (
            "reader_count", "reader_sinks", "reader_hasse_in",
            "reader_hasse_out", "reader_boundary", "nonreader_boundary",
        )
    )
    gate = descriptor["both_readable"], descriptor["full_support"]
    return {
        "formula_sector": (formula_sector,),
        "formula_sector_l1": (l1, formula_sector),
        "formula_sector_logpair": (log_pair, formula_sector),
        "formula_sector_incidence": (formula_sector, gate, incidence),
        "formula_sector_l1_incidence": (l1, formula_sector, gate, incidence),
        "formula_sector_logpair_incidence": (
            log_pair, formula_sector, gate, incidence,
        ),
        "formula_sector_reader_residues": (
            formula_sector, gate, reader_residues,
        ),
        "formula_sector_l1_reader_residues": (
            l1, formula_sector, gate, reader_residues,
        ),
        "formula_sector_logpair_reader_residues": (
            log_pair, formula_sector, gate, reader_residues,
        ),
        "formula_exact_logpair_incidence_control": (
            log_pair, fraction_key(formula), gate, incidence,
        ),
        "formula_exact_logpair_reader_counts_control": (
            log_pair, fraction_key(formula), gate, exact_reader_counts,
        ),
        "exact_read_class_control": repr(read_class),
    }


def output_values(exact_f, child_state):
    return {
        "parity": int(Fraction(exact_f) % 2),
        "signed_z6": signed_z6(exact_f),
        "exact_f": fraction_key(exact_f),
        "exact_f_and_child_l1": (
            fraction_key(exact_f), child_state["log1"],
        ),
        "exact_f_and_child_logpair": (
            fraction_key(exact_f), child_state["log_pair"],
        ),
    }


def determinism_audit(records, input_kind, output_kind):
    table = defaultdict(set)
    edge_counts = Counter()
    alphabet = set()
    for record in records:
        symbol = record["inputs"][input_kind]
        output = record["outputs"][output_kind]
        table[symbol].add(output)
        edge_counts[symbol] += 1
        alphabet.add(symbol)
    conflicts = {key: values for key, values in table.items() if len(values) > 1}
    return {
        "input_kind": input_kind,
        "output_kind": output_kind,
        "input_alphabet_size": len(alphabet),
        "observed_table_entry_count": len(table),
        "conflicting_key_count": len(conflicts),
        "conflicting_edge_count": sum(edge_counts[key] for key in conflicts),
        "deterministic": not conflicts,
        "sample_conflicts": tuple({
            "input": repr(key)[:800],
            "distinct_output_count": len(values),
            "outputs": tuple(repr(value) for value in list(values)[:8]),
        } for key, values in list(conflicts.items())[:8]),
    }


def main():
    data = transducer.load_joint_data()
    graph = data["graph"]
    potentials = data["potentials"]
    read_classes = {edge["read_class"] for edge in graph["edges"]}
    descriptors = load_descriptors(read_classes)
    summaries = {}
    records = []
    seen_edges = set()
    for edge in graph["edges"]:
        edge_key = (
            edge["parent"], edge["child"], edge["read_class"],
            edge["q"], edge["z"],
        )
        if edge_key in seen_edges:
            continue
        seen_edges.add(edge_key)
        read_class = edge["read_class"]
        if read_class not in summaries:
            summaries[read_class] = transducer.read_summary(read_class)
        parent_labels = transducer.state_labels(potentials[edge["parent"]])
        child_labels = transducer.state_labels(potentials[edge["child"]])
        parent_state = {
            "log1": parent_labels["log_pair"][0],
            "log_pair": parent_labels["log_pair"],
        }
        child_state = {
            "log1": child_labels["log_pair"][0],
            "log_pair": child_labels["log_pair"],
        }
        records.append({
            "inputs": candidate_inputs(
                parent_state, summaries[read_class],
                descriptors[read_class], read_class,
            ),
            "outputs": output_values(edge["q"][1], child_state),
        })
    print("records", len(records), "read classes", len(read_classes), flush=True)

    input_kinds = tuple(records[0]["inputs"])
    output_kinds = tuple(records[0]["outputs"])
    audits = []
    for input_kind in input_kinds:
        for output_kind in output_kinds:
            row = determinism_audit(records, input_kind, output_kind)
            audits.append(row)
            print(
                input_kind, output_kind, row["conflicting_key_count"],
                flush=True,
            )

    stationary_inputs = tuple(
        name for name in input_kinds
        if "exact" not in name and name != "exact_read_class_control"
    )
    output = {
        "experiment": "durable-memory correction of reader-current f",
        "deduplicated_edge_record_count": len(records),
        "intrinsic_read_class_count": len(read_classes),
        "determinism_audits": audits,
        "decision": {
            "bounded_memory_incidence_predicts_f_parity": any(
                row["input_kind"] in stationary_inputs
                and row["output_kind"] == "parity" and row["deterministic"]
                for row in audits
            ),
            "bounded_memory_incidence_predicts_signed_z6_f": any(
                row["input_kind"] in stationary_inputs
                and row["output_kind"] == "signed_z6" and row["deterministic"]
                for row in audits
            ),
            "bounded_memory_incidence_predicts_exact_f": any(
                row["input_kind"] in stationary_inputs
                and row["output_kind"] == "exact_f" and row["deterministic"]
                for row in audits
            ),
            "bounded_memory_incidence_closes_exact_l1_update": any(
                row["input_kind"] in stationary_inputs
                and row["output_kind"] == "exact_f_and_child_l1"
                and row["deterministic"]
                for row in audits
            ),
            "exact_read_class_control_passes": any(
                row["input_kind"] == "exact_read_class_control"
                and row["output_kind"] == "exact_f" and row["deterministic"]
                for row in audits
            ),
        },
        "scope_note": (
            "The bounded models are nested, preregistered summaries of the "
            "old reader-current formula, canonical potential memory, and "
            "finite incidence residues. Failure does not exclude another "
            "durable register or another bounded local observable."
        ),
        "premortem": {
            "analytical_test_first": "exact determinism census",
            "observable_well_defined": "canonical potential and read classes",
            "smuggled_assumption": "nested inputs declared before results",
            "algorithm_artifact": "no global stage or birth index input",
            "effect_size": "exact conflicting keys and edges",
            "simplest_alternative": "exact formula/count and read-class controls",
            "falsifier": "same bounded memory/input with different f sector",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
