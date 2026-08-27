"""NPT-nullspace gate for the three-cylinder non-Markov CST model.

The saved D3 witness gave only separable endpoint-fiber kernels.  That may be
an accident of the chosen null vector, or a consequence of refoliation and
cylinder consistency.  This gate searches the same deterministic invariant
2,500-orbital sector for a cylinder-null direction H such that

    epsilon_NPT < epsilon_PSD,

where epsilon_NPT is the first loss of positivity after partial transpose on
an exact physical endpoint fiber, and epsilon_PSD is a rigorous global
Gershgorin/whitened-row lower bound for positivity of diag(p) + epsilon H.

A strict inequality is a certificate: the global decoherence matrix remains
positive while the endpoint-fiber state is NPT and hence entangled.
"""

from __future__ import annotations

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import nonmarkov_bounded_predictive_memory_gate as memory  # noqa: E402
import nonmarkov_cp_qubit_instrument_gate as cp  # noqa: E402
import nonmarkov_three_cylinder_refoliation_gate as three  # noqa: E402
import nonmarkov_whole_history_two_cylinder_gate as two  # noqa: E402


peer = three.peer
TOL = 1.0e-10
JSON_PATH = HERE / "nonmarkov_npt_nullspace_gate.json"
MD_PATH = HERE / "nonmarkov_npt_nullspace_gate.md"
RANDOM_SEED = 260700096


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def build_model():
    relation, ideals, two_paths, two_index, _ = two.build_path_space()
    paths, path_index, children = three.build_three_path_space(two_paths)
    first_second = three.swap_first_second(paths, path_index)
    second_third = three.swap_second_third(paths, path_index)
    automorphisms = peer.seven.poset_automorphisms(
        relation, tuple(range(5))
    )
    parent_permutations = tuple(
        three.permutation_from_parent_mapping(paths, path_index, mapping)
        for mapping in automorphisms
    )
    group = two.permutation_group(
        (first_second, second_third) + parent_permutations, len(paths)
    )
    old_witness, _ = three.reconstruct_two_witness(
        two_paths, two_index, relation
    )
    orbitals = three.build_candidate_sector(
        paths, children, group, old_witness
    )
    constraints, _ = three.constraint_matrix(
        orbitals, paths, len(two_paths), len(ideals)
    )
    endpoint_keys, actions, _ = memory.classify_physical_actions(
        two_paths, paths
    )
    fiber_map = defaultdict(list)
    for parent, key in enumerate(endpoint_keys):
        fiber_map[key].append(parent)
    fibers = tuple(
        tuple(value) for value in fiber_map.values() if len(value) > 1
    )
    return {
        "relation": relation,
        "ideals": ideals,
        "two_paths": two_paths,
        "paths": paths,
        "children": children,
        "group": group,
        "old_witness": old_witness,
        "orbitals": orbitals,
        "constraints": constraints,
        "actions": actions,
        "fibers": fibers,
    }


def induced_parent_permutations(fiber, children, paths, actions, group):
    """Group elements preserving this exact fiber and its action labels."""
    local = {parent: index for index, parent in enumerate(fiber)}
    induced = set()
    for permutation in group:
        image = []
        valid = True
        for parent in fiber:
            mapped_parents = {
                paths[int(permutation[child])]["parent_index"]
                for child in children[parent]
            }
            if len(mapped_parents) != 1:
                valid = False
                break
            mapped_parent = next(iter(mapped_parents))
            if mapped_parent not in local:
                valid = False
                break
            if any(
                actions[int(permutation[child])] != actions[child]
                for child in children[parent]
            ):
                valid = False
                break
            image.append(local[mapped_parent])
        if valid and len(set(image)) == len(fiber):
            induced.add(tuple(image))
    return tuple(sorted(induced))


def null_projector(constraints):
    gram_inverse = np.linalg.pinv(
        constraints @ constraints.T, rcond=1.0e-12
    )

    def project(vector):
        projected = vector - constraints.T @ (
            gram_inverse @ (constraints @ vector)
        )
        norm = float(np.linalg.norm(projected))
        if norm < 1.0e-12:
            return None
        return projected / norm

    return project


def family_data(model):
    result = {}
    for family, couplings in peer.coupling_families().items():
        _, two_weights = two.path_probabilities(
            model["relation"], model["ideals"],
            model["two_paths"], couplings,
        )
        three_weights, _ = three.three_probabilities(
            model["paths"], model["two_paths"], two_weights, couplings
        )
        result[family] = three_weights
    return result


def fiber_operators(fiber, model, edges, weights):
    response, parent_index, action_index, action_types = (
        memory.perturbation_response(
            fiber, model["children"], model["actions"],
            edges, model["paths"],
        )
    )
    parent_count = len(fiber)
    action_count = len(action_types)
    perturbation = memory.kernel_from_response(
        response, parent_count, action_count
    )
    classical_response = memory.classical_response(
        fiber, model["children"], model["actions"], weights,
        parent_index, action_index, action_types,
    )
    classical = memory.kernel_from_response(
        classical_response, parent_count, action_count
    )
    active = np.flatnonzero(np.diag(classical) > 1.0e-15)
    classical = classical[np.ix_(active, active)]
    perturbation_pt = cp.partial_transpose_past(
        perturbation, parent_count, action_count
    )[np.ix_(active, active)]
    perturbation = perturbation[np.ix_(active, active)]
    return classical, perturbation, perturbation_pt, action_count, active


def evaluate(coefficients, model, weights_by_family, target_fibers):
    edges = three.edge_dictionary(coefficients, model["orbitals"])
    if not edges:
        return None
    best = None
    maximum_pt_odd = 0.0
    family_bounds = {
        family: three.whitened_row_bound(edges, weights)
        for family, weights in weights_by_family.items()
    }
    for fiber_number, fiber in enumerate(target_fibers):
        for family, weights in weights_by_family.items():
            classical, perturbation, perturbation_pt, action_count, active = (
                fiber_operators(fiber, model, edges, weights)
            )
            maximum_pt_odd = max(
                maximum_pt_odd,
                three.max_abs(perturbation_pt - perturbation),
            )
            diagonal = np.diag(classical)
            inverse_sqrt = 1.0 / np.sqrt(diagonal)
            whitened_pt = (
                inverse_sqrt[:, None]
                * perturbation_pt
                * inverse_sqrt[None, :]
            )
            eigenvalues = np.linalg.eigvalsh(whitened_pt)
            bound = family_bounds[family]
            if bound <= 0.0:
                continue
            epsilon_psd = 1.0 / bound
            for sign, extremum in (
                (1, float(eigenvalues.min())),
                (-1, -float(eigenvalues.max())),
            ):
                if extremum >= -1.0e-13:
                    continue
                epsilon_npt = -1.0 / extremum
                ratio = epsilon_npt / epsilon_psd
                row = {
                    "ratio_epsilon_NPT_over_certified_epsilon_PSD": ratio,
                    "epsilon_NPT": epsilon_npt,
                    "certified_epsilon_PSD": epsilon_psd,
                    "family": family,
                    "fiber_number": fiber_number,
                    "fiber": fiber,
                    "fiber_size": len(fiber),
                    "physical_action_count": action_count,
                    "active_parent_action_states": len(active),
                    "direction_sign": sign,
                    "partial_transpose_extremal_generalized_eigenvalue": (
                        extremum
                    ),
                    "global_whitened_row_bound": bound,
                }
                if best is None or ratio < best["ratio_epsilon_NPT_over_certified_epsilon_PSD"]:
                    best = row
    return {
        "best": best,
        "maximum_left_partial_transpose_odd_entry": maximum_pt_odd,
        "edges": edges,
        "family_bounds": family_bounds,
    }


def balanced_absolute_spectral_bound(edges, weights, size, iterations=240):
    """Certified Collatz bound on rho(|diag(w)^-1/2 H diag(w)^-1/2|).

    Gershgorin corresponds to the Collatz test vector x=1.  Perron balancing
    supplies a much sharper positive test vector while preserving the upper-
    bound direction.  Components are normalized separately so reducibility
    cannot suppress a smaller component numerically.
    """
    parent = np.arange(size, dtype=int)

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return int(node)

    def union(left, right):
        left_root = find(left)
        right_root = find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for left, right in edges:
        union(left, right)
    component_edges = defaultdict(list)
    for (left, right), value in edges.items():
        component_edges[find(left)].append((left, right, value))

    maximum = 0.0
    for rows in component_edges.values():
        nodes = tuple(sorted({node for left, right, _ in rows for node in (left, right)}))
        local = {node: index for index, node in enumerate(nodes)}
        left = np.asarray([local[row[0]] for row in rows], dtype=int)
        right = np.asarray([local[row[1]] for row in rows], dtype=int)
        values = np.asarray([
            abs(row[2]) / math.sqrt(weights[row[0]] * weights[row[1]])
            for row in rows
        ])
        vector = np.ones(len(nodes))
        upper = math.inf
        for _ in range(iterations):
            image = vector.copy()  # Perron iteration for I + |W|.
            np.add.at(image, left, values * vector[right])
            np.add.at(image, right, values * vector[left])
            upper = float(np.max(image / vector) - 1.0)
            vector = image / float(image.max())
        maximum = max(maximum, upper)
    # Roundoff guard; Collatz is rigorous in exact arithmetic.
    return maximum * (1.0 + 1.0e-12) + 1.0e-12


def lanczos_extreme_eigenvalues(edges, weights, size, iterations=260):
    """High-accuracy sign-specific diagnostic for the whitened perturbation."""
    left = np.asarray([edge[0] for edge in edges], dtype=int)
    right = np.asarray([edge[1] for edge in edges], dtype=int)
    values = np.asarray([
        value / math.sqrt(weights[edge[0]] * weights[edge[1]])
        for edge, value in edges.items()
    ])

    def multiply(vector):
        result = np.zeros(size)
        np.add.at(result, left, values * vector[right])
        np.add.at(result, right, values * vector[left])
        return result

    rng = np.random.default_rng(RANDOM_SEED + 2)
    basis = np.zeros((size, iterations))
    diagonal = []
    off_diagonal = []
    vector = rng.normal(size=size)
    vector /= float(np.linalg.norm(vector))
    previous = np.zeros(size)
    beta = 0.0
    used = 0
    for column in range(iterations):
        basis[:, column] = vector
        image = multiply(vector) - beta * previous
        alpha = float(vector @ image)
        image -= alpha * vector
        # Full reorthogonalization keeps the extremal Ritz values trustworthy.
        projection = basis[:, :column + 1].T @ image
        image -= basis[:, :column + 1] @ projection
        projection = basis[:, :column + 1].T @ image
        image -= basis[:, :column + 1] @ projection
        new_beta = float(np.linalg.norm(image))
        diagonal.append(alpha)
        used = column + 1
        if new_beta < 1.0e-13:
            break
        if column + 1 < iterations:
            off_diagonal.append(new_beta)
        previous = vector
        vector = image / new_beta
        beta = new_beta
    tridiagonal = np.diag(np.asarray(diagonal))
    if used > 1:
        off = np.asarray(off_diagonal[:used - 1])
        tridiagonal += np.diag(off, 1) + np.diag(off, -1)
    eigenvalues = np.linalg.eigvalsh(tridiagonal)
    return float(eigenvalues.min()), float(eigenvalues.max()), used


def candidate_vectors(model, project, target_fibers):
    dimension = len(model["orbitals"])
    alignment = three.old_alignment_vector(
        model["orbitals"], model["paths"], model["old_witness"]
    )
    projected = project(alignment)
    if projected is not None:
        yield "old-witness-aligned", projected

    target_parents = {parent for fiber in target_fibers for parent in fiber}
    targeted = []
    for orbital_index, orbital in enumerate(model["orbitals"]):
        if any(
            model["paths"][left]["parent_index"] in target_parents
            and model["paths"][right]["parent_index"] in target_parents
            for left, right in orbital
        ):
            targeted.append(orbital_index)
    # Deterministic spread through all target-touching orbital directions.
    if targeted:
        selections = np.linspace(
            0, len(targeted) - 1, min(160, len(targeted)), dtype=int
        )
        for selection in selections:
            vector = np.zeros(dimension)
            orbital_index = targeted[int(selection)]
            vector[orbital_index] = 1.0
            projected = project(vector)
            if projected is not None:
                yield f"targeted-unit-{orbital_index}", projected

    rng = np.random.default_rng(RANDOM_SEED)
    for number in range(128):
        vector = np.zeros(dimension)
        support = rng.choice(dimension, size=12, replace=False)
        vector[support] = rng.normal(size=len(support))
        projected = project(vector)
        if projected is not None:
            yield f"sparse-random-{number}", projected
    for number in range(64):
        projected = project(rng.normal(size=dimension))
        if projected is not None:
            yield f"dense-random-{number}", projected


def certify_winner(name, coefficients, evaluation, model, weights_by_family):
    winner = dict(evaluation["best"])
    family = winner["family"]
    fiber = tuple(winner["fiber"])
    weights = weights_by_family[family]
    epsilon_npt = winner["epsilon_NPT"]
    epsilon_psd = winner["certified_epsilon_PSD"]
    epsilon = math.sqrt(epsilon_npt * epsilon_psd)
    sign = winner["direction_sign"]
    classical, perturbation, perturbation_pt, _, _ = fiber_operators(
        fiber, model, evaluation["edges"], weights
    )
    physical_kernel = classical + sign * epsilon * perturbation
    physical_pt = classical + sign * epsilon * perturbation_pt
    global_minimum_bound = (
        1.0 - epsilon * winner["global_whitened_row_bound"]
    ) * float(weights.min())
    constraint_residual = three.max_abs(model["constraints"] @ coefficients)
    induced_two = three.coarse_two_matrix(
        evaluation["edges"], model["paths"], len(model["two_paths"])
    )
    first_coarse = two.coarse_matrix(
        model["two_paths"], len(model["ideals"])
    )
    winner.update({
        "candidate_name": name,
        "chosen_epsilon_geometric_between_thresholds": epsilon,
        "strict_threshold_margin": epsilon_psd - epsilon_npt,
        "minimum_fiber_kernel_eigenvalue": float(
            np.linalg.eigvalsh(physical_kernel).min()
        ),
        "minimum_partial_transpose_eigenvalue": float(
            np.linalg.eigvalsh(physical_pt).min()
        ),
        "minimum_certified_global_D3_eigenvalue": global_minimum_bound,
        "maximum_cylinder_null_residual": three.max_abs(induced_two),
        "maximum_first_cylinder_null_residual": three.max_abs(
            first_coarse @ induced_two @ first_coarse.T
        ),
        "maximum_linear_constraint_residual": constraint_residual,
        "maximum_DGC_residual": three.sparse_symmetry_residual(
            evaluation["edges"], model["group"]
        ),
        "nonzero_history_edges": len(evaluation["edges"]),
        "maximum_left_partial_transpose_odd_entry": evaluation[
            "maximum_left_partial_transpose_odd_entry"
        ],
    })
    return winner


def write_markdown(result):
    winner = result.get("winner")
    if winner is None:
        search = result["search"]
        diagnostic = search["sign_specific_diagnostic"]
        local = search["local_refinement"]
        balanced_ratio = diagnostic["balanced_absolute_bound_ratio"]
        conclusion = (
            "The gate **does not pass**: no tested refoliation-invariant, "
            "cylinder-null direction became NPT while global positivity was "
            "still certified.  This is a strong constrained negative result, "
            "not yet a proof over the full nullspace."
        )
        details = f"""

## Threshold search

- Initial directions tested: {search['directions_tested']}
- Partial-transpose-odd initial directions: {search['partial_transpose_odd_directions']}
- Local-refinement proposals: {len(local)}
- Accepted local improvements: {sum(row['accepted'] for row in local)}
- Best rigorous balanced threshold ratio: {balanced_ratio:.12g}
- Sign-specific Lanczos diagnostic ratio: {diagnostic['estimated_epsilon_NPT_over_sign_specific_epsilon_PSD']:.12g}

A pass requires a strict ratio below one.  The sign-specific diagnostic is
supporting evidence rather than the positivity certificate.

## Interpretation

The exceptional fibers admit partial-transpose-odd responses algebraically,
but those responses appear locked to the boundary of the globally positive
decoherence cone.  The next useful task is an analytical positivity-preserver
test on those six fibers, not a larger undirected random search.
"""
    else:
        conclusion = (
            "The gate **passes**.  Refoliation and cylinder consistency do not "
            "force separability: an invariant cylinder-null direction becomes "
            "NPT while the full D3 decoherence matrix is still rigorously PSD."
        )
        details = f"""

## Winning certificate

- Candidate: `{winner['candidate_name']}`
- Family: `{winner['family']}`; endpoint fiber size {winner['fiber_size']}
- Threshold ratio `epsilon_NPT / epsilon_PSD`: {winner['ratio_epsilon_NPT_over_certified_epsilon_PSD']:.12g}
- Chosen epsilon: {winner['chosen_epsilon_geometric_between_thresholds']:.12g}
- Certified global minimum-eigenvalue bound: {winner['minimum_certified_global_D3_eigenvalue']:.12g}
- Endpoint-fiber minimum eigenvalue: {winner['minimum_fiber_kernel_eigenvalue']:.12g}
- Partial-transpose minimum eigenvalue: {winner['minimum_partial_transpose_eigenvalue']:.12g}
- Cylinder-null residual: {winner['maximum_cylinder_null_residual']:.3e}
- DGC residual: {winner['maximum_DGC_residual']:.3e}
"""
    text = f"""# NPT nullspace gate

{conclusion}

## Symmetry reduction

The exact action-preserving refoliation subgroup forces full parent permutation
symmetry on {result['symmetry']['fully_symmetric_fibers']} of
{result['symmetry']['nontrivial_fibers']} nontrivial endpoint fibers.  Those
fibers are automatically invariant under partial transpose.  The search was
therefore restricted to the {result['symmetry']['searched_three_parent_fibers']}
three-parent fibers not covered by that obstruction.
{details}

## Scope

This calculation covers a deterministic 2,500-orbital invariant sector, not
the entire full-history cone.  It neither proves PPT over every null direction
nor alters the completed-boundary quantum functional.
"""
    MD_PATH.write_text(text, encoding="utf-8")


def main():
    model = build_model()
    print(
        "built model:", len(model["paths"]), "three-histories,",
        len(model["orbitals"]), "invariant orbitals", flush=True,
    )
    symmetry_rows = []
    for fiber_number, fiber in enumerate(model["fibers"]):
        induced = induced_parent_permutations(
            fiber, model["children"], model["paths"],
            model["actions"], model["group"],
        )
        symmetry_rows.append({
            "fiber_number": fiber_number,
            "fiber": fiber,
            "fiber_size": len(fiber),
            "induced_parent_permutations": induced,
            "full_symmetric_group": len(induced) == math.factorial(len(fiber)),
        })
    fully_symmetric = sum(row["full_symmetric_group"] for row in symmetry_rows)
    target_fibers = tuple(
        tuple(row["fiber"])
        for row in symmetry_rows
        if not row["full_symmetric_group"]
    )
    print(
        "symmetry obstruction:", fully_symmetric, "/",
        len(symmetry_rows), "fibers forced PT-even; searching",
        len(target_fibers), flush=True,
    )

    constraints = model["constraints"]
    rank = int(np.linalg.matrix_rank(constraints, tol=TOL))
    project = null_projector(constraints)
    weights_by_family = family_data(model)
    best_name = None
    best_coefficients = None
    best_evaluation = None
    leaderboard = []
    tested = 0
    pt_odd_directions = 0
    for name, coefficients in candidate_vectors(model, project, target_fibers):
        evaluation = evaluate(
            coefficients, model, weights_by_family, target_fibers
        )
        tested += 1
        if evaluation is None:
            continue
        if evaluation["maximum_left_partial_transpose_odd_entry"] > TOL:
            pt_odd_directions += 1
        if (
            evaluation["best"] is not None
            and (
                best_evaluation is None
                or evaluation["best"]["ratio_epsilon_NPT_over_certified_epsilon_PSD"]
                < best_evaluation["best"]["ratio_epsilon_NPT_over_certified_epsilon_PSD"]
            )
        ):
            best_name = name
            best_coefficients = coefficients.copy()
            best_evaluation = evaluation
        if evaluation["best"] is not None:
            leaderboard.append((
                evaluation["best"][
                    "ratio_epsilon_NPT_over_certified_epsilon_PSD"
                ],
                name,
                coefficients.copy(),
                evaluation,
            ))
            leaderboard.sort(key=lambda row: row[0])
            del leaderboard[12:]
        if tested % 32 == 0:
            ratio = (
                best_evaluation["best"]["ratio_epsilon_NPT_over_certified_epsilon_PSD"]
                if best_evaluation is not None else math.inf
            )
            print(
                "tested", tested, "directions; best threshold ratio", ratio,
                flush=True,
            )

    # The row-sum screen is deliberately conservative.  Refine its leading
    # candidates with a still-certified Perron/Collatz diagonal balancing.
    balanced_rows = []
    balanced_winner = None
    for _, name, coefficients, evaluation in leaderboard:
        candidate = dict(evaluation["best"])
        family = candidate["family"]
        balanced_bound = balanced_absolute_spectral_bound(
            evaluation["edges"], weights_by_family[family],
            len(model["paths"]),
        )
        candidate["Gershgorin_whitened_row_bound"] = candidate[
            "global_whitened_row_bound"
        ]
        candidate["global_whitened_row_bound"] = balanced_bound
        candidate["certified_epsilon_PSD"] = 1.0 / balanced_bound
        candidate["ratio_epsilon_NPT_over_certified_epsilon_PSD"] = (
            candidate["epsilon_NPT"] * balanced_bound
        )
        evaluation = dict(evaluation)
        evaluation["best"] = candidate
        balanced_rows.append({
            "candidate_name": name,
            "family": family,
            "balanced_absolute_spectral_bound": balanced_bound,
            "threshold_ratio": candidate[
                "ratio_epsilon_NPT_over_certified_epsilon_PSD"
            ],
        })
        if (
            balanced_winner is None
            or candidate["ratio_epsilon_NPT_over_certified_epsilon_PSD"]
            < balanced_winner[0]
        ):
            balanced_winner = (
                candidate["ratio_epsilon_NPT_over_certified_epsilon_PSD"],
                name,
                coefficients,
                evaluation,
            )

    # A near miss can be a coordinate artifact.  Pre-register a small,
    # deterministic local search around the best balanced direction rather
    # than interpreting the sampled basis directions as exhaustive.
    local_search_rows = []
    if balanced_winner is not None and balanced_winner[0] >= 1.0:
        current_ratio, current_name, current_coefficients, current_evaluation = (
            balanced_winner
        )
        rng = np.random.default_rng(RANDOM_SEED + 1)
        dimension = len(model["orbitals"])
        for iteration in range(72):
            raw = np.zeros(dimension)
            if iteration < 48:
                support_pool = np.arange(
                    max(0, 2026 - 180), min(dimension, 2026 + 181)
                )
                support = rng.choice(support_pool, size=10, replace=False)
            else:
                support = rng.choice(dimension, size=16, replace=False)
            raw[support] = rng.normal(size=len(support))
            direction = project(raw)
            if direction is None:
                continue
            step = 0.65 * (0.965 ** iteration)
            proposal = current_coefficients + step * direction
            proposal /= float(np.linalg.norm(proposal))
            evaluation = evaluate(
                proposal, model, weights_by_family, target_fibers
            )
            if evaluation is None or evaluation["best"] is None:
                continue
            candidate = dict(evaluation["best"])
            family = candidate["family"]
            balanced_bound = balanced_absolute_spectral_bound(
                evaluation["edges"], weights_by_family[family],
                len(model["paths"]),
            )
            ratio = candidate["epsilon_NPT"] * balanced_bound
            accepted = ratio < current_ratio
            local_search_rows.append({
                "iteration": iteration,
                "step": step,
                "ratio": ratio,
                "accepted": accepted,
                "family": family,
            })
            if accepted:
                candidate["Gershgorin_whitened_row_bound"] = candidate[
                    "global_whitened_row_bound"
                ]
                candidate["global_whitened_row_bound"] = balanced_bound
                candidate["certified_epsilon_PSD"] = 1.0 / balanced_bound
                candidate[
                    "ratio_epsilon_NPT_over_certified_epsilon_PSD"
                ] = ratio
                evaluation = dict(evaluation)
                evaluation["best"] = candidate
                current_ratio = ratio
                current_name = f"local-search-{iteration}"
                current_coefficients = proposal
                current_evaluation = evaluation
                balanced_winner = (
                    current_ratio, current_name,
                    current_coefficients, current_evaluation,
                )
            if (iteration + 1) % 12 == 0:
                print(
                    "local refinement", iteration + 1,
                    "best balanced threshold ratio", current_ratio,
                    flush=True,
                )
    winner = None
    sign_specific_diagnostic = None
    if balanced_winner is not None:
        ratio, name, coefficients, evaluation = balanced_winner
        candidate = evaluation["best"]
        family = candidate["family"]
        minimum, maximum, iterations = lanczos_extreme_eigenvalues(
            evaluation["edges"], weights_by_family[family],
            len(model["paths"]),
        )
        adverse = -minimum if candidate["direction_sign"] == 1 else maximum
        estimated_epsilon_psd = 1.0 / adverse
        sign_specific_diagnostic = {
            "candidate_name": name,
            "family": family,
            "direction_sign": candidate["direction_sign"],
            "Lanczos_iterations": iterations,
            "estimated_minimum_whitened_eigenvalue": minimum,
            "estimated_maximum_whitened_eigenvalue": maximum,
            "estimated_sign_specific_epsilon_PSD": estimated_epsilon_psd,
            "estimated_epsilon_NPT_over_sign_specific_epsilon_PSD": (
                candidate["epsilon_NPT"] / estimated_epsilon_psd
            ),
            "balanced_absolute_bound_ratio": ratio,
        }
    if balanced_winner is not None and balanced_winner[0] < 1.0 - 1.0e-8:
        _, name, coefficients, evaluation = balanced_winner
        winner = certify_winner(
            name, coefficients, evaluation, model, weights_by_family,
        )
    result = {
        "gate": "pass" if winner is not None else "no_certificate_found",
        "symmetry": {
            "nontrivial_fibers": len(symmetry_rows),
            "fully_symmetric_fibers": fully_symmetric,
            "searched_three_parent_fibers": len(target_fibers),
            "rows": symmetry_rows,
        },
        "linear_space": {
            "invariant_orbitals": len(model["orbitals"]),
            "constraint_rank": rank,
            "nullity_lower_bound": len(model["orbitals"]) - rank,
        },
        "search": {
            "seed": RANDOM_SEED,
            "directions_tested": tested,
            "partial_transpose_odd_directions": pt_odd_directions,
            "best_uncertified_candidate": (
                None if best_evaluation is None else best_evaluation["best"]
            ),
            "balanced_leading_candidates": balanced_rows,
            "local_refinement": local_search_rows,
            "sign_specific_diagnostic": sign_specific_diagnostic,
        },
        "winner": winner,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    write_markdown(result)
    print("gate:", result["gate"], flush=True)
    if winner is not None:
        print(
            "winning threshold ratio:",
            winner["ratio_epsilon_NPT_over_certified_epsilon_PSD"],
            flush=True,
        )
        print(
            "PT minimum / certified global bound:",
            winner["minimum_partial_transpose_eigenvalue"],
            winner["minimum_certified_global_D3_eigenvalue"],
            flush=True,
        )
    print("wrote", JSON_PATH.name, "and", MD_PATH.name, flush=True)


if __name__ == "__main__":
    main()
