"""Global two-birth sewing gate for completion-location cycle feedback.

The local read-incidence kernels proliferate at the second birth.  This script
tests whether discrete general covariance and register locality nevertheless
permit the unique stage-four direction to extend globally.

Write a positive scalar CSG transition effect as

    F_e = p_e I + epsilon g_e A.

Its first-order relative response is r_e=g_e/p_e.  If two newborns are
incomparable, the two natural birth orders have the same scalar CSG cylinder
weight.  Order sewing therefore requires

    r_first + r_second = r'_first + r'_second.

Second-step absolute coefficients are constrained by completeness, exact
marked-child covariance, parent covariance, causal read locality, and every
spacelike exchange diamond.  All ranks are computed exactly over two large
prime fields after clearing rational denominators.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import json
import math
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import completion_location_controlled_instrument as first_gate  # noqa: E402
import completion_location_sequential_proliferation_gate as sequential  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import stage4_to5_cycle_support_orbit_census as census  # noqa: E402


PRIMES = (1000003, 1000033)


def transform_subset(subset, permutation, old_count):
    result = 0
    for vertex in range(old_count):
        if (subset >> vertex) & 1:
            result |= 1 << permutation[vertex]
    # Vertices beyond the permutation domain are marked newborn records and
    # are fixed by the transported parent automorphism.
    for vertex in range(old_count, subset.bit_length()):
        if (subset >> vertex) & 1:
            result |= 1 << vertex
    return result


def transition_ideals(mask, vertex_count):
    return tuple(
        (ideal, tuple(maxima))
        for ideal, maxima in growth.ideals_and_maxelts(mask, vertex_count)
    )


def lambda_weight(rho, maximal_count, couplings):
    return sum(
        Fraction(math.comb(rho - maximal_count, k - maximal_count))
        * couplings[k]
        for k in range(maximal_count, rho + 1)
    )


def csg_probabilities(mask, vertex_count, couplings):
    weighted = {
        ideal: lambda_weight(ideal.bit_count(), len(maxima), couplings)
        for ideal, maxima in transition_ideals(mask, vertex_count)
    }
    if any(value <= 0 for value in weighted.values()):
        raise ValueError("the sewing gate requires a strictly positive baseline")
    normalization = sum(weighted.values(), Fraction(0))
    return {ideal: value / normalization for ideal, value in weighted.items()}


def uniform_probabilities(mask, vertex_count):
    ideals = transition_ideals(mask, vertex_count)
    value = Fraction(1, len(ideals))
    return {ideal: value for ideal, _maxima in ideals}


def modular_rank(rows, column_count, prime, augmented=False):
    width = column_count + int(augmented)
    matrix = []
    for coefficients, rhs, _kind in rows:
        denominators = [value.denominator for value in coefficients.values()]
        if augmented:
            denominators.append(rhs.denominator)
        scale = 1
        for denominator in denominators:
            scale = math.lcm(scale, denominator)
        row = [0] * width
        for column, value in coefficients.items():
            row[column] = int(value * scale) % prime
        if augmented:
            row[-1] = int(rhs * scale) % prime
        matrix.append(row)

    rank = 0
    for column in range(width):
        pivot = next(
            (row for row in range(rank, len(matrix))
             if matrix[row][column] % prime),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, prime)
        matrix[rank] = [value * inverse % prime for value in matrix[rank]]
        for row in range(len(matrix)):
            if row == rank or matrix[row][column] % prime == 0:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                (left - factor * right) % prime
                for left, right in zip(matrix[row], matrix[rank])
            ]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def exact_ranks(rows, column_count):
    coefficient = tuple(
        modular_rank(rows, column_count, prime, augmented=False)
        for prime in PRIMES
    )
    augmented = tuple(
        modular_rank(rows, column_count, prime, augmented=True)
        for prime in PRIMES
    )
    if len(set(coefficient)) != 1 or len(set(augmented)) != 1:
        raise AssertionError("rank was prime dependent")
    return coefficient[0], augmented[0]


def add_equality(rows, left, right, kind):
    if left == right:
        return
    rows.append((
        {left: Fraction(1), right: Fraction(-1)},
        Fraction(0),
        kind,
    ))


def first_coefficients(parents):
    result = {}
    for parent in parents:
        supports = first_gate.expand_parent(parent)
        incidence = first_gate.read_incidence(parent, supports)
        active_vector = incidence["canonical_vectors"][0]
        direction = [0.0] * len(parent["support_orbits"])
        for orbit, value in zip(incidence["active_orbits"], active_vector):
            direction[orbit] = value
        completers = tuple(parent["cycle_completers"])
        for support in supports:
            for location, completion in enumerate(completers):
                value = (
                    direction[support["orbit_index"]]
                    if support["read_by_location"][location] else 0.0
                )
                rounded = int(round(value))
                if abs(value - rounded) > 1.0e-9:
                    raise AssertionError("first direction ceased to be integral")
                result[(parent["parent_mask"], completion,
                        support["ideal"])] = Fraction(rounded)
    return result


def build_variables(parents):
    variables = []
    metadata = {}
    history_data = {}
    parent_by_mask = {parent["parent_mask"]: parent for parent in parents}
    for parent in parents:
        parent_mask = parent["parent_mask"]
        for completion in parent["cycle_completers"]:
            for first_support, _maxima in transition_ideals(parent_mask, 4):
                child = growth.child_mask(parent_mask, 4, first_support)
                edges, cycle = sequential.embedded_old_cycle(parent_mask, child)
                fine, _coarse, _all = sequential.record_preserving_groups(
                    child, completion, edges, cycle
                )
                history_key = (parent_mask, completion, first_support)
                history_data[history_key] = {
                    "child_mask": child,
                    "edges": edges,
                    "cycle": cycle,
                    "fine_automorphisms": fine,
                    "second_ideals": tuple(
                        ideal for ideal, _ in transition_ideals(child, 5)
                    ),
                }
                for second_support, _ in transition_ideals(child, 5):
                    readable = bool(
                        ((second_support >> completion) & 1)
                        or sequential.old_cycle_charge_readable(
                            child, second_support, edges, cycle
                        )
                    )
                    if not readable:
                        continue
                    key = history_key + (second_support,)
                    metadata[key] = {
                        "parent_mask": parent_mask,
                        "completion_location": completion,
                        "first_support": first_support,
                        "second_support": second_support,
                    }
                    variables.append(key)
    variables = tuple(sorted(variables))
    index = {key: position for position, key in enumerate(variables)}
    return variables, index, metadata, history_data, parent_by_mask


def homogeneous_rows(parents, variables, index, history_data):
    rows = []
    # Conditional completeness: unread second outcomes have coefficient zero,
    # so the sum over readable variables must vanish for every first record.
    for history_key, data in history_data.items():
        columns = {
            index[history_key + (second,)]: Fraction(1)
            for second in data["second_ideals"]
            if history_key + (second,) in index
        }
        rows.append((columns, Fraction(0), "completeness"))

    # Covariance inside each marked five-event child.
    for key in variables:
        parent_mask, completion, first_support, second_support = key
        history_key = key[:3]
        for automorphism in history_data[history_key]["fine_automorphisms"]:
            target = transform_subset(second_support, automorphism, 5)
            target_key = history_key + (target,)
            if target_key not in index:
                raise AssertionError("marked-child covariance changed readability")
            add_equality(
                rows, index[key], index[target_key], "child_covariance"
            )

    # Covariance across parent record branches.
    for parent in parents:
        parent_mask = parent["parent_mask"]
        for automorphism_row in parent["automorphism_rows"]:
            automorphism = tuple(automorphism_row["vertex_permutation"])
            extended = automorphism + (4,)
            for key in variables:
                if key[0] != parent_mask:
                    continue
                _mask, completion, first_support, second_support = key
                target_key = (
                    parent_mask,
                    automorphism[completion],
                    census.apply_automorphism_to_set(
                        first_support, automorphism
                    ),
                    transform_subset(second_support, extended, 5),
                )
                if target_key not in index:
                    raise AssertionError("parent covariance changed readability")
                add_equality(
                    rows, index[key], index[target_key], "parent_covariance"
                )
    return rows


def baseline_probabilities(parents, history_data, baseline):
    first = {}
    second = {}
    for parent in parents:
        mask = parent["parent_mask"]
        if baseline["kind"] == "uniform":
            probabilities = uniform_probabilities(mask, 4)
        else:
            probabilities = csg_probabilities(
                mask, 4, baseline["couplings"]
            )
        for ideal, value in probabilities.items():
            first[(mask, ideal)] = value
    for history_key, data in history_data.items():
        child = data["child_mask"]
        if baseline["kind"] == "uniform":
            probabilities = uniform_probabilities(child, 5)
        else:
            probabilities = csg_probabilities(
                child, 5, baseline["couplings"]
            )
        for ideal, value in probabilities.items():
            second[history_key + (ideal,)] = value
    return first, second


def exchange_rows(parents, index, history_data, first_g, baseline):
    first_p, second_p = baseline_probabilities(
        parents, history_data, baseline
    )
    rows = []
    exchanged = set()
    nonzero_rhs = 0
    for history_key, data in history_data.items():
        parent_mask, completion, first_support = history_key
        for second_support in data["second_ideals"]:
            # If the first newborn lies in the second precursor, the births
            # are causally ordered and have no reverse natural labeling.
            if (second_support >> 4) & 1:
                continue
            reverse_first = second_support
            reverse_second = first_support
            reverse_history = (
                parent_mask, completion, reverse_first
            )
            reverse_key = reverse_history + (reverse_second,)
            forward_key = history_key + (second_support,)
            pair = tuple(sorted((forward_key, reverse_key)))
            if pair in exchanged:
                continue
            exchanged.add(pair)
            coefficients = {}
            if forward_key in index:
                coefficients[index[forward_key]] = (
                    coefficients.get(index[forward_key], Fraction(0))
                    + 1 / second_p[forward_key]
                )
            if reverse_key in index:
                coefficients[index[reverse_key]] = (
                    coefficients.get(index[reverse_key], Fraction(0))
                    - 1 / second_p[reverse_key]
                )
            forward_r1 = (
                first_g[history_key]
                / first_p[(parent_mask, first_support)]
            )
            reverse_r1 = (
                first_g[reverse_history]
                / first_p[(parent_mask, reverse_first)]
            )
            rhs = reverse_r1 - forward_r1
            nonzero_rhs += int(rhs != 0)
            rows.append((coefficients, rhs, "spacelike_exchange"))
    return rows, {
        "exchange_diamond_count": len(rows),
        "exchange_rows_with_nonzero_first_step_mismatch": nonzero_rhs,
    }


def direct_unread_certificates(parents, index, history_data, first_g,
                               baseline):
    """Find exchange diamonds whose two second responses vanish by locality."""
    first_p, _second_p = baseline_probabilities(
        parents, history_data, baseline
    )
    certificates = []
    for parent in parents:
        parent_mask = parent["parent_mask"]
        supports = tuple(
            ideal for ideal, _ in transition_ideals(parent_mask, 4)
        )
        for completion in parent["cycle_completers"]:
            for left_index, left in enumerate(supports):
                for right in supports[left_index + 1:]:
                    forward = (parent_mask, completion, left, right)
                    reverse = (parent_mask, completion, right, left)
                    if forward in index or reverse in index:
                        continue
                    left_response = (
                        first_g[(parent_mask, completion, left)]
                        / first_p[(parent_mask, left)]
                    )
                    right_response = (
                        first_g[(parent_mask, completion, right)]
                        / first_p[(parent_mask, right)]
                    )
                    if left_response == right_response:
                        continue
                    certificates.append({
                        "parent_mask": parent_mask,
                        "completion_location": completion,
                        "first_support_pair": (left, right),
                        "left_first_coefficient": str(
                            first_g[(parent_mask, completion, left)]
                        ),
                        "right_first_coefficient": str(
                            first_g[(parent_mask, completion, right)]
                        ),
                        "left_relative_response": str(left_response),
                        "right_relative_response": str(right_response),
                        "both_second_order_responses_forbidden_by_locality": True,
                    })
    return certificates


def baseline_specs():
    return (
        {"name": "uniform_support_control", "kind": "uniform"},
        {
            "name": "transitive_percolation_t_1_over_2",
            "kind": "csg",
            "couplings": tuple(Fraction(1, 2) ** k for k in range(6)),
        },
        {
            "name": "transitive_percolation_t_1",
            "kind": "csg",
            "couplings": tuple(Fraction(1) for _k in range(6)),
        },
        {
            "name": "transitive_percolation_t_2",
            "kind": "csg",
            "couplings": tuple(Fraction(2) ** k for k in range(6)),
        },
        {
            "name": "generic_positive_1_2_3_5_7_11",
            "kind": "csg",
            "couplings": tuple(map(Fraction, (1, 2, 3, 5, 7, 11))),
        },
        {
            "name": "generic_positive_3_1_4_1_5_9",
            "kind": "csg",
            "couplings": tuple(map(Fraction, (3, 1, 4, 1, 5, 9))),
        },
    )


def serializable_baseline(spec):
    result = {"name": spec["name"], "kind": spec["kind"]}
    if "couplings" in spec:
        result["couplings"] = tuple(
            str(value) for value in spec["couplings"]
        )
    return result


def main():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parents = source["stage4"]["cyclic_parent_rows"]
    variables, index, _metadata, history_data, _parent_by_mask = (
        build_variables(parents)
    )
    first_g = first_coefficients(parents)
    base_rows = homogeneous_rows(
        parents, variables, index, history_data
    )
    base_rank, base_augmented = exact_ranks(base_rows, len(variables))
    if base_rank != base_augmented:
        raise AssertionError("homogeneous constraints became inconsistent")

    baseline_rows = []
    for baseline in baseline_specs():
        exchange, exchange_summary = exchange_rows(
            parents, index, history_data, first_g, baseline
        )
        all_rows = base_rows + exchange
        rank, augmented = exact_ranks(all_rows, len(variables))
        homogeneous_exchange = [
            (coefficients, Fraction(0), kind)
            for coefficients, _rhs, kind in exchange
        ]
        homogeneous_rank, _ = exact_ranks(
            base_rows + homogeneous_exchange, len(variables)
        )
        direct_certificates = direct_unread_certificates(
            parents, index, history_data, first_g, baseline
        )
        parent_blocks = []
        for parent in parents:
            parent_mask = parent["parent_mask"]
            parent_variables = tuple(
                key for key in variables if key[0] == parent_mask
            )
            parent_history = {
                key: value for key, value in history_data.items()
                if key[0] == parent_mask
            }
            parent_base = homogeneous_rows(
                (parent,), parent_variables, index, parent_history
            )
            parent_exchange, _ = exchange_rows(
                (parent,), index, parent_history, first_g, baseline
            )
            parent_rank, parent_augmented = exact_ranks(
                parent_base + parent_exchange, len(variables)
            )
            parent_blocks.append({
                "parent_mask": parent_mask,
                "variable_count": len(parent_variables),
                "coefficient_rank": parent_rank,
                "augmented_rank": parent_augmented,
                "nonzero_stage4_direction_extends": (
                    parent_rank == parent_augmented
                ),
            })
        baseline_rows.append({
            **serializable_baseline(baseline),
            **exchange_summary,
            "coefficient_rank": rank,
            "augmented_rank": augmented,
            "nonzero_stage4_direction_extends": rank == augmented,
            "homogeneous_sewn_nullity": (
                len(variables) - homogeneous_rank
            ),
            "affine_extension_dimension_if_consistent": (
                len(variables) - rank if rank == augmented else None
            ),
            "parent_blocks": parent_blocks,
            "direct_unread_exchange_certificates": direct_certificates,
        })

    family_counts = {
        kind: sum(row[2] == kind for row in base_rows)
        for kind in (
            "completeness", "child_covariance", "parent_covariance"
        )
    }
    readability_table = []
    for history_key, data in sorted(history_data.items()):
        readable = tuple(
            second for second in data["second_ideals"]
            if history_key + (second,) in index
        )
        readability_table.append({
            "parent_mask": history_key[0],
            "completion_location": history_key[1],
            "first_support": history_key[2],
            "all_second_support_count": len(data["second_ideals"]),
            "readable_second_supports": readable,
        })
    all_extend = all(
        row["nonzero_stage4_direction_extends"] for row in baseline_rows
    )
    none_extend = all(
        not row["nonzero_stage4_direction_extends"]
        for row in baseline_rows
    )
    k22_extends = all(
        next(item for item in row["parent_blocks"]
             if item["parent_mask"] == 204)[
                 "nonzero_stage4_direction_extends"
             ]
        for row in baseline_rows
    )
    diamond_extends = all(
        next(item for item in row["parent_blocks"]
             if item["parent_mask"] == 2190)[
                 "nonzero_stage4_direction_extends"
             ]
        for row in baseline_rows
    )
    decision = {
        "marked_two_birth_variable_count": len(variables),
        "first_history_count": len(history_data),
        "locality_implemented_by_omitting_unread_coefficients": True,
        "exact_automorphism_covariance_imposed": True,
        "all_spacelike_birth_exchange_diamonds_imposed": True,
        "nonzero_stage4_direction_extends_for_every_tested_baseline": all_extend,
        "nonzero_stage4_direction_extends_for_no_tested_baseline": none_extend,
        "zero_feedback_control_remains_consistent": all(
            row["homogeneous_sewn_nullity"] >= 0 for row in baseline_rows
        ),
        "global_sewing_selects_a_unique_nonzero_ray": any(
            row["nonzero_stage4_direction_extends"]
            and row["affine_extension_dimension_if_consistent"] == 0
            for row in baseline_rows
        ),
        "current_compensated_cycle_backreaction_survives_two_birth_sewing": all_extend,
        "K22_nonzero_direction_survives_all_tested_baselines": k22_extends,
        "diamond_nonzero_direction_survives_all_tested_baselines": diamond_extends,
        "diamond_has_baseline_independent_unread_exchange_certificate": all(
            any(item["parent_mask"] == 2190
                for item in row["direct_unread_exchange_certificates"])
            for row in baseline_rows
        ),
        "causal_orientation_must_distinguish_feedback_laws": bool(
            k22_extends and not diamond_extends
        ),
    }
    output = {
        "experiment": (
            "global two-birth sewing of completion-location compensated-cycle feedback"
        ),
        "linearized_effect": "F_e=p_e I+epsilon g_e A",
        "spacelike_sewing_equation": (
            "g_first/p_first + g_second/p_second = g'_first/p'_first + g'_second/p'_second"
        ),
        "constraint_counts_before_exchange": family_counts,
        "homogeneous_pre_exchange_rank": base_rank,
        "second_step_readability_table": readability_table,
        "baseline_rows": baseline_rows,
        "decision": decision,
        "interpretation_rule": (
            "rank(A)=rank([A|b]) means the nonzero stage-four direction has a globally sewn second-step extension; a rank gap means only epsilon=0 can satisfy the tested linearized exchange system"
        ),
        "premortem": {
            "1_analytical_test_first": {
                "status": "CLEAN",
                "note": "the gate is a finite exact affine linear system",
            },
            "2_observable_well_defined": {
                "status": "CLEAN",
                "note": "relative response g/p is the baseline-independent quantity that adds along a cylinder once a positive CSG baseline is fixed",
            },
            "3_smuggled_assumptions": {
                "status": "CLEAN_WITH_BASELINE_SCAN",
                "note": "uniform support is only a control; three transitive-percolation and two generic positive CSG laws are audited separately",
            },
            "4_physical_vs_artifact": {
                "status": "CLEAN",
                "note": "both natural orders of every incomparable birth pair and all exact marked automorphisms are imposed",
            },
            "5_effect_size": {
                "status": "CLEAN",
                "note": "consistency and nullity are exact ranks over two prime fields",
            },
            "6_simplest_alternative": {
                "status": "CLEAN",
                "note": "the zero-feedback solution is retained as the explicit homogeneous control",
            },
            "7_falsifiability": {
                "status": "CLEAN",
                "note": "equal coefficient and augmented ranks would demonstrate a sewn nonzero extension",
            },
        },
    }
    path = HERE / "completion_location_two_birth_sewing_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")

    print("variables / first histories", len(variables), len(history_data))
    print("base constraint counts", family_counts, "rank", base_rank)
    print("diamond readable supports", tuple(
        (row["first_support"], row["all_second_support_count"],
         row["readable_second_supports"])
        for row in readability_table if row["parent_mask"] == 2190
    ))
    for row in baseline_rows:
        print(row["name"], "rank/aug", row["coefficient_rank"],
              row["augmented_rank"], "extends",
              row["nonzero_stage4_direction_extends"], "homogeneous nullity",
              row["homogeneous_sewn_nullity"], "parents",
              tuple((item["parent_mask"], item["coefficient_rank"],
                     item["augmented_rank"])
                    for item in row["parent_blocks"]))
    print(json.dumps(decision, indent=2))
    print("saved", path)


if __name__ == "__main__":
    main()
