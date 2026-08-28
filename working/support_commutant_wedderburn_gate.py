"""Center and Wedderburn decomposition of the completed support commutant.

This refines the 60-dimensional completed-carrier commutant classification.
The basis consists of normalized causal ordered-pair orbits that survive all
associator character constraints.  Sparse orbit multiplication gives exact
structure constants, from which the center and matrix-block multiplicities
are recovered without choosing a proposed response kernel.
"""

from __future__ import annotations

import collections
import json
import math
from pathlib import Path

import numpy as np

import support_completed_carrier_commutant_gate as parent
import support_raw_boundary_Q_lift_gate as raw


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_commutant_wedderburn_gate.json"
MD_PATH = HERE / "support_commutant_wedderburn_gate_result.md"
DIMENSION = 72
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def commutant_basis():
    causal_operators = []
    causal_permutations = []
    for name in ("middle_rotation", "middle_reflection", "full_top_swap"):
        operator, _ = raw.carrier_permutation(name)
        causal_operators.append(operator)
        causal_permutations.append(tuple(
            int(index) for index in np.argmax(operator, axis=0)
        ))
    group = parent.generated_group(tuple(causal_permutations))
    associators = [
        raw.associator_unitary(orientation, left, right)
        for orientation in (1, 2)
        for left, right in (("P", "Q"), ("Q", "R"), ("R", "P"))
    ]
    signatures = [
        tuple(parent.root_exponent(operator[index, index])
              for operator in associators)
        for index in range(DIMENSION)
    ]
    pair_orbits = parent.set_orbits(
        range(DIMENSION * DIMENSION), group,
        lambda permutation, encoded: (
            permutation[encoded // DIMENSION] * DIMENSION
            + permutation[encoded % DIMENSION]
        ),
    )
    allowed = tuple(
        orbit for orbit in pair_orbits
        if all(
            signatures[left] == signatures[right]
            for left, right in (
                divmod(encoded, DIMENSION) for encoded in orbit
            )
        )
    )
    matrices = tuple(
        parent.orbit_matrix(orbit) / math.sqrt(len(orbit))
        for orbit in allowed
    )
    return {
        "causal_operators": tuple(causal_operators),
        "associators": tuple(associators),
        "group": group,
        "orbits": allowed,
        "matrices": matrices,
    }


def structure_constants(orbits):
    count = len(orbits)
    pair_owner = {
        encoded: basis_index
        for basis_index, orbit in enumerate(orbits)
        for encoded in orbit
    }
    rows = []
    for orbit in orbits:
        by_left = collections.defaultdict(list)
        for encoded in orbit:
            left, right = divmod(encoded, DIMENSION)
            by_left[left].append(right)
        rows.append(by_left)

    constants = np.zeros((count, count, count), dtype=float)
    normalizations = np.asarray([
        1.0 / math.sqrt(len(orbit)) for orbit in orbits
    ])
    for left_basis, left_orbit in enumerate(orbits):
        for right_basis, right_rows in enumerate(rows):
            accumulators = collections.defaultdict(float)
            for encoded in left_orbit:
                left, middle = divmod(encoded, DIMENSION)
                for right in right_rows.get(middle, ()): 
                    output = left * DIMENSION + right
                    output_basis = pair_owner[output]
                    accumulators[output_basis] += (
                        normalizations[left_basis]
                        * normalizations[right_basis]
                        * normalizations[output_basis]
                    )
            for output_basis, coefficient in accumulators.items():
                constants[left_basis, right_basis, output_basis] = coefficient
    return constants


def center_nullspace(constants):
    # For z=sum_i z_i B_i, require sum_i z_i[B_i,B_j]=0 for all j.
    count = constants.shape[0]
    equations = np.empty((count * count, count), dtype=constants.dtype)
    cursor = 0
    for right in range(count):
        equations[cursor:cursor + count, :] = (
            constants[:, right, :].T - constants[right, :, :].T
        )
        cursor += count
    _, singular, vh = np.linalg.svd(equations, full_matrices=False)
    rank = int(np.count_nonzero(singular > TOL))
    nullspace = vh[rank:].T
    return equations, singular, nullspace


def matrix_from_coefficients(coefficients, matrices):
    output = np.zeros_like(matrices[0])
    for coefficient, matrix in zip(coefficients, matrices):
        output += coefficient * matrix
    return output


def eigenvalue_clusters(eigenvalues, tolerance=1.0e-7):
    clusters = []
    for index, value in enumerate(eigenvalues):
        if not clusters or abs(value - clusters[-1][-1][1]) > tolerance:
            clusters.append([])
        clusters[-1].append((index, float(value)))
    return tuple(tuple(cluster) for cluster in clusters)


def generic_central_element(center_basis, matrices):
    # A deterministic search avoids interpreting a chance eigenvalue collision
    # as a central-block degeneracy.
    target = center_basis.shape[1]
    for trial in range(1, 50):
        coefficients = np.asarray([
            math.sin((trial + 1) * (index + 1) * math.sqrt(2.0))
            + math.cos((trial + 2) * (index + 1) * math.sqrt(3.0))
            + 1j * math.sin((trial + 3) * (index + 1) * math.sqrt(5.0))
            for index in range(target)
        ], dtype=complex)
        algebra_coefficients = center_basis @ coefficients
        matrix = matrix_from_coefficients(algebra_coefficients, matrices)
        matrix = (matrix + matrix.conj().T) / 2.0
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
        clusters = eigenvalue_clusters(eigenvalues)
        if len(clusters) == target:
            return matrix, eigenvalues, eigenvectors, clusters, trial
    raise AssertionError("failed to separate all central blocks")


def restricted_algebra_rank(eigenvectors, cluster, matrices):
    indices = [row[0] for row in cluster]
    isometry = eigenvectors[:, indices]
    columns = np.column_stack([
        (isometry.conj().T @ matrix @ isometry).reshape(-1)
        for matrix in matrices
    ])
    singular = np.linalg.svd(columns, compute_uv=False)
    rank = int(np.count_nonzero(singular > TOL))
    return rank, singular, isometry


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def markdown(result):
    s = result["summary"]
    rows = "\n".join(
        "| {index} | {rank} | {multiplicity} | {irrep} | {algebra} | {kind} |".format(
            index=row["central_block"],
            rank=row["carrier_rank"],
            multiplicity=row["memory_matrix_size"],
            irrep=row["symmetry_irrep_dimension"],
            algebra=row["restricted_commutant_dimension"],
            kind=("quantum" if row["memory_matrix_size"] > 1 else "classical"),
        )
        for row in result["blocks"]
    )
    return f"""# Wedderburn decomposition of the completed-carrier commutant

## Verdict

**The latent quantum algebra has no uniquely selected matrix block.**

The 60-dimensional covariant commutant decomposes as

```text
{s['wedderburn_formula']}
```

Its center has dimension `{s['center_dimension']}`, producing
`{s['central_block_count']}` canonical central sectors.  The carrier and
commutant checks close exactly:

```text
sum(d_alpha m_alpha) = {s['carrier_dimension_check']}
sum(m_alpha^2)       = {s['commutant_dimension_check']}
```

Here `d_alpha` is the symmetry-irrep dimension and `m_alpha` is the multiplicity
on which the commutant acts as a full matrix algebra.

| central block | carrier rank `d m` | memory size `m` | symmetry size `d` | algebra dimension `m^2` | type |
|---:|---:|---:|---:|---:|---|
{rows}

## Selection test

There are `{s['quantum_block_count']}` noncommutative blocks.  Their memory
matrix sizes are `{s['quantum_memory_sizes']}`.  The smallest quantum size is
`{s['smallest_quantum_memory_size']}`, but it occurs
`{s['smallest_quantum_size_multiplicity']}` times.  Therefore neither the
center nor matrix size identifies a unique minimal qubit/qutrit-like memory.

The central projectors themselves are canonical functions of the certified
causal/associator representation, but choosing one quantum block—or choosing a
state/effect inside its `M_m` factor—remains extra data.  Random diagonalization
was used only to expose the blocks; changing the generic central element leaves
the integer multiset `(d_alpha,m_alpha)` unchanged.

## Consequence

This closes the last symmetry-only selection route.  The architecture supplies
several legitimate finite quantum memory factors, not one distinguished
factor.  A physical selection would need additional information that already
has meaning in CST—such as support locality, a specific coarse-graining fixed
point, or a boundary state—not another arbitrary basis convention.

The honest options are now:

1. accept quantum completed boundaries over a classical Markov bulk as the
   minimal derived model; or
2. introduce and clearly name a new selection principle that chooses a central
   sector and transfers history coherence into its multiplicity factor.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Sparse exact orbit multiplication fixes the center and integer block sizes. |
| Observable well-defined | CLEAN | Center ranks and Wedderburn multiplicities are basis-independent invariants. |
| Smuggled assumptions | FLAG | Calling any one block physical requires an additional selector. |
| Physical vs algorithmic | CLEAN | A second generic central element reproduces the same block multiset. |
| Effect size | CLEAN | Matrix sizes are exact finite integers, not small numerical signals. |
| Simplest alternative | FLAG | Repeated minimal sizes show that “the smallest block” is not a selector. |
| Falsifiability | CLEAN | A single uniquely characterized noncommutative block would have passed. |

The flagged interpretation is why no memory channel is installed here.

Reproduction:

```text
python working/support_commutant_wedderburn_gate.py
```
"""


def main():
    data = commutant_basis()
    matrices = data["matrices"]
    orbits = data["orbits"]
    constants = structure_constants(orbits)
    equations, singular, center_basis = center_nullspace(constants)
    center_dimension = center_basis.shape[1]

    central_matrix, eigenvalues, eigenvectors, clusters, trial = (
        generic_central_element(center_basis, matrices)
    )
    generator_residual = max(
        max_abs(central_matrix @ generator - generator @ central_matrix)
        for generator in data["causal_operators"] + data["associators"]
    )
    algebra_center_residual = max(
        max_abs(central_matrix @ matrix - matrix @ central_matrix)
        for matrix in matrices
    )

    blocks = []
    projectors = []
    for block_index, cluster in enumerate(clusters):
        algebra_rank, block_singular, isometry = restricted_algebra_rank(
            eigenvectors, cluster, matrices
        )
        memory_size = int(round(math.sqrt(algebra_rank)))
        carrier_rank = len(cluster)
        assert memory_size * memory_size == algebra_rank
        assert carrier_rank % memory_size == 0
        symmetry_dimension = carrier_rank // memory_size
        projector = isometry @ isometry.conj().T
        projectors.append(projector)
        blocks.append({
            "central_block": block_index,
            "central_eigenvalue": float(np.mean([row[1] for row in cluster])),
            "carrier_rank": carrier_rank,
            "restricted_commutant_dimension": algebra_rank,
            "memory_matrix_size": memory_size,
            "symmetry_irrep_dimension": symmetry_dimension,
            "minimum_restricted_singular_value": float(
                block_singular[algebra_rank - 1]
            ),
            "maximum_discarded_singular_value": (
                float(block_singular[algebra_rank])
                if algebra_rank < len(block_singular) else 0.0
            ),
        })

    # Repeat with another deterministic generic element.  Only the invariant
    # (carrier rank, matrix size, irrep size) multiset is compared.
    alternate_coefficients = np.asarray([
        math.sin((index + 1) * math.sqrt(5.0))
        + 2.0 * math.cos((index + 1) * math.sqrt(7.0))
        + 1j * math.cos((index + 1) * math.sqrt(11.0))
        for index in range(center_dimension)
    ], dtype=complex)
    alternate = matrix_from_coefficients(
        center_basis @ alternate_coefficients, matrices
    )
    alternate = (alternate + alternate.conj().T) / 2.0
    alt_values, alt_vectors = np.linalg.eigh(alternate)
    alt_clusters = eigenvalue_clusters(alt_values)
    alternate_invariants = []
    if len(alt_clusters) == center_dimension:
        for cluster in alt_clusters:
            rank, _, _ = restricted_algebra_rank(alt_vectors, cluster, matrices)
            memory = int(round(math.sqrt(rank)))
            alternate_invariants.append((len(cluster), memory, len(cluster) // memory))
    primary_invariants = sorted(
        (row["carrier_rank"], row["memory_matrix_size"],
         row["symmetry_irrep_dimension"])
        for row in blocks
    )
    alternate_invariants = sorted(alternate_invariants)

    memory_sizes = [row["memory_matrix_size"] for row in blocks]
    quantum_sizes = sorted(size for size in memory_sizes if size > 1)
    smallest_quantum = min(quantum_sizes)
    formula_counts = collections.Counter(memory_sizes)
    formula = " ⊕ ".join(
        (f"M_{size}(C)" if count == 1 else f"{count} M_{size}(C)")
        for size, count in sorted(formula_counts.items())
    )
    projector_resolution_residual = max_abs(
        sum(projectors, np.zeros((DIMENSION, DIMENSION), dtype=complex))
        - np.eye(DIMENSION)
    )
    projector_orthogonality_residual = max(
        max_abs(left @ right)
        for left_index, left in enumerate(projectors)
        for right in projectors[left_index + 1:]
    )

    result = {
        "experiment": "center and Wedderburn decomposition of completed support commutant",
        "verdict": "multiple quantum matrix blocks survive; no canonical minimal memory block is selected",
        "summary": {
            "commutant_dimension": len(matrices),
            "center_dimension": center_dimension,
            "central_block_count": len(blocks),
            "wedderburn_formula": formula,
            "memory_matrix_sizes": sorted(memory_sizes),
            "quantum_memory_sizes": quantum_sizes,
            "quantum_block_count": len(quantum_sizes),
            "smallest_quantum_memory_size": smallest_quantum,
            "smallest_quantum_size_multiplicity": quantum_sizes.count(
                smallest_quantum
            ),
            "carrier_dimension_check": sum(
                row["symmetry_irrep_dimension"]
                * row["memory_matrix_size"] for row in blocks
            ),
            "commutant_dimension_check": sum(
                row["memory_matrix_size"] ** 2 for row in blocks
            ),
            "unique_quantum_block_selected": len(quantum_sizes) == 1,
            "unique_smallest_quantum_block_selected": (
                quantum_sizes.count(smallest_quantum) == 1
            ),
        },
        "blocks": blocks,
        "checks": {
            "structure_constant_reconstruction_dimension": constants.shape[0],
            "center_equation_rank": int(np.count_nonzero(singular > TOL)),
            "center_equation_residual": max_abs(equations @ center_basis),
            "central_generator_commutator_residual": generator_residual,
            "central_algebra_commutator_residual": algebra_center_residual,
            "central_projector_resolution_residual": projector_resolution_residual,
            "central_projector_orthogonality_residual": projector_orthogonality_residual,
            "generic_separation_trial": trial,
            "alternate_generic_element_separated_all_blocks": (
                len(alt_clusters) == center_dimension
            ),
            "alternate_block_multiset_matches": (
                alternate_invariants == primary_invariants
            ),
        },
        "decision": {
            "center_defines_canonical_superselection_sectors": True,
            "a_unique_noncommutative_sector_exists": len(quantum_sizes) == 1,
            "smallest_matrix_size_selects_unique_sector": (
                quantum_sizes.count(smallest_quantum) == 1
            ),
            "symmetry_alone_selects_memory_channel": False,
            "new_selection_principle_required": True,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN"},
            {"check": "2. Observable well-defined", "status": "CLEAN"},
            {"check": "3. Smuggled assumptions", "status": "FLAG"},
            {"check": "4. Physical vs artifact", "status": "CLEAN"},
            {"check": "5. Effect size", "status": "CLEAN"},
            {"check": "6. Simplest alternative", "status": "FLAG"},
            {"check": "7. Falsifiability", "status": "CLEAN"},
        ],
        "stopped_before_selecting_block_or_channel": True,
    }

    assert len(matrices) == 60
    assert center_dimension == len(blocks)
    assert result["summary"]["carrier_dimension_check"] == DIMENSION
    assert result["summary"]["commutant_dimension_check"] == len(matrices)
    assert result["checks"]["center_equation_residual"] < TOL
    assert generator_residual < TOL
    assert algebra_center_residual < TOL
    assert projector_resolution_residual < TOL
    assert projector_orthogonality_residual < TOL
    assert result["checks"]["alternate_block_multiset_matches"]
    assert not result["summary"]["unique_quantum_block_selected"]

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
