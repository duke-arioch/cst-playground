"""Test whether exact f can be a symbolic payload over finite control.

The best stationary-control candidate keeps f exact and reduces all additional
geometric reads to a bounded symbol.  This gate removes f from the discrete
alphabet and asks whether each output component is a low-degree polynomial in
f, with coefficients selected by finite control and (optionally) memory state.
Underdetermined groups are reported separately and never counted as evidence.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path

import stage8_h2_stationary_alphabet_gate as stationary


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "stage8_h2_symbolic_payload_gate.json"

CONTROL_DEFINITION = (
    ("boundary_total", "presence"),
    ("new_hasse_count", "mod2"),
    ("joint_reader_count", "zero_mod3"),
)


def as_fraction(pair):
    return Fraction(pair[0], pair[1])


def control_symbol(reduced):
    return tuple(reduced[name][reducer] for name, reducer in CONTROL_DEFINITION)


def output_components(output):
    g, child = output
    return {
        "g": as_fraction(g),
        "child_log1": as_fraction(child[0]),
        "child_log2": as_fraction(child[1]),
    }


def interpolate(points, degree):
    """Return exact coefficients or a precise failure classification."""
    by_x = defaultdict(set)
    for x, y in points:
        by_x[Fraction(x)].add(Fraction(y))
    repeated_conflicts = sum(len(values) > 1 for values in by_x.values())
    if repeated_conflicts:
        return {
            "status": "same_x_conflict",
            "distinct_x_count": len(by_x),
            "same_x_conflict_count": repeated_conflicts,
        }
    values = tuple(sorted(
        (x, next(iter(ys))) for x, ys in by_x.items()
    ))
    needed = degree + 1
    if len(values) < needed:
        return {
            "status": "underdetermined",
            "distinct_x_count": len(values),
            "needed_distinct_x_count": needed,
        }

    # Exact Gaussian elimination on the first needed distinct x values.
    matrix = [
        [x ** power for power in range(needed)] + [y]
        for x, y in values[:needed]
    ]
    for column in range(needed):
        pivot = next(
            row for row in range(column, needed)
            if matrix[row][column]
        )
        matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
        inverse = Fraction(1, 1) / matrix[column][column]
        matrix[column] = [value * inverse for value in matrix[column]]
        for row in range(needed):
            if row == column:
                continue
            factor = matrix[row][column]
            if factor:
                matrix[row] = [
                    left - factor * right
                    for left, right in zip(matrix[row], matrix[column])
                ]
    coefficients = tuple(matrix[row][-1] for row in range(needed))
    failures = tuple(
        (x, y, sum(
            coefficient * x ** power
            for power, coefficient in enumerate(coefficients)
        ))
        for x, y in values
        if y != sum(
            coefficient * x ** power
            for power, coefficient in enumerate(coefficients)
        )
    )
    return {
        "status": "identified_pass" if not failures else "identified_fail",
        "distinct_x_count": len(values),
        "coefficient_count": needed,
        "coefficients": tuple(str(value) for value in coefficients),
        "failed_point_count": len(failures),
        "sample_failure": None if not failures else tuple(
            str(value) for value in failures[0]
        ),
    }


def group_audit(records, grouping, target, degree):
    groups = defaultdict(list)
    controls = set()
    states = set()
    for state, reduced, output in records:
        f_value = reduced["f"]["exact_control"]
        control = control_symbol(reduced)
        controls.add(control)
        states.add(state)
        key = control if grouping == "control_only" else (state, control)
        groups[key].append((f_value, output_components(output)[target]))
    results = {key: interpolate(points, degree) for key, points in groups.items()}
    statuses = Counter(row["status"] for row in results.values())
    identified = statuses["identified_pass"] + statuses["identified_fail"]
    return {
        "grouping": grouping,
        "target": target,
        "degree": degree,
        "finite_control_symbol_count": len(controls),
        "observed_memory_state_count": len(states),
        "group_count": len(groups),
        "status_counts": dict(statuses),
        "identified_group_count": identified,
        "identified_pass_fraction": (
            None if not identified else statuses["identified_pass"] / identified
        ),
        "all_identified_groups_pass": (
            identified > 0 and statuses["identified_fail"] == 0
            and statuses["same_x_conflict"] == 0
        ),
        "distinct_f_count_histogram": dict(Counter(
            row["distinct_x_count"] for row in results.values()
        )),
        "sample_failures": tuple(
            {
                "group": repr(key),
                **row,
            }
            for key, row in results.items()
            if row["status"] in ("same_x_conflict", "identified_fail")
        )[:10],
    }


def main():
    records = stationary.prepared_records()
    controls = {control_symbol(reduced) for _state, reduced, _output in records}
    full_symbols = {
        (reduced["f"]["exact_control"], control_symbol(reduced))
        for _state, reduced, _output in records
    }
    audits = []
    for grouping in ("control_only", "state_control"):
        for target in ("g", "child_log1", "child_log2"):
            for degree in (0, 1, 2, 3):
                audits.append(group_audit(
                    records, grouping, target, degree
                ))
    output = {
        "experiment": "symbolic f payload over bounded geometric control",
        "deduplicated_edge_record_count": len(records),
        "control_definition": CONTROL_DEFINITION,
        "finite_control_symbol_count": len(controls),
        "observed_exact_f_control_symbol_count": len(full_symbols),
        "polynomial_audits": audits,
        "decision": {
            "finite_geometric_control_found": True,
            "exact_f_eliminated_from_discrete_alphabet": True,
            "affine_child_log1_rule_passes_all_identified_groups": any(
                row["grouping"] == "state_control"
                and row["target"] == "child_log1"
                and row["degree"] == 1
                and row["all_identified_groups_pass"]
                for row in audits
            ),
            "one_degree_fits_all_outputs_on_identified_groups": any(
                all(
                    next(
                        row for row in audits
                        if row["grouping"] == "state_control"
                        and row["target"] == target
                        and row["degree"] == degree
                    )["all_identified_groups_pass"]
                    for target in ("g", "child_log1", "child_log2")
                )
                for degree in (1, 2, 3)
            ),
            "fully_identified_symbolic_transducer_found": any(
                all(
                    next(
                        row for row in audits
                        if row["grouping"] == "state_control"
                        and row["target"] == target
                        and row["degree"] == degree
                    )["all_identified_groups_pass"]
                    and next(
                        row for row in audits
                        if row["grouping"] == "state_control"
                        and row["target"] == target
                        and row["degree"] == degree
                    )["status_counts"].get("underdetermined", 0) == 0
                    for target in ("g", "child_log1", "child_log2")
                )
                for degree in (1, 2, 3)
            ),
        },
        "scope_note": (
            "A polynomial family is evidence only on groups with at least "
            "degree+1 distinct f values. Underdetermined groups are not passes."
        ),
        "premortem": {
            "analytical_test_first": "exact interpolation",
            "observable_well_defined": "exact g and child potential components",
            "smuggled_assumption": "degrees zero through three declared",
            "algorithm_artifact": "f treated as data, not a birth-step clock",
            "effect_size": "identified and underdetermined groups separated",
            "simplest_alternative": "single-f groups explicitly non-evidential",
            "falsifier": "any overdetermined group off its polynomial",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
