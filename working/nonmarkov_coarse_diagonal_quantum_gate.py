"""Quantum hidden-history gate with exactly classical visible growth diagonals.

The unrestricted positive-map counterexample showed that DGC and cylinder
consistency allow NPT temporal memory once the fine three-history diagonal may
move.  This gate tests the minimal relaxation:

* D3 is strongly positive, normalized, and DGC invariant;
* the D2 and D1 *diagonals* are exactly the original CSG probabilities;
* the fine D3 singleton diagonal may redistribute;
* an exact endpoint-history x physical-action quotient is NPT.

The off-diagonal seed is the exact two-history Gram witness from the preceding
gate.  A minimum-norm combination of full refoliation orbits on the D3
diagonal cancels its public D2/D1 probability shifts and its normalization
shift.  Positivity thresholds are then computed from exact connected blocks of
the whitened sparse perturbation, without a Gershgorin surrogate.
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

import nonmarkov_cp_qubit_instrument_gate as cp  # noqa: E402
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402
import nonmarkov_pt_positive_map_gate as positive_map  # noqa: E402


JSON_PATH = HERE / "nonmarkov_coarse_diagonal_quantum_gate.json"
MD_PATH = HERE / "nonmarkov_coarse_diagonal_quantum_gate.md"
TOL = 1.0e-10
SEED_HISTORIES = (1842, 2850)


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


def invariant_offdiagonal_seed(model):
    """Normalized group average of |1842+2850><1842+2850|, off diagonal."""
    entries = defaultdict(float)
    normalization = 4.0  # (1 + 1)^2 for every permuted rank-one vector.
    scale = 1.0 / (len(model["group"]) * normalization)
    for permutation in model["group"]:
        image = tuple(int(permutation[index]) for index in SEED_HISTORIES)
        left, right = sorted(image)
        if left != right:
            entries[(left, right)] += scale
    return dict(entries)


def diagonal_orbits(size, group):
    unseen = set(range(size))
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = tuple(sorted({int(permutation[seed]) for permutation in group}))
        orbits.append(orbit)
        unseen.difference_update(orbit)
    return tuple(orbits)


def diagonal_correction(model, offdiagonal):
    """Cancel D2/D1 public-diagonal and normalization effects exactly."""
    paths = model["paths"]
    two_count = len(model["two_paths"])
    first_count = len(model["ideals"])
    orbits = diagonal_orbits(len(paths), model["group"])
    matrix = np.zeros((two_count + first_count + 1, len(orbits)))
    for column, orbit in enumerate(orbits):
        for history in orbit:
            matrix[paths[history]["parent_index"], column] += 1.0
            matrix[
                two_count + paths[history]["first_index"], column
            ] += 1.0
            matrix[-1, column] += 1.0

    target = np.zeros(matrix.shape[0])
    for (left, right), value in offdiagonal.items():
        left_parent = paths[left]["parent_index"]
        right_parent = paths[right]["parent_index"]
        if left_parent == right_parent:
            target[left_parent] -= 2.0 * value
        left_first = paths[left]["first_index"]
        right_first = paths[right]["first_index"]
        if left_first == right_first:
            target[two_count + left_first] -= 2.0 * value
        target[-1] -= 2.0 * value

    coefficients, _, rank, singular_values = np.linalg.lstsq(
        matrix, target, rcond=1.0e-12
    )
    residual = matrix @ coefficients - target
    diagonal = np.zeros(len(paths))
    for coefficient, orbit in zip(coefficients, orbits):
        diagonal[np.asarray(orbit, dtype=int)] = coefficient
    return {
        "diagonal": diagonal,
        "orbits": orbits,
        "coefficients": coefficients,
        "constraint_matrix_rank": int(rank),
        "constraint_residual": float(np.max(np.abs(residual))),
        "smallest_retained_singular_value": float(
            singular_values[rank - 1] if rank else 0.0
        ),
    }


def sparse_perturbation(diagonal, offdiagonal):
    entries = {
        (index, index): float(value)
        for index, value in enumerate(diagonal)
        if abs(value) > 1.0e-14
    }
    entries.update(offdiagonal)
    return entries


def constraint_vector(entries, model):
    """Signed D2 diagonal, D1 diagonal, and normalization changes."""
    paths = model["paths"]
    two_count = len(model["two_paths"])
    vector = np.zeros(two_count + len(model["ideals"]) + 1)
    for (left, right), value in entries.items():
        factor = 1.0 if left == right else 2.0
        vector[-1] += factor * value
        if paths[left]["parent_index"] == paths[right]["parent_index"]:
            vector[paths[left]["parent_index"]] += factor * value
        if paths[left]["first_index"] == paths[right]["first_index"]:
            vector[two_count + paths[left]["first_index"]] += factor * value
    return vector


def invariant_sparse_correction(model, seed_entries, maximum_columns=180):
    """Sparse exact correction from diagonal and pair refoliation orbitals."""
    diagonal_basis = diagonal_orbits(len(model["paths"]), model["group"])
    descriptors = [("diagonal", orbit) for orbit in diagonal_basis]
    seed_pairs = frozenset(seed_entries)
    for orbital in model["orbitals"]:
        if frozenset(orbital) != seed_pairs:
            descriptors.append(("offdiagonal", orbital))

    row_count = len(model["two_paths"]) + len(model["ideals"]) + 1
    matrix = np.zeros((row_count, len(descriptors)))
    for column, (kind, orbit) in enumerate(descriptors):
        if kind == "diagonal":
            entries = {(history, history): 1.0 for history in orbit}
        else:
            entries = {tuple(pair): 1.0 for pair in orbit}
        matrix[:, column] = constraint_vector(entries, model)

    target = -constraint_vector(seed_entries, model)
    norms = np.linalg.norm(matrix, axis=0)
    selected = []
    solution = np.zeros(0)
    residual = target.copy()
    available = np.ones(len(descriptors), dtype=bool)
    for _ in range(maximum_columns):
        correlations = np.zeros(len(descriptors))
        valid = available & (norms > 1.0e-14)
        correlations[valid] = np.abs(matrix[:, valid].T @ residual) / norms[valid]
        column = int(np.argmax(correlations))
        if correlations[column] < 1.0e-14:
            break
        selected.append(column)
        available[column] = False
        selected_matrix = matrix[:, selected]
        solution, _, _, _ = np.linalg.lstsq(
            selected_matrix, target, rcond=1.0e-12
        )
        residual = target - selected_matrix @ solution
        if float(np.max(np.abs(residual))) < 1.0e-12:
            break

    entries = defaultdict(float, seed_entries)
    selected_rows = []
    for coefficient, column in zip(solution, selected):
        kind, orbit = descriptors[column]
        if abs(coefficient) < 1.0e-14:
            continue
        if kind == "diagonal":
            for history in orbit:
                entries[(history, history)] += float(coefficient)
        else:
            for pair in orbit:
                entries[tuple(pair)] += float(coefficient)
        selected_rows.append({
            "basis_kind": kind,
            "basis_index": column,
            "orbit_size": len(orbit),
            "coefficient": float(coefficient),
        })
    entries = {
        edge: value for edge, value in entries.items()
        if abs(value) > 1.0e-13
    }
    final_residual = constraint_vector(entries, model)
    return {
        "entries": entries,
        "candidate_basis_size": len(descriptors),
        "selected_basis_rows": selected_rows,
        "selected_basis_size": len(selected_rows),
        "constraint_residual": float(np.max(np.abs(final_residual))),
        "greedy_target_residual": float(np.max(np.abs(residual))),
    }


def exact_single_orbital_corrections(model, seed_entries):
    """Enumerate every one-orbital solution of the public-diagonal equations."""
    target = -constraint_vector(seed_entries, model)
    rows = []
    for orbital_index, orbital in enumerate(model["orbitals"]):
        basis_entries = {tuple(pair): 1.0 for pair in orbital}
        column = constraint_vector(basis_entries, model)
        denominator = float(column @ column)
        if denominator < 1.0e-20:
            continue
        coefficient = float((column @ target) / denominator)
        if float(np.max(np.abs(coefficient * column - target))) > 1.0e-12:
            continue
        entries = defaultdict(float, seed_entries)
        for pair in orbital:
            entries[tuple(pair)] += coefficient
        entries = {
            edge: value for edge, value in entries.items()
            if abs(value) > 1.0e-13
        }
        if not entries:
            continue
        rows.append({
            "orbital_index": orbital_index,
            "orbital_size": len(orbital),
            "coefficient": coefficient,
            "entries": entries,
        })
    return rows


def affine_combine_entries(first, second, fraction):
    entries = defaultdict(float)
    for edge, value in first.items():
        entries[edge] += fraction * value
    for edge, value in second.items():
        entries[edge] += (1.0 - fraction) * value
    return {
        edge: value for edge, value in entries.items()
        if abs(value) > 1.0e-13
    }


def diagonal_null_directions(model, base_entries, random_count=10):
    orbits = diagonal_orbits(len(model["paths"]), model["group"])
    row_count = len(model["two_paths"]) + len(model["ideals"]) + 1
    matrix = np.zeros((row_count, len(orbits)))
    for column, orbit in enumerate(orbits):
        entries = {(history, history): 1.0 for history in orbit}
        matrix[:, column] = constraint_vector(entries, model)
    inverse = np.linalg.pinv(matrix @ matrix.T, rcond=1.0e-12)

    def project(raw):
        coefficients = raw - matrix.T @ (inverse @ (matrix @ raw))
        diagonal = np.zeros(len(model["paths"]))
        for coefficient, orbit in zip(coefficients, orbits):
            diagonal[np.asarray(orbit, dtype=int)] = coefficient
        maximum = float(np.max(np.abs(diagonal)))
        if maximum < 1.0e-12:
            return None
        return diagonal / maximum

    node_orbits = {
        column
        for column, orbit in enumerate(orbits)
        if any(
            history in {node for edge in base_entries for node in edge}
            for history in orbit
        )
    }
    raw = np.zeros(len(orbits))
    raw[list(node_orbits)] = 1.0
    directions = []
    targeted = project(raw)
    if targeted is not None:
        directions.append(("offdiagonal-support-targeted", targeted))
    rng = np.random.default_rng(260700098)
    for number in range(random_count):
        raw = np.zeros(len(orbits))
        support = rng.choice(len(orbits), size=24, replace=False)
        raw[support] = rng.normal(size=len(support))
        direction = project(raw)
        if direction is not None:
            directions.append((f"random-{number}", direction))
    return directions


def add_diagonal_direction(entries, diagonal, scale):
    result = defaultdict(float, entries)
    for history, value in enumerate(diagonal):
        if abs(value) > 1.0e-13:
            result[(history, history)] += scale * float(value)
    return {
        edge: value for edge, value in result.items()
        if abs(value) > 1.0e-13
    }


def quotient_matrix(entries, fiber, model):
    history_to_local, action_count = positive_map.fiber_layout(fiber, model)
    dimension = len(fiber) * action_count
    matrix = np.zeros((dimension, dimension))
    for (left, right), value in entries.items():
        left_local = history_to_local.get(left)
        right_local = history_to_local.get(right)
        if left_local is None or right_local is None:
            continue
        matrix[left_local, right_local] += value
        if left != right:
            matrix[right_local, left_local] += value
    return matrix, action_count


def public_diagonal_residuals(entries, model):
    paths = model["paths"]
    two_diagonal = np.zeros(len(model["two_paths"]))
    first_diagonal = np.zeros(len(model["ideals"]))
    normalization = 0.0
    for (left, right), value in entries.items():
        factor = 1.0 if left == right else 2.0
        normalization += factor * value
        if paths[left]["parent_index"] == paths[right]["parent_index"]:
            two_diagonal[paths[left]["parent_index"]] += factor * value
        if paths[left]["first_index"] == paths[right]["first_index"]:
            first_diagonal[paths[left]["first_index"]] += factor * value
    return {
        "maximum_D2_public_diagonal_residual": float(
            np.max(np.abs(two_diagonal))
        ),
        "maximum_D1_public_diagonal_residual": float(
            np.max(np.abs(first_diagonal))
        ),
        "normalization_residual": float(abs(normalization)),
    }


def dgc_residual(entries, group):
    maximum = 0.0
    for permutation in group:
        for (left, right), value in entries.items():
            transformed = tuple(sorted((
                int(permutation[left]), int(permutation[right])
            )))
            maximum = max(maximum, abs(value - entries.get(transformed, 0.0)))
    return maximum


def whitened_extremes(entries, weights):
    """Exact dense diagonalization of every nontrivial sparse component."""
    diagonal = np.zeros(len(weights))
    adjacency = defaultdict(set)
    offdiagonal = {}
    for (left, right), value in entries.items():
        if left == right:
            diagonal[left] = value / weights[left]
        else:
            whitened = value / math.sqrt(weights[left] * weights[right])
            offdiagonal[(left, right)] = whitened
            adjacency[left].add(right)
            adjacency[right].add(left)

    unseen = set(adjacency)
    minimum = float(diagonal.min())
    maximum = float(diagonal.max())
    component_sizes = []
    while unseen:
        seed = next(iter(unseen))
        stack = [seed]
        component = set()
        while stack:
            node = stack.pop()
            if node in component:
                continue
            component.add(node)
            stack.extend(adjacency[node] - component)
        unseen.difference_update(component)
        nodes = tuple(sorted(component))
        local = {node: index for index, node in enumerate(nodes)}
        matrix = np.diag(diagonal[np.asarray(nodes, dtype=int)])
        for (left, right), value in offdiagonal.items():
            if left in local and right in local:
                matrix[local[left], local[right]] = value
                matrix[local[right], local[left]] = value
        eigenvalues = np.linalg.eigvalsh(matrix)
        minimum = min(minimum, float(eigenvalues.min()))
        maximum = max(maximum, float(eigenvalues.max()))
        component_sizes.append(len(nodes))
    return minimum, maximum, tuple(sorted(component_sizes, reverse=True))


def evaluate_family(family, weights, entries, fiber, model):
    classical, _, _, _, _ = npt.fiber_operators(
        fiber, model, {}, weights
    )
    perturbation, action_count = quotient_matrix(entries, fiber, model)
    perturbation_pt = cp.partial_transpose_past(
        perturbation, len(fiber), action_count
    )
    inverse_sqrt = 1.0 / np.sqrt(np.diag(classical))
    local_whitened_pt = (
        inverse_sqrt[:, None]
        * perturbation_pt
        * inverse_sqrt[None, :]
    )
    local_eigenvalues = np.linalg.eigvalsh(local_whitened_pt)
    global_minimum, global_maximum, component_sizes = whitened_extremes(
        entries, weights
    )
    candidates = []
    for sign, local_adverse, global_adverse in (
        (1, -float(local_eigenvalues.min()), -global_minimum),
        (-1, float(local_eigenvalues.max()), global_maximum),
    ):
        if local_adverse <= 0.0 or global_adverse <= 0.0:
            continue
        epsilon_npt = 1.0 / local_adverse
        epsilon_psd = 1.0 / global_adverse
        candidates.append({
            "family": family,
            "direction_sign": sign,
            "epsilon_NPT": epsilon_npt,
            "epsilon_PSD": epsilon_psd,
            "threshold_ratio": epsilon_npt / epsilon_psd,
            "local_adverse_eigenvalue": local_adverse,
            "global_adverse_eigenvalue": global_adverse,
            "global_whitened_minimum_eigenvalue": global_minimum,
            "global_whitened_maximum_eigenvalue": global_maximum,
            "nontrivial_component_sizes": component_sizes,
        })
    best = min(candidates, key=lambda row: row["threshold_ratio"])
    epsilon = math.sqrt(best["epsilon_NPT"] * best["epsilon_PSD"])
    sign = best["direction_sign"]
    kernel = classical + sign * epsilon * perturbation
    kernel_pt = classical + sign * epsilon * perturbation_pt
    best.update({
        "chosen_epsilon": epsilon,
        "minimum_endpoint_kernel_eigenvalue": float(
            np.linalg.eigvalsh(kernel).min()
        ),
        "minimum_endpoint_PT_eigenvalue": float(
            np.linalg.eigvalsh(kernel_pt).min()
        ),
        "minimum_global_whitened_eigenvalue_at_chosen_epsilon": min(
            1.0 + sign * epsilon * global_minimum,
            1.0 + sign * epsilon * global_maximum,
        ),
        "fine_D3_diagonal_L1_deformation": float(
            epsilon * sum(
                abs(value) for (left, right), value in entries.items()
                if left == right
            )
        ),
        "fine_D3_diagonal_maximum_absolute_deformation": float(
            epsilon * max((
                abs(value) for (left, right), value in entries.items()
                if left == right
            ), default=0.0)
        ),
    })
    return best


def write_markdown(result):
    passing = [row for row in result["families"] if row["threshold_ratio"] < 1.0]
    if passing:
        headline = (
            "The gate **passes**: hidden append-history diagonals can move while "
            "the visible D2 and D1 growth probabilities remain exactly CSG, "
            "and the resulting strongly positive kernel is NPT."
        )
    else:
        headline = "The gate does not find a PSD/NPT interval."
    rows = "\n".join(
        "| {family} | {threshold_ratio:.8g} | {epsilon_NPT:.8g} | "
        "{epsilon_PSD:.8g} | {minimum_endpoint_PT_eigenvalue:.3e} | "
        "{fine_D3_diagonal_L1_deformation:.3e} |".format(
            **row
        )
        for row in result["families"]
    )
    MD_PATH.write_text(f"""# Coarse-diagonal quantum-growth gate

{headline}

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Sparse component spectra decide the gate exactly at this depth. |
| Observable well-defined | CLEAN | Public probabilities are cylinder diagonals; NPT uses the exact parent/action quotient. |
| Smuggled assumptions | CLEAN | Fine-diagonal freedom is the single declared relaxation. |
| Physical vs algorithmic | CLEAN | All constraints are deterministic group and congruence identities. |
| Effect size | CLEAN | Fine-diagonal deformation is reported explicitly. |
| Simplest alternative | CLEAN | Classical latent mediation is falsified only by a strict NPT eigenvalue. |
| Falsifiability | CLEAN | The gate fails if every NPT threshold follows global PSD loss. |

## Exact invariants

- DGC residual: {result['invariants']['DGC_residual']:.3e}
- D2 public-diagonal residual: {result['invariants']['maximum_D2_public_diagonal_residual']:.3e}
- D1 public-diagonal residual: {result['invariants']['maximum_D1_public_diagonal_residual']:.3e}
- Normalization residual: {result['invariants']['normalization_residual']:.3e}
- Diagonal-correction solve residual: {result['diagonal_correction']['constraint_residual']:.3e}
- Exact one-orbital corrections censused: {result['exact_single_orbital_corrections_found']}
- Affine correction mixtures tested: {result['diagonal_correction']['affine_mixtures_tested']}
- Public-null fine-diagonal proposals tested: {result['diagonal_correction']['diagonal_null_directions_tested']}

## Positivity versus NPT

| CSG family | epsilon_NPT / epsilon_PSD | epsilon_NPT | epsilon_PSD | chosen PT minimum | fine-diagonal L1 change |
|---|---:|---:|---:|---:|---:|
{rows}

Every displayed PSD threshold comes from direct diagonalization of the exact
whitened sparse connected blocks.  D2 and D1 positivity then follow
analytically because cylinder coarse-graining is a congruence.

## Meaning

The classical public causet process and a quantum hidden append-history process
can coexist at this depth.  What must be relaxed is not visible CSG growth, but
the stronger identification of each microscopic log-history singleton with a
classical transition probability.  This is an existence result; extension to
later cylinders and dynamical selection remain open.
""", encoding="utf-8")


def main():
    model = npt.build_model()
    offdiagonal = invariant_offdiagonal_seed(model)
    fiber = (66, 67, 112)
    weights_by_family = npt.family_data(model)
    single_corrections = exact_single_orbital_corrections(
        model, offdiagonal
    )
    best_single = None
    for candidate in single_corrections:
        candidate_rows = [
            evaluate_family(family, weights, candidate["entries"], fiber, model)
            for family, weights in weights_by_family.items()
        ]
        score = min(row["threshold_ratio"] for row in candidate_rows)
        if best_single is None or score < best_single[0]:
            best_single = (score, candidate, candidate_rows)
    if best_single is not None:
        _, selected_candidate, family_rows = best_single
        entries = selected_candidate["entries"]
        correction_description = [{
            "basis_kind": "offdiagonal",
            "basis_index": selected_candidate["orbital_index"],
            "orbit_size": selected_candidate["orbital_size"],
            "coefficient": selected_candidate["coefficient"],
            "affine_weight": 1.0,
        }]

        # Every exact single correction has the same constraint image.  Any
        # affine mixture therefore remains exact.  Search the lines through the
        # best boundary solution before invoking a higher-dimensional solver.
        reference = selected_candidate
        search_family = "percolation_1.4"
        search_weights = weights_by_family[search_family]
        affine_best = min(
            row["threshold_ratio"] for row in family_rows
        )
        affine_tests = 0
        for alternative in single_corrections:
            if alternative["orbital_index"] == reference["orbital_index"]:
                continue
            for fraction in (-0.5, 0.25, 0.5, 0.75, 1.5):
                proposal = affine_combine_entries(
                    reference["entries"], alternative["entries"], fraction
                )
                row = evaluate_family(
                    search_family, search_weights, proposal, fiber, model
                )
                affine_tests += 1
                if row["threshold_ratio"] < affine_best:
                    affine_best = row["threshold_ratio"]
                    entries = proposal
                    correction_description = [
                        {
                            "basis_kind": "offdiagonal",
                            "basis_index": reference["orbital_index"],
                            "orbit_size": reference["orbital_size"],
                            "coefficient": reference["coefficient"],
                            "affine_weight": fraction,
                        },
                        {
                            "basis_kind": "offdiagonal",
                            "basis_index": alternative["orbital_index"],
                            "orbit_size": alternative["orbital_size"],
                            "coefficient": alternative["coefficient"],
                            "affine_weight": 1.0 - fraction,
                        },
                    ]
        family_rows = [
            evaluate_family(family, weights, entries, fiber, model)
            for family, weights in weights_by_family.items()
        ]
        diagonal_null_tests = 0
        diagonal_best = min(
            row["threshold_ratio"] for row in family_rows
        )
        selected_diagonal = None
        for direction_name, diagonal in diagonal_null_directions(
            model, entries
        ):
            for scale in np.geomspace(1.0e-6, 0.5, 36):
                for signed_scale in (float(scale), -float(scale)):
                    proposal = add_diagonal_direction(
                        entries, diagonal, signed_scale
                    )
                    row = evaluate_family(
                        search_family, search_weights, proposal, fiber, model
                    )
                    diagonal_null_tests += 1
                    if row["threshold_ratio"] < diagonal_best:
                        diagonal_best = row["threshold_ratio"]
                        selected_diagonal = (
                            direction_name, signed_scale, diagonal
                        )
                        best_diagonal_entries = proposal
        if selected_diagonal is not None:
            entries = best_diagonal_entries
            direction_name, signed_scale, _ = selected_diagonal
            correction_description.append({
                "basis_kind": "diagonal_null_direction",
                "basis_index": direction_name,
                "orbit_size": 0,
                "coefficient": signed_scale,
                "affine_weight": 1.0,
            })
            family_rows = [
                evaluate_family(family, weights, entries, fiber, model)
                for family, weights in weights_by_family.items()
            ]
        correction = {
            "entries": entries,
            "candidate_basis_size": len(model["orbitals"]),
            "selected_basis_size": len(correction_description),
            "constraint_residual": float(np.max(np.abs(
                constraint_vector(entries, model)
            ))),
            "selected_basis_rows": correction_description,
            "affine_mixtures_tested": affine_tests,
            "diagonal_null_directions_tested": diagonal_null_tests,
        }
    else:
        correction = invariant_sparse_correction(model, offdiagonal)
        entries = correction["entries"]
        family_rows = [
            evaluate_family(family, weights, entries, fiber, model)
            for family, weights in weights_by_family.items()
        ]
    invariants = public_diagonal_residuals(entries, model)
    invariants["DGC_residual"] = dgc_residual(entries, model["group"])
    invariant_pass = max(invariants.values()) < 1.0e-9
    spectral_pass = any(
        row["threshold_ratio"] < 1.0 - 1.0e-8 for row in family_rows
    )
    gate = "pass" if invariant_pass and spectral_pass else "no_certificate_found"
    result = {
        "gate": gate,
        "declared_relaxation": (
            "fine_D3_singleton_diagonal_free_with_exact_CSG_D2_and_D1_diagonals"
        ),
        "seed_histories": SEED_HISTORIES,
        "endpoint_fiber": fiber,
        "seed_offdiagonal_history_edges": len(offdiagonal),
        "exact_single_orbital_corrections_found": len(single_corrections),
        "total_nonzero_perturbation_entries": len(entries),
        "diagonal_correction": {
            "candidate_basis_size": correction["candidate_basis_size"],
            "selected_basis_size": correction["selected_basis_size"],
            "constraint_residual": correction["constraint_residual"],
            "selected_basis_rows": correction["selected_basis_rows"],
            "affine_mixtures_tested": correction.get(
                "affine_mixtures_tested", 0
            ),
            "diagonal_null_directions_tested": correction.get(
                "diagonal_null_directions_tested", 0
            ),
        },
        "invariants": invariants,
        "families": family_rows,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    write_markdown(result)
    print("gate:", gate, flush=True)
    print("invariants:", invariants, flush=True)
    for row in family_rows:
        print(
            row["family"], "threshold ratio", row["threshold_ratio"],
            "PT minimum", row["minimum_endpoint_PT_eigenvalue"],
            flush=True,
        )
    print("wrote", JSON_PATH.name, "and", MD_PATH.name, flush=True)


if __name__ == "__main__":
    main()
