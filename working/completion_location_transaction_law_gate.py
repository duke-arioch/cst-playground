"""Solve the minimal transaction-port law and test it one birth farther."""

from collections import defaultdict
from fractions import Fraction
import itertools
import json
from pathlib import Path

import completion_location_access_morphism_factorization_gate as factor
import completion_location_harmonic_generator_gate as harmonic
import completion_location_logical_port_ablation_gate as ablation
import completion_location_two_birth_sewing_gate as sewing
import completion_location_unread_quotient_gate as quotient_gate
import stage4_to5_cycle_support_orbit_census as census


HERE = Path(__file__).resolve().parent
PARENT_MASK = factor.PARENT_MASK
PREFERRED_BLOCKS = (
    "other_completion_in_precursor",
    "core_size_increase",
    "source_core_precursor_intersection_size",
)


def fraction_text(value):
    return str(value.numerator) if value.denominator == 1 else str(value)


def build_problem(maximum_parent_stage):
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    parent = next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == PARENT_MASK
    )
    old_edges = census.hasse_edges(PARENT_MASK, harmonic.OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, harmonic.OLD_COUNT)[0]
    previous_maximum = harmonic.MAX_PARENT_STAGE
    harmonic.MAX_PARENT_STAGE = maximum_parent_stage
    try:
        graph = harmonic.build_marked_state_graph(parent, old_edges, old_cycle)
        quotient = quotient_gate.build_quotient(graph)
        records = factor.classify_readable_transitions(
            graph, quotient, parent, old_edges, old_cycle
        )
    finally:
        harmonic.MAX_PARENT_STAGE = previous_maximum
    first_g = sewing.first_coefficients(
        source["stage4"]["cyclic_parent_rows"]
    )
    return graph, quotient, records, first_g


def canonical_classes(records, selected_blocks):
    unique, indices = ablation.partition(records, selected_blocks)
    return unique, indices


def vector_subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def unit_vector(size, index):
    return tuple(Fraction(int(column == index)) for column in range(size))


def coefficient_dict(values):
    return {index: value for index, value in enumerate(values) if value}


def integrability_rows(graph, quotient, records, class_indices, class_count):
    """Eliminate component potentials by symbolic transport from the root."""
    outgoing = defaultdict(list)
    for record, class_index in zip(records, class_indices):
        outgoing[record["source_component"]].append((
            record["target_component"], class_index
        ))

    root_signature = graph["root_raw"][0][1]
    root_component = quotient["component_of"][root_signature]
    zero = tuple(Fraction(0) for _ in range(class_count))
    potential_forms = {root_component: zero}
    queue = [root_component]
    rows = []
    while queue:
        source = queue.pop(0)
        for target, class_index in outgoing[source]:
            candidate = vector_subtract(
                potential_forms[source], unit_vector(class_count, class_index)
            )
            if target not in potential_forms:
                potential_forms[target] = candidate
                queue.append(target)
            else:
                difference = vector_subtract(
                    candidate, potential_forms[target]
                )
                if any(difference):
                    rows.append((
                        coefficient_dict(difference), Fraction(0),
                        "edge_path_integrability",
                    ))
    component_count = len(quotient["components"])
    if len(potential_forms) != component_count:
        missing = set(range(component_count)) - set(potential_forms)
        raise AssertionError(
            f"{len(missing)} quotient components were not root-reachable"
        )
    return rows, potential_forms


def completeness_rows(graph, records, class_indices, baseline):
    by_parent = defaultdict(list)
    for record, class_index in zip(records, class_indices):
        by_parent[record["parent_signature"]].append((record, class_index))
    rows = []
    for parent_signature, occurrences in by_parent.items():
        mask, vertex_count, _completion = graph["representatives"][
            parent_signature
        ]
        probabilities = harmonic.probabilities(mask, vertex_count, baseline)
        coefficients = defaultdict(Fraction)
        for record, class_index in occurrences:
            coefficients[class_index] += probabilities[record["support"]]
        rows.append((
            dict(coefficients), Fraction(0), "parent_completeness"
        ))
    return rows


def seed_rows(graph, records, class_indices, baseline, first_g):
    root = graph["root_raw"][0][1]
    completion = graph["root_raw"][0][0]
    mask, vertex_count, _completion = graph["representatives"][root]
    probabilities = harmonic.probabilities(mask, vertex_count, baseline)
    rows = []
    for record, class_index in zip(records, class_indices):
        if record["parent_signature"] != root:
            continue
        value = first_g[(PARENT_MASK, completion, record["support"])]
        value /= probabilities[record["support"]]
        rows.append((
            {class_index: Fraction(1)}, value, "fixed_seed"
        ))
    return rows


def exact_unique_solution(rows, variable_count):
    """Return the unique rational solution of a consistent full-rank system."""
    equations = [
        [dict(coefficients), Fraction(rhs)]
        for coefficients, rhs, _kind in rows
    ]
    pivot_row = 0
    pivot_columns = []
    for column in range(variable_count):
        pivot = next((
            index for index in range(pivot_row, len(equations))
            if equations[index][0].get(column, Fraction(0))
        ), None)
        if pivot is None:
            continue
        equations[pivot_row], equations[pivot] = (
            equations[pivot], equations[pivot_row]
        )
        coefficients, rhs = equations[pivot_row]
        scale = coefficients[column]
        coefficients = {
            key: value / scale for key, value in coefficients.items()
        }
        rhs /= scale
        equations[pivot_row] = [coefficients, rhs]
        for index, (other, other_rhs) in enumerate(equations):
            if index == pivot_row:
                continue
            multiple = other.get(column, Fraction(0))
            if not multiple:
                continue
            updated = dict(other)
            for key, value in coefficients.items():
                updated[key] = updated.get(key, Fraction(0)) - multiple * value
                if not updated[key]:
                    del updated[key]
            equations[index] = [updated, other_rhs - multiple * rhs]
        pivot_columns.append(column)
        pivot_row += 1
    for coefficients, rhs in equations:
        if not coefficients and rhs:
            raise ValueError("inconsistent affine system")
    if len(pivot_columns) != variable_count:
        raise ValueError("affine system does not have a unique solution")
    solution = [Fraction(0) for _ in range(variable_count)]
    for row_index, column in enumerate(pivot_columns):
        solution[column] = equations[row_index][1]
    for coefficients, rhs, _kind in rows:
        if sum(
            value * solution[column]
            for column, value in coefficients.items()
        ) != rhs:
            raise AssertionError("rational solution failed direct substitution")
    return tuple(solution)


def audit_dictionary(graph, quotient, records, selected_blocks, baselines,
                     first_g):
    class_keys, class_indices = canonical_classes(records, selected_blocks)
    integrability, potential_forms = integrability_rows(
        graph, quotient, records, class_indices, len(class_keys)
    )
    baseline_rows = []
    for baseline in baselines:
        seed = seed_rows(graph, records, class_indices, baseline, first_g)
        structural_rows = integrability + seed
        structural_rank, structural_augmented = sewing.exact_ranks(
            structural_rows, len(class_keys)
        )
        rows = (
            integrability
            + completeness_rows(graph, records, class_indices, baseline)
            + seed
        )
        rank, augmented = sewing.exact_ranks(rows, len(class_keys))
        consistent = rank == augmented
        dimension = len(class_keys) - rank if consistent else None
        solution = (
            exact_unique_solution(rows, len(class_keys))
            if consistent and dimension == 0 else None
        )
        baseline_rows.append({
            **sewing.serializable_baseline(baseline),
            "equation_count": len(rows),
            "coefficient_rank": rank,
            "augmented_rank": augmented,
            "consistent": consistent,
            "coefficient_dimension": dimension,
            "integrability_plus_seed_rank": structural_rank,
            "integrability_plus_seed_augmented_rank": structural_augmented,
            "solution": solution,
        })
    return {
        "blocks": selected_blocks,
        "class_keys": class_keys,
        "class_indices": class_indices,
        "class_count": len(class_keys),
        "integrability_equation_count": len(integrability),
        "root_reachable_component_count": len(potential_forms),
        "baseline_rows": baseline_rows,
        "passes_every_baseline": all(row["consistent"] for row in baseline_rows),
        "unique_every_baseline": all(
            row["coefficient_dimension"] == 0 for row in baseline_rows
        ),
    }


def one_birth_farther_baselines(base_baselines):
    """Extend only laws whose next coupling is fixed; sample generic t7 twice."""
    result = []
    percolation_parameter = {
        "transitive_percolation_t_1_over_2": Fraction(1, 2),
        "transitive_percolation_t_1": Fraction(1),
        "transitive_percolation_t_2": Fraction(2),
    }
    generic_names = {
        "generic_positive_1_2_3_5_7_11_13",
        "generic_positive_3_1_4_1_5_9_2",
    }
    for baseline in base_baselines:
        name = baseline["name"]
        if baseline["kind"] == "uniform":
            result.append(dict(baseline))
        elif name in percolation_parameter:
            parameter = percolation_parameter[name]
            result.append({
                **baseline,
                "couplings": tuple(
                    parameter ** k for k in range(8)
                ),
            })
        elif name in generic_names:
            # Completeness residuals are linear in the newly introduced t7
            # before their nonzero normalization.  Two distinct exact samples
            # therefore certify an identically zero residual for all t7.
            for next_coupling in (Fraction(1), Fraction(17)):
                result.append({
                    **baseline,
                    "name": f"{name}__t7_{next_coupling}",
                    "prefix_name": name,
                    "next_coupling_sample": next_coupling,
                    "couplings": baseline["couplings"] + (next_coupling,),
                })
        else:
            raise AssertionError(f"unclassified baseline {name}")
    return tuple(result)


def system_rows(graph, quotient, records, selected_blocks, baseline, first_g):
    class_keys, class_indices = canonical_classes(records, selected_blocks)
    integrability, _potential_forms = integrability_rows(
        graph, quotient, records, class_indices, len(class_keys)
    )
    rows = (
        integrability
        + completeness_rows(graph, records, class_indices, baseline)
        + seed_rows(graph, records, class_indices, baseline, first_g)
    )
    return class_keys, rows


def satisfies(rows, solution):
    return all(
        sum(
            coefficient * solution[column]
            for column, coefficient in coefficients.items()
        ) == rhs
        for coefficients, rhs, _kind in rows
    )


def decode_preferred_key(key):
    top_values, profile_values = key
    if len(top_values) != 1 or len(profile_values) != 1:
        return None
    profile = profile_values[0]
    if len(profile) != 2:
        return None
    return int(top_values[0]), int(profile[0]), int(profile[1])


def monomial_value(exponents, point):
    b, d, i = point
    return (b ** exponents[0]) * (d ** exponents[1]) * (i ** exponents[2])


def monomial_label(exponents):
    names = ("b", "d", "i")
    pieces = []
    for name, exponent in zip(names, exponents):
        if exponent == 1:
            pieces.append(name)
        elif exponent > 1:
            pieces.append(f"{name}^{exponent}")
    return "1" if not pieces else " ".join(pieces)


def matrix_rank(matrix):
    if not matrix:
        return 0
    width = len(matrix[0])
    rows = [
        (
            {column: Fraction(value) for column, value in enumerate(row)
             if value},
            Fraction(0), "matrix_rank",
        )
        for row in matrix
    ]
    rank, _augmented = sewing.exact_ranks(rows, width)
    return rank


def modular_value(value, prime):
    value = Fraction(value)
    return (
        value.numerator * pow(value.denominator, -1, prime)
    ) % prime


def modular_column_rank(columns, prime):
    """Rank a short list of column vectors without constructing row systems."""
    basis = {}
    for column in columns:
        vector = [modular_value(value, prime) for value in column]
        for pivot in sorted(basis):
            if vector[pivot]:
                multiple = vector[pivot]
                vector = [
                    (left - multiple * right) % prime
                    for left, right in zip(vector, basis[pivot])
                ]
        pivot = next((
            index for index, value in enumerate(vector) if value
        ), None)
        if pivot is None:
            continue
        inverse = pow(vector[pivot], -1, prime)
        basis[pivot] = [value * inverse % prime for value in vector]
    return len(basis)


def minimal_polynomial_family(points, solution_columns):
    """Find the sparsest common cubic monomial span for all baselines."""
    monomials = tuple(sorted(
        (
            (b_power, d_power, i_power)
            for b_power in range(2)
            for d_power in range(4)
            for i_power in range(4)
            if b_power + d_power + i_power <= 3
        ),
        key=lambda exponents: (sum(exponents), exponents),
    ))
    feature_columns = {
        exponents: tuple(
            Fraction(monomial_value(exponents, point)) for point in points
        )
        for exponents in monomials
    }
    target_columns = tuple(tuple(column) for column in solution_columns)
    target_rank = modular_column_rank(target_columns, sewing.PRIMES[0])
    passing = []
    for size in range(target_rank, len(monomials) + 1):
        for selected in itertools.combinations(monomials, size):
            selected_columns = tuple(
                feature_columns[exponents] for exponents in selected
            )
            feature_rank = modular_column_rank(
                selected_columns, sewing.PRIMES[0]
            )
            if feature_rank != size:
                continue
            if modular_column_rank(
                selected_columns + target_columns, sewing.PRIMES[0]
            ) != feature_rank:
                continue
            # Exact two-prime confirmation is applied only to modular survivors.
            feature_matrix = [
                [feature_columns[exponents][row] for exponents in selected]
                for row in range(len(points))
            ]
            combined = [
                feature_matrix[row]
                + [column[row] for column in target_columns]
                for row in range(len(points))
            ]
            if (
                matrix_rank(feature_matrix) == size
                and matrix_rank(combined) == size
            ):
                passing.append(selected)
        if passing:
            break
    if not passing:
        return {
            "target_rank": target_rank,
            "cubic_monomial_count": len(monomials),
            "common_spanning_family_found": False,
        }
    preferred = min(
        passing,
        key=lambda selected: (
            sum(sum(exponents) for exponents in selected),
            tuple(monomial_label(exponents) for exponents in selected),
        ),
    )
    coefficient_rows = []
    for column in target_columns:
        rows = []
        for point, value in zip(points, column):
            rows.append(({
                index: Fraction(monomial_value(exponents, point))
                for index, exponents in enumerate(preferred)
                if monomial_value(exponents, point)
            }, value, "formula_fit"))
        coefficients = exact_unique_solution(rows, len(preferred))
        coefficient_rows.append(coefficients)
    return {
        "target_rank": target_rank,
        "cubic_monomial_count": len(monomials),
        "common_spanning_family_found": True,
        "minimal_monomial_count": len(preferred),
        "passing_minimal_family_count": len(passing),
        "preferred_exponents": preferred,
        "preferred_labels": tuple(
            monomial_label(exponents) for exponents in preferred
        ),
        "baseline_formula_coefficients": tuple(coefficient_rows),
    }


def sparse_indicator_formula(points, baseline_rows):
    active = tuple(
        index for index in range(len(points))
        if any(row["solution"][index] for row in baseline_rows)
    )
    return {
        "active_class_count": len(active),
        "active_points": tuple(points[index] for index in active),
        "all_other_classes_exactly_zero": all(
            not row["solution"][index]
            for row in baseline_rows
            for index in range(len(points))
            if index not in active
        ),
        "baseline_active_coefficients": tuple({
            "name": row["name"],
            "values": tuple(
                fraction_text(row["solution"][index]) for index in active
            ),
        } for row in baseline_rows),
    }


def port_occurrence_ledger(graph, records, selected_blocks, active_points):
    active_points = set(active_points)
    occurrence_counts = defaultdict(int)
    supports = defaultdict(set)
    active_parent_sets = defaultdict(set)
    active_with_newborn_support = 0
    for record in records:
        key = ablation.signature_key(record, selected_blocks)
        point = decode_preferred_key(key)
        parent_stage = graph["representatives"][record["parent_signature"]][1]
        if point in active_points:
            occurrence_counts[(parent_stage, point)] += 1
            supports[(parent_stage, point)].add(record["support"])
            active_parent_sets[parent_stage].add(record["parent_signature"])
            active_with_newborn_support += int(
                bool(record["support"] >> harmonic.OLD_COUNT)
            )
    return {
        "active_occurrences_by_parent_stage_and_port": tuple({
            "parent_stage": stage,
            "point": point,
            "occurrence_count": count,
            "distinct_supports": tuple(sorted(supports[(stage, point)])),
        } for (stage, point), count in sorted(occurrence_counts.items())),
        "parents_with_at_least_one_active_port_by_stage": {
            str(stage): len(parents)
            for stage, parents in sorted(active_parent_sets.items())
        },
        "active_occurrence_count": sum(occurrence_counts.values()),
        "active_occurrences_containing_any_newborn_in_precursor": (
            active_with_newborn_support
        ),
        "all_active_precursors_are_literal_old_archive_supports": (
            active_with_newborn_support == 0
        ),
    }


def root_probability_certificate(graph, records, audit, baselines, first_g,
                                 points):
    root = graph["root_raw"][0][1]
    completion = graph["root_raw"][0][0]
    rows = []
    for baseline, baseline_row in zip(baselines, audit["baseline_rows"]):
        mask, vertex_count, _completion = graph["representatives"][root]
        probabilities = harmonic.probabilities(mask, vertex_count, baseline)
        entries = []
        seen = set()
        for record, class_index in zip(records, audit["class_indices"]):
            if record["parent_signature"] != root or class_index in seen:
                continue
            value = baseline_row["solution"][class_index]
            if not value:
                continue
            seen.add(class_index)
            probability = probabilities[record["support"]]
            seed = first_g[(PARENT_MASK, completion, record["support"])]
            entries.append({
                "point": points[class_index],
                "support": record["support"],
                "root_probability": fraction_text(probability),
                "seed_response": fraction_text(seed),
                "u": fraction_text(value),
                "equals_seed_over_probability": value == seed / probability,
            })
        rows.append({
            "name": baseline["name"],
            "active_root_ports": tuple(entries),
        })
    return tuple(rows)


def serializable_audit(audit):
    result = {
        key: value for key, value in audit.items()
        if key not in {"class_keys", "class_indices", "baseline_rows"}
    }
    result["class_keys"] = tuple(repr(key) for key in audit["class_keys"])
    result["baseline_rows"] = tuple({
        key: (
            tuple(fraction_text(value) for value in row[key])
            if key == "solution" and row[key] is not None else row[key]
        )
        for key in row
    } for row in audit["baseline_rows"])
    return result


def main():
    baselines = harmonic.baseline_specs()
    print("building through parent stage 6", flush=True)
    graph6, quotient6, records6, first_g = build_problem(6)
    audit6 = audit_dictionary(
        graph6, quotient6, records6, PREFERRED_BLOCKS, baselines, first_g
    )
    if not audit6["unique_every_baseline"]:
        raise AssertionError("the current-depth 12-port solution ceased to be unique")
    points = tuple(decode_preferred_key(key) for key in audit6["class_keys"])
    if any(point is None for point in points):
        raise AssertionError("current-depth preferred keys did not decode")
    solution_columns = tuple(
        row["solution"] for row in audit6["baseline_rows"]
    )
    formula = minimal_polynomial_family(points, solution_columns)
    indicator = sparse_indicator_formula(points, audit6["baseline_rows"])
    indicator["root_probability_certificate"] = root_probability_certificate(
        graph6, records6, audit6, baselines, first_g, points
    )
    indicator["occurrence_ledger_through_parent_stage6"] = (
        port_occurrence_ledger(
            graph6, records6, PREFERRED_BLOCKS, indicator["active_points"]
        )
    )
    print("stage-6 classes", audit6["class_count"], flush=True)
    print("formula", formula, flush=True)
    print("indicator", indicator, flush=True)

    print("building through parent stage 7", flush=True)
    graph7, quotient7, records7, first_g7 = build_problem(7)
    baselines7 = one_birth_farther_baselines(baselines)
    audit7 = audit_dictionary(
        graph7, quotient7, records7, PREFERRED_BLOCKS, baselines7, first_g7
    )
    points7 = tuple(decode_preferred_key(key) for key in audit7["class_keys"])
    all_stage7_keys_decode = all(point is not None for point in points7)
    prediction_rows = []
    current_by_baseline = {
        row["name"]: dict(zip(points, row["solution"]))
        for row in audit6["baseline_rows"]
    }
    for baseline, row7 in zip(baselines7, audit7["baseline_rows"]):
        class_keys, rows = system_rows(
            graph7, quotient7, records7, PREFERRED_BLOCKS, baseline, first_g7
        )
        decoded = tuple(decode_preferred_key(key) for key in class_keys)
        if any(point is None for point in decoded):
            predicted = None
            prediction_passes = False
        else:
            source_name = baseline.get("prefix_name", baseline["name"])
            old_values = current_by_baseline[source_name]
            predicted = tuple(
                old_values.get(point, Fraction(0)) for point in decoded
            )
            prediction_passes = satisfies(rows, predicted)
        actual_matches = (
            row7["solution"] == predicted
            if row7["solution"] is not None and predicted is not None else None
        )
        prediction_rows.append({
            "name": baseline["name"],
            "prefix_name": baseline.get("prefix_name", baseline["name"]),
            "next_coupling_sample": (
                fraction_text(baseline["next_coupling_sample"])
                if "next_coupling_sample" in baseline else None
            ),
            "indicator_prediction_well_defined": predicted is not None,
            "indicator_prediction_satisfies_all_equations": prediction_passes,
            "unique_solution_matches_prediction": actual_matches,
            "predicted_solution": (
                tuple(fraction_text(value) for value in predicted)
                if predicted is not None else None
            ),
        })
    stage_counts = {
        str(stage): len(signatures)
        for stage, signatures in graph7["states_by_stage"].items()
    }
    extension = {
        "maximum_parent_stage": 7,
        "baseline_extension_protocol": (
            "uniform unchanged; transitive-percolation sequences extended analytically; each finite generic prefix sampled at t7=1 and t7=17, which certifies its linear unnormalized completeness residual"
        ),
        "canonical_state_counts": stage_counts,
        "quotient_component_count": len(quotient7["components"]),
        "readable_transition_occurrence_count": len(records7),
        "occurrences_with_multiple_embedding_profiles": sum(
            len(record["embedding_profile_set"]) > 1 for record in records7
        ),
        "preferred_keys_all_decode_to_single_b_d_i": all_stage7_keys_decode,
        "new_points_beyond_stage6": tuple(sorted(
            set(point for point in points7 if point is not None) - set(points)
        )),
        "audit": serializable_audit(audit7),
        "indicator_prediction_rows": prediction_rows,
        "indicator_occurrence_ledger": port_occurrence_ledger(
            graph7, records7, PREFERRED_BLOCKS, indicator["active_points"]
        ),
        "indicator_formula_survives_one_birth_farther": all(
            row["indicator_prediction_satisfies_all_equations"]
            for row in prediction_rows
        ),
        "generic_t7_existence_certified_for_all_values_by_linear_residual": all(
            row["indicator_prediction_satisfies_all_equations"]
            for row in prediction_rows
            if row["next_coupling_sample"] is not None
        ),
    }
    print(
        "stage-7 parent extension states", stage_counts,
        "components", len(quotient7["components"]),
        "records", len(records7),
        "classes", audit7["class_count"],
        flush=True,
    )
    print(
        "extension pass", audit7["passes_every_baseline"],
        "unique", audit7["unique_every_baseline"],
        "indicator survives",
        extension["indicator_formula_survives_one_birth_farther"],
        flush=True,
    )

    preliminary = {
        "experiment": "exact minimal transaction-port coefficient solution",
        "preferred_blocks": PREFERRED_BLOCKS,
        "current_depth": serializable_audit(audit6),
        "current_points": points,
        "polynomial_formula_search": {
            key: (
                tuple(tuple(fraction_text(value) for value in row) for row in value)
                if key == "baseline_formula_coefficients" else value
            )
            for key, value in formula.items()
        },
        "sparse_indicator_formula": indicator,
        "one_birth_farther": extension,
        "decision": {
            "twelve_point_polynomial_fit_rejected_as_closed_law": (
                formula.get("minimal_monomial_count") == len(points)
            ),
            "closed_sparse_indicator_law_found": (
                indicator["active_class_count"] == 2
                and indicator["all_other_classes_exactly_zero"]
            ),
            "indicator_law_survives_one_birth_farther": extension[
                "indicator_formula_survives_one_birth_farther"
            ],
            "extended_solution_unique_for_every_fully_specified_or_sampled_baseline": audit7[
                "unique_every_baseline"
            ],
            "generic_unspecified_t7_scope": (
                "existence is certified for every t7 by the degree-one unnormalized completeness residual; uniqueness is checked at t7=1 and t7=17 and is generic apart from possible exceptional roots"
            ),
        },
    }
    path = HERE / "completion_location_transaction_law_gate.json"
    path.write_text(json.dumps(preliminary, indent=2), encoding="utf-8")
    print("saved", path, flush=True)


if __name__ == "__main__":
    main()
