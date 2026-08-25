"""Test a small relational reader-motif law for the stage-8 H^2 channel."""

from __future__ import annotations

from fractions import Fraction
import json
import math
import pickle
from pathlib import Path

import stage7_intrinsic_formula_search as search
import stage8_h2_feature_obstruction_diagnostic as diagnostic
import stage8_h2_higher_order_gate as higher
import stage8_h2_intrinsic_formula_gate as formula
import stage8_quadratic_projective_gate as stage8


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
EQUATION_CACHE = HERE / "stage8_h2_affine_equations_cache.pkl"
OUTPUT = HERE / "stage8_h2_reader_motif_formula_gate.json"


MOTIF_NAMES = (
    "reader_boundary_times_in",
    "reader_boundary_times_out",
    "reader_boundary_times_in_out",
    "reader_boundary_times_in_square",
    "reader_boundary_times_out_square",
    "reader_source_boundary",
    "reader_sink_boundary",
    "reader_in_square",
    "reader_out_square",
    "reader_in_out",
    "rr_edge_source_boundary",
    "rr_edge_target_boundary",
    "rr_edge_boundary_product",
    "rr_edge_boundary_difference_square",
    "reader_in_wedge",
    "reader_out_wedge",
    "reader_path2_count",
    "reader_path2_middle_boundary",
)


def motif_values(key, descriptor):
    records = {record["vertex"]: record for record in descriptor["new_records"]}
    readers = {
        vertex: record for vertex, record in records.items()
        if record["joint_reader"]
    }
    values = {
        "reader_boundary_times_in": sum(
            row["boundary"] * row["hasse_new_in"] for row in readers.values()
        ),
        "reader_boundary_times_out": sum(
            row["boundary"] * row["hasse_new_out"] for row in readers.values()
        ),
        "reader_boundary_times_in_out": sum(
            row["boundary"] * row["hasse_new_in"] * row["hasse_new_out"]
            for row in readers.values()
        ),
        "reader_boundary_times_in_square": sum(
            row["boundary"] * row["hasse_new_in"] ** 2
            for row in readers.values()
        ),
        "reader_boundary_times_out_square": sum(
            row["boundary"] * row["hasse_new_out"] ** 2
            for row in readers.values()
        ),
        "reader_source_boundary": sum(
            row["boundary"] for row in readers.values()
            if row["hasse_new_in"] == 0
        ),
        "reader_sink_boundary": sum(
            row["boundary"] for row in readers.values()
            if row["hasse_new_out"] == 0
        ),
        "reader_in_square": sum(
            row["hasse_new_in"] ** 2 for row in readers.values()
        ),
        "reader_out_square": sum(
            row["hasse_new_out"] ** 2 for row in readers.values()
        ),
        "reader_in_out": sum(
            row["hasse_new_in"] * row["hasse_new_out"]
            for row in readers.values()
        ),
        "reader_in_wedge": sum(
            math.comb(row["hasse_new_in"], 2) for row in readers.values()
        ),
        "reader_out_wedge": sum(
            math.comb(row["hasse_new_out"], 2) for row in readers.values()
        ),
    }
    relation, _cycle, _support, _boundary = key
    count = descriptor["count"]
    edges = tuple(
        (source, target) for source, target in search.hasse_edges(relation, count)
        if source in readers and target in readers
    )
    values.update({
        "rr_edge_source_boundary": sum(
            readers[source]["boundary"] for source, _target in edges
        ),
        "rr_edge_target_boundary": sum(
            readers[target]["boundary"] for _source, target in edges
        ),
        "rr_edge_boundary_product": sum(
            readers[source]["boundary"] * readers[target]["boundary"]
            for source, target in edges
        ),
        "rr_edge_boundary_difference_square": sum(
            (readers[source]["boundary"] - readers[target]["boundary"]) ** 2
            for source, target in edges
        ),
    })
    incoming = {}
    outgoing = {}
    for source, target in edges:
        outgoing.setdefault(source, []).append(target)
        incoming.setdefault(target, []).append(source)
    path2 = [
        (source, middle, target)
        for middle in readers
        for source in incoming.get(middle, ())
        for target in outgoing.get(middle, ())
    ]
    values.update({
        "reader_path2_count": len(path2),
        "reader_path2_middle_boundary": sum(
            readers[middle]["boundary"] for _source, middle, _target in path2
        ),
    })
    return values


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        lifted = pickle.load(handle)
    f_lookup = lifted["full_base"]
    source, _target, _new = stage8.variable_sets(problem["ledger"])
    descriptors = {
        key: search.descriptor(key, problem["ledger"]) for key in source
    }
    vectors = formula.nested_vectors(
        source, descriptors, f_lookup
    )["quadratic_plus_generated"]
    for key in source:
        if not formula.gate_active(descriptors[key]):
            continue
        for name, value in motif_values(key, descriptors[key]).items():
            if value:
                vectors[key][f"motif:{name}"] = Fraction(value)
    names = formula.parameter_names(vectors)

    witness_audit = []
    for mask, support_a, support_b, label in diagnostic.WITNESSES:
        class_row, rhs = diagnostic.target_row(
            problem, f_lookup, mask, support_a, support_b
        )
        transformed = formula.transformed_row(class_row, vectors)
        motif_row = {
            name: value for name, value in transformed.items()
            if name.startswith("motif:")
        }
        witness_audit.append({
            "label": label,
            "right_hand_side": str(rhs),
            "nonzero_motif_column_count": len(motif_row),
            "motif_row": {
                name: str(value) for name, value in motif_row.items()
            },
        })
    print("witness motif coupling", witness_audit, flush=True)
    if any(not row["nonzero_motif_column_count"] for row in witness_audit):
        raise AssertionError("predeclared motif basis is blind to a source cluster")

    with EQUATION_CACHE.open("rb") as handle:
        equations = pickle.load(handle)
    print(
        "motif model", len(names), "parameters", len(equations),
        "equations", flush=True,
    )
    parameters, solve_audit = formula.exact_stream_solve(
        equations, vectors, names, "reader_motif"
    )
    equation_check = None
    full_audit = None
    nonzero_parameters = None
    value_census = None
    if parameters is not None:
        g_lookup = formula.evaluate_formula(source, vectors, parameters)
        equation_check = formula.equation_audit(equations, g_lookup)
        full_audit = higher.full_audit(problem, f_lookup, g_lookup)
        nonzero_parameters = {
            name: str(value) for name, value in parameters.items() if value
        }
        value_census = {
            "nonzero_class_count": sum(bool(value) for value in g_lookup.values()),
            "distinct_value_count": len(set(g_lookup.values())),
            "maximum_absolute_value": str(max(
                (abs(value) for value in g_lookup.values()), default=0
            )),
        }
    output = {
        "experiment": "small relational reader-motif formula gate",
        "base_parameter_count": len(names) - len(MOTIF_NAMES),
        "predeclared_motif_count": len(MOTIF_NAMES),
        "total_parameter_count": len(names),
        "motif_names": MOTIF_NAMES,
        "source_cluster_coupling_audit": witness_audit,
        "solve_audit": solve_audit,
        "exact_equation_audit": equation_check,
        "full_order_one_through_six_audit": full_audit,
        "nonzero_parameters": nonzero_parameters,
        "value_census": value_census,
        "decision": {
            "both_source_clusters_visible": all(
                row["nonzero_motif_column_count"] for row in witness_audit
            ),
            "motif_formula_exactly_consistent": parameters is not None,
            "full_sewing_verified": bool(
                full_audit is not None and full_audit["all_orders_pass"]
            ),
            "compact_motif_law_established": bool(
                equation_check is not None
                and equation_check["violation_count"] == 0
                and full_audit is not None and full_audit["all_orders_pass"]
            ),
        },
        "scope_note": (
            "Failure rejects this predeclared 18-motif vocabulary only. A "
            "pass would still require stage-9 persistence before an all-depth claim."
        ),
        "premortem": {
            "analytical_test_first": "exact source coupling then image membership",
            "observable_well_defined": "isomorphism-invariant local reader motifs",
            "smuggled_assumption": "the 18-motif vocabulary is a declared model choice",
            "algorithm_artifact": "substitution into original exact equations",
            "effect_size": "exact rational residual",
            "simplest_alternative": "aggregate powers were already excluded",
            "falsifier": "augmented feature inconsistency",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("result", output, flush=True)


if __name__ == "__main__":
    main()
