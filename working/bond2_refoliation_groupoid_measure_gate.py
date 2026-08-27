"""Refoliation-groupoid orbit-measure gate for the bond-two cylinder.

The preceding cap gate found that representative-path contraction is cap
covariant while coherent path counting is not.  This gate asks whether the
existing axioms derive one of those aggregations.

Objects of a completion groupoid are natural completion orders.  Generating
arrows swap adjacent incomparable births.  DGC makes the amplitude constant on
each connected groupoid.  A groupoid-invariant linear contraction therefore
has the form

    L_N(x) = mu_N sum_i x_i,

and acts on a DGC-constant amplitude by q_N = N mu_N.  Independent gluing only
requires q_(mn) = q_m q_n.  The code verifies the groupoids in the complete
five/six-event cap census, solves the finite gluing equations, and tests which
surviving measures yield a cap-independent physical effect.
"""

from __future__ import annotations

import json
import math
import sys
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import bond2_cap_covariance_gate as cap  # noqa: E402


TOL = 1.0e-10
JSON_PATH = HERE / "bond2_refoliation_groupoid_measure_gate.json"
MAX_GLUE_INTEGER = 36
ALPHAS = (-1.0, -0.5, 0.0, 0.5, 1.0, 2.0)


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def incomparable(first, second, relation):
    return (first, second) not in relation and (second, first) not in relation


def extension_graph(orders, relation):
    orders = tuple(orders)
    index = {order: position for position, order in enumerate(orders)}
    adjacency = [set() for _order in orders]
    for position, order in enumerate(orders):
        for swap in range(len(order) - 1):
            first, second = order[swap:swap + 2]
            if not incomparable(first, second, relation):
                continue
            changed = list(order)
            changed[swap], changed[swap + 1] = changed[swap + 1], changed[swap]
            target = index.get(tuple(changed))
            if target is not None:
                adjacency[position].add(target)
                adjacency[target].add(position)
    return tuple(frozenset(row) for row in adjacency)


def graph_components(adjacency):
    unseen = set(range(len(adjacency)))
    components = []
    while unseen:
        start = min(unseen)
        queue = deque((start,))
        unseen.remove(start)
        component = []
        while queue:
            current = queue.popleft()
            component.append(current)
            for target in adjacency[current]:
                if target in unseen:
                    unseen.remove(target)
                    queue.append(target)
        components.append(tuple(sorted(component)))
    return tuple(components)


def graph_diameter(adjacency):
    if not adjacency:
        return 0
    diameter = 0
    for start in range(len(adjacency)):
        distances = {start: 0}
        queue = deque((start,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in distances:
                    distances[target] = distances[current] + 1
                    queue.append(target)
        if len(distances) != len(adjacency):
            return math.inf
        diameter = max(diameter, max(distances.values()))
    return diameter


def groupoid_census(censuses):
    rows = []
    multiplicities = Counter()
    disconnected = 0
    maximum_diameter = 0
    for size, census in censuses.items():
        for future_index, future in enumerate(census["rows"]):
            for stem_index, stem in enumerate(future["stems"]):
                adjacency = extension_graph(
                    stem["completion_orders"], future["relation"]
                )
                components = graph_components(adjacency)
                diameter = graph_diameter(adjacency)
                disconnected += int(len(components) != 1)
                maximum_diameter = max(maximum_diameter, diameter)
                multiplicities[len(adjacency)] += 1
                rows.append({
                    "size": size,
                    "future_index": future_index,
                    "stem_index": stem_index,
                    "kind": stem["kind"],
                    "object_count": len(adjacency),
                    "generating_edge_count": sum(map(len, adjacency)) // 2,
                    "component_count": len(components),
                    "diameter": diameter,
                })
    return {
        "groupoid_count": len(rows),
        "object_count_histogram": dict(sorted(multiplicities.items())),
        "disconnected_groupoids": disconnected,
        "maximum_swap_graph_diameter": maximum_diameter,
        "rows": rows,
    }


def prime_numbers(limit):
    output = []
    for value in range(2, limit + 1):
        if all(value % prime for prime in output
               if prime * prime <= value):
            output.append(value)
    return tuple(output)


def exact_integer_rank(rows):
    """Exact Gaussian rank for the small integer constraint matrices."""
    if not rows:
        return 0
    matrix = [
        [Fraction(int(round(value))) for value in row]
        for row in rows
    ]
    row_count = len(matrix)
    column_count = len(matrix[0])
    pivot_row = 0
    for column in range(column_count):
        pivot = next(
            (row for row in range(pivot_row, row_count)
             if matrix[row][column]),
            None,
        )
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        scale = matrix[pivot_row][column]
        matrix[pivot_row] = [value / scale for value in matrix[pivot_row]]
        for row in range(row_count):
            if row == pivot_row or not matrix[row][column]:
                continue
            factor = matrix[row][column]
            matrix[row] = [
                value - factor * pivot_value
                for value, pivot_value in zip(matrix[row], matrix[pivot_row])
            ]
        pivot_row += 1
        if pivot_row == row_count:
            break
    return pivot_row


def gluing_log_system(limit):
    """Solve x_(mn)=x_m+x_n for positive q_n=exp(x_n), q_1=1."""
    integers = tuple(range(2, limit + 1))
    index = {value: position for position, value in enumerate(integers)}
    rows = []
    for first in range(2, limit + 1):
        for second in range(first, limit + 1):
            product = first * second
            if product > limit:
                break
            row = np.zeros(len(integers))
            row[index[product]] += 1.0
            row[index[first]] -= 1.0
            row[index[second]] -= 1.0
            rows.append(row)
    design = np.asarray(rows)
    numerical_rank = int(np.linalg.matrix_rank(design, tol=TOL))
    rank = exact_integer_rank(rows)
    nullity = len(integers) - rank
    primes = prime_numbers(limit)
    return {
        "maximum_integer": limit,
        "variable_count": len(integers),
        "equation_count": len(rows),
        "rank": rank,
        "numerical_rank": numerical_rank,
        "exact_and_numerical_ranks_agree": rank == numerical_rank,
        "nullity": nullity,
        "prime_count": len(primes),
        "free_prime_generators": primes,
        "nullity_equals_prime_count": nullity == len(primes),
    }


def generated_monoid_gluing_system(generators, limit):
    """Gluing system on the multiplicative monoid visible to the cap census."""
    values = {1}
    frontier = {1}
    while frontier:
        new_frontier = set()
        for value in frontier:
            for generator in generators:
                product = value * generator
                if product <= limit and product not in values:
                    values.add(product)
                    new_frontier.add(product)
        frontier = new_frontier
    integers = tuple(sorted(values - {1}))
    index = {value: position for position, value in enumerate(integers)}
    rows = []
    for first in values:
        for second in values:
            if first > second or first == 1 or second == 1:
                continue
            product = first * second
            if product not in values:
                continue
            row = np.zeros(len(integers))
            row[index[product]] += 1.0
            row[index[first]] -= 1.0
            row[index[second]] -= 1.0
            rows.append(row)
    design = np.asarray(rows)
    numerical_rank = int(np.linalg.matrix_rank(design, tol=TOL))
    rank = exact_integer_rank(rows)
    nullity = len(integers) - rank
    return {
        "generators": tuple(generators),
        "maximum_integer": limit,
        "monoid_elements": tuple(sorted(values)),
        "variable_count": len(integers),
        "equation_count": len(rows),
        "rank": rank,
        "numerical_rank": numerical_rank,
        "exact_and_numerical_ranks_agree": rank == numerical_rank,
        "nullity": nullity,
        "nullity_equals_generator_count": nullity == len(generators),
    }


def q_power(multiplicity, alpha):
    return float(multiplicity) ** float(alpha)


def candidate_axiom_residuals(alpha, limit=MAX_GLUE_INTEGER):
    gluing = 0.0
    additivity = 0.0
    for first in range(1, limit + 1):
        for second in range(1, limit + 1):
            if first * second <= limit:
                gluing = max(gluing, abs(
                    q_power(first * second, alpha)
                    - q_power(first, alpha) * q_power(second, alpha)
                ))
            if first + second <= limit:
                additivity = max(additivity, abs(
                    q_power(first + second, alpha)
                    - q_power(first, alpha) - q_power(second, alpha)
                ))
    morita = max(
        abs(q_power(value, alpha) - 1.0)
        for value in range(1, limit + 1)
    )
    isometry = max(
        abs(q_power(value, alpha) - math.sqrt(value))
        for value in range(1, limit + 1)
    )
    return {
        "alpha": alpha,
        "gluing_residual": gluing,
        "counting_additivity_residual": additivity,
        "Morita_point_equivalence_residual": morita,
        "invariant_ray_isometry_residual": isometry,
    }


def cap_effects_for_alpha(censuses, alpha):
    family_effects = {
        family: [] for family in cap.peer.coupling_families()
    }
    minimum_effect_eigenvalue = float("inf")
    minimum_complement_eigenvalue = float("inf")
    maximum_dgc_residual = 0.0
    ratios = set()
    pair_count = 0
    for census in censuses.values():
        for future in census["rows"]:
            chain_stems = [row for row in future["stems"]
                           if row["kind"] == "chain"]
            vee_stems = [row for row in future["stems"]
                         if row["kind"] == "vee"]
            for chain in chain_stems:
                for vee in vee_stems:
                    pair_count += 1
                    chain_count = chain["completion_count"]
                    vee_count = vee["completion_count"]
                    ratios.add((chain_count, vee_count))
                    for family, couplings in cap.peer.coupling_families().items():
                        rows = cap.pair_cap_rows(
                            chain, vee, future["relation"], couplings
                        )
                        row = np.asarray((
                            q_power(chain_count, alpha) * rows["representative"][0],
                            q_power(vee_count, alpha) * rows["representative"][1],
                        ), dtype=complex)
                        effect = cap.normalized_effect(row)
                        family_effects[family].append(effect)
                        minimum_effect_eigenvalue = min(
                            minimum_effect_eigenvalue,
                            float(np.linalg.eigvalsh(effect).min()),
                        )
                        minimum_complement_eigenvalue = min(
                            minimum_complement_eigenvalue,
                            float(np.linalg.eigvalsh(np.eye(2) - effect).min()),
                        )
                        maximum_dgc_residual = max(
                            maximum_dgc_residual,
                            rows["chain_amplitudes"][
                                "maximum_completion_DGC_residual"
                            ],
                            rows["vee_amplitudes"][
                                "maximum_completion_DGC_residual"
                            ],
                        )
    spreads = {}
    for family, effects in family_effects.items():
        spreads[family] = max(
            cap.projective_distance(first, second)
            for first in effects for second in effects
        )
    return {
        "alpha": alpha,
        "cap_pair_count": pair_count,
        "completion_count_pairs": tuple(sorted(ratios)),
        "family_projective_spreads": spreads,
        "maximum_projective_spread": max(spreads.values()),
        "minimum_effect_eigenvalue": minimum_effect_eigenvalue,
        "minimum_complement_eigenvalue": minimum_complement_eigenvalue,
        "maximum_DGC_residual": maximum_dgc_residual,
    }


def exact_covariance_certificate(count_pairs):
    ratios = {
        (first, second) for first, second in count_pairs
    }
    has_unit_ratio = any(first == second for first, second in ratios)
    has_nonunit_ratio = any(first != second for first, second in ratios)
    return {
        "contains_unit_completion_ratio": has_unit_ratio,
        "contains_nonunit_completion_ratio": has_nonunit_ratio,
        "contains_all_pairs_from_1_2_3": ratios == {
            (first, second)
            for first in (1, 2, 3) for second in (1, 2, 3)
        },
        "general_multiplicative_equations": (
            "relative q(N_C)/q(N_V) must equal its (1,1) value; "
            "pairs (2,1) and (3,1) force q_2=q_3=1"
        ),
        "unique_solution_on_observed_monoid": "q_2 = q_3 = 1",
        "power_family_equation": (
            "for q_N=N^alpha, 2^alpha=3^alpha=1"
        ),
        "unique_real_power_solution": "alpha = 0",
        "local_cap_covariance_selects_Morita_quotient_on_observed_monoid": (
            ratios == {
                (first, second)
                for first in (1, 2, 3) for second in (1, 2, 3)
            }
        ),
        "local_cap_covariance_selects_Morita_quotient_within_power_family": (
            has_unit_ratio and has_nonunit_ratio
        ),
    }


def main():
    censuses = {
        size: cap.common_future_representatives(size) for size in (5, 6)
    }
    groupoids = groupoid_census(censuses)
    gluing = gluing_log_system(MAX_GLUE_INTEGER)
    observed_monoid = generated_monoid_gluing_system((2, 3), 729)
    axiom_candidates = {
        "Morita_gauge_quotient": candidate_axiom_residuals(0.0),
        "Hilbert_normalized_quotient": candidate_axiom_residuals(0.5),
        "raw_coherent_counting": candidate_axiom_residuals(1.0),
    }
    alpha_census = {
        str(alpha): cap_effects_for_alpha(censuses, alpha)
        for alpha in ALPHAS
    }
    certificate = exact_covariance_certificate(
        alpha_census["0.0"]["completion_count_pairs"]
    )

    base_axioms_unique = gluing["nullity"] == 0
    local_selected = (
        alpha_census["0.0"]["maximum_projective_spread"] < TOL
        and all(
            row["maximum_projective_spread"] > TOL
            for key, row in alpha_census.items() if key != "0.0"
        )
        and certificate[
            "local_cap_covariance_selects_Morita_quotient_on_observed_monoid"
        ]
    )
    decision = {
        "all_completion_swap_groupoids_connected": (
            groupoids["disconnected_groupoids"] == 0
        ),
        "DGC_gluing_strong_positivity_select_unique_orbit_measure": (
            base_axioms_unique
        ),
        "positive_completely_multiplicative_measure_family_survives": (
            gluing["nullity"] > 0
        ),
        "local_cap_covariance_selects_Morita_measure_within_power_family": (
            local_selected
        ),
        "local_cap_covariance_selects_Morita_measure_on_observed_monoid": (
            certificate[
                "local_cap_covariance_selects_Morita_quotient_on_observed_monoid"
            ]
        ),
        "local_measurement_is_derived_without_extra_axiom": False,
        "interpretation_remains_additional_structure": not base_axioms_unique,
    }
    verdict = (
        "DGC, independent gluing, and strong positivity do not select an orbit "
        "measure. Morita/gauge, Hilbert-isometric, and raw-counting contractions "
        "all survive those axioms. Requiring local cap covariance uniquely "
        "selects the Morita quotient within q_N=N^alpha, but that requirement "
        "is the local-measurement interpretation unless Morita invariance is "
        "independently elevated to a gauge axiom."
    )
    result = {
        "experiment": (
            "bond-two refoliation groupoid orbit-measure uniqueness gate"
        ),
        "premortem": {
            "analytical_first": (
                "solve q_(mn)=q_m q_n before using the cap census"
            ),
            "observable": (
                "normalized two-arm cap effect and its projective spread"
            ),
            "smuggled_assumption": (
                "Morita, isometric, and counting contractions are separated"
            ),
            "algorithm_artifact": (
                "every completion swap graph is built from all orders"
            ),
            "effect_size": "deterministic feasible dimension and cap distance",
            "simplest_alternative": (
                "positivity leaves a cone of multiplicative measures"
            ),
            "falsifier": (
                "zero projective gluing nullity would establish uniqueness"
            ),
        },
        "groupoid_census": groupoids,
        "gluing_log_system": gluing,
        "observed_monoid_gluing_system": observed_monoid,
        "candidate_axiom_residuals": axiom_candidates,
        "power_family_cap_census": alpha_census,
        "exact_covariance_certificate": certificate,
        "decision": decision,
        "verdict": verdict,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== refoliation groupoid orbit-measure gate ===")
    print("groupoids / disconnected:", groupoids["groupoid_count"],
          groupoids["disconnected_groupoids"])
    print("object-count histogram:", groupoids["object_count_histogram"])
    print("gluing log nullity / primes:", gluing["nullity"],
          gluing["prime_count"])
    print("observed monoid nullity / generators:",
          observed_monoid["nullity"], len(observed_monoid["generators"]))
    print("max cap spread by alpha:", {
        alpha: alpha_census[str(alpha)]["maximum_projective_spread"]
        for alpha in ALPHAS
    })
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
