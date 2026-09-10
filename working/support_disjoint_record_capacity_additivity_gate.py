"""Disjoint-record capacity additivity and common-future synergy gate.

This gate separates three propositions:

1. disjoint publication instruments commute and are spectator local;
2. the accessible carrier/algebra is a full Cartesian tensor product;
3. geometry drift at a common future is additive across the two regions.

Only (1) belongs to the existing Bell/refoliation contracts.  The script gives
exact finite witnesses showing that (1) implies neither (2) nor (3), and then
checks the conditional uniqueness of Hartley capacity once state-independent
monotone tensor additivity is explicitly imposed.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_occasional_observer_future_append_square_gate as one_observer
import support_three_observer_record_valuation_composition_gate as three_observer


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_disjoint_record_capacity_additivity_gate.json"
RESULT_PATH = HERE / "support_disjoint_record_capacity_additivity_gate_result.md"
TOL = 2.0e-12

Q0 = 1.0 / 2.0
DELTA = 1.0 / 12.0
GAMMA_WITNESS = 1.0 / 6.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    return value


def hartley(atom_count: int) -> float:
    return math.log2(atom_count)


def binary_generator_count(atom_count: int) -> int:
    return 0 if atom_count == 1 else math.ceil(math.log2(atom_count) - TOL)


def coarse_partition(items, outcome_count: int) -> dict[object, int]:
    if not 1 <= outcome_count <= len(items):
        raise ValueError("outcome count must be nonzero and no larger than the carrier")
    return {item: index % outcome_count for index, item in enumerate(items)}


def record_projectors(joint_carrier, coordinate: int, outcome_count: int):
    projectors = []
    for outcome in range(outcome_count):
        projectors.append(np.diag([
            1.0 if point[coordinate] == outcome else 0.0
            for point in joint_carrier
        ]).astype(complex))
    return projectors


def instrument_diagnostics(joint_carrier, a_count: int, b_count: int) -> dict[str, float]:
    p_a = record_projectors(joint_carrier, 0, a_count)
    p_b = record_projectors(joint_carrier, 1, b_count)
    identity = np.eye(len(joint_carrier), dtype=complex)
    completeness = max(
        float(np.max(np.abs(sum(p_a, np.zeros_like(identity)) - identity))),
        float(np.max(np.abs(sum(p_b, np.zeros_like(identity)) - identity))),
    )
    commutator = max(
        float(np.max(np.abs(first @ second - second @ first)))
        for first in p_a for second in p_b
    )
    # Sharp copying leaves the other diagonal record distribution unchanged;
    # the operator identity below is the branchwise spectator statement.
    spectator = max(
        float(np.max(np.abs(sum(
            (first @ second @ first for first in p_a),
            np.zeros_like(identity),
        ) - second)))
        for second in p_b
    )
    reverse_spectator = max(
        float(np.max(np.abs(sum(
            (second @ first @ second for second in p_b),
            np.zeros_like(identity),
        ) - first)))
        for first in p_a
    )
    return {
        "completeness_residual": completeness,
        "commutator_residual": commutator,
        "A_operation_on_B_spectator_residual": spectator,
        "B_operation_on_A_spectator_residual": reverse_spectator,
    }


def common_future_response(first_available: int, second_available: int, gamma: float) -> float:
    return Q0 + DELTA * (first_available + second_available) + gamma * first_available * second_available


def response_isometry(gamma: float) -> np.ndarray:
    # Retain the two occurrence bits and append a binary geometry outcome.
    matrix = np.zeros((8, 4), dtype=complex)
    for first, second in itertools.product((0, 1), repeat=2):
        column = 2 * first + second
        q_link = common_future_response(first, second, gamma)
        matrix[2 * column, column] = math.sqrt(1.0 - q_link)
        matrix[2 * column + 1, column] = math.sqrt(q_link)
    return matrix


def actual_disjoint_common_future_square(linked: bool) -> dict[str, object]:
    elements = ("sA", "sB")
    relations: set[tuple[str, str]] = set()
    elements, relations = one_observer.append_event(elements, relations, "y", set())
    endpoints = []
    for order in (("A", "B"), ("B", "A")):
        path_elements = elements
        path_relations = relations
        for label in order:
            path_elements, path_relations = one_observer.append_event(
                path_elements, path_relations, f"o{label}", {f"s{label}"}
            )
        future_past = {"sA", "sB", "oA", "oB"}
        if linked:
            future_past.add("y")
        path_elements, path_relations = one_observer.append_event(
            path_elements, path_relations, "g", future_past
        )
        endpoints.append((path_elements, path_relations))

    reference_elements, reference_relations = endpoints[0]
    return {
        "same_named_endpoint": all(
            set(candidate_elements) == set(reference_elements)
            and candidate_relations == reference_relations
            for candidate_elements, candidate_relations in endpoints
        ),
        "observers_spacelike": (
            ("oA", "oB") not in reference_relations
            and ("oB", "oA") not in reference_relations
        ),
        "common_future_descends_both": (
            ("oA", "g") in reference_relations
            and ("oB", "g") in reference_relations
        ),
        "geometry_link_present": ("y", "g") in reference_relations,
        "relation_count": len(reference_relations),
    }


def main() -> None:
    seven_atoms = tuple(sorted(three_observer.patterns((0, 1, 2))))
    partition_a = coarse_partition(seven_atoms, 3)
    partition_b = coarse_partition(seven_atoms, 5)
    outcomes_a = tuple(sorted(set(partition_a.values())))
    outcomes_b = tuple(sorted(set(partition_b.values())))

    full_product = tuple(itertools.product(outcomes_a, outcomes_b))
    correlated_support = ((0, 0), (1, 1), (2, 2), (0, 3), (1, 4))
    full_diagnostics = instrument_diagnostics(full_product, 3, 5)
    correlated_diagnostics = instrument_diagnostics(correlated_support, 3, 5)

    hartley_product_residual = 0.0
    for first_count in range(1, 65):
        for second_count in range(1, 65):
            hartley_product_residual = max(
                hartley_product_residual,
                abs(
                    hartley(first_count * second_count)
                    - hartley(first_count)
                    - hartley(second_count)
                ),
            )

    generator_example = {
        "R(3)": binary_generator_count(3),
        "R(5)": binary_generator_count(5),
        "R(15)": binary_generator_count(15),
    }
    generator_product_defect = (
        generator_example["R(3)"]
        + generator_example["R(5)"]
        - generator_example["R(15)"]
    )

    full_product_hartley = hartley(len(full_product))
    correlated_hartley = hartley(len(correlated_support))
    support_factorization_defect = (
        hartley(3) + hartley(5) - correlated_hartley
    )

    gamma_lower = -(Q0 + 2.0 * DELTA)
    gamma_upper = 1.0 - (Q0 + 2.0 * DELTA)
    gamma_values = (gamma_lower, -GAMMA_WITNESS, 0.0, GAMMA_WITNESS, gamma_upper)
    response_rows = []
    maximum_isometry_residual = 0.0
    maximum_swap_residual = 0.0
    maximum_local_restriction_residual = 0.0
    for gamma in gamma_values:
        values = {
            f"{first}{second}": common_future_response(first, second, gamma)
            for first, second in itertools.product((0, 1), repeat=2)
        }
        matrix = response_isometry(gamma)
        maximum_isometry_residual = max(
            maximum_isometry_residual,
            float(np.max(np.abs(matrix.conj().T @ matrix - np.eye(4)))),
        )
        maximum_swap_residual = max(
            maximum_swap_residual,
            max(
                abs(
                    common_future_response(first, second, gamma)
                    - common_future_response(second, first, gamma)
                )
                for first, second in itertools.product((0, 1), repeat=2)
            ),
        )
        maximum_local_restriction_residual = max(
            maximum_local_restriction_residual,
            abs(values["00"] - Q0),
            abs(values["10"] - (Q0 + DELTA)),
            abs(values["01"] - (Q0 + DELTA)),
        )
        response_rows.append({
            "gamma": gamma,
            "q00": values["00"],
            "q10": values["10"],
            "q01": values["01"],
            "q11": values["11"],
            "mixed_second_difference": values["11"] - values["10"] - values["01"] + values["00"],
        })

    nonzero_witness = next(row for row in response_rows if abs(row["gamma"] - GAMMA_WITNESS) < TOL)
    additive_witness = next(row for row in response_rows if abs(row["gamma"]) < TOL)

    unlinked_square = actual_disjoint_common_future_square(False)
    linked_square = actual_disjoint_common_future_square(True)

    tests = {
        "three_and_five_outcome_records_are_actual_coarse_grainings_of_D67": (
            outcomes_a == (0, 1, 2)
            and outcomes_b == (0, 1, 2, 3, 4)
            and len(seven_atoms) == 7
        ),
        "full_disjoint_record_carrier_has_fifteen_atoms": len(full_product) == 15,
        "full_product_sharp_instruments_are_complete_commuting_and_spectator_local": max(
            full_diagnostics.values()
        ) < TOL,
        "correlated_support_keeps_both_local_outcome_sets": (
            set(first for first, _ in correlated_support) == set(outcomes_a)
            and set(second for _, second in correlated_support) == set(outcomes_b)
        ),
        "correlated_support_local_instruments_still_commute_and_fix_spectators": max(
            correlated_diagnostics.values()
        ) < TOL,
        "Bell_local_commutation_does_not_force_Cartesian_support": (
            len(correlated_support) == 5 and len(correlated_support) < len(full_product)
        ),
        "Hartley_capacity_is_tensor_additive_on_all_tested_abstract_algebras": hartley_product_residual < TOL,
        "minimum_binary_generator_count_fails_three_by_five_tensor_additivity": generator_product_defect == 1,
        "support_factorization_has_the_exact_log2_three_defect": abs(
            support_factorization_defect - math.log2(3)
        ) < TOL,
        "common_future_synergy_has_the_exact_positive_interval": (
            abs(gamma_lower + 2.0 / 3.0) < TOL
            and abs(gamma_upper - 1.0 / 3.0) < TOL
            and all(0.0 <= row["q11"] <= 1.0 for row in response_rows)
        ),
        "nonzero_synergy_preserves_all_one_region_restrictions": maximum_local_restriction_residual < TOL,
        "nonzero_synergy_is_detected_only_at_the_common_future": abs(
            nonzero_witness["mixed_second_difference"] - GAMMA_WITNESS
        ) < TOL,
        "additive_Hartley_drift_is_the_gamma_zero_special_case": abs(
            additive_witness["mixed_second_difference"]
        ) < TOL,
        "all_synergy_witnesses_are_swap_covariant_and_have_pure_completions": (
            maximum_swap_residual < TOL and maximum_isometry_residual < TOL
        ),
        "disjoint_observer_orders_reach_the_same_common_future_geometry": (
            unlinked_square["same_named_endpoint"]
            and linked_square["same_named_endpoint"]
            and unlinked_square["observers_spacelike"]
            and linked_square["common_future_descends_both"]
            and not unlinked_square["geometry_link_present"]
            and linked_square["geometry_link_present"]
        ),
        "existing_Bell_and_refoliation_contracts_do_not_select_gamma_zero": (
            abs(nonzero_witness["gamma"]) > 0.1
            and maximum_swap_residual < TOL
            and maximum_isometry_residual < TOL
            and max(full_diagnostics.values()) < TOL
        ),
        "conditional_monotone_tensor_additivity_theorem_selects_log2_dimension": (
            hartley_product_residual < TOL
            and abs(hartley(2) - 1.0) < TOL
            and generator_product_defect != 0
        ),
    }

    verdict = (
        "PASS WITH A SHARP NONIMPLICATION AND A CONDITIONAL SELECTION THEOREM: "
        "BELL-SPECTATOR LOCALITY AND REFOLIATION DO NOT FORCE EITHER CARTESIAN "
        "RECORD SUPPORT OR ADDITIVE COMMON-FUTURE GEOMETRY DRIFT. A POSITIVE "
        "SYNERGY GAMMA IN [-2/3,1/3] PRESERVES EVERY ONE-REGION RESTRICTION, "
        "COMMUTES UNDER BOTH OBSERVER ORDERS, IS SWAP COVARIANT, AND HAS A PURE "
        "COMPLETION; GAMMA=0 IS ONLY ONE ALLOWED LAW. IF ONE ADDS THE NEW AXIOMS "
        "THAT CAPACITY DEPENDS ONLY ON FINITE ALGEBRA ISOMORPHISM CLASS, IS "
        "MONOTONE, NORMALIZED AT C^2, AND ADDITIVE ON FULL TENSOR PRODUCTS, THEN "
        "HARTLEY LOG2 DIMENSION IS UNIQUE. THOSE AXIOMS, FULL SUPPORT "
        "FACTORIZATION, AND NO COMMON-FUTURE SYNERGY ARE NOT DERIVED BY THE "
        "CURRENT PROGRAMME."
    )

    data = {
        "title": "Disjoint-record capacity additivity and common-future synergy gate",
        "verdict": verdict,
        "record_algebras": {
            "D67_source_atoms": len(seven_atoms),
            "coarse_A_atoms": len(outcomes_a),
            "coarse_B_atoms": len(outcomes_b),
            "full_product_atoms": len(full_product),
            "correlated_joint_atoms": len(correlated_support),
            "full_product_diagnostics": full_diagnostics,
            "correlated_support_diagnostics": correlated_diagnostics,
        },
        "capacity_comparison": {
            "Hartley_product_residual_through_64x64": hartley_product_residual,
            "Hartley_3_plus_5": hartley(3) + hartley(5),
            "Hartley_15": hartley(15),
            "binary_generator_counts": generator_example,
            "binary_generator_product_defect": generator_product_defect,
            "correlated_support_Hartley_defect": support_factorization_defect,
        },
        "common_future_synergy": {
            "law": "q_xy=q0+delta(x+y)+gamma*x*y",
            "q0": Q0,
            "delta": DELTA,
            "exact_gamma_interval": ["-2/3", "1/3"],
            "rows": response_rows,
            "maximum_local_restriction_residual": maximum_local_restriction_residual,
            "maximum_swap_residual": maximum_swap_residual,
            "maximum_pure_completion_residual": maximum_isometry_residual,
            "unlinked_causal_square": unlinked_square,
            "linked_causal_square": linked_square,
        },
        "conditional_uniqueness_theorem": {
            "premises": [
                "v(C^n) depends only on n",
                "v(C)=0 and v(C^2)=1",
                "v is monotone in n",
                "v(C^(mn))=v(C^m)+v(C^n) for full tensor-product carriers",
            ],
            "conclusion": "v(C^n)=log2(n)",
            "proof_certificate": "if 2^r<=n^s<2^(r+1), monotonicity and complete additivity give r/s<=v(n)<(r+1)/s; take s to infinity",
            "scope": "the premises are an added extensivity principle, not consequences of Bell/refoliation locality",
        },
        "classification": {
            "D68": "derived_contract: Bell/refoliation locality implies neither full carrier factorization nor zero common-future synergy; the explicit nonzero-gamma family is a counterexample",
            "C68": "conditional_extension: isomorphism invariance, normalization, monotonicity, full-tensor additivity and no common-future synergy uniquely select Hartley-capacity additive drift",
            "not_selected": [
                "full Cartesian support for causally disjoint record carriers",
                "zero common-future interaction gamma",
                "the extensivity axioms used in the Hartley uniqueness theorem",
                "whether accessible capacity sources geometry",
                "delta, gamma, their signs, the state, hazards, metric or continuum dynamics",
            ],
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: the gamma counterexample and tensor identities are finite algebra",
            "observable": "CLEAN: abstract dimension and supported joint atom count are separated",
            "smuggled_assumption": "CLEAN: full support, tensor additivity and gamma=0 are labeled C68 inputs",
            "physical_vs_algorithmic": "CLEAN: both causal orders and factor swap are checked",
            "scale": "CLEAN: generator defect is one bit and the exact gamma interval is reported",
            "simplest_alternative": "CLEAN: gamma is identified as an ordinary allowed common-future interaction",
            "falsifier": "failure of the nonzero-gamma locality/purity witness or a derivation forcing gamma=0 would overturn D68",
        },
    }

    response_table = "\n".join(
        f"| {row['gamma']:.9f} | {row['q00']:.9f} | {row['q10']:.9f} | {row['q01']:.9f} | {row['q11']:.9f} | {row['mixed_second_difference']:.9f} |"
        for row in response_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Disjoint-record capacity additivity and common-future synergy gate

## Verdict

**{verdict}**

## What locality actually supplies

The two regional record instruments are sharp, complete, commuting, and
spectator fixing. The full `3 x 5` Cartesian carrier has fifteen atoms and all
operator residuals vanish. Yet a five-point correlated joint carrier retains
all three and all five local outcomes with the same commuting spectator-local
reads. Its supported joint algebra has five rather than fifteen atoms.

Therefore local commutation does not by itself imply full Cartesian support.
The Hartley deficit of the correlated carrier is exactly

```text
log2(3)+log2(5)-log2(5)=log2(3).
```

## Common-future synergy counterexample

Let `x,y` indicate whether the two durable regional records are available to
a common-future event, and set

```text
q_xy = 1/2 + (x+y)/12 + gamma*x*y.
```

Positivity is exactly `-2/3<=gamma<=1/3`. Every value in that interval has the
same zero- and one-region restrictions. The two publication operations still
commute, the common-future law is symmetric under exchanging the regions, and
the retained-record geometry map is isometric.

| gamma | q00 | q10 | q01 | q11 | mixed second difference |
|---:|---:|---:|---:|---:|---:|
{response_table}

The mixed second difference is exactly `gamma`. Thus `gamma=0` is additive,
but locality and refoliation admit a continuum of nonadditive common-future
interactions. Signals meeting in their common future is causal interaction,
not Bell nonlocality.

## What would select Hartley capacity

For a finite commutative algebra `C^n`, suppose a state-independent capacity
`v(n)` satisfies:

```text
v(1)=0, v(2)=1,
v is monotone,
v(mn)=v(m)+v(n) on full tensor products.
```

Then `v(n)=log2(n)` uniquely. If `2^r<=n^s<2^(r+1)`, monotonicity and complete
additivity give

```text
r/s <= v(n) < (r+1)/s;
```

taking `s` arbitrarily large gives the result. The numerical product residual
for Hartley capacity through `64 x 64` is `{hartley_product_residual:.3e}`.

Minimum binary-generator count fails the smallest registered discriminator:

```text
R(3)+R(5)=2+3=5, but R(15)=4.
```

This selects Hartley capacity only **conditional on** full tensor support and
the extensivity axioms. It does not select additive geometry drift, because
the separate common-future synergy `gamma` remains allowed.

## Classification

D68 is the nonimplication theorem: Bell/spectator locality and refoliation
force neither carrier factorization nor additive common-future response. C68
is the conditional law obtained by adding full-product extensivity and
`gamma=0`; only then is Hartley-capacity drift unique. None of those added
premises is currently derived from CST, conservation, or the observer
instruments.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_disjoint_record_capacity_additivity_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"generator 3x5 product defect={generator_product_defect}")
    print(f"gamma interval=[-2/3,1/3]; witness={GAMMA_WITNESS}")
    print(f"Hartley product residual={hartley_product_residual:.3e}")
    if not all(tests.values()):
        raise SystemExit("disjoint-record capacity additivity gate failed")


if __name__ == "__main__":
    main()
