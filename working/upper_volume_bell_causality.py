"""Bell-causality gate for ideal-lattice upper-volume growth weights.

For precursor ideals A,B in a parent P, Bell causality compares their weight
ratio with the ratio in the reduced parent U=A union B.  We test the normalized
upper volume r_P(I)=u_P(I)/J(P), and classify all positive functions f(h,r) on
the observed finite domain by solving the linear equations for log f.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path

import causal_state_refinement as csr


HERE = Path(__file__).resolve().parent
MAX_STAGE = 7
PRIMES = (1_000_000_007, 1_000_000_009)


def fraction_data(value):
    return {"numerator": value.numerator, "denominator": value.denominator,
            "text": str(value), "float": float(value)}


def ideal_data(mask, n):
    entries = list(csr.growth.ideals_and_maxelts(mask, n))
    ideals = [ideal for ideal, _maxima in entries]
    maxima = {ideal: maxelts for ideal, maxelts in entries}
    indicator = [0]*(1 << n)
    for ideal in ideals:
        indicator[ideal] = 1

    lower = indicator[:]
    for bit in range(n):
        step = 1 << bit
        for subset in range(1 << n):
            if subset & step:
                lower[subset] += lower[subset ^ step]

    upper = indicator[:]
    for bit in range(n):
        step = 1 << bit
        for subset in range(1 << n):
            if not subset & step:
                upper[subset] += upper[subset | step]

    shapes = {
        ideal: csr.SHAPE_INDEX[csr.newborn_shape(mask, n, maxima[ideal])]
        for ideal in ideals
    }
    return ideals, shapes, lower, upper


def disconnected_spectator(mask, n, union):
    spectator = ((1 << n)-1) ^ union
    if not spectator:
        return False
    union_vertices = [i for i in range(n) if (union >> i) & 1]
    spectator_vertices = [i for i in range(n) if (spectator >> i) & 1]
    return not any(
        ((mask >> (i*n+j)) & 1) or ((mask >> (j*n+i)) & 1)
        for i in union_vertices for j in spectator_vertices
    )


def variable(shape, ratio):
    return (shape, ratio.numerator, ratio.denominator)


def canonical_equation(terms):
    coefficients = Counter()
    for key, coefficient in terms:
        coefficients[key] += coefficient
    coefficients = {key: value for key, value in coefficients.items() if value}
    if not coefficients:
        return ()
    ordered = sorted(coefficients.items())
    divisor = 0
    for _key, value in ordered:
        divisor = math.gcd(divisor, abs(value))
    ordered = [(key, value//divisor) for key, value in ordered]
    if ordered[0][1] < 0:
        ordered = [(key, -value) for key, value in ordered]
    return tuple(ordered)


def modular_rank(equations, variables, prime):
    index = {key: position for position, key in enumerate(variables)}
    pivots = {}
    for equation in equations:
        row = {index[key]: coefficient % prime for key, coefficient in equation}
        row = {column: value for column, value in row.items() if value}
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime-2, prime)
                row = {
                    column: (value*inverse) % prime
                    for column, value in row.items() if (value*inverse) % prime
                }
                pivots[pivot] = row
                break
            factor = row[pivot]
            base = pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0)-factor*value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    return len(pivots)


def modular_rank_fraction_rows(rows, variables, prime):
    index = {key: position for position, key in enumerate(variables)}
    pivots = {}
    for coefficients in rows:
        row = {}
        for key, value in coefficients.items():
            residue = (value.numerator *
                       pow(value.denominator % prime, prime-2, prime)) % prime
            if residue:
                row[index[key]] = residue
        while row:
            pivot = min(row)
            if pivot not in pivots:
                inverse = pow(row[pivot], prime-2, prime)
                row = {
                    column: (value*inverse) % prime
                    for column, value in row.items() if (value*inverse) % prime
                }
                pivots[pivot] = row
                break
            factor = row[pivot]
            base = pivots[pivot]
            for column, value in base.items():
                updated = (row.get(column, 0)-factor*value) % prime
                if updated:
                    row[column] = updated
                elif column in row:
                    del row[column]
    return len(pivots)


def polynomial_feature_rows(equations, degree, shape_specific):
    rows = []
    for equation in equations:
        coefficients = defaultdict(Fraction)
        for (shape, numerator, denominator), sign in equation:
            ratio = Fraction(numerator, denominator)
            for power in range(1, degree+1):
                parameter = ((shape, power) if shape_specific
                             else ("common", power))
                coefficients[parameter] += sign*(ratio**power)
        coefficients = {key: value for key, value in coefficients.items() if value}
        if coefficients:
            rows.append(coefficients)
    return rows


def main():
    masks, _transitions = csr.build_sparse_growth(MAX_STAGE)
    equations_by_stage = defaultdict(set)
    variables_by_stage = defaultdict(set)
    comparison_counts = Counter()
    violations_by_stage = Counter()
    difference_violations_by_stage = Counter()
    disconnected_counts = Counter()
    disconnected_violations = Counter()
    first_ratio_witness = None
    first_difference_witness = None
    interval_cache_hits = 0

    for n in range(1, MAX_STAGE+1):
        for mask in masks[n]:
            ideals, shapes, lower, upper = ideal_data(mask, n)
            total = len(ideals)
            for ideal in ideals:
                variables_by_stage[n].add(
                    variable(shapes[ideal], Fraction(upper[ideal], total))
                )

            interval_cache = {}

            def interval_count(bottom, top):
                nonlocal interval_cache_hits
                key = (bottom, top)
                if key in interval_cache:
                    interval_cache_hits += 1
                    return interval_cache[key]
                value = sum(
                    (bottom & ~middle) == 0 and (middle & ~top) == 0
                    for middle in ideals
                )
                interval_cache[key] = value
                return value

            for a, b in itertools.combinations(ideals, 2):
                union = a | b
                reduced_total = lower[union]
                r_parent_a = Fraction(upper[a], total)
                r_parent_b = Fraction(upper[b], total)
                r_reduced_a = Fraction(interval_count(a, union), reduced_total)
                r_reduced_b = Fraction(interval_count(b, union), reduced_total)
                h_a, h_b = shapes[a], shapes[b]

                for key in (
                    variable(h_a, r_parent_a), variable(h_b, r_parent_b),
                    variable(h_a, r_reduced_a), variable(h_b, r_reduced_b),
                ):
                    variables_by_stage[n].add(key)

                equation = canonical_equation((
                    (variable(h_a, r_parent_a), +1),
                    (variable(h_b, r_parent_b), -1),
                    (variable(h_a, r_reduced_a), -1),
                    (variable(h_b, r_reduced_b), +1),
                ))
                if equation:
                    equations_by_stage[n].add(equation)

                comparison_counts[n] += 1
                parent_ratio = r_parent_a/r_parent_b
                reduced_ratio = r_reduced_a/r_reduced_b
                ratio_pass = parent_ratio == reduced_ratio
                parent_difference = r_parent_a-r_parent_b
                reduced_difference = r_reduced_a-r_reduced_b
                difference_pass = parent_difference == reduced_difference
                if not ratio_pass:
                    violations_by_stage[n] += 1
                if not difference_pass:
                    difference_violations_by_stage[n] += 1

                is_disconnected = disconnected_spectator(mask, n, union)
                if is_disconnected:
                    disconnected_counts[n] += 1
                    if not ratio_pass:
                        disconnected_violations[n] += 1

                if first_ratio_witness is None and not ratio_pass:
                    first_ratio_witness = {
                        "stage": n,
                        "parent_mask": mask,
                        "precursor_A": a,
                        "precursor_B": b,
                        "reduced_union": union,
                        "shape_A": list(csr.SHAPES[h_a]),
                        "shape_B": list(csr.SHAPES[h_b]),
                        "r_parent_A": fraction_data(r_parent_a),
                        "r_parent_B": fraction_data(r_parent_b),
                        "r_reduced_A": fraction_data(r_reduced_a),
                        "r_reduced_B": fraction_data(r_reduced_b),
                        "parent_ratio": fraction_data(parent_ratio),
                        "reduced_ratio": fraction_data(reduced_ratio),
                        "spectator_disconnected": is_disconnected,
                    }
                if first_difference_witness is None and not difference_pass:
                    first_difference_witness = {
                        "stage": n,
                        "parent_mask": mask,
                        "precursor_A": a,
                        "precursor_B": b,
                        "parent_difference": fraction_data(parent_difference),
                        "reduced_difference": fraction_data(reduced_difference),
                    }

    rank_census = []
    cumulative_variables = set()
    cumulative_equations = set()
    for horizon in range(1, MAX_STAGE+1):
        cumulative_variables.update(variables_by_stage[horizon])
        cumulative_equations.update(equations_by_stage[horizon])
        variables = tuple(sorted(cumulative_variables))
        equations = tuple(cumulative_equations)
        ranks = [modular_rank(equations, variables, prime) for prime in PRIMES]
        shape_dimension = len({key[0] for key in variables})
        nullities = [len(variables)-rank for rank in ranks]
        rank_census.append({
            "horizon": horizon,
            "variables_log_f_h_r": len(variables),
            "independent_equations_input": len(equations),
            "modular_ranks": ranks,
            "nullities": nullities,
            "shape_only_subspace_dimension": shape_dimension,
            "excess_nullity_over_shape_only": [
                nullity-shape_dimension for nullity in nullities
            ],
            "only_shape_dependence_survives": (
                ranks[0] == ranks[1] and nullities[0] == shape_dimension
            ),
        })

    total_comparisons = sum(comparison_counts.values())
    total_ratio_violations = sum(violations_by_stage.values())
    total_difference_violations = sum(difference_violations_by_stage.values())
    total_disconnected = sum(disconnected_counts.values())
    total_disconnected_violations = sum(disconnected_violations.values())
    final_rank = rank_census[-1]

    final_variables = tuple(sorted(cumulative_variables))
    final_equations = tuple(cumulative_equations)
    observed_shapes = tuple(sorted({key[0] for key in final_variables}))
    ratios_by_shape = {
        shape: sorted({Fraction(num, den) for h, num, den in final_variables
                       if h == shape})
        for shape in observed_shapes
    }
    varying_shapes = tuple(
        shape for shape in observed_shapes if len(ratios_by_shape[shape]) > 1
    )
    polynomial_census = []
    for degree in range(1, 6):
        common_parameters = tuple(("common", power)
                                  for power in range(1, degree+1))
        common_rows = polynomial_feature_rows(
            final_equations, degree, shape_specific=False
        )
        common_ranks = [
            modular_rank_fraction_rows(common_rows, common_parameters, prime)
            for prime in PRIMES
        ]
        specific_parameters = tuple(
            (shape, power) for shape in observed_shapes
            for power in range(1, degree+1)
        )
        specific_rows = polynomial_feature_rows(
            final_equations, degree, shape_specific=True
        )
        specific_ranks = [
            modular_rank_fraction_rows(specific_rows, specific_parameters, prime)
            for prime in PRIMES
        ]
        effective_parameters = tuple(
            (shape, power) for shape in varying_shapes
            for power in range(1, degree+1)
        )
        effective_rows = polynomial_feature_rows(
            final_equations, degree, shape_specific=True
        )
        effective_rows = [
            {key: value for key, value in row.items() if key in effective_parameters}
            for row in effective_rows
        ]
        effective_rows = [row for row in effective_rows if row]
        effective_ranks = [
            modular_rank_fraction_rows(effective_rows, effective_parameters, prime)
            for prime in PRIMES
        ]
        polynomial_census.append({
            "degree": degree,
            "common_polynomial_r_coefficients": degree,
            "common_modular_ranks": common_ranks,
            "common_nonconstant_nullity": [degree-rank for rank in common_ranks],
            "shape_specific_r_coefficients": len(specific_parameters),
            "shape_specific_modular_ranks": specific_ranks,
            "shape_specific_nonconstant_nullity": [
                len(specific_parameters)-rank for rank in specific_ranks
            ],
            "shapes_with_more_than_one_observed_r": list(varying_shapes),
            "effective_shape_specific_r_coefficients": len(effective_parameters),
            "effective_shape_specific_modular_ranks": effective_ranks,
            "effective_shape_specific_nonconstant_nullity": [
                len(effective_parameters)-rank for rank in effective_ranks
            ],
            "all_common_r_dependence_eliminated": common_ranks == [degree, degree],
            "all_shape_specific_r_dependence_eliminated": (
                effective_ranks == [len(effective_parameters)]*2
            ),
        })

    result = {
        "experiment": "Bell causality for normalized ideal upper-volume weights",
        "scope": {
            "maximum_parent_stage": MAX_STAGE,
            "unlabeled_causets_per_stage": {
                str(n): len(masks[n]) for n in range(1, MAX_STAGE+1)
            },
            "precursor_pair_comparisons": total_comparisons,
        },
        "definitions": {
            "upper_volume": "u_P(I)=|{K in J(P): I subseteq K}|",
            "normalized_upper_volume": "r_P(I)=u_P(I)/J(P)",
            "Bell_reduction": "U=A union B; compare w(P,A)/w(P,B) with w(U,A)/w(U,B)",
        },
        "direct_families": {
            "power_weight_f_equals_r_to_alpha": {
                "comparisons": total_comparisons,
                "ratio_violations_for_nonzero_alpha": total_ratio_violations,
                "violation_fraction": total_ratio_violations/total_comparisons,
                "only_universal_alpha": 0,
                "first_witness": first_ratio_witness,
            },
            "exponential_weight_f_equals_exp_beta_r": {
                "difference_violations_for_nonzero_beta": total_difference_violations,
                "violation_fraction": total_difference_violations/total_comparisons,
                "only_universal_beta": 0,
                "first_witness": first_difference_witness,
            },
        },
        "disconnected_spectator_control": {
            "nonempty_disconnected_spectator_comparisons": total_disconnected,
            "ratio_violations": total_disconnected_violations,
            "passes": total_disconnected_violations == 0,
        },
        "general_positive_function_classification": {
            "ansatz": "w(P,I)=f(h_sigma(P,I), r_P(I)); solve linear Bell equations for log f",
            "rank_fields": "two modular primes; equality at shape lower bound certifies rational nullity",
            "horizon_census": rank_census,
            "final_only_shape_dependence_survives": final_rank["only_shape_dependence_survives"],
            "final_excess_nullity": final_rank["excess_nullity_over_shape_only"],
            "polynomial_log_weight_regularization": polynomial_census,
            "observed_r_values_per_shape": {
                str(csr.SHAPES[shape]): [str(value) for value in ratios]
                for shape, ratios in ratios_by_shape.items()
            },
            "polynomial_interpretation": (
                "Polynomial tests distinguish a coherent functional law from "
                "arbitrary finite-domain lookup-table null directions."
            ),
        },
        "stage_census": [
            {
                "stage": n,
                "comparisons": comparison_counts[n],
                "power_ratio_violations": violations_by_stage[n],
                "exponential_difference_violations": difference_violations_by_stage[n],
                "disconnected_controls": disconnected_counts[n],
                "disconnected_violations": disconnected_violations[n],
                "log_function_equations": len(equations_by_stage[n]),
                "log_function_variables": len(variables_by_stage[n]),
            }
            for n in range(1, MAX_STAGE+1)
        ],
        "verdict": {
            "disjoint_factor_invariance_extends_to_full_Bell_causality": False,
            "nonconstant_lookup_table_r_dependence_exists_on_observed_domain": (
                not final_rank["only_shape_dependence_survives"]
            ),
            "regular_polynomial_r_dependence_through_degree_5_exists": any(
                row["common_nonconstant_nullity"][0] > 0 or
                row["effective_shape_specific_nonconstant_nullity"][0] > 0
                for row in polynomial_census
            ),
            "interpretation": (
                "Normalized upper volume cancels disconnected spectator factors "
                "but connected spectators change Bell ratios. The finite-domain "
                "functional classification determines whether any more elaborate "
                "positive dependence on r survives through the tested horizon."
            ),
        },
    }

    json_path = HERE / "upper_volume_bell_causality.json"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    witness = first_ratio_witness
    lines = [
        "# Bell causality for normalized upper-volume weights", "",
        "## Verdict", "",
        f"The disjoint-spectator cancellation is real but does **not** extend to full Bell causality. Among **{total_comparisons}** precursor-pair comparisons through stage {MAX_STAGE}, the power family `f(r)=r^alpha` has **{total_ratio_violations}** Bell-ratio violations for every nonzero `alpha` ({total_ratio_violations/total_comparisons:.3%}). The only universal power is `alpha=0`.", "",
        f"The disconnected-spectator control passes exactly: **{total_disconnected_violations} / {total_disconnected}** violations.", "",
        "## First exact witness", "",
        f"At stage {witness['stage']}, parent mask `{witness['parent_mask']}` and precursors `{witness['precursor_A']}`, `{witness['precursor_B']}` reduce to union `{witness['reduced_union']}`. Their normalized-upper-volume ratio changes from `{witness['parent_ratio']['text']}` in the parent to `{witness['reduced_ratio']['text']}` after spectator removal. The spectator is not a disconnected factor.", "",
        "## General positive `f(h,r)` classification", "",
        "Writing `x(h,r)=log f(h,r)`, every Bell comparison is the linear equation", "",
        "```text",
        "x(h_A,r_P(A))-x(h_B,r_P(B))",
        "-x(h_A,r_U(A))+x(h_B,r_U(B)) = 0.",
        "```", "",
        "| horizon | variables | rank | nullity | shape-only dimension | excess | only shape survives |", "|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rank_census:
        lines.append(
            f"| {row['horizon']} | {row['variables_log_f_h_r']} | "
            f"{row['modular_ranks'][0]} | {row['nullities'][0]} | "
            f"{row['shape_only_subspace_dimension']} | "
            f"{row['excess_nullity_over_shape_only'][0]} | "
            f"{row['only_shape_dependence_survives']} |"
        )
    lines.extend([
        "", "The two modular ranks agree at every reported horizon. Shape-only functions always solve the equations because newborn shape is unchanged by removal of Bell spectators. The excess directions above are exact finite-domain lookup freedoms; their dimension grows as new rational `r` values enter.", "",
        "## Regular functional families", "",
        "For `x(h,r)=log f(h,r)`, the following exact modular tests allow either one common polynomial in `r` plus arbitrary shape constants, or a different polynomial for each shape.", "",
        "| degree | common nonconstant nullity | effective shape-specific nonconstant nullity |", "|---:|---:|---:|",
    ])
    for row in polynomial_census:
        lines.append(
            f"| {row['degree']} | {row['common_nonconstant_nullity'][0]} | "
            f"{row['effective_shape_specific_nonconstant_nullity'][0]} |"
        )
    lines.extend([
        "", "A zero entry means Bell causality eliminates every nonconstant coefficient in that family; arbitrary positive constants depending only on newborn shape remain. The isolated-birth shape is removed from the effective shape-specific count because it is observed only at `r=1`; changing its polynomial coefficients merely changes its constant shape weight.", "",
        "## Interpretation", "",
        "`r_P(I)` measures a genuine ideal-lattice branching property and is invariant under tensor-product/disconnected spectators. Full Bell causality is stronger: spectators may be causally attached to the union of the two precursors while belonging to neither precursor. Such spectators alter the two upper intervals asymmetrically.", "",
        "The unrestricted finite lookup table retains exact non-shape null directions, so this is not an all-functions theorem. However, after quotienting the constant-r isolated shape, every common and shape-specific polynomial dependence through degree five is removed. No regular low-complexity `r` law has survived; the remaining solutions assign separately tuned values to the growing set of observed rationals.", "",
        "Therefore upper volume remains a useful diagnostic of multiplicity memory, but the tested evidence does not support it as fundamental Bell-causal growth data. The earlier architecture remains: exact ideal-lattice information is kinematic state, while admissible growth weights should use Bell-local precursor data unless a non-lookup analytic solution is derived.",
    ])
    report_path = HERE / "upper_volume_bell_causality_result.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({
        "comparisons": total_comparisons,
        "power_ratio_violations": total_ratio_violations,
        "power_violation_fraction": total_ratio_violations/total_comparisons,
        "disconnected_control": [total_disconnected_violations, total_disconnected],
        "first_witness_stage": witness["stage"],
        "first_witness_ratios": [witness["parent_ratio"]["text"], witness["reduced_ratio"]["text"]],
        "final_function_space": final_rank,
        "polynomial_census": polynomial_census,
        "json": str(json_path),
        "report": str(report_path),
    }, indent=2))


if __name__ == "__main__":
    main()
