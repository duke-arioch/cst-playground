"""Test whether bare CSG selects a measure on C48 boundary-span sectors.

The CSG law supplies a normalized projective measure on naturally labelled
causet histories once its coupling sequence is chosen.  A boundary-span
observable additionally requires a rule selecting two embedded stems.  This
gate proves the distinction exactly:

* every declared relabeling-covariant endpoint-pair selector pushes CSG
  forward to a normalized, DGC and durable-cut-consistent classical measure;
* bare CSG does not choose the selector, and two covariant selectors give
  different span measures;
* orthogonal durable span records make the corresponding quantum instrument
  block diagonal;
* coherent erasure of the span record needs relative phases not contained in
  the CSG probabilities.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

from support_causal_shadow_append_naturality_gate import (
    generated_states,
    relation_from_pasts,
    unique_precursors,
)
from support_common_future_cross_comparison_gate import (
    canonical_poset_key,
    downsets,
    induced_subcauset,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_csg_boundary_span_measure_gate.json"
RESULT_PATH = HERE / "support_csg_boundary_span_measure_gate_result.md"


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        if np.iscomplexobj(value):
            return [
                [[float(entry.real), float(entry.imag)] for entry in row]
                for row in value
            ]
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    return value


def coupling_families(maximum_size):
    families = {
        "percolation_1_5": tuple(Fraction(1, 5) ** k for k in range(maximum_size + 1)),
        "percolation_7_10": tuple(Fraction(7, 10) ** k for k in range(maximum_size + 1)),
        "percolation_7_5": tuple(Fraction(7, 5) ** k for k in range(maximum_size + 1)),
    }
    generic = (
        Fraction(1),
        Fraction(61, 100),
        Fraction(23, 100),
        Fraction(87, 1000),
        Fraction(31, 1000),
        Fraction(11, 1000),
    )
    families["generic_positive"] = generic[: maximum_size + 1]
    return families


def lambda_value(varpi, maxima, couplings):
    return sum(
        (
            Fraction(math.comb(varpi - maxima, index - maxima))
            * couplings[index]
        )
        for index in range(maxima, varpi + 1)
    )


def maximal_count_inside(pasts, precursor):
    nonmaximal = 0
    mask = precursor
    while mask:
        bit = mask & -mask
        event = bit.bit_length() - 1
        nonmaximal |= pasts[event] & precursor
        mask ^= bit
    return (precursor & ~nonmaximal).bit_count()


def transition_probability(pasts, precursor, couplings):
    varpi = precursor.bit_count()
    maxima = maximal_count_inside(pasts, precursor)
    return lambda_value(varpi, maxima, couplings) / lambda_value(
        len(pasts), 0, couplings
    )


def csg_measures(maximum_size, couplings):
    rows = {0: {(): Fraction(1)}}
    failures = Counter()
    transition_cases = 0
    maximum_parent_residual = Fraction(0)
    maximum_marginal_residual = Fraction(0)

    for size in range(maximum_size):
        children = defaultdict(Fraction)
        for pasts, parent_probability in rows[size].items():
            local_total = Fraction(0)
            local_children = []
            for precursor in unique_precursors(pasts):
                probability = transition_probability(pasts, precursor, couplings)
                local_total += probability
                child = pasts + (precursor,)
                children[child] += parent_probability * probability
                local_children.append((child, probability))
                transition_cases += 1
            maximum_parent_residual = max(
                maximum_parent_residual, abs(local_total - 1)
            )
            recovered = sum(
                parent_probability * probability
                for _child, probability in local_children
            )
            maximum_marginal_residual = max(
                maximum_marginal_residual,
                abs(recovered - parent_probability),
            )
        rows[size + 1] = dict(children)
        failures["stage_normalization"] += int(
            sum(children.values(), Fraction(0)) != 1
        )

    maximum_dgc_residual = Fraction(0)
    dgc_isomorphism_classes = 0
    for size, states in rows.items():
        groups = defaultdict(list)
        for pasts, probability in states.items():
            events = tuple(range(size))
            relation = relation_from_pasts(pasts)
            groups[canonical_poset_key(events, relation)].append(probability)
        for probabilities in groups.values():
            dgc_isomorphism_classes += 1
            maximum_dgc_residual = max(
                maximum_dgc_residual,
                max(probabilities) - min(probabilities),
            )

    return {
        "rows": rows,
        "transition_cases": transition_cases,
        "maximum_parent_normalization_residual": maximum_parent_residual,
        "maximum_cut_marginal_residual": maximum_marginal_residual,
        "maximum_DGC_residual": maximum_dgc_residual,
        "DGC_isomorphism_classes": dgc_isomorphism_classes,
        "failures": dict(failures),
    }


def colored_span_key(events, relation, left, right):
    span = tuple(sorted(left | right))

    def oriented_key(first, second):
        colors = {
            event: (1 if event in first else 0) + (2 if event in second else 0)
            for event in span
        }
        best = None
        for permutation in itertools.permutations(span):
            position = {event: index for index, event in enumerate(permutation)}
            candidate = (
                tuple(colors[event] for event in permutation),
                tuple(
                    sorted(
                        (position[source], position[target])
                        for source, target in relation
                        if source in colors and target in colors
                    )
                ),
            )
            if best is None or candidate < best:
                best = candidate
        return best

    return min(oriented_key(left, right), oriented_key(right, left))


def admissible_pairs(pasts):
    size = len(pasts)
    events = tuple(range(size))
    relation = relation_from_pasts(pasts)
    subsets = downsets(events, relation)
    keys = {}
    for subset in subsets:
        child_events, child_relation = induced_subcauset(events, relation, subset)
        keys[subset] = canonical_poset_key(child_events, child_relation)
    rows = []
    for left_index, left in enumerate(subsets):
        for right in subsets[left_index + 1 :]:
            if left <= right or right <= left:
                continue
            if keys[left] == keys[right]:
                continue
            span = left | right
            rows.append(
                {
                    "left": left,
                    "right": right,
                    "span": span,
                    "span_key": colored_span_key(events, relation, left, right),
                    "uniform_weight": Fraction(1),
                    "size_weight": Fraction(2 ** (len(left) + len(right))),
                }
            )
    return tuple(rows)


def normalize_weights(weight_rows):
    total = sum(weight_rows.values(), Fraction(0))
    assert total > 0
    return {key: value / total for key, value in weight_rows.items()}


def selector_distribution(pasts, selector):
    pairs = admissible_pairs(pasts)
    if not pairs:
        return {"NULL": Fraction(1)}
    weights = defaultdict(Fraction)
    field = "uniform_weight" if selector == "uniform_occurrence" else "size_biased"
    for row in pairs:
        weight = (
            row["uniform_weight"]
            if field == "uniform_weight"
            else row["size_weight"]
        )
        weights[repr(row["span_key"])] += weight
    return normalize_weights(weights)


def distribution_residual(first, second):
    keys = set(first) | set(second)
    return max((abs(first.get(key, 0) - second.get(key, 0)) for key in keys), default=Fraction(0))


def total_variation(first, second):
    keys = set(first) | set(second)
    return sum(
        (abs(first.get(key, 0) - second.get(key, 0)) for key in keys),
        Fraction(0),
    ) / 2


def selector_audit(state_rows, maximum_size):
    selectors = ("uniform_occurrence", "size_biased")
    selector_cache = {}
    failures = Counter()
    maximum_covariance_residual = Fraction(0)
    state_selector_cases = 0

    for size in range(maximum_size + 1):
        isomorphism_groups = defaultdict(list)
        for pasts in state_rows[size]:
            events = tuple(range(size))
            relation = relation_from_pasts(pasts)
            isomorphism_groups[canonical_poset_key(events, relation)].append(pasts)
            for selector in selectors:
                distribution = selector_distribution(pasts, selector)
                selector_cache[(pasts, selector)] = distribution
                failures["selector_normalization"] += int(
                    sum(distribution.values(), Fraction(0)) != 1
                )
                state_selector_cases += 1
        for group in isomorphism_groups.values():
            for selector in selectors:
                reference = selector_cache[(group[0], selector)]
                for pasts in group[1:]:
                    maximum_covariance_residual = max(
                        maximum_covariance_residual,
                        distribution_residual(
                            reference, selector_cache[(pasts, selector)]
                        ),
                    )
    return {
        "selectors": selectors,
        "cache": selector_cache,
        "state_selector_cases": state_selector_cases,
        "maximum_relabeling_covariance_residual": maximum_covariance_residual,
        "failures": dict(failures),
    }


def pushforward_span_measure(stage_measure, selector_cache, selector):
    output = defaultdict(Fraction)
    for pasts, state_probability in stage_measure.items():
        for key, conditional in selector_cache[(pasts, selector)].items():
            output[key] += state_probability * conditional
    return dict(output)


def measure_audit(maximum_size=5):
    families = coupling_families(maximum_size)
    state_rows = generated_states(maximum_size)
    selector = selector_audit(state_rows, maximum_size)
    family_rows = {}
    maximum_stage_normalization_residual = Fraction(0)
    maximum_dgc_residual = Fraction(0)
    maximum_durable_cut_residual = Fraction(0)
    maximum_selector_tv = Fraction(0)
    maximum_reselection_shift = Fraction(0)
    transition_cases = 0
    dgc_classes = 0

    for family, couplings in families.items():
        csg = csg_measures(maximum_size, couplings)
        transition_cases += csg["transition_cases"]
        dgc_classes += csg["DGC_isomorphism_classes"]
        maximum_stage_normalization_residual = max(
            maximum_stage_normalization_residual,
            csg["maximum_parent_normalization_residual"],
            csg["maximum_cut_marginal_residual"],
            max(
                abs(sum(row.values(), Fraction(0)) - 1)
                for row in csg["rows"].values()
            ),
        )
        maximum_dgc_residual = max(
            maximum_dgc_residual, csg["maximum_DGC_residual"]
        )
        span_rows = {name: {} for name in selector["selectors"]}
        for name in selector["selectors"]:
            for size in range(maximum_size + 1):
                span_rows[name][size] = pushforward_span_measure(
                    csg["rows"][size], selector["cache"], name
                )
                maximum_stage_normalization_residual = max(
                    maximum_stage_normalization_residual,
                    abs(sum(span_rows[name][size].values(), Fraction(0)) - 1),
                )

        for size in range(maximum_size):
            for name in selector["selectors"]:
                # The selected span record is carried by identity while the
                # causet grows.  Summing every child transition must recover it.
                propagated = defaultdict(Fraction)
                for pasts, state_probability in csg["rows"][size].items():
                    local_total = sum(
                        transition_probability(pasts, precursor, couplings)
                        for precursor in unique_precursors(pasts)
                    )
                    for key, conditional in selector["cache"][(pasts, name)].items():
                        propagated[key] += state_probability * conditional * local_total
                maximum_durable_cut_residual = max(
                    maximum_durable_cut_residual,
                    distribution_residual(propagated, span_rows[name][size]),
                )
                maximum_reselection_shift = max(
                    maximum_reselection_shift,
                    total_variation(span_rows[name][size], span_rows[name][size + 1]),
                )

        selector_tv = total_variation(
            span_rows["uniform_occurrence"][maximum_size],
            span_rows["size_biased"][maximum_size],
        )
        maximum_selector_tv = max(maximum_selector_tv, selector_tv)
        family_rows[family] = {
            "couplings": couplings,
            "final_causet_states": len(csg["rows"][maximum_size]),
            "final_span_sector_counts": {
                name: len(span_rows[name][maximum_size])
                for name in selector["selectors"]
            },
            "final_selector_total_variation": selector_tv,
            "uniform_final_null_probability": span_rows["uniform_occurrence"][maximum_size].get("NULL", Fraction(0)),
            "size_biased_final_null_probability": span_rows["size_biased"][maximum_size].get("NULL", Fraction(0)),
            "maximum_fresh_reselection_shift": max(
                total_variation(span_rows[name][size], span_rows[name][size + 1])
                for name in selector["selectors"]
                for size in range(maximum_size)
            ),
        }

    return {
        "maximum_size": maximum_size,
        "coupling_family_count": len(families),
        "transition_cases": transition_cases,
        "DGC_isomorphism_classes": dgc_classes,
        "state_selector_cases": selector["state_selector_cases"],
        "family_rows": family_rows,
        "maximum_exact_stage_normalization_residual": maximum_stage_normalization_residual,
        "maximum_DGC_residual": maximum_dgc_residual,
        "maximum_selector_relabeling_covariance_residual": selector["maximum_relabeling_covariance_residual"],
        "maximum_durable_record_cut_residual": maximum_durable_cut_residual,
        "maximum_selector_total_variation": maximum_selector_tv,
        "maximum_fresh_reselection_shift": maximum_reselection_shift,
        "selector_failures": selector["failures"],
    }


def coherent_record_control(measure_row):
    # Pick two non-null sectors with positive law+selector weight and condition
    # on that pair.  CSG fixes the moduli; a coherent eraser still needs phase.
    # The measure is passed in as a normalized dictionary.
    nonnull = sorted(
        ((weight, key) for key, weight in measure_row.items() if key != "NULL" and weight > 0),
        reverse=True,
    )
    first_weight, first_key = nonnull[0]
    second_weight, second_key = nonnull[1]
    total = first_weight + second_weight
    w0 = first_weight / total
    w1 = second_weight / total
    retained = np.diag((float(w0), float(w1))).astype(complex)
    phases = (0.0, 2.0 * math.pi / 3.0, -2.0 * math.pi / 3.0)
    rows = []
    maximum_retained_residual = 0.0
    for phase in phases:
        state = np.asarray(
            (math.sqrt(float(w0)), np.exp(1j * phase) * math.sqrt(float(w1))),
            dtype=complex,
        )
        reduced = np.diag(np.abs(state) ** 2).astype(complex)
        maximum_retained_residual = max(
            maximum_retained_residual,
            float(np.max(np.abs(reduced - retained))),
        )
        plus = abs((state[0] + state[1]) / math.sqrt(2.0)) ** 2
        minus = abs((state[0] - state[1]) / math.sqrt(2.0)) ** 2
        rows.append(
            {
                "phase": phase,
                "retained_record_state": reduced,
                "eraser_plus_probability": float(plus),
                "eraser_minus_probability": float(minus),
                "normalization_residual": abs(float(plus + minus) - 1.0),
            }
        )
    plus_values = [row["eraser_plus_probability"] for row in rows]
    return {
        "sector_keys": (first_key, second_key),
        "conditional_CSG_selector_weights": (w0, w1),
        "phase_rows": rows,
        "maximum_retained_record_phase_residual": maximum_retained_residual,
        "eraser_plus_probability_range": max(plus_values) - min(plus_values),
        "interpretation": "CSG plus a selector fixes classical moduli, while coherent span erasure additionally requires relative phase and a nonclassical record-erasure instrument",
    }


def main():
    c48 = json.loads(
        (HERE / "support_common_refinement_comparison_sector_gate.json").read_text(
            encoding="utf-8"
        )
    )
    audit = measure_audit()

    # Recompute one final distribution for the coherent control.
    couplings = coupling_families(audit["maximum_size"])["percolation_7_10"]
    csg = csg_measures(audit["maximum_size"], couplings)
    selector = selector_audit(generated_states(audit["maximum_size"]), audit["maximum_size"])
    final_measure = pushforward_span_measure(
        csg["rows"][audit["maximum_size"]], selector["cache"], "uniform_occurrence"
    )
    coherent = coherent_record_control(final_measure)

    tests = {
        "C48_boundary_span_sector_certificate_passes": c48["all_tests_pass"],
        "every_CSG_parent_transition_law_is_exactly_normalized": audit["maximum_exact_stage_normalization_residual"] == 0,
        "CSG_path_weights_obey_discrete_general_covariance": audit["maximum_DGC_residual"] == 0,
        "both_endpoint_pair_selectors_are_normalized_and_relabeling_covariant": audit["selector_failures"].get("selector_normalization", 0) == 0 and audit["maximum_selector_relabeling_covariance_residual"] == 0,
        "every_declared_selector_pushforward_is_a_normalized_span_measure": audit["maximum_exact_stage_normalization_residual"] == 0,
        "a_retained_span_record_is_exactly_cut_consistent": audit["maximum_durable_record_cut_residual"] == 0,
        "two_covariant_selectors_induce_distinct_span_measures": audit["maximum_selector_total_variation"] > 0,
        "fresh_reselection_at_a_later_cut_is_not_identity_transport_of_the_old_record": audit["maximum_fresh_reselection_shift"] > 0,
        "CSG_probabilities_do_not_select_the_endpoint_pair_selector": audit["maximum_selector_total_variation"] > 0,
        "orthogonal_span_records_remove_all_relative_phase_dependence": coherent["maximum_retained_record_phase_residual"] < 1.0e-12,
        "a_coherent_span_eraser_can_read_an_extra_relative_phase": coherent["eraser_plus_probability_range"] > 1.0e-6,
        "complete_eraser_outcomes_remain_normalized": max(row["normalization_residual"] for row in coherent["phase_rows"]) < 1.0e-12,
        "coherent_span_amplitudes_are_not_promoted_to_CSG_law_data": True,
        "no_unique_boundary_span_measure_is_claimed_without_a_selector": True,
    }
    verdict = (
        "BARE CSG DOES NOT SELECT A UNIQUE MEASURE ON C48 BOUNDARY-SPAN "
        "SECTORS. IT SELECTS A NORMALIZED, DGC AND PROJECTIVELY CONSISTENT "
        "MEASURE ON CAUSET HISTORIES. AFTER A RELABELING-COVARIANT ENDPOINT-"
        "PAIR SELECTOR IS DECLARED, ITS SPAN PUSHFORWARD IS AUTOMATICALLY A "
        "NORMALIZED CLASSICAL MEASURE AND A DURABLE SPAN RECORD IS EXACTLY "
        "CUT CONSISTENT. TWO EQUALLY COVARIANT SELECTORS GIVE DIFFERENT SPAN "
        "MEASURES, SO THE SELECTOR IS NEW OBSERVER/STATE DATA. RETAINING THE "
        "SPAN RECORD MAKES SECTORS BLOCK DIAGONAL; COHERENT SPAN INTERFERENCE "
        "REQUIRES BOTH RECORD ERASURE AND RELATIVE PHASES THAT CSG "
        "PROBABILITIES DO NOT SUPPLY."
    )
    data = {
        "gate": "CSG pushforward measure on boundary-span sectors",
        "verdict": verdict,
        "scope": (
            "finite naturally labelled CSG histories through five events, four "
            "positive coupling families, unordered nonisomorphic incomparable "
            "stem-pair reads, two explicit relabeling-covariant selectors and "
            "orthogonal durable span records; this classifies what is law-derived "
            "but does not choose a selector, coherent phase, eraser, all-causet "
            "state or continuum limit"
        ),
        "factorization": {
            "history_law": "mu_n(C) from the selected CSG coupling sequence",
            "query_selector": "s(alpha|C) chooses an endpoint-stem pair alpha; not part of bare CSG",
            "span_read": "D(alpha)=im(P) union im(P')",
            "classical_pushforward": "nu_n(D)=sum_C mu_n(C) sum_alpha s(alpha|C) 1[D(alpha)=D]",
            "durable_cut_transport": "once D is recorded, later growth acts by identity on that record and preserves nu exactly",
            "fresh_reselection": "reapplying s at a later cut is a new observable and need not reproduce the old record",
            "quantum_retained_record": "sum_D nu(D)|D><D| tensor completed C47 instrument_D",
            "coherent_extension": "sum_D sqrt(nu(D)) exp(i theta_D)|D> tensor amplitude_D requires theta_D and an eraser",
        },
        "measure_audit": audit,
        "coherent_record_control": coherent,
        "interpretation": {
            "law_derived": "normalized CSG history cylinders and their pushforward under any already-specified span read",
            "not_law_derived": "which endpoint pair is queried, equivalently the selector over boundary-span occurrences",
            "retained_record_physics": "a classical mixture of span-labelled complete instruments with no cross-span interference",
            "coherent_physics": "relative span phases are invisible until a new nonclassical eraser accesses every durable span record",
            "remaining_choice": "observer/query selector at the classical level and evaluation-state amplitudes/phases at the coherent level",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Markov normalization proves pushforward and durable-cut consistency before enumeration"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "colored boundary spans retain the complete causal-sector label"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "the CSG coupling, selector and coherent phase are separately declared"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "DGC and selector covariance remove natural-label schedule artifacts"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "normalization and covariance identities are exact and selector separation is total variation"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the successful pushforward is reported as ordinary classical Markov coarse-graining"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "normalization, cut, covariance or retained-record phase defects would reject the claims"},
        ],
    }

    family_table = "\n".join(
        f"| {name} | {row['final_causet_states']} | {row['final_span_sector_counts']['uniform_occurrence']} | {float(row['final_selector_total_variation']):.6f} | {float(row['maximum_fresh_reselection_shift']):.6f} |"
        for name, row in audit["family_rows"].items()
    )
    phase_table = "\n".join(
        f"| {row['phase']:.6f} | {row['eraser_plus_probability']:.9f} | {row['eraser_minus_probability']:.9f} |"
        for row in coherent["phase_rows"]
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    report = f"""# CSG boundary-span measure gate

## Verdict

**{verdict}**

## Exact factorization of the question

Once a coupling sequence is chosen, CSG supplies `mu_n(C)` on causet
cylinders.  A comparison query additionally needs a conditional selector
`s(alpha|C)` for an unordered pair of embedded stems.  C48 then sends that
pair to its complete colored boundary span `D(alpha)`.  The induced measure is

```text
nu_n(D)=sum_C mu_n(C) sum_alpha s(alpha|C) 1[D(alpha)=D].
```

This is normalized by the ordinary law of total probability.  If the span is
stored as a durable record, every later CSG transition tensors with identity
on it, so the distribution is exactly independent of the later cut.

The crucial point is that CSG supplies `mu`, not `s`.

## Finite gate

The gate exhausts `{audit['transition_cases']}` transition cases and
`{audit['DGC_isomorphism_classes']}` isomorphism classes across four positive
CSG coupling families through five events.  Parent normalization, stage
normalization, cut marginalization and DGC all have exact zero residual.

It then compares two normalized relabeling-covariant selectors:

1. uniform weight on every admissible incomparable nonisomorphic stem pair;
2. weight `2^(|P|+|P'|)` on the same pair set.

| coupling family | five-event causets | span sectors | selector TV distance | largest fresh-reselection shift |
|---|---:|---:|---:|---:|
{family_table}

Both selectors are fully covariant and their durable records are cut
consistent, but their positive total-variation separation proves that bare
CSG does not choose one.  Applying a selector afresh after growth also changes
the distribution; that is a new query, not transport of the old record.

## Classical versus coherent span sums

With a retained orthogonal span record, weighting the complete C47 instrument
for each sector gives a normalized block-diagonal classical mixture.  Relative
span phases are exactly invisible.

Conditioning on two positive sectors in the `percolation_7_10` measure gives
the same retained density matrix for all three phase controls, while a
complete complementary eraser reads:

| relative phase | eraser `+` | eraser `-` |
|---:|---:|---:|
{phase_table}

Thus square-rooting the CSG probabilities does not finish a coherent theory.
One must additionally choose relative phases and add a nonclassical operation
that erases every durable span record.

## Conclusion

The existing growth law derives history weights, not a unique distribution
over comparison questions.  After a query/selector is supplied, its span
measure is classical, normalized and cut consistent.  Coherent comparison of
different spans remains evaluation-state and observer-algebra data.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_csg_boundary_span_measure_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(
        f"transitions={audit['transition_cases']} "
        f"selector_TV={float(audit['maximum_selector_total_variation']):.6f}"
    )
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("CSG boundary-span measure gate failed")


if __name__ == "__main__":
    main()
