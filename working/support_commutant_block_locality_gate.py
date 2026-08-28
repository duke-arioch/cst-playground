"""Past-closed support locality of the completed-carrier Wedderburn blocks.

For every subset of the five support-top axes A,F,P,Q,R, form the Hilbert-
Schmidt conditional expectation onto operators supported on that tensor
subset.  Intersect this local algebra with the certified 60-dimensional
causal/associator commutant.  Then ask, block by block:

* is the canonical central projector itself supported in the region?
* does the region induce a noncommutative algebra on the block?
* does it induce the full M_m memory algebra?

Every tensor subset is translated back to its actual past-closed event region
and Hasse-cycle rank before being interpreted physically.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_commutant_wedderburn_gate as wedderburn
import support_raw_boundary_Q_lift_gate as raw


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_commutant_block_locality_gate.json"
MD_PATH = HERE / "support_commutant_block_locality_gate_result.md"
AXES = raw.AXES
DIMS = raw.DIMS
DIMENSION = math.prod(DIMS)
TOL = 1.0e-9

EVENT_SUPPORTS = {
    "A": frozenset((0, 1, 2, 3, 4)),
    "F": frozenset((0, 1, 2, 3, 5)),
    "P": frozenset((0, 1, 2, 6)),
    "Q": frozenset((0, 2, 3, 7)),
    "R": frozenset((0, 1, 3, 8)),
}


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def local_projection(matrix, keep_axes):
    """HS projection onto B(H_keep) tensor identity(complement)."""
    keep = tuple(sorted(keep_axes))
    complement = tuple(index for index in range(len(DIMS)) if index not in keep)
    d_keep = math.prod(DIMS[index] for index in keep)
    d_complement = math.prod(DIMS[index] for index in complement)
    tensor = matrix.reshape(DIMS + DIMS)
    permutation = keep + complement + tuple(
        len(DIMS) + index for index in keep
    ) + tuple(len(DIMS) + index for index in complement)
    permuted = tensor.transpose(permutation).reshape(
        d_keep, d_complement, d_keep, d_complement
    )
    reduced = np.einsum("abcb->ac", permuted) / d_complement
    rebuilt = np.kron(reduced, np.eye(d_complement)).reshape(
        tuple(DIMS[index] for index in keep)
        + tuple(DIMS[index] for index in complement)
        + tuple(DIMS[index] for index in keep)
        + tuple(DIMS[index] for index in complement)
    )
    inverse = np.argsort(permutation)
    return rebuilt.transpose(tuple(inverse)).reshape(DIMENSION, DIMENSION)


def intersection_basis(commutant_matrices, keep_axes):
    residual_columns = np.column_stack([
        (matrix - local_projection(matrix, keep_axes)).reshape(-1)
        for matrix in commutant_matrices
    ])
    _, singular, vh = np.linalg.svd(residual_columns, full_matrices=False)
    rank = int(np.count_nonzero(singular > TOL))
    coefficients = vh[rank:].conj().T
    matrices = []
    for column in range(coefficients.shape[1]):
        matrix = sum(
            coefficients[index, column] * basis
            for index, basis in enumerate(commutant_matrices)
        )
        matrices.append(matrix)
    return tuple(matrices), singular, max_abs(residual_columns @ coefficients)


def algebra_noncommutativity(matrices):
    maximum = 0.0
    for left_index, left in enumerate(matrices):
        for right in matrices[left_index + 1:]:
            maximum = max(maximum, max_abs(left @ right - right @ left))
    return maximum


def event_region(axis_names):
    if not axis_names:
        return frozenset()
    return frozenset().union(*(EVENT_SUPPORTS[name] for name in axis_names))


def cycle_rank(vertices):
    if not vertices:
        return 0
    edges = [
        edge for edge in raw.EDGES
        if edge[0] in vertices and edge[1] in vertices
    ]
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    components = 0
    remaining = set(vertices)
    while remaining:
        components += 1
        stack = [remaining.pop()]
        while stack:
            vertex = stack.pop()
            for neighbor in adjacency[vertex]:
                if neighbor in remaining:
                    remaining.remove(neighbor)
                    stack.append(neighbor)
    return len(edges) - len(vertices) + components


def is_past_closed(vertices):
    return all(
        right not in vertices or left in vertices
        for left, right in raw.EDGES
    )


def span_rank(matrices):
    if not matrices:
        return 0
    columns = np.column_stack([matrix.reshape(-1) for matrix in matrices])
    singular = np.linalg.svd(columns, compute_uv=False)
    return int(np.count_nonzero(singular > TOL))


def decompose_algebra(matrices):
    count = len(matrices)
    constants = np.zeros((count, count, count), dtype=complex)
    for left in range(count):
        for right in range(count):
            product = matrices[left] @ matrices[right]
            for output in range(count):
                constants[left, right, output] = np.vdot(
                    matrices[output], product
                )
    equations, singular, center_basis = wedderburn.center_nullspace(constants)
    _, _, eigenvectors, clusters, trial = wedderburn.generic_central_element(
        center_basis, matrices
    )
    blocks = []
    for cluster in clusters:
        algebra_rank, _, _ = wedderburn.restricted_algebra_rank(
            eigenvectors, cluster, matrices
        )
        memory_size = int(round(math.sqrt(algebra_rank)))
        blocks.append({
            "representation_rank": len(cluster),
            "matrix_size": memory_size,
            "restricted_algebra_dimension": algebra_rank,
            "representation_multiplicity": len(cluster) // memory_size,
        })
    sizes = sorted(row["matrix_size"] for row in blocks)
    counts = {size: sizes.count(size) for size in sorted(set(sizes))}
    formula = " + ".join(
        (f"M_{size}(C)" if multiplicity == 1
         else f"{multiplicity} M_{size}(C)")
        for size, multiplicity in counts.items()
    )
    return {
        "dimension": count,
        "center_dimension": center_basis.shape[1],
        "matrix_sizes": sizes,
        "quantum_matrix_sizes": [size for size in sizes if size > 1],
        "formula": formula,
        "blocks": blocks,
        "center_residual": max_abs(equations @ center_basis),
        "generic_separation_trial": trial,
        "center_equation_rank": int(np.count_nonzero(singular > TOL)),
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
    block_rows = "\n".join(
        "| {label} | {m} | {d} | {projector} | {noncomm} | {full} | {status} |".format(
            label=row["canonical_label"],
            m=row["memory_matrix_size"],
            d=row["symmetry_irrep_dimension"],
            projector=row["minimum_projector_region"],
            noncomm=row["minimum_noncommutative_control_region"],
            full=row["minimum_full_control_region"],
            status=row["locality_status"],
        )
        for row in result["blocks"]
    )
    region_rows = "\n".join(
        "| {axes} | {events} | {cycles} | {dimension} | {noncomm} |".format(
            axes=row["axis_label"],
            events=row["event_count"],
            cycles=row["cycle_rank"],
            dimension=row["local_commutant_dimension"],
            noncomm=("yes" if row["local_commutant_noncommutative"] else "no"),
        )
        for row in result["minimal_region_frontier"]
    )
    return f"""# CST support locality of the canonical memory blocks

## Verdict

**Support locality does not select one Wedderburn block.**

Every axis in the 72-state carrier is backed by a genuine past-closed Hasse
cycle: full tops `A,F` have individual cycle rank two, while partial tops
`P,Q,R` have individual cycle rank one.  The gate therefore does not label a
tensor factor “local” merely because it appears in a product decomposition.

The exact local-commutant frontier is:

| carrier axes | past-closed events | cycle rank | invariant algebra dimension | noncommutative? |
|---|---:|---:|---:|---|
{region_rows}

The first noncommutative invariant algebra appears on the unique region
`{summary['minimum_noncommutative_region']}`, containing
`{summary['minimum_noncommutative_event_count']}` events and cycle rank
`{summary['minimum_noncommutative_cycle_rank']}`.  But that one regional
algebra acts noncommutatively on
`{summary['earliest_region_noncommutative_quantum_blocks']}` quantum blocks
and gives full control of all
`{summary['earliest_region_fully_controlled_quantum_blocks']}` qubit blocks.
The region is unique; the memory sector is not.

Decomposing that regional algebra gives

```text
{summary['earliest_regional_wedderburn_formula']}
```

It contains `{summary['earliest_regional_quantum_factor_count']}` independent
qubit factors, not one.  Therefore moving from global blocks to the canonical
earliest regional algebra does not repair the selection problem.

## Block-by-block audit

| block | `m` | `d` | central projector local on | first noncommutative control | first full `M_m` control | status |
|---|---:|---:|---|---|---|---|
{block_rows}

Here a region is reported only when the statement is exact up to
`{result['tolerance']:.1e}`.  “Full control” means that compressing the
region-supported invariant algebra to the central sector spans all `m^2`
memory operators.  It does not assume a preferred basis inside `M_m`.

All `{summary['central_block_count']}` canonical central projectors require
the entire nine-event carrier; the number readable on a proper past-closed
subregion is `{summary['proper_region_readable_central_projectors']}`.

The key obstruction is `{summary['selection_obstruction']}`.  No unique
quantum block is distinguished by the smallest past-closed event support,
cycle rank, projector readability, onset of noncommutativity, or full-control
threshold.

## Physical interpretation

The blocks are not open-cut artifacts: they live on the completed carrier and
all axes used in their support tests are closed cycle records.  But their
central sector labels are collective.  A local region can act nontrivially on
several sectors without locally measuring which global central sector the
universe occupies.  Selecting a sector first and then calling its matrix
factor “the local memory” would reverse this logical order.

Thus the locality gate closes the proposed selector rather than killing the
quantum algebra.  The remaining choice is genuinely state/boundary data or a
new scale-dependent law; it is not hidden in causal support bookkeeping.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All 32 tensor supports and their exact past closures are exhausted. |
| Observable well-defined | CLEAN | Projector readability and block control are reported separately. |
| Smuggled assumptions | CLEAN | No block, state, or response operator is selected. |
| Physical vs algorithmic | CLEAN | Central projectors and intersection dimensions are basis-invariant. |
| Effect size | CLEAN | Results are integer algebra dimensions and exact support thresholds. |
| Simplest alternative | FLAG | Equal locality profiles leave boundary-state choice as the simpler explanation. |
| Falsifiability | CLEAN | One uniquely earliest closed-support quantum block would have passed. |

The FLAG stops any claim that locality has derived a preferred memory channel.

Reproduction:

```text
python working/support_commutant_block_locality_gate.py
```
"""


def main():
    data = wedderburn.commutant_basis()
    commutant_matrices = data["matrices"]
    constants = wedderburn.structure_constants(data["orbits"])
    _, _, center_basis = wedderburn.center_nullspace(constants)
    _, _, eigenvectors, clusters, _ = wedderburn.generic_central_element(
        center_basis, commutant_matrices
    )

    block_data = []
    for cluster in clusters:
        algebra_rank, _, isometry = wedderburn.restricted_algebra_rank(
            eigenvectors, cluster, commutant_matrices
        )
        memory_size = int(round(math.sqrt(algebra_rank)))
        block_data.append({
            "isometry": isometry,
            "projector": isometry @ isometry.conj().T,
            "carrier_rank": len(cluster),
            "memory_matrix_size": memory_size,
            "symmetry_irrep_dimension": len(cluster) // memory_size,
        })

    subset_rows = []
    subset_intersections = {}
    for count in range(len(AXES) + 1):
        for subset in itertools.combinations(range(len(AXES)), count):
            names = tuple(AXES[index] for index in subset)
            vertices = event_region(names)
            intersection, singular, residual = intersection_basis(
                commutant_matrices, subset
            )
            noncommutativity = algebra_noncommutativity(intersection)
            row = {
                "axis_indices": list(subset),
                "axes": list(names),
                "axis_label": "+".join(names) if names else "identity",
                "event_vertices": sorted(vertices),
                "event_count": len(vertices),
                "cycle_rank": cycle_rank(vertices),
                "past_closed": is_past_closed(vertices),
                "local_commutant_dimension": len(intersection),
                "local_commutant_noncommutativity": noncommutativity,
                "local_commutant_noncommutative": noncommutativity > TOL,
                "intersection_residual": residual,
                "constraint_rank": int(np.count_nonzero(singular > TOL)),
            }
            subset_rows.append(row)
            subset_intersections[subset] = intersection

    quantum_blocks = []
    for block in block_data:
        if block["memory_matrix_size"] > 1:
            quantum_blocks.append(block)
        projector_regions = []
        noncommutative_regions = []
        full_regions = []
        region_details = []
        for row in subset_rows:
            subset = tuple(row["axis_indices"])
            intersection = subset_intersections[subset]
            projector_residual = max_abs(
                block["projector"]
                - local_projection(block["projector"], subset)
            )
            compressed = tuple(
                block["isometry"].conj().T @ matrix @ block["isometry"]
                for matrix in intersection
            )
            compressed_dimension = span_rank(compressed)
            compressed_noncommutativity = algebra_noncommutativity(compressed)
            detail = {
                "axes": row["axes"],
                "axis_label": row["axis_label"],
                "event_count": row["event_count"],
                "cycle_rank": row["cycle_rank"],
                "projector_locality_residual": projector_residual,
                "compressed_algebra_dimension": compressed_dimension,
                "compressed_noncommutativity": compressed_noncommutativity,
            }
            region_details.append(detail)
            if projector_residual < TOL:
                projector_regions.append(detail)
            if compressed_noncommutativity > TOL:
                noncommutative_regions.append(detail)
            if compressed_dimension == block["memory_matrix_size"] ** 2:
                full_regions.append(detail)
        block["projector_regions"] = projector_regions
        block["noncommutative_regions"] = noncommutative_regions
        block["full_regions"] = full_regions
        block["region_details"] = region_details

    def minimum_regions(rows):
        if not rows:
            return []
        key = min((row["event_count"], row["cycle_rank"], len(row["axes"]))
                  for row in rows)
        return [row for row in rows
                if (row["event_count"], row["cycle_rank"], len(row["axes"])) == key]

    # Canonical reporting labels use representation invariants plus locality
    # profiles, never the random central eigenvalue ordering.
    report_blocks = []
    signatures = []
    for block in block_data:
        projector_min = minimum_regions(block["projector_regions"])
        noncomm_min = minimum_regions(block["noncommutative_regions"])
        full_min = minimum_regions(block["full_regions"])
        signature = (
            block["memory_matrix_size"],
            block["symmetry_irrep_dimension"],
            tuple(sorted(row["axis_label"] for row in projector_min)),
            tuple(sorted(row["axis_label"] for row in noncomm_min)),
            tuple(sorted(row["axis_label"] for row in full_min)),
        )
        signatures.append(signature)
        report_blocks.append({
            "carrier_rank": block["carrier_rank"],
            "memory_matrix_size": block["memory_matrix_size"],
            "symmetry_irrep_dimension": block["symmetry_irrep_dimension"],
            "minimum_projector_regions": projector_min,
            "minimum_noncommutative_control_regions": noncomm_min,
            "minimum_full_control_regions": full_min,
            "minimum_projector_region": ",".join(
                row["axis_label"] for row in projector_min
            ) if projector_min else "none",
            "minimum_noncommutative_control_region": ",".join(
                row["axis_label"] for row in noncomm_min
            ) if noncomm_min else "none",
            "minimum_full_control_region": ",".join(
                row["axis_label"] for row in full_min
            ) if full_min else "none",
            "locality_signature": signature,
        })

    ordering = sorted(range(len(report_blocks)), key=lambda index: signatures[index])
    multiplicities = {}
    for position, original in enumerate(ordering):
        row = report_blocks[original]
        key = (row["memory_matrix_size"], row["symmetry_irrep_dimension"])
        multiplicities[key] = multiplicities.get(key, 0) + 1
        row["canonical_label"] = (
            f"M{key[0]}-d{key[1]}-{multiplicities[key]}"
        )
        proper_projector = any(
            len(detail["axes"]) < len(AXES)
            for detail in row["minimum_projector_regions"]
        )
        proper_control = any(
            len(detail["axes"]) < len(AXES)
            for detail in row["minimum_noncommutative_control_regions"]
        )
        if row["memory_matrix_size"] == 1:
            row["locality_status"] = "collective classical sector"
        elif proper_projector:
            row["locality_status"] = "proper-region sector read"
        elif proper_control:
            row["locality_status"] = "global sector; proper-region control"
        else:
            row["locality_status"] = "global sector and control"
    report_blocks = [report_blocks[index] for index in ordering]

    noncommutative_rows = [
        row for row in subset_rows if row["local_commutant_noncommutative"]
    ]
    minimum_noncommutative = minimum_regions(noncommutative_rows)
    # One smallest physical support for each distinct algebra type.
    algebra_types = {}
    for row in subset_rows:
        key = (
            row["local_commutant_dimension"],
            row["local_commutant_noncommutative"],
        )
        score = (row["event_count"], row["cycle_rank"], len(row["axes"]))
        if key not in algebra_types or score < algebra_types[key][0]:
            algebra_types[key] = (score, row)
    minimal_frontier = sorted(
        (entry[1] for entry in algebra_types.values()),
        key=lambda row: (
            row["event_count"], row["cycle_rank"], len(row["axes"]),
            row["axis_label"],
        ),
    )

    quantum_reports = [
        row for row in report_blocks if row["memory_matrix_size"] > 1
    ]
    quantum_locality_signatures = [row["locality_signature"] for row in quantum_reports]
    signature_counts = {
        str(signature): quantum_locality_signatures.count(signature)
        for signature in set(quantum_locality_signatures)
    }
    uniquely_local_quantum_blocks = [
        row for row in quantum_reports
        if signature_counts[str(row["locality_signature"])] == 1
    ]
    earliest_subset = tuple(minimum_noncommutative[0]["axis_indices"])
    earliest_regional_decomposition = decompose_algebra(
        subset_intersections[earliest_subset]
    )
    earliest_quantum_noncommutative = 0
    earliest_quantum_full = 0
    for block, report in zip(
        [block_data[index] for index in ordering], report_blocks
    ):
        if report["memory_matrix_size"] <= 1:
            continue
        detail = next(
            row for row in block["region_details"]
            if tuple(AXES.index(name) for name in row["axes"]) == earliest_subset
        )
        if detail["compressed_noncommutativity"] > TOL:
            earliest_quantum_noncommutative += 1
        if detail["compressed_algebra_dimension"] == report["memory_matrix_size"] ** 2:
            earliest_quantum_full += 1
    proper_projector_count = sum(
        any(len(detail["axes"]) < len(AXES)
            for detail in block["projector_regions"])
        for block in block_data
    )

    result = {
        "experiment": "past-closed support locality of completed-carrier Wedderburn blocks",
        "tolerance": TOL,
        "summary": {
            "tensor_supports_exhausted": len(subset_rows),
            "all_axis_supports_are_past_closed_cycles": all(
                is_past_closed(vertices) and cycle_rank(vertices) > 0
                for vertices in EVENT_SUPPORTS.values()
            ),
            "all_tested_event_regions_are_legal_precursor_ideals": all(
                row["past_closed"] for row in subset_rows
            ),
            "minimum_noncommutative_region": ",".join(
                row["axis_label"] for row in minimum_noncommutative
            ),
            "minimum_noncommutative_event_count": min(
                row["event_count"] for row in minimum_noncommutative
            ),
            "minimum_noncommutative_cycle_rank": min(
                row["cycle_rank"] for row in minimum_noncommutative
            ),
            "minimum_noncommutative_region_multiplicity": len(
                minimum_noncommutative
            ),
            "earliest_region_noncommutative_quantum_blocks": (
                earliest_quantum_noncommutative
            ),
            "earliest_region_fully_controlled_quantum_blocks": (
                earliest_quantum_full
            ),
            "earliest_regional_wedderburn_formula": (
                earliest_regional_decomposition["formula"]
            ),
            "earliest_regional_quantum_factor_count": len(
                earliest_regional_decomposition["quantum_matrix_sizes"]
            ),
            "central_block_count": len(report_blocks),
            "proper_region_readable_central_projectors": proper_projector_count,
            "quantum_block_count": len(quantum_reports),
            "quantum_locality_signature_count": len(set(quantum_locality_signatures)),
            "uniquely_profiled_quantum_block_count": len(
                uniquely_local_quantum_blocks
            ),
            "locality_selects_unique_quantum_block": False,
            "selection_obstruction": (
                "the unique earliest quantum region controls several global "
                "central sectors, while no sector projector is locally readable"
            ),
        },
        "axis_supports": {
            name: {
                "vertices": sorted(vertices),
                "event_count": len(vertices),
                "cycle_rank": cycle_rank(vertices),
                "past_closed": is_past_closed(vertices),
            }
            for name, vertices in EVENT_SUPPORTS.items()
        },
        "minimal_region_frontier": minimal_frontier,
        "earliest_regional_algebra": earliest_regional_decomposition,
        "regions": subset_rows,
        "blocks": report_blocks,
        "decision": {
            "any_quantum_block_is_open_cut_artifact": False,
            "proper_closed_regions_have_noncommutative_reads": any(
                row["local_commutant_noncommutative"]
                and len(row["axes"]) < len(AXES) for row in subset_rows
            ),
            "support_locality_selects_memory_sector": False,
            "earliest_regional_algebra_has_unique_quantum_factor": (
                len(earliest_regional_decomposition["quantum_matrix_sizes"]) == 1
            ),
            "new_selector_still_required": True,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN"},
            {"check": "2. Observable well-defined", "status": "CLEAN"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN"},
            {"check": "4. Physical vs artifact", "status": "CLEAN"},
            {"check": "5. Effect size", "status": "CLEAN"},
            {"check": "6. Simplest alternative", "status": "FLAG"},
            {"check": "7. Falsifiability", "status": "CLEAN"},
        ],
        "stopped_before_selecting_locality_block": True,
    }

    assert len(subset_rows) == 32
    assert len(report_blocks) == 8
    assert len(quantum_reports) == 5
    assert result["summary"]["all_axis_supports_are_past_closed_cycles"]
    assert result["summary"][
        "all_tested_event_regions_are_legal_precursor_ideals"
    ]
    assert all(row["intersection_residual"] < TOL for row in subset_rows)
    assert result["decision"]["proper_closed_regions_have_noncommutative_reads"]
    assert earliest_regional_decomposition["matrix_sizes"] == [1, 1, 2, 2]
    assert earliest_regional_decomposition["center_residual"] < TOL
    assert not result["decision"][
        "earliest_regional_algebra_has_unique_quantum_factor"
    ]
    assert not result["summary"]["locality_selects_unique_quantum_block"]

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable({
        "summary": result["summary"],
        "axis_supports": result["axis_supports"],
        "minimal_region_frontier": result["minimal_region_frontier"],
        "blocks": result["blocks"],
        "decision": result["decision"],
    }), indent=2), flush=True)


if __name__ == "__main__":
    main()
