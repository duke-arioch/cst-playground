"""Exact Bell-family classification for the both-read diamond Weyl mode.

Bell locality assigns an unnormalized response potential f to the intrinsic
read class of a birth, not to the ambient parent in which it occurs.  For a
positive scalar baseline p and one commuting Hermitian archive mode H, use

    W_s = w_s (I + epsilon f_s H),
    E_s = W_s / sum_t W_t.

This form is exactly ratio-Bell-causal.  A normalized effect is scalar on an
outcome that cannot read H precisely when

    f_s = sum_t p_t f_t.

We solve those read-locality equations on all intrinsic precursor classes of
the rooted K2,2 archive through seven-event parents.  The universal constant
f is a pure normalization gauge, so physical backreaction exists only if the
nullity exceeds one.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path

import sympy as sp

import completion_location_harmonic_generator_gate as harmonic
import completion_location_three_birth_functorial_gate as three_birth
import completion_location_transaction_law_gate as transaction
import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth
import stage4_to5_cycle_support_orbit_census as census

import higher_order_joint_read_pair_census as pair_census


HERE = Path(__file__).resolve().parent
PARENT_MASK = pair_census.PARENT_MASK
OLD_COUNT = pair_census.OLD_COUNT
MAX_PARENT_STAGE = 7
PRIMES = (1_000_000_007, 1_000_000_009)


def core_transition(mask, vertex_count, support):
    """Delete new spectators while retaining the old archive as background."""
    selected_new = tuple(
        vertex for vertex in range(OLD_COUNT, vertex_count)
        if (support >> vertex) & 1
    )
    selected = tuple(range(OLD_COUNT)) + selected_new
    remap = {vertex: index for index, vertex in enumerate(selected)}
    core_count = len(selected)
    core_mask = 0
    for source in selected:
        for target in selected:
            if harmonic.relation(mask, vertex_count, source, target):
                core_mask |= 1 << (
                    remap[source] * core_count + remap[target]
                )
    core_support = 0
    for old in range(OLD_COUNT):
        if (support >> old) & 1:
            core_support |= 1 << old
    for index in range(OLD_COUNT, core_count):
        core_support |= 1 << index
    return core_mask, core_count, core_support


def read_class(mask, vertex_count, support, old_edges, old_cycle,
               old_automorphisms):
    core_mask, core_count, core_support = core_transition(
        mask, vertex_count, support
    )
    selected_new = tuple(
        vertex for vertex in range(OLD_COUNT, vertex_count)
        if (support >> vertex) & 1
    )
    selected = tuple(range(OLD_COUNT)) + selected_new
    remap = {vertex: index for index, vertex in enumerate(selected)}
    boundary_counts = [0] * core_count
    for source, target in census.hasse_edges(mask, vertex_count):
        if ((support >> source) & 1) and not ((support >> target) & 1):
            boundary_counts[remap[source]] += 1

    # The boundary incidence profile is part of the register-aware read
    # class.  An outside event linked to a read vertex changes its stored
    # charge and is therefore not a Bell spectator, even if it is absent from
    # the order-theoretic precursor.
    new_vertices = tuple(range(OLD_COUNT, core_count))
    signature = None
    for old_permutation in old_automorphisms:
        for new_order in itertools.permutations(new_vertices):
            permutation = old_permutation + new_order
            relation = [0] * (core_count * core_count)
            transformed_support = 0
            transformed_boundary = [0] * core_count
            for source in range(core_count):
                if (core_support >> source) & 1:
                    transformed_support |= 1 << permutation[source]
                transformed_boundary[permutation[source]] = boundary_counts[source]
                for target in range(core_count):
                    if harmonic.relation(
                        core_mask, core_count, source, target
                    ):
                        relation[
                            permutation[source] * core_count
                            + permutation[target]
                        ] = 1
            value = (
                tuple(relation),
                harmonic.transformed_cycle_line(
                    old_edges, old_cycle, permutation, core_count
                ),
                transformed_support,
                tuple(transformed_boundary),
            )
            if signature is None or value < signature:
                signature = value
    return signature, core_count, core_mask, core_support


def modular_rank(rows, variables, prime):
    index = {key: position for position, key in enumerate(variables)}
    pivots = {}
    for coefficients in rows:
        row = {}
        for key, value in coefficients.items():
            residue = (
                value.numerator
                * pow(value.denominator % prime, prime - 2, prime)
            ) % prime
            if residue:
                row[index[key]] = residue
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime - 2, prime)
                row = {
                    column: value * inverse % prime
                    for column, value in row.items()
                    if value * inverse % prime
                }
                pivots[pivot] = row
                break
            factor = row[pivot]
            base = pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0) - factor * value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    return len(pivots)


def modular_nullspace(rows, variables, prime):
    index = {key: position for position, key in enumerate(variables)}
    pivots = {}
    for coefficients in rows:
        row = {}
        for key, value in coefficients.items():
            residue = (
                value.numerator
                * pow(value.denominator % prime, prime - 2, prime)
            ) % prime
            if residue:
                row[index[key]] = residue
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime - 2, prime)
                row = {
                    column: value * inverse % prime
                    for column, value in row.items()
                    if value * inverse % prime
                }
                pivots[pivot] = row
                break
            factor = row[pivot]
            base = pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0) - factor * value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    free = tuple(
        column for column in range(len(variables)) if column not in pivots
    )
    vectors = []
    for free_column in free:
        vector = {free_column: 1}
        for pivot in sorted(pivots, reverse=True):
            row = pivots[pivot]
            value = -sum(
                coefficient * vector.get(column, 0)
                for column, coefficient in row.items() if column != pivot
            ) % prime
            if value:
                vector[pivot] = value
        vectors.append(vector)
    return tuple(vectors), len(pivots)


def build_graph():
    parent = pair_census.source_parent()
    old_edges = census.hasse_edges(PARENT_MASK, OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, OLD_COUNT)[0]
    old_automorphisms = harmonic.archive_automorphisms(
        PARENT_MASK, old_edges, old_cycle
    )
    previous = harmonic.MAX_PARENT_STAGE
    harmonic.MAX_PARENT_STAGE = MAX_PARENT_STAGE
    try:
        graph = harmonic.build_marked_state_graph(
            parent, old_edges, old_cycle
        )
    finally:
        harmonic.MAX_PARENT_STAGE = previous
    return parent, old_edges, old_cycle, old_automorphisms, graph


def unordered_parents(graph, old_edges, old_cycle, old_automorphisms):
    result = defaultdict(dict)
    for stage in range(OLD_COUNT, MAX_PARENT_STAGE + 1):
        for marked in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][marked]
            signature = pair_census.joint_signature(
                mask, vertex_count, old_edges, old_cycle, old_automorphisms
            )
            result[stage].setdefault(signature, (mask, vertex_count))
    return result


def occurrence_ledger(parents, parent, old_edges, old_cycle,
                      old_automorphisms):
    completions = tuple(parent["cycle_completers"])
    ledgers = defaultdict(list)
    class_patterns = defaultdict(set)
    class_minimum_stage = {}
    class_core_stage = {}
    same_stage_nonfull_both = []
    for stage, representatives in parents.items():
        for parent_signature, (mask, vertex_count) in representatives.items():
            outcomes = []
            for support, maxima in sewing.transition_ideals(mask, vertex_count):
                key, core_count, core_mask, core_support = read_class(
                    mask, vertex_count, support, old_edges, old_cycle,
                    old_automorphisms,
                )
                mechanism = pair_census.joint_read_mechanism(
                    mask, vertex_count, support, old_edges, old_cycle,
                    completions,
                )
                # Completion locations are unordered in this quotient.  A
                # one-record read may appear as (1,0) or (0,1) under exchange;
                # its invariant pattern is therefore the sorted Boolean pair.
                pattern = tuple(sorted(mechanism["reads"]))
                class_patterns[key].add(pattern)
                class_minimum_stage[key] = min(
                    stage, class_minimum_stage.get(key, stage)
                )
                class_core_stage[key] = core_count
                full_parent = support == (1 << vertex_count) - 1
                if (mechanism["both_readable"] and core_count == stage
                        and not full_parent):
                    same_stage_nonfull_both.append({
                        "stage": stage,
                        "parent_mask": mask,
                        "support": support,
                        "core_mask": core_mask,
                        "core_support": core_support,
                    })
                outcomes.append({
                    "class": key,
                    "support": support,
                    "maximal_count": len(maxima),
                    "both_readable": mechanism["both_readable"],
                    "read_pattern": pattern,
                    "core_stage": core_count,
                    "full_parent": full_parent,
                })
            ledgers[stage].append({
                "parent_signature": parent_signature,
                "parent_mask": mask,
                "vertex_count": vertex_count,
                "outcomes": tuple(outcomes),
            })
    inconsistent = {
        key: patterns for key, patterns in class_patterns.items()
        if len(patterns) != 1
    }
    if inconsistent:
        raise AssertionError(
            "intrinsic read class did not determine its read pattern"
        )
    return {
        "parents": ledgers,
        "class_patterns": class_patterns,
        "class_minimum_stage": class_minimum_stage,
        "class_core_stage": class_core_stage,
        "same_stage_nonfull_both": same_stage_nonfull_both,
    }


def locality_rows(parent_rows, baseline):
    rows = []
    variables = set()
    row_counts = defaultdict(int)
    for stage, parents in parent_rows.items():
        for parent in parents:
            probabilities = harmonic.probabilities(
                parent["parent_mask"], parent["vertex_count"], baseline
            )
            mean = defaultdict(Fraction)
            for outcome in parent["outcomes"]:
                mean[outcome["class"]] += probabilities[outcome["support"]]
                variables.add(outcome["class"])
            for outcome in parent["outcomes"]:
                if outcome["both_readable"]:
                    continue
                coefficients = defaultdict(Fraction)
                coefficients[outcome["class"]] += Fraction(1)
                for key, value in mean.items():
                    coefficients[key] -= value
                coefficients = {
                    key: value for key, value in coefficients.items() if value
                }
                if coefficients:
                    rows.append((stage, coefficients))
                    row_counts[stage] += 1
    return rows, variables, row_counts


def rank_census(ledger, baselines):
    per_baseline_rows = []
    for baseline in baselines:
        rows, variables, counts = locality_rows(ledger["parents"], baseline)
        per_baseline_rows.append((baseline, rows, variables, counts))

    output = []
    for horizon in range(OLD_COUNT, MAX_PARENT_STAGE + 1):
        variables = set()
        universal_rows = []
        baseline_results = []
        for baseline, rows, baseline_variables, _counts in per_baseline_rows:
            active_rows = [row for stage, row in rows if stage <= horizon]
            active_variables = {
                outcome["class"]
                for stage, parents in ledger["parents"].items()
                if stage <= horizon
                for parent in parents for outcome in parent["outcomes"]
            }
            variables.update(active_variables)
            ordered = tuple(sorted(active_variables, key=repr))
            ranks = tuple(
                modular_rank(active_rows, ordered, prime) for prime in PRIMES
            )
            nullities = tuple(len(ordered) - rank for rank in ranks)
            baseline_results.append({
                **sewing.serializable_baseline(baseline),
                "variable_count": len(ordered),
                "equation_count": len(active_rows),
                "modular_ranks": ranks,
                "nullities": nullities,
                "physical_nullities_after_constant_gauge": tuple(
                    value - 1 for value in nullities
                ),
            })
            universal_rows.extend(active_rows)
        ordered = tuple(sorted(variables, key=repr))
        ranks = tuple(
            modular_rank(universal_rows, ordered, prime) for prime in PRIMES
        )
        nullities = tuple(len(ordered) - rank for rank in ranks)
        output.append({
            "horizon": horizon,
            "variable_count": len(ordered),
            "stacked_equation_count": len(universal_rows),
            "stacked_modular_ranks": ranks,
            "stacked_nullities": nullities,
            "stacked_physical_nullities_after_constant_gauge": tuple(
                value - 1 for value in nullities
            ),
            "baseline_results": baseline_results,
        })
    return output, per_baseline_rows


def root_ablation(ledger, per_baseline_rows):
    variables = {
        outcome["class"]
        for parents in ledger["parents"].values()
        for parent in parents for outcome in parent["outcomes"]
    }
    ordered = tuple(sorted(variables, key=repr))
    rows = [
        coefficients
        for _baseline, baseline_rows, _variables, _counts in per_baseline_rows
        for stage, coefficients in baseline_rows if stage > OLD_COUNT
    ]
    ranks = tuple(modular_rank(rows, ordered, prime) for prime in PRIMES)
    nullities = tuple(len(ordered) - rank for rank in ranks)
    return {
        "root_locality_rows_removed": True,
        "variable_count": len(ordered),
        "equation_count": len(rows),
        "modular_ranks": ranks,
        "nullities": nullities,
        "physical_nullities_after_constant_gauge": tuple(
            value - 1 for value in nullities
        ),
    }


def exact_stage_six_direction(ledger, per_baseline_rows):
    horizon = 6
    variables = {
        outcome["class"]
        for stage, parents in ledger["parents"].items() if stage <= horizon
        for parent in parents for outcome in parent["outcomes"]
    }
    ordered = tuple(sorted(variables, key=repr))
    index = {key: column for column, key in enumerate(ordered)}
    rows = [
        coefficients
        for _baseline, baseline_rows, _variables, _counts in per_baseline_rows
        for stage, coefficients in baseline_rows if stage <= horizon
    ]
    # The constant vector is normalization gauge.  Pin one root class to zero.
    reference = next(
        key for key in ordered
        if ledger["class_minimum_stage"][key] == OLD_COUNT
    )
    rows.append({reference: Fraction(1)})
    entries = {}
    for row_index, coefficients in enumerate(rows):
        for key, value in coefficients.items():
            entries[(row_index, index[key])] = sp.Rational(
                value.numerator, value.denominator
            )
    matrix = sp.SparseMatrix(len(rows), len(ordered), entries)
    nullspace = matrix.nullspace()
    if len(nullspace) != 1:
        raise AssertionError(
            f"expected one physical stage-six direction, found {len(nullspace)}"
        )
    raw = tuple(
        Fraction(int(value.p), int(value.q)) for value in nullspace[0]
    )
    denominator = 1
    for value in raw:
        denominator = math.lcm(denominator, value.denominator)
    integers = [int(value * denominator) for value in raw]
    divisor = 0
    for value in integers:
        divisor = math.gcd(divisor, abs(value))
    integers = [value // divisor for value in integers]
    first = next(value for value in integers if value)
    if first < 0:
        integers = [-value for value in integers]
    maximum = max(abs(value) for value in integers)
    normalized = {
        key: Fraction(value, maximum)
        for key, value in zip(ordered, integers)
    }

    active_classes = []
    for key, value in normalized.items():
        if not value:
            continue
        signature = key
        relation, _cycle, support, boundary = signature
        core_count = int(math.isqrt(len(relation)))
        occurrences = []
        for stage, parents in ledger["parents"].items():
            if stage > horizon:
                continue
            for parent in parents:
                for outcome in parent["outcomes"]:
                    if outcome["class"] == key:
                        occurrences.append({
                            "stage": stage,
                            "parent_mask": parent["parent_mask"],
                            "support": outcome["support"],
                            "full_parent": outcome["full_parent"],
                            "both_readable": outcome["both_readable"],
                        })
        active_classes.append({
            "coefficient": str(value),
            "core_stage": core_count,
            "support_size": support.bit_count(),
            "old_support_size": (support & ((1 << OLD_COUNT) - 1)).bit_count(),
            "boundary_incidence_counts": boundary,
            "boundary_incidence_total": sum(boundary),
            "read_pattern": next(iter(ledger["class_patterns"][key])),
            "occurrence_count_through_stage_6": len(occurrences),
            "sample_occurrences": occurrences[:8],
        })

    response_rows = []
    uniform = next(
        baseline for baseline, _rows, _variables, _counts in per_baseline_rows
        if baseline["kind"] == "uniform"
    )
    for parent in ledger["parents"][horizon]:
        probabilities = harmonic.probabilities(
            parent["parent_mask"], horizon, uniform
        )
        mean = sum(
            probabilities[outcome["support"]]
            * normalized[outcome["class"]]
            for outcome in parent["outcomes"]
        )
        responses = [
            (outcome, normalized[outcome["class"]] - mean)
            for outcome in parent["outcomes"]
        ]
        nonzero = [(outcome, value) for outcome, value in responses if value]
        if nonzero:
            response_rows.append({
                "parent_mask": parent["parent_mask"],
                "mean_potential": str(mean),
                "nonzero_response_count": len(nonzero),
                "responses": [
                    {
                        "support": outcome["support"],
                        "relative_response": str(value),
                        "both_readable": outcome["both_readable"],
                        "full_parent": outcome["full_parent"],
                    }
                    for outcome, value in nonzero
                ],
            })

    coefficient_values = sorted(set(integers))
    serializable = {
        "horizon": horizon,
        "variable_count": len(ordered),
        "equation_count_including_gauge_fix": len(rows),
        "exact_physical_direction_dimension": len(nullspace),
        "integer_coefficient_value_set": coefficient_values,
        "maximum_absolute_integer_coefficient": maximum,
        "active_class_count": len(active_classes),
        "active_classes": active_classes,
        "uniform_baseline_responding_parent_count": len(response_rows),
        "uniform_baseline_response_rows": response_rows,
        "strict_positive_epsilon_control": str(Fraction(1, 2)),
        "strict_positive_factor_lower_bound": str(Fraction(1, 2)),
    }
    return serializable, normalized


def state_mean_potential(mask, vertex_count, baseline, potential,
                         old_edges, old_cycle, old_automorphisms):
    probabilities = harmonic.probabilities(mask, vertex_count, baseline)
    return sum(
        probabilities[support]
        * potential[read_class(
            mask, vertex_count, support, old_edges, old_cycle,
            old_automorphisms,
        )[0]]
        for support, _maxima in sewing.transition_ideals(mask, vertex_count)
    )


def elementary_three(values):
    a, b, c = values
    return (a + b + c, a*b + a*c + b*c, a*b*c)


def stage_six_sewing_audit(ledger, baselines, potential, old_edges,
                           old_cycle, old_automorphisms, base_stages=None):
    if base_stages is None:
        base_stages = (OLD_COUNT, OLD_COUNT + 1)
    comparisons = 0
    violation_count = 0
    first_witness = None
    maximum_numerator = 0
    for stage in base_stages:
        for parent in ledger["parents"][stage]:
            mask = parent["parent_mask"]
            ideals = tuple(
                support for support, _maxima
                in sewing.transition_ideals(mask, stage)
            )
            class_at_parent = {
                support: read_class(
                    mask, stage, support, old_edges, old_cycle,
                    old_automorphisms,
                )[0]
                for support in ideals
            }
            for left_index, support_a in enumerate(ideals):
                for support_b in ideals[left_index + 1:]:
                    child_a = growth.child_mask(mask, stage, support_a)
                    child_b = growth.child_mask(mask, stage, support_b)
                    class_b_after_a = read_class(
                        child_a, stage + 1, support_b, old_edges,
                        old_cycle, old_automorphisms,
                    )[0]
                    class_a_after_b = read_class(
                        child_b, stage + 1, support_a, old_edges,
                        old_cycle, old_automorphisms,
                    )[0]
                    f_a = potential[class_at_parent[support_a]]
                    f_b = potential[class_at_parent[support_b]]
                    f_ba = potential[class_b_after_a]
                    f_ab = potential[class_a_after_b]
                    for baseline in baselines:
                        mean_a = state_mean_potential(
                            child_a, stage + 1, baseline, potential,
                            old_edges, old_cycle, old_automorphisms,
                        )
                        mean_b = state_mean_potential(
                            child_b, stage + 1, baseline, potential,
                            old_edges, old_cycle, old_automorphisms,
                        )
                        left = elementary_three((f_a, f_ba, mean_b))
                        right = elementary_three((f_b, f_ab, mean_a))
                        residual = tuple(a - b for a, b in zip(left, right))
                        comparisons += 1
                        if any(residual):
                            violation_count += 1
                            maximum_numerator = max(
                                maximum_numerator,
                                *(abs(value.numerator) for value in residual),
                            )
                            if first_witness is None:
                                first_witness = {
                                    "base_stage": stage,
                                    "parent_mask": mask,
                                    "support_A": support_a,
                                    "support_B": support_b,
                                    **sewing.serializable_baseline(baseline),
                                    "f_A": str(f_a),
                                    "f_B": str(f_b),
                                    "f_B_after_A": str(f_ba),
                                    "f_A_after_B": str(f_ab),
                                    "mean_after_A": str(mean_a),
                                    "mean_after_B": str(mean_b),
                                    "polynomial_residual_coefficients": tuple(
                                        str(value) for value in residual
                                    ),
                                }
    return {
        "spacelike_two_birth_comparison_count": comparisons,
        "exact_polynomial_violation_count": violation_count,
        "maximum_residual_numerator": maximum_numerator,
        "first_witness": first_witness,
        "unique_stage_six_direction_passes_sequential_sewing": (
            violation_count == 0
        ),
    }


def baseline_selected_stage_five_directions(ledger, per_baseline_rows,
                                            sewing_rows, old_edges,
                                            old_cycle, old_automorphisms):
    horizon = 5
    variables = {
        outcome["class"]
        for stage, parents in ledger["parents"].items() if stage <= horizon
        for parent in parents for outcome in parent["outcomes"]
    }
    ordered = tuple(sorted(variables, key=repr))
    index = {key: column for column, key in enumerate(ordered)}
    reference = next(
        key for key in ordered
        if ledger["class_minimum_stage"][key] == OLD_COUNT
    )
    output = []
    potentials = []
    for baseline_index, (
        baseline, baseline_rows, _variables, _counts
    ) in enumerate(per_baseline_rows):
        equations = [
            coefficients for stage, coefficients in baseline_rows
            if stage <= horizon
        ] + [
            coefficients
            for stage, row_baseline_index, coefficients in sewing_rows
            if stage <= horizon and row_baseline_index == baseline_index
        ]
        equations.append({reference: Fraction(1)})
        entries = {}
        for row_index, coefficients in enumerate(equations):
            for key, value in coefficients.items():
                entries[(row_index, index[key])] = sp.Rational(
                    value.numerator, value.denominator
                )
        nullspace = sp.SparseMatrix(
            len(equations), len(ordered), entries
        ).nullspace()
        if len(nullspace) != 1:
            raise AssertionError(
                f"expected one stage-five direction for {baseline['name']}"
            )
        raw = tuple(
            Fraction(int(value.p), int(value.q)) for value in nullspace[0]
        )
        denominator = 1
        for value in raw:
            denominator = math.lcm(denominator, value.denominator)
        integers = [int(value * denominator) for value in raw]
        divisor = 0
        for value in integers:
            divisor = math.gcd(divisor, abs(value))
        integers = [value // divisor for value in integers]
        first = next(value for value in integers if value)
        if first < 0:
            integers = [-value for value in integers]
        maximum = max(abs(value) for value in integers)
        potential = {
            key: Fraction(value, maximum)
            for key, value in zip(ordered, integers)
        }
        active = []
        for key, value in potential.items():
            if not value:
                continue
            relation, _cycle, support, boundary = key
            active.append({
                "coefficient": str(value),
                "core_stage": int(math.isqrt(len(relation))),
                "support_size": support.bit_count(),
                "old_support_size": (
                    support & ((1 << OLD_COUNT) - 1)
                ).bit_count(),
                "boundary_incidence_total": sum(boundary),
                "read_pattern": next(iter(ledger["class_patterns"][key])),
            })
        polynomial = stage_six_sewing_audit(
            ledger, (baseline,), potential, old_edges, old_cycle,
            old_automorphisms, base_stages=(OLD_COUNT,),
        )
        output.append({
            **sewing.serializable_baseline(baseline),
            "active_class_count": len(active),
            "integer_coefficient_value_set": sorted(set(integers)),
            "maximum_absolute_integer_coefficient": maximum,
            "active_classes": active,
            "exact_polynomial_sewing_audit": polynomial,
        })
        potentials.append(potential)
    return output, tuple(potentials)


def modular_augmented_rank(rows, variables, prime):
    rhs_key = ("__augmented_rhs__",)
    augmented_variables = tuple(variables) + (rhs_key,)
    augmented_rows = []
    for coefficients, rhs in rows:
        row = dict(coefficients)
        if rhs:
            row[rhs_key] = -rhs
        augmented_rows.append(row)
    return modular_rank(augmented_rows, augmented_variables, prime)


def stage_five_extension_gate(ledger, per_baseline_rows, sewing_rows,
                              potentials):
    results = []
    for baseline_index, (
        baseline, baseline_rows, _variables, _counts
    ) in enumerate(per_baseline_rows):
        fixed = potentials[baseline_index]
        horizons = []
        for horizon in (6, 7):
            variables = {
                outcome["class"]
                for stage, parents in ledger["parents"].items()
                if stage <= horizon
                for parent in parents for outcome in parent["outcomes"]
            }
            ordered = tuple(sorted(variables, key=repr))
            homogeneous = [
                coefficients for stage, coefficients in baseline_rows
                if stage <= horizon
            ] + [
                coefficients
                for stage, row_baseline_index, coefficients in sewing_rows
                if stage <= horizon and row_baseline_index == baseline_index
            ]
            rows = [(coefficients, Fraction(0)) for coefficients in homogeneous]
            rows.extend(
                ({key: Fraction(1)}, value) for key, value in fixed.items()
            )
            coefficient_rows = [coefficients for coefficients, _rhs in rows]
            coefficient_ranks = tuple(
                modular_rank(coefficient_rows, ordered, prime)
                for prime in PRIMES
            )
            augmented_ranks = tuple(
                modular_augmented_rank(rows, ordered, prime)
                for prime in PRIMES
            )
            consistent = coefficient_ranks == augmented_ranks
            horizons.append({
                "horizon": horizon,
                "variable_count": len(ordered),
                "coefficient_ranks": coefficient_ranks,
                "augmented_ranks": augmented_ranks,
                "consistent": consistent,
                "extension_dimensions": tuple(
                    len(ordered) - rank for rank in coefficient_ranks
                ) if consistent else None,
            })
        results.append({
            **sewing.serializable_baseline(baseline),
            "horizons": horizons,
            "extends_through_stage_7": all(
                row["consistent"] for row in horizons
            ),
        })
    return results


def projective_persistence_gate(ledger, per_baseline_rows, sewing_rows):
    results = []
    for baseline_index, (
        baseline, baseline_rows, _variables, _counts
    ) in enumerate(per_baseline_rows):
        transitions = []
        for target_horizon in (5, 6):
            source_horizon = target_horizon + 1
            source_variables = {
                outcome["class"]
                for stage, parents in ledger["parents"].items()
                if stage <= source_horizon
                for parent in parents for outcome in parent["outcomes"]
            }
            target_variables = {
                outcome["class"]
                for stage, parents in ledger["parents"].items()
                if stage <= target_horizon
                for parent in parents for outcome in parent["outcomes"]
            }
            ordered = tuple(sorted(source_variables, key=repr))
            equations = [
                coefficients for stage, coefficients in baseline_rows
                if stage <= source_horizon
            ] + [
                coefficients
                for stage, row_baseline_index, coefficients in sewing_rows
                if stage <= source_horizon
                and row_baseline_index == baseline_index
            ]
            ranks = tuple(
                modular_rank(equations, ordered, prime) for prime in PRIMES
            )
            zero_restriction_rows = equations + [
                {key: Fraction(1)} for key in target_variables
            ]
            zero_ranks = tuple(
                modular_rank(zero_restriction_rows, ordered, prime)
                for prime in PRIMES
            )
            total_nullities = tuple(
                len(ordered) - rank for rank in ranks
            )
            zero_restriction_nullities = tuple(
                len(ordered) - rank for rank in zero_ranks
            )
            image_dimensions = tuple(
                total - zero
                for total, zero in zip(
                    total_nullities, zero_restriction_nullities
                )
            )
            transitions.append({
                "source_horizon": source_horizon,
                "target_horizon": target_horizon,
                "source_solution_nullities": total_nullities,
                "zero_restriction_nullities": zero_restriction_nullities,
                "restriction_image_dimensions": image_dimensions,
                "physical_restriction_image_dimensions_after_constant_gauge": tuple(
                    value - 1 for value in image_dimensions
                ),
            })
        results.append({
            **sewing.serializable_baseline(baseline),
            "transitions": transitions,
            "only_constant_gauge_persists_backward": all(
                row[
                    "physical_restriction_image_dimensions_after_constant_gauge"
                ] == (0, 0)
                for row in transitions
            ),
        })
    return results


def persistent_stage_six_modular_profile(ledger, per_baseline_rows,
                                         sewing_rows, old_edges, old_cycle,
                                         old_automorphisms):
    baseline_index = 0
    baseline, baseline_rows, _variables, _counts = per_baseline_rows[
        baseline_index
    ]
    source_horizon = 7
    target_horizon = 6
    source_variables = {
        outcome["class"]
        for stage, parents in ledger["parents"].items()
        if stage <= source_horizon
        for parent in parents for outcome in parent["outcomes"]
    }
    target_variables = {
        outcome["class"]
        for stage, parents in ledger["parents"].items()
        if stage <= target_horizon
        for parent in parents for outcome in parent["outcomes"]
    }
    ordered = tuple(sorted(source_variables, key=repr))
    source_index = {key: index for index, key in enumerate(ordered)}
    target_ordered = tuple(sorted(target_variables, key=repr))
    target_indices = tuple(source_index[key] for key in target_ordered)
    reference_index = next(
        source_index[key] for key in target_ordered
        if ledger["class_minimum_stage"][key] == OLD_COUNT
    )
    equations = [
        coefficients for stage, coefficients in baseline_rows
        if stage <= source_horizon
    ] + [
        coefficients
        for stage, row_baseline_index, coefficients in sewing_rows
        if stage <= source_horizon and row_baseline_index == baseline_index
    ]
    prime_rows = []
    profiles = []
    for prime in PRIMES:
        vectors, rank = modular_nullspace(equations, ordered, prime)
        gauged = []
        for vector in vectors:
            reference = vector.get(reference_index, 0)
            restricted = {
                target_position: (
                    vector.get(source_position, 0) - reference
                ) % prime
                for target_position, source_position in enumerate(target_indices)
            }
            restricted = {
                position: value for position, value in restricted.items()
                if value
            }
            if restricted:
                gauged.append(restricted)
        # The projective census predicts a one-dimensional physical image.
        gauged_rank = modular_rank(
            [
                {target_ordered[position]: Fraction(value)
                 for position, value in vector.items()}
                for vector in gauged
            ],
            target_ordered,
            prime,
        )
        if gauged_rank != 1:
            raise AssertionError(
                f"persistent stage-six image rank was {gauged_rank}"
            )
        representative = gauged[0]
        pivot = min(representative)
        scale = pow(representative[pivot], prime - 2, prime)
        representative = {
            position: value * scale % prime
            for position, value in representative.items()
            if value * scale % prime
        }
        prime_rows.append(representative)
        profiles.append({
            "prime": prime,
            "source_rank": rank,
            "source_nullity": len(ordered) - rank,
            "gauged_restriction_rank": gauged_rank,
            "active_target_class_count": len(representative),
            "distinct_nonzero_residues": len(set(representative.values())),
        })

    support_agrees = set(prime_rows[0]) == set(prime_rows[1])
    active_classes = []
    exact_lift = None
    exact_audit = None
    if support_agrees:
        for position in sorted(prime_rows[0]):
            key = target_ordered[position]
            relation, _cycle, support, boundary = key
            residues = tuple(row[position] for row in prime_rows)
            active_classes.append({
                "normalized_residues": residues,
                "core_stage": int(math.isqrt(len(relation))),
                "support_size": support.bit_count(),
                "old_support_size": (
                    support & ((1 << OLD_COUNT) - 1)
                ).bit_count(),
                "boundary_incidence_total": sum(boundary),
                "boundary_incidence_counts": boundary,
                "read_pattern": next(iter(ledger["class_patterns"][key])),
            })
        if all(
            all(residue in (1, prime - 1)
                for residue, prime in zip(
                    (row[position] for row in prime_rows), PRIMES
                ))
            for position in prime_rows[0]
        ):
            exact_lift = {key: Fraction(0) for key in target_ordered}
            for position in prime_rows[0]:
                residues = tuple(row[position] for row in prime_rows)
                if residues == (1, 1):
                    exact_lift[target_ordered[position]] = Fraction(1)
                elif residues == tuple(prime - 1 for prime in PRIMES):
                    exact_lift[target_ordered[position]] = Fraction(-1)
                else:
                    exact_lift = None
                    break
        if exact_lift is not None:
            exact_audit = stage_six_sewing_audit(
                ledger, (baseline,), exact_lift, old_edges, old_cycle,
                old_automorphisms,
                base_stages=(OLD_COUNT, OLD_COUNT + 1),
            )
            baseline_rows_only = [
                coefficients for stage, coefficients in baseline_rows
                if stage <= target_horizon
            ]
            linear_residuals = [
                sum(coefficients.get(key, Fraction(0)) * value
                    for key, value in exact_lift.items())
                for coefficients in baseline_rows_only
            ]
            exact_audit["read_locality_exact_lift_passes"] = not any(
                linear_residuals
            )
    return {
        **sewing.serializable_baseline(baseline),
        "source_horizon": source_horizon,
        "target_horizon": target_horizon,
        "prime_profiles": profiles,
        "active_support_agrees_between_primes": support_agrees,
        "active_classes": active_classes,
        "integer_plus_minus_one_lift_exists": exact_lift is not None,
        "exact_integer_lift_audit": exact_audit,
    }


def mean_coefficient_row(mask, vertex_count, baseline, old_edges, old_cycle,
                         old_automorphisms):
    probabilities = harmonic.probabilities(mask, vertex_count, baseline)
    result = defaultdict(Fraction)
    for support, _maxima in sewing.transition_ideals(mask, vertex_count):
        key = read_class(
            mask, vertex_count, support, old_edges, old_cycle,
            old_automorphisms,
        )[0]
        result[key] += probabilities[support]
    return result


def linear_sewing_rows(ledger, baselines, old_edges, old_cycle,
                       old_automorphisms):
    rows = []
    counts = defaultdict(int)
    for base_stage in range(OLD_COUNT, MAX_PARENT_STAGE):
        for parent in ledger["parents"][base_stage]:
            mask = parent["parent_mask"]
            ideals = tuple(
                support for support, _maxima
                in sewing.transition_ideals(mask, base_stage)
            )
            parent_classes = {
                support: read_class(
                    mask, base_stage, support, old_edges, old_cycle,
                    old_automorphisms,
                )[0]
                for support in ideals
            }
            child_data = {}
            for support in ideals:
                child = growth.child_mask(mask, base_stage, support)
                second_classes = {
                    other: read_class(
                        child, base_stage + 1, other, old_edges, old_cycle,
                        old_automorphisms,
                    )[0]
                    for other in ideals
                }
                means = tuple(
                    mean_coefficient_row(
                        child, base_stage + 1, baseline, old_edges,
                        old_cycle, old_automorphisms,
                    )
                    for baseline in baselines
                )
                child_data[support] = (child, second_classes, means)
            for left_index, support_a in enumerate(ideals):
                child_a, after_a, means_a = child_data[support_a]
                for support_b in ideals[left_index + 1:]:
                    child_b, after_b, means_b = child_data[support_b]
                    for baseline_index, baseline in enumerate(baselines):
                        mean_a = means_a[baseline_index]
                        mean_b = means_b[baseline_index]
                        coefficients = defaultdict(Fraction)
                        coefficients[parent_classes[support_a]] += 1
                        coefficients[after_a[support_b]] += 1
                        for key, value in mean_b.items():
                            coefficients[key] += value
                        coefficients[parent_classes[support_b]] -= 1
                        coefficients[after_b[support_a]] -= 1
                        for key, value in mean_a.items():
                            coefficients[key] -= value
                        coefficients = {
                            key: value for key, value in coefficients.items()
                            if value
                        }
                        if coefficients:
                            rows.append((
                                base_stage + 1, baseline_index, coefficients
                            ))
                            counts[base_stage + 1] += 1
    return rows, counts


def sewing_rank_census(ledger, per_baseline_rows, sewing_rows):
    output = []
    for horizon in range(OLD_COUNT, MAX_PARENT_STAGE + 1):
        variables = {
            outcome["class"]
            for stage, parents in ledger["parents"].items()
            if stage <= horizon
            for parent in parents for outcome in parent["outcomes"]
        }
        ordered = tuple(sorted(variables, key=repr))
        locality = [
            coefficients
            for _baseline, rows, _variables, _counts in per_baseline_rows
            for stage, coefficients in rows if stage <= horizon
        ]
        sequential = [
            coefficients for stage, _baseline_index, coefficients in sewing_rows
            if stage <= horizon
        ]
        combined = locality + sequential
        ranks = tuple(
            modular_rank(combined, ordered, prime) for prime in PRIMES
        )
        nullities = tuple(len(ordered) - rank for rank in ranks)
        baseline_results = []
        for baseline_index, (
            baseline, baseline_rows, _baseline_variables, _counts
        ) in enumerate(per_baseline_rows):
            local = [
                coefficients for stage, coefficients in baseline_rows
                if stage <= horizon
            ]
            local_sewing = [
                coefficients
                for stage, row_baseline_index, coefficients in sewing_rows
                if stage <= horizon and row_baseline_index == baseline_index
            ]
            local_combined = local + local_sewing
            local_ranks = tuple(
                modular_rank(local_combined, ordered, prime)
                for prime in PRIMES
            )
            local_nullities = tuple(
                len(ordered) - rank for rank in local_ranks
            )
            baseline_results.append({
                **sewing.serializable_baseline(baseline),
                "locality_equation_count": len(local),
                "linear_sewing_equation_count": len(local_sewing),
                "combined_modular_ranks": local_ranks,
                "combined_nullities": local_nullities,
                "physical_nullities_after_constant_gauge": tuple(
                    value - 1 for value in local_nullities
                ),
            })
        output.append({
            "horizon": horizon,
            "variable_count": len(ordered),
            "locality_equation_count": len(locality),
            "linear_sewing_equation_count": len(sequential),
            "combined_modular_ranks": ranks,
            "combined_nullities": nullities,
            "physical_nullities_after_constant_gauge": tuple(
                value - 1 for value in nullities
            ),
            "baseline_results": baseline_results,
        })
    return output


def main():
    parent, old_edges, old_cycle, old_automorphisms, graph = build_graph()
    parents = unordered_parents(
        graph, old_edges, old_cycle, old_automorphisms
    )
    ledger = occurrence_ledger(
        parents, parent, old_edges, old_cycle, old_automorphisms
    )
    baselines = transaction.one_birth_farther_baselines(
        harmonic.baseline_specs()
    )
    ranks, per_baseline_rows = rank_census(ledger, baselines)
    ablation = root_ablation(ledger, per_baseline_rows)
    stage_six, stage_six_potential = exact_stage_six_direction(
        ledger, per_baseline_rows
    )
    stage_six_sewing = stage_six_sewing_audit(
        ledger, baselines, stage_six_potential, old_edges, old_cycle,
        old_automorphisms,
    )
    sewing_rows, sewing_counts = linear_sewing_rows(
        ledger, baselines, old_edges, old_cycle, old_automorphisms
    )
    sewn_ranks = sewing_rank_census(
        ledger, per_baseline_rows, sewing_rows
    )
    baseline_stage_five, baseline_stage_five_potentials = (
        baseline_selected_stage_five_directions(
        ledger, per_baseline_rows, sewing_rows, old_edges, old_cycle,
        old_automorphisms,
    ))
    stage_five_extensions = stage_five_extension_gate(
        ledger, per_baseline_rows, sewing_rows,
        baseline_stage_five_potentials,
    )
    projective_persistence = projective_persistence_gate(
        ledger, per_baseline_rows, sewing_rows
    )
    persistent_stage_six = persistent_stage_six_modular_profile(
        ledger, per_baseline_rows, sewing_rows, old_edges, old_cycle,
        old_automorphisms,
    )

    class_count_by_minimum_stage = {
        str(stage): sum(
            minimum == stage
            for minimum in ledger["class_minimum_stage"].values()
        )
        for stage in range(OLD_COUNT, MAX_PARENT_STAGE + 1)
    }
    both_class_count_by_minimum_stage = {
        str(stage): sum(
            ledger["class_minimum_stage"][key] == stage
            and next(iter(patterns)) == (True, True)
            for key, patterns in ledger["class_patterns"].items()
        )
        for stage in range(OLD_COUNT, MAX_PARENT_STAGE + 1)
    }
    parent_counts = {
        str(stage): len(rows) for stage, rows in ledger["parents"].items()
    }
    final = ranks[-1]
    every_baseline_constant_only = all(
        row["physical_nullities_after_constant_gauge"] == (0, 0)
        for row in final["baseline_results"]
    )
    universal_constant_only = (
        final["stacked_physical_nullities_after_constant_gauge"] == (0, 0)
    )
    sewn_constant_only = (
        sewn_ranks[-1]["physical_nullities_after_constant_gauge"] == (0, 0)
    )
    decision = {
        "intrinsic_read_class_determines_read_pattern": True,
        "same_stage_nonfull_both_read_class_count": len(
            ledger["same_stage_nonfull_both"]
        ),
        "every_tested_baseline_has_only_constant_gauge_at_stage_7": (
            every_baseline_constant_only
        ),
        "universal_extended_baseline_stack_has_only_constant_gauge": (
            universal_constant_only
        ),
        "nonzero_exact_Bell_local_both_read_backreaction_exists_for_at_least_one_baseline": (
            not every_baseline_constant_only
        ),
        "nonzero_baseline_independent_backreaction_exists": (
            not universal_constant_only
        ),
        "nonzero_backreaction_survives_linear_sequential_sewing": (
            not sewn_constant_only
        ),
        "baseline_selected_linear_directions_survive_sewing": all(
            all(value > 0 for value in row[
                "physical_nullities_after_constant_gauge"
            ])
            for row in sewn_ranks[-1]["baseline_results"]
        ),
        "baseline_selected_stage_five_directions_pass_exact_polynomial_sewing": all(
            row["exact_polynomial_sewing_audit"][
                "unique_stage_six_direction_passes_sequential_sewing"
            ]
            for row in baseline_stage_five
        ),
        "baseline_selected_stage_five_directions_extend_through_stage_7": all(
            row["extends_through_stage_7"] for row in stage_five_extensions
        ),
        "only_constant_gauge_persists_under_tested_horizon_restrictions": all(
            row["only_constant_gauge_persists_backward"]
            for row in projective_persistence
        ),
        "baseline_independent_bell_plus_sewing_physical_nullity_zero_through_stage_7": all(
            row["physical_nullities_after_constant_gauge"] == (0, 0)
            for row in sewn_ranks
        ),
        "all_depth_no_go_proved": False,
        "isolated_fixed_coupling_nonlinear_solutions_excluded": False,
        "uniform_persistent_stage_six_integer_lift_passes_exact_read_locality_and_sewing": bool(
            persistent_stage_six["integer_plus_minus_one_lift_exists"]
            and persistent_stage_six["exact_integer_lift_audit"]
            ["read_locality_exact_lift_passes"]
            and persistent_stage_six["exact_integer_lift_audit"]
            ["unique_stage_six_direction_passes_sequential_sewing"]
        ),
        "stage_seven_has_nontrivial_projective_image_on_stage_six": any(
            any(value > 0 for value in transition[
                "physical_restriction_image_dimensions_after_constant_gauge"
            ])
            for row in projective_persistence
            for transition in row["transitions"]
            if transition["source_horizon"] == 7
        ),
        "finite_horizon_supports_inductive_all_depth_no_go": (
            len(ledger["same_stage_nonfull_both"]) == 0
            and universal_constant_only
            and all(
                row["stacked_physical_nullities_after_constant_gauge"] == (0, 0)
                for row in ranks
            )
        ),
        "scope": (
            "conditional on the derived minimal interface in which the diamond Weyl mode is invisible to zero- and single-completion reads, and on the established register-aware Bell normal form"
        ),
        "next": (
            "construct an exact rational stage-seven extension of the persistent uniform stage-six profile and solve its quadratic and cubic sewing constraints"
        ),
    }
    output = {
        "experiment": "exact Bell-family classification of joint-read diamond response",
        "ansatz": (
            "W_s=w_s(I+epsilon f_[intrinsic read class] H); normalize by the parent operator sum; unread normalized effects require f_s=sum_t p_t f_t"
        ),
        "exact_Bell_identity": (
            "parent normalizers cancel from ratios and the intrinsic factors for A and B are unchanged under spectator deletion"
        ),
        "constant_solution_is_gauge": (
            "f_class=constant multiplies every unnormalized outcome by the same archive operator and cancels completely on normalization"
        ),
        "maximum_parent_stage": MAX_PARENT_STAGE,
        "parent_counts": parent_counts,
        "intrinsic_read_class_count": len(ledger["class_patterns"]),
        "class_count_by_minimum_stage": class_count_by_minimum_stage,
        "both_read_class_count_by_minimum_stage": both_class_count_by_minimum_stage,
        "same_stage_nonfull_both_read_witnesses": ledger[
            "same_stage_nonfull_both"
        ],
        "rank_census": ranks,
        "unique_stage_six_direction": stage_six,
        "unique_stage_six_sequential_sewing": stage_six_sewing,
        "linear_sewing_row_counts_by_resulting_parent_stage": {
            str(stage): count for stage, count in sewing_counts.items()
        },
        "bell_locality_plus_sequential_sewing_rank_census": sewn_ranks,
        "baseline_selected_stage_five_directions": baseline_stage_five,
        "baseline_selected_stage_five_extension_gate": stage_five_extensions,
        "per_baseline_projective_persistence_gate": projective_persistence,
        "persistent_stage_six_modular_profile": persistent_stage_six,
        "root_constraint_ablation": ablation,
        "decision": decision,
        "premortem": {
            "analytical_test_first": "the finite system tests the triangular induction suggested by Bell locality and the unique root joint-read class",
            "observable": "intrinsic precursor plus retained old archive and exact two-record read pattern",
            "no_smuggling": "the both-read-only restriction is reported as the scope of the previously derived minimal interface",
            "artifact_control": "ambient new spectators are deleted before canonical read classes are formed",
            "effect_size": "exact modular nullity over two primes",
            "alternative": "the parent-context direction is excluded by the Bell normal form and separately fails the exact Bell cross identity",
            "falsifier": "physical nullity above zero or a same-stage nonfull jointly readable class",
        },
    }
    if any(
        row["stacked_modular_ranks"][0] != row["stacked_modular_ranks"][1]
        for row in ranks
    ):
        raise AssertionError("modular rank primes disagreed")
    (HERE / "joint_read_bell_family_no_go.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )
    print("parents", parent_counts, flush=True)
    print("classes", len(ledger["class_patterns"]), class_count_by_minimum_stage,
          "both", both_class_count_by_minimum_stage, flush=True)
    for row in ranks:
        print(
            "horizon", row["horizon"],
            "variables", row["variable_count"],
            "rank/nullity", row["stacked_modular_ranks"],
            row["stacked_nullities"],
            "physical", row["stacked_physical_nullities_after_constant_gauge"],
            flush=True,
        )
    print("root ablation", ablation, flush=True)
    print("decision", decision, flush=True)


if __name__ == "__main__":
    main()
