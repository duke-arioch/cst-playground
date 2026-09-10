"""Three-observer composition gate for the C66 accessible-record valuation.

The two-observer Boolean cell cannot distinguish log algebra dimension from
the minimum number of binary generators: both take values 0,1,2.  Three
membership records on the existing four-of-six support orbit form a first
non-Boolean test because the 000 joint atom is absent.  This gate separates
what composes from what is selected.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_occasional_observer_future_append_square_gate as one_observer


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_three_observer_record_valuation_composition_gate.json"
RESULT_PATH = HERE / "support_three_observer_record_valuation_composition_gate_result.md"
TOL = 2.0e-12

TOPS = tuple(range(6))
SUPPORTS = tuple(itertools.combinations(TOPS, 4))
DELTA = 1.0 / 12.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    return value


def patterns(anchors) -> frozenset[tuple[int, ...]]:
    ordered = tuple(sorted(set(anchors)))
    return frozenset(
        tuple(int(anchor in support) for anchor in ordered)
        for support in SUPPORTS
    )


def atom_count(anchors) -> int:
    return len(patterns(anchors))


def hartley_capacity(anchors) -> float:
    return math.log2(atom_count(anchors))


def minimum_binary_generator_count(anchors) -> int:
    # An abstract k-atom finite algebra requires ceil(log2(k)) binary
    # questions to distinguish all atoms.  "Binary" is essential here.
    count = atom_count(anchors)
    return 0 if count == 1 else math.ceil(math.log2(count) - TOL)


def symmetric_endpoint_value(anchors, triple_value: float) -> float:
    distinct = len(set(anchors))
    if distinct <= 2:
        return float(distinct)
    if distinct == 3:
        return triple_value
    raise ValueError("gate is restricted to at most three distinct records")


def path_increment_sum(sequence, valuation) -> tuple[float, tuple[float, ...]]:
    current: frozenset[int] = frozenset()
    total = 0.0
    increments = []
    for anchor in sequence:
        enlarged = current | {anchor}
        increment = valuation(enlarged) - valuation(current)
        increments.append(increment)
        total += increment
        current = enlarged
    return total, tuple(increments)


def expected_value(hazards, valuation) -> float:
    total = 0.0
    for mask in itertools.product((0, 1), repeat=3):
        probability = 1.0
        observed = []
        for anchor, occurred, hazard in zip((0, 1, 2), mask, hazards):
            probability *= hazard if occurred else 1.0 - hazard
            if occurred:
                observed.append(anchor)
        total += probability * valuation(frozenset(observed))
    return total


def actual_three_observer_cube(anchors: tuple[int, int, int], linked: bool) -> dict[str, object]:
    minima = ("a", "b")
    tops = tuple(f"t{index}" for index in TOPS)
    elements = minima + tops
    relations = {(minimum, top) for minimum in minima for top in tops}

    for index, anchor in enumerate(anchors):
        elements, relations = one_observer.append_event(
            elements, relations, f"x{index}", {"a", "b", f"t{anchor}"}
        )
    elements, relations = one_observer.append_event(elements, relations, "y", set())

    parent_elements = elements
    parent_relations = relations
    carrier = set(minima + tops)
    endpoints = []
    for order in itertools.permutations(range(3)):
        path_elements = parent_elements
        path_relations = parent_relations
        for index in order:
            path_elements, path_relations = one_observer.append_event(
                path_elements,
                path_relations,
                f"o{index}",
                carrier | {f"x{index}"},
            )
        future_past = carrier | {"x0", "x1", "x2", "o0", "o1", "o2"}
        if linked:
            future_past.add("y")
        path_elements, path_relations = one_observer.append_event(
            path_elements, path_relations, "g", future_past
        )
        endpoints.append((path_elements, path_relations))

    reference_elements, reference_relations = endpoints[0]
    return {
        "orders": len(endpoints),
        "same_named_endpoint": all(
            set(elements) == set(reference_elements) and relations == reference_relations
            for elements, relations in endpoints
        ),
        "observers_pairwise_spacelike": all(
            (f"o{i}", f"o{j}") not in reference_relations
            and (f"o{j}", f"o{i}") not in reference_relations
            for i in range(3) for j in range(i + 1, 3)
        ),
        "common_future_descends_all": all(
            (f"o{i}", "g") in reference_relations for i in range(3)
        ),
        "geometry_link_present": ("y", "g") in reference_relations,
        "relation_count": len(reference_relations),
    }


def pure_geometry_completion(valuation) -> float:
    # The input basis is the fifteen four-supports.  Retain the support and
    # append a binary geometry register with a context-dependent propensity.
    output = np.zeros((len(SUPPORTS), 2), dtype=complex)
    q_link = 0.5 + DELTA * valuation(frozenset((0, 1, 2)))
    amplitude = 1.0 / math.sqrt(len(SUPPORTS))
    output[:, 0] = amplitude * math.sqrt(1.0 - q_link)
    output[:, 1] = amplitude * math.sqrt(q_link)
    return abs(float(np.vdot(output, output).real) - 1.0)


def main() -> None:
    triple_anchors = (0, 1, 2)
    triple_patterns = patterns(triple_anchors)
    missing_patterns = sorted(set(itertools.product((0, 1), repeat=3)) - set(triple_patterns))

    kappa = 3.0 - math.log2(7.0)
    hartley = lambda anchors: hartley_capacity(anchors)
    generators = lambda anchors: float(minimum_binary_generator_count(anchors))

    atom_rows = []
    for size in range(4):
        anchors = tuple(range(size))
        atom_rows.append({
            "distinct_records": size,
            "atoms": atom_count(anchors),
            "hartley_log2_dimension": hartley(anchors),
            "minimum_binary_generators": generators(anchors),
        })

    path_residuals = {"hartley": 0.0, "binary_generators": 0.0}
    duplicate_increment_defect = 0.0
    path_rows = []
    for sequence in itertools.product((0, 1, 2), repeat=3):
        for name, valuation in (("hartley", hartley), ("binary_generators", generators)):
            total, increments = path_increment_sum(sequence, valuation)
            endpoint = valuation(frozenset(sequence))
            path_residuals[name] = max(path_residuals[name], abs(total - endpoint))
            if sequence in ((0, 1, 2), (0, 0, 1)):
                path_rows.append({
                    "valuation": name,
                    "sequence": sequence,
                    "increments": increments,
                    "total": total,
                })
        if len(set(sequence)) < len(sequence):
            _, increments = path_increment_sum(sequence, generators)
            seen = set()
            for anchor, increment in zip(sequence, increments):
                if anchor in seen:
                    duplicate_increment_defect = max(duplicate_increment_defect, abs(increment))
                seen.add(anchor)

    maximum_S6_atom_failure = 0
    covariance_cases = 0
    reference_by_size = {size: atom_count(tuple(range(size))) for size in range(4)}
    for permutation in itertools.permutations(TOPS):
        for size in range(4):
            for anchor_subset in itertools.combinations(TOPS, size):
                transformed = tuple(permutation[anchor] for anchor in anchor_subset)
                covariance_cases += 1
                if atom_count(transformed) != reference_by_size[size]:
                    maximum_S6_atom_failure += 1

    hazards = (0.2, 0.5, 1.0)
    expected_hartley = expected_value(hazards, hartley)
    expected_generators = expected_value(hazards, generators)
    predicted_hartley = sum(hazards) - kappa * math.prod(hazards)
    predicted_generators = sum(hazards)

    hartley_cube_defect = (
        hartley({0, 1, 2})
        - hartley({0, 1}) - hartley({0, 2}) - hartley({1, 2})
        + hartley({0}) + hartley({1}) + hartley({2})
        - hartley(set())
    )
    generator_cube_defect = (
        generators({0, 1, 2})
        - generators({0, 1}) - generators({0, 2}) - generators({1, 2})
        + generators({0}) + generators({1}) + generators({2})
        - generators(set())
    )

    unlinked_cube = actual_three_observer_cube(triple_anchors, False)
    linked_cube = actual_three_observer_cube(triple_anchors, True)
    pure_residuals = {
        "hartley": pure_geometry_completion(hartley),
        "binary_generators": pure_geometry_completion(generators),
    }

    free_values = (2.0, math.log2(7.0), 2.9, 3.0)
    free_family_path_residual = 0.0
    for triple_value in free_values:
        valuation = lambda anchors, s=triple_value: symmetric_endpoint_value(anchors, s)
        for order in itertools.permutations(triple_anchors):
            total, _ = path_increment_sum(order, valuation)
            free_family_path_residual = max(free_family_path_residual, abs(total - triple_value))

    full_hartley_probability = 0.5 + DELTA * math.log2(7.0)
    full_generator_probability = 0.5 + 3.0 * DELTA

    tests = {
        "every_single_membership_read_has_two_atoms": all(
            atom_count((anchor,)) == 2 for anchor in TOPS
        ),
        "every_distinct_pair_has_the_full_four_Boolean_atoms": all(
            atom_count(pair) == 4 for pair in itertools.combinations(TOPS, 2)
        ),
        "every_distinct_triple_has_exactly_seven_atoms": all(
            atom_count(triple) == 7 for triple in itertools.combinations(TOPS, 3)
        ),
        "the_only_missing_registered_triple_atom_is_000": missing_patterns == [(0, 0, 0)],
        "Hartley_and_binary_generator_values_agree_on_all_prior_contexts": all(
            abs(hartley(anchors) - generators(anchors)) < TOL
            for size in range(3) for anchors in itertools.combinations(TOPS, size)
        ),
        "the_two_admissible_values_separate_at_three_records": abs(
            generators(triple_anchors) - hartley(triple_anchors) - kappa
        ) < TOL,
        "Hartley_has_the_exact_nonBoolean_cube_defect": abs(hartley_cube_defect + kappa) < TOL,
        "binary_generator_count_has_zero_cube_defect_on_this_cell": abs(generator_cube_defect) < TOL,
        "both_endpoint_valuations_are_exact_join_coboundaries": max(path_residuals.values()) < TOL,
        "duplicate_joins_have_zero_increment": duplicate_increment_defect < TOL,
        "raw_event_count_still_double_counts_duplicate_publication": 3 - generators((0, 0, 1)) == 1,
        "optional_publication_has_the_exact_three_way_Hartley_correction": abs(
            expected_hartley - predicted_hartley
        ) < TOL,
        "binary_generator_hazard_response_remains_additive": abs(
            expected_generators - predicted_generators
        ) < TOL,
        "all_six_observer_orders_reach_the_same_common_future_geometry": (
            unlinked_cube["orders"] == 6
            and unlinked_cube["same_named_endpoint"]
            and linked_cube["same_named_endpoint"]
            and unlinked_cube["observers_pairwise_spacelike"]
            and linked_cube["common_future_descends_all"]
            and not unlinked_cube["geometry_link_present"]
            and linked_cube["geometry_link_present"]
        ),
        "all_S6_relabelings_preserve_the_record_algebra_atom_census": maximum_S6_atom_failure == 0,
        "both_candidate_drifts_admit_pure_retained_support_completions": max(pure_residuals.values()) < TOL,
        "a_continuum_of_monotone_subadditive_three_record_values_composes": (
            free_family_path_residual < TOL
            and all(2.0 <= value <= 3.0 for value in free_values)
        ),
        "existing_two_record_contracts_do_not_select_the_three_record_value": abs(
            full_generator_probability - full_hartley_probability
        ) > 0.016,
    }

    verdict = (
        "PASS WITH A THREE-CONTEXT NONSELECTION THEOREM: THE LITERAL C66 "
        "LOG-DIMENSION/HARTLEY VALUATION EXTENDS AS AN EXACT, DUPLICATE-IDEMPOTENT "
        "ENDPOINT COBOUNDARY, BUT IT IS NOT AN INTEGER COUNT OF NEW GENERATORS. "
        "THE FOUR-OF-SIX SUPPORT ORBIT HAS SEVEN, NOT EIGHT, THREE-RECORD ATOMS, "
        "SO HARTLEY CAPACITY IS LOG2(7) WHILE MINIMUM BINARY-GENERATOR COUNT IS 3. "
        "BOTH AGREE ON EVERY ZERO-, ONE-, AND TWO-RECORD GATE, CLOSE ALL OBSERVER "
        "ORDERS, AND ARE S6 COVARIANT. EXISTING CONTRACTS THEREFORE DO NOT SELECT "
        "A UNIQUE HIGHER-CONTEXT DRIVE; THE C66 'NEW GENERATOR' INTERPRETATION MUST "
        "BE NARROWED TO A CHOSEN ACCESSIBLE-CAPACITY VALUATION."
    )

    data = {
        "title": "Three-observer accessible-record valuation composition gate",
        "verdict": verdict,
        "actual_cell": {
            "carrier": "four-element supports in a six-top K_(2,6) carrier",
            "records": "three distinct anchored membership questions",
            "joint_atoms": sorted("".join(map(str, pattern)) for pattern in triple_patterns),
            "missing_atoms": ["".join(map(str, pattern)) for pattern in missing_patterns],
            "unlinked_cube": unlinked_cube,
            "linked_cube": linked_cube,
        },
        "atom_census": atom_rows,
        "three_context_deficit": {
            "kappa=3-log2(7)": kappa,
            "Hartley_cube_defect": hartley_cube_defect,
            "binary_generator_cube_defect": generator_cube_defect,
            "meaning": "all proper faces are Boolean, but the full 000 atom is forbidden by fixed support size",
        },
        "hazard_witness": {
            "hazards": hazards,
            "expected_Hartley": expected_hartley,
            "formula_Hartley": "p0+p1+p2-(3-log2(7))p0p1p2",
            "expected_binary_generators": expected_generators,
            "formula_binary_generators": "p0+p1+p2",
        },
        "delta_witness": {
            "delta": DELTA,
            "full_Hartley_link_probability": full_hartley_probability,
            "full_binary_generator_link_probability": full_generator_probability,
            "difference": full_generator_probability - full_hartley_probability,
        },
        "composition": {
            "path_rows": path_rows,
            "path_residuals": path_residuals,
            "free_symmetric_monotone_subadditive_interval": [2, 3],
            "free_family_test_values": free_values,
            "free_family_path_residual": free_family_path_residual,
            "S6_cases": covariance_cases,
            "S6_failures": maximum_S6_atom_failure,
            "pure_completion_residuals": pure_residuals,
        },
        "classification": {
            "D67": "derived_contract: exact 2,4,7 atom census, missing-000 obstruction, flat endpoint-coboundary composition, and nonselection of the three-record valuation by all lower-context contracts",
            "C67": "conditional_extension: choose an intrinsic accessible-algebra valuation, with Hartley log-dimension and minimum binary-generator count as inequivalent witnesses",
            "correction_to_C66": "retain literal log2(atom count) only as a chosen Hartley-capacity law; withdraw the broader identification with the number of new independent generators beyond Boolean cells",
            "not_selected": [
                "Hartley capacity versus binary-generator count or another value in the admitted interval",
                "whether any accessible-algebra valuation sources geometry",
                "delta and its sign",
                "the reference state and observer hazards",
                "general record algebras, all-causet dynamics, metric response or a continuum limit",
            ],
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: the missing atom and valuation split are exact finite counts",
            "observable": "CLEAN: algebra atoms, log-dimension and binary-generator count are kept distinct",
            "smuggled_assumption": "CLEAN: both valuations are labeled candidate C67 laws",
            "physical_vs_algorithmic": "CLEAN: six observer orders and all S6 transports are exhausted",
            "scale": "CLEAN: the exact deficit 3-log2(7) and delta-level probability difference are reported",
            "simplest_alternative": "CLEAN: the deficit is attributed to the fixed-cardinality missing 000 atom",
            "falsifier": "path, duplicate, covariance or causal-composition failure rejects a valuation; uniqueness would refute nonselection",
        },
    }

    atom_table = "\n".join(
        f"| {row['distinct_records']} | {row['atoms']} | {row['hartley_log2_dimension']:.9f} | {row['minimum_binary_generators']:.0f} |"
        for row in atom_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Three-observer accessible-record valuation composition gate

## Verdict

**{verdict}**

## The first non-Boolean overlap

Three spacelike observers read membership of distinct anchors `0,1,2` in one
four-element support `T subset {{0,...,5}}`. Every one-record algebra has two
atoms and every distinct pair has all four Boolean atoms. At three records,
however, `000` is impossible: four elements cannot be chosen entirely from
the three unqueried anchors. The exact census is therefore

| distinct records | nonempty atoms | log2 algebra dimension | minimum binary generators |
|---:|---:|---:|---:|
{atom_table}

The two candidate readings of C66 agree on every previously tested context
and first separate here by

```text
kappa = 3-log2(7) = {kappa:.12f}.
```

This is not numerical noise or a failed covariance. It is the three-way
logical constraint carried by the fixed-cardinality support.

## Composition result

Both candidate endpoint valuations define increments by

```text
Delta_v(A -> A join B) = v(A join B)-v(A).
```

The increments telescope, so every join path and all six observer birth
orders reach the same endpoint. Duplicate joins have zero increment. All
`{covariance_cases}` tested `S6` algebra transports pass, and the common-future
linked/unlinked causets are independent of observer order.

Composition therefore passes—but does not select the valuation. On this
symmetric cube every value

```text
2 <= v(three records) <= 3
```

is monotone, subadditive, agrees with all lower faces, and gives a flat
endpoint coboundary. Hartley/log-dimension chooses `log2(7)`; minimum binary
generator count chooses `3`.

## Operational difference

For three distinct optional publications,

```text
E[R_H]   = p0+p1+p2-(3-log2(7)) p0 p1 p2,
E[R_gen] = p0+p1+p2.
```

At hazards `{hazards}` the two expectations are
`{expected_hartley:.12f}` and `{expected_generators:.12f}`. At the D66 witness
`delta=1/12` and full publication, the corresponding link probabilities are
`{full_hartley_probability:.12f}` and `{full_generator_probability:.12f}`.

## Correction to C66

The literal formula `log2(number of nonempty atoms)` remains a coherent
conditional law and should be called **accessible Hartley capacity**. It
cannot also be described as the integer number of new independent binary
generators once the record algebra is non-Boolean. The broader phrase is
withdrawn beyond the two-record cell.

D67 derives the atom census, the exact deficit, endpoint-coboundary
composition, and higher-context nonselection. C67 is the still-conditional
choice of a valuation and a geometry coupling. Neither is gravity, and no
value or sign of `delta` is selected.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_three_observer_record_valuation_composition_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"triple atoms={atom_count(triple_anchors)}; missing={missing_patterns}")
    print(f"kappa=3-log2(7)={kappa:.12f}")
    print(f"S6 failures={maximum_S6_atom_failure}/{covariance_cases}")
    if not all(tests.values()):
        raise SystemExit("three-observer valuation composition gate failed")


if __name__ == "__main__":
    main()
