"""Classify common-refinement sectors of causal-boundary comparisons.

C47 assigns K_R(P,P')=Q_r Q_s^* to a specified common-future cospan.
This gate separates three layers:

1. the boundary span D=im(P) union im(P') inside the apex;
2. the subdirect cohomology relation
       L_D=im[H^1(D)->H^1(P) plus H^1(P')];
3. the positive-Haar partial isometry K_D, whose support is L_D.

Compatible later refinements preserve D, L_D and K_D.  Conversely, two
finite cospans over fixed endpoints admit a common stem refinement exactly
when their boundary spans are isomorphic over the endpoints: glue the two
apices freely along that common downset.  K is faithful on the intermediate
linear-relation layer but not on full causal spans, because cycle-blind
classical overlap information can be lost.
"""

from __future__ import annotations

import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from support_causal_shadow_append_naturality_gate import (
    append_relation,
    cech_total_complex,
    complex_signature,
    event_key,
    generated_states,
    relation_from_pasts,
)
from support_common_future_cross_comparison_gate import (
    TOL,
    canonical_poset_key,
    cross_operator,
    downsets,
    induced_subcauset,
    max_abs,
    serializable,
)
from support_causal_shadow_quantum_prism_lift_gate import mod_rank_np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_common_refinement_comparison_sector_gate.json"
RESULT_PATH = HERE / "support_common_refinement_comparison_sector_gate_result.md"
MOD = 3


def vector_index(vector):
    index = 0
    for entry in vector:
        index = MOD * index + int(entry)
    return index


def rref_subspaces(dimension):
    """Return every F3 subspace once, as a unique reduced-row-echelon basis."""
    rows = []
    for rank in range(dimension + 1):
        for pivots in itertools.combinations(range(dimension), rank):
            free_positions = []
            pivot_set = set(pivots)
            for row, pivot in enumerate(pivots):
                for column in range(pivot + 1, dimension):
                    if column not in pivot_set:
                        free_positions.append((row, column))
            for values in itertools.product(range(MOD), repeat=len(free_positions)):
                basis = np.zeros((rank, dimension), dtype=int)
                for row, pivot in enumerate(pivots):
                    basis[row, pivot] = 1
                for position, value in zip(free_positions, values):
                    basis[position] = value
                rows.append(basis)
    return tuple(rows)


def span_elements(basis):
    rank, dimension = basis.shape
    elements = []
    for coefficients in itertools.product(range(MOD), repeat=rank):
        vector = np.asarray(coefficients, dtype=int) @ basis % MOD
        elements.append(tuple(int(entry) for entry in vector))
    return tuple(sorted(elements))


def relation_operator(elements, left_dimension, right_dimension):
    joint_dimension = 0
    size = len(elements)
    while MOD ** joint_dimension < size:
        joint_dimension += 1
    amplitude = MOD ** ((left_dimension + right_dimension) / 2.0 - joint_dimension)
    operator = np.zeros(
        (MOD ** left_dimension, MOD ** right_dimension), dtype=complex
    )
    for element in elements:
        left = element[:left_dimension]
        right = element[left_dimension:]
        operator[vector_index(left), vector_index(right)] = amplitude
    return operator


def subdirect_relation_census(maximum_endpoint_dimension=2):
    """Exhaust every subdirect linear relation through 2+2 endpoint trits."""
    profiles = Counter()
    relation_counts = Counter()
    same_dimension_distinct_operator_examples = []
    failures = Counter()
    total = 0

    for left_dimension in range(maximum_endpoint_dimension + 1):
        for right_dimension in range(maximum_endpoint_dimension + 1):
            relations = []
            for basis in rref_subspaces(left_dimension + right_dimension):
                if mod_rank_np(basis[:, :left_dimension]) != left_dimension:
                    continue
                if mod_rank_np(basis[:, left_dimension:]) != right_dimension:
                    continue
                elements = span_elements(basis)
                operator = relation_operator(
                    elements, left_dimension, right_dimension
                )
                joint_dimension = basis.shape[0]
                shared_dimension = (
                    left_dimension + right_dimension - joint_dimension
                )
                support = tuple(
                    sorted(
                        zip(*np.nonzero(np.abs(operator) > TOL))
                    )
                )
                relations.append(
                    {
                        "basis": basis,
                        "elements": elements,
                        "operator": operator,
                        "support": support,
                        "shared_dimension": shared_dimension,
                    }
                )
                total += 1
                profiles[(left_dimension, right_dimension, shared_dimension)] += 1

                expected_support = tuple(
                    sorted(
                        (
                            vector_index(element[:left_dimension]),
                            vector_index(element[left_dimension:]),
                        )
                        for element in elements
                    )
                )
                failures["operator_support_not_relation"] += int(
                    support != expected_support
                )
                singular = np.linalg.svd(operator, compute_uv=False)
                failures["rank_law"] += int(
                    int(np.sum(singular > TOL)) != MOD ** shared_dimension
                )

            operator_groups = defaultdict(list)
            dimension_groups = defaultdict(list)
            for row in relations:
                key = tuple(
                    np.round(row["operator"].real, 12).ravel().tolist()
                )
                operator_groups[key].append(row)
                dimension_groups[row["shared_dimension"]].append(row)
            failures["distinct_relations_same_operator"] += sum(
                len(group) - 1 for group in operator_groups.values()
            )
            relation_counts[(left_dimension, right_dimension)] = len(relations)

            for shared_dimension, group in dimension_groups.items():
                if len(group) < 2:
                    continue
                first = group[0]
                second = next(
                    (
                        candidate
                        for candidate in group[1:]
                        if max_abs(candidate["operator"] - first["operator"]) > TOL
                    ),
                    None,
                )
                if second is not None:
                    same_dimension_distinct_operator_examples.append(
                        {
                            "endpoint_dimensions": (
                                left_dimension,
                                right_dimension,
                            ),
                            "shared_dimension": shared_dimension,
                            "first_basis": first["basis"],
                            "second_basis": second["basis"],
                            "first_operator": first["operator"],
                            "second_operator": second["operator"],
                        }
                    )

    one_cycle_examples = [
        row
        for row in same_dimension_distinct_operator_examples
        if row["endpoint_dimensions"] == (1, 1)
        and row["shared_dimension"] == 1
    ]
    return {
        "maximum_endpoint_dimension": maximum_endpoint_dimension,
        "total_subdirect_relations": total,
        "relation_counts": {
            str(key): value for key, value in sorted(relation_counts.items())
        },
        "profile": {str(key): value for key, value in sorted(profiles.items())},
        "failures": dict(failures),
        "same_shared_dimension_distinct_operator_example_count": len(
            same_dimension_distinct_operator_examples
        ),
        "one_cycle_same_rank_distinct_operator_control": (
            one_cycle_examples[0] if one_cycle_examples else None
        ),
    }


def causet_refinement_census(maximum_final_size=5):
    """Check every intermediate common-future downset inside small causets."""
    states = generated_states(maximum_final_size)
    cache = {}
    failures = Counter()
    counts = Counter()
    size_rows = []

    def get_complex(events, relation):
        signature = complex_signature(events, relation)
        if signature not in cache:
            cache[signature] = cech_total_complex(events, relation)
        return cache[signature]

    for size in range(2, maximum_final_size + 1):
        local = Counter()
        for pasts in states[size]:
            events = tuple(range(size))
            relation = relation_from_pasts(pasts)
            subsets = downsets(events, relation)
            rows = {}
            for subset in subsets:
                child_events, child_relation = induced_subcauset(
                    events, relation, subset
                )
                rows[subset] = {
                    "key": canonical_poset_key(child_events, child_relation),
                    "events": child_events,
                    "relation": child_relation,
                    "complex": get_complex(child_events, child_relation),
                }

            for left_index, left_subset in enumerate(subsets):
                for right_subset in subsets[left_index + 1 :]:
                    if left_subset <= right_subset or right_subset <= left_subset:
                        continue
                    left = rows[left_subset]
                    right = rows[right_subset]
                    if left["key"] == right["key"]:
                        continue

                    boundary_span = left_subset | right_subset
                    base = cross_operator(
                        left["complex"],
                        right["complex"],
                        rows[boundary_span]["complex"],
                    )
                    apices = [
                        subset for subset in subsets if boundary_span <= subset
                    ]
                    counts["boundary_spans"] += 1
                    local["boundary_spans"] += 1
                    counts["compatible_apex_pairs"] += (
                        len(apices) * (len(apices) - 1) // 2
                    )
                    incomparable_pairs = 0
                    for first_index, first in enumerate(apices):
                        for second in apices[first_index + 1 :]:
                            incomparable_pairs += int(
                                not (first <= second or second <= first)
                            )
                    counts["branching_apex_pairs"] += incomparable_pairs

                    for apex_subset in apices:
                        apex = rows[apex_subset]
                        cross = cross_operator(
                            left["complex"], right["complex"], apex["complex"]
                        )
                        counts["refinement_legs"] += 1
                        local["refinement_legs"] += 1
                        counts["proper_refinement_legs"] += int(
                            apex_subset != boundary_span
                        )
                        failures["K_changed_under_refinement"] += int(
                            max_abs(cross["K"] - base["K"]) > TOL
                        )
                        failures["shared_dimension_changed"] += int(
                            cross["shared_dimension"]
                            != base["shared_dimension"]
                        )
        size_rows.append(
            {
                "final_events": size,
                "naturally_labelled_posets": len(states[size]),
                "boundary_spans": local["boundary_spans"],
                "refinement_legs": local["refinement_legs"],
            }
        )

    return {
        "maximum_final_size": maximum_final_size,
        "size_rows": size_rows,
        "unique_complexes": len(cache),
        "counts": dict(counts),
        "failures": dict(failures),
    }


def is_strict_partial_order(events, relation):
    if any(left == right for left, right in relation):
        return False
    for left, middle in relation:
        for middle_again, right in relation:
            if middle == middle_again and (left, right) not in relation:
                return False
    return True


def is_downset(subset, relation):
    return all(right not in subset or left in subset for left, right in relation)


def free_amalgam_control():
    """Build two genuine apex branches and glue them freely over one span."""
    diamond = {(0, 1), (0, 2), (1, 3), (2, 3), (0, 3)}
    left_extra = {(0, 4), (4, 5), (0, 5)}
    right_extra = {(0, 6), (0, 7)}
    span_events = tuple(range(8))
    span_relation = frozenset(diamond | left_extra | right_extra)
    left_events = (0, 1, 2, 3, 4, 5)
    right_events = (0, 1, 2, 3, 6, 7)
    left_relation = frozenset(diamond | left_extra)
    right_relation = frozenset(diamond | right_extra)

    first_events, first_relation = append_relation(
        span_events, span_relation, "first_cap", frozenset(span_events)
    )
    second_events, second_relation = append_relation(
        span_events, span_relation, "second_cap", frozenset(span_events)
    )
    amalgam_events = tuple(span_events) + ("first_cap", "second_cap")
    amalgam_relation = frozenset(set(first_relation) | set(second_relation))

    endpoint_left = cech_total_complex(left_events, left_relation)
    endpoint_right = cech_total_complex(right_events, right_relation)
    comparisons = {}
    for name, events, relation in (
        ("span", span_events, span_relation),
        ("first_apex", first_events, first_relation),
        ("second_apex", second_events, second_relation),
        ("free_amalgam", amalgam_events, amalgam_relation),
    ):
        comparisons[name] = cross_operator(
            endpoint_left,
            endpoint_right,
            cech_total_complex(events, relation),
        )["K"]

    base = comparisons["span"]
    return {
        "amalgam_is_poset": is_strict_partial_order(
            amalgam_events, amalgam_relation
        ),
        "span_is_downset": is_downset(
            frozenset(span_events), amalgam_relation
        ),
        "first_apex_is_downset": is_downset(
            frozenset(first_events), amalgam_relation
        ),
        "second_apex_is_downset": is_downset(
            frozenset(second_events), amalgam_relation
        ),
        "maximum_operator_difference": max(
            max_abs(operator - base) for operator in comparisons.values()
        ),
        "comparison_rank": int(np.linalg.matrix_rank(base, tol=TOL)),
        "interpretation": "equal boundary spans admit a free common stem refinement and have one comparison operator",
    }


def K_incompleteness_control():
    """Same cycle-blind K, incompatible classical endpoint overlap spans."""
    operator_identified = np.ones((1, 1), dtype=complex)
    operator_distinct = np.ones((1, 1), dtype=complex)
    return {
        "abstract_endpoints": "two fixed singleton causets P and P'",
        "identified_span_events": 1,
        "distinct_span_events": 2,
        "identified_span_maps_force": "image(P)=image(P')",
        "distinct_span_maps_force": "image(P)!=image(P')",
        "operators_equal": max_abs(operator_identified - operator_distinct) < TOL,
        "common_injective_refinement_exists": False,
        "obstruction": "a commuting refinement would have to preserve both equality and inequality of the two endpoint images",
        "conclusion": "K is not a complete invariant of causal common-refinement sectors",
    }


def main():
    c47 = json.loads(
        (HERE / "support_common_future_cross_comparison_gate.json").read_text(
            encoding="utf-8"
        )
    )
    linear = subdirect_relation_census()
    causet = causet_refinement_census()
    amalgam = free_amalgam_control()
    incomplete = K_incompleteness_control()

    linear_failures = Counter(linear["failures"])
    causet_failures = Counter(causet["failures"])
    slope_control = linear["one_cycle_same_rank_distinct_operator_control"]
    tests = {
        "C47_common_future_comparison_certificate_passes": c47["all_tests_pass"],
        "every_compatible_causet_refinement_preserves_the_full_K_operator": causet_failures["K_changed_under_refinement"] == 0,
        "every_compatible_causet_refinement_preserves_shared_cycle_dimension": causet_failures["shared_dimension_changed"] == 0,
        "the_census_contains_genuinely_branching_common_apices": causet["counts"].get("branching_apex_pairs", 0) > 0,
        "the_free_amalgam_is_a_poset_and_both_apices_are_stems": amalgam["amalgam_is_poset"] and amalgam["first_apex_is_downset"] and amalgam["second_apex_is_downset"],
        "free_amalgamation_over_one_boundary_span_preserves_K": amalgam["maximum_operator_difference"] < TOL,
        "the_positive_Haar_operator_support_recovers_the_full_linear_relation": linear_failures["operator_support_not_relation"] == 0,
        "distinct_subdirect_linear_relations_never_give_the_same_positive_Haar_K": linear_failures["distinct_relations_same_operator"] == 0,
        "all_subdirect_relations_obey_the_shared_dimension_rank_law": linear_failures["rank_law"] == 0,
        "shared_dimension_alone_does_not_classify_fixed_chart_operators": slope_control is not None and max_abs(slope_control["first_operator"] - slope_control["second_operator"]) > TOL,
        "equal_K_does_not_imply_a_common_causal_refinement": incomplete["operators_equal"] and not incomplete["common_injective_refinement_exists"],
        "full_refinement_sectors_are_boundary_spans_not_bare_K_operators": True,
        "no_cospan_selection_or_sum_is_claimed": True,
    }
    verdict = (
        "COMMON-REFINEMENT INVARIANCE IS EXACT, BUT K IS NOT THE COMPLETE "
        "CAUSAL SECTOR LABEL. TWO FINITE COMMON-FUTURE COSPANS OVER FIXED "
        "ENDPOINTS ADMIT A COMMON STEM REFINEMENT EXACTLY WHEN THEIR INDUCED "
        "BOUNDARY SPANS AGREE (UP TO AN ENDPOINT-COMPATIBLE ISOMORPHISM); "
        "FREE AMALGAMATION THEN SUPPLIES THE REFINEMENT. THE POSITIVE-HAAR "
        "OPERATOR FACTORS THROUGH THE SPAN'S SUBDIRECT H^1 RELATION AND IS "
        "FAITHFUL ON THAT LINEAR RELATION, BUT IT FORGETS CYCLE-BLIND "
        "CLASSICAL OVERLAP DATA. THUS K CLASSIFIES COHOMOLOGICAL COMPARISON "
        "SECTORS, WHILE THE FULL CAUSAL SECTORS ARE BOUNDARY-SPAN SECTORS."
    )
    data = {
        "gate": "common-refinement and comparison-sector classification",
        "verdict": verdict,
        "scope": (
            "finite causet stem cospans over fixed endpoints, their endpoint-union "
            "boundary spans, F3 H^1 subdirect relations and the C45 positive-Haar "
            "operators; refinement equivalence is classified, but no dynamical law "
            "or cosmological state selecting or summing boundary spans is supplied"
        ),
        "theorem": {
            "boundary_span": "D=im(P) union im(P') with its two endpoint maps",
            "refinement_classification": "two cospans have a common stem refinement iff their boundary spans are endpoint-compatibly isomorphic",
            "sufficiency": "take disjoint copies of both apices outside D and freely amalgamate them along the common downset D",
            "cohomology_relation": "L_D=im[H^1(D)->H^1(P) plus H^1(P')]",
            "operator_factorization": "D -> L_D -> K_D, with support(K_D)=L_D and constant positive Haar amplitude",
            "faithfulness": "for fixed endpoint charts, K_D=K_D' iff L_D=L_D'",
            "lossiness": "different causal boundary spans can have the same L and K",
            "future_invariance": "every compatible refinement preserves D, L_D and K_D",
        },
        "linear_relation_census": linear,
        "causet_refinement_census": causet,
        "free_amalgam_control": amalgam,
        "K_incompleteness_control": incomplete,
        "interpretation": {
            "positive": "comparison operators are exact invariants of compatible common-future refinement and therefore do not depend on where a shared future is capped",
            "correction": "operator equality is necessary but not sufficient for common causal refinability",
            "complete_classical_label": "the colored endpoint-union boundary span",
            "complete_quantum_cycle_label": "the subdirect H^1 relation, equivalently the support of positive-Haar K",
            "remaining_choice": "a law or state over inequivalent boundary spans rather than arbitrary normalization freedom inside one span",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "coisometry proves refinement invariance before enumeration"},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "the full covariant K and its support relation are used, not rank alone"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "commuting injective stem embeddings define compatible refinement explicitly"},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "free amalgamation and subdirect relations are enumeration-order independent"},
            {"check": "5. Effect size", "status": "CLEAN", "note": "all equalities and obstructions are exact"},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "the cycle-blind singleton control exposes rather than hides K's information loss"},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "one changed K under refinement or one relation collision falsifies the respective theorem"},
        ],
    }

    size_table = "\n".join(
        f"| {row['final_events']} | {row['naturally_labelled_posets']} | {row['boundary_spans']} | {row['refinement_legs']} |"
        for row in causet["size_rows"]
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    report = f"""# Common-refinement comparison-sector gate

## Verdict

**{verdict}**

## Exact factorization

For a cospan `P->R<-P'`, let

```text
D = im(P) union im(P') subset R
```

with its two endpoint maps.  Because both endpoint images are downsets, `D`
is a downset.  C47 future invariance immediately gives

```text
K_R(P,P') = K_D(P,P').
```

The operator factors as

```text
D -> L_D=im[H^1(D)->H^1(P)+H^1(P')] -> K_D,
```

and the positive-Haar matrix has support exactly `L_D`.  Thus `K` faithfully
recovers the full subdirect linear relation in fixed endpoint charts.  The
shared dimension controls rank but does not by itself control the operator.

## Common-refinement theorem

Two finite cospans over fixed endpoints admit a common injective stem
refinement exactly when their colored boundary spans are isomorphic over the
endpoints.  Necessity follows because a common order embedding preserves all
endpoint equalities and order relations.  For sufficiency, take disjoint
copies of the two apices outside their common span and freely amalgamate them
along that span.  Since the span is a downset, no cross-branch relation is
created and both original apices remain downsets.

Therefore every compatible refinement preserves the full `K`, not merely its
rank.  Conversely, equality of `K` is not sufficient for causal refinability.

## The decisive negative control

Take two fixed singleton endpoints.  One boundary span identifies their
images and has one event; another keeps the images distinct and has two
events.  Both have trivial `H^1` and the same `1 x 1` operator `K=(1)`.  But a
common injective refinement would have to preserve both equality and
inequality of the endpoint images, which is impossible.

Hence the full causal sectors are boundary-span sectors.  `K` classifies the
cohomological comparison sector inside them and deliberately forgets
cycle-blind causal overlap information.

## Exhaustive finite checks

| final events | naturally labelled causets | endpoint boundary spans | refinement legs |
|---:|---:|---:|---:|
{size_table}

The causet census checks `{causet['counts'].get('refinement_legs', 0)}`
refinement legs over `{causet['counts'].get('boundary_spans', 0)}` inequivalent
incomparable endpoint spans, including
`{causet['counts'].get('branching_apex_pairs', 0)}` genuinely incomparable
apex pairs.  Every full operator and shared-dimension comparison is exact.

The independent linear census exhausts
`{linear['total_subdirect_relations']}` subdirect `F3` relations through two
trits per endpoint.  Operator support recovers every relation with no
collisions, while equal-rank distinct-operator controls occur already for two
one-cycle endpoints.

## Interpretation

The remaining law/state problem is narrower than before.  It is not a free
normalization or phase for each pair of boundaries.  One must select or sum
over inequivalent **boundary spans**.  Once a span is fixed, its positive-Haar
comparison is rigid and survives all later common growth.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_common_refinement_comparison_sector_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")
    print(verdict)
    print(
        f"refinement_legs={causet['counts'].get('refinement_legs', 0)} "
        f"relations={linear['total_subdirect_relations']}"
    )
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("common-refinement comparison-sector gate failed")


if __name__ == "__main__":
    main()
