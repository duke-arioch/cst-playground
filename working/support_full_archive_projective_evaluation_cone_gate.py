"""Full-archive projective evaluation-cone gate at the first causal cycle.

The stage-3 evaluation cone is exact because every Hasse graph is a forest.
At stage 4 a diamond can carry distinct edge archives with the same vertex
charges.  This gate retains every Hasse-edge mark explicitly, quotients vertex
relabeling and GL(2,3), and asks a precise projective question:

    Does the constant stage-3 evaluation ray have a strictly positive,
    covariant stage-4 cap Omega_4 with Q_3^T Omega_4 proportional to it?

The inverse-potential stage-3 ray is tested in parallel.  Each extension is
tested both in the full archive cone and in the subcone that is forbidden to
read hidden cycle fibers (caps constant on charge-coarse states).

This avoids the tautology that an arbitrary later cap always induces some
earlier state.  It tests extension of two named rays.  Feasible extensions are
boundary states, not derived laws, and are not promoted to the programme.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth
import support_covariant_evaluation_state_backreaction_cone_gate as previous


TOLERANCE = 1.0e-9
TP_P = previous.TP_P
JSON_OUTPUT = HERE / "support_full_archive_projective_evaluation_cone_gate.json"
REPORT_OUTPUT = HERE / "support_full_archive_projective_evaluation_cone_gate_result.md"


def hasse_edges(mask, n):
    hasse = growth.hasse_mask(mask, n)
    return tuple(
        (source, target)
        for source in range(n)
        for target in range(n)
        if (hasse >> (source * n + target)) & 1
    )


def archive_edge_dict(state, n):
    mask, marks = state
    edges = hasse_edges(mask, n)
    if len(edges) != len(marks):
        raise AssertionError("archive mark count does not match Hasse graph")
    return dict(zip(edges, marks))


def canonical_archive(raw_mask, n, raw_edge_marks):
    canonical_mask, permutation, automorphisms = growth.canon_poset(raw_mask, n)
    mapped = {
        (permutation[source], permutation[target]): int(mark)
        for (source, target), mark in raw_edge_marks.items()
    }
    canonical_edges = hasse_edges(canonical_mask, n)
    if set(mapped) != set(canonical_edges):
        raise AssertionError("canonical vertex map did not preserve Hasse edges")

    variants = []
    for action in automorphisms:
        transformed = {
            (action[source], action[target]): mark
            for (source, target), mark in mapped.items()
        }
        if set(transformed) != set(canonical_edges):
            raise AssertionError("reported automorphism did not preserve Hasse edges")
        variants.append(tuple(transformed[edge] for edge in canonical_edges))
    return canonical_mask, min(variants)


def archive_charges(state, n, group):
    charges = [0] * n
    for (source, target), mark in archive_edge_dict(state, n).items():
        charges[source] = int(group.add[charges[source], mark])
        charges[target] = int(group.add[charges[target], mark])
    return tuple(charges)


def canonical_charge_state(archive_state, n, group):
    mask, _ = archive_state
    charges = archive_charges(archive_state, n, group)
    canonical_mask, permutation, automorphisms = growth.canon_poset(mask, n)
    canonical_charges = growth.canonical_charge(
        charges, permutation, automorphisms, group.order
    )
    return canonical_mask, canonical_charges


def build_archive_growth(group):
    states = {1: [(0, tuple())]}
    transfers = {}
    event_counts = {}
    for n in (1, 2, 3):
        columns = []
        children = set()
        event_count = 0
        for parent in states[n]:
            parent_mask, _ = parent
            charges = archive_charges(parent, n, group)
            old_edges = archive_edge_dict(parent, n)
            column = {}
            for ideal, maxima in growth.ideals_and_maxelts(parent_mask, n):
                raw_child_mask = growth.child_mask(parent_mask, n, ideal)
                geometry = previous.geometry_weight(n, ideal, maxima)
                for decorations in itertools.product(
                    range(group.order), repeat=len(maxima)
                ):
                    event_count += 1
                    raw_child_edges = dict(old_edges)
                    for maximum, decoration in zip(maxima, decorations):
                        raw_child_edges[(maximum, n)] = int(decoration)
                    child = canonical_archive(
                        raw_child_mask, n + 1, raw_child_edges
                    )
                    weight = geometry * abs(
                        growth.event_weight(
                            group, charges, maxima, decorations
                        )
                    ) ** 2
                    column[child] = column.get(child, 0.0) + weight
                    children.add(child)
            columns.append(column)

        states[n + 1] = sorted(children)
        child_index = {
            state: index for index, state in enumerate(states[n + 1])
        }
        transfer = np.zeros((len(states[n + 1]), len(states[n])), dtype=float)
        for parent_index, column in enumerate(columns):
            for child, weight in column.items():
                transfer[child_index[child], parent_index] += weight
        transfers[n] = transfer
        event_counts[n] = event_count
    return states, transfers, event_counts


def transform_mark(mark, matrix):
    a, b, c, d = matrix
    x, y = joint.ELEMENTS[mark]
    transformed = ((a * x + b * y) % 3, (c * x + d * y) % 3)
    return joint.ELEMENTS.index(transformed)


def archive_invariant_orbits(n, states, matrices):
    index = {state: position for position, state in enumerate(states)}
    seen = set()
    orbits = []
    for position, state in enumerate(states):
        if position in seen:
            continue
        mask, _ = state
        edges = archive_edge_dict(state, n)
        orbit = set()
        for matrix in matrices:
            transformed_edges = {
                edge: transform_mark(mark, matrix)
                for edge, mark in edges.items()
            }
            transformed = canonical_archive(mask, n, transformed_edges)
            orbit.add(index[transformed])
        seen.update(orbit)
        orbits.append(tuple(sorted(orbit)))
    if len(seen) != len(states):
        raise AssertionError("archive symmetry orbits do not cover the states")
    return tuple(orbits)


def orbit_basis(size, orbits):
    basis = np.zeros((size, len(orbits)), dtype=float)
    for column, orbit in enumerate(orbits):
        basis[list(orbit), column] = 1.0
    return basis


def compress_parent_rows(mapped, parent_orbits):
    representatives = [orbit[0] for orbit in parent_orbits]
    reduced = mapped[representatives, :]
    residual = max(
        float(np.max(np.abs(mapped[list(orbit)] - mapped[orbit[0]])))
        for orbit in parent_orbits
    )
    return reduced, residual


def maximize_strict_extension(extension_matrix, target):
    rows, columns = extension_matrix.shape
    # Variables are cap coefficients x_1,...,x_m and the common lower bound t.
    objective = np.zeros(columns + 1)
    objective[-1] = -1.0
    equality = np.hstack([extension_matrix, np.zeros((rows, 1))])
    upper = np.zeros((columns, columns + 1))
    upper[:, :columns] = -np.eye(columns)
    upper[:, -1] = 1.0
    result = linprog(
        objective,
        A_ub=upper,
        b_ub=np.zeros(columns),
        A_eq=equality,
        b_eq=np.asarray(target, dtype=float),
        bounds=[(0.0, None)] * (columns + 1),
        method="highs",
    )
    if not result.success:
        return {
            "feasible": False,
            "strictly_positive": False,
            "solver_status": int(result.status),
            "solver_message": result.message,
            "maximum_common_lower_bound": None,
            "equality_residual": None,
            "cap_minimum": None,
            "cap_maximum": None,
            "cap_max_over_min": None,
            "coefficients": None,
        }
    coefficients = result.x[:-1]
    residual = float(np.max(np.abs(extension_matrix @ coefficients - target)))
    minimum = float(np.min(coefficients))
    maximum = float(np.max(coefficients))
    return {
        "feasible": True,
        "strictly_positive": bool(minimum > TOLERANCE),
        "solver_status": int(result.status),
        "solver_message": result.message,
        "maximum_common_lower_bound": float(result.x[-1]),
        "equality_residual": residual,
        "cap_minimum": minimum,
        "cap_maximum": maximum,
        "cap_max_over_min": maximum / minimum if minimum > 0 else None,
        "coefficients": coefficients,
    }


def minimize_extension_range(extension_matrix, target):
    rows, columns = extension_matrix.shape
    # Variables x, lower, upper.  Minimize upper-lower subject to
    # lower <= x_j <= upper and A x = target.
    objective = np.zeros(columns + 2)
    objective[-2] = -1.0
    objective[-1] = 1.0
    equality = np.hstack([extension_matrix, np.zeros((rows, 2))])
    upper_constraints = np.zeros((2 * columns, columns + 2))
    # x_j - upper <= 0
    upper_constraints[:columns, :columns] = np.eye(columns)
    upper_constraints[:columns, -1] = -1.0
    # lower - x_j <= 0
    upper_constraints[columns:, :columns] = -np.eye(columns)
    upper_constraints[columns:, -2] = 1.0
    result = linprog(
        objective,
        A_ub=upper_constraints,
        b_ub=np.zeros(2 * columns),
        A_eq=equality,
        b_eq=np.asarray(target, dtype=float),
        bounds=[(0.0, None)] * (columns + 2),
        method="highs",
    )
    if not result.success:
        return {
            "feasible": False,
            "solver_status": int(result.status),
            "solver_message": result.message,
            "equality_residual": None,
            "cap_minimum": None,
            "cap_maximum": None,
            "minimum_range": None,
            "cap_max_over_min": None,
        }
    coefficients = result.x[:columns]
    minimum = float(np.min(coefficients))
    maximum = float(np.max(coefficients))
    return {
        "feasible": True,
        "solver_status": int(result.status),
        "solver_message": result.message,
        "equality_residual": float(
            np.max(np.abs(extension_matrix @ coefficients - target))
        ),
        "cap_minimum": minimum,
        "cap_maximum": maximum,
        "minimum_range": maximum - minimum,
        "cap_max_over_min": maximum / minimum if minimum > TOLERANCE else None,
    }


def charge_coarse_basis(archive_states, n, charge_states, charge_orbits, group):
    charge_index = {state: index for index, state in enumerate(charge_states)}
    orbit_of_charge = {}
    for orbit_index, orbit in enumerate(charge_orbits):
        for state_index in orbit:
            orbit_of_charge[state_index] = orbit_index
    basis = np.zeros((len(archive_states), len(charge_orbits)), dtype=float)
    fiber_counts = [0] * len(charge_states)
    archive_to_charge = []
    for archive_index, archive_state in enumerate(archive_states):
        charge_state = canonical_charge_state(archive_state, n, group)
        charge_state_index = charge_index[charge_state]
        archive_to_charge.append(charge_state_index)
        fiber_counts[charge_state_index] += 1
        basis[archive_index, orbit_of_charge[charge_state_index]] = 1.0
    return basis, tuple(archive_to_charge), tuple(fiber_counts)


def state_potential_from_archive(state, n, group, potential):
    charges = archive_charges(state, n, group)
    return float(np.prod(potential[np.asarray(charges, dtype=int)]))


def cap_response(cap, horizon, states, transfers, group, potential):
    h = previous.backward_completion(cap, horizon, transfers)
    normalized = {
        n: previous.normalized_transfer(transfers[n], h[n], h[n + 1])
        for n in range(1, horizon)
    }
    row_residual = max(
        float(np.max(np.abs(np.sum(matrix, axis=0) - 1.0)))
        for matrix in normalized.values()
    )
    if horizon < 3:
        return {"row_residual": row_residual}

    chain_indices = [
        index for index, (mask, _) in enumerate(states[2]) if mask != 0
    ]
    neutral_index = next(
        index
        for index in chain_indices
        if all(
            charge == 0
            for charge in archive_charges(states[2][index], 2, group)
        )
    )
    nonneutral = [index for index in chain_indices if index != neutral_index]
    geometry_masks = tuple(sorted({mask for mask, _ in states[3]}))

    def profile(parent_index):
        probabilities = normalized[2][:, parent_index]
        return np.asarray([
            sum(
                probability
                for probability, (mask, _) in zip(probabilities, states[3])
                if mask == geometry_mask
            )
            for geometry_mask in geometry_masks
        ])

    neutral_profile = profile(neutral_index)
    nonneutral_profiles = [profile(index) for index in nonneutral]
    nonneutral_mean = np.mean(nonneutral_profiles, axis=0)
    internal_diameter = max(
        previous.total_variation(first, second)
        for first in nonneutral_profiles
        for second in nonneutral_profiles
    )
    factored = [
        h[2][index]
        * state_potential_from_archive(states[2][index], 2, group, potential)
        for index in chain_indices
    ]
    return {
        "row_residual": row_residual,
        "neutral_chain_geometry_profile": neutral_profile.tolist(),
        "nonneutral_chain_geometry_profile": nonneutral_mean.tolist(),
        "geometry_response_TV": previous.total_variation(
            neutral_profile, nonneutral_mean
        ),
        "nonneutral_internal_TV_diameter": internal_diameter,
        "h_times_V_max_over_min": max(factored) / min(factored),
    }


def aggregate_archive_transfer_to_charges(
    archive_transfer,
    parent_archive_states,
    child_archive_states,
    parent_charge_states,
    child_charge_states,
    parent_n,
    group,
):
    parent_charge_index = {
        state: index for index, state in enumerate(parent_charge_states)
    }
    child_charge_index = {
        state: index for index, state in enumerate(child_charge_states)
    }
    aggregated = np.zeros(
        (len(child_charge_states), len(parent_charge_states)), dtype=float
    )
    for archive_parent_index, state in enumerate(parent_archive_states):
        charge_parent = parent_charge_index[
            canonical_charge_state(state, parent_n, group)
        ]
        for archive_child_index, child in enumerate(child_archive_states):
            weight = archive_transfer[archive_child_index, archive_parent_index]
            if weight == 0:
                continue
            charge_child = child_charge_index[
                canonical_charge_state(child, parent_n + 1, group)
            ]
            aggregated[charge_child, charge_parent] += weight
    return aggregated


def public_extension_summary(solution):
    return {key: value for key, value in solution.items() if key != "coefficients"}


def main():
    group = joint.GROUP
    archive_states, archive_transfers, archive_event_counts = build_archive_growth(
        group
    )
    charge_states, charge_transfers, charge_event_counts = (
        previous.build_positive_transfers(group)
    )

    aggregation_residuals = {}
    charge_fiber_statistics = {}
    for n in (1, 2, 3):
        aggregated = aggregate_archive_transfer_to_charges(
            archive_transfers[n],
            archive_states[n],
            archive_states[n + 1],
            charge_states[n],
            charge_states[n + 1],
            n,
            group,
        )
        aggregation_residuals[str(n)] = float(
            np.max(np.abs(aggregated - charge_transfers[n]))
        )
        if archive_event_counts[n] != charge_event_counts[n]:
            raise AssertionError("archive and charge event counts disagree")

    matrices = previous.gl_2_3_actions()
    archive_orbits = {
        n: archive_invariant_orbits(n, archive_states[n], matrices)
        for n in (1, 2, 3, 4)
    }
    charge_orbits = {
        n: previous.invariant_orbits(n, charge_states[n], matrices)
        for n in (1, 2, 3, 4)
    }

    full_basis_4 = orbit_basis(len(archive_states[4]), archive_orbits[4])
    full_map_uncompressed = archive_transfers[3].T @ full_basis_4
    full_map, full_map_invariance_residual = compress_parent_rows(
        full_map_uncompressed, archive_orbits[3]
    )

    coarse_basis_4, archive_to_charge_4, fiber_counts = charge_coarse_basis(
        archive_states[4],
        4,
        charge_states[4],
        charge_orbits[4],
        group,
    )
    coarse_map_uncompressed = archive_transfers[3].T @ coarse_basis_4
    coarse_map, coarse_map_invariance_residual = compress_parent_rows(
        coarse_map_uncompressed, archive_orbits[3]
    )

    potential = np.exp(-2.0 * growth.GAMMA * group.distance.astype(float))
    stage_three_representatives = [orbit[0] for orbit in archive_orbits[3]]
    constant_target = np.ones(len(stage_three_representatives), dtype=float)
    inverse_target = np.asarray([
        1.0
        / state_potential_from_archive(
            archive_states[3][index], 3, group, potential
        )
        for index in stage_three_representatives
    ])

    extension_solutions = {}
    raw_solutions = {}
    for target_name, target in (
        ("constant_stage3_ray", constant_target),
        ("inverse_potential_stage3_ray", inverse_target),
    ):
        full_solution = maximize_strict_extension(full_map, target)
        coarse_solution = maximize_strict_extension(coarse_map, target)
        raw_solutions[(target_name, "full_archive")] = full_solution
        raw_solutions[(target_name, "charge_coarse")] = coarse_solution
        extension_solutions[target_name] = {
            "full_archive_extension": public_extension_summary(full_solution),
            "charge_coarse_extension": public_extension_summary(coarse_solution),
            "full_archive_minimum_range_extension": minimize_extension_range(
                full_map, target
            ),
            "charge_coarse_minimum_range_extension": minimize_extension_range(
                coarse_map, target
            ),
            "literal_constant_full_cap_projective_ratio_spread": float(
                np.max((full_map @ np.ones(full_map.shape[1])) / target)
                / np.min((full_map @ np.ones(full_map.shape[1])) / target)
            ),
            "literal_constant_coarse_cap_projective_ratio_spread": float(
                np.max((coarse_map @ np.ones(coarse_map.shape[1])) / target)
                / np.min((coarse_map @ np.ones(coarse_map.shape[1])) / target)
            ),
            "cycle_memory_necessary_for_positive_extension": bool(
                full_solution["feasible"] and not coarse_solution["feasible"]
            ),
        }

    # Named terminal rules at exact full-archive horizon 4.
    constant_cap_3 = np.ones(len(archive_states[3]), dtype=float)
    constant_cap_4 = np.ones(len(archive_states[4]), dtype=float)
    inverse_cap_3 = np.asarray([
        1.0 / state_potential_from_archive(state, 3, group, potential)
        for state in archive_states[3]
    ])
    inverse_cap_4 = np.asarray([
        1.0 / state_potential_from_archive(state, 4, group, potential)
        for state in archive_states[4]
    ])
    responses = {
        "constant_rule_N3": cap_response(
            constant_cap_3, 3, archive_states, archive_transfers, group, potential
        ),
        "constant_rule_N4": cap_response(
            constant_cap_4, 4, archive_states, archive_transfers, group, potential
        ),
        "inverse_potential_rule_N3": cap_response(
            inverse_cap_3, 3, archive_states, archive_transfers, group, potential
        ),
        "inverse_potential_rule_N4": cap_response(
            inverse_cap_4, 4, archive_states, archive_transfers, group, potential
        ),
    }

    full_rank = int(np.linalg.matrix_rank(full_map, tol=TOLERANCE))
    coarse_rank = int(np.linalg.matrix_rank(coarse_map, tol=TOLERANCE))
    nontrivial_fibers = [count for count in fiber_counts if count > 1]

    constant_full = raw_solutions[("constant_stage3_ray", "full_archive")]
    constant_coarse = raw_solutions[("constant_stage3_ray", "charge_coarse")]
    inverse_full = raw_solutions[
        ("inverse_potential_stage3_ray", "full_archive")
    ]

    maximum_aggregation_residual = max(aggregation_residuals.values())
    maximum_row_residual = max(
        response["row_residual"] for response in responses.values()
    )

    result = {
        "experiment": "full-archive projective evaluation cone at first cycle",
        "scope": {
            "probability_scope": (
                "positive/Born-weight sequential process; not a quantum "
                "decoherence functional"
            ),
            "archive": "every Hasse-edge Z3xZ3 mark retained explicitly",
            "internal_covariance": "GL(2,3)",
            "projective_test": (
                "strictly positive Omega_4 solving Q_3^T Omega_4 = named Omega_3 ray"
            ),
            "programme_adoption": False,
            "numerical_tolerance": TOLERANCE,
        },
        "full_archive_census": {
            "states_by_stage": {
                str(n): len(archive_states[n]) for n in archive_states
            },
            "GL23_orbits_by_stage": {
                str(n): len(archive_orbits[n]) for n in archive_orbits
            },
            "events_by_parent_stage": {
                str(n): archive_event_counts[n] for n in archive_event_counts
            },
            "charge_coarse_states_stage4": len(charge_states[4]),
            "archive_states_stage4": len(archive_states[4]),
            "charge_states_with_nontrivial_archive_fibers": len(nontrivial_fibers),
            "maximum_archive_fiber_size_over_one_charge_state": max(
                nontrivial_fibers, default=1
            ),
            "archive_to_charge_transfer_aggregation_residuals": aggregation_residuals,
            "maximum_aggregation_residual": maximum_aggregation_residual,
        },
        "projective_maps": {
            "stage3_invariant_dimension": len(archive_orbits[3]),
            "stage4_full_archive_invariant_dimension": len(archive_orbits[4]),
            "stage4_charge_coarse_invariant_dimension": len(charge_orbits[4]),
            "full_archive_map_rank": full_rank,
            "charge_coarse_map_rank": coarse_rank,
            "full_archive_map_nullity": len(archive_orbits[4]) - full_rank,
            "charge_coarse_map_nullity": len(charge_orbits[4]) - coarse_rank,
            "full_archive_map_relabeling_residual": full_map_invariance_residual,
            "charge_coarse_map_relabeling_residual": coarse_map_invariance_residual,
        },
        "named_ray_extensions": extension_solutions,
        "named_rule_responses": responses,
        "normalization_and_DGC": {
            "maximum_completed_row_normalization_residual": maximum_row_residual,
            "history_identity": (
                "product P = product Q times Omega(final)/h_1(root)"
            ),
            "DGC_status": (
                "analytic for each covariant cap because raw history weights "
                "and the explicit archive cap are final-state functions"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "CLEAN: named-ray extension is a finite nonnegative linear "
                "feasibility problem"
            ),
            "observable_well_defined": (
                "CLEAN: the entire Hasse-edge archive is retained through the diamond"
            ),
            "smuggled_assumptions": (
                "CLEAN: both named rays and all extension caps remain boundary choices"
            ),
            "algorithm_artifact": (
                "CLEAN: exhaustive state/event census and deterministic HiGHS LP"
            ),
            "effect_size": (
                "CLEAN: positivity margin, extension residual, ranks, and geometry TV"
            ),
            "simplest_alternative": (
                "CLEAN: any successful nonuniform extension is classified as "
                "boundary tuning, not a derived mechanism"
            ),
            "falsifiability": (
                "CLEAN: infeasibility would kill the named ray; forced coarse "
                "factorization would kill cycle-memory necessity"
            ),
        },
        "decision": {
            "constant_stage3_ray_has_strict_positive_full_archive_extension": bool(
                constant_full["strictly_positive"]
            ),
            "constant_stage3_ray_has_strict_positive_charge_coarse_extension": bool(
                constant_coarse["strictly_positive"]
            ),
            "inverse_potential_stage3_ray_has_strict_positive_full_archive_extension": bool(
                inverse_full["strictly_positive"]
            ),
            "cycle_memory_is_necessary_to_extend_constant_ray": bool(
                constant_full["feasible"] and not constant_coarse["feasible"]
            ),
            "constant_terminal_rule_is_horizon_independent_N3_to_N4": bool(
                abs(
                    responses["constant_rule_N3"]["geometry_response_TV"]
                    - responses["constant_rule_N4"]["geometry_response_TV"]
                )
                <= TOLERANCE
            ),
            "existing_law_selects_an_extension": False,
            "projective_nonfactorizing_state_status": (
                "extendable_but_boundary-selected"
                if constant_full["strictly_positive"]
                else "constant_ray_not_strictly_extendable"
            ),
            "programme_status_changed": False,
        },
        "interpretation": (
            "The first cycle-bearing full archive decides whether the exact "
            "stage-3 responsive state is merely finite-horizon or lies on a "
            "positive projective ray.  A successful extension establishes "
            "state-level consistency for one more horizon, but does not select "
            "the extension or turn it into a law.  Comparing the full and "
            "charge-coarse extension cones determines whether hidden cycle "
            "memory is already load-bearing for that consistency."
        ),
    }

    JSON_OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    constant_extension = extension_solutions["constant_stage3_ray"]
    inverse_extension = extension_solutions["inverse_potential_stage3_ray"]
    report = f"""# Full-archive projective evaluation-cone gate

## Verdict

The constant stage-3 responsive ray is
`{'STRICTLY EXTENDABLE' if constant_full['strictly_positive'] else 'NOT STRICTLY EXTENDABLE'}`
through the first cycle-bearing full archive.  Its full-archive extension
residual is {constant_full['equality_residual'] if constant_full['equality_residual'] is not None else float('nan'):.3e}
with positivity margin
{constant_full['maximum_common_lower_bound'] if constant_full['maximum_common_lower_bound'] is not None else float('nan'):.3e}.

This is a positive/Born-weight state result, not a quantum-state construction,
and no extension is admitted into the programme.

## Exact first-cycle archive

The explicit Hasse-edge census contains:

| stage | full archive states | GL(2,3) invariant sectors |
|---:|---:|---:|
| 1 | {len(archive_states[1])} | {len(archive_orbits[1])} |
| 2 | {len(archive_states[2])} | {len(archive_orbits[2])} |
| 3 | {len(archive_states[3])} | {len(archive_orbits[3])} |
| 4 | {len(archive_states[4])} | {len(archive_orbits[4])} |

The charge-only stage-4 representation has {len(charge_states[4])} states.
There are {len(nontrivial_fibers)} charge states with more than one explicit
archive and maximum fiber size {max(nontrivial_fibers, default=1)}.  Aggregating
the explicit archive transfers reproduces the earlier charge-coarse transfer
to residual {maximum_aggregation_residual:.3e}; the new census therefore adds
the missing cycle memory without changing its coarse marginal.

## Named-ray extension problem

After `GL(2,3)` reduction, the full projective map is

```text
Q_3^T : R_+^{len(archive_orbits[4])} -> R_+^{len(archive_orbits[3])}
```

with rank {full_rank}.  The charge-coarse subcone has
{len(charge_orbits[4])} variables and rank {coarse_rank}.  Their nullities are
{len(archive_orbits[4]) - full_rank} and
{len(charge_orbits[4]) - coarse_rank}, respectively, so extension is highly
nonunique even when it exists.

### Constant responsive ray

Full archive:

```text
feasible          = {constant_full['feasible']}
strictly positive = {constant_full['strictly_positive']}
minimum cap value = {constant_full['cap_minimum']}
maximum cap value = {constant_full['cap_maximum']}
residual          = {constant_full['equality_residual']}
```

Charge-coarse subcone:

```text
feasible          = {constant_coarse['feasible']}
strictly positive = {constant_coarse['strictly_positive']}
residual          = {constant_coarse['equality_residual']}
```

Cycle memory is therefore
`{'NECESSARY' if result['decision']['cycle_memory_is_necessary_to_extend_constant_ray'] else 'NOT NECESSARY'}`
for a positive one-step extension of this ray.

The literal constant stage-4 cap misses the constant stage-3 ray by a
projective max/min spread
{constant_extension['literal_constant_full_cap_projective_ratio_spread']:.12g}.
The least-nonuniform full-archive extension found by a separate linear program
has minimum range
{constant_extension['full_archive_minimum_range_extension']['minimum_range']:.12g}
and max/min ratio
{constant_extension['full_archive_minimum_range_extension']['cap_max_over_min']}.
These are the relevant uniformity diagnostics; the maximin witness above is
used only to certify strict positivity.

### Inverse-potential control

The factorized inverse-potential ray has full-archive feasibility
`{inverse_full['feasible']}`, strict positivity
`{inverse_full['strictly_positive']}`, and residual
{inverse_full['equality_residual']}.

## Same terminal rule versus projective extension

Using the literal constant rule `Omega_N=1` independently at each horizon gives
geometry-response TV

```text
N=3: {responses['constant_rule_N3']['geometry_response_TV']:.12g}
N=4: {responses['constant_rule_N4']['geometry_response_TV']:.12g}
```

The constant **rule** is therefore
`{'horizon-independent' if result['decision']['constant_terminal_rule_is_horizon_independent_N3_to_N4'] else 'not horizon-independent'}`.
This is distinct from extendability of the stage-3 ray: a projective extension
may require a nonconstant stage-4 cap.  Such a cap is a tuned boundary state,
not a law selected by the present dynamics.

All completed rows normalize to residual {maximum_row_residual:.3e}.  DGC is
analytic because the Doob factors telescope and both the raw archive history
weight and terminal cap are functions of the final decorated causet.

## Interpretation

If the constant ray extends, the finite stage-3 response is not killed by the
first causal cycle: a covariant positive cosmological state can carry it one
horizon farther.  If only the full archive extension works, cycle memory is
already essential.  If the charge-coarse extension also works, cycle memory is
available but not yet forced.

Either way, extension is not selection.  The remaining question would be
whether repeated projective extension converges to or uniquely determines a
ray.  Without uniqueness or an independent state principle, this remains a
discrete boundary condition.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Named-ray nonnegative feasibility problem. |
| Observable | CLEAN | Full Hasse-edge archive retained through first cycle. |
| New assumption | CLEAN | Extension caps explicitly classified as states. |
| Algorithm artifact | CLEAN | Exhaustive census and deterministic LP. |
| Effect size | CLEAN | Positivity, residual, rank and geometry TV reported. |
| Simplest alternative | CLEAN | Successful extension means boundary tuning. |
| Falsifiability | CLEAN | Infeasibility or coarse-only factorization would reject claims. |
"""
    REPORT_OUTPUT.write_text(report, encoding="utf-8")

    print(json.dumps({
        "archive_states_stage4": len(archive_states[4]),
        "archive_orbits_stage4": len(archive_orbits[4]),
        "charge_states_with_nontrivial_archive_fibers": len(nontrivial_fibers),
        "full_projective_rank": full_rank,
        "constant_full_extension": public_extension_summary(constant_full),
        "constant_charge_coarse_extension": public_extension_summary(constant_coarse),
        "constant_response_N3": responses["constant_rule_N3"]["geometry_response_TV"],
        "constant_response_N4": responses["constant_rule_N4"]["geometry_response_TV"],
        "decision": result["decision"],
    }, indent=2))


if __name__ == "__main__":
    main()
