"""Evaluation states of the collective A+F+G invariant algebra.

The legal three-top carrier has no globally invariant proper-pair quantum
algebra after the provenance-sector quotient.  Its first orbit-closed top
region is A+F+G, whose causal commutant has dimension 31.  This gate:

1. computes its Wedderburn decomposition;
2. constructs the complete positive covariant state space locally;
3. restricts the actually available full-carrier orbit-diagonal payload
   simplex to A+F+G; and
4. identifies the surviving relational coordinates without selecting them.
"""

from __future__ import annotations

import collections
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

import support_commutant_wedderburn_gate as wedderburn
import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_AFG_collective_evaluation_state_gate.json"
MD_PATH = HERE / "support_AFG_collective_evaluation_state_gate_result.md"
TOL = 1.0e-9
TOP_DIMS = (3, 3, 3)
TOP_DIMENSION = 27
FULL_DIMENSION = math.prod(three.DIMS)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def insertion_isometry_from_state(axis, state):
    before = math.prod(three.DIMS[:axis])
    after = math.prod(three.DIMS[axis + 1:])
    return np.kron(
        np.eye(before),
        np.kron(np.asarray(state).reshape(-1, 1), np.eye(after)),
    )


def resolved_append_unitary(axis):
    columns = []
    for label in range(three.DIMS[axis]):
        state = np.zeros(three.DIMS[axis], dtype=complex)
        state[label] = 1.0
        columns.append(insertion_isometry_from_state(axis, state))
    return np.hstack(columns)


def hs_projection(matrix, basis):
    return sum(
        (np.vdot(element, matrix) * element for element in basis),
        np.zeros_like(matrix, dtype=complex),
    )


def hermitian_real_basis(complex_basis):
    candidates = []
    for matrix in complex_basis:
        candidates.extend((
            (matrix + matrix.conj().T) / 2.0,
            (matrix - matrix.conj().T) / (2.0j),
        ))
    output = []
    for candidate in candidates:
        residual = candidate.copy()
        for basis in output:
            residual -= float(np.vdot(basis, residual).real) * basis
        norm = math.sqrt(max(0.0, float(np.vdot(residual, residual).real)))
        if norm > TOL:
            output.append(residual / norm)
    return tuple(output)


def real_affine_rank(coordinates):
    coordinates = np.asarray(coordinates, dtype=complex)
    if len(coordinates) <= 1:
        return 0, np.asarray([], dtype=float)
    differences = coordinates[1:] - coordinates[0]
    realified = np.concatenate((differences.real, differences.imag), axis=1)
    singular = np.linalg.svd(realified, compute_uv=False)
    return int(np.count_nonzero(singular > TOL)), singular


def trace_distance(left, right):
    difference = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(difference))) / 2.0)


def groups_and_basis():
    full_permutations = []
    local_permutations = []
    local_operators = []
    for vertex_permutation in three.VERTEX_GROUP:
        full, _ = three.carrier_permutation(vertex_permutation)
        local = three.local_top_action(full)
        full_permutations.append(full)
        local_permutations.append(local)
    local_group = tuple(sorted(set(local_permutations)))
    for permutation in local_group:
        operator = np.zeros((TOP_DIMENSION, TOP_DIMENSION), dtype=complex)
        operator[permutation, np.arange(TOP_DIMENSION)] = 1.0
        local_operators.append(operator)
    return (
        tuple(sorted(set(full_permutations))),
        local_group,
        tuple(local_operators),
        three.commutant_basis(local_group),
    )


def decompose_algebra(basis):
    count = len(basis)
    constants = np.zeros((count, count, count), dtype=complex)
    for left in range(count):
        for right in range(count):
            product = basis[left] @ basis[right]
            for output in range(count):
                constants[left, right, output] = np.vdot(
                    basis[output], product
                )
    equations, singular, center_basis = wedderburn.center_nullspace(constants)
    _, _, eigenvectors, clusters, trial = wedderburn.generic_central_element(
        center_basis, basis
    )
    blocks = []
    for cluster in clusters:
        algebra_rank, restricted_singular, isometry = (
            wedderburn.restricted_algebra_rank(eigenvectors, cluster, basis)
        )
        matrix_size = int(round(math.sqrt(algebra_rank)))
        representation_rank = len(cluster)
        blocks.append({
            "matrix_size": matrix_size,
            "representation_multiplicity": representation_rank // matrix_size,
            "representation_rank": representation_rank,
            "restricted_algebra_dimension": algebra_rank,
            "projector": isometry @ isometry.conj().T,
            "isometry": isometry,
            "minimum_kept_singular_value": float(
                restricted_singular[algebra_rank - 1]
            ),
        })
    return blocks, {
        "center_dimension": center_basis.shape[1],
        "center_residual": max_abs(equations @ center_basis),
        "center_equation_rank": int(np.count_nonzero(singular > TOL)),
        "generic_separation_trial": trial,
    }


def equality_class(labels):
    counts = sorted(collections.Counter(labels).values(), reverse=True)
    if counts == [3]:
        return "all_equal"
    if counts == [2, 1]:
        return "exactly_two_equal"
    if counts == [1, 1, 1]:
        return "all_distinct"
    raise AssertionError("unexpected three-label equality partition")


def full_orbit_top_states(full_group):
    point_orbits = three.set_orbits(
        range(FULL_DIMENSION), full_group,
        lambda permutation, point: permutation[point],
    )
    rows = []
    for orbit_index, orbit in enumerate(point_orbits):
        probabilities = np.zeros(TOP_DIMENSION, dtype=float)
        classes = set()
        for full_index in orbit:
            labels = tuple(np.unravel_index(full_index, three.DIMS))
            top_labels = labels[:3]
            top_index = int(np.ravel_multi_index(top_labels, TOP_DIMS))
            probabilities[top_index] += 1.0 / len(orbit)
            classes.add(equality_class(top_labels))
        if len(classes) != 1:
            raise AssertionError("a causal orbit mixes equality partitions")
        rows.append({
            "orbit_index": orbit_index,
            "full_orbit_size": len(orbit),
            "equality_class": classes.pop(),
            "top_state": np.diag(probabilities.astype(complex)),
            "top_support_size": int(np.count_nonzero(probabilities > TOL)),
        })
    return point_orbits, rows


def class_states(orbit_rows):
    output = {}
    residual = 0.0
    for class_name in ("all_equal", "exactly_two_equal", "all_distinct"):
        rows = [row for row in orbit_rows if row["equality_class"] == class_name]
        reference = rows[0]["top_state"]
        residual = max(
            residual,
            *(max_abs(row["top_state"] - reference) for row in rows),
        )
        output[class_name] = reference
    return output, residual


def block_summaries(rho, blocks):
    rows = []
    for block in blocks:
        projector = block["projector"]
        isometry = block["isometry"]
        weight = float(np.trace(projector @ rho).real)
        compressed = isometry.conj().T @ rho @ isometry
        eigenvalues = np.linalg.eigvalsh(
            (compressed + compressed.conj().T) / 2.0
        )
        matrix_size = block["matrix_size"]
        multiplicity = block["representation_multiplicity"]
        grouped = np.asarray([
            np.mean(eigenvalues[
                index * multiplicity:(index + 1) * multiplicity
            ])
            for index in range(matrix_size)
        ])
        memory_eigenvalues = (
            multiplicity * grouped / weight
            if weight > TOL else np.zeros(matrix_size)
        )
        rows.append({
            "label": block["label"],
            "central_weight": weight,
            "normalized_memory_eigenvalues": [
                float(value) for value in memory_eigenvalues
            ],
            "normalized_memory_purity": (
                float(np.sum(memory_eigenvalues ** 2)) if weight > TOL else None
            ),
            "factorized_spectrum_residual": max_abs(
                eigenvalues - np.repeat(grouped, multiplicity)
            ),
        })
    return rows


def rational(value):
    return str(Fraction(float(value)).limit_denominator(10000))


def assign_block_labels(blocks, class_rhos):
    class_order = ("all_equal", "exactly_two_equal", "all_distinct")
    for block in blocks:
        block["weight_signature"] = tuple(
            round(float(np.trace(block["projector"] @ class_rhos[name]).real), 12)
            for name in class_order
        )
    blocks.sort(key=lambda row: (
        row["matrix_size"], row["representation_multiplicity"],
        row["weight_signature"],
    ))
    counts = {}
    for block in blocks:
        key = (block["matrix_size"], block["representation_multiplicity"])
        counts[key] = counts.get(key, 0) + 1
        block["label"] = f"M{key[0]}-d{key[1]}-{counts[key]}"


def state_row(name, rho, basis, blocks, local_operators):
    projected = hs_projection(rho, basis)
    return {
        "name": name,
        "trace": float(np.trace(rho).real),
        "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(rho))),
        "algebra_projection_residual": max_abs(projected - rho),
        "causal_commutator_residual": max(
            max_abs(rho @ operator - operator @ rho)
            for operator in local_operators
        ),
        "blocks": block_summaries(rho, blocks),
    }


def serializable(value):
    if isinstance(value, dict):
        return {
            key: serializable(item) for key, item in value.items()
            if key not in ("projector", "isometry", "top_state")
        }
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
    class_rows = "\n".join(
        "| {name} | {count} | {support} | {weights} |".format(
            name=row["class"],
            count=row["full_orbit_count"],
            support=row["top_configuration_count"],
            weights=", ".join(row["central_weight_formula"]),
        )
        for row in result["reachable_diagonal_family"]["class_vertices"]
    )
    block_rows = "\n".join(
        f"| {row['label']} | {row['matrix_size']} | "
        f"{row['representation_multiplicity']} | {row['representation_rank']} |"
        for row in result["blocks"]
    )
    return f"""# Collective A+F+G evaluation-state gate

## Verdict

**The frozen three-top theory has a genuine collective qutrit algebra, but
growth leaves a two-parameter cosmological state simplex on it.**

The globally invariant `A+F+G` algebra is

```text
4 C + 3 M_3(C)
```

of complex dimension 31 and center dimension 7.  Thus completing the third
top reorganizes the pairwise qubit sectors into three collective qutrit
sectors; it does not merely add another copy of the `A+F` qubit.

| block | memory size | symmetry multiplicity | carrier rank |
|---|---:|---:|---:|
{block_rows}

Covariance alone permits the full 30-real-dimensional positive state space of
this algebra.  The six resolved parent-plus-newborn maps are unitary copies of
the 216-state child, and their normalized `Q_raw` synthesis is an exact
coisometry.  It accepts coherent inputs but does not manufacture them from the
currently certified diagonal decorated-growth preparation; the inherited
`K_t` and caps act as identity on the internal carrier.  Twirling those
diagonal payloads therefore gives the present prepared family, while the full
30-dimensional space remains kinematically admissible state data.

## Exact reachable family

The full 216-state carrier has
`{s['full_carrier_point_orbit_count']}` causal point orbits, but their
restrictions to `A+F+G` collapse exactly to three states, classified only by
the equality partition of the three top qutrit labels:

| class | number of full-carrier orbits | top configurations | central weights |
|---|---:|---:|---|
{class_rows}

All orbits within each class give the identical collective state to residual
`{result['reachable_diagonal_family']['within_class_state_residual']:.3e}`.
Consequently every presently reachable invariant diagonal state has the form

```text
rho(a,b,c) = a rho_all-equal + b rho_exactly-two + c rho_all-distinct,
a,b,c >= 0,  a+b+c = 1.
```

Its affine dimension is `{s['reachable_state_affine_dimension']}`, versus 30
for the full covariant state space.  The two intrinsic coordinates may be
taken as

```text
z = Pr(A=F=G) = a,
x = average pair-alignment probability = a + b/3.
```

Their exact allowed region is the triangle

```text
0 <= z <= x <= (1+2z)/3 <= 1.
```

Equivalently, `b=3(x-z)` and `c=1-3x+2z`.  This is the symmetric
three-record state polytope that the earlier abstract overlap calculation was
probing, now derived from the legal CST carrier.

## What familiar state prescriptions do

Independent uniform top labels give

```text
(a,b,c) = (1/9, 2/3, 2/9),   (x,z)=(1/3,1/9).
```

The neutral causal twirl lies at the all-equal vertex `(1,0,0)`, hence
`(x,z)=(1,1)`.  These are exactly the two all-root Markov fixed points found
earlier—but nothing in the frozen growth law chooses between them, and the
entire two-simplex between and beyond them remains available to the diagonal
prepared family.

The coherent uniform vector is also a valid covariant state of the collective
algebra, but it lies outside the diagonal prepared plane.  Preparing it from
the present decorated-growth state would require a coherent newborn/state
prescription or the carrier-coherence transfer mechanism that the completed
commutant gate found absent.

## Consequence

The collective branch does not recover the pair-Markov selector secretly.
It gives a cleaner statement:

```text
full covariant collective states       30 parameters
currently prepared diagonal states      2 parameters (x,z)
current growth law selects               0 of those 2
```

The third top therefore promotes the old pair coordinate `x` into a genuine
two-coordinate cosmological state `(x,z)`.  `z` is irreducible triple
alignment information; it cannot be reconstructed from `x` alone.

The next non-speculative gate is composition across a fourth full top.  It
should test whether the equality-partition simplices form a consistent
exchangeable family.  If they do, finite de Finetti/moment structure will
classify the remaining boundary state.  If composition contracts the
two-simplex, it may finally select a lower-dimensional state family without
adding a reference register.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Finite group orbits and Wedderburn decomposition exhaust the problem. |
| Observable well-defined | CLEAN | `x` and `z` are permutation-invariant equality probabilities of closed top records. |
| Smuggled assumptions | FLAG | Orbit-diagonal reachability does not mean the growth law selects orbit weights. |
| Physical vs artifact | CLEAN | Equality partitions and algebra blocks are invariant under all 36 causal actions. |
| Effect size | CLEAN | Reachability has exact affine dimension two and contains perfectly distinguishable vertices. |
| Simplest alternative | FLAG | A free global evaluation state explains both coordinates without new bulk dynamics. |
| Falsifiability | CLEAN | Affine rank below two or a fourth-top consistency contraction would reverse the conclusion. |

The FLAGS stop any choice of `(x,z)` from being called derived.

Reproduction:

```text
python working/support_AFG_collective_evaluation_state_gate.py
```
"""


def main():
    full_group, local_group, local_operators, basis = groups_and_basis()
    gram = np.asarray([
        [np.vdot(left, right) for right in basis] for left in basis
    ])
    gram_residual = max_abs(gram - np.eye(len(basis)))
    blocks, block_checks = decompose_algebra(basis)

    resolved_unities = tuple(
        resolved_append_unitary(axis) for axis in range(len(three.DIMS))
    )
    resolved_unitarity_residual = max(
        max_abs(unitary.conj().T @ unitary - np.eye(FULL_DIMENSION))
        for unitary in resolved_unities
    )
    q_raw = np.hstack(resolved_unities) / math.sqrt(len(resolved_unities))
    q_raw_coisometry_residual = max_abs(
        q_raw @ q_raw.conj().T - np.eye(FULL_DIMENSION)
    )

    point_orbits, orbit_rows = full_orbit_top_states(full_group)
    class_rhos, within_class_residual = class_states(orbit_rows)
    assign_block_labels(blocks, class_rhos)

    class_order = ("all_equal", "exactly_two_equal", "all_distinct")
    class_coordinates = [
        [np.vdot(element, class_rhos[name]) for element in basis]
        for name in class_order
    ]
    reachable_rank, reachable_singular = real_affine_rank(class_coordinates)

    orbit_coordinates = [
        [np.vdot(element, row["top_state"]) for element in basis]
        for row in orbit_rows
    ]
    orbit_reachable_rank, orbit_singular = real_affine_rank(orbit_coordinates)

    class_vertex_rows = []
    for name in class_order:
        rho = class_rhos[name]
        summaries = block_summaries(rho, blocks)
        class_vertex_rows.append({
            "class": name,
            "full_orbit_count": sum(
                row["equality_class"] == name for row in orbit_rows
            ),
            "top_configuration_count": int(np.count_nonzero(
                np.diag(rho).real > TOL
            )),
            "central_weights": [row["central_weight"] for row in summaries],
            "central_weight_formula": [
                rational(row["central_weight"]) for row in summaries
            ],
            "blocks": summaries,
        })

    # Full positive covariant state-space control.
    hermitian_basis = hermitian_real_basis(basis)
    identity = np.eye(TOP_DIMENSION, dtype=complex)
    traceless_candidates = [
        matrix - np.trace(matrix).real * identity / TOP_DIMENSION
        for matrix in hermitian_basis
    ]
    traceless_basis = hermitian_real_basis(traceless_candidates)
    covariant_states = [identity / TOP_DIMENSION]
    for generator in traceless_basis:
        norm = float(np.max(np.abs(np.linalg.eigvalsh(generator))))
        covariant_states.append(
            identity / TOP_DIMENSION + 0.5 * generator / (TOP_DIMENSION * norm)
        )
    covariant_coordinates = [
        [np.vdot(element, rho) for element in basis]
        for rho in covariant_states
    ]
    covariant_rank, covariant_singular = real_affine_rank(covariant_coordinates)

    uniform = identity / TOP_DIMENSION
    coherent = density(np.ones(TOP_DIMENSION) / math.sqrt(TOP_DIMENSION))
    candidate_rows = [
        state_row("independent uniform labels", uniform, basis, blocks, local_operators),
        state_row("neutral/all-equal causal twirl", class_rhos["all_equal"], basis, blocks, local_operators),
        state_row("all-distinct causal twirl", class_rhos["all_distinct"], basis, blocks, local_operators),
        state_row("coherent uniform collective vector", coherent, basis, blocks, local_operators),
    ]
    diagonal_plane = np.asarray(class_coordinates, dtype=complex)
    coherent_coordinates = np.asarray([
        np.vdot(element, coherent) for element in basis
    ])
    plane_directions = (diagonal_plane[1:] - diagonal_plane[0]).T
    coefficients, *_ = np.linalg.lstsq(
        plane_directions,
        coherent_coordinates - diagonal_plane[0],
        rcond=None,
    )
    coherent_plane_residual = max_abs(
        plane_directions @ coefficients
        - (coherent_coordinates - diagonal_plane[0])
    )

    formula_counts = collections.Counter(
        block["matrix_size"] for block in blocks
    )
    formula = " + ".join(
        (f"M_{size}(C)" if count == 1 else f"{count} M_{size}(C)")
        for size, count in sorted(formula_counts.items())
    )
    class_distances = {
        f"{left}--{right}": trace_distance(class_rhos[left], class_rhos[right])
        for offset, left in enumerate(class_order)
        for right in class_order[offset + 1:]
    }
    projector_sum = sum(
        (block["projector"] for block in blocks),
        np.zeros_like(identity),
    )

    result = {
        "gate": "collective_AFG_evaluation_state",
        "collective_algebra": {
            "dimension": len(basis),
            "center_dimension": block_checks["center_dimension"],
            "wedderburn_formula": formula,
            "full_positive_state_affine_dimension": covariant_rank,
            "blocks": [
                {key: value for key, value in block.items()
                 if key not in ("projector", "isometry")}
                for block in blocks
            ],
        },
        "reachable_diagonal_family": {
            "full_carrier_point_orbit_count": len(point_orbits),
            "full_carrier_point_orbit_sizes": [len(orbit) for orbit in point_orbits],
            "full_orbit_state_affine_dimension_after_restriction": orbit_reachable_rank,
            "distinct_collective_class_count": len(class_rhos),
            "class_vertices": class_vertex_rows,
            "within_class_state_residual": within_class_residual,
            "class_state_affine_dimension": reachable_rank,
            "class_affine_singular_values": reachable_singular,
            "orbit_affine_singular_values": orbit_singular,
            "coordinate_formula": {
                "a": "Pr(all three equal)=z",
                "b": "Pr(exactly two equal)=3(x-z)",
                "c": "Pr(all distinct)=1-3x+2z",
                "allowed_region": "0<=z<=x<=(1+2z)/3<=1",
            },
            "pairwise_trace_distances": class_distances,
            "one_step_basis_accessibility": (
                "resolved parent plus newborn label is unitarily the full child carrier"
            ),
            "coherence_currently_activated": False,
        },
        "resolved_append_audit": {
            "sector_count": len(resolved_unities),
            "sector_unitary_dimension": FULL_DIMENSION,
            "maximum_sector_unitarity_residual": resolved_unitarity_residual,
            "Q_raw_shape": list(q_raw.shape),
            "Q_raw_coisometry_residual": q_raw_coisometry_residual,
            "interpretation": (
                "the law accepts the full child state in every resolved sector; "
                "it does not select a preparation state"
            ),
        },
        "candidate_states": candidate_rows,
        "coherent_control": {
            "distance_from_reachable_diagonal_affine_plane": coherent_plane_residual,
            "covariant": candidate_rows[-1]["causal_commutator_residual"] < TOL,
            "currently_prepared": False,
        },
        "checks": {
            "causal_group_order": len(local_group),
            "basis_gram_residual": gram_residual,
            "center_residual": block_checks["center_residual"],
            "central_projector_resolution_residual": max_abs(
                projector_sum - identity
            ),
            "maximum_candidate_commutator_residual": max(
                row["causal_commutator_residual"] for row in candidate_rows
            ),
            "maximum_candidate_projection_residual": max(
                row["algebra_projection_residual"] for row in candidate_rows
            ),
            "minimum_covariant_control_eigenvalue": min(
                float(np.min(np.linalg.eigvalsh(rho)))
                for rho in covariant_states
            ),
            "covariant_control_affine_singular_values": covariant_singular,
        },
        "summary": {
            "collective_algebra_dimension": len(basis),
            "collective_wedderburn_formula": "4 C + 3 M_3(C)",
            "collective_qutrit_block_count": 3,
            "full_covariant_state_affine_dimension": covariant_rank,
            "full_carrier_point_orbit_count": len(point_orbits),
            "reachable_state_affine_dimension": reachable_rank,
            "reachable_coordinates": [
                "x=average pair alignment", "z=triple alignment"
            ],
            "growth_selects_x_or_z": False,
            "uniform_independent_point": {"x": 1.0 / 3.0, "z": 1.0 / 9.0},
            "neutral_point": {"x": 1.0, "z": 1.0},
            "pair_markov_fixed_points_are_reachable_vertices_or_interior_points": True,
            "coherent_collective_states_exist_but_are_not_generated_by_current_diagonal_preparation": True,
            "next_gate": (
                "four-full-top exchangeable composition and moment consistency"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Finite orbit and algebra decompositions exhaust the gate."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "x and z are invariant equality probabilities."},
            {"check": "3. Smuggled assumptions", "status": "FLAG", "note": "Reachable orbit weights are not selected growth weights."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All reported structures are invariant under the 36 causal actions."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The reachable family has exact affine dimension two."},
            {"check": "6. Simplest alternative", "status": "FLAG", "note": "A free evaluation state explains both coordinates."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A lower affine rank or fourth-top contraction would reverse the result."},
        ],
        "stopped_before_selecting_collective_state": True,
        "blocks": [
            {key: value for key, value in block.items()
             if key not in ("projector", "isometry")}
            for block in blocks
        ],
    }

    assert FULL_DIMENSION == 216
    assert len(full_group) == 36
    assert len(local_group) == 36
    assert len(basis) == 31
    assert gram_residual < TOL
    assert resolved_unitarity_residual < TOL
    assert q_raw_coisometry_residual < TOL
    assert formula == "4 M_1(C) + 3 M_3(C)"
    assert block_checks["center_dimension"] == 7
    assert block_checks["center_residual"] < TOL
    assert result["checks"]["central_projector_resolution_residual"] < TOL
    assert len(point_orbits) == 14
    assert within_class_residual < TOL
    assert reachable_rank == 2
    assert orbit_reachable_rank == 2
    assert covariant_rank == 30
    assert len(hermitian_basis) == 31
    assert len(traceless_basis) == 30
    assert result["checks"]["minimum_covariant_control_eigenvalue"] > 0.0
    assert result["checks"]["maximum_candidate_commutator_residual"] < TOL
    assert result["checks"]["maximum_candidate_projection_residual"] < TOL
    assert coherent_plane_residual > 1.0e-3
    assert all(abs(value - 1.0) < TOL for value in class_distances.values())

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
