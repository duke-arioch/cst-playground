"""Four-cylinder durability gate for hidden quantum append-history memory.

This begins with the validated D3 perturbation whose D2/D1 public causet
probabilities are exactly CSG and whose endpoint/action quotient is NPT.  It
constructs the complete four-birth history census and adjacent-refoliation
group, then asks whether an invariant sparse H4 can recover H3 exactly under
last-cylinder coarse-graining.  Dense 132,283-dimensional kernels are never
formed.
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

import nonmarkov_coarse_diagonal_quantum_gate as coarse_quantum  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402


JSON_PATH = HERE / "nonmarkov_four_cylinder_durability_gate.json"
MD_PATH = HERE / "nonmarkov_four_cylinder_durability_gate.md"
CACHE_PATH = HERE / "nonmarkov_four_cylinder_public_null_lift.npz"
TOL = 1.0e-10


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


def reconstruct_three_perturbation(model):
    seed = coarse_quantum.invariant_offdiagonal_seed(model)
    base = defaultdict(float, seed)
    for edge in model["orbitals"][2028]:
        base[tuple(edge)] -= 1.0 / 24.0
    base = {edge: value for edge, value in base.items() if abs(value) > 1.0e-13}
    direction_name, diagonal = coarse_quantum.diagonal_null_directions(
        model, base
    )[0]
    saved = json.loads(
        coarse_quantum.JSON_PATH.read_text(encoding="utf-8")
    )
    selected = saved["diagonal_correction"]["selected_basis_rows"]
    diagonal_row = next(
        row for row in selected
        if row["basis_kind"] == "diagonal_null_direction"
    )
    if diagonal_row["basis_index"] != direction_name:
        raise RuntimeError("saved D3 diagonal-null direction mismatch")
    entries = coarse_quantum.add_diagonal_direction(
        base, diagonal, diagonal_row["coefficient"]
    )
    return entries


def build_four_path_space(three_paths):
    all_birth = npt.three.all_birth
    peer = npt.peer
    paths = []
    index = {}
    children = [[] for _ in three_paths]
    for parent_index, parent in enumerate(three_paths):
        ideals = all_birth.order_ideals(
            parent["final"], tuple(range(8))
        )
        for fourth in ideals:
            path_index = len(paths)
            record = (
                parent["first"], parent["second"], parent["third"],
                fourth, parent_index, parent["first_index"],
            )
            paths.append(record)
            index[record[:4]] = path_index
            children[parent_index].append(path_index)
    return paths, index, tuple(tuple(row) for row in children)


def swap_first_second(paths, index):
    permutation = np.arange(len(paths), dtype=np.int32)
    for path_index, (first, second, third, fourth, _, _) in enumerate(paths):
        if 5 in second:
            continue
        mapped_third = frozenset(
            6 if event == 5 else 5 if event == 6 else event
            for event in third
        )
        mapped_fourth = frozenset(
            6 if event == 5 else 5 if event == 6 else event
            for event in fourth
        )
        permutation[path_index] = index[(
            frozenset(second), frozenset(first),
            mapped_third, mapped_fourth,
        )]
    return permutation


def swap_second_third(paths, index):
    permutation = np.arange(len(paths), dtype=np.int32)
    for path_index, (first, second, third, fourth, _, _) in enumerate(paths):
        if 6 in third:
            continue
        mapped_fourth = frozenset(
            7 if event == 6 else 6 if event == 7 else event
            for event in fourth
        )
        permutation[path_index] = index[(
            first, frozenset(third), frozenset(second), mapped_fourth,
        )]
    return permutation


def swap_third_fourth(paths, index):
    permutation = np.arange(len(paths), dtype=np.int32)
    for path_index, (first, second, third, fourth, _, _) in enumerate(paths):
        if 7 in fourth:
            continue
        permutation[path_index] = index[(
            first, second, frozenset(fourth), frozenset(third),
        )]
    return permutation


def permutation_from_parent_mapping(paths, index, mapping):
    permutation = np.zeros(len(paths), dtype=np.int32)
    for path_index, (first, second, third, fourth, _, _) in enumerate(paths):
        mapped_first = frozenset(mapping[event] for event in first)
        mapped_second = frozenset(
            event if event == 5 else mapping[event] for event in second
        )
        mapped_third = frozenset(
            event if event in (5, 6) else mapping[event] for event in third
        )
        mapped_fourth = frozenset(
            event if event in (5, 6, 7) else mapping[event]
            for event in fourth
        )
        permutation[path_index] = index[(
            mapped_first, mapped_second, mapped_third, mapped_fourth,
        )]
    return permutation


def distinguished_lift(three_entries, children):
    representatives = np.asarray([row[0] for row in children], dtype=np.int32)
    return {
        tuple(sorted((int(representatives[left]), int(representatives[right])))): value
        for (left, right), value in three_entries.items()
    }


def pair_orbit(seed, generators):
    orbit = {seed}
    frontier = [seed]
    while frontier:
        left, right = frontier.pop()
        for generator in generators:
            image = tuple(sorted((
                int(generator[left]), int(generator[right])
            )))
            if image not in orbit:
                orbit.add(image)
                frontier.append(image)
    return tuple(sorted(orbit))


def generator_orbit_average(entries, generators):
    """Orthogonal projection onto invariants without closing the huge group."""
    averaged = {}
    seen = set()
    orbit_sizes = []
    for seed in entries:
        if seed in seen:
            continue
        orbit = pair_orbit(seed, generators)
        seen.update(orbit)
        mean = sum(entries.get(edge, 0.0) for edge in orbit) / len(orbit)
        if abs(mean) > 1.0e-13:
            for edge in orbit:
                averaged[edge] = mean
        orbit_sizes.append(len(orbit))
    return averaged, tuple(orbit_sizes)


def generator_residual(entries, generators):
    maximum = 0.0
    for generator in generators:
        for (left, right), value in entries.items():
            image = tuple(sorted((
                int(generator[left]), int(generator[right])
            )))
            maximum = max(maximum, abs(value - entries.get(image, 0.0)))
    return maximum


def coarse_three(entries, paths):
    coarse = defaultdict(float)
    for (left, right), value in entries.items():
        left_parent = paths[left][4]
        right_parent = paths[right][4]
        edge = tuple(sorted((left_parent, right_parent)))
        if left_parent == right_parent and left != right:
            coarse[edge] += 2.0 * value
        else:
            coarse[edge] += value
    return {
        edge: value for edge, value in coarse.items()
        if abs(value) > 1.0e-13
    }


def dictionary_residual(first, second):
    keys = set(first) | set(second)
    return max((abs(first.get(key, 0.0) - second.get(key, 0.0)) for key in keys), default=0.0)


def selected_children(row, count=2):
    if len(row) <= count:
        return tuple(row)
    indices = np.linspace(0, len(row) - 1, count, dtype=int)
    return tuple(row[int(index)] for index in indices)


def build_invariant_lift_sector(
    three_entries, children, paths, generators, node_orbit_index
):
    orbitals = {}
    for left_parent, right_parent in three_entries:
        left_children = selected_children(children[left_parent])
        right_children = selected_children(children[right_parent])
        if left_parent == right_parent:
            pairs = (
                (left_children[first], left_children[second])
                for first in range(len(left_children))
                for second in range(first, len(left_children))
            )
        else:
            pairs = (
                (left, right)
                for left in left_children for right in right_children
            )
        for left, right in pairs:
            seed = tuple(sorted((left, right)))
            orbit = pair_orbit(seed, generators)
            orbitals.setdefault(orbit, orbit)
    orbitals = tuple(orbitals)
    images = []
    endpoint_images = []
    row_keys = {("cylinder", key) for key in three_entries}
    for orbital in orbitals:
        image = coarse_three({edge: 1.0 for edge in orbital}, paths)
        images.append(image)
        row_keys.update(("cylinder", key) for key in image)
        endpoint_image = defaultdict(float)
        for left, right in orbital:
            left_orbit = int(node_orbit_index[left])
            right_orbit = int(node_orbit_index[right])
            if left_orbit == right_orbit:
                endpoint_image[left_orbit] += 1.0 if left == right else 2.0
        endpoint_images.append(dict(endpoint_image))
        row_keys.update(("endpoint", key) for key in endpoint_image)
    row_keys = tuple(sorted(row_keys))
    row_index = {key: index for index, key in enumerate(row_keys)}
    row_indices = []
    column_indices = []
    values = []
    for column, image in enumerate(images):
        for key, value in image.items():
            row_indices.append(row_index[("cylinder", key)])
            column_indices.append(column)
            values.append(value)
        for key, value in endpoint_images[column].items():
            row_indices.append(row_index[("endpoint", key)])
            column_indices.append(column)
            values.append(value)
    target = np.asarray([
        three_entries.get(key, 0.0) if kind == "cylinder" else 0.0
        for kind, key in row_keys
    ])
    return (
        orbitals,
        np.asarray(row_indices, dtype=np.int32),
        np.asarray(column_indices, dtype=np.int32),
        np.asarray(values),
        target,
    )


def cgls(
    row_indices, column_indices, values, target, column_count,
    maximum_iterations=2000,
):
    def forward(vector):
        return np.bincount(
            row_indices,
            weights=values * vector[column_indices],
            minlength=len(target),
        )

    def transpose(vector):
        return np.bincount(
            column_indices,
            weights=values * vector[row_indices],
            minlength=column_count,
        )

    solution = np.zeros(column_count)
    residual = target.copy()
    gradient = transpose(residual)
    direction = gradient.copy()
    norm_squared = float(gradient @ gradient)
    target_norm = float(np.linalg.norm(target))
    iterations = 0
    best_solution = solution.copy()
    best_residual = residual.copy()
    best_norm = float(np.linalg.norm(residual))
    for iteration in range(maximum_iterations):
        image = forward(direction)
        denominator = float(image @ image)
        if denominator < 1.0e-30:
            break
        step = norm_squared / denominator
        solution += step * direction
        residual -= step * image
        residual_norm = float(np.linalg.norm(residual))
        if np.isfinite(residual_norm) and residual_norm < best_norm:
            best_norm = residual_norm
            best_solution = solution.copy()
            best_residual = residual.copy()
        elif not np.isfinite(residual_norm) or residual_norm > 1.0e4 * best_norm:
            break
        new_gradient = transpose(residual)
        new_norm_squared = float(new_gradient @ new_gradient)
        iterations = iteration + 1
        if residual_norm / target_norm < 1.0e-12:
            break
        if norm_squared < 1.0e-30:
            break
        direction = new_gradient + (new_norm_squared / norm_squared) * direction
        gradient = new_gradient
        norm_squared = new_norm_squared
    return best_solution, best_residual, iterations


def orbital_entries(coefficients, orbitals):
    entries = defaultdict(float)
    for coefficient, orbital in zip(coefficients, orbitals):
        if abs(coefficient) < 1.0e-14:
            continue
        for edge in orbital:
            entries[edge] += float(coefficient)
    return {
        edge: value for edge, value in entries.items()
        if abs(value) > 1.0e-13
    }


def solve_from_columns(columns, paths, node_orbit_index, three_entries):
    coarse_images = []
    endpoint_images = []
    row_keys = {("cylinder", key) for key in three_entries}
    for entries in columns:
        image = coarse_three(entries, paths)
        coarse_images.append(image)
        row_keys.update(("cylinder", key) for key in image)
        endpoint = defaultdict(float)
        for (left, right), value in entries.items():
            left_orbit = int(node_orbit_index[left])
            right_orbit = int(node_orbit_index[right])
            if left_orbit == right_orbit:
                endpoint[left_orbit] += value if left == right else 2.0 * value
        endpoint_images.append(dict(endpoint))
        row_keys.update(("endpoint", key) for key in endpoint)
    row_keys = tuple(sorted(row_keys))
    row_index = {key: index for index, key in enumerate(row_keys)}
    rows = []
    columns_index = []
    values = []
    for column, (coarse_image, endpoint_image) in enumerate(zip(
        coarse_images, endpoint_images
    )):
        for key, value in coarse_image.items():
            rows.append(row_index[("cylinder", key)])
            columns_index.append(column)
            values.append(value)
        for key, value in endpoint_image.items():
            rows.append(row_index[("endpoint", key)])
            columns_index.append(column)
            values.append(value)
    target = np.asarray([
        three_entries.get(key, 0.0) if kind == "cylinder" else 0.0
        for kind, key in row_keys
    ])
    coefficients, residual, iterations = cgls(
        np.asarray(rows, dtype=np.int32),
        np.asarray(columns_index, dtype=np.int32),
        np.asarray(values),
        target,
        len(columns),
    )
    entries = defaultdict(float)
    for coefficient, column_entries in zip(coefficients, columns):
        if abs(coefficient) < 1.0e-14:
            continue
        for edge, value in column_entries.items():
            entries[edge] += float(coefficient) * value
    entries = {
        edge: value for edge, value in entries.items()
        if abs(value) > 1.0e-13
    }
    return entries, residual, iterations, len(values)


def induced_d3_orbital_lift(
    model, children, generators, paths, node_orbit_index, three_entries
):
    basis = []
    seen = set()

    def add(edges):
        key = tuple(sorted(edges))
        if key not in seen:
            seen.add(key)
            basis.append({edge: 1.0 for edge in key})

    for orbit in coarse_quantum.diagonal_orbits(
        len(model["paths"]), model["group"]
    ):
        add(tuple((history, history) for history in orbit))
    for orbital in model["orbitals"]:
        add(tuple(orbital))
    add(tuple(coarse_quantum.invariant_offdiagonal_seed(model)))

    columns = []
    for entries in basis:
        raw = distinguished_lift(entries, children)
        averaged, _ = generator_orbit_average(raw, generators)
        columns.append(averaged)
    solved, residual, iterations, nonzeros = solve_from_columns(
        columns, paths, node_orbit_index, three_entries
    )
    return {
        "entries": solved,
        "basis_size": len(basis),
        "operator_nonzeros": nonzeros,
        "iterations": iterations,
        "residual": residual,
    }


def public_null_lift_sector(
    three_entries, children, paths, generators, node_orbit_index,
    optimization_weights=None, child_count=10,
):
    orbitals = {}
    for left_parent, right_parent in three_entries:
        left_children = selected_children(children[left_parent], child_count)
        right_children = selected_children(children[right_parent], child_count)
        if left_parent == right_parent:
            pairs = (
                (left_children[first], left_children[second])
                for first in range(len(left_children))
                for second in range(first + 1, len(left_children))
            )
        else:
            pairs = (
                (left, right)
                for left in left_children for right in right_children
            )
        for left, right in pairs:
            if int(node_orbit_index[left]) == int(node_orbit_index[right]):
                continue
            seed = tuple(sorted((left, right)))
            orbit = pair_orbit(seed, generators)
            orbitals.setdefault(orbit, orbit)
    orbitals = tuple(orbitals)
    column_scales = np.ones(len(orbitals))
    if optimization_weights is not None:
        costs = np.asarray([
            math.sqrt(sum(
                2.0 / (optimization_weights[left] * optimization_weights[right])
                for left, right in orbital
            ))
            for orbital in orbitals
        ])
        median = float(np.median(costs))
        column_scales = median / costs
    images = []
    row_keys = set(three_entries)
    for orbital in orbitals:
        image = coarse_three({edge: 1.0 for edge in orbital}, paths)
        images.append(image)
        row_keys.update(image)
    row_keys = tuple(sorted(row_keys))
    row_index = {key: index for index, key in enumerate(row_keys)}
    rows = []
    columns = []
    values = []
    for column, image in enumerate(images):
        for key, value in image.items():
            rows.append(row_index[key])
            columns.append(column)
            values.append(value * column_scales[column])
    target = np.asarray([three_entries.get(key, 0.0) for key in row_keys])
    coefficients, residual, iterations = cgls(
        np.asarray(rows, dtype=np.int32),
        np.asarray(columns, dtype=np.int32),
        np.asarray(values),
        target,
        len(orbitals),
        maximum_iterations=4000,
    )
    entries = orbital_entries(coefficients * column_scales, orbitals)
    return {
        "entries": entries,
        "orbitals": len(orbitals),
        "operator_nonzeros": len(values),
        "iterations": iterations,
        "residual": residual,
        "weighted_minimum_norm_solve": optimization_weights is not None,
    }


def node_orbit_partition(size, generators):
    orbit_index = np.full(size, -1, dtype=np.int32)
    orbit_sizes = []
    for seed in range(size):
        if orbit_index[seed] >= 0:
            continue
        orbit = {seed}
        frontier = [seed]
        while frontier:
            node = frontier.pop()
            for generator in generators:
                image = int(generator[node])
                if image not in orbit:
                    orbit.add(image)
                    frontier.append(image)
        index = len(orbit_sizes)
        orbit_index[np.asarray(tuple(orbit), dtype=int)] = index
        orbit_sizes.append(len(orbit))
    return orbit_index, tuple(orbit_sizes)


def public_endpoint_effect(entries, orbit_index, orbit_count):
    effect = np.zeros(orbit_count)
    for (left, right), value in entries.items():
        left_orbit = int(orbit_index[left])
        right_orbit = int(orbit_index[right])
        if left_orbit == right_orbit:
            effect[left_orbit] += value if left == right else 2.0 * value
    return effect


def four_weights(paths, model, family):
    _, two_weights = npt.two.path_probabilities(
        model["relation"], model["ideals"], model["two_paths"], family
    )
    three_weights, _ = npt.three.three_probabilities(
        model["paths"], model["two_paths"], two_weights, family
    )
    weights = np.zeros(len(paths))
    for index, (_, _, _, fourth, parent, _) in enumerate(paths):
        conditional = npt.three.cylinder.csg_probability(
            model["paths"][parent]["final"], 8, fourth, family
        )
        weights[index] = three_weights[parent] * conditional
    return weights


def whitened_row_bound(entries, weights):
    rows = np.zeros(len(weights))
    for (left, right), value in entries.items():
        if left == right:
            rows[left] += abs(value) / weights[left]
        else:
            whitened = abs(value) / math.sqrt(weights[left] * weights[right])
            rows[left] += whitened
            rows[right] += whitened
    return float(rows.max())


def balanced_absolute_bound(entries, weights, iterations=120):
    offdiagonal = [
        (left, right, value)
        for (left, right), value in entries.items() if left != right
    ]
    left = np.asarray([row[0] for row in offdiagonal], dtype=np.int32)
    right = np.asarray([row[1] for row in offdiagonal], dtype=np.int32)
    values = np.asarray([
        abs(row[2]) / math.sqrt(weights[row[0]] * weights[row[1]])
        for row in offdiagonal
    ])
    active = np.unique(np.concatenate((left, right)))
    active_index = np.full(len(weights), -1, dtype=np.int32)
    active_index[active] = np.arange(len(active), dtype=np.int32)
    local_left = active_index[left]
    local_right = active_index[right]

    parent = np.arange(len(active), dtype=np.int32)

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = int(parent[node])
        return node

    for first, second in zip(local_left, local_right):
        first_root = find(int(first))
        second_root = find(int(second))
        if first_root != second_root:
            parent[second_root] = first_root
    roots = np.asarray([find(index) for index in range(len(active))])
    _, component = np.unique(roots, return_inverse=True)

    vector = np.ones(len(active))
    upper = math.inf
    for _ in range(iterations):
        image = vector.copy()
        image += np.bincount(
            local_left, weights=values * vector[local_right],
            minlength=len(active),
        )
        image += np.bincount(
            local_right, weights=values * vector[local_left],
            minlength=len(active),
        )
        upper = float(np.max(image / vector) - 1.0)
        maxima = np.zeros(int(component.max()) + 1)
        np.maximum.at(maxima, component, image)
        vector = image / maxima[component]
    return upper * (1.0 + 1.0e-12) + 1.0e-12


def main():
    model = npt.build_model()
    three_entries = reconstruct_three_perturbation(model)
    paths, index, children = build_four_path_space(model["paths"])
    print("built D4 census:", len(paths), flush=True)
    generators = []
    generators.append(swap_first_second(paths, index))
    print("built D4 swap generator 1/3", flush=True)
    generators.append(swap_second_third(paths, index))
    print("built D4 swap generator 2/3", flush=True)
    generators.append(swap_third_fourth(paths, index))
    print("built D4 swap generator 3/3", flush=True)
    automorphisms = npt.peer.seven.poset_automorphisms(
        model["relation"], tuple(range(5))
    )
    identity_mapping = tuple(range(5))
    for mapping in automorphisms:
        mapping_tuple = tuple(mapping[event] for event in range(5))
        if mapping_tuple == identity_mapping:
            continue
        generators.append(
            permutation_from_parent_mapping(paths, index, mapping)
        )
    generators = tuple(generators)
    print("built D4 generator action:", len(generators), flush=True)
    raw_lift = distinguished_lift(three_entries, children)
    averaged_lift, orbit_sizes = generator_orbit_average(
        raw_lift, generators
    )
    recovered = coarse_three(averaged_lift, paths)
    residual = dictionary_residual(recovered, three_entries)
    dgc_residual = generator_residual(averaged_lift, generators)
    node_orbits, node_orbit_sizes = node_orbit_partition(
        len(paths), generators
    )
    orbitals, rows, columns, values, target = build_invariant_lift_sector(
        three_entries, children, paths, generators, node_orbits
    )
    print("built invariant lift sector:", len(orbitals), "orbitals", flush=True)
    coefficients, solve_residual, iterations = cgls(
        rows, columns, values, target, len(orbitals)
    )
    solved_lift = orbital_entries(coefficients, orbitals)
    solved_recovered = coarse_three(solved_lift, paths)
    solved_residual = dictionary_residual(solved_recovered, three_entries)
    solved_dgc_residual = generator_residual(solved_lift, generators)
    print("solved invariant lift residual:", solved_residual, flush=True)
    endpoint_effect = public_endpoint_effect(
        solved_lift, node_orbits, len(node_orbit_sizes)
    )
    endpoint_residual = float(np.max(np.abs(endpoint_effect)))
    print("D4 public endpoint residual:", endpoint_residual, flush=True)

    induced = induced_d3_orbital_lift(
        model, children, generators, paths, node_orbits, three_entries
    )
    induced_entries = induced["entries"]
    induced_recovered = coarse_three(induced_entries, paths)
    induced_cylinder_residual = dictionary_residual(
        induced_recovered, three_entries
    )
    induced_endpoint_effect = public_endpoint_effect(
        induced_entries, node_orbits, len(node_orbit_sizes)
    )
    induced_endpoint_residual = float(
        np.max(np.abs(induced_endpoint_effect))
    )
    induced_dgc_residual = generator_residual(induced_entries, generators)
    print(
        "induced D3-orbital lift residuals:",
        induced_cylinder_residual, induced_endpoint_residual,
        flush=True,
    )
    public_null = public_null_lift_sector(
        three_entries, children, paths, generators, node_orbits,
        optimization_weights=None,
    )
    public_null_entries = public_null["entries"]
    cache_edges = tuple(public_null_entries)
    np.savez_compressed(
        CACHE_PATH,
        left=np.asarray([edge[0] for edge in cache_edges], dtype=np.int32),
        right=np.asarray([edge[1] for edge in cache_edges], dtype=np.int32),
        value=np.asarray([public_null_entries[edge] for edge in cache_edges]),
    )
    public_null_cylinder_residual = dictionary_residual(
        coarse_three(public_null_entries, paths), three_entries
    )
    public_null_endpoint_residual = float(np.max(np.abs(
        public_endpoint_effect(
            public_null_entries, node_orbits, len(node_orbit_sizes)
        )
    )))
    public_null_dgc_residual = generator_residual(
        public_null_entries, generators
    )
    print(
        "public-null lift residuals:",
        public_null_cylinder_residual, public_null_endpoint_residual,
        flush=True,
    )

    saved_three = json.loads(
        coarse_quantum.JSON_PATH.read_text(encoding="utf-8")
    )
    three_rows = {row["family"]: row for row in saved_three["families"]}
    positivity_rows = []
    public_null_positivity_rows = []
    family_weight_cache = {}
    for family_name, couplings in npt.peer.coupling_families().items():
        weights = four_weights(paths, model, couplings)
        family_weight_cache[family_name] = weights
        bound = whitened_row_bound(solved_lift, weights)
        epsilon_psd = 1.0 / bound
        epsilon_npt = three_rows[family_name]["epsilon_NPT"]
        positivity_rows.append({
            "family": family_name,
            "D3_epsilon_NPT": epsilon_npt,
            "D4_certified_epsilon_PSD": epsilon_psd,
            "threshold_ratio": epsilon_npt / epsilon_psd,
            "D4_whitened_row_bound": bound,
        })
        public_bound = whitened_row_bound(public_null_entries, weights)
        public_epsilon_psd = 1.0 / public_bound
        public_null_positivity_rows.append({
            "family": family_name,
            "D3_epsilon_NPT": epsilon_npt,
            "D4_certified_epsilon_PSD": public_epsilon_psd,
            "threshold_ratio": epsilon_npt / public_epsilon_psd,
            "D4_whitened_row_bound": public_bound,
        })
    balanced_family = "percolation_0.7"
    balanced_bound = balanced_absolute_bound(
        public_null_entries, family_weight_cache[balanced_family]
    )
    balanced_epsilon_psd = 1.0 / balanced_bound
    balanced_epsilon_npt = three_rows[balanced_family]["epsilon_NPT"]
    balanced_certificate = {
        "family": balanced_family,
        "D3_epsilon_NPT": balanced_epsilon_npt,
        "D4_certified_epsilon_PSD": balanced_epsilon_psd,
        "threshold_ratio": balanced_epsilon_npt / balanced_epsilon_psd,
        "balanced_absolute_spectral_bound": balanced_bound,
        "iterations": 120,
    }
    print(
        "public-null D4 PSD/NPT row-bound ratios:",
        [row["threshold_ratio"] for row in public_null_positivity_rows],
        flush=True,
    )
    result = {
        "phase": "analytical_lift_precheck",
        "D3_histories": len(model["paths"]),
        "D4_histories": len(paths),
        "D4_children_minimum": min(map(len, children)),
        "D4_children_maximum": max(map(len, children)),
        "D4_refoliation_generator_count": len(generators),
        "D4_relative_endpoint_orbits": len(node_orbit_sizes),
        "D4_relative_endpoint_orbit_size_minimum": min(node_orbit_sizes),
        "D4_relative_endpoint_orbit_size_maximum": max(node_orbit_sizes),
        "D3_nonzero_perturbation_entries": len(three_entries),
        "raw_lift_entries": len(raw_lift),
        "averaged_lift_entries": len(averaged_lift),
        "invariant_pair_orbits_touched": len(orbit_sizes),
        "maximum_touched_pair_orbit_size": max(orbit_sizes),
        "D4_generator_invariance_residual": dgc_residual,
        "maximum_D3_cylinder_recovery_residual": residual,
        "automatic_group_average_is_exact_lift": residual < TOL,
        "targeted_invariant_lift": {
            "candidate_orbitals": len(orbitals),
            "sparse_operator_nonzeros": len(values),
            "CGLS_iterations": iterations,
            "relative_solve_residual": float(
                np.linalg.norm(solve_residual) / np.linalg.norm(target)
            ),
            "maximum_D3_cylinder_recovery_residual": solved_residual,
            "D4_generator_invariance_residual": solved_dgc_residual,
            "nonzero_D4_perturbation_entries": len(solved_lift),
            "exact_lift_found": solved_residual < TOL,
            "maximum_D4_public_endpoint_probability_residual": endpoint_residual,
            "public_endpoint_probability_invariant": endpoint_residual < TOL,
            "PSD_NPT_row_bound_screen": positivity_rows,
        },
        "induced_D3_orbital_lift": {
            "basis_size": induced["basis_size"],
            "sparse_operator_nonzeros": induced["operator_nonzeros"],
            "CGLS_iterations": induced["iterations"],
            "relative_solve_residual": float(
                np.linalg.norm(induced["residual"]) / np.linalg.norm(three_entries and target)
            ),
            "maximum_D3_cylinder_recovery_residual": induced_cylinder_residual,
            "maximum_D4_public_endpoint_probability_residual": induced_endpoint_residual,
            "D4_generator_invariance_residual": induced_dgc_residual,
            "nonzero_D4_perturbation_entries": len(induced_entries),
            "exact_joint_lift_found": max(
                induced_cylinder_residual,
                induced_endpoint_residual,
                induced_dgc_residual,
            ) < TOL,
        },
        "public_null_lift": {
            "candidate_orbitals": public_null["orbitals"],
            "sparse_operator_nonzeros": public_null["operator_nonzeros"],
            "CGLS_iterations": public_null["iterations"],
            "weighted_minimum_norm_solve": public_null[
                "weighted_minimum_norm_solve"
            ],
            "optimization_family": (
                "percolation_0.7"
                if public_null["weighted_minimum_norm_solve"] else None
            ),
            "relative_solve_residual": float(
                np.linalg.norm(public_null["residual"]) / np.linalg.norm(target)
            ),
            "maximum_D3_cylinder_recovery_residual": public_null_cylinder_residual,
            "maximum_D4_public_endpoint_probability_residual": public_null_endpoint_residual,
            "D4_generator_invariance_residual": public_null_dgc_residual,
            "nonzero_D4_perturbation_entries": len(public_null_entries),
            "exact_joint_lift_found": max(
                public_null_cylinder_residual,
                public_null_endpoint_residual,
                public_null_dgc_residual,
            ) < TOL,
            "PSD_NPT_row_bound_screen": public_null_positivity_rows,
            "balanced_absolute_bound_certificate": balanced_certificate,
            "sparse_lift_cache": CACHE_PATH.name,
        },
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    print("automatic averaged-lift residual:", residual, flush=True)
    print("wrote", JSON_PATH.name, flush=True)


if __name__ == "__main__":
    main()
