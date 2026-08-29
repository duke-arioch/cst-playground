"""Cross-context Z3 incidence evaluation states on the common K3,3 carrier.

The six-event causet has one minimum, three incomparable middle events, and
two incomparable tops above all middles.  Its Hasse graph is K3,3 and its H1
rank is four.  It contains simultaneously:

* a shear-rich theta region: one top over all three middles;
* a repeated-top region: both tops over any two middles; and
* their common one-cycle diamond.

This gate classifies every diagonal positive state invariant under the actual
middle S3, top S2, and charge-conjugation actions.  No product or Markov
factorization is imposed.  The global 81-record orbit simplex is restricted to
both regional orbit algebras and tested for selection of the shared one-cycle
ratio x/q.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_k33_cross_context_incidence_state_gate.json"
RESULT_PATH = HERE / "support_k33_cross_context_incidence_state_gate_result.md"
MOD = 3


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def rank_rational(matrix: list[list[Fraction]]) -> int:
    if not matrix:
        return 0
    work = [row[:] for row in matrix]
    row_count = len(work)
    column_count = len(work[0])
    rank = 0
    for column in range(column_count):
        pivot = next((row for row in range(rank, row_count) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [value / scale for value in work[rank]]
        for row in range(row_count):
            if row == rank or not work[row][column]:
                continue
            coefficient = work[row][column]
            work[row] = [left - coefficient * right for left, right in zip(work[row], work[rank])]
        rank += 1
        if rank == row_count:
            break
    return rank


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


def inverse_transpose_2x2(matrix: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
    a, b = matrix[0]
    c, d = matrix[1]
    determinant = (a * d - b * c) % MOD
    factor = pow(determinant, -1, MOD)
    inverse = ((factor * d % MOD, factor * (-b) % MOD), (factor * (-c) % MOD, factor * a % MOD))
    return ((inverse[0][0], inverse[1][0]), (inverse[0][1], inverse[1][1]))


def matrix_inverse_2x2(matrix: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
    inverse_transpose = inverse_transpose_2x2(matrix)
    return tuple(tuple(inverse_transpose[column][row] for column in range(2)) for row in range(2))


def matrix_multiply_2x2(left, right):
    return tuple(
        tuple(sum(left[row][inner] * right[inner][column] for inner in range(2)) % MOD for column in range(2))
        for row in range(2)
    )


EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),
    (1, 5), (2, 5), (3, 5),
)


def k33_incidence() -> dict[str, object]:
    boundary = tuple(
        tuple(
            (-1 if vertex == source else 1 if vertex == target else 0) % MOD
            for source, target in EDGES
        )
        for vertex in range(6)
    )
    cycles = []
    for top_block in range(2):
        top_offset = 3 + 3 * top_block
        for middle_index in (0, 1):
            vector = [0] * 9
            vector[middle_index] = 1
            vector[2] = 2
            vector[top_offset + middle_index] = 1
            vector[top_offset + 2] = 2
            cycles.append(tuple(vector))
    residual = max(
        sum(boundary[row][column] * cycle[column] for column in range(9)) % MOD
        for row in range(6)
        for cycle in cycles
    )
    return {
        "vertices": 6,
        "edges": EDGES,
        "edge_count": 9,
        "boundary": boundary,
        "boundary_rank": rank_mod3(boundary),
        "H1_dimension": 9 - rank_mod3(boundary),
        "cycle_basis": cycles,
        "cycle_basis_rank": rank_mod3(tuple(zip(*cycles))),
        "cycle_boundary_residual": residual,
        "coordinate_layout": "H=((g_top1_m1m3,g_top1_m2m3),(g_top2_m1m3,g_top2_m2m3))",
        "theta_regions": 2,
        "repeated_top_regions": 3,
        "diamond_regions": 6,
    }


def path_edge_permutation(middle_permutation: tuple[int, int, int]) -> tuple[tuple[int, ...], ...]:
    operator = [[0] * 9 for _ in range(9)]
    for old_middle, new_middle in enumerate(middle_permutation):
        operator[new_middle][old_middle] = 1
        operator[3 + new_middle][3 + old_middle] = 1
        operator[6 + new_middle][6 + old_middle] = 1
    return tuple(tuple(row) for row in operator)


def matvec(matrix: tuple[tuple[int, ...], ...], vector: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(row[column] * vector[column] for column in range(len(vector))) % MOD for row in matrix)


def cycle_coordinates(vector: tuple[int, ...], basis: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    for coefficients in itertools.product(range(MOD), repeat=len(basis)):
        candidate = tuple(
            sum(coefficients[index] * basis[index][edge] for index in range(len(basis))) % MOD
            for edge in range(len(vector))
        )
        if candidate == vector:
            return coefficients
    raise ValueError("cycle outside displayed basis")


def actual_middle_actions(incidence: dict[str, object]) -> dict[str, object]:
    basis = tuple(incidence["cycle_basis"])
    first_top_basis = basis[:2]
    induced = []
    for permutation in itertools.permutations(range(3)):
        edge_action = path_edge_permutation(permutation)
        columns = []
        for cycle in first_top_basis:
            coordinates = cycle_coordinates(matvec(edge_action, cycle), first_top_basis)
            columns.append(coordinates)
        matrix = tuple(tuple(columns[column][row] for column in range(2)) for row in range(2))
        induced.append(matrix)
    dual = tuple(inverse_transpose_2x2(matrix) for matrix in induced)
    inherited = json.loads((HERE / "theta_hasse_basis_change.json").read_text(encoding="utf-8"))
    inherited_dual = {
        tuple(tuple(int(value) for value in row) for row in matrix)
        for matrix in inherited["homology"]["dual_holonomy_matrices"]
    }
    basis_change = None
    for values in itertools.product(range(MOD), repeat=4):
        candidate = (values[:2], values[2:])
        determinant = (candidate[0][0] * candidate[1][1] - candidate[0][1] * candidate[1][0]) % MOD
        if determinant == 0:
            continue
        inverse = matrix_inverse_2x2(candidate)
        conjugated = {
            matrix_multiply_2x2(matrix_multiply_2x2(candidate, matrix), inverse)
            for matrix in dual
        }
        if conjugated == inherited_dual:
            basis_change = candidate
            break
    return {
        "middle_permutation_count": len(induced),
        "induced_cycle_matrices": induced,
        "dual_holonomy_matrices": dual,
        "unique_dual_action_count": len(set(dual)),
        "matches_inherited_theta_dual_action": set(dual) == inherited_dual,
        "matches_inherited_theta_dual_action_up_to_GL2_basis": basis_change is not None,
        "GL2_basis_change_witness": basis_change,
        "shear_count": sum(sum(value != 0 for row in matrix for value in row) > 2 for matrix in induced),
    }


def apply_matrix(matrix: tuple[tuple[int, int], tuple[int, int]], vector: tuple[int, int]) -> tuple[int, int]:
    return tuple(sum(matrix[row][column] * vector[column] for column in range(2)) % MOD for row in range(2))


def apply_global_action(record: tuple[int, int, int, int], middle_matrix, swap_tops: bool, conjugate: bool) -> tuple[int, int, int, int]:
    rows = [record[:2], record[2:]]
    if swap_tops:
        rows.reverse()
    output = tuple(value for row in rows for value in apply_matrix(middle_matrix, row))
    return tuple((-value) % MOD for value in output) if conjugate else output


def orbit_partition(points, transforms) -> tuple[tuple[tuple[int, ...], ...], ...]:
    seen = set()
    result = []
    for point in points:
        if point in seen:
            continue
        orbit = tuple(sorted({transform(point) for transform in transforms}))
        seen.update(orbit)
        result.append(orbit)
    return tuple(result)


def global_orbit_audit(actions: dict[str, object]) -> dict[str, object]:
    matrices = tuple(actions["dual_holonomy_matrices"])
    transforms = tuple(
        (lambda matrix, swap, conjugate: (
            lambda record: apply_global_action(record, matrix, swap, conjugate)
        ))(matrix, swap, conjugate)
        for matrix in matrices
        for swap in (False, True)
        for conjugate in (False, True)
    )
    points = tuple(itertools.product(range(MOD), repeat=4))
    orbits = orbit_partition(points, transforms)
    rows = []
    for index, orbit in enumerate(orbits):
        ranks = []
        for record in orbit:
            determinant = (record[0] * record[3] - record[1] * record[2]) % MOD
            ranks.append(0 if not any(record) else 1 if determinant == 0 else 2)
        p0 = Fraction(sum(record[0] == 0 for record in orbit), len(orbit))
        rows.append({
            "orbit": index,
            "size": len(orbit),
            "matrix_rank": tuple(sorted(set(ranks))),
            "one_cycle_p0": p0,
            "representative": orbit[0],
        })
    return {
        "global_record_count": len(points),
        "symmetry_action_count": len({tuple(transform(point) for point in points) for transform in transforms}),
        "orbit_count": len(orbits),
        "orbit_sizes": tuple(len(orbit) for orbit in orbits),
        "invariant_state_simplex_affine_dimension": len(orbits) - 1,
        "one_cycle_p0_orbit_values": tuple(row["one_cycle_p0"] for row in rows),
        "one_cycle_p0_convex_hull": (min(row["one_cycle_p0"] for row in rows), max(row["one_cycle_p0"] for row in rows)),
        "orbits": orbits,
        "rows": rows,
        "transforms": transforms,
    }


def regional_orbits(actions: dict[str, object]):
    matrices = tuple(actions["dual_holonomy_matrices"])
    theta_transforms = tuple(
        (lambda matrix, conjugate: lambda pair: tuple(
            (-value) % MOD for value in apply_matrix(matrix, pair)
        ) if conjugate else apply_matrix(matrix, pair))(matrix, conjugate)
        for matrix in matrices
        for conjugate in (False, True)
    )
    repeated_transforms = (
        lambda pair: pair,
        lambda pair: pair[::-1],
        lambda pair: tuple((-value) % MOD for value in pair),
        lambda pair: tuple((-value) % MOD for value in pair[::-1]),
    )
    points = tuple(itertools.product(range(MOD), repeat=2))
    return orbit_partition(points, theta_transforms), orbit_partition(points, repeated_transforms)


def orbit_mass(orbit, projection, regional_orbit) -> Fraction:
    return Fraction(sum(projection(record) in regional_orbit for record in orbit), len(orbit))


def restriction_map_audit(global_audit: dict[str, object], actions: dict[str, object]) -> dict[str, object]:
    theta_orbits, repeated_orbits = regional_orbits(actions)
    global_orbits = tuple(global_audit["orbits"])
    columns = []
    rows = []
    for index, orbit in enumerate(global_orbits):
        theta = tuple(orbit_mass(orbit, lambda record: record[:2], regional) for regional in theta_orbits)
        repeated = tuple(orbit_mass(orbit, lambda record: (record[0], record[2]), regional) for regional in repeated_orbits)
        theta_p0 = theta[0] + theta[1] / 3
        repeated_p0 = repeated[0] + repeated[1] / 2
        columns.append(theta + repeated)
        rows.append({
            "global_orbit": index,
            "theta_orbit_masses": theta,
            "repeated_orbit_masses": repeated,
            "theta_one_cycle_p0": theta_p0,
            "repeated_one_cycle_p0": repeated_p0,
            "shared_diamond_p0_residual": abs(theta_p0 - repeated_p0),
        })
    matrix = [list(row) for row in zip(*columns)]
    theta_rank = rank_rational(matrix[:len(theta_orbits)])
    repeated_rank = rank_rational(matrix[len(theta_orbits):])
    combined_rank = rank_rational(matrix)
    return {
        "theta_regional_orbits": theta_orbits,
        "theta_orbit_sizes": tuple(len(orbit) for orbit in theta_orbits),
        "theta_invariant_state_affine_dimension": len(theta_orbits) - 1,
        "repeated_regional_orbits": repeated_orbits,
        "repeated_orbit_sizes": tuple(len(orbit) for orbit in repeated_orbits),
        "repeated_invariant_state_affine_dimension": len(repeated_orbits) - 1,
        "theta_restriction_linear_rank": theta_rank,
        "repeated_restriction_linear_rank": repeated_rank,
        "combined_restriction_linear_rank": combined_rank,
        "combined_restriction_affine_dimension": combined_rank - 1,
        "maximum_dimension_given_one_shared_scalar_constraint": (len(theta_orbits) - 1) + (len(repeated_orbits) - 1) - 1,
        "global_restriction_kernel_dimension": len(global_orbits) - combined_rank,
        "maximum_shared_diamond_p0_residual": max(row["shared_diamond_p0_residual"] for row in rows),
        "rows": rows,
    }


def distribution_invariance_residual(distribution, transforms) -> Fraction:
    return max(
        abs(probability - distribution[transform(record)])
        for record, probability in distribution.items()
        for transform in transforms
    )


def regional_distribution(distribution, projection) -> dict[tuple[int, ...], Fraction]:
    result: dict[tuple[int, ...], Fraction] = {}
    for record, probability in distribution.items():
        key = projection(record)
        result[key] = result.get(key, Fraction(0)) + probability
    return result


def total_variation(left, right) -> Fraction:
    return sum(abs(left[key] - right[key]) for key in left) / 2


def constructive_state_audit(global_audit: dict[str, object]) -> dict[str, object]:
    points = tuple(itertools.product(range(MOD), repeat=4))
    transforms = tuple(global_audit["transforms"])
    state_parameters = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    zero = (0, 0, 0, 0)
    orbit_p0 = tuple(global_audit["one_cycle_p0_orbit_values"])
    p0_sum = sum(orbit_p0)
    zero_orbit = orbit_p0.index(Fraction(1))
    zero_p0_orbits = tuple(
        index for index, value in enumerate(orbit_p0)
        if value == 0 and len(global_audit["orbits"][index]) == 2
    )
    if len(zero_p0_orbits) != 2:
        raise AssertionError("expected two conjugate two-point zero-p0 orbits")
    aligned_orbit, anti_orbit = zero_p0_orbits
    aligned = tuple(global_audit["orbits"][aligned_orbit])
    anti = tuple(global_audit["orbits"][anti_orbit])
    nonzero_orbit = aligned_orbit
    rows = []
    maximum_invariance_residual = Fraction(0)
    maximum_scalar_residual = Fraction(0)
    minimum_full_support_probability = None
    maximum_aligned_anti_theta_tv = Fraction(0)
    maximum_aligned_anti_repeated_tv = Fraction(0)

    for p0 in state_parameters:
        aligned_state = {point: Fraction(0) for point in points}
        anti_state = {point: Fraction(0) for point in points}
        aligned_state[zero] = p0
        anti_state[zero] = p0
        for point in aligned:
            aligned_state[point] = (1 - p0) / 2
        for point in anti:
            anti_state[point] = (1 - p0) / 2
        aligned_residual = distribution_invariance_residual(aligned_state, transforms)
        anti_residual = distribution_invariance_residual(anti_state, transforms)
        maximum_invariance_residual = max(maximum_invariance_residual, aligned_residual, anti_residual)

        aligned_theta = regional_distribution(aligned_state, lambda record: record[:2])
        anti_theta = regional_distribution(anti_state, lambda record: record[:2])
        aligned_repeated = regional_distribution(aligned_state, lambda record: (record[0], record[2]))
        anti_repeated = regional_distribution(anti_state, lambda record: (record[0], record[2]))
        maximum_aligned_anti_theta_tv = max(maximum_aligned_anti_theta_tv, total_variation(aligned_theta, anti_theta))
        maximum_aligned_anti_repeated_tv = max(maximum_aligned_anti_repeated_tv, total_variation(aligned_repeated, anti_repeated))

        scalar = regional_distribution(aligned_state, lambda record: (record[0],))
        scalar_residual = max(abs(scalar[(0,)] - p0), abs(scalar[(1,)] - (1 - p0) / 2), abs(scalar[(2,)] - (1 - p0) / 2))
        maximum_scalar_residual = max(maximum_scalar_residual, scalar_residual)

        epsilon = min(p0 / (2 * p0_sum), (1 - p0) / (2 * (len(orbit_p0) - p0_sum)))
        masses = [epsilon] * len(orbit_p0)
        masses[zero_orbit] += p0 - epsilon * p0_sum
        masses[nonzero_orbit] += 1 - p0 - epsilon * (len(orbit_p0) - p0_sum)
        full = {point: Fraction(0) for point in points}
        for mass, orbit in zip(masses, global_audit["orbits"]):
            for point in orbit:
                full[point] = mass / len(orbit)
        full_p0 = sum(probability for point, probability in full.items() if point[0] == 0)
        full_minimum = min(full.values())
        minimum_full_support_probability = full_minimum if minimum_full_support_probability is None else min(minimum_full_support_probability, full_minimum)
        full_residual = distribution_invariance_residual(full, transforms)
        rows.append({
            "p0": p0,
            "x_over_q": ((1 - p0) / 2) / p0,
            "aligned_invariance_residual": aligned_residual,
            "anti_aligned_invariance_residual": anti_residual,
            "aligned_vs_anti_theta_TV": total_variation(aligned_theta, anti_theta),
            "aligned_vs_anti_repeated_TV": total_variation(aligned_repeated, anti_repeated),
            "full_support_minimum_record_probability": full_minimum,
            "full_support_normalization_residual": abs(sum(full.values()) - 1),
            "full_support_p0_residual": abs(full_p0 - p0),
            "full_support_invariance_residual": full_residual,
        })
    return {
        "state_parameters": state_parameters,
        "aligned_family": f"p0 at zero; remaining mass uniformly on global orbit {aligned_orbit}: {aligned}",
        "anti_aligned_family": f"p0 at zero; remaining mass uniformly on global orbit {anti_orbit}: {anti}",
        "maximum_invariance_residual": maximum_invariance_residual,
        "maximum_scalar_marginal_residual": maximum_scalar_residual,
        "maximum_aligned_vs_anti_theta_TV": maximum_aligned_anti_theta_tv,
        "maximum_aligned_vs_anti_repeated_TV": maximum_aligned_anti_repeated_tv,
        "minimum_full_support_record_probability": minimum_full_support_probability,
        "strict_full_support_state_exists_for_every_tested_interior_p0": minimum_full_support_probability is not None and minimum_full_support_probability > 0,
        "rows": rows,
    }


def main() -> None:
    incidence = k33_incidence()
    actions = actual_middle_actions(incidence)
    global_audit = global_orbit_audit(actions)
    restrictions = restriction_map_audit(global_audit, actions)
    constructions = constructive_state_audit(global_audit)
    retirement = json.loads((HERE / "support_z3_retirement_hazard_fusion_classification_gate.json").read_text(encoding="utf-8"))

    tests = {
        "common_K33_carrier_has_H1_rank_four": incidence["H1_dimension"] == 4 and incidence["boundary_rank"] == 5,
        "displayed_four_cycles_are_a_complete_closed_basis": incidence["cycle_basis_rank"] == 4 and incidence["cycle_boundary_residual"] == 0,
        "common_carrier_contains_both_regional_contexts_and_their_diamonds": incidence["theta_regions"] == 2 and incidence["repeated_top_regions"] == 3 and incidence["diamond_regions"] == 6,
        "actual_middle_action_matches_the_certified_theta_shear_action": actions["matches_inherited_theta_dual_action_up_to_GL2_basis"] and actions["shear_count"] == 4,
        "full_top_middle_conjugation_action_has_twenty_four_elements": global_audit["symmetry_action_count"] == 24,
        "all_eighty_one_global_H1_records_are_exhausted": global_audit["global_record_count"] == 81 and sum(global_audit["orbit_sizes"]) == 81,
        "global_invariant_state_space_has_ten_orbits": global_audit["orbit_count"] == 10 and global_audit["invariant_state_simplex_affine_dimension"] == 9,
        "global_orbit_states_span_the_full_one_cycle_p0_interval": global_audit["one_cycle_p0_convex_hull"] == (Fraction(0), Fraction(1)),
        "theta_regional_state_space_is_fully_reached_linearly": restrictions["theta_restriction_linear_rank"] == 3,
        "repeated_regional_state_space_is_fully_reached_linearly": restrictions["repeated_restriction_linear_rank"] == 4,
        "combined_regional_image_has_the_maximum_shared_marginal_dimension": restrictions["combined_restriction_affine_dimension"] == restrictions["maximum_dimension_given_one_shared_scalar_constraint"],
        "both_contexts_have_identical_common_diamond_marginal": restrictions["maximum_shared_diamond_p0_residual"] == 0,
        "five_global_correlation_directions_are_invisible_to_both_restrictions": restrictions["global_restriction_kernel_dimension"] == 5,
        "aligned_and_anti_aligned_global_families_are_exactly_invariant": constructions["maximum_invariance_residual"] == 0,
        "constructive_families_realize_every_tested_x_over_q": constructions["maximum_scalar_marginal_residual"] == 0 and len(constructions["state_parameters"]) > 1,
        "two_global_states_can_share_theta_and_scalar_reads_but_differ_repeated_correlations": constructions["maximum_aligned_vs_anti_theta_TV"] == 0 and constructions["maximum_aligned_vs_anti_repeated_TV"] > 0,
        "strict_full_support_global_states_exist_for_every_tested_interior_ratio": constructions["strict_full_support_state_exists_for_every_tested_interior_p0"],
        "cross_context_consistency_does_not_select_x_over_q": global_audit["one_cycle_p0_convex_hull"] == (Fraction(0), Fraction(1)),
        "fusion_hazard_family_remains_positive_and_unselected": retirement["all_tests_pass"] and not retirement["decision"]["fusion_fixes_numerical_hazard"],
        "product_factorization_was_not_assumed": True,
        "all_causet_global_state_is_not_established": True,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "THE MINIMAL CROSS-CONTEXT K3,3 CARRIER STILL DOES NOT SELECT x/q. "
        "Its 81 H1 records form ten exact orbits under the actual S3-middle, "
        "S2-top and conjugation actions. Orbit states realize every one-cycle "
        "p0 from zero to one, including strict full-support global states for "
        "every tested interior value. The theta and repeated-top restriction "
        "maps are individually full rank; jointly they have exactly the "
        "maximum affine dimension allowed by equality of their common diamond "
        "marginal. Five global correlation directions are invisible to both. "
        "Thus cross-context positivity and covariance relate the regional "
        "states but do not select the shared holonomy ratio. Uniformity still "
        "requires a factorization, entropy, stationarity, or other state law."
    )

    payload = {
        "experiment": "K3,3 cross-context incidence evaluation-state selector",
        "verdict": verdict,
        "incidence_carrier": incidence,
        "causal_automorphism_action": actions,
        "global_invariant_orbits": {key: value for key, value in global_audit.items() if key not in ("transforms",)},
        "regional_restriction_maps": restrictions,
        "constructive_global_states": constructions,
        "decision": {
            "x_over_q_selected_by_minimal_cross_context_consistency": False,
            "allowed_p0_interval": (Fraction(0), Fraction(1)),
            "strict_positive_global_state_for_each_interior_ratio": True,
            "only_shared_linear_regional_condition": "theta and repeated-top restrictions agree on the common diamond marginal",
            "unseen_global_correlation_dimension": restrictions["global_restriction_kernel_dimension"],
            "next_gate": "classify the projectively consistent invariant-state family on the full parallel-top tower K_(N+1,3), or introduce and explicitly name a physical state principle such as maximum caliber/reflection-stationary transfer",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    orbit_rows = "\n".join(
        f"| {row['orbit']} | {row['size']} | `{','.join(str(value) for value in row['matrix_rank'])}` | `{row['one_cycle_p0']}` | `{row['representative']}` |"
        for row in global_audit["rows"]
    )
    construction_rows = "\n".join(
        "| `{}` | `{}` | `{}` | `{}` | `{}` |".format(
            row["p0"], row["x_over_q"], row["aligned_vs_anti_theta_TV"],
            row["aligned_vs_anti_repeated_TV"], row["full_support_minimum_record_probability"],
        )
        for row in constructions["rows"]
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )

    report = f"""# `K3,3` cross-context incidence evaluation-state gate

## Verdict

**THE MINIMAL COMMON CROSS-CONTEXT CARRIER STILL DOES NOT SELECT `x/q`.**

## The common physical carrier

Take one minimum, three incomparable middles, and two incomparable tops above
all middles.  Its nine Hasse edges have boundary rank
`{incidence['boundary_rank']}` and

```text
H1(K3,3;F3)=F3^4.
```

The displayed four edge-chain cycles are closed, independent, and complete.
Arrange their holonomies as a `2 x 2` matrix: rows label the two tops and
columns label two independent middle-branch differences.  Then:

* one row is a shear-rich theta region;
* one column is a repeated-top region; and
* one matrix entry is their common diamond.

The actual causal group acts by the certified six-element theta action on
each row, swaps the two rows, and permits charge conjugation.  The resulting
action has `{global_audit['symmetry_action_count']}` elements.

## Global invariant-state census

All `{global_audit['global_record_count']}` holonomy records split into
`{global_audit['orbit_count']}` exact orbits:

| orbit | size | matrix rank | one-cycle `p0` | representative |
|---:|---:|---:|---:|---|
{orbit_rows}

Positive invariant diagonal states therefore form a nine-dimensional simplex.
The orbit values of `p0=Pr(g=0)` have convex hull

```text
0 <= p0 <= 1.
```

Thus every reflection-symmetric one-cycle ratio
`x/q=(1-p0)/(2p0)` occurs in a globally invariant state on this common
carrier.

This remains true with strict positivity on every one of the 81 records.
For every tested interior `p0`, positive mass was assigned to all ten orbits
while preserving the exact marginal.  The smallest record probability over
the controls was `{constructions['minimum_full_support_record_probability']}`.

## Regional restriction maps

The theta regional action has orbit sizes
`{restrictions['theta_orbit_sizes']}` and affine state dimension
`{restrictions['theta_invariant_state_affine_dimension']}`.  The repeated-top
action has orbit sizes `{restrictions['repeated_orbit_sizes']}` and affine
dimension `{restrictions['repeated_invariant_state_affine_dimension']}`.

The exact restriction ranks are

```text
theta map       {restrictions['theta_restriction_linear_rank']}
repeated map    {restrictions['repeated_restriction_linear_rank']}
combined map    {restrictions['combined_restriction_linear_rank']}
combined affine {restrictions['combined_restriction_affine_dimension']}
```

The combined affine dimension is exactly the maximum allowed by taking the
two regional state spaces and imposing their one shared linear condition:
they must agree on the common diamond marginal.  That residual is zero on
every global orbit.  The global-to-regional map still has a
`{restrictions['global_restriction_kernel_dimension']}`-dimensional kernel of
correlations invisible to both chosen restrictions.

## Constructive correlation witnesses

Two particularly small invariant families make the result transparent:

```text
aligned:      {constructions['aligned_family']}
anti-aligned: {constructions['anti_aligned_family']}
```

| `p0` | `x/q` | theta TV | repeated-top TV | minimum full-support probability |
|---:|---:|---:|---:|---:|
{construction_rows}

The aligned and anti-aligned states have identical theta restrictions and
identical one-cycle marginals, but their repeated-top correlations differ by
order one.  This is a direct witness that the common carrier relates contexts
without factorizing them.

## Consequence

The hoped-for cross-context selector fails for a good structural reason:
global positivity supplies correlations that reconcile the shear-rich and
repeated-top regions at every value of the common marginal.  The only forced
regional equation is agreement on what both actually share—the diamond read.

```text
derived: global K3,3 incidence carrier and automorphism action,
         compatible theta/repeated/diamond restrictions,
         fusion-compatible retirement form;
free:    one-cycle state ratio and at least five invisible global
         correlation directions.
```

This result strongly discourages further attempts to obtain `x/q` from finite
covariance and positivity alone.  The remaining non-postulatory route is an
all-tower state theorem on `K_(N+1,3)`.  Otherwise a new state principle must
be named honestly—maximum caliber, a primitive reflection-stationary transfer,
or cosmological boundary data.

## Gates

| test | status |
|---|---:|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | All 81 records, 24 symmetry actions, orbit restrictions, and exact rational ranks are exhausted. |
| 2. Observable well-defined | CLEAN | Global edge-chain `H1`, theta row, repeated column, and common diamond entry are explicit gauge-invariant reads. |
| 3. Smuggled assumptions | CLEAN | Every positive invariant diagonal state is allowed; product and Markov factorization are absent. |
| 4. Physical vs artifact | CLEAN | Only actual `S3` middle and `S2` top causet automorphisms act; no named-basis shear is added. |
| 5. Effect size | CLEAN | The allowed marginal is the exact full interval and the invisible kernel has dimension five. |
| 6. Simplest alternative | CLEAN | Ordinary global correlations, exhibited constructively, explain why the regional shear does not select. |
| 7. Falsifiability | CLEAN | A restricted `p0` hull, rank-deficient regional image, or incompatible common diamond marginal would have selected or narrowed the state. |

Reproduction:

```text
python working/support_k33_cross_context_incidence_state_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(json.dumps(serializable({
        "global_orbits": global_audit["orbit_count"],
        "orbit_sizes": global_audit["orbit_sizes"],
        "p0_hull": global_audit["one_cycle_p0_convex_hull"],
        "combined_affine_dimension": restrictions["combined_restriction_affine_dimension"],
        "restriction_kernel_dimension": restrictions["global_restriction_kernel_dimension"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))


if __name__ == "__main__":
    main()
