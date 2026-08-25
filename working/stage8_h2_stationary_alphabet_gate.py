"""Search for a bounded stationary input alphabet for the exact H^2 machine.

The raw four-scalar interfaces found previously contain integer counts whose
alphabets can grow with the read core.  Here every reduction is fixed before
testing and has a horizon-independent finite codomain.  A candidate passes
only if (current (L1,L2), reduced input) predicts exact (g,next (L1,L2)) on
all distinct marked transitions.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

import stage8_h2_transducer_feature_ablation as ablation


HERE = Path(__file__).resolve().parent
ABLATION = HERE / "stage8_h2_transducer_feature_ablation.json"
OUTPUT = HERE / "stage8_h2_stationary_alphabet_gate.json"


def sign(value):
    return (value > 0) - (value < 0)


def nonnegative_reductions(value):
    if value < 0:
        raise ValueError(f"expected nonnegative count, received {value}")
    return {
        "presence": int(value > 0),
        "cap2": min(value, 2),
        "mod2": value % 2,
        "mod3": value % 3,
        "zero_mod3": (int(value == 0), value % 3),
        "exact_control": value,
    }


def f_reductions(value):
    value = Fraction(value[0], value[1])
    if value.denominator != 1:
        raise ValueError("stationary f reducers currently require integer f")
    integer = value.numerator
    return {
        "sign": sign(integer),
        "mod2": integer % 2,
        "mod3": integer % 3,
        "signed_mod2": (sign(integer), abs(integer) % 2),
        "signed_mod3": (sign(integer), abs(integer) % 3),
        "signed_cap2": max(-2, min(integer, 2)),
        "exact_control": integer,
    }


def normalized_count(name, value):
    # The read class always retains the four-event archive.  Remove that fixed
    # background from core size and total relation/Hasse counts before taking
    # caps or residues.  This is not the parent growth stage.
    if name == "count":
        return value - 4
    if name in ("relation_count", "hasse_count"):
        return value - 4
    return value


def prepared_records():
    raw_records = ablation.build_records()
    records = []
    for state, full_symbol, output in raw_records:
        raw = dict(zip(ablation.FEATURE_NAMES, full_symbol))
        reduced = {"f": f_reductions(raw["f"])}
        for name, value in raw.items():
            if name == "f":
                continue
            if name == "full_support":
                reduced[name] = {"boolean": bool(value)}
            else:
                reduced[name] = nonnegative_reductions(
                    normalized_count(name, value)
                )
        records.append((state, reduced, output))
    return records


def audit(records, feature_names, reducers):
    table = {}
    alphabet = set()
    state_input_counts = Counter()
    first_conflict = None
    conflicting_revisits = 0
    for state, reduced, output in records:
        symbol = tuple(
            reduced[name][reducer]
            for name, reducer in zip(feature_names, reducers)
        )
        alphabet.add(symbol)
        key = state, symbol
        state_input_counts[key] += 1
        previous = table.get(key)
        if previous is None:
            table[key] = output
        elif previous != output:
            conflicting_revisits += 1
            if first_conflict is None:
                first_conflict = {
                    "state": repr(state),
                    "symbol": repr(symbol),
                    "first_output": repr(previous),
                    "second_output": repr(output),
                }
            # Exact determinism is already falsified.  Stop early; effect size
            # is measured in a second full pass for the best failures only.
            break
    return {
        "deterministic": first_conflict is None,
        "alphabet_size": len(alphabet),
        "observed_table_entry_count": len(table),
        "records_examined_before_first_conflict": (
            len(records) if first_conflict is None else sum(
                state_input_counts.values()
            )
        ),
        "first_conflict": first_conflict,
    }


def reducer_products(feature_names):
    choices = []
    for name in feature_names:
        if name == "f":
            choices.append(tuple(f_reductions((0, 1))))
        elif name == "full_support":
            choices.append(("boolean",))
        else:
            choices.append(tuple(nonnegative_reductions(0)))
    products = [()]
    for alternatives in choices:
        products = [
            prefix + (value,)
            for prefix in products for value in alternatives
        ]
    return products


def is_strictly_stationary(reducers):
    return "exact_control" not in reducers


def full_conflict_audit(records, feature_names, reducers):
    table = {}
    conflict_keys = set()
    conflicting_edges = 0
    alphabet = set()
    for state, reduced, output in records:
        symbol = tuple(
            reduced[name][reducer]
            for name, reducer in zip(feature_names, reducers)
        )
        alphabet.add(symbol)
        key = state, symbol
        previous = table.get(key)
        if previous is None:
            table[key] = output
        elif previous != output:
            conflict_keys.add(key)
            conflicting_edges += 1
    return {
        "alphabet_size": len(alphabet),
        "observed_table_entry_count": len(table),
        "conflicting_key_count": len(conflict_keys),
        "conflicting_revisit_count": conflicting_edges,
    }


def main():
    prior = json.loads(ABLATION.read_text(encoding="utf-8"))
    minimal_feature_sets = tuple(
        tuple(row["features"])
        for row in prior["minimum_deterministic_subsets"]
    )
    records = prepared_records()
    print(
        "records", len(records), "minimal raw interfaces",
        len(minimal_feature_sets), flush=True,
    )

    audits = []
    passes = []
    stationary_failures = []
    for set_index, feature_names in enumerate(minimal_feature_sets, 1):
        print(
            "interface", set_index, "/", len(minimal_feature_sets),
            feature_names, flush=True,
        )
        for reducers in reducer_products(feature_names):
            result = audit(records, feature_names, reducers)
            row = {
                "features": feature_names,
                "reducers": reducers,
                "strictly_stationary": is_strictly_stationary(reducers),
                **result,
            }
            audits.append(row)
            if result["deterministic"]:
                passes.append(row)
            elif row["strictly_stationary"]:
                stationary_failures.append(row)

    stationary_passes = [row for row in passes if row["strictly_stationary"]]
    stationary_passes.sort(key=lambda row: (
        row["alphabet_size"], row["observed_table_entry_count"],
        row["features"], row["reducers"],
    ))
    control_passes = [row for row in passes if not row["strictly_stationary"]]
    control_passes.sort(key=lambda row: (
        row["alphabet_size"], row["observed_table_entry_count"],
    ))

    # Quantify the closest stationary failures without data-dependent reruns
    # of the candidate search.  "Closest" here means latest first conflict.
    stationary_failures.sort(
        key=lambda row: row["records_examined_before_first_conflict"],
        reverse=True,
    )
    closest = []
    for row in stationary_failures[:20]:
        closest.append({
            **row,
            "full_conflict_audit": full_conflict_audit(
                records, row["features"], row["reducers"]
            ),
        })

    output = {
        "experiment": "bounded stationary alphabet gate for exact H2 transducer",
        "deduplicated_edge_record_count": len(records),
        "raw_minimal_interface_count": len(minimal_feature_sets),
        "candidate_encoding_count": len(audits),
        "strictly_stationary_candidate_count": sum(
            row["strictly_stationary"] for row in audits
        ),
        "deterministic_candidate_count": len(passes),
        "deterministic_strictly_stationary_count": len(stationary_passes),
        "best_stationary_passes": stationary_passes[:50],
        "best_control_passes": control_passes[:20],
        "closest_stationary_failures": closest,
        "decision": {
            "bounded_stationary_alphabet_found": bool(stationary_passes),
            "exact_raw_control_recovered": any(
                all(reducer == "exact_control" or reducer == "boolean"
                    for reducer in row["reducers"])
                for row in control_passes
            ),
            "finite_horizon_input_aliasing_removed": bool(stationary_passes),
        },
        "declared_reducers": {
            "nonnegative_counts": tuple(nonnegative_reductions(0)),
            "first_order_response_f": tuple(f_reductions((0, 1))),
            "fixed_archive_background_removed_from": (
                "count", "relation_count", "hasse_count",
            ),
        },
        "scope_note": (
            "The scan is exhaustive only over bounded reductions of the 21 "
            "previously minimal four-feature raw interfaces.  A failure does "
            "not exclude other bounded local observables."
        ),
        "premortem": {
            "analytical_test_first": "exact collision audit on existing ledger",
            "observable_well_defined": "quotient-invariant read summaries",
            "smuggled_assumption": "all reducers declared before inspection",
            "algorithm_artifact": "global parent stage is not an input",
            "effect_size": "exact conflicts, not statistical fit",
            "simplest_alternative": "raw exact-count controls retained separately",
            "falsifier": "one repeated reduced state/input with different exact output",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
