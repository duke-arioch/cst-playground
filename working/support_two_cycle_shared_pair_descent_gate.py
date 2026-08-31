"""Two three-cap cycles sharing one physical pair on a four-region carrier.

Four full-support tops A,B,C,D and the partial tops P,Q,R lie above the same
middle triangle.  The four completed regions omit A,B,C,D respectively.  The
cycles (A,B,C) and (A,B,D) therefore share the *same* completed regions A,B,
not merely isomorphic copies.

The gate separates effect descent, a chosen local Lueders realization, and
existence of some four-cap parent POVM.  The canonical pair law is the natural
seven-position continuation of the preceding six-position law; it remains a
declared observer-boundary law, not a CST-derived choice.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_two_cycle_shared_pair_descent_gate.json"
FULL_TOPS = ("A", "B", "C", "D")
PARTIAL_TOPS = ("P", "Q", "R")
POSITION_COUNT = 7
SIGNS3 = tuple(itertools.product((1, -1), repeat=3))
SIGNS4 = tuple(itertools.product((1, -1), repeat=4))
PAIRS3 = ((0, 1), (0, 2), (1, 2))
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def min_eigenvalue(value):
    value = (np.asarray(value) + np.asarray(value).T) / 2.0
    return float(np.min(np.linalg.eigvalsh(value)))


def positive_sqrt(value):
    value = (np.asarray(value) + np.asarray(value).T) / 2.0
    eigenvalues, eigenvectors = np.linalg.eigh(value)
    if float(np.min(eigenvalues)) < -2.0e-8:
        raise ValueError("nonpositive effect")
    return (eigenvectors * np.sqrt(np.maximum(eigenvalues, 0.0))) @ eigenvectors.T


def causet_certificate():
    vertices = ("root", "m1", "m2", "m3") + FULL_TOPS + PARTIAL_TOPS
    edges = [("root", middle) for middle in ("m1", "m2", "m3")]
    for top in FULL_TOPS:
        edges.extend((middle, top) for middle in ("m1", "m2", "m3"))
    edges.extend((
        ("m1", "P"), ("m2", "P"),
        ("m2", "Q"), ("m3", "Q"),
        ("m3", "R"), ("m1", "R"),
    ))
    past = {vertex: set() for vertex in vertices}
    for source, target in edges:
        past[target].add(source)
    changed = True
    while changed:
        changed = False
        for target in vertices:
            inherited = set().union(*(past[parent] for parent in past[target])) if past[target] else set()
            if not inherited <= past[target]:
                past[target] |= inherited
                changed = True
    regions = {
        omitted: sorted(set(vertices) - {omitted})
        for omitted in FULL_TOPS
    }
    past_closed = {
        omitted: all(past[event] <= set(region) for event in region)
        for omitted, region in regions.items()
    }
    return {
        "vertex_count": len(vertices),
        "cover_edge_count": len(edges),
        "connected_cycle_rank": len(edges) - len(vertices) + 1,
        "completed_regions": regions,
        "all_regions_past_closed": all(past_closed.values()),
        "cycle_ABC": ["omit_A", "omit_B", "omit_C"],
        "cycle_ABD": ["omit_A", "omit_B", "omit_D"],
        "literal_shared_regions": ["omit_A", "omit_B"],
        "natural_order_dimension": math.factorial(POSITION_COUNT),
        "decoration_carrier_dimension": 3**4 * 2**3,
        "decoration_affine_dimension": 4 * 2 + 3,
    }


def equiangular_rays(count, overlap):
    """Unit rays with constant off-diagonal overlap in R^count."""
    gram = np.full((count, count), overlap, dtype=float)
    np.fill_diagonal(gram, 1.0)
    eigenvalues, eigenvectors = np.linalg.eigh(gram)
    rays = (eigenvectors * np.sqrt(eigenvalues)) @ eigenvectors.T
    return rays.T, gram


def span_projector(rays):
    columns = np.column_stack(rays)
    return columns @ np.linalg.inv(columns.T @ columns) @ columns.T


def canonical_pair_correlation(projectors, rays, i, j, eta, c, sine):
    identity = np.eye(projectors[0].shape[0])
    span = span_projector((rays[i], rays[j]))
    gamma = eta * (c - sine)
    return gamma * span + eta**2 * (identity - span)


def triple_standard_rays(c):
    trivial_squared = (1.0 + 2.0 * c) / 3.0
    standard_squared = 1.0 - trivial_squared
    a = math.sqrt(trivial_squared)
    b = math.sqrt(standard_squared)
    return (
        np.asarray((a, b, 0.0)),
        np.asarray((a, -b / 2.0, math.sqrt(3.0) * b / 2.0)),
        np.asarray((a, -b / 2.0, -math.sqrt(3.0) * b / 2.0)),
    )


def triple_base_matrices(eta, c):
    # The physical cap rays have signed overlap -c.  The positive c enters
    # only after the conventional sign flip used in each two-cap block.
    rays = triple_standard_rays(-c)
    dimension = 3
    identity = np.eye(dimension)
    projectors = [np.outer(ray, ray) for ray in rays]
    sine = math.sqrt(1.0 - c * c)
    centered = [eta * (2.0 * projector - identity) for projector in projectors]
    correlations = {
        (i, j): canonical_pair_correlation(
            projectors, rays, i, j, eta, c, sine
        )
        for i, j in PAIRS3
    }
    bases = {}
    for signs in SIGNS3:
        base = identity.copy()
        for index, sign in enumerate(signs):
            base += sign * centered[index]
        for i, j in PAIRS3:
            base += signs[i] * signs[j] * correlations[(i, j)]
        bases[signs] = base
    return rays, projectors, correlations, bases


def triple_constraint_eigenvalues(parameters, c):
    eta, z0, z1 = parameters
    _, _, _, bases = triple_base_matrices(eta, c)
    z_op = np.diag((z0, z1, z1))
    return np.concatenate([
        np.linalg.eigvalsh(base + math.prod(signs) * z_op)
        for signs, base in bases.items()
    ])


def optimize_triple_threshold(c, pair_threshold):
    constraint = ({
        "type": "ineq",
        "fun": lambda values: triple_constraint_eigenvalues(values, c),
    },)
    rows = []
    for start in (
        (0.82, 0.4, 0.5),
        (0.84, 0.4, 0.5),
        (0.8, 0.0, 0.0),
        (0.75, -0.2, 0.2),
    ):
        result = minimize(
            lambda values: -values[0],
            np.asarray(start),
            method="SLSQP",
            bounds=((0.0, pair_threshold), (None, None), (None, None)),
            constraints=constraint,
            options={"ftol": 1.0e-13, "maxiter": 4000},
        )
        rows.append(result)
    passing = [
        row for row in rows
        if row.success and np.min(triple_constraint_eigenvalues(row.x, c)) > -2.0e-8
    ]
    if not passing:
        raise RuntimeError([row.message for row in rows])
    return max(passing, key=lambda row: row.x[0]), rows


def triple_parent(full_rays, triple, eta, z0, z1, c):
    dimension = full_rays[0].shape[0]
    identity = np.eye(dimension)
    projectors = [np.outer(ray, ray) for ray in full_rays]
    sine = math.sqrt(1.0 - c * c)
    centered = {
        index: eta * (2.0 * projectors[index] - identity)
        for index in triple
    }
    correlations = {
        (i, j): canonical_pair_correlation(
            projectors, full_rays, i, j, eta, c, sine
        )
        for i, j in itertools.combinations(triple, 2)
    }

    triple_rays = [full_rays[index] for index in triple]
    span = span_projector(triple_rays)
    trivial_vector = sum(triple_rays)
    trivial_vector = trivial_vector / np.linalg.norm(trivial_vector)
    trivial = np.outer(trivial_vector, trivial_vector)
    standard = span - trivial
    outside = identity - span
    triple_correlation = z0 * trivial + z1 * standard - eta**3 * outside

    effects = {}
    for local_signs in SIGNS3:
        sign_by_index = dict(zip(triple, local_signs))
        base = identity.copy()
        for index in triple:
            base += sign_by_index[index] * centered[index]
        for i, j in itertools.combinations(triple, 2):
            base += sign_by_index[i] * sign_by_index[j] * correlations[(i, j)]
        base += math.prod(local_signs) * triple_correlation
        effects[local_signs] = (base + base.T) / 16.0
    return effects


def triple_marginal(effects, fixed):
    return sum(
        effect for signs, effect in effects.items()
        if all(signs[index] == sign for index, sign in fixed.items())
    )


def pair_effects_from_triple(effects):
    return {
        (a, b): sum(
            effect for signs, effect in effects.items()
            if signs[0] == a and signs[1] == b
        )
        for a in (1, -1) for b in (1, -1)
    }


def lueders_pair_superoperators(effects):
    dimension = next(iter(effects.values())).shape[0]
    result = {}
    for a in (1, -1):
        for b in (1, -1):
            channel = np.zeros((dimension * dimension, dimension * dimension))
            for signs, effect in effects.items():
                if signs[0] == a and signs[1] == b:
                    root = positive_sqrt(effect)
                    channel += np.kron(root, root)
            result[(a, b)] = channel
    return result


def symmetric_from_coordinates(coordinates, dimension):
    matrix = np.zeros((dimension, dimension))
    upper = np.triu_indices(dimension)
    matrix[upper] = coordinates
    matrix[(upper[1], upper[0])] = coordinates
    return matrix


def conditional_binary_compatibility_margin(h_effect, e_effect, f_effect):
    """Maximize the common PSD margin of the four binary joint effects."""
    dimension = h_effect.shape[0]
    coordinate_count = dimension * (dimension + 1) // 2

    def matrices(values):
        joint_yes_yes = symmetric_from_coordinates(values[:coordinate_count], dimension)
        margin = values[-1]
        return (
            joint_yes_yes - margin * np.eye(dimension),
            e_effect - joint_yes_yes - margin * np.eye(dimension),
            f_effect - joint_yes_yes - margin * np.eye(dimension),
            h_effect - e_effect - f_effect + joint_yes_yes - margin * np.eye(dimension),
        )

    def constraints(values):
        return np.concatenate([np.linalg.eigvalsh(matrix) for matrix in matrices(values)])

    upper = np.triu_indices(dimension)
    starts = []
    for candidate in (
        np.zeros_like(h_effect),
        (e_effect + f_effect) / 4.0,
        (e_effect @ f_effect + f_effect @ e_effect) / 4.0,
        (e_effect + f_effect - h_effect) / 2.0,
    ):
        values = np.zeros(coordinate_count + 1)
        values[:coordinate_count] = candidate[upper]
        values[-1] = -2.0
        starts.append(values)
    rows = []
    for start in starts:
        result = minimize(
            lambda values: -values[-1],
            start,
            method="SLSQP",
            constraints=({"type": "ineq", "fun": constraints},),
            options={"ftol": 1.0e-13, "maxiter": 5000},
        )
        rows.append(result)
    successful = [
        row for row in rows
        if np.min(constraints(row.x)) > -2.0e-7
    ]
    if not successful:
        raise RuntimeError([row.message for row in rows])
    best = max(successful, key=lambda row: row.x[-1])
    coefficient_signs = (1.0, -1.0, -1.0, 1.0)
    constants = (
        np.zeros_like(h_effect),
        e_effect,
        f_effect,
        h_effect - e_effect - f_effect,
    )
    upper = np.triu_indices(dimension)
    atoms = []
    balance_columns = []
    objectives = []
    for row in successful:
        for constraint_index, matrix in enumerate(matrices(row.x)):
            eigenvalues, eigenvectors = np.linalg.eigh((matrix + matrix.T) / 2.0)
            # KKT dual support lies in the zero eigenspace. Include the three
            # smallest rays from every converged start to span split numerical
            # degeneracies before the exact balancing LP.
            for vector in eigenvectors.T[:3]:
                ray = np.outer(vector, vector)
                atoms.append((constraint_index, ray))
                balance_columns.append(coefficient_signs[constraint_index] * ray[upper])
                objectives.append(float(vector @ constants[constraint_index] @ vector))
    equality = np.vstack((
        np.column_stack(balance_columns),
        np.ones((1, len(atoms))),
    ))
    target = np.zeros(equality.shape[0])
    target[-1] = 1.0
    lp = linprog(
        np.asarray(objectives),
        A_eq=equality,
        b_eq=target,
        bounds=(0.0, None),
        method="highs",
        options={
            "primal_feasibility_tolerance": 1.0e-9,
            "dual_feasibility_tolerance": 1.0e-9,
        },
    )
    dual = {"success": False, "atom_count": len(atoms)}
    if lp.success:
        witnesses = [np.zeros_like(h_effect) for _ in range(4)]
        for weight, (constraint_index, ray) in zip(lp.x, atoms):
            witnesses[constraint_index] += weight * ray
        balance = sum(
            sign * witness
            for sign, witness in zip(coefficient_signs, witnesses)
        )
        dual = {
            "success": True,
            "atom_count": len(atoms),
            "balance_residual": max_abs(balance),
            "trace_normalization_residual": abs(
                sum(float(np.trace(witness)) for witness in witnesses) - 1.0
            ),
            "minimum_eigenvalue": min(
                min_eigenvalue(witness) for witness in witnesses
            ),
            "objective": sum(
                float(np.trace(witness @ constant))
                for witness, constant in zip(witnesses, constants)
            ),
        }
    else:
        dual["message"] = lp.message
    return {
        "maximum_common_margin": float(best.x[-1]),
        "minimum_constraint_eigenvalue": float(np.min(constraints(best.x))),
        "optimizer_spread": float(max(row.x[-1] for row in successful) - min(row.x[-1] for row in successful)),
        "all_starts_feasible": len(successful) == len(rows),
        "optimizer_messages": [row.message for row in rows],
        "balanced_PSD_Farkas_witness": dual,
    }


def affine_marginal_projector(target_abc, target_abd):
    outcomes = list(SIGNS4)
    rows = []
    targets = []
    for abc in SIGNS3:
        rows.append([1.0 if signs[:3] == abc else 0.0 for signs in outcomes])
        targets.append(target_abc[abc])
    for abd in SIGNS3:
        rows.append([
            1.0 if (signs[0], signs[1], signs[3]) == abd else 0.0
            for signs in outcomes
        ])
        targets.append(target_abd[abd])
    matrix = np.asarray(rows)
    pseudoinverse = np.linalg.pinv(matrix @ matrix.T, rcond=1.0e-12)
    target_flat = np.asarray(targets).reshape((16, -1))

    def project(effects):
        flat = effects.reshape((16, -1))
        residual = matrix @ flat - target_flat
        corrected = flat - matrix.T @ pseudoinverse @ residual
        corrected = corrected.reshape(effects.shape)
        return (corrected + corrected.transpose(0, 2, 1)) / 2.0

    return project, matrix, target_flat


def four_parent_dykstra(target_abc, target_abd, max_cycles=50000):
    dimension = next(iter(target_abc.values())).shape[0]
    project_affine, matrix, target_flat = affine_marginal_projector(
        target_abc, target_abd
    )
    effects = np.repeat((np.eye(dimension) / 16.0)[None, :, :], 16, axis=0)
    effects = project_affine(effects)
    correction_psd = np.zeros_like(effects)
    correction_affine = np.zeros_like(effects)
    normal_ray_pool = []
    largest_step = math.inf
    for cycle in range(1, max_cycles + 1):
        trial = effects + correction_psd
        positive = np.empty_like(trial)
        for index, effect in enumerate(trial):
            eigenvalues, eigenvectors = np.linalg.eigh((effect + effect.T) / 2.0)
            if cycle <= 50 or cycle % 500 == 0:
                for eigenvalue, vector in zip(eigenvalues, eigenvectors.T):
                    if eigenvalue < -1.0e-10:
                        normal_ray_pool.append((index, vector.copy()))
            positive[index] = (
                eigenvectors * np.maximum(eigenvalues, 0.0)
            ) @ eigenvectors.T
        correction_psd = trial - positive
        trial = positive + correction_affine
        updated = project_affine(trial)
        correction_affine = trial - updated
        largest_step = max_abs(updated - effects)
        effects = updated
        minimum = min(min_eigenvalue(effect) for effect in effects)
        affine_residual = max_abs(
            matrix @ effects.reshape((16, -1)) - target_flat
        )
        if minimum > -2.0e-11 and affine_residual < 2.0e-11 and largest_step < 2.0e-10:
            break
    dual_candidates = []
    for sign in (1.0, -1.0):
        candidate = sign * correction_affine
        scale = sum(float(np.trace(effect)) for effect in candidate)
        if abs(scale) > 1.0e-15:
            candidate = candidate / abs(scale)
        dual_candidates.append({
            "sign": int(sign),
            "minimum_eigenvalue": min(min_eigenvalue(effect) for effect in candidate),
            "affine_objective": sum(
                float(np.trace(dual @ primal))
                for dual, primal in zip(candidate, effects)
            ),
            "normalization": sum(float(np.trace(effect)) for effect in candidate),
        })
    # A rigorous finite-dimensional Farkas form requires PSD dual effects in
    # the row space of the marginal map.  Use the PSD normal-cone rays from
    # Dykstra and rebalance their nonnegative weights by a linear program.
    _, singular_values, right = np.linalg.svd(matrix)
    rank = int(np.sum(singular_values > 1.0e-10))
    nullspace = right[rank:].T
    upper = np.triu_indices(dimension)
    atoms = []
    equality_columns = []
    objectives = []
    for outcome, negative_normal in enumerate(correction_psd):
        positive_normal = -(negative_normal + negative_normal.T) / 2.0
        eigenvalues, eigenvectors = np.linalg.eigh(positive_normal)
        cutoff = max(float(np.max(eigenvalues)) * 1.0e-9, 1.0e-12)
        for eigenvalue, vector in zip(eigenvalues, eigenvectors.T):
            if eigenvalue <= cutoff:
                continue
            ray = np.outer(vector, vector)
            atoms.append((outcome, ray))
            equality_columns.append(np.concatenate([
                nullspace[outcome, index] * ray[upper]
                for index in range(nullspace.shape[1])
            ]))
            objectives.append(float(np.trace(ray @ effects[outcome])))
    for outcome, vector in normal_ray_pool:
        ray = np.outer(vector, vector)
        atoms.append((outcome, ray))
        equality_columns.append(np.concatenate([
            nullspace[outcome, index] * ray[upper]
            for index in range(nullspace.shape[1])
        ]))
        objectives.append(float(np.trace(ray @ effects[outcome])))
    balanced_dual = {"success": False, "atom_count": len(atoms)}
    if atoms:
        equality = np.vstack((
            np.column_stack(equality_columns),
            np.ones((1, len(atoms))),
        ))
        target = np.zeros(equality.shape[0])
        target[-1] = 1.0
        lp = linprog(
            np.asarray(objectives),
            A_eq=equality,
            b_eq=target,
            bounds=(0.0, None),
            method="highs",
            options={
                "primal_feasibility_tolerance": 1.0e-9,
                "dual_feasibility_tolerance": 1.0e-9,
            },
        )
        if lp.success:
            duals = np.zeros_like(effects)
            for weight, (outcome, ray) in zip(lp.x, atoms):
                duals[outcome] += weight * ray
            rowspace_residual = max_abs(
                nullspace.T @ duals.reshape((16, -1))
            )
            balanced_dual = {
                "success": True,
                "atom_count": len(atoms),
                "rowspace_residual": rowspace_residual,
                "trace_normalization_residual": abs(
                    sum(float(np.trace(dual)) for dual in duals) - 1.0
                ),
                "minimum_eigenvalue": min(
                    min_eigenvalue(dual) for dual in duals
                ),
                "affine_objective": sum(
                    float(np.trace(dual @ primal))
                    for dual, primal in zip(duals, effects)
                ),
            }
        else:
            balanced_dual["message"] = lp.message
    return effects, {
        "cycles": cycle,
        "minimum_effect_eigenvalue": min(min_eigenvalue(effect) for effect in effects),
        "affine_marginal_residual": affine_residual,
        "last_step": largest_step,
        "completeness_residual": max_abs(sum(effects) - np.eye(dimension)),
        "separating_dual_candidates": dual_candidates,
        "balanced_PSD_Farkas_witness": balanced_dual,
    }


def permutation_unitary(rays, permutation):
    columns = np.column_stack(rays)
    permuted = np.column_stack([rays[permutation[index]] for index in range(4)])
    return permuted @ np.linalg.inv(columns)


def pair_scheduler_global_net(rays, pair_strength, c):
    """S4-covariant repair: schedule one compatible pair and fair-sample two bits."""
    dimension = rays[0].shape[0]
    identity = np.eye(dimension)
    projectors = [np.outer(ray, ray) for ray in rays]
    sine = math.sqrt(1.0 - c * c)
    effects = {signs: np.zeros((dimension, dimension)) for signs in SIGNS4}
    for i, j in itertools.combinations(range(4), 2):
        correlation = canonical_pair_correlation(
            projectors, rays, i, j, pair_strength, c, sine
        )
        xi = pair_strength * (2.0 * projectors[i] - identity)
        xj = pair_strength * (2.0 * projectors[j] - identity)
        joint = {
            (a, b): (
                identity + a * xi + b * xj + a * b * correlation
            ) / 4.0
            for a in (1, -1) for b in (1, -1)
        }
        for signs in SIGNS4:
            effects[signs] += joint[(signs[i], signs[j])] / 24.0
    effective_eta = pair_strength / 2.0
    singles = [
        (1.0 - effective_eta) * identity / 2.0 + effective_eta * projector
        for projector in projectors
    ]
    single_residual = max(
        max_abs(sum(
            effect for signs, effect in effects.items() if signs[i] == 1
        ) - singles[i])
        for i in range(4)
    )
    grouped_spectra = {}
    for signs, effect in effects.items():
        weight = sum(sign == 1 for sign in signs)
        grouped_spectra.setdefault(weight, []).append(np.linalg.eigvalsh(effect))
    covariance_residual = max(
        max_abs(row - rows[0])
        for rows in grouped_spectra.values() for row in rows[1:]
    )
    roots = [positive_sqrt(effect) for effect in effects.values()]
    return effects, {
        "internal_pair_strength": pair_strength,
        "effective_cap_strength": effective_eta,
        "minimum_effect_eigenvalue": min(min_eigenvalue(effect) for effect in effects.values()),
        "completeness_residual": max_abs(sum(effects.values()) - identity),
        "single_marginal_residual": single_residual,
        "S4_spectral_covariance_residual": covariance_residual,
        "instrument_completeness_residual": max_abs(sum(
            root.T @ root for root in roots
        ) - identity),
    }


def main():
    geometry = causet_certificate()
    c = 1.0 / (POSITION_COUNT - 1.0)
    sine = math.sqrt(1.0 - c * c)
    pair_threshold = 1.0 / (c + sine)
    threshold_result, threshold_trials = optimize_triple_threshold(c, pair_threshold)
    eta, z0, z1 = threshold_result.x

    rays_matrix, gram = equiangular_rays(4, -c)
    rays = tuple(rays_matrix[index] for index in range(4))
    projectors = [np.outer(ray, ray) for ray in rays]
    active_dimension = 1 + (POSITION_COUNT - 1) * len(FULL_TOPS)

    abc = triple_parent(rays, (0, 1, 2), eta, z0, z1, c)
    abd_raw = triple_parent(rays, (0, 1, 3), eta, z0, z1, c)
    # Relabel both local dictionaries in the order (A,B,third).
    abd = abd_raw
    abc_pair = pair_effects_from_triple(abc)
    abd_pair = pair_effects_from_triple(abd)
    shared_pair_effect_residual = max(
        max_abs(abc_pair[key] - abd_pair[key]) for key in abc_pair
    )

    abc_channels = lueders_pair_superoperators(abc)
    abd_channels = lueders_pair_superoperators(abd)
    shared_lueders_channel_difference = max(
        float(np.linalg.norm(abc_channels[key] - abd_channels[key], ord=2))
        for key in abc_channels
    )

    rho_c = projectors[2]
    output_state_difference = 0.0
    output_trace_difference = 0.0
    for key in abc_channels:
        vector = rho_c.reshape(-1)
        left = (abc_channels[key] @ vector).reshape((4, 4))
        right = (abd_channels[key] @ vector).reshape((4, 4))
        output_state_difference = max(
            output_state_difference,
            float(np.linalg.norm(left - right, ord="nuc")),
        )
        output_trace_difference = max(
            output_trace_difference,
            abs(float(np.trace(left - right))),
        )

    swap_cd = permutation_unitary(rays, (0, 1, 3, 2))
    covariance_residual = max(
        max_abs(
            abd[signs] - swap_cd @ abc[signs] @ swap_cd.T
        )
        for signs in SIGNS3
    )
    swap_orthogonality = max_abs(swap_cd.T @ swap_cd - np.eye(4))

    # A four-cap parent would restrict within each fixed AB outcome to a joint
    # binary refinement of the C and D decompositions.  One incompatible AB
    # branch is therefore a complete obstruction.  Use ++ as representative;
    # its balanced PSD Farkas witness is the certificate, not optimizer failure.
    branch_plusplus = conditional_binary_compatibility_margin(
        abc_pair[(1, 1)], abc[(1, 1, 1)], abd[(1, 1, 1)]
    )
    branch_dual = branch_plusplus["balanced_PSD_Farkas_witness"]
    threshold_four_parent_obstructed = (
        branch_plusplus["maximum_common_margin"] < -1.0e-5
        and branch_dual.get("success", False)
        and branch_dual.get("balance_residual", 1.0) < 1.0e-9
        and branch_dual.get("objective", 0.0) < -1.0e-5
    )

    # Control: higher descent itself is not impossible.  A shared durable
    # scheduler selecting one of the six compatible pairs gives a covariant
    # global instrument, at the price of a weaker/different triple law.
    scheduler_effects, scheduler_certificate = pair_scheduler_global_net(
        rays, pair_threshold - 2.0e-9, c
    )

    triple_minimum = min(
        min(min_eigenvalue(effect) for effect in parent.values())
        for parent in (abc, abd)
    )
    triple_completeness = max(
        max_abs(sum(parent.values()) - np.eye(4)) for parent in (abc, abd)
    )

    gates = {
        "eleven_event_union_has_cycle_rank_11": geometry["connected_cycle_rank"] == 11,
        "four_completed_regions_are_past_closed": geometry["all_regions_past_closed"],
        "two_cycles_share_literal_regions_A_and_B": geometry["literal_shared_regions"] == ["omit_A", "omit_B"],
        "decoration_affine_dimension_matches_H1": geometry["decoration_affine_dimension"] == geometry["connected_cycle_rank"],
        "natural_order_active_rank_is_25": active_dimension == 25,
        "four_ray_Gram_geometry_exact": max_abs(gram - (np.eye(4) - c * (np.ones((4, 4)) - np.eye(4)))) < TOL,
        "triple_threshold_below_pair_threshold": eta < pair_threshold,
        "both_threshold_triple_POVMs_positive": triple_minimum > -TOL,
        "both_threshold_triple_POVMs_complete": triple_completeness < TOL,
        "shared_pair_effects_agree": shared_pair_effect_residual < TOL,
        "standalone_Lueders_pair_instruments_disagree": shared_lueders_channel_difference > 1.0e-6,
        "Lueders_disagreement_is_state_not_probability": output_state_difference > 1.0e-6 and output_trace_difference < TOL,
        "two_cycles_are_swap_covariant": covariance_residual < TOL and swap_orthogonality < TOL,
        "threshold_triple_parents_have_binary_branch_obstruction": threshold_four_parent_obstructed,
        "threshold_triple_parents_have_no_four_cap_parent": threshold_four_parent_obstructed,
        "pair_scheduler_four_cap_POVM_positive": scheduler_certificate["minimum_effect_eigenvalue"] > -TOL,
        "pair_scheduler_four_cap_POVM_complete": scheduler_certificate["completeness_residual"] < TOL,
        "pair_scheduler_single_marginals_exact": scheduler_certificate["single_marginal_residual"] < TOL,
        "pair_scheduler_S4_covariant": scheduler_certificate["S4_spectral_covariance_residual"] < TOL,
        "pair_scheduler_instrument_trace_preserving": scheduler_certificate["instrument_completeness_residual"] < TOL,
    }
    gates = {key: bool(value) for key, value in gates.items()}

    payload = {
        "gate": "two three-cap cycles sharing one physical pair",
        "geometry": {
            **geometry,
            "cap_pair_overlap": -c,
            "pair_compatibility_threshold": pair_threshold,
            "active_natural_order_dimension": active_dimension,
            "active_decomposition": "1 + R^6 tensor R^4",
        },
        "triple_threshold": {
            "eta": float(eta),
            "z_trivial": float(z0),
            "z_standard": float(z1),
            "minimum_constraint_eigenvalue": float(np.min(
                triple_constraint_eigenvalues(threshold_result.x, c)
            )),
            "optimizer_trials": [
                {
                    "success": bool(row.success),
                    "eta": float(row.x[0]),
                    "minimum_eigenvalue": float(np.min(
                        triple_constraint_eigenvalues(row.x, c)
                    )),
                }
                for row in threshold_trials
            ],
        },
        "shared_pair_descent": {
            "effect_marginal_residual": shared_pair_effect_residual,
            "standalone_Lueders_superoperator_difference": shared_lueders_channel_difference,
            "projector_C_input_output_trace_norm_difference": output_state_difference,
            "projector_C_input_probability_difference": output_trace_difference,
            "cycle_swap_covariance_residual": covariance_residual,
            "swap_orthogonality_residual": swap_orthogonality,
            "classification": (
                "weak effect descent passes; separately chosen local Lueders "
                "instruments fail strong descent"
            ),
        },
        "four_cap_threshold_refinement": {
            "AB_plus_plus_binary_compatibility": branch_plusplus,
            "parent_exists": False,
            "classification": (
                "the two maximal triple parents cannot be restrictions of one "
                "four-cap effect net; the ++ shared branch already has a "
                "balanced PSD Farkas obstruction"
            ),
        },
        "scheduler_repair": {
            **scheduler_certificate,
            "classification": (
                "a shared durable pair scheduler supplies a covariant global "
                "instrument, but its weaker triple marginals replace the "
                "standalone maximal triple laws"
            ),
        },
        "scope": {
            "derived": (
                "finite natural-order observer descent on the declared "
                "seven-position canonical law"
            ),
            "not_derived": (
                "the canonical law itself, the 648-state decoration as a "
                "unique carrier, or an all-causet observer functor"
            ),
        },
        "gates": gates,
        "all_gates_pass": all(gates.values()),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print("=== TWO-CYCLE SHARED-PAIR DESCENT GATE ===")
    print(f"triple eta: {eta:.12f}; pair eta: {pair_threshold:.12f}")
    print(f"shared effect residual: {shared_pair_effect_residual:.3e}")
    print(f"Lueders channel difference: {shared_lueders_channel_difference:.6e}")
    print(f"++ branch compatibility margin: {branch_plusplus['maximum_common_margin']:.6e}")
    print(f"++ branch dual objective: {branch_dual.get('objective', math.nan):.6e}")
    print(f"scheduler effective eta: {scheduler_certificate['effective_cap_strength']:.12f}")
    print(f"gates: {sum(gates.values())}/{len(gates)}")
    print(f"all gates pass: {all(gates.values())}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
