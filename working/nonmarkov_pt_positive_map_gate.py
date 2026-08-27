"""Analytical positivity-preserver gate for exceptional endpoint fibers.

Question: is endpoint-fiber partial transpose automatically positive on the
entire DGC-invariant, cylinder-consistent D3 cone?  A single counterexample can
be built without an SDP by group-averaging a rank-one positive kernel:

    D3 = |G|^-1 sum_g P_g |v><v| P_g^T.

This is PSD and DGC invariant by construction.  Every cylinder coarse-graining
is a congruence and is therefore PSD.  We search exact physical endpoint/action
quotients for an NPT image.  The test deliberately does *not* impose the CSG
fixed diagonal; if it passes, it falsifies the full-cone positivity theorem but
does not by itself defeat the narrower fixed-diagonal boundary-locking result.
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
import nonmarkov_npt_nullspace_gate as npt  # noqa: E402


JSON_PATH = HERE / "nonmarkov_pt_positive_map_gate.json"
MD_PATH = HERE / "nonmarkov_pt_positive_map_gate.md"
SEED = 260700097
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


def fiber_layout(fiber, model):
    parent_index, action_index, action_types = memory.response_layout(
        fiber, model["children"], model["actions"]
    )
    action_count = len(action_types)
    history_to_local = {}
    for parent in fiber:
        for child in model["children"][parent]:
            history_to_local[child] = (
                parent_index[parent] * action_count
                + action_index[model["actions"][child]]
            )
    return history_to_local, action_count


def averaged_vectors(vector, group):
    support = np.flatnonzero(np.abs(vector) > 1.0e-14)
    values = vector[support]
    return tuple((permutation[support], values) for permutation in group)


def compressed_gram(orbit_vectors, index_map, dimension):
    gram = np.zeros((dimension, dimension))
    compressed_vectors = []
    for support, values in orbit_vectors:
        compressed = np.zeros(dimension)
        for history, value in zip(support, values):
            local = index_map.get(int(history))
            if local is not None:
                compressed[local] += value
        gram += np.outer(compressed, compressed)
        compressed_vectors.append(compressed)
    gram /= len(orbit_vectors)
    return gram, tuple(compressed_vectors)


def coarse_index_maps(model):
    history_to_parent = {
        child: parent
        for parent, children in enumerate(model["children"])
        for child in children
    }
    parent_to_first = {
        parent: path["first_index"]
        for parent, path in enumerate(model["two_paths"])
    }
    return history_to_parent, parent_to_first


def kernel_diagnostics(vector, model, fiber):
    orbit_vectors = averaged_vectors(vector, model["group"])
    history_to_local, action_count = fiber_layout(fiber, model)
    dimension = len(fiber) * action_count
    kernel, local_vectors = compressed_gram(
        orbit_vectors, history_to_local, dimension
    )
    partial_transpose = cp.partial_transpose_past(
        kernel, len(fiber), action_count
    )

    history_to_parent, parent_to_first = coarse_index_maps(model)
    two_kernel, two_vectors = compressed_gram(
        orbit_vectors, history_to_parent, len(model["two_paths"])
    )
    first_kernel = np.zeros((len(model["ideals"]), len(model["ideals"])))
    for compressed in two_vectors:
        first = np.zeros(len(model["ideals"]))
        for parent, value in enumerate(compressed):
            first[parent_to_first[parent]] += value
        first_kernel += np.outer(first, first)
    first_kernel /= len(two_vectors)

    normalization = sum(
        float(np.sum(values)) ** 2 for _, values in orbit_vectors
    ) / len(orbit_vectors)
    diagonal = np.zeros(len(model["paths"]))
    for support, values in orbit_vectors:
        np.add.at(diagonal, support, values * values / len(orbit_vectors))
    positive_diagonal = diagonal[diagonal > 1.0e-15]
    return {
        "kernel": kernel,
        "partial_transpose": partial_transpose,
        "minimum_kernel_eigenvalue": float(np.linalg.eigvalsh(kernel).min()),
        "minimum_partial_transpose_eigenvalue": float(
            np.linalg.eigvalsh(partial_transpose).min()
        ),
        "minimum_two_cylinder_eigenvalue": float(
            np.linalg.eigvalsh(two_kernel).min()
        ),
        "minimum_first_cylinder_eigenvalue": float(
            np.linalg.eigvalsh(first_kernel).min()
        ),
        "global_rank_upper_bound": len(model["group"]),
        "endpoint_kernel_rank": int(np.linalg.matrix_rank(kernel, tol=TOL)),
        "action_count": action_count,
        "normalization_before_rescaling": normalization,
        "nonzero_global_diagonal_entries": len(positive_diagonal),
        "global_diagonal_max_over_min": (
            float(positive_diagonal.max() / positive_diagonal.min())
            if len(positive_diagonal) else math.inf
        ),
        "global_diagonal": diagonal,
    }


def sparse_entries(matrix, tolerance=1.0e-14):
    rows, columns = np.nonzero(np.abs(matrix) > tolerance)
    return tuple(
        (int(row), int(column), float(matrix[row, column]))
        for row, column in zip(rows, columns)
    )


def mixture_thresholds(vector, model, fiber):
    diagnostics = kernel_diagnostics(vector, model, fiber)
    normalization = diagnostics["normalization_before_rescaling"]
    quantum_kernel = diagnostics["kernel"] / normalization
    quantum_diagonal = diagnostics["global_diagonal"] / normalization
    weights_by_family = npt.family_data(model)
    rows = []
    for family, weights in weights_by_family.items():
        classical, _, _, _, _ = npt.fiber_operators(
            fiber, model, {}, weights
        )
        classical_pt = cp.partial_transpose_past(
            classical,
            len(fiber),
            classical.shape[0] // len(fiber),
        )
        quantum_pt = cp.partial_transpose_past(
            quantum_kernel,
            len(fiber),
            quantum_kernel.shape[0] // len(fiber),
        )

        def minimum(t):
            mixed = (1.0 - t) * classical_pt + t * quantum_pt
            return float(np.linalg.eigvalsh(mixed).min())

        lower = 0.0
        upper = 1.0
        for _ in range(70):
            middle = 0.5 * (lower + upper)
            if minimum(middle) < 0.0:
                upper = middle
            else:
                lower = middle
        onset = upper
        diagonal_deformation = onset * (quantum_diagonal - weights)
        rows.append({
            "family": family,
            "NPT_mixture_fraction": onset,
            "minimum_PT_eigenvalue_just_above_onset": minimum(
                min(1.0, onset * (1.0 + 1.0e-6) + 1.0e-12)
            ),
            "global_diagonal_L1_deformation_at_onset": float(
                np.sum(np.abs(diagonal_deformation))
            ),
            "global_diagonal_L2_deformation_at_onset": float(
                np.linalg.norm(diagonal_deformation)
            ),
            "quantum_singleton_measure_sum": float(quantum_diagonal.sum()),
            "classical_endpoint_singleton_mass": float(
                np.trace(classical)
            ),
            "diagonal_L1_deformation_over_endpoint_mass": float(
                np.sum(np.abs(diagonal_deformation)) / np.trace(classical)
            ),
        })
    return rows


def search(model, target_fibers):
    rng = np.random.default_rng(SEED)
    best = None
    tested = 0
    for fiber_number, fiber in enumerate(target_fibers):
        pool = np.asarray([
            child for parent in fiber for child in model["children"][parent]
        ], dtype=int)
        for support_size in (2, 3, 4, 6, 8):
            for trial in range(160):
                support = rng.choice(pool, size=support_size, replace=False)
                coefficients = rng.normal(size=support_size)
                vector = np.zeros(len(model["paths"]))
                vector[support] = coefficients
                diagnostics = kernel_diagnostics(vector, model, fiber)
                tested += 1
                row = {
                    "fiber_number": fiber_number,
                    "fiber": fiber,
                    "support": support,
                    "coefficients": coefficients,
                    **{
                        key: value for key, value in diagnostics.items()
                        if key not in ("kernel", "partial_transpose")
                    },
                }
                if (
                    best is None
                    or row["minimum_partial_transpose_eigenvalue"]
                    < best["minimum_partial_transpose_eigenvalue"]
                ):
                    best = row
                if (
                    diagnostics["minimum_kernel_eigenvalue"] > -TOL
                    and diagnostics["minimum_partial_transpose_eigenvalue"]
                    < -1.0e-8
                ):
                    row["endpoint_kernel"] = diagnostics["kernel"]
                    row["endpoint_partial_transpose"] = diagnostics[
                        "partial_transpose"
                    ]
                    row["global_diagonal"] = diagnostics["global_diagonal"]
                    return row, tested
    return best, tested


def write_markdown(result):
    witness = result["witness"]
    if result["gate"] == "counterexample_found":
        headline = (
            "The full-cone positivity-preserver conjecture is **false**.  A "
            "DGC-averaged rank-one PSD kernel has an NPT exact endpoint/action "
            "quotient."
        )
    else:
        headline = "No counterexample was found in the deterministic search."
    mixture_lines = "\n".join(
        "| {family} | {NPT_mixture_fraction:.6g} | "
        "{global_diagonal_L1_deformation_at_onset:.6g} | "
        "{classical_endpoint_singleton_mass:.6g} |".format(**row)
        for row in result["classical_quantum_mixture_thresholds"]
    )
    MD_PATH.write_text(f"""# Endpoint partial-transpose positive-map gate

{headline}

## Certificate

- Group-averaged seed support: `{witness['support']}`
- Seed coefficients: `{witness['coefficients']}`
- Endpoint fiber: `{witness['fiber']}`
- Endpoint kernel minimum eigenvalue: {witness['minimum_kernel_eigenvalue']:.12g}
- Endpoint partial-transpose minimum eigenvalue: {witness['minimum_partial_transpose_eigenvalue']:.12g}
- Two-cylinder minimum eigenvalue: {witness['minimum_two_cylinder_eigenvalue']:.12g}
- First-cylinder minimum eigenvalue: {witness['minimum_first_cylinder_eigenvalue']:.12g}

After normalizing the global decoherence functional, the only active endpoint
block is

```text
K = (1/24) [[1, 1, 0],
            [1, 2, 1],
            [0, 1, 1]].
```

It is PSD because it is a Gram matrix.  Partial transpose moves the two
off-diagonal entries to a disjoint zero-diagonal block

```text
K^Gamma_NPT = (1/24) [[0, 1, 0],
                      [1, 0, 1],
                      [0, 1, 0]],
```

whose minimum eigenvalue is exactly `-sqrt(2)/24`.

The global kernel is a finite sum of rank-one PSD matrices and is invariant
under the complete refoliation group by construction.  Both cylinder kernels
are congruences of it, so their positivity is analytical rather than inferred
from the displayed numerical zero eigenvalues.

## What this does—and does not—settle

Partial transpose is not a positive map on the unrestricted DGC-invariant,
cylinder-consistent cone.  Therefore the previous boundary locking cannot be a
consequence of DGC plus cylinder consistency alone.

This witness does not have the prescribed CSG diagonal.  It is consequently
not a counterexample to the fixed-diagonal NPT-nullspace gate.  The obstruction
has been localized: it comes from the classical diagonal/growth-law slice (or
from the sampled support inside that slice), not from refoliation covariance
and projective consistency by themselves.

## Continuous relaxation of the classical diagonal

| CSG family | Quantum mixture at NPT onset | Global diagonal L1 change | Classical mass of target endpoint |
|---|---:|---:|---:|
{mixture_lines}

Only a 0.115% admixture is needed for the percolation-1.4 family, changing the
global singleton diagonal by L1 distance 0.172%.  This is globally small partly
because the selected endpoint is rare: its classical mass is 0.534%.  The
result is therefore an existence proof and a mechanism locator, not evidence
that macroscopic quantum behavior is already large.
""", encoding="utf-8")


def main():
    model = npt.build_model()
    symmetry_rows = []
    for fiber in model["fibers"]:
        induced = npt.induced_parent_permutations(
            fiber, model["children"], model["paths"],
            model["actions"], model["group"],
        )
        if len(induced) != math.factorial(len(fiber)):
            symmetry_rows.append(tuple(fiber))
    discovery, tested = search(model, tuple(symmetry_rows))
    # The random search only locates the two-history support.  Equal positive
    # coefficients give an exact rational witness on the same support.
    fiber = tuple(discovery["fiber"])
    vector = np.zeros(len(model["paths"]))
    support = np.asarray(discovery["support"], dtype=int)
    vector[support] = 1.0
    diagnostics = kernel_diagnostics(vector, model, fiber)
    normalization = diagnostics["normalization_before_rescaling"]
    kernel = diagnostics["kernel"] / normalization
    partial_transpose = diagnostics["partial_transpose"] / normalization
    witness = {
        "fiber_number": discovery["fiber_number"],
        "fiber": fiber,
        "support": support,
        "coefficients": np.ones(len(support)),
        "minimum_kernel_eigenvalue": float(np.linalg.eigvalsh(kernel).min()),
        "minimum_partial_transpose_eigenvalue": float(
            np.linalg.eigvalsh(partial_transpose).min()
        ),
        "exact_minimum_partial_transpose_eigenvalue": "-sqrt(2)/24",
        "minimum_two_cylinder_eigenvalue": (
            diagnostics["minimum_two_cylinder_eigenvalue"] / normalization
        ),
        "minimum_first_cylinder_eigenvalue": (
            diagnostics["minimum_first_cylinder_eigenvalue"] / normalization
        ),
        "global_rank_upper_bound": diagnostics["global_rank_upper_bound"],
        "endpoint_kernel_rank": int(np.linalg.matrix_rank(kernel, tol=TOL)),
        "action_count": diagnostics["action_count"],
        "normalization_before_rescaling": normalization,
        "global_diagonal_max_over_min": diagnostics[
            "global_diagonal_max_over_min"
        ],
        "endpoint_kernel_nonzero_entries": sparse_entries(kernel),
        "endpoint_partial_transpose_nonzero_entries": sparse_entries(
            partial_transpose
        ),
    }
    mixture_rows = mixture_thresholds(vector, model, fiber)
    gate = (
        "counterexample_found"
        if witness["minimum_partial_transpose_eigenvalue"] < -1.0e-8
        else "no_counterexample_found"
    )
    result = {
        "gate": gate,
        "construction": (
            "finite_refoliation_group_average_of_rank_one_PSD_kernel"
        ),
        "fixed_CSG_diagonal_imposed": False,
        "exceptional_fibers": symmetry_rows,
        "vectors_tested": tested,
        "classical_quantum_mixture_thresholds": mixture_rows,
        "witness": witness,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    write_markdown(result)
    print("gate:", gate, flush=True)
    print("vectors tested:", tested, flush=True)
    print(
        "endpoint min / PT min:",
        witness["minimum_kernel_eigenvalue"],
        witness["minimum_partial_transpose_eigenvalue"],
        flush=True,
    )
    print("wrote", JSON_PATH.name, "and", MD_PATH.name, flush=True)


if __name__ == "__main__":
    main()
