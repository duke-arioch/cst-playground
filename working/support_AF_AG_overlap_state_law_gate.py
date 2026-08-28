"""Shared-record overlap gate distinguishing state data from an append law.

Glue two earliest relational regions along one full-top record:

    A+F     and     A+G.

Each pair has the same alignment coordinate x.  A general positive global
state on (A,F,G) need not make F and G conditionally independent given A.
Repeated use of the one-pair Markov append kernel does.  The induced

    y = Pr(F=G)

therefore distinguishes the two hypotheses without selecting x by hand.

The stronger triangle closure F+G is reported separately; it is not silently
included in the two-patch premise.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_AF_AG_overlap_state_law_gate.json"
MD_PATH = HERE / "support_AF_AG_overlap_state_law_gate_result.md"
LABELS = tuple(range(3))
TRIPLES = tuple(itertools.product(LABELS, repeat=3))
TRIPLE_INDEX = {triple: index for index, triple in enumerate(TRIPLES)}
TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def common_label_action(permutation, triple):
    return tuple(permutation[value] for value in triple)


def leaf_swap(triple):
    a, f, g = triple
    return a, g, f


def generated_orbits():
    remaining = set(TRIPLES)
    orbits = []
    permutations = tuple(itertools.permutations(LABELS))
    while remaining:
        seed = min(remaining)
        orbit = {
            transform(common_label_action(permutation, seed))
            for permutation in permutations
            for transform in (lambda row: row, leaf_swap)
        }
        orbits.append(tuple(sorted(orbit)))
        remaining.difference_update(orbit)
    return tuple(sorted(orbits, key=lambda orbit: (len(orbit), orbit[0])))


def orbit_kind(triple):
    a, f, g = triple
    if a == f == g:
        return "all_equal"
    if f == g != a:
        return "leaves_equal_center_distinct"
    if (a == f != g) or (a == g != f):
        return "one_leaf_equals_center"
    if len({a, f, g}) == 3:
        return "all_distinct"
    raise AssertionError(triple)


def distribution_from_masses(masses, orbit_lookup):
    distribution = np.zeros(len(TRIPLES), dtype=float)
    for kind, mass in masses.items():
        orbit = orbit_lookup[kind]
        distribution[[TRIPLE_INDEX[triple] for triple in orbit]] = mass / len(orbit)
    return distribution


def alignment(distribution, left, right):
    return float(sum(
        distribution[index]
        for index, triple in enumerate(TRIPLES)
        if triple[left] == triple[right]
    ))


def triple_alignment(distribution):
    return float(sum(
        distribution[index]
        for index, (a, f, g) in enumerate(TRIPLES)
        if a == f == g
    ))


def marginal(distribution, axes):
    shape = (3,) * len(axes)
    output = np.zeros(shape, dtype=float)
    for probability, triple in zip(distribution, TRIPLES):
        output[tuple(triple[axis] for axis in axes)] += probability
    return output


def entropy(probabilities):
    positive = probabilities[probabilities > TOL]
    return float(-np.sum(positive * np.log(positive)))


def conditional_mutual_information(distribution):
    """I(F:G|A) for the classical triple distribution."""
    p_afg = distribution.reshape(3, 3, 3)
    p_af = np.sum(p_afg, axis=2)
    p_ag = np.sum(p_afg, axis=1)
    p_a = np.sum(p_af, axis=1)
    value = 0.0
    for a, f, g in TRIPLES:
        p = p_afg[a, f, g]
        if p > TOL:
            ratio = p * p_a[a] / (p_af[a, f] * p_ag[a, g])
            value += p * math.log(ratio)
    return float(value)


def trace_distance_diagonal(left, right):
    return float(np.sum(np.abs(left - right)) / 2.0)


def kernel(x):
    output = np.full((3, 3), (1.0 - x) / 2.0, dtype=float)
    np.fill_diagonal(output, x)
    return output


def rooted_tree_distribution(x, root):
    """Same reversible edge kernel on the path F--A--G, rooted anywhere."""
    transition = kernel(x)
    output = np.zeros(len(TRIPLES), dtype=float)
    for index, (a, f, g) in enumerate(TRIPLES):
        if root == "A":
            output[index] = transition[a, f] * transition[a, g] / 3.0
        elif root == "F":
            output[index] = transition[f, a] * transition[a, g] / 3.0
        elif root == "G":
            output[index] = transition[g, a] * transition[a, f] / 3.0
        else:
            raise ValueError(root)
    return output


def leaf_order_distribution(x, order):
    transition = kernel(x)
    output = np.zeros(len(TRIPLES), dtype=float)
    for index, (a, f, g) in enumerate(TRIPLES):
        labels = {"F": f, "G": g}
        probability = 1.0 / 3.0
        for leaf in order:
            probability *= transition[a, labels[leaf]]
        output[index] = probability
    return output


def markov_masses(x):
    return {
        "all_equal": x * x,
        "leaves_equal_center_distinct": (1.0 - x) ** 2 / 2.0,
        "one_leaf_equals_center": 2.0 * x * (1.0 - x),
        "all_distinct": (1.0 - x) ** 2 / 2.0,
    }


def extension_vertices(x):
    """Vertices of the symmetric positive extension polygon at fixed x."""
    lower = max(0.0, 2.0 * x - 1.0)
    candidates = []
    for p0 in (lower, x):
        upper_p1 = 1.0 - 2.0 * x + p0
        for p1 in (0.0, upper_p1):
            masses = {
                "all_equal": p0,
                "leaves_equal_center_distinct": p1,
                "one_leaf_equals_center": 2.0 * (x - p0),
                "all_distinct": 1.0 - 2.0 * x + p0 - p1,
            }
            if min(masses.values()) >= -TOL and not any(
                max_abs(np.asarray(list(masses.values()))
                        - np.asarray(list(existing.values()))) < TOL
                for existing in candidates
            ):
                candidates.append(masses)
    return tuple(candidates)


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


def markdown_clean(result):
    s = result["summary"]
    rows = "\n".join(
        "| {x:.6f} | [{ymin:.6f}, {ymax:.6f}] | {ystar:.6f} | {zstar:.6f} | {cmi:.3e} | {root:.2e} |".format(
            x=row["x"], ymin=row["general_y_interval"][0],
            ymax=row["general_y_interval"][1], ystar=row["markov_y"],
            zstar=row["markov_z"],
            cmi=row["markov_conditional_mutual_information"],
            root=row["maximum_root_order_residual"],
        )
        for row in result["x_audits"]
    )
    return f"""# Shared-record overlap: state data versus append law

## Verdict

**The two-patch overlap does not select x, but it supplies the first observable
that distinguishes arbitrary boundary-state data from repeated use of the
local Markov append kernel.**

Glue `A+F` and `A+G` along `A`, with `Pr(A=F)=Pr(A=G)=x`, and measure

```text
y = Pr(F=G)
z = Pr(A=F=G).
```

A general positive state invariant under common label permutations and
`F<->G` permits

```text
max(0, 2x-1) <= y <= 1.
```

At fixed interior `x`, this extension space has affine dimension
`{s['general_fixed_x_extension_affine_dimension']}`.  Repeated use of the
same local kernel is sharper: conditional independence of `F` and `G` given
`A` predicts both

```text
y_M(x) = x^2 + (1-x)^2/2.
z_M(x) = x^2.
```

| x | general allowed y | Markov y | Markov z | I(F:G given A) | root/order residual |
|---:|---:|---:|---:|---:|---:|
{rows}

All 27 triples, six common label permutations, leaf exchange, both leaf
append orders, and all three tree roots are exhausted.  The maximum root/order
defect is `{s['maximum_root_order_residual']:.3e}`.  The Markov state is the
unique maximum-entropy extension of the two specified pair marginals.

## Exact state polytope

There are four symmetry orbits:

```text
all equal                         size 3
F=G distinct from A               size 6
exactly one of F,G equals A       size 12
all distinct                      size 6
```

For their total masses `(p0,p1,p2,p3)`, the constraints are

```text
p2 = 2(x-p0)
p3 = 1-2x+p0-p1
y  = p0+p1
```

At `x=1/2`, a general global state permits every `0<=y<=1`; the reusable
kernel predicts `(y,z)=(3/8,1/4)`.  This is an order-one, observable
distinction.

## What is and is not selected

The overlap tree does not constrain `x`.  Instead it makes the Markov-law
reading falsifiable and, within this symmetric family, completely testable:

```text
I(F:G | A)=0  iff  y=y_M(x) and z=z_M(x).
```

A mismatch in `y` alone falsifies the reusable kernel, but agreement in `y`
alone does not confirm it.  The explicit same-`y` control in the machine
record has positive conditional mutual information; `z` removes that
remaining ambiguity.

Only after adding a genuine third overlap `F+G` *and* requiring the same
tree-Markov factorization in every rooting does one obtain

```text
y_M(x)=x  =>  x=1/3 or x=1.
```

That two-point result is not attributed to the present two-patch geometry.
Equal pair marginals without the factorization premise still allow every `x`.

## Consequence

```text
tree of relational patches     -> continuous x survives
cycle + reusable Markov law    -> candidate fixed points x=1/3 or x=1
general global boundary state  -> extra multipartite correlation remains
```

The next CST task is geometric: construct a legal three-patch causal carrier
and determine whether its overlap nerve really contains the cycle.  The cycle
must not be imposed merely because it selects a pleasing answer.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Four orbit masses solve the positive extension problem exactly. |
| Observable well-defined | CLEAN | `x` and `y` are relational equality probabilities. |
| Smuggled assumptions | CAUGHT | Conditional independence defines the reusable-law hypothesis; triangle closure is not assigned to two patches. |
| Physical vs algorithmic | CLEAN | All states, symmetries, append orders, and roots are exhausted. |
| Effect size | CLEAN | At `x=1/2`, the allowed `y` interval has width one. |
| Simplest alternative | CLEAN | The selected point is the ordinary maximum-entropy Markov extension. |
| Falsifiability | CLEAN | Either `y` or `z` away from its Markov value rejects the memoryless reusable kernel. |

Reproduction:

```text
python working/support_AF_AG_overlap_state_law_gate.py
```
"""


def main():
    orbits = generated_orbits()
    orbit_lookup = {orbit_kind(orbit[0]): orbit for orbit in orbits}
    permutations = tuple(itertools.permutations(LABELS))

    orbit_rows = []
    for kind in (
        "all_equal", "leaves_equal_center_distinct",
        "one_leaf_equals_center", "all_distinct",
    ):
        orbit = orbit_lookup[kind]
        orbit_rows.append({
            "kind": kind,
            "size": len(orbit),
            "AF_alignment_fraction": sum(a == f for a, f, _ in orbit) / len(orbit),
            "AG_alignment_fraction": sum(a == g for a, _, g in orbit) / len(orbit),
            "FG_alignment_fraction": sum(f == g for _, f, g in orbit) / len(orbit),
        })

    x_values = (0.0, 0.2, 1.0 / 3.0, 0.5, 0.8, 1.0)
    audits = []
    maximum_root_residual = 0.0
    maximum_covariance_residual = 0.0
    for x in x_values:
        vertices = extension_vertices(x)
        vertex_distributions = [
            distribution_from_masses(masses, orbit_lookup) for masses in vertices
        ]
        y_values = [alignment(row, 1, 2) for row in vertex_distributions]
        expected_interval = (max(0.0, 2.0 * x - 1.0), 1.0)

        rooted = {
            root: rooted_tree_distribution(x, root) for root in ("A", "F", "G")
        }
        markov = rooted["A"]
        expected_markov = distribution_from_masses(markov_masses(x), orbit_lookup)
        root_residual = max(
            max_abs(left - right)
            for left, right in itertools.combinations(rooted.values(), 2)
        )
        leaf_orders = {
            "F_then_G": leaf_order_distribution(x, ("F", "G")),
            "G_then_F": leaf_order_distribution(x, ("G", "F")),
        }
        append_order_residual = max_abs(
            leaf_orders["F_then_G"] - leaf_orders["G_then_F"]
        )
        covariance_residual = 0.0
        for permutation in permutations:
            transformed = np.zeros_like(markov)
            for index, triple in enumerate(TRIPLES):
                target = common_label_action(permutation, triple)
                transformed[TRIPLE_INDEX[target]] = markov[index]
            covariance_residual = max(
                covariance_residual,
                max_abs(transformed - markov),
            )
        swapped = np.asarray([
            markov[TRIPLE_INDEX[leaf_swap(triple)]] for triple in TRIPLES
        ])
        covariance_residual = max(covariance_residual, max_abs(swapped - markov))

        pair_af = marginal(markov, (0, 1))
        pair_ag = marginal(markov, (0, 2))
        target_pair = kernel(x) / 3.0
        conditional_independence_residual = 0.0
        p_afg = markov.reshape(3, 3, 3)
        for a in LABELS:
            conditional = p_afg[a] * 3.0
            conditional_independence_residual = max(
                conditional_independence_residual,
                max_abs(conditional - np.outer(kernel(x)[a], kernel(x)[a])),
            )

        endpoint_distances = [
            trace_distance_diagonal(markov, vertex)
            for vertex in vertex_distributions
        ]
        audits.append({
            "x": x,
            "general_extension_vertex_count": len(vertices),
            "general_extension_vertices": list(vertices),
            "general_y_interval": [min(y_values), max(y_values)],
            "general_z_interval": [max(0.0, 2.0 * x - 1.0), x],
            "expected_y_interval": list(expected_interval),
            "y_interval_residual": max(
                abs(min(y_values) - expected_interval[0]),
                abs(max(y_values) - expected_interval[1]),
            ),
            "markov_orbit_masses": markov_masses(x),
            "markov_y": alignment(markov, 1, 2),
            "markov_y_formula": x * x + (1.0 - x) ** 2 / 2.0,
            "markov_z": triple_alignment(markov),
            "markov_z_formula": x * x,
            "markov_AF_residual": max_abs(pair_af - target_pair),
            "markov_AG_residual": max_abs(pair_ag - target_pair),
            "markov_conditional_mutual_information": conditional_mutual_information(markov),
            "conditional_independence_residual": conditional_independence_residual,
            "maximum_root_order_residual": root_residual,
            "leaf_append_order_residual": append_order_residual,
            "symmetry_covariance_residual": covariance_residual,
            "markov_equals_orbit_formula_residual": max_abs(markov - expected_markov),
            "markov_entropy": entropy(markov),
            "vertex_entropies": [entropy(row) for row in vertex_distributions],
            "minimum_markov_to_extension_vertex_trace_distance": min(endpoint_distances),
            "maximum_markov_to_extension_vertex_trace_distance": max(endpoint_distances),
        })
        maximum_root_residual = max(maximum_root_residual, root_residual)
        maximum_covariance_residual = max(
            maximum_covariance_residual, covariance_residual
        )

    # The stronger cycle/factorization fixed point is analytical:
    # x^2+(1-x)^2/2=x -> (3x-1)(x-1)=0.
    cycle_fixed_points = (1.0 / 3.0, 1.0)
    cycle_residuals = [
        abs(x * x + (1.0 - x) ** 2 / 2.0 - x)
        for x in cycle_fixed_points
    ]

    half_row = next(row for row in audits if row["x"] == 0.5)
    same_y_nonmarkov_masses = {
        "all_equal": 0.3,
        "leaves_equal_center_distinct": 0.075,
        "one_leaf_equals_center": 0.4,
        "all_distinct": 0.225,
    }
    same_y_nonmarkov = distribution_from_masses(
        same_y_nonmarkov_masses, orbit_lookup
    )
    half_markov = rooted_tree_distribution(0.5, "A")
    same_y_control = {
        "x": 0.5,
        "orbit_masses": same_y_nonmarkov_masses,
        "y": alignment(same_y_nonmarkov, 1, 2),
        "markov_y": alignment(half_markov, 1, 2),
        "z": triple_alignment(same_y_nonmarkov),
        "markov_z": triple_alignment(half_markov),
        "conditional_mutual_information": conditional_mutual_information(
            same_y_nonmarkov
        ),
        "trace_distance_from_markov": trace_distance_diagonal(
            same_y_nonmarkov, half_markov
        ),
    }
    result = {
        "experiment": "shared-A overlap state-versus-reusable-kernel gate",
        "verdict": (
            "two-patch overlap leaves x free but the induced F-G alignment "
            "distinguishes a general state from the memoryless reusable kernel"
        ),
        "summary": {
            "triple_state_count": len(TRIPLES),
            "symmetry_orbit_count": len(orbits),
            "symmetry_orbit_sizes": [len(orbit) for orbit in orbits],
            "general_fixed_x_extension_affine_dimension": 2,
            "general_y_interval": "max(0,2x-1) <= y <= 1",
            "general_z_interval": "max(0,2x-1) <= z <= x",
            "reusable_kernel_predictions": [
                "y=x^2+(1-x)^2/2", "z=x^2"
            ],
            "maximum_root_order_residual": maximum_root_residual,
            "maximum_symmetry_residual": maximum_covariance_residual,
            "x_half_general_y_width": (
                half_row["general_y_interval"][1]
                - half_row["general_y_interval"][0]
            ),
            "x_half_markov_y": half_row["markov_y"],
            "x_half_markov_z": half_row["markov_z"],
            "cycle_plus_all_root_factorization_fixed_points": list(cycle_fixed_points),
            "two_patch_overlap_selects_x": False,
            "overlap_supplies_state_law_discriminator": True,
        },
        "symmetry_orbits": orbit_rows,
        "x_audits": audits,
        "same_y_nonmarkov_control": same_y_control,
        "stronger_cycle_control": {
            "additional_premises": [
                "a third F+G overlap with the same x",
                "the same tree-Markov factorization in every rooting",
            ],
            "fixed_point_equation": "x^2+(1-x)^2/2=x",
            "factorization": "(3x-1)(x-1)=0",
            "solutions": list(cycle_fixed_points),
            "maximum_solution_residual": max(cycle_residuals),
            "not_attributed_to_two_patch_geometry": True,
            "equal_pair_marginals_without_factorization_select_x": False,
        },
        "decision": {
            "x_is_fixed_on_overlap_tree": False,
            "memoryless_reusable_kernel_is_falsifiable": True,
            "complete_symmetric_family_test": (
                "y=x^2+(1-x)^2/2 and z=x^2"
            ),
            "falsifier": "either y or z differs from its reusable-kernel value",
            "boundary_state_has_additional_multipartite_coordinate": True,
            "overlap_cycle_is_candidate_selector": True,
            "next_gate": (
                "construct a legal CST three-patch carrier and determine its "
                "actual overlap nerve before imposing cycle closure"
            ),
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN"},
            {"check": "2. Observable well-defined", "status": "CLEAN"},
            {"check": "3. Smuggled assumptions", "status": "CAUGHT"},
            {"check": "4. Physical vs artifact", "status": "CLEAN"},
            {"check": "5. Effect size", "status": "CLEAN"},
            {"check": "6. Simplest alternative", "status": "CLEAN"},
            {"check": "7. Falsifiability", "status": "CLEAN"},
        ],
        "stopped_before_imposing_overlap_cycle": True,
    }

    assert len(TRIPLES) == 27
    assert [row["size"] for row in orbit_rows] == [3, 6, 12, 6]
    assert all(
        row["y_interval_residual"] < TOL
        and abs(row["markov_y"] - row["markov_y_formula"]) < TOL
        and abs(row["markov_z"] - row["markov_z_formula"]) < TOL
        and row["markov_AF_residual"] < TOL
        and row["markov_AG_residual"] < TOL
        and row["markov_conditional_mutual_information"] < TOL
        and row["conditional_independence_residual"] < TOL
        and row["maximum_root_order_residual"] < TOL
        and row["symmetry_covariance_residual"] < TOL
        and row["markov_equals_orbit_formula_residual"] < TOL
        for row in audits
    )
    assert abs(half_row["markov_y"] - 3.0 / 8.0) < TOL
    assert abs(half_row["markov_z"] - 1.0 / 4.0) < TOL
    assert abs(result["summary"]["x_half_general_y_width"] - 1.0) < TOL
    assert abs(same_y_control["y"] - same_y_control["markov_y"]) < TOL
    assert abs(same_y_control["z"] - same_y_control["markov_z"]) > 0.01
    assert same_y_control["conditional_mutual_information"] > 0.001
    assert same_y_control["trace_distance_from_markov"] > 0.01
    assert max(cycle_residuals) < TOL

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2) + "\n", encoding="utf-8"
    )
    MD_PATH.write_text(markdown_clean(result), encoding="utf-8")
    print(json.dumps(serializable(result), indent=2), flush=True)


if __name__ == "__main__":
    main()
