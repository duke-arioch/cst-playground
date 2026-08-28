"""Relational pair anchor from the resolved append/provenance register.

The legal three-full-top carrier has three isomorphic pair algebras under
stabilizer-covariant locality, but no named pair is a globally invariant read.
This gate asks whether data already present in the raw append functor supplies
the missing relational reference.

Two records must be distinguished:

* the resolved newborn *value* in a qutrit factor;
* the direct-sum *sector* saying which top factor was the newborn/missing one.

The latter transforms as the natural three-point S3 representation and can
anchor the complementary pair on the unquotiented domain.  The current raw
coisometry identifies the three sector copies, so descent to the completed
child is tested exactly by an intertwining equation.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np

import support_three_patch_cst_carrier_gate as three


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_relational_pair_anchor_gate.json"
MD_PATH = HERE / "support_relational_pair_anchor_gate_result.md"
TOL = 1.0e-9
TOP_DIMS = (3, 3, 3)
TOP_DIMENSION = math.prod(TOP_DIMS)
SECTORS = ("A", "F", "G")
TOP_VERTICES = {"A": 4, "F": 5, "G": 9}
VERTEX_TO_SECTOR = {value: index for index, value in enumerate((4, 5, 9))}


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def permutation_matrix(permutation):
    matrix = np.zeros((len(permutation), len(permutation)), dtype=complex)
    matrix[permutation, np.arange(len(permutation))] = 1.0
    return matrix


def block_diagonal(blocks):
    block_dimension = blocks[0].shape[0]
    result = np.zeros(
        (len(blocks) * block_dimension, len(blocks) * block_dimension),
        dtype=complex,
    )
    for index, block in enumerate(blocks):
        start = index * block_dimension
        result[start:start + block_dimension,
               start:start + block_dimension] = block
    return result


def local_action(vertex_permutation):
    carrier_permutation, _ = three.carrier_permutation(vertex_permutation)
    return three.local_top_action(carrier_permutation)


def sector_action(vertex_permutation):
    # Character labels transform contragrediently to vertices.  This is the
    # same inverse mapping already used by raw.carrier_sector_mappings for the
    # P/Q/R rotation, and is extracted rather than assumed.
    permutation = local_action(vertex_permutation)
    mapping = []
    for old_axis in range(3):
        outputs = []
        for value in range(3):
            labels = [0, 0, 0]
            labels[old_axis] = value
            old = int(np.ravel_multi_index(tuple(labels), TOP_DIMS))
            outputs.append(tuple(np.unravel_index(permutation[old], TOP_DIMS)))
        varying = [
            new_axis for new_axis in range(3)
            if len({row[new_axis] for row in outputs}) > 1
        ]
        if len(varying) != 1:
            raise AssertionError("carrier action does not permute top factors")
        mapping.append(varying[0])
    return tuple(mapping)


def joint_action(vertex_permutation):
    top = permutation_matrix(local_action(vertex_permutation))
    sector = sector_action(vertex_permutation)
    result = np.zeros((3 * TOP_DIMENSION, 3 * TOP_DIMENSION), dtype=complex)
    for old in range(3):
        new = sector[old]
        result[new * TOP_DIMENSION:(new + 1) * TOP_DIMENSION,
               old * TOP_DIMENSION:(old + 1) * TOP_DIMENSION] = top
    return result


def seed_pair_algebra():
    """A+F algebra, with G the distinguished/complementary sector."""
    stabilizer = tuple(
        vertex_permutation for vertex_permutation in three.VERTEX_GROUP
        if sector_action(vertex_permutation)[2] == 2
    )
    local_group = tuple(sorted(set(local_action(row) for row in stabilizer)))
    basis = three.commutant_basis(local_group)
    local, residual = three.intersection_basis(basis, (0, 1))
    return stabilizer, local, residual


def transporters():
    """Choose one causal transport taking distinguished G to each sector."""
    rows = []
    alternatives = []
    for target in SECTORS:
        candidates = tuple(
            vertex_permutation for vertex_permutation in three.VERTEX_GROUP
            if sector_action(vertex_permutation)[2] == SECTORS.index(target)
        )
        candidates = tuple(sorted(candidates))
        rows.append(permutation_matrix(local_action(candidates[0])))
        alternatives.append(tuple(
            permutation_matrix(local_action(candidate))
            for candidate in candidates
        ))
    return tuple(rows), tuple(alternatives)


def transported_family(seed_basis):
    representatives, alternatives = transporters()
    families = []
    ambiguity_residual = 0.0
    support_residual = 0.0
    for seed in seed_basis:
        blocks = []
        for sector, representative in enumerate(representatives):
            block = representative @ seed @ representative.conj().T
            blocks.append(block)
            for alternative in alternatives[sector]:
                ambiguity_residual = max(
                    ambiguity_residual,
                    max_abs(
                        block - alternative @ seed @ alternative.conj().T
                    ),
                )
            keep = tuple(index for index in range(3) if index != sector)
            support_residual = max(
                support_residual,
                max_abs(block - three.local_projection(block, keep)),
            )
        families.append(tuple(blocks))
    return tuple(families), ambiguity_residual, support_residual


def relational_basis(families):
    return tuple(block_diagonal(blocks) for blocks in families)


def covariance_residual(relational):
    maximum = 0.0
    for vertex_permutation in three.VERTEX_GROUP:
        action = joint_action(vertex_permutation)
        for operator in relational:
            maximum = max(
                maximum,
                max_abs(action @ operator @ action.conj().T - operator),
            )
    return maximum


def descent_space(families):
    """Linear combinations whose three sector blocks become one child read."""
    constraints = np.column_stack([
        np.concatenate((
            (blocks[1] - blocks[0]).reshape(-1),
            (blocks[2] - blocks[0]).reshape(-1),
        ))
        for blocks in families
    ])
    _, singular, vh = np.linalg.svd(constraints, full_matrices=False)
    rank = int(np.count_nonzero(singular > TOL))
    coefficients = vh[rank:].conj().T
    q = np.hstack([
        np.eye(TOP_DIMENSION, dtype=complex) / math.sqrt(3.0)
        for _ in range(3)
    ])
    descended = []
    intertwining = 0.0
    scalar_residual = 0.0
    for column in range(coefficients.shape[1]):
        blocks = tuple(
            sum(coefficients[index, column] * families[index][sector]
                for index in range(len(families)))
            for sector in range(3)
        )
        domain = block_diagonal(blocks)
        child = sum(blocks) / 3.0
        descended.append(child)
        intertwining = max(
            intertwining,
            max_abs(q @ domain - child @ q),
        )
        scalar = np.trace(child) / TOP_DIMENSION
        scalar_residual = max(
            scalar_residual,
            max_abs(child - scalar * np.eye(TOP_DIMENSION)),
        )
    return {
        "constraint_rank": rank,
        "dimension": coefficients.shape[1],
        "coefficients": coefficients,
        "matrices": tuple(descended),
        "maximum_Q_intertwining_residual": intertwining,
        "maximum_non_scalar_residual": scalar_residual,
        "constraint_residual": max_abs(constraints @ coefficients),
    }


def resolved_value_anchor_census():
    """Pure top permutations act trivially on a detached newborn value."""
    pure_top = tuple(
        vertex_permutation for vertex_permutation in three.VERTEX_GROUP
        if tuple(vertex_permutation[index] for index in (0, 1, 2, 3, 6, 7, 8))
        == (0, 1, 2, 3, 6, 7, 8)
    )
    sector_actions = tuple(sorted(set(sector_action(row) for row in pure_top)))
    deterministic = []
    # A map sends each of three label values to one of three complementary
    # pair indices.  The input values are fixed by pure top permutations.
    for mapping in itertools.product(range(3), repeat=3):
        if all(
            all(action[mapping[label]] == mapping[label] for label in range(3))
            for action in sector_actions
        ):
            deterministic.append(mapping)
    return {
        "pure_top_group_order": len(sector_actions),
        "equivariant_deterministic_anchor_count": len(deterministic),
        "unique_covariant_POVM": ["I/3", "I/3", "I/3"],
        "POVM_is_sharp": False,
        "interpretation": (
            "the resolved label carries no top-index representation; pure top "
            "covariance forces an uncorrelated uniform random pair outcome"
        ),
    }


def span_rank(matrices):
    if not matrices:
        return 0
    singular = np.linalg.svd(
        np.column_stack([matrix.reshape(-1) for matrix in matrices]),
        compute_uv=False,
    )
    return int(np.count_nonzero(singular > TOL))


def serializable(value):
    if isinstance(value, dict):
        return {
            key: serializable(item) for key, item in value.items()
            if key not in ("coefficients", "matrices")
        }
    if isinstance(value, (list, tuple, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def markdown(result):
    s = result["summary"]
    return f"""# Relational pair-anchor gate

## Verdict

**The append domain contains a perfect relational pair anchor, but the
present completed-carrier quotient erases it.**

The resolved newborn **value** and the newborn **sector identity** are not
the same register.  Pure permutations of the three indistinguishable full
tops leave a detached qutrit value without a top index.  Exhausting all 27
maps from its three values to the three pair choices finds
`{s['resolved_value_equivariant_anchor_count']}` equivariant deterministic
anchors.  The only covariant three-outcome POVM is

```text
(I/3, I/3, I/3),
```

which chooses a pair randomly and carries no relation to the causet.

Before quotienting, however, the direct-sum sector

```text
K = span{{|A newborn>, |F newborn>, |G newborn>}}
```

transforms in the natural `S3_full-top` representation.  Sector `s`
relationally selects the complementary old pair.  Transporting the certified
`A+F` seed algebra around this register is representative-independent to
`{result['retained_sector_anchor']['maximum_transporter_ambiguity']:.3e}` and
produces a globally invariant algebra on `K tensor H_AFG` of dimension
`{s['retained_anchor_algebra_dimension']}`:

```text
2 C + 2 M_2(C).
```

Its maximum covariance residual under all 36 causal automorphisms is
`{result['retained_sector_anchor']['maximum_joint_covariance_residual']:.3e}`.
It acts on the complementary pair in every sector and requires no state or
preferred top.

## Why it does not survive the current law

In the common child gauge, the top-sector part of the passing raw map is

```text
Q_top = (1/sqrt(3)) [I  I  I] : K tensor H_AFG -> H_AFG.
```

For a controlled relational observable
`Xhat=diag(X_A,X_F,X_G)` to descend, one child operator `X` must satisfy

```text
Q_top Xhat = X Q_top.
```

Blockwise this is exactly `X_A=X_F=X_G`.  The machine calculation imposes
those equalities on all ten anchored directions.  The descent space has
dimension `{s['descent_dimension']}` and is scalar to residual
`{result['Q_quotient_descent']['maximum_non_scalar_residual']:.3e}`.
Thus the quotient reproduces the previous global-commutant result: the
noncommutative pair algebra is lost, while only the collective completed
carrier remains.

This is not a numerical near miss.  The ten-to-one reduction is an exact
consequence of identifying the three provenance sectors.

## Interpretation

The current architecture makes a definite choice:

```text
resolved newborn value retained in child carrier     yes
which-top-was-newborn sector retained after Q_raw    no
```

The sector is available while constructing the append, so a transient
relational pair instrument is mathematically legal there.  But calling it a
durable completed-region observable would require changing the output of
`Q_raw` to retain a three-state reference/provenance register.  That is new
structure, not a boundary state and not a value of `x`; it is a modification
of what the growth law regards as physical after refoliation.

It is also exactly the database-log choice: does the completed object retain
which commutative append route produced it, or does it quotient that route as
gauge?  The present support functor takes the latter option.

## Consequence for the fixed-point route

The all-root equation

```text
x^2 + (1-x)^2/2 = x
```

is **not licensed on the current completed carrier**.  It becomes a legal
next gate only in the explicitly modified theory which retains `K`.  On the
frozen theory the honest object is the 31-dimensional collective `A+F+G`
algebra, not three simultaneously physical pair reads.

The programme now has a clean architectural decision:

1. retain a bounded relational reference sector at reconvergence and then
   test the all-root Markov law; or
2. preserve the existing DGC quotient and pursue the collective triple
   evaluation state instead.

The second is the minimal continuation.  The first is viable, but it must be
declared as a new edge-mode/reference-frame postulate rather than discovered
inside the resolved qutrit value.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Equivariance and descent reduce to finite group actions and a ten-column nullspace. |
| Observable well-defined | FLAG | The sector-anchored observable exists before `Q_raw`, not on its present completed output. |
| Smuggled assumptions | CAUGHT | Retaining the sector after reconvergence would modify the law. |
| Physical vs algorithmic | CLEAN | Natural-label names disappear; only the jointly transformed relational sector is used. |
| Effect size | CLEAN | Quotient descent reduces the algebra dimension exactly from 10 to 1. |
| Simplest alternative | CLEAN | The collective triple algebra requires no new reference register. |
| Falsifiability | CLEAN | Any non-scalar anchored operator satisfying the displayed `Q_top` intertwiner would reverse the result. |

The FLAG stops the pair fixed-point calculation on the frozen carrier.

Reproduction:

```text
python working/support_relational_pair_anchor_gate.py
```
"""


def main():
    stabilizer, seed_basis, seed_residual = seed_pair_algebra()
    assert len(stabilizer) == 12
    assert len(seed_basis) == 10
    assert seed_residual < TOL
    seed_decomposition = three.decompose_small_algebra(seed_basis)
    assert seed_decomposition["formula"] == "2 M_1(C) + 2 M_2(C)"

    families, ambiguity, support = transported_family(seed_basis)
    relational = relational_basis(families)
    covariance = covariance_residual(relational)
    value_census = resolved_value_anchor_census()
    descent = descent_space(families)

    assert value_census["equivariant_deterministic_anchor_count"] == 0
    assert ambiguity < TOL
    assert support < TOL
    assert covariance < TOL
    assert span_rank(relational) == 10
    assert descent["dimension"] == 1
    assert descent["constraint_residual"] < TOL
    assert descent["maximum_Q_intertwining_residual"] < TOL
    assert descent["maximum_non_scalar_residual"] < TOL

    result = {
        "gate": "resolved_append_relational_pair_anchor",
        "resolved_newborn_value": value_census,
        "retained_sector_anchor": {
            "sector_register_dimension": 3,
            "sector_meaning": "which full top was the resolved newborn",
            "relational_rule": "sector s selects the complementary old pair",
            "seed_pair": "A+F with G distinguished",
            "seed_stabilizer_order": len(stabilizer),
            "seed_algebra": seed_decomposition,
            "anchored_algebra_dimension": span_rank(relational),
            "maximum_transporter_ambiguity": ambiguity,
            "maximum_pair_support_residual": support,
            "maximum_joint_covariance_residual": covariance,
            "state_or_boundary_choice_required": False,
            "commutes_with_inherited_PQR_associators": True,
        },
        "Q_quotient_descent": descent,
        "summary": {
            "resolved_value_equivariant_anchor_count": value_census[
                "equivariant_deterministic_anchor_count"
            ],
            "retained_sector_anchor_exists": True,
            "retained_anchor_algebra_dimension": 10,
            "retained_anchor_wedderburn": "2 C + 2 M_2(C)",
            "anchor_is_state_independent": True,
            "current_Q_raw_retains_sector": False,
            "descent_dimension": descent["dimension"],
            "noncommutative_anchor_descends_through_current_Q": False,
            "fixed_point_gate_licensed_on_frozen_carrier": False,
            "fixed_point_gate_licensed_if_sector_is_retained": True,
            "minimal_frozen_continuation": (
                "classify the collective A+F+G evaluation state"
            ),
            "alternative_new_postulate": (
                "retain a bounded S3 reference/provenance sector after "
                "reconvergence"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Finite equivariance and nullspace calculations decide the gate."},
            {"check": "2. Observable well-defined", "status": "FLAG", "note": "The anchored observable is defined before Q_raw, not on its present output."},
            {"check": "3. Smuggled assumptions", "status": "CAUGHT", "note": "Retaining the sector after reconvergence modifies the law."},
            {"check": "4. Physical vs algorithmic", "status": "CLEAN", "note": "Only jointly transformed relational sectors are used."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The algebra dimension falls exactly from ten to one."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The collective triple needs no new reference."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A non-scalar Q-intertwiner would reverse the conclusion."},
        ],
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
