"""Evaluation-state restriction gate for the earliest quantum CST region.

The completed support carrier has dimension 72.  Its earliest past-closed
noncommutative invariant algebra is the A+F regional algebra

    2 C + 2 M_2(C).

This gate asks whether constructions previously described as "grown from
nothing" induce one state on that algebra.  It also performs the stronger
test: restrict every extremal causal/associator-invariant orbit-diagonal
payload state and compute the affine dimension of the resulting regional
state family.

No state is selected here.  The test only classifies what the existing
kinematics forces and what remains boundary/evaluation data.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np

import support_commutant_block_locality_gate as locality
import support_commutant_wedderburn_gate as wedderburn
import support_raw_boundary_Q_lift_gate as raw


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_AF_evaluation_state_gate.json"
MD_PATH = HERE / "support_AF_evaluation_state_gate_result.md"
DIMENSION = math.prod(raw.DIMS)
REGION_AXES = (0, 1)
REGION_LABEL = "A+F"
TOL = 1.0e-9


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def density(vector):
    vector = np.asarray(vector, dtype=complex)
    return np.outer(vector, vector.conj())


def hs_projection(matrix, basis):
    return sum(
        (np.vdot(element, matrix) * element for element in basis),
        np.zeros_like(matrix, dtype=complex),
    )


def real_affine_rank(rows, tolerance=TOL):
    array = np.asarray(rows, dtype=complex)
    if len(array) <= 1:
        return 0, np.asarray([], dtype=float)
    differences = array[1:] - array[0]
    realified = np.concatenate((differences.real, differences.imag), axis=1)
    singular = np.linalg.svd(realified, compute_uv=False)
    return int(np.count_nonzero(singular > tolerance)), singular


def hermitian_real_basis(complex_basis):
    """Orthonormal real basis of the Hermitian part of a *-algebra."""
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


def trace_distance(left, right):
    difference = (left - right + (left - right).conj().T) / 2.0
    return float(np.sum(np.abs(np.linalg.eigvalsh(difference))) / 2.0)


def conditional_block_trace_distance(left, right, block):
    projector = block["projector"]
    left_weight = float(np.trace(projector @ left).real)
    right_weight = float(np.trace(projector @ right).real)
    if left_weight < TOL or right_weight < TOL:
        return None
    isometry = block["isometry"]
    left_block = isometry.conj().T @ left @ isometry / left_weight
    right_block = isometry.conj().T @ right @ isometry / right_weight
    return trace_distance(left_block, right_block)


def regional_blocks(regional_basis):
    count = len(regional_basis)
    constants = np.zeros((count, count, count), dtype=complex)
    for left in range(count):
        for right in range(count):
            product = regional_basis[left] @ regional_basis[right]
            for output in range(count):
                constants[left, right, output] = np.vdot(
                    regional_basis[output], product
                )

    equations, singular, center_basis = wedderburn.center_nullspace(constants)
    _, _, eigenvectors, clusters, trial = wedderburn.generic_central_element(
        center_basis, regional_basis
    )
    blocks = []
    for cluster in clusters:
        algebra_rank, restricted_singular, isometry = (
            wedderburn.restricted_algebra_rank(
                eigenvectors, cluster, regional_basis
            )
        )
        matrix_size = int(round(math.sqrt(algebra_rank)))
        representation_rank = len(cluster)
        multiplicity = representation_rank // matrix_size
        blocks.append({
            "label": f"M{matrix_size}-d{multiplicity}",
            "matrix_size": matrix_size,
            "representation_multiplicity": multiplicity,
            "representation_rank": representation_rank,
            "restricted_algebra_dimension": algebra_rank,
            "projector": isometry @ isometry.conj().T,
            "isometry": isometry,
            "minimum_kept_singular_value": float(
                restricted_singular[algebra_rank - 1]
            ),
        })
    blocks.sort(key=lambda row: (
        row["matrix_size"], row["representation_multiplicity"]
    ))
    labels = [row["label"] for row in blocks]
    if len(labels) != len(set(labels)):
        raise AssertionError("regional blocks lack canonical (m,d) labels")
    return blocks, {
        "center_dimension": center_basis.shape[1],
        "center_equation_residual": max_abs(equations @ center_basis),
        "center_equation_rank": int(np.count_nonzero(singular > TOL)),
        "generic_separation_trial": trial,
    }


def state_summary(name, rho, regional_rho, blocks, generators):
    block_rows = []
    weights = []
    for block in blocks:
        weight = float(np.trace(block["projector"] @ regional_rho).real)
        weights.append(weight)
        compressed = block["isometry"].conj().T @ regional_rho @ block["isometry"]
        eigenvalues = np.linalg.eigvalsh((compressed + compressed.conj().T) / 2.0)
        matrix_size = block["matrix_size"]
        multiplicity = block["representation_multiplicity"]
        grouped = np.asarray([
            np.mean(eigenvalues[index * multiplicity:(index + 1) * multiplicity])
            for index in range(matrix_size)
        ])
        if weight > TOL:
            memory_eigenvalues = multiplicity * grouped / weight
            memory_purity = float(np.sum(memory_eigenvalues ** 2))
        else:
            memory_eigenvalues = np.zeros(matrix_size)
            memory_purity = None
        repeated = np.repeat(grouped, multiplicity)
        block_rows.append({
            "label": block["label"],
            "central_weight": weight,
            "normalized_memory_eigenvalues": [
                float(value) for value in memory_eigenvalues
            ],
            "normalized_memory_purity": memory_purity,
            "factorized_spectrum_residual": max_abs(eigenvalues - repeated),
        })
    return {
        "name": name,
        "trace": float(np.trace(rho).real),
        "minimum_eigenvalue": float(np.min(np.linalg.eigvalsh(rho))),
        "regional_trace": float(np.trace(regional_rho).real),
        "regional_minimum_eigenvalue": float(
            np.min(np.linalg.eigvalsh(regional_rho))
        ),
        "full_top_alignment_probability": float(sum(
            rho[index, index].real
            for index, point in enumerate(raw.product_carrier())
            if point[:2] == point[2:4]
        )),
        "regional_idempotence_residual": max_abs(
            hs_projection(regional_rho, generators["regional_basis"])
            - regional_rho
        ),
        "causal_commutator_residual": max(
            max_abs(rho @ operator - operator @ rho)
            for operator in generators["causal_operators"]
        ),
        "associator_commutator_residual": max(
            max_abs(rho @ operator - operator @ rho)
            for operator in generators["associators"]
        ),
        "central_weights": weights,
        "blocks": block_rows,
    }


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
    summary = result["summary"]
    candidate_rows = "\n".join(
        "| {name} | {causal:.2e} | {assoc:.2e} | {weights} |".format(
            name=row["name"],
            causal=row["causal_commutator_residual"],
            assoc=row["associator_commutator_residual"],
            weights=", ".join(f"{value:.6f}" for value in row["central_weights"]),
        )
        for row in result["candidate_states"]
    )
    block_range_rows = "\n".join(
        "| {label} | {minimum:.6f} | {maximum:.6f} | {span:.6f} |".format(
            **row
        )
        for row in result["invariant_simplex"]["central_weight_ranges"]
    )
    return rf"""# Evaluation state on the earliest quantum CST region

## Verdict

**Growth from nothing does not fix a state on the first noncommutative
past-closed regional algebra.**

The derived `{REGION_LABEL}` algebra is

```text
{summary['regional_wedderburn_formula']}
```

Its four blocks have canonical representation labels
`{', '.join(summary['canonical_block_labels'])}`.  This removes arbitrary
eigenvector and block-ordering conventions from the comparison.

The decisive result is not merely that several informal vacuum recipes
differ.  The currently reachable, fully causal/associator-invariant
orbit-diagonal state simplex restricts to a regional family of real affine dimension
`{summary['invariant_regional_state_affine_dimension']}`.  Its central-weight
family has affine dimension
`{summary['invariant_central_weight_affine_dimension']}`.  Thus symmetry and
append kinematics leave observable regional state freedom even before any
coherent payload is admitted.

But the freedom is unexpectedly narrow.  All four size-6 orbit vertices have
one identical regional restriction, and all four size-12 vertices have
another.  The two classes have a direct relational meaning: size 6 occurs
exactly when the full-top triangle records agree, `A=F`; size 12 occurs when
`A!=F`.  The full-top swap stabilizes the aligned configurations and halves
their orbit.  Thus `x` is not an opaque fit parameter but

\[
 x=\Pr(A=F).
\]

Equivalently, if `x` is the total probability assigned to the size-6 orbits,
then

\[
 \rho_{{A+F}}(x)=x\rho_6+(1-x)\rho_{{12}},\qquad 0\le x\le1.
\]

The central weights in block order are exactly

\[
 \left(\frac{{1-x}}{{6}},\frac{{1-x}}{{3}},
 \frac{{1+x}}{{6}},\frac{{1+x}}{{3}}\right),
\]

up to residual `{summary['one_parameter_formula_residual']:.2e}`.  Conditional
on either qubit sector, the memory spectrum is

\[
 \left(\frac{{2x}}{{1+x}},\frac{{1-x}}{{1+x}}\right).
\]

The two endpoint qubit states have trace distance
`{summary['minimum_qubit_endpoint_trace_distance']:.6f}` in both matrix
blocks: they are orthogonal.  Thus seven global parameters have collapsed to
one relational alignment probability—not to a unique vacuum.

This one-dimensional result is a reachability statement, not a covariance
theorem about all quantum states.  Allowing every positive density operator in
the full covariant commutant gives the complete `{REGION_LABEL}` state-space
affine dimension `{summary['full_covariant_regional_state_affine_dimension']}`
(the expected `10-1=9`).  Existing preparation dynamics reaches only the
one-dimensional line inside that larger state space.

## Candidate constructions

The central weights are listed in the canonical block order above.

| construction | causal residual | associator residual | central weights |
|---|---:|---:|---|
{candidate_rows}

The coherent cone and bare neutral product are useful diagnostics, but their
reported commutator residuals show whether they themselves qualify as
invariant states.  The `neutral causal twirl` and all orbit-simplex vertices
are fully invariant: they are diagonal (hence commute with every associator)
and uniform on causal group orbits.

The largest trace distance between the displayed candidate restrictions is
`{summary['maximum_candidate_regional_trace_distance']:.6f}`.  The largest
distance among fully invariant orbit-simplex vertices is
`{summary['maximum_invariant_vertex_regional_trace_distance']:.6f}`.  These
are order-one separations, not numerical ambiguity.

## What remains free

For the eight invariant orbit-simplex vertices, each canonical central weight
ranges as follows:

| regional block | minimum | maximum | span |
|---|---:|---:|---:|
{block_range_rows}

At least one induced qubit block is non-maximally mixed at a reachable invariant
simplex vertex: `{summary['invariant_vertex_nonmaximally_mixed_qubit_exists']}`.
More strongly, the two invariant endpoint classes give orthogonal conditional
qubit states.  The existing laws therefore leave one linked degree of freedom
in sector weight and internal qubit polarization.  Since the transported `K_t` and cap
operators factor as identity on this carrier, they cannot remove this
freedom.

This is a classification result, not a choice of vacuum.  The constructive
cone completion supplies a *way to propose* an evaluation vector, while the
resolved-label mixture and neutral-label preparation supply other proposals.
Nothing in the tested CST growth/covariance architecture equates them or
selects one.  Calling the cone state derived would therefore insert the very
boundary condition the gate is testing.

The minimal honest architecture is consequently:

```text
derived append/growth law + derived regional observable algebra
                      + one positive global evaluation state
```

That last item is discrete Hartle--Hawking-like cosmological state data unless
a future cross-scale or gluing theorem fixes it.  On the currently reachable
diagonal family, `x` is its only coordinate visible to this region; it is not
a claim that the unrestricted global state has only one parameter.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The finite invariant-state simplex is exhausted at its eight vertices. |
| Observable well-defined | CLEAN | States are compared only through their restrictions to the derived `{REGION_LABEL}` algebra. |
| Smuggled assumptions | FLAG | “Grown from nothing” names several inequivalent preparation/evaluation rules. |
| Physical vs algorithmic | CLEAN | Block labels use invariant matrix size and representation multiplicity. |
| Effect size | CLEAN | Nonuniqueness is an affine dimension and order-one trace distance. |
| Simplest alternative | FLAG | One free boundary state explains the residual freedom without a new bulk coupling. |
| Falsifiability | CLEAN | Affine dimension zero for all invariant restrictions would have fixed the regional state. |

The FLAGS stop the construction before selecting a preferred evaluation
state or adding new bulk physics.

Reproduction:

```text
python working/support_AF_evaluation_state_gate.py
```
"""


def main():
    data = wedderburn.commutant_basis()
    regional_basis, constraint_singular, intersection_residual = (
        locality.intersection_basis(data["matrices"], REGION_AXES)
    )
    gram = np.asarray([
        [np.vdot(left, right) for right in regional_basis]
        for left in regional_basis
    ])
    gram_residual = max_abs(gram - np.eye(len(regional_basis)))
    blocks, block_checks = regional_blocks(regional_basis)

    hermitian_basis = hermitian_real_basis(regional_basis)
    identity = np.eye(DIMENSION, dtype=complex)
    traceless_candidates = [
        matrix - np.trace(matrix).real * identity / DIMENSION
        for matrix in hermitian_basis
    ]
    traceless_basis = hermitian_real_basis(traceless_candidates)
    full_covariant_states = [identity / DIMENSION]
    for generator in traceless_basis:
        operator_norm = float(np.max(np.abs(np.linalg.eigvalsh(generator))))
        epsilon = 0.5 / (DIMENSION * operator_norm)
        full_covariant_states.append(identity / DIMENSION + epsilon * generator)
    full_covariant_coordinates = [
        [np.vdot(element, rho) for element in regional_basis]
        for rho in full_covariant_states
    ]
    full_covariant_affine_rank, full_covariant_singular = real_affine_rank(
        full_covariant_coordinates
    )
    full_covariant_commutator_residual = max(
        max_abs(rho @ operator - operator @ rho)
        for rho in full_covariant_states
        for operator in data["causal_operators"] + data["associators"]
    )
    full_covariant_minimum_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(rho)))
        for rho in full_covariant_states
    )

    uniform = identity / DIMENSION
    cone_vector = np.ones(DIMENSION, dtype=complex) / math.sqrt(DIMENSION)
    cone = density(cone_vector)
    neutral_multi_index = tuple(
        2 if dimension == 3 else 0 for dimension in raw.DIMS
    )
    neutral_index = int(np.ravel_multi_index(neutral_multi_index, raw.DIMS))
    neutral_vector = np.zeros(DIMENSION, dtype=complex)
    neutral_vector[neutral_index] = 1.0
    neutral = density(neutral_vector)

    point_orbits = wedderburn.parent.set_orbits(
        range(DIMENSION), data["group"],
        lambda permutation, point: permutation[point],
    )
    point_orbits = tuple(sorted(point_orbits, key=lambda orbit: (len(orbit), min(orbit))))
    carrier = raw.product_carrier()
    alignment_classifier_matches_orbit_size = all(
        all((carrier[index][:2] == carrier[index][2:4]) == (len(orbit) == 6)
            for index in orbit)
        for orbit in point_orbits
    )
    orbit_states = []
    orbit_index = {}
    for index, orbit in enumerate(point_orbits):
        rho = np.zeros((DIMENSION, DIMENSION), dtype=complex)
        rho[list(orbit), list(orbit)] = 1.0 / len(orbit)
        orbit_states.append(rho)
        for point in orbit:
            orbit_index[point] = index
    neutral_twirl = orbit_states[orbit_index[neutral_index]]
    unequal_masses = np.arange(1, len(point_orbits) + 1, dtype=float)
    unequal_masses /= np.sum(unequal_masses)
    unequal_orbit_state = sum(
        (mass * rho for mass, rho in zip(unequal_masses, orbit_states)),
        np.zeros_like(uniform),
    )

    candidates = (
        ("uniform resolved-label mixture", uniform),
        ("coherent positive-cone vector", cone),
        ("bare neutral product label", neutral),
        ("neutral causal twirl", neutral_twirl),
        ("unequal invariant orbit mixture", unequal_orbit_state),
    )
    generators = {
        "causal_operators": data["causal_operators"],
        "associators": data["associators"],
        "regional_basis": regional_basis,
    }
    candidate_regional = [
        hs_projection(rho, regional_basis) for _, rho in candidates
    ]
    candidate_rows = [
        state_summary(name, rho, regional_rho, blocks, generators)
        for (name, rho), regional_rho in zip(candidates, candidate_regional)
    ]

    orbit_regional = [hs_projection(rho, regional_basis) for rho in orbit_states]
    orbit_coordinates = [
        [np.vdot(element, rho) for element in regional_basis]
        for rho in orbit_states
    ]
    regional_affine_rank, regional_affine_singular = real_affine_rank(
        orbit_coordinates
    )
    orbit_weight_rows = np.asarray([
        [float(np.trace(block["projector"] @ rho).real) for block in blocks]
        for rho in orbit_regional
    ])
    central_affine_rank, central_affine_singular = real_affine_rank(
        orbit_weight_rows
    )

    orbit_summaries = [
        state_summary(f"orbit vertex {index}", rho, regional_rho, blocks, generators)
        for index, (rho, regional_rho) in enumerate(zip(orbit_states, orbit_regional))
    ]
    candidate_distances = [
        trace_distance(left, right)
        for left_index, left in enumerate(candidate_regional)
        for right in candidate_regional[left_index + 1:]
    ]
    orbit_distances = [
        trace_distance(left, right)
        for left_index, left in enumerate(orbit_regional)
        for right in orbit_regional[left_index + 1:]
    ]
    orbit_sizes = [len(orbit) for orbit in point_orbits]
    size6_indices = [index for index, size in enumerate(orbit_sizes) if size == 6]
    size12_indices = [index for index, size in enumerate(orbit_sizes) if size == 12]
    class_restriction_residual = max(
        [trace_distance(orbit_regional[left], orbit_regional[right])
         for indices in (size6_indices, size12_indices)
         for offset, left in enumerate(indices)
         for right in indices[offset + 1:]]
    )
    endpoint6 = orbit_regional[size6_indices[0]]
    endpoint12 = orbit_regional[size12_indices[0]]
    endpoint6_weights = np.asarray([
        np.trace(block["projector"] @ endpoint6).real for block in blocks
    ])
    endpoint12_weights = np.asarray([
        np.trace(block["projector"] @ endpoint12).real for block in blocks
    ])
    expected6_weights = np.asarray((0.0, 0.0, 1.0 / 3.0, 2.0 / 3.0))
    expected12_weights = np.asarray((1.0 / 6.0, 1.0 / 3.0, 1.0 / 6.0, 1.0 / 3.0))
    one_parameter_formula_residual = max(
        max_abs(endpoint6_weights - expected6_weights),
        max_abs(endpoint12_weights - expected12_weights),
    )
    qubit_endpoint_distances = {
        block["label"]: conditional_block_trace_distance(
            endpoint6, endpoint12, block
        )
        for block in blocks if block["matrix_size"] == 2
    }
    nonmaximal_qubit = any(
        block["normalized_memory_purity"] is not None
        and block["label"].startswith("M2-")
        and block["normalized_memory_purity"] > 0.5 + TOL
        for row in orbit_summaries for block in row["blocks"]
    )
    weight_ranges = [
        {
            "label": block["label"],
            "minimum": float(np.min(orbit_weight_rows[:, index])),
            "maximum": float(np.max(orbit_weight_rows[:, index])),
            "span": float(np.ptp(orbit_weight_rows[:, index])),
        }
        for index, block in enumerate(blocks)
    ]

    formula_counts = {}
    for block in blocks:
        size = block["matrix_size"]
        formula_counts[size] = formula_counts.get(size, 0) + 1
    formula = " + ".join(
        (f"M_{size}(C)" if count == 1 else f"{count} M_{size}(C)")
        for size, count in sorted(formula_counts.items())
    )
    projector_sum = sum(
        (block["projector"] for block in blocks),
        np.zeros_like(identity),
    )
    result = {
        "experiment": "evaluation-state restriction to earliest A+F quantum region",
        "verdict": (
            "the existing CST architecture does not fix the regional state; "
            "positive global evaluation-state data remains"
        ),
        "summary": {
            "regional_algebra_dimension": len(regional_basis),
            "regional_center_dimension": block_checks["center_dimension"],
            "regional_wedderburn_formula": formula,
            "canonical_block_labels": [block["label"] for block in blocks],
            "invariant_payload_simplex_dimension": len(point_orbits) - 1,
            "invariant_regional_state_affine_dimension": regional_affine_rank,
            "full_covariant_regional_state_affine_dimension": full_covariant_affine_rank,
            "invariant_central_weight_affine_dimension": central_affine_rank,
            "maximum_candidate_regional_trace_distance": max(candidate_distances),
            "maximum_invariant_vertex_regional_trace_distance": max(orbit_distances),
            "invariant_vertex_nonmaximally_mixed_qubit_exists": nonmaximal_qubit,
            "invariant_regional_parameter": (
                "x = Pr(A=F), equivalently total mass on the four size-6 causal orbits"
            ),
            "orbit_size_classifier": "size 6 iff A=F; size 12 iff A!=F",
            "alignment_classifier_matches_orbit_size": alignment_classifier_matches_orbit_size,
            "size6_and_size12_within_class_restriction_residual": class_restriction_residual,
            "one_parameter_central_weight_formula": [
                "(1-x)/6", "(1-x)/3", "(1+x)/6", "(1+x)/3"
            ],
            "one_parameter_qubit_spectrum_formula": [
                "2x/(1+x)", "(1-x)/(1+x)"
            ],
            "one_parameter_formula_residual": one_parameter_formula_residual,
            "qubit_endpoint_trace_distances": qubit_endpoint_distances,
            "minimum_qubit_endpoint_trace_distance": min(
                value for value in qubit_endpoint_distances.values()
                if value is not None
            ),
            "regional_state_uniquely_fixed": regional_affine_rank == 0,
        },
        "candidate_states": candidate_rows,
        "invariant_simplex": {
            "point_orbit_count": len(point_orbits),
            "point_orbit_sizes": [len(orbit) for orbit in point_orbits],
            "regional_equivalence_classes_by_orbit_size": {
                "size_6": size6_indices,
                "size_12": size12_indices,
            },
            "physical_classifier": {
                "size_6": "aligned full-top triangle labels A=F",
                "size_12": "misaligned full-top triangle labels A!=F",
                "classifier_exact": alignment_classifier_matches_orbit_size,
            },
            "within_class_restriction_residual": class_restriction_residual,
            "size6_endpoint_central_weights": endpoint6_weights,
            "size12_endpoint_central_weights": endpoint12_weights,
            "qubit_endpoint_trace_distances": qubit_endpoint_distances,
            "regional_state_affine_dimension": regional_affine_rank,
            "regional_affine_singular_values": regional_affine_singular,
            "central_weight_affine_dimension": central_affine_rank,
            "central_affine_singular_values": central_affine_singular,
            "central_weight_ranges": weight_ranges,
            "vertices": orbit_summaries,
        },
        "full_covariant_state_control": {
            "regional_hermitian_dimension": len(hermitian_basis),
            "regional_traceless_hermitian_dimension": len(traceless_basis),
            "constructed_positive_state_count": len(full_covariant_states),
            "regional_state_affine_dimension": full_covariant_affine_rank,
            "affine_singular_values": full_covariant_singular,
            "maximum_generator_commutator_residual": full_covariant_commutator_residual,
            "minimum_density_eigenvalue": full_covariant_minimum_eigenvalue,
            "interpretation": (
                "covariance alone permits the full nine-dimensional state space; "
                "current orbit-diagonal reachability restricts it to the x line"
            ),
        },
        "regional_blocks": [
            {key: value for key, value in block.items()
             if key not in ("projector", "isometry")}
            for block in blocks
        ],
        "checks": {
            "commutant_basis_dimension": len(data["matrices"]),
            "regional_basis_gram_residual": gram_residual,
            "regional_intersection_residual": intersection_residual,
            "regional_constraint_rank": int(
                np.count_nonzero(constraint_singular > TOL)
            ),
            "center_equation_residual": block_checks["center_equation_residual"],
            "central_projector_resolution_residual": max_abs(projector_sum - identity),
            "candidate_maximum_projection_idempotence_residual": max(
                row["regional_idempotence_residual"] for row in candidate_rows
            ),
            "invariant_vertex_maximum_causal_residual": max(
                row["causal_commutator_residual"] for row in orbit_summaries
            ),
            "invariant_vertex_maximum_associator_residual": max(
                row["associator_commutator_residual"] for row in orbit_summaries
            ),
            "invariant_vertex_minimum_regional_eigenvalue": min(
                row["regional_minimum_eigenvalue"] for row in orbit_summaries
            ),
            "full_covariant_state_commutator_residual": full_covariant_commutator_residual,
            "full_covariant_state_minimum_eigenvalue": full_covariant_minimum_eigenvalue,
        },
        "decision": {
            "candidate_grown_from_nothing_recipes_agree": max(candidate_distances) < TOL,
            "all_symmetry_invariant_states_restrict_identically": regional_affine_rank == 0,
            "CST_kinematics_fixes_regional_evaluation_state": regional_affine_rank == 0,
            "one_positive_global_state_remains_boundary_data": regional_affine_rank > 0,
            "new_bulk_coupling_installed": False,
            "preferred_state_selected": False,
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
        "stopped_before_selecting_evaluation_state": True,
    }

    assert DIMENSION == 72
    assert len(data["matrices"]) == 60
    assert len(regional_basis) == 10
    assert len(hermitian_basis) == 10
    assert len(traceless_basis) == 9
    assert formula == "2 M_1(C) + 2 M_2(C)"
    assert [block["label"] for block in blocks] == [
        "M1-d8", "M1-d16", "M2-d8", "M2-d16"
    ]
    assert len(point_orbits) == 8
    assert alignment_classifier_matches_orbit_size
    assert gram_residual < TOL
    assert intersection_residual < TOL
    assert block_checks["center_equation_residual"] < TOL
    assert result["checks"]["central_projector_resolution_residual"] < TOL
    assert result["checks"]["candidate_maximum_projection_idempotence_residual"] < TOL
    assert result["checks"]["invariant_vertex_maximum_causal_residual"] < TOL
    assert result["checks"]["invariant_vertex_maximum_associator_residual"] < TOL
    assert result["checks"]["invariant_vertex_minimum_regional_eigenvalue"] > -TOL
    assert regional_affine_rank > 0
    assert regional_affine_rank == 1
    assert central_affine_rank == 1
    assert full_covariant_affine_rank == 9
    assert full_covariant_commutator_residual < TOL
    assert full_covariant_minimum_eigenvalue > 0.0
    assert class_restriction_residual < TOL
    assert one_parameter_formula_residual < TOL
    assert all(
        value is not None and abs(value - 1.0) < TOL
        for value in qubit_endpoint_distances.values()
    )

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
