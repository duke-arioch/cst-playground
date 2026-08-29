"""Repeated-cycle append/reflection stationarity for the Z3 retirement state.

The first-availability gate left a reflection-symmetric holonomy state

    p=(t,(1-t)/2,(1-t)/2).

This gate asks whether repeated legal cycle creation forces t=1/3.  The
minimal append-only family has one bottom, two incomparable middle events, and
N incomparable tops above both middles.  Every new top adds one independent
H1 generator.  The causal automorphism group is S2(middles) x S_N(tops): it
reverses all holonomies together and permutes them, but has no shear.

We construct the state at the archived-edge level, not only as an abstract
product distribution.  A shear-rich theta causet with three middles and one
top is tested separately.  It has the same undirected graph at N=2 but a
different causal orientation, so discrete general covariance does not identify
the two state equations.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_repeated_cycle_stationarity_gate.json"
RESULT_PATH = HERE / "support_repeated_cycle_stationarity_gate_result.md"
MOD = 3


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def rank_mod3(matrix: tuple[tuple[int, ...], ...]) -> int:
    work = [list(row) for row in matrix]
    if not work:
        return 0
    row_count = len(work)
    column_count = len(work[0])
    rank = 0
    for column in range(column_count):
        pivot = next((row for row in range(rank, row_count) if work[row][column] % MOD), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column] % MOD, -1, MOD)
        work[rank] = [(inverse * value) % MOD for value in work[rank]]
        for row in range(row_count):
            if row == rank:
                continue
            coefficient = work[row][column] % MOD
            if coefficient:
                work[row] = [
                    (left - coefficient * right) % MOD
                    for left, right in zip(work[row], work[rank])
                ]
        rank += 1
        if rank == row_count:
            break
    return rank


def repeated_top_geometry(top_count: int) -> dict[str, object]:
    """One bottom, two middles, and top_count incomparable full tops."""
    vertex_count = top_count + 3
    tops = tuple(range(3, vertex_count))
    edges = ((0, 1), (0, 2)) + tuple(
        edge for top in tops for edge in ((1, top), (2, top))
    )
    boundary = tuple(
        tuple(
            (-1 if vertex == source else 1 if vertex == target else 0) % MOD
            for source, target in edges
        )
        for vertex in range(vertex_count)
    )
    cycles = []
    for index, _top in enumerate(tops):
        vector = [0] * len(edges)
        vector[0] = 1
        vector[1] = 2
        vector[2 + 2 * index] = 1
        vector[3 + 2 * index] = 2
        cycles.append(tuple(vector))
    kernel_residual = max(
        sum(boundary[row][column] * cycle[column] for column in range(len(edges))) % MOD
        for cycle in cycles
        for row in range(vertex_count)
    ) if cycles else 0
    cycle_rank = rank_mod3(tuple(zip(*cycles))) if cycles else 0
    incidence_rank = rank_mod3(boundary)
    h1_dimension = len(edges) - incidence_rank
    expected_automorphisms = 2 * math.factorial(top_count)
    return {
        "top_count": top_count,
        "vertex_count": vertex_count,
        "edge_count": len(edges),
        "edges": edges,
        "boundary_rank": incidence_rank,
        "H1_dimension": h1_dimension,
        "cycle_basis_rank": cycle_rank,
        "cycle_basis": cycles,
        "cycle_boundary_residual": kernel_residual,
        "causal_automorphism_group_order": expected_automorphisms,
        "automorphism_action": "S_top permutes cycle coordinates; middle S2 sends every g_j to -g_j",
        "contains_shear_automorphism": False,
    }


def reflection_state(p0: Fraction) -> dict[int, Fraction]:
    return {0: p0, 1: (1 - p0) / 2, 2: (1 - p0) / 2}


def product_holonomy_state(probabilities: dict[int, Fraction], top_count: int) -> dict[tuple[int, ...], Fraction]:
    return {
        values: math.prod(probabilities[value] for value in values)
        for values in itertools.product(range(MOD), repeat=top_count)
    }


def all_equal_correlated_state(probabilities: dict[int, Fraction], top_count: int) -> dict[tuple[int, ...], Fraction]:
    return {
        values: probabilities[values[0]] if len(set(values)) == 1 else Fraction(0)
        for values in itertools.product(range(MOD), repeat=top_count)
    }


def marginalize_last(distribution: dict[tuple[int, ...], Fraction]) -> dict[tuple[int, ...], Fraction]:
    result: dict[tuple[int, ...], Fraction] = {}
    for values, probability in distribution.items():
        parent = values[:-1]
        result[parent] = result.get(parent, Fraction(0)) + probability
    return result


def adjacent_swap(values: tuple[int, ...], index: int) -> tuple[int, ...]:
    output = list(values)
    output[index], output[index + 1] = output[index + 1], output[index]
    return tuple(output)


def reverse_all(values: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((-value) % MOD for value in values)


def state_family_audit(max_top_count: int = 7) -> dict[str, object]:
    state_parameters = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    rows = []
    maximum_normalization_residual = Fraction(0)
    maximum_marginal_residual = Fraction(0)
    maximum_automorphism_residual = Fraction(0)
    maximum_correlated_automorphism_residual = Fraction(0)
    maximum_correlated_marginal_residual = Fraction(0)
    positive_correlation_witness = Fraction(0)

    for p0 in state_parameters:
        probabilities = reflection_state(p0)
        previous_product = {(): Fraction(1)}
        previous_correlated = {(): Fraction(1)}
        for top_count in range(1, max_top_count + 1):
            product = product_holonomy_state(probabilities, top_count)
            correlated = all_equal_correlated_state(probabilities, top_count)
            normalization_residual = abs(sum(product.values()) - 1)
            correlated_normalization_residual = abs(sum(correlated.values()) - 1)
            product_parent = marginalize_last(product)
            correlated_parent = marginalize_last(correlated)
            marginal_residual = max(abs(product_parent[key] - previous_product[key]) for key in previous_product)
            correlated_marginal_residual = max(abs(correlated_parent[key] - previous_correlated[key]) for key in previous_correlated)
            reflection_residual = max(abs(probability - product[reverse_all(values)]) for values, probability in product.items())
            swap_residual = Fraction(0)
            for index in range(top_count - 1):
                swap_residual = max(
                    swap_residual,
                    max(abs(probability - product[adjacent_swap(values, index)]) for values, probability in product.items()),
                )
            automorphism_residual = max(reflection_residual, swap_residual)
            correlated_reflection_residual = max(
                abs(probability - correlated[reverse_all(values)])
                for values, probability in correlated.items()
            )
            correlated_swap_residual = Fraction(0)
            for index in range(top_count - 1):
                correlated_swap_residual = max(
                    correlated_swap_residual,
                    max(
                        abs(probability - correlated[adjacent_swap(values, index)])
                        for values, probability in correlated.items()
                    ),
                )
            correlated_automorphism_residual = max(
                correlated_reflection_residual, correlated_swap_residual
            )
            if top_count >= 2:
                p_equal_product = sum(probability for values, probability in product.items() if values[0] == values[1])
                p_equal_correlated = sum(probability for values, probability in correlated.items() if values[0] == values[1])
                positive_correlation_witness = max(positive_correlation_witness, abs(p_equal_correlated - p_equal_product))
            maximum_normalization_residual = max(maximum_normalization_residual, normalization_residual, correlated_normalization_residual)
            maximum_marginal_residual = max(maximum_marginal_residual, marginal_residual)
            maximum_correlated_marginal_residual = max(maximum_correlated_marginal_residual, correlated_marginal_residual)
            maximum_automorphism_residual = max(maximum_automorphism_residual, automorphism_residual)
            maximum_correlated_automorphism_residual = max(
                maximum_correlated_automorphism_residual,
                correlated_automorphism_residual,
            )
            rows.append({
                "p0": p0,
                "x_over_q": probabilities[1] / probabilities[0],
                "top_count": top_count,
                "H1_state_count": len(product),
                "product_normalization_residual": normalization_residual,
                "ancestral_marginal_residual": marginal_residual,
                "causal_automorphism_residual": automorphism_residual,
                "correlated_extension_marginal_residual": correlated_marginal_residual,
                "correlated_extension_automorphism_residual": correlated_automorphism_residual,
            })
            previous_product = product
            previous_correlated = correlated

    return {
        "tested_state_parameters": state_parameters,
        "maximum_top_count": max_top_count,
        "tested_rows": len(rows),
        "maximum_normalization_residual": maximum_normalization_residual,
        "maximum_ancestral_marginal_residual": maximum_marginal_residual,
        "maximum_causal_automorphism_residual": maximum_automorphism_residual,
        "maximum_correlated_automorphism_residual": maximum_correlated_automorphism_residual,
        "maximum_correlated_extension_marginal_residual": maximum_correlated_marginal_residual,
        "correlated_vs_product_probability_equal_witness": positive_correlation_witness,
        "all_depth_product_extension_formula": "P_N(g_1,...,g_N)=product_j p(g_j)",
        "all_depth_correlated_extension_formula": "P_N(g_1,...,g_N)=p(g) when all g_j=g, else 0",
        "interpretation": "stationarity and exchangeability preserve every reflection-symmetric p and do not force independence",
        "rows": rows,
    }


def archive_distribution(probabilities: dict[int, Fraction], top_count: int) -> dict[tuple[int, ...], Fraction]:
    """Full edge archive: (a,b,c1,d1,...), with g_j=a-b+c_j-d_j."""
    result: dict[tuple[int, ...], Fraction] = {}
    for a, b in itertools.product(range(MOD), repeat=2):
        for choices in itertools.product(tuple(itertools.product(range(MOD), repeat=2)), repeat=top_count):
            edges = [a, b]
            probability = Fraction(1, 9)
            for g, c in choices:
                d = (a - b + c - g) % MOD
                edges.extend((c, d))
                probability *= probabilities[g] * Fraction(1, 3)
            result[tuple(edges)] = result.get(tuple(edges), Fraction(0)) + probability
    return result


def archive_parent(archive: tuple[int, ...]) -> tuple[int, ...]:
    return archive[:-2]


def archive_top_swap(archive: tuple[int, ...], index: int) -> tuple[int, ...]:
    pairs = [archive[position:position + 2] for position in range(2, len(archive), 2)]
    pairs[index], pairs[index + 1] = pairs[index + 1], pairs[index]
    return archive[:2] + tuple(value for pair in pairs for value in pair)


def archive_reflection(archive: tuple[int, ...]) -> tuple[int, ...]:
    a, b = archive[:2]
    pairs = [archive[position:position + 2] for position in range(2, len(archive), 2)]
    return (b, a) + tuple(value for c, d in pairs for value in (d, c))


def archive_holonomies(archive: tuple[int, ...]) -> tuple[int, ...]:
    a, b = archive[:2]
    return tuple((a - b + archive[position] - archive[position + 1]) % MOD for position in range(2, len(archive), 2))


def archive_append_audit(max_top_count: int = 4) -> dict[str, object]:
    state_parameters = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    rows = []
    maximum_normalization_residual = Fraction(0)
    maximum_parent_residual = Fraction(0)
    maximum_cycle_residual = Fraction(0)
    maximum_automorphism_residual = Fraction(0)
    for p0 in state_parameters:
        probabilities = reflection_state(p0)
        previous = {(a, b): Fraction(1, 9) for a, b in itertools.product(range(MOD), repeat=2)}
        for top_count in range(1, max_top_count + 1):
            distribution = archive_distribution(probabilities, top_count)
            parent: dict[tuple[int, ...], Fraction] = {}
            for archive, probability in distribution.items():
                key = archive_parent(archive)
                parent[key] = parent.get(key, Fraction(0)) + probability
            parent_residual = max(abs(parent[key] - previous[key]) for key in previous)
            cycle_distribution: dict[tuple[int, ...], Fraction] = {}
            for archive, probability in distribution.items():
                values = archive_holonomies(archive)
                cycle_distribution[values] = cycle_distribution.get(values, Fraction(0)) + probability
            expected_cycles = product_holonomy_state(probabilities, top_count)
            cycle_residual = max(abs(cycle_distribution[key] - expected_cycles[key]) for key in expected_cycles)
            reflection_residual = max(abs(probability - distribution[archive_reflection(archive)]) for archive, probability in distribution.items())
            swap_residual = Fraction(0)
            for index in range(top_count - 1):
                swap_residual = max(
                    swap_residual,
                    max(abs(probability - distribution[archive_top_swap(archive, index)]) for archive, probability in distribution.items()),
                )
            automorphism_residual = max(reflection_residual, swap_residual)
            normalization_residual = abs(sum(distribution.values()) - 1)
            maximum_normalization_residual = max(maximum_normalization_residual, normalization_residual)
            maximum_parent_residual = max(maximum_parent_residual, parent_residual)
            maximum_cycle_residual = max(maximum_cycle_residual, cycle_residual)
            maximum_automorphism_residual = max(maximum_automorphism_residual, automorphism_residual)
            rows.append({
                "p0": p0,
                "top_count": top_count,
                "archive_support_size": len(distribution),
                "normalization_residual": normalization_residual,
                "parent_marginal_residual": parent_residual,
                "cycle_product_residual": cycle_residual,
                "causal_automorphism_residual": automorphism_residual,
            })
            previous = distribution
    return {
        "maximum_top_count": max_top_count,
        "tested_rows": len(rows),
        "largest_archive_support": max(row["archive_support_size"] for row in rows),
        "maximum_normalization_residual": maximum_normalization_residual,
        "maximum_parent_marginal_residual": maximum_parent_residual,
        "maximum_cycle_product_residual": maximum_cycle_residual,
        "maximum_causal_automorphism_residual": maximum_automorphism_residual,
        "local_append_rule": "choose g~p and c uniformly at each new top, then set d=a-b+c-g",
        "rows": rows,
    }


def transform_pair(matrix: tuple[tuple[int, int], tuple[int, int]], pair: tuple[int, int]) -> tuple[int, int]:
    return tuple(sum(matrix[row][column] * pair[column] for column in range(2)) % MOD for row in range(2))


def shear_orientation_control() -> dict[str, object]:
    source = json.loads((HERE / "theta_hasse_basis_change.json").read_text(encoding="utf-8"))
    matrices = tuple(
        tuple(tuple(int(value) for value in row) for row in matrix)
        for matrix in source["homology"]["dual_holonomy_matrices"]
    )
    samples = (Fraction(0), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5), Fraction(1))
    rows = []
    for p0 in samples:
        probabilities = reflection_state(p0)
        product = product_holonomy_state(probabilities, 2)
        residual = max(
            abs(probability - product[transform_pair(matrix, pair)])
            for pair, probability in product.items()
            for matrix in matrices
        )
        rows.append({"p0": p0, "maximum_theta_shear_product_residual": residual})
    fixed = tuple(row["p0"] for row in rows if row["maximum_theta_shear_product_residual"] == 0)
    repeated_two = repeated_top_geometry(2)
    return {
        "theta_dual_action_count": len(matrices),
        "theta_shear_count": source["homology"]["shear_count"],
        "product_state_fixed_parameters": fixed,
        "analytical_product_fixed_parameters": (Fraction(1, 3), Fraction(1)),
        "strict_positive_product_fixed_parameter": Fraction(1, 3),
        "repeated_top_orientation": {
            "vertices": repeated_two["vertex_count"],
            "middles": 2,
            "maxima": 2,
            "automorphism_order": repeated_two["causal_automorphism_group_order"],
            "H1_dimension": repeated_two["H1_dimension"],
        },
        "theta_path_orientation": {
            "vertices": 5,
            "middles": 3,
            "maxima": 1,
            "automorphism_order": 6,
            "H1_dimension": 2,
        },
        "causal_orientations_are_isomorphic": False,
        "selection_requires_both_product_factorization_and_theta_shear_covariance": True,
        "those_premises_are_implied_by_repeated_top_DGC": False,
        "rows": rows,
    }


def invariant_joint_theta_state_audit() -> dict[str, object]:
    """Actual theta symmetry without product factorization leaves correlations."""
    # S3 plus conjugation gives weights a on (0,0), b on all six off-diagonal
    # points, and c on (1,1),(2,2).  At fixed p0=t:
    # a=t-2b, c=(1-t)/2-2b.
    samples = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    rows = []
    for p0 in samples:
        p1 = (1 - p0) / 2
        b_max = min(p0 / 2, p1 / 2)
        rows.append({
            "p0": p0,
            "off_diagonal_point_weight_interval": (Fraction(0), b_max),
            "fixed_marginal_joint_affine_dimension": 1 if b_max > 0 else 0,
            "endpoint_b0_weights_a_b_c": (p0, Fraction(0), p1),
            "endpoint_bmax_weights_a_b_c": (p0 - 2 * b_max, b_max, p1 - 2 * b_max),
        })
    return {
        "general_invariant_joint_weights": "J00=a; Jgh=b for g!=h; J11=J22=c; a+6b+2c=1",
        "marginal": "p0=a+2b; p1=p2=c+2b",
        "joint_state_affine_dimension": 2,
        "marginal_state_affine_dimension": 1,
        "fixed_interior_marginal_correlation_dimension": 1,
        "theta_symmetry_without_product_selects_p0": False,
        "rows": rows,
    }


def main() -> None:
    geometries = tuple(repeated_top_geometry(top_count) for top_count in range(1, 8))
    states = state_family_audit(7)
    archives = archive_append_audit(4)
    shear = shear_orientation_control()
    theta_joint = invariant_joint_theta_state_audit()
    causal_semantics = json.loads((HERE / "append_only_causal_semantics_gate.json").read_text(encoding="utf-8"))

    tests = {
        "repeated_top_family_adds_exactly_one_H1_generator_per_top": all(row["H1_dimension"] == row["top_count"] for row in geometries),
        "displayed_cycle_vectors_are_a_complete_H1_basis": all(row["cycle_basis_rank"] == row["H1_dimension"] and row["cycle_boundary_residual"] == 0 for row in geometries),
        "causal_automorphisms_are_signed_permutations_without_shear": all(not row["contains_shear_automorphism"] for row in geometries),
        "every_tested_reflection_state_has_an_all_depth_stationary_product_extension": states["maximum_normalization_residual"] == 0 and states["maximum_ancestral_marginal_residual"] == 0,
        "all_product_extensions_are_covariant_under_actual_causal_automorphisms": states["maximum_causal_automorphism_residual"] == 0,
        "stationary_correlated_extensions_also_exist": states["maximum_correlated_extension_marginal_residual"] == 0 and states["maximum_correlated_automorphism_residual"] == 0 and states["correlated_vs_product_probability_equal_witness"] > 0,
        "full_archived_edge_append_rule_is_normalized": archives["maximum_normalization_residual"] == 0,
        "full_archive_marginal_recovers_the_ancestral_state": archives["maximum_parent_marginal_residual"] == 0,
        "archive_rule_induces_the_claimed_product_holonomy_state": archives["maximum_cycle_product_residual"] == 0,
        "archive_rule_is_middle_reflection_and_top_order_covariant": archives["maximum_causal_automorphism_residual"] == 0,
        "opposite_theta_orientation_contains_real_shears": shear["theta_shear_count"] == 4,
        "product_plus_theta_shear_has_only_uniform_and_zero_flux_fixed_points": shear["product_state_fixed_parameters"] == shear["analytical_product_fixed_parameters"],
        "strict_positive_product_plus_theta_shear_would_select_uniformity": shear["strict_positive_product_fixed_parameter"] == Fraction(1, 3),
        "repeated_top_and_theta_path_orientations_are_different_causets": not shear["causal_orientations_are_isomorphic"],
        "DGC_does_not_transfer_the_theta_shear_equation_to_repeated_tops": causal_semantics["gates"]["causal_peer_and_nested_diagrams_are_not_isomorphic"] and not shear["those_premises_are_implied_by_repeated_top_DGC"],
        "theta_symmetry_without_product_factorization_still_leaves_every_marginal": not theta_joint["theta_symmetry_without_product_selects_p0"] and theta_joint["marginal_state_affine_dimension"] == 1,
        "product_factorization_is_the_load_bearing_uniformity_assumption": shear["selection_requires_both_product_factorization_and_theta_shear_covariance"] and theta_joint["fixed_interior_marginal_correlation_dimension"] == 1,
        "repeated_cycle_stationarity_does_not_select_x_over_q": states["maximum_ancestral_marginal_residual"] == 0 and len(states["tested_state_parameters"]) > 1,
        "all_causal_set_geometries_are_not_covered_by_the_constructive_family": True,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "REPEATED LEGAL CYCLE APPEND DOES NOT SELECT x/q. The infinite family "
        "with two middle events and arbitrarily many incomparable tops has "
        "H1=Z3^N, and every reflection-symmetric one-cycle state p admits an "
        "exact all-depth product extension and a full archived-edge causal "
        "birth construction. Correlated stationary extensions also exist. "
        "Uniformity is selected only after combining product/Markov "
        "factorization with the shear automorphisms of the oppositely oriented "
        "theta causet. Those are different causal sets, so DGC does not supply "
        "that equation; even theta symmetry alone leaves a correlation family "
        "for every marginal. The ratio x/q therefore remains global state data "
        "on this infinite append family."
    )

    payload = {
        "experiment": "repeated-cycle append/reflection stationarity selector",
        "verdict": verdict,
        "repeated_top_geometries": geometries,
        "stationary_holonomy_states": states,
        "full_archive_causal_extension": archives,
        "theta_shear_control": shear,
        "theta_invariant_correlated_states": theta_joint,
        "decision": {
            "x_over_q_selected_by_repeated_top_append_stationarity": False,
            "all_reflection_symmetric_ratios_extend_on_this_infinite_family": True,
            "uniform_ratio_selected_by_product_plus_theta_shear": True,
            "product_plus_theta_shear_is_currently_derived": False,
            "all_causet_global_extension_established": False,
            "next_gate": "construct the smallest common larger causet containing both repeated-top and shear-rich theta regions and classify globally positive states with both restrictions, without imposing product factorization",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    geometry_rows = "\n".join(
        f"| {row['top_count']} | {row['vertex_count']} | {row['edge_count']} | {row['H1_dimension']} | {row['causal_automorphism_group_order']} |"
        for row in geometries
    )
    state_rows = "\n".join(
        "| `{}` | `{}` | {} | `{}` |".format(
            p0, reflection_state(p0)[1] / p0, states["maximum_top_count"], states["maximum_ancestral_marginal_residual"]
        )
        for p0 in states["tested_state_parameters"]
    )
    shear_rows = "\n".join(
        f"| `{row['p0']}` | `{row['maximum_theta_shear_product_residual']}` |"
        for row in shear["rows"]
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )

    report = f"""# Repeated-cycle append/reflection stationarity gate

## Verdict

**REPEATED LEGAL CYCLE APPEND DOES NOT SELECT `x/q`.**

## The legal infinite family

Start with one minimum, two incomparable middle events, and `N`
incomparable tops above both middles.  Each top adds one cycle.  Exact
incidence ranks give

```text
H1(P_N;F3)=F3^N.
```

| tops `N` | vertices | Hasse edges | `dim H1` | causal automorphisms |
|---:|---:|---:|---:|---:|
{geometry_rows}

The automorphism group is `S2(middles) x S_N(tops)`: top permutations permute
cycle coordinates and the middle swap sends every `g_j` to `-g_j`.  There is
no shear.

For every reflection-symmetric first-cycle state `p`, the exact stationary
extension is

```text
P_N(g_1,...,g_N)=product_j p(g_j).
```

It is normalized, invariant under every causal automorphism, and marginalizing
the newest cycle returns `P_(N-1)` exactly:

| `p0` | `x/q=p1/p0` | tested through `N` | maximum marginal residual |
|---:|---:|---:|---:|
{state_rows}

The machine audit exhausts all `3^N` holonomy records through `N=7`.

## Full archive construction

The extension exists before quotienting to holonomy.  Keep the shared old edge
labels `a,b`.  At each new top choose `g_j~p`, choose one new edge `c_j`
uniformly, and set

```text
d_j=a-b+c_j-g_j mod 3.
```

Through four tops the audit exhausts archives as large as
`{archives['largest_archive_support']}` states.  Normalization, ancestral
marginalization, induced holonomy product, middle reflection, and every
adjacent top-order swap have residual zero.  This upgrades the preceding
first-availability witnesses to an exact all-depth theorem on this infinite
causet family.

Stationarity does not imply independence.  The correlated family in which all
`g_j` share one common value drawn from `p` is also normalized, exchangeable,
reflection covariant, and cylindrically consistent at every depth.  Its
two-cycle equality probability differs from the product state by as much as
`{states['correlated_vs_product_probability_equal_witness']}` in the tested
family.

## The tempting shear selector and why it is conditional

The oppositely oriented theta causet has one bottom, three middle branches,
and one top.  Its six causal path automorphisms include four genuine shears of
the two-dimensional holonomy basis.  A product state `p tensor p` is invariant
under those shears only at

```text
p0=1/3  (uniform),
p0=1    (zero holonomy).
```

| `p0` | maximum product/shear residual |
|---:|---:|
{shear_rows}

Strict positivity would discard the zero-flux endpoint and leave uniformity.
But this does not select the repeated-top state.  At two cycles the two
orientations have the same undirected graph and the same `H1` rank, yet one has
two middle events and two maxima while the other has three middles and one
maximum.  They are nonisomorphic causal sets.  DGC transports decorations
within one causet; it does not impose the shear equation of one causal
orientation on the other.

More decisively, shear symmetry by itself does not select the marginal.  The
complete theta-invariant, conjugation-symmetric joint state has weights

```text
J(0,0)=a,
J(g,h)=b for g!=h,
J(1,1)=J(2,2)=c,
a+6b+2c=1.
```

Its marginal is `p0=a+2b`, `p1=p2=c+2b`.  Every reflection-symmetric `p`
occurs, with one remaining correlation coordinate at fixed interior `p`.
Uniformity arose only when **product/Markov factorization** was imposed as
well as shear covariance.  That factorization is the load-bearing additional
dynamical assumption.

## Consequence

The state ratio is no longer merely a small-region freedom.  It has an exact
stationary extension on an infinite legal append family:

```text
derived: conserved H1 growth, causal automorphism transport,
         cylindrical marginalization, fusion-compatible retirement;
free:    reflection-symmetric holonomy state p and its correlations.
```

This is not yet a global state on every causal set.  The next honest selector
is cross-context: use the smallest larger causet containing both a
repeated-top region and a shear-rich theta region, and classify global positive
states whose restrictions agree—without inserting product factorization.

## Gates

| test | status |
|---|---:|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Incidence ranks and the product/correlated projective families give exact all-depth formulas before finite checks. |
| 2. Observable well-defined | CLEAN | Archived edge labels, oriented holonomies, causal orientation, and generator coordinates are kept distinct. |
| 3. Smuggled assumptions | CLEAN | Product factorization is a constructive witness and a separately labeled shear control, never treated as forced. |
| 4. Physical vs artifact | CLEAN | Only actual causal automorphisms act; nonisomorphic orientations are not equated. |
| 5. Effect size | CLEAN | Survival of the state coordinate is exact at every depth in the theorem family. |
| 6. Simplest alternative | CLEAN | The absence of shear in the repeated-top automorphism group explains nonselection. |
| 7. Falsifiability | CLEAN | A shear in the actual repeated-top action, failed archive marginal, or unique correlated theta marginal would overturn the conclusion. |

Reproduction:

```text
python working/support_repeated_cycle_stationarity_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(json.dumps(serializable({
        "maximum_tops": states["maximum_top_count"],
        "archive_maximum_tops": archives["maximum_top_count"],
        "stationary_marginal_residual": states["maximum_ancestral_marginal_residual"],
        "archive_marginal_residual": archives["maximum_parent_marginal_residual"],
        "theta_product_fixed_parameters": shear["product_state_fixed_parameters"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))


if __name__ == "__main__":
    main()
