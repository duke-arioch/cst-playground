"""Legal three-patch CST carrier and invariant-read locality gate.

Clone the certified full-top support once, producing a third maximal event G
above the same three middle events as A and F.  The gate checks the actual
past-closed support geometry, the mod-3 incidence carrier, all causal
automorphisms, and the inherited P/Q/R associator algebra.

It then separates two meanings of a regional observable:

* global invariant read: intersect a tensor-local algebra with the commutant
  of every automorphism of the unlabelled completed causet;
* covariant local net: intersect with only the stabilizer of that region and
  require the three resulting algebras to be carried into one another.

That distinction is load-bearing once three indistinguishable full tops are
present and must not be hidden inside an abstract A,F,G model.
"""

from __future__ import annotations

import collections
import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_commutant_wedderburn_gate as wedderburn


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_three_patch_cst_carrier_gate.json"
MD_PATH = HERE / "support_three_patch_cst_carrier_gate_result.md"
TOL = 1.0e-9
MOD = 3

AXES = ("A", "F", "G", "P", "Q", "R")
DIMS = (3, 3, 3, 2, 2, 2)
TRIANGLE = ((1, 1), (0, 1), (0, 0))
PAIR = ((0,), (1,))

# The old certified nine-event carrier plus one isomorphic full top G=9.
EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),       # A
    (1, 5), (2, 5), (3, 5),       # F
    (1, 6), (2, 6),               # P
    (2, 7), (3, 7),               # Q
    (3, 8), (1, 8),               # R
    (1, 9), (2, 9), (3, 9),       # G
)

EVENT_SUPPORTS = {
    "A": frozenset((0, 1, 2, 3, 4)),
    "F": frozenset((0, 1, 2, 3, 5)),
    "G": frozenset((0, 1, 2, 3, 9)),
    "P": frozenset((0, 1, 2, 6)),
    "Q": frozenset((0, 2, 3, 7)),
    "R": frozenset((0, 1, 3, 8)),
}


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def rank_mod(matrix):
    matrix = np.asarray(matrix, dtype=int).copy() % MOD
    row = 0
    for column in range(matrix.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, matrix.shape[0])
             if matrix[candidate, column] % MOD),
            None,
        )
        if pivot is None:
            continue
        matrix[[row, pivot]] = matrix[[pivot, row]]
        matrix[row] = (
            matrix[row]
            * pow(int(matrix[row, column]), -1, MOD)
        ) % MOD
        for other in range(matrix.shape[0]):
            if other != row and matrix[other, column] % MOD:
                matrix[other] = (
                    matrix[other]
                    - matrix[other, column] * matrix[row]
                ) % MOD
        row += 1
        if row == matrix.shape[0]:
            break
    return row


def incidence():
    matrix = np.zeros((10, len(EDGES)), dtype=int)
    for edge, (source, target) in enumerate(EDGES):
        matrix[source, edge] = -1
        matrix[target, edge] = 1
    return matrix % MOD


def cycle_basis():
    # Columns are ordered A(2), F(2), G(2), P, Q, R.
    cycles = np.zeros((len(EDGES), 9), dtype=int)
    paths = (
        ((0, 3), (1, 4)), ((1, 4), (2, 5)),
        ((0, 6), (1, 7)), ((1, 7), (2, 8)),
        ((0, 15), (1, 16)), ((1, 16), (2, 17)),
        ((0, 9), (1, 10)), ((1, 11), (2, 12)),
        ((2, 13), (0, 14)),
    )
    for column, (positive, negative) in enumerate(paths):
        cycles[list(positive), column] = 1
        cycles[list(negative), column] = -1
    return cycles % MOD


INCIDENCE = incidence()
CYCLES = cycle_basis()


def mod_inverse(matrix):
    matrix = np.asarray(matrix, dtype=int) % MOD
    size = matrix.shape[0]
    augmented = np.concatenate((matrix, np.eye(size, dtype=int)), axis=1)
    for column in range(size):
        pivot = next(row for row in range(column, size)
                     if augmented[row, column] % MOD)
        augmented[[column, pivot]] = augmented[[pivot, column]]
        augmented[column] = (
            augmented[column]
            * pow(int(augmented[column, column]), -1, MOD)
        ) % MOD
        for row in range(size):
            if row != column and augmented[row, column] % MOD:
                augmented[row] = (
                    augmented[row]
                    - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, size:] % MOD


def solve_cycle_coordinates(vector):
    augmented = np.concatenate(
        (CYCLES.copy(), np.asarray(vector, dtype=int).reshape(-1, 1)), axis=1
    ) % MOD
    pivot_rows = []
    row = 0
    for column in range(CYCLES.shape[1]):
        pivot = next(candidate for candidate in range(row, augmented.shape[0])
                     if augmented[candidate, column] % MOD)
        augmented[[row, pivot]] = augmented[[pivot, row]]
        augmented[row] = (
            augmented[row]
            * pow(int(augmented[row, column]), -1, MOD)
        ) % MOD
        for other in range(augmented.shape[0]):
            if other != row and augmented[other, column] % MOD:
                augmented[other] = (
                    augmented[other]
                    - augmented[other, column] * augmented[row]
                ) % MOD
        pivot_rows.append(row)
        row += 1
    coefficients = np.asarray(
        [augmented[pivot_rows[column], -1]
         for column in range(CYCLES.shape[1])],
        dtype=int,
    )
    if not np.array_equal((CYCLES @ coefficients) % MOD,
                          np.asarray(vector, dtype=int) % MOD):
        raise AssertionError("edge vector outside cycle span")
    return coefficients


def compose(left, right):
    """Permutation product left after right, represented old -> new."""
    return tuple(left[right[index]] for index in range(len(left)))


def generated_group(generators):
    identity = tuple(range(len(generators[0])))
    group = {identity}
    queue = collections.deque((identity,))
    while queue:
        current = queue.popleft()
        for generator in generators:
            candidate = compose(generator, current)
            if candidate not in group:
                group.add(candidate)
                queue.append(candidate)
    return tuple(sorted(group))


MIDDLE_ROTATION = (0, 2, 3, 1, 4, 5, 7, 8, 6, 9)
MIDDLE_REFLECTION = (0, 3, 2, 1, 4, 5, 7, 6, 8, 9)
TOP_ROTATION = (0, 1, 2, 3, 5, 9, 6, 7, 8, 4)
TOP_REFLECTION = (0, 1, 2, 3, 5, 4, 6, 7, 8, 9)
VERTEX_GROUP = generated_group((
    MIDDLE_ROTATION, MIDDLE_REFLECTION, TOP_ROTATION, TOP_REFLECTION,
))


def induced_cycle_action(vertex_permutation):
    edge_lookup = {edge: index for index, edge in enumerate(EDGES)}
    edge_action = np.zeros((len(EDGES), len(EDGES)), dtype=int)
    for old, (source, target) in enumerate(EDGES):
        mapped = (vertex_permutation[source], vertex_permutation[target])
        edge_action[edge_lookup[mapped], old] = 1
    return np.column_stack([
        solve_cycle_coordinates((edge_action @ CYCLES[:, column]) % MOD)
        for column in range(CYCLES.shape[1])
    ]) % MOD


def product_carrier():
    return tuple(tuple(a + f + g + p + q + r)
                 for a in TRIANGLE for f in TRIANGLE for g in TRIANGLE
                 for p in PAIR for q in PAIR for r in PAIR)


CARRIER = product_carrier()


def affine_covariance_shift(linear):
    carrier_set = set(CARRIER)
    transformed = [tuple((linear @ np.asarray(point)) % MOD)
                   for point in CARRIER]
    for target in CARRIER:
        shift = tuple((np.asarray(transformed[0]) - np.asarray(target)) % MOD)
        if all(tuple((np.asarray(point) - shift) % MOD) in carrier_set
               for point in transformed):
            return shift
    return None


def carrier_permutation(vertex_permutation):
    cycle_action = induced_cycle_action(vertex_permutation)
    character_action = mod_inverse(cycle_action) % MOD
    shift = affine_covariance_shift(character_action)
    if shift is None:
        raise AssertionError("carrier is not affinely covariant")
    lookup = {point: index for index, point in enumerate(CARRIER)}
    permutation = []
    for point in CARRIER:
        mapped = tuple(
            (character_action @ np.asarray(point, dtype=int)
             - np.asarray(shift, dtype=int)) % MOD
        )
        permutation.append(lookup[mapped])
    return tuple(permutation), tuple(int(value) for value in shift)


def support_coefficient(orientation):
    supports = (
        np.asarray((1, 0), dtype=int),
        np.asarray((0, 1), dtype=int),
        np.asarray((2, 2), dtype=int),
    )
    form = np.asarray(((0, orientation), (-orientation, 0)), dtype=int) % MOD
    coefficients = np.zeros((3, 3), dtype=int)
    for left in range(3):
        for right in range(3):
            coefficients[left, right] = int(
                -supports[left] @ form @ supports[right]
            ) % MOD
    return coefficients


def associator_exponents():
    rows = []
    for orientation in (1, 2):
        coefficients = support_coefficient(orientation)
        for left, right in ((3, 4), (4, 5), (5, 3)):
            left_support = left - 3
            right_support = right - 3
            rows.append([
                (int(coefficients[left_support, right_support])
                 * labels[left] * labels[right]) % MOD
                for labels in np.ndindex(DIMS)
            ])
    return np.asarray(rows, dtype=int)


ASSOCIATOR_EXPONENTS = associator_exponents()


def associator_span_is_normalized(permutation):
    inverse = np.argsort(permutation)
    conjugated = ASSOCIATOR_EXPONENTS[:, inverse]
    old_rank = rank_mod(ASSOCIATOR_EXPONENTS)
    return rank_mod(np.vstack((ASSOCIATOR_EXPONENTS, conjugated))) == old_rank


def associators_commute(permutation):
    inverse = np.argsort(permutation)
    return np.array_equal(
        ASSOCIATOR_EXPONENTS[:, inverse] % MOD,
        ASSOCIATOR_EXPONENTS % MOD,
    )


def region_vertices(names):
    return frozenset().union(*(EVENT_SUPPORTS[name] for name in names))


def is_past_closed(vertices):
    return all(target not in vertices or source in vertices
               for source, target in EDGES)


def graph_cycle_rank(vertices):
    edges = [edge for edge in EDGES
             if edge[0] in vertices and edge[1] in vertices]
    remaining = set(vertices)
    components = 0
    while remaining:
        components += 1
        stack = [remaining.pop()]
        while stack:
            vertex = stack.pop()
            neighbors = {
                right for left, right in edges if left == vertex
            } | {
                left for left, right in edges if right == vertex
            }
            for neighbor in neighbors & remaining:
                remaining.remove(neighbor)
                stack.append(neighbor)
    return len(edges) - len(vertices) + components


def local_top_action(permutation):
    """Restrict a 216-state carrier permutation to the A,F,G factor."""
    lookup = {labels: index for index, labels in enumerate(np.ndindex(DIMS))}
    top_lookup = {labels: index for index, labels in enumerate(np.ndindex((3, 3, 3)))}
    result = []
    for top_labels in np.ndindex((3, 3, 3)):
        images = set()
        for tail in np.ndindex((2, 2, 2)):
            old = lookup[top_labels + tail]
            new_labels = tuple(np.unravel_index(permutation[old], DIMS))
            images.add(new_labels[:3])
        if len(images) != 1:
            raise AssertionError("top action depends on P/Q/R spectator labels")
        result.append(top_lookup[images.pop()])
    return tuple(result)


def local_tail_action(permutation):
    """Verify and restrict the complementary P,Q,R carrier action."""
    lookup = {labels: index for index, labels in enumerate(np.ndindex(DIMS))}
    tail_lookup = {labels: index for index, labels in enumerate(np.ndindex((2, 2, 2)))}
    result = []
    for tail_labels in np.ndindex((2, 2, 2)):
        images = set()
        for top in np.ndindex((3, 3, 3)):
            old = lookup[top + tail_labels]
            new_labels = tuple(np.unravel_index(permutation[old], DIMS))
            images.add(new_labels[3:])
        if len(images) != 1:
            raise AssertionError("P/Q/R action depends on A/F/G labels")
        result.append(tail_lookup[images.pop()])
    return tuple(result)


def set_orbits(items, group, action):
    remaining = set(items)
    orbits = []
    while remaining:
        seed = min(remaining)
        orbit = {action(permutation, seed) for permutation in group}
        # The input is already a group, so one action sweep closes the orbit.
        remaining.difference_update(orbit)
        orbits.append(tuple(sorted(orbit)))
    return tuple(orbits)


def commutant_basis(group, dimension=27):
    pair_orbits = set_orbits(
        range(dimension * dimension), group,
        lambda permutation, encoded: (
            permutation[encoded // dimension] * dimension
            + permutation[encoded % dimension]
        ),
    )
    matrices = []
    for orbit in pair_orbits:
        matrix = np.zeros((dimension, dimension), dtype=complex)
        for encoded in orbit:
            left, right = divmod(encoded, dimension)
            matrix[left, right] = 1.0 / math.sqrt(len(orbit))
        matrices.append(matrix)
    return tuple(matrices)


def local_projection(matrix, keep_axes):
    dims = (3, 3, 3)
    keep = tuple(sorted(keep_axes))
    complement = tuple(index for index in range(3) if index not in keep)
    d_keep = math.prod(dims[index] for index in keep)
    d_complement = math.prod(dims[index] for index in complement)
    tensor = matrix.reshape(dims + dims)
    permutation = keep + complement + tuple(3 + index for index in keep) \
        + tuple(3 + index for index in complement)
    permuted = tensor.transpose(permutation).reshape(
        d_keep, d_complement, d_keep, d_complement
    )
    reduced = np.einsum("abcb->ac", permuted) / d_complement
    rebuilt = np.kron(reduced, np.eye(d_complement)).reshape(
        tuple(dims[index] for index in keep)
        + tuple(dims[index] for index in complement)
        + tuple(dims[index] for index in keep)
        + tuple(dims[index] for index in complement)
    )
    return rebuilt.transpose(tuple(np.argsort(permutation))).reshape(27, 27)


def intersection_basis(basis, keep_axes):
    residuals = np.column_stack([
        (matrix - local_projection(matrix, keep_axes)).reshape(-1)
        for matrix in basis
    ])
    _, singular, vh = np.linalg.svd(residuals, full_matrices=False)
    rank = int(np.count_nonzero(singular > TOL))
    coefficients = vh[rank:].conj().T
    matrices = tuple(
        sum(coefficients[index, column] * matrix
            for index, matrix in enumerate(basis))
        for column in range(coefficients.shape[1])
    )
    return matrices, max_abs(residuals @ coefficients)


def algebra_noncommutativity(matrices):
    maximum = 0.0
    for left_index, left in enumerate(matrices):
        for right in matrices[left_index + 1:]:
            maximum = max(maximum, max_abs(left @ right - right @ left))
    return maximum


def decompose_small_algebra(matrices):
    count = len(matrices)
    constants = np.zeros((count, count, count), dtype=complex)
    for left in range(count):
        for right in range(count):
            product = matrices[left] @ matrices[right]
            for output in range(count):
                constants[left, right, output] = np.vdot(
                    matrices[output], product
                )
    _, _, center_basis = wedderburn.center_nullspace(constants)
    _, _, eigenvectors, clusters, _ = wedderburn.generic_central_element(
        center_basis, matrices
    )
    sizes = []
    for cluster in clusters:
        algebra_rank, _, _ = wedderburn.restricted_algebra_rank(
            eigenvectors, cluster, matrices
        )
        sizes.append(int(round(math.sqrt(algebra_rank))))
    sizes.sort()
    counts = {size: sizes.count(size) for size in sorted(set(sizes))}
    formula = " + ".join(
        (f"M_{size}(C)" if multiplicity == 1
         else f"{multiplicity} M_{size}(C)")
        for size, multiplicity in counts.items()
    )
    return {
        "dimension": count,
        "center_dimension": len(clusters),
        "matrix_sizes": sizes,
        "formula": formula,
    }


def top_image(vertex_permutation, vertex):
    return vertex_permutation[vertex]


def serializable(value):
    if isinstance(value, dict):
        return {key: serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def markdown(result):
    s = result["summary"]
    pair_rows = "\n".join(
        f"| {row['pair']} | {row['events']} | {row['cycle_rank']} | "
        f"{row['global_invariant_dimension']} | "
        f"{row['stabilizer_covariant_dimension']} | "
        f"{row['stabilizer_wedderburn']} |"
        for row in result["pair_regions"]
    )
    return f"""# Legal three-patch CST carrier gate

## Verdict

**The geometric triangle exists, but it is not yet a triangle of globally
invariant quantum reads.**

The minimal extension is one event: add a third full top `G` above the same
three middle events as `A` and `F`.  This is a legal append to the certified
causet.  Its 10 vertices and 18 Hasse edges have cycle rank 9, and the nine
explicit incidence cycles are independent and closed over `Z3`.

The selected carrier

```text
TRIANGLE(A) x TRIANGLE(F) x TRIANGLE(G) x PAIR(P) x PAIR(Q) x PAIR(R)
```

has dimension 216.  It is closed under all {s['causal_group_order']} causal
automorphisms (`S3_middle x S3_full-top`).  The new `S3_full-top` factor
commutes exactly with the inherited six-generator `P/Q/R` associator phase
algebra; the middle reflections retain the same orientation behavior already
present in the certified two-top carrier.

| pair region | events | Hasse cycle rank | global-invariant algebra dim | stabilizer-local dim | stabilizer-local algebra |
|---|---:|---:|---:|---:|---|
{pair_rows}

Thus all three past-closed pair regions exist and are isomorphic, but the
present **global-commutant** rule makes every proper pair algebra scalar.
The reason is exact: a top permutation moves `A+F` to `A+G` or `F+G`; an
operator that is both supported on `A+F` and invariant under that move must
also be supported on their intersection, and transitivity reduces it to the
identity.  Extra associator constraints cannot restore operators already
removed by this symmetry.

The first orbit-closed full-top region is `A+F+G`.  Its globally invariant
algebra has dimension {s['triple_global_invariant_dimension']} and is
{('noncommutative' if s['triple_global_invariant_noncommutative'] else 'commutative')}.
The third top therefore moves the quantum read from a named pair to a
collective triple under the rules used in the earlier locality census.

## The locality fork

There is a second, mathematically standard reading.  A covariant local net
does not demand that an observable commute with transformations which move
its region; it demands covariance between the three regional algebras and
invariance only under each region's stabilizer.  On that definition every
pair recovers exactly

```text
2 C + 2 M_2(C)
```

with dimension 10, matching the old `A+F` result, and the full-top symmetry
maps the three copies into one another.  This branch really does support the
three pairwise `x` reads used by the abstract fixed-point calculation.

That branch is not free, however.  `A`, `F`, and `G` are labels of
indistinguishable events in the unlabelled causet.  A physical pair read must
therefore acquire a relational anchor—append provenance, an internal
observer record, or another covariant selector.  Merely retaining the names
would convert gauge labels into observables.

## What the “cycle” actually is

The pair-interaction graph on `A,F,G` is `K3`, with graph cycle rank 1.  But
the ordinary nerve of the three pair regions is a **filled 2-simplex**:
their triple intersection contains the common four-event causal base.
Consequently its first Betti number is 0.  The equation

```text
x^2 + (1-x)^2/2 = x
```

is therefore a consistency equation on the pair-interaction graph, not a
homological cycle theorem.  That distinction does not invalidate the
equation, but it prevents topology from being credited for a factorization
assumption.

## Decision

Do **not** apply the `x=1/3 or 1` selector as a CST result yet.  The legal
carrier passes incidence and associator compatibility, but the quantum-patch
premise forks:

```text
global gauge-invariant reads  -> pair triangle disappears; collective AFG survives
relationally anchored net     -> three 2C+2M2 pair algebras; fixed-point gate becomes legal
```

The next decisive test is a relational-anchor gate: determine whether the
already retained bounded newborn/provenance register selects a pair
covariantly without adding boundary-state data.  A pass licenses the
all-root Markov fixed-point test; a fail says the three-top object is
irreducibly collective and `x` was never a gauge-invariant pair coupling.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | One added event is the unique minimal clone of the certified full-top support. |
| Observable well-defined | FLAG/OPEN | Global invariant and stabilizer-covariant regional reads differ once a symmetry moves the region. |
| Smuggled assumptions | CAUGHT | Abstract names `A,F,G` cannot silently serve as physical anchors. |
| Physical vs algorithmic | CLEAN | Incidence ranks, group closure, algebra dimensions, and nerve faces are exact finite invariants. |
| Effect size | CLEAN | Pair algebra dimension changes from 10 to 1 between the two read definitions. |
| Simplest alternative | CLEAN | The collective triple algebra explains the data without imposing a pairwise fixed point. |
| Falsifiability | CLEAN | A derived relational selector must reproduce the three stabilizer-local algebras and their covariance. |

The observable-definition FLAG pauses the fixed-point claim; it does not
reject the legal three-top carrier.

Reproduction:

```text
python working/support_three_patch_cst_carrier_gate.py
```
"""


def main():
    assert len(VERTEX_GROUP) == 36
    assert rank_mod(INCIDENCE) == 9
    assert rank_mod(CYCLES) == 9
    assert not np.any((INCIDENCE @ CYCLES) % MOD)

    carrier_rows = []
    carrier_permutations = []
    local_permutations = []
    tail_permutations = []
    for vertex_permutation in VERTEX_GROUP:
        permutation, shift = carrier_permutation(vertex_permutation)
        assert sorted(permutation) == list(range(len(CARRIER)))
        carrier_permutations.append(permutation)
        top_action = local_top_action(permutation)
        tail_action = local_tail_action(permutation)
        local_permutations.append(top_action)
        tail_permutations.append(tail_action)
        for old, labels in enumerate(np.ndindex(DIMS)):
            top_index = int(np.ravel_multi_index(labels[:3], (3, 3, 3)))
            tail_index = int(np.ravel_multi_index(labels[3:], (2, 2, 2)))
            mapped = (
                tuple(np.unravel_index(top_action[top_index], (3, 3, 3)))
                + tuple(np.unravel_index(tail_action[tail_index], (2, 2, 2)))
            )
            assert int(np.ravel_multi_index(mapped, DIMS)) == permutation[old]
        carrier_rows.append({
            "vertex_permutation": vertex_permutation,
            "affine_shift": shift,
            "associator_span_normalized": associator_span_is_normalized(
                permutation
            ),
            "associators_commute": associators_commute(permutation),
        })
    assert len(set(carrier_permutations)) == 36
    assert len(set(local_permutations)) == 36
    top_only_rows = [
        row for row in carrier_rows
        if tuple(row["vertex_permutation"][index] for index in (0, 1, 2, 3, 6, 7, 8))
        == (0, 1, 2, 3, 6, 7, 8)
    ]
    assert len(top_only_rows) == 6
    assert all(row["associators_commute"] for row in top_only_rows)

    global_group = tuple(sorted(set(local_permutations)))
    global_basis = commutant_basis(global_group)

    top_vertices = {"A": 4, "F": 5, "G": 9}
    top_axes = {"A": 0, "F": 1, "G": 2}
    pair_rows = []
    pair_regions = (("A", "F"), ("A", "G"), ("F", "G"))
    for pair in pair_regions:
        vertices = region_vertices(pair)
        global_local, global_residual = intersection_basis(
            global_basis, tuple(top_axes[name] for name in pair)
        )
        stabilizer_vertices = tuple(
            vertex_permutation for vertex_permutation in VERTEX_GROUP
            if {top_image(vertex_permutation, top_vertices[name]) for name in pair}
            == {top_vertices[name] for name in pair}
        )
        stabilizer_local_group = tuple(sorted(set(
            local_top_action(carrier_permutation(row)[0])
            for row in stabilizer_vertices
        )))
        stabilizer_basis = commutant_basis(stabilizer_local_group)
        stabilizer_local, stabilizer_residual = intersection_basis(
            stabilizer_basis, tuple(top_axes[name] for name in pair)
        )
        decomposition = decompose_small_algebra(stabilizer_local)
        pair_rows.append({
            "pair": "+".join(pair),
            "event_vertices": sorted(vertices),
            "events": len(vertices),
            "cycle_rank": graph_cycle_rank(vertices),
            "past_closed": is_past_closed(vertices),
            "global_invariant_dimension": len(global_local),
            "global_invariant_noncommutativity": algebra_noncommutativity(
                global_local
            ),
            "global_intersection_residual": global_residual,
            "stabilizer_order": len(stabilizer_local_group),
            "stabilizer_covariant_dimension": len(stabilizer_local),
            "stabilizer_covariant_noncommutativity": algebra_noncommutativity(
                stabilizer_local
            ),
            "stabilizer_intersection_residual": stabilizer_residual,
            "stabilizer_wedderburn": decomposition["formula"],
            "stabilizer_decomposition": decomposition,
        })

    subset_rows = []
    for count in range(4):
        for subset in itertools.combinations(range(3), count):
            local, residual = intersection_basis(global_basis, subset)
            subset_rows.append({
                "axes": [AXES[index] for index in subset],
                "dimension": len(local),
                "noncommutativity": algebra_noncommutativity(local),
                "intersection_residual": residual,
            })
    triple = next(row for row in subset_rows if len(row["axes"]) == 3)

    patches = {
        "AF": region_vertices(("A", "F")),
        "AG": region_vertices(("A", "G")),
        "FG": region_vertices(("F", "G")),
    }
    nerve_faces = []
    patch_names = tuple(patches)
    for count in range(1, 4):
        for names in itertools.combinations(patch_names, count):
            intersection = set.intersection(*(set(patches[name]) for name in names))
            if intersection:
                nerve_faces.append({
                    "patches": names,
                    "intersection_vertices": sorted(intersection),
                })

    assert all(row["past_closed"] for row in pair_rows)
    assert all(row["cycle_rank"] == 4 for row in pair_rows)
    assert all(row["global_invariant_dimension"] == 1 for row in pair_rows)
    assert all(row["global_invariant_noncommutativity"] < TOL
               for row in pair_rows)
    assert all(row["stabilizer_covariant_dimension"] == 10
               for row in pair_rows)
    assert all(row["stabilizer_wedderburn"] == "2 M_1(C) + 2 M_2(C)"
               for row in pair_rows)
    assert all(row["stabilizer_covariant_noncommutativity"] > TOL
               for row in pair_rows)
    assert triple["noncommutativity"] > TOL
    assert len(nerve_faces) == 7

    result = {
        "gate": "legal_three_patch_cst_carrier",
        "construction": {
            "vertices": 10,
            "hasse_edges": len(EDGES),
            "graph_cycle_rank": len(EDGES) - 10 + 1,
            "incidence_rank_mod_3": rank_mod(INCIDENCE),
            "cycle_basis_rank_mod_3": rank_mod(CYCLES),
            "incidence_cycle_residual_mod_3": int(
                np.max((INCIDENCE @ CYCLES) % MOD)
            ),
            "carrier_dimension": len(CARRIER),
            "carrier_factorization": (
                "TRIANGLE(A)xTRIANGLE(F)xTRIANGLE(G)x"
                "PAIR(P)xPAIR(Q)xPAIR(R)"
            ),
            "causal_group_order": len(VERTEX_GROUP),
            "distinct_carrier_actions": len(set(carrier_permutations)),
            "carrier_actions_factor_across_top_and_PQR": True,
            "causal_actions_normalizing_associator_span": sum(
                row["associator_span_normalized"] for row in carrier_rows
            ),
            "all_new_full_top_actions_normalize_associator_span": all(
                row["associator_span_normalized"] for row in top_only_rows
            ),
            "all_new_full_top_actions_commute_with_associators": all(
                row["associators_commute"] for row in top_only_rows
            ),
        },
        "pair_regions": pair_rows,
        "global_invariant_top_region_census": subset_rows,
        "overlap_geometry": {
            "pair_interaction_graph": "K3",
            "pair_interaction_graph_cycle_rank": 1,
            "nerve_faces": nerve_faces,
            "cech_nerve": "filled 2-simplex",
            "cech_nerve_betti_1": 0,
        },
        "summary": {
            "causal_group_order": len(VERTEX_GROUP),
            "legal_minimal_extension": True,
            "incidence_and_inherited_associator_compatibility_pass": True,
            "new_top_symmetry_associator_commutation_pass": True,
            "all_causal_actions_normalize_named_associator_span": False,
            "geometric_pair_graph_is_triangle": True,
            "cech_nerve_has_unfilled_one_cycle": False,
            "global_invariant_pair_quantum_cycle": False,
            "stabilizer_covariant_pair_quantum_cycle": True,
            "pair_global_invariant_dimension": 1,
            "pair_stabilizer_covariant_dimension": 10,
            "pair_stabilizer_wedderburn": "2 C + 2 M_2(C)",
            "triple_global_invariant_dimension": triple["dimension"],
            "triple_global_invariant_noncommutative": (
                triple["noncommutativity"] > TOL
            ),
            "fixed_point_gate_licensed": False,
            "blocking_question": (
                "derive a relational pair anchor from bounded append provenance "
                "before treating the stabilizer-local x reads as observables"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The extension adds one isomorphic maximal event."},
            {"check": "2. Observable well-defined", "status": "FLAG/OPEN", "note": "Global-invariant and stabilizer-covariant reads disagree."},
            {"check": "3. Smuggled assumptions", "status": "CAUGHT", "note": "A,F,G labels are not physical anchors in an unlabelled causet."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Exact finite incidence, group, algebra, and nerve invariants are reported."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The pair algebra changes from dimension 10 to 1."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "A collective triple read requires no pair fixed point."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A derived relational selector must recover three covariant pair algebras."},
        ],
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
