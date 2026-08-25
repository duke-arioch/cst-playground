"""Finite-horizon quotient for the strictly certified observer record.

The only derived classical records are the block grade, whether a birth
performed an archive read, and (for a read) the orthogonal H in Z3 x Z3 flag.
No access-port or causal-morphism descriptor is exposed.  The script first
computes the exact one-step support quotient at the stage-7 cut.  It then uses
the six already-declared scalar baselines as controls to propagate exact
read/no-read beliefs and expose what a probability-level quotient would still
depend on.  Those controls are not promoted to the full decorated dynamics.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path

import completion_location_harmonic_generator_gate as harmonic
import internal_observer_operational_quotient_gate as operational


HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "internal_observer_certified_record_quotient_gate.json"
RESULT = HERE / "internal_observer_certified_record_quotient_gate_result.md"


def baseline_label(baseline):
    if baseline["kind"] == "uniform":
        return "uniform"
    return "csg:" + ",".join(map(str, baseline["couplings"]))


def fraction_text(value):
    return str(value.numerator) if value.denominator == 1 else str(value)


def next_probability_defined(baseline):
    return (
        baseline["kind"] == "uniform"
        or len(baseline["couplings"]) >= 8
    )


def stage7_support_audit(graph, quotient):
    state_menus = {}
    for state in graph["states_by_stage"][7]:
        event_types = frozenset(
            "read_H" if transition["readable"] else "no_read"
            for transition in graph["transitions"][state]
        )
        state_menus[state] = event_types

    component_menus = {}
    for component, members in enumerate(quotient["components"]):
        stage7 = tuple(
            state for state in members
            if graph["representatives"][state][1] == 7
        )
        if stage7:
            component_menus[component] = frozenset().union(
                *(state_menus[state] for state in stage7)
            )

    state_histogram = Counter(state_menus.values())
    component_histogram = Counter(component_menus.values())
    return {
        "stage7_marked_states": len(state_menus),
        "stage7_access_components": len(component_menus),
        "state_support_menu_count": len(state_histogram),
        "component_support_menu_count": len(component_histogram),
        "states_with_both_read_and_no_read": state_histogram[
            frozenset(("read_H", "no_read"))
        ],
        "components_with_both_read_and_no_read": component_histogram[
            frozenset(("read_H", "no_read"))
        ],
        "nine_H_outcomes_expand_read_symbol_but_not_menu_classes": True,
        "one_step_certified_support_quotient_is_trivial": (
            len(component_histogram) == 1
        ),
    }


def read_probability(graph, state, baseline):
    mask, vertex_count, _completion = graph["representatives"][state]
    probabilities = harmonic.probabilities(mask, vertex_count, baseline)
    return sum(
        probabilities[transition["support"]]
        for transition in graph["transitions"][state]
        if transition["readable"]
    )


def propagate_public_beliefs(graph, baseline):
    roots = tuple(signature for _completion, signature in graph["root_raw"])
    if len(roots) != 1:
        raise AssertionError("this marked quotient should have one canonical root")
    beliefs = {(): {roots[0]: Fraction(1)}}
    normalization_by_stage = []

    for stage in range(4, 7):
        next_beliefs = defaultdict(lambda: defaultdict(Fraction))
        for trace, masses in beliefs.items():
            for state, mass in masses.items():
                mask, vertex_count, _completion = graph["representatives"][state]
                probabilities = harmonic.probabilities(
                    mask, vertex_count, baseline
                )
                for transition in graph["transitions"][state]:
                    output = "R" if transition["readable"] else "N"
                    next_beliefs[trace + (output,)][transition["child"]] += (
                        mass * probabilities[transition["support"]]
                    )
        beliefs = {
            trace: dict(masses) for trace, masses in next_beliefs.items()
        }
        normalization_by_stage.append({
            "target_stage": stage + 1,
            "total_mass": fraction_text(sum(
                sum(masses.values()) for masses in beliefs.values()
            )),
            "public_trace_count": len(beliefs),
        })

    rows = []
    predicted_to_traces = defaultdict(list)
    prediction_defined = next_probability_defined(baseline)
    for trace, masses in sorted(beliefs.items()):
        trace_mass = sum(masses.values())
        predicted_read = None
        if prediction_defined:
            predicted_read = sum(
                mass * read_probability(graph, state, baseline)
                for state, mass in masses.items()
            ) / trace_mass
            predicted_to_traces[predicted_read].append("".join(trace))
        rows.append({
            "trace": "".join(trace),
            "trace_probability": fraction_text(trace_mass),
            "hidden_marked_state_support": len(masses),
            "predicted_next_read_probability": (
                fraction_text(predicted_read)
                if predicted_read is not None else None
            ),
        })

    return {
        "baseline": baseline_label(baseline),
        "normalization_by_stage": normalization_by_stage,
        "stage7_public_trace_count": len(beliefs),
        "stage7_next_probability_defined": prediction_defined,
        "missing_coupling_if_undefined": (
            None if prediction_defined else "t7"
        ),
        "stage7_predictive_probability_class_count": (
            len(predicted_to_traces) if prediction_defined else None
        ),
        "maximum_traces_per_predictive_class": (
            max(map(len, predicted_to_traces.values()))
            if prediction_defined else None
        ),
        "predictive_partition": (
            sorted(
                (sorted(traces) for traces in predicted_to_traces.values()),
                key=lambda traces: (len(traces), traces),
            ) if prediction_defined else None
        ),
        "trace_rows": rows,
    }


def component_probability_audit(graph, quotient, baseline):
    if not next_probability_defined(baseline):
        return {
            "baseline": baseline_label(baseline),
            "stage7_next_probability_defined": False,
            "missing_coupling": "t7",
            "access_core_is_scalar_probability_lump": None,
        }
    ambiguous = 0
    maximum_values = 0
    histogram = Counter()
    for members in quotient["components"]:
        values = {
            read_probability(graph, state, baseline)
            for state in members
            if graph["representatives"][state][1] == 7
        }
        if not values:
            continue
        histogram[len(values)] += 1
        ambiguous += len(values) > 1
        maximum_values = max(maximum_values, len(values))
    return {
        "baseline": baseline_label(baseline),
        "stage7_next_probability_defined": True,
        "components_with_multiple_next_read_probabilities": ambiguous,
        "maximum_probabilities_within_one_component": maximum_values,
        "probability_count_per_component_histogram": {
            str(size): count for size, count in sorted(histogram.items())
        },
        "access_core_is_scalar_probability_lump": ambiguous == 0,
    }


def main():
    parent, old_edges, old_cycle = operational.source_data()
    extended = operational.load_extended(parent, old_edges, old_cycle)
    graph = extended["graph"]
    quotient = extended["quotient"]

    read_algebra = json.loads((
        HERE / "internal_observer_read_algebra_broadcast_gate.json"
    ).read_text(encoding="utf-8"))
    effect_support = read_algebra["outcome_effect_support"]
    if not effect_support[
        "every_outcome_has_positive_support_for_every_nonzero_input"
    ]:
        raise AssertionError("the nine certified H outcomes are not all supported")

    support = stage7_support_audit(graph, quotient)
    baselines = tuple(harmonic.baseline_specs())
    predictive = tuple(
        propagate_public_beliefs(graph, baseline) for baseline in baselines
    )
    component_audits = tuple(
        component_probability_audit(graph, quotient, baseline)
        for baseline in baselines
    )
    defined_predictive = tuple(
        row for row in predictive
        if row["stage7_next_probability_defined"]
    )
    defined_component_audits = tuple(
        row for row in component_audits
        if row["stage7_next_probability_defined"]
    )
    partitions = {
        repr(row["predictive_partition"]) for row in defined_predictive
    }
    probability_vectors = {
        tuple(
            trace["predicted_next_read_probability"]
            for trace in row["trace_rows"]
        )
        for row in defined_predictive
    }

    decision = {
        "strictly_certified_one_step_support_quotient_is_one_class": support[
            "one_step_certified_support_quotient_is_trivial"
        ],
        "all_six_scalar_history_controls_normalize_through_stage7": all(
            all(item["total_mass"] == "1"
                for item in row["normalization_by_stage"])
            for row in predictive
        ),
        "all_six_scalar_controls_define_stage7_next_probabilities": all(
            row["stage7_next_probability_defined"] for row in predictive
        ),
        "defined_stage7_next_probability_controls": len(
            defined_predictive
        ),
        "baseline_independent_predictive_partition_established": (
            len(defined_predictive) > 1 and len(partitions) == 1
        ),
        "baseline_independent_probability_values_established": (
            len(defined_predictive) > 1 and len(probability_vectors) == 1
        ),
        "exact_access_core_is_scalar_probability_state_for_defined_controls": all(
            row["access_core_is_scalar_probability_lump"]
            for row in defined_component_audits
        ),
        "decorated_probability_quotient_determined": False,
        "reason_decorated_probability_quotient_not_determined": (
            "nonuniform baselines lack t7, and the live qutrit state, local "
            "sharpness and remaining relative-response coefficients are not "
            "jointly selected"
        ),
        "all_depth_certified_observer_quotient_established": False,
    }

    output = {
        "experiment": "strictly certified internal-observer quotient",
        "certified_output_algebra": (
            "block grade; read/no-read; orthogonal H in Z3 x Z3 on reads"
        ),
        "one_step_support_audit": support,
        "scalar_baseline_predictive_controls": predictive,
        "access_core_scalar_probability_audits": component_audits,
        "decision": decision,
        "interpretation": (
            "Support alone contains no stage-7 access information: every "
            "state offers both output kinds and all nine read flags. Exact "
            "scalar controls can define finite-horizon predictive beliefs over "
            "hidden marked states, but they do not determine the decorated "
            "observer process because the baseline and quantum response data "
            "remain physical choices."
        ),
        "scope_note": (
            "The predictive controls use only epsilon=0 scalar weights. The "
            "five nonuniform controls specify t0 through t6 but not the t7 "
            "needed at the stage-7 cut, so no extrapolation is inserted. The "
            "uniform row is a control, not a substitution for the unfixed "
            "operator-valued decorated dynamics."
        ),
        "premortem": {
            "analytical_test_first": "exact certified-output support menu",
            "observable_well_defined": "grade, read presence and H only",
            "smuggled_assumption": "scalar baselines isolated as controls",
            "algorithm_artifact": "exact rational canonical-graph propagation",
            "effect_size": "exact support and predictive-class counts",
            "simplest_alternative": "six pre-existing baseline controls",
            "falsifier": "nonuniversal menu or robust stochastic lump",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")

    predictive_counts = tuple(
        row["stage7_predictive_probability_class_count"]
        for row in predictive
    )
    ambiguous_components = tuple(
        row.get("components_with_multiple_next_read_probabilities")
        for row in component_audits
    )
    lines = [
        "# Strictly certified observer quotient gate",
        "",
        "## Support result",
        "",
        f"All `{support['stage7_marked_states']}` stage-7 marked states and "
        f"all `{support['stage7_access_components']}` access cores admit both "
        "a read and a no-read birth. Every read admits all nine orthogonal "
        "`H` outcomes. The one-step support quotient therefore has exactly "
        "**one class**.",
        "",
        "## Scalar probability controls",
        "",
        f"The stage-7 predictive-class counts are `{predictive_counts}` for "
        "the eight length-three public read/no-read histories. `None` marks "
        "the five nonuniform controls: they stop at `t6`, while the genuine "
        "next layer requires `t7`. Components with more than one next-read "
        f"probability are `{ambiguous_components}`.",
        "",
        "```json",
        json.dumps(decision, indent=2),
        "```",
        "",
        "The support collapse is physical for the certified algebra. The "
        "uniform scalar probability row is a control only. A decorated "
        "probability quotient is not yet defined because the theory has not "
        "even supplied the next CSG coupling `t7`, much less selected the live "
        "qutrit state, sharpness, and remaining response coefficients.",
        "",
        "Accordingly, fitting a probabilistic observer state now would insert "
        "the missing dynamics by hand. The correct next task is a selection "
        "principle for that small remaining dynamical family, not another "
        "larger observer label.",
        "",
    ]
    RESULT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(decision, indent=2))
    print("predictive classes", predictive_counts)
    print("ambiguous access components", ambiguous_components)


if __name__ == "__main__":
    main()
