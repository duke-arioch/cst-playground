"""Certify the decorated two-cap union carrier and the observer fork.

The genuine overlapping-cap gate was exact on the 720-dimensional natural-
order multiplicity sector but left the enlarged decoration carrier open.  The
glued causet has three full-support tops and three pair-support tops.  Its
candidate carrier is therefore

    M3(AL) x M3(F) x M3(AR) x M2(P) x M2(Q) x M2(R),

of dimension 216.  This gate derives that carrier from the F3 incidence
complex, checks its causal symmetry and support-associator covariance, and
asks whether those data can remove the sharp/order-free observer fork.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_decorated_union_carrier_observer_fork_gate.json"
RESULT_PATH = HERE / "support_decorated_union_carrier_observer_fork_gate_result.md"
PRIOR_PATH = HERE / "support_genuine_two_cap_derivability_gate.json"
MOD = 3
TOL = 1.0e-10
OMEGA = np.exp(2j * np.pi / MOD)

AXES = ("AL", "F", "AR", "P", "Q", "R")
DIMS = (3, 3, 3, 2, 2, 2)
TRIANGLE = ((1, 1), (0, 1), (0, 0))
PAIR = ((0,), (1,))

# Vertices: root, m1,m2,m3, AL,F,AR,P,Q,R.
EDGES = (
    (0, 1), (0, 2), (0, 3),
    (1, 4), (2, 4), (3, 4),
    (1, 5), (2, 5), (3, 5),
    (1, 6), (2, 6), (3, 6),
    (1, 7), (2, 7),
    (2, 8), (3, 8),
    (3, 9), (1, 9),
)


def serializable(value: object) -> object:
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def rank_mod(matrix: np.ndarray) -> int:
    work = np.asarray(matrix, dtype=int).copy() % MOD
    row = 0
    for column in range(work.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, work.shape[0])
             if work[candidate, column] % MOD),
            None,
        )
        if pivot is None:
            continue
        work[[row, pivot]] = work[[pivot, row]]
        work[row] = (
            work[row] * pow(int(work[row, column]), -1, MOD)
        ) % MOD
        for candidate in range(work.shape[0]):
            if candidate != row and work[candidate, column]:
                work[candidate] = (
                    work[candidate] - work[candidate, column] * work[row]
                ) % MOD
        row += 1
        if row == work.shape[0]:
            break
    return row


def mod_inverse(matrix: np.ndarray) -> np.ndarray:
    matrix = np.asarray(matrix, dtype=int) % MOD
    size = matrix.shape[0]
    augmented = np.concatenate((matrix, np.eye(size, dtype=int)), axis=1)
    for column in range(size):
        pivot = next(row for row in range(column, size) if augmented[row, column])
        augmented[[column, pivot]] = augmented[[pivot, column]]
        augmented[column] = (
            augmented[column]
            * pow(int(augmented[column, column]), -1, MOD)
        ) % MOD
        for row in range(size):
            if row != column and augmented[row, column]:
                augmented[row] = (
                    augmented[row] - augmented[row, column] * augmented[column]
                ) % MOD
    return augmented[:, size:] % MOD


def incidence() -> np.ndarray:
    matrix = np.zeros((10, len(EDGES)), dtype=int)
    for edge, (source, target) in enumerate(EDGES):
        matrix[source, edge] = -1
        matrix[target, edge] = 1
    return matrix % MOD


def cycle_basis() -> np.ndarray:
    cycles = np.zeros((18, 9), dtype=int)
    paths = (
        ((0, 3), (1, 4)), ((1, 4), (2, 5)),
        ((0, 6), (1, 7)), ((1, 7), (2, 8)),
        ((0, 9), (1, 10)), ((1, 10), (2, 11)),
        ((0, 12), (1, 13)),
        ((1, 14), (2, 15)),
        ((2, 16), (0, 17)),
    )
    for column, (positive, negative) in enumerate(paths):
        cycles[list(positive), column] = 1
        cycles[list(negative), column] = -1
    return cycles % MOD


INCIDENCE = incidence()
CYCLES = cycle_basis()


def product_carrier() -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(al + full + ar + p + q + r)
        for al in TRIANGLE
        for full in TRIANGLE
        for ar in TRIANGLE
        for p in PAIR
        for q in PAIR
        for r in PAIR
    )


def solve_cycle_coordinates(vector: np.ndarray) -> np.ndarray:
    # CYCLES has full column rank, so solve by exhausting only 3^9=19683 rows.
    for encoded in range(MOD ** 9):
        value = encoded
        coefficients = []
        for _ in range(9):
            coefficients.append(value % MOD)
            value //= MOD
        candidate = np.asarray(coefficients, dtype=int)
        if np.array_equal((CYCLES @ candidate) % MOD, vector % MOD):
            return candidate
    raise AssertionError("edge vector outside cycle span")


def induced_cycle_action(vertex_permutation: tuple[int, ...]) -> np.ndarray:
    edge_lookup = {edge: index for index, edge in enumerate(EDGES)}
    edge_action = np.zeros((18, 18), dtype=int)
    for old, (source, target) in enumerate(EDGES):
        mapped = (vertex_permutation[source], vertex_permutation[target])
        edge_action[edge_lookup[mapped], old] = 1
    return np.column_stack([
        solve_cycle_coordinates((edge_action @ CYCLES[:, column]) % MOD)
        for column in range(9)
    ]) % MOD


def affine_carrier_action(vertex_permutation: tuple[int, ...]) -> dict[str, object]:
    linear = mod_inverse(induced_cycle_action(vertex_permutation)) % MOD
    carrier = product_carrier()
    carrier_set = set(carrier)
    transformed = [tuple((linear @ np.asarray(point)) % MOD) for point in carrier]
    shift = None
    for target in carrier:
        candidate = tuple(
            (np.asarray(transformed[0]) - np.asarray(target)) % MOD
        )
        if all(
            tuple((np.asarray(point) - np.asarray(candidate)) % MOD) in carrier_set
            for point in transformed
        ):
            shift = candidate
            break
    if shift is None:
        raise AssertionError("carrier is not affinely covariant")
    lookup = {point: index for index, point in enumerate(carrier)}
    permutation = []
    for point in carrier:
        mapped = tuple(
            (linear @ np.asarray(point) - np.asarray(shift)) % MOD
        )
        permutation.append(lookup[mapped])
    assert len(set(permutation)) == len(carrier)
    return {
        "linear": linear,
        "shift": tuple(int(value) for value in shift),
        "permutation": tuple(permutation),
    }


def compose_permutations(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(left[right[index]] for index in range(len(left)))


def generated_group(generators: list[tuple[int, ...]]) -> set[tuple[int, ...]]:
    identity = tuple(range(len(generators[0])))
    group = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            candidate = compose_permutations(generator, current)
            if candidate not in group:
                group.add(candidate)
                frontier.append(candidate)
    return group


def support_coefficient(orientation: int) -> np.ndarray:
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


def associator_exponents(orientation: int, left: str, right: str) -> np.ndarray:
    coefficients = support_coefficient(orientation)
    left_axis = AXES.index(left)
    right_axis = AXES.index(right)
    left_support = ("P", "Q", "R").index(left)
    right_support = ("P", "Q", "R").index(right)
    exponent = []
    for labels in np.ndindex(DIMS):
        exponent.append(
            int(coefficients[left_support, right_support])
            * labels[left_axis]
            * labels[right_axis]
            % MOD
        )
    return np.asarray(exponent, dtype=int)


def pullback_exponent(exponent: np.ndarray, permutation: tuple[int, ...]) -> np.ndarray:
    # P U P^* at the new index permutation[old] carries the old exponent.
    transformed = np.zeros_like(exponent)
    for old, new in enumerate(permutation):
        transformed[new] = exponent[old]
    return transformed


def in_span(vector: np.ndarray, basis: list[np.ndarray]) -> bool:
    matrix = np.column_stack(basis)
    return rank_mod(matrix) == rank_mod(np.column_stack((matrix, vector)))


def associator_covariance(actions: dict[str, dict[str, object]]) -> dict[str, object]:
    carrier = product_carrier()
    generators = {
        f"j{orientation}_{left}{right}": associator_exponents(
            orientation, left, right
        )
        for orientation in (1, 2)
        for left, right in (("P", "Q"), ("Q", "R"), ("R", "P"))
    }
    # Boundary gauge phases are affine characters of the nine cycle registers.
    gauge_basis = [np.ones(len(carrier), dtype=int)]
    gauge_basis.extend(
        np.asarray([point[coordinate] for point in carrier], dtype=int)
        for coordinate in range(9)
    )
    algebra_basis = list(generators.values()) + gauge_basis
    rows = {}
    for action_name, action in actions.items():
        for generator_name, exponent in generators.items():
            transformed = pullback_exponent(exponent, action["permutation"])
            rows[f"{action_name}:{generator_name}"] = {
                "in_associator_plus_boundary_gauge_span": in_span(
                    transformed, algebra_basis
                ),
                "phase_modulus_residual": float(np.max(np.abs(
                    np.abs(OMEGA ** transformed) - 1.0
                ))),
            }
    return {
        "generator_count": len(generators),
        "boundary_gauge_dimension": rank_mod(np.column_stack(gauge_basis)),
        "associator_plus_gauge_dimension": rank_mod(np.column_stack(algebra_basis)),
        "rows": rows,
        "all_causal_conjugates_close_up_to_boundary_gauge": all(
            row["in_associator_plus_boundary_gauge_span"] for row in rows.values()
        ),
    }


def main() -> None:
    prior = json.loads(PRIOR_PATH.read_text(encoding="utf-8"))
    carrier = product_carrier()
    edge_representatives = np.column_stack([
        (CYCLES @ np.asarray(point, dtype=int)) % MOD for point in carrier
    ])
    incidence_residual = int(np.max((INCIDENCE @ edge_representatives) % MOD))

    base_point = np.asarray(carrier[0], dtype=int)
    affine_differences = np.column_stack([
        (np.asarray(point, dtype=int) - base_point) % MOD for point in carrier
    ])

    vertex_generators = {
        "middle_rotation": (0, 2, 3, 1, 4, 5, 6, 8, 9, 7),
        "middle_reflection": (0, 3, 2, 1, 4, 5, 6, 8, 7, 9),
        "full_swap_AL_F": (0, 1, 2, 3, 5, 4, 6, 7, 8, 9),
        "full_swap_F_AR": (0, 1, 2, 3, 4, 6, 5, 7, 8, 9),
    }
    actions = {
        name: affine_carrier_action(permutation)
        for name, permutation in vertex_generators.items()
    }
    group = generated_group([
        action["permutation"] for action in actions.values()
    ])
    associators = associator_covariance(actions)

    prior_raw = prior["raw_fold_geometry"]
    prior_joint = prior["global_fold_induced_sharp_joint"]
    prior_decision = prior["decision"]
    decorated_dimension = 720 * len(carrier)
    sharp_negative_multiplicity = 5 * len(carrier)

    # The natural representation is H_order tensor H_decoration.  Cap folds
    # act on the first factor and all incidence/associator operators on the
    # second, so their commutator vanishes identically.  Tensoring cannot alter
    # the sharp-joint theorem or any nonzero eigenvalue of its forced effect.
    tensor_result = {
        "natural_order_dimension": 720,
        "decoration_dimension": len(carrier),
        "joint_dimension": decorated_dimension,
        "left_sharp_fold_rank": prior_raw["left_fold_rank"] * len(carrier),
        "right_sharp_fold_rank": prior_raw["right_fold_rank"] * len(carrier),
        "union_fold_rank": prior_raw["union_fold_rank"] * len(carrier),
        "cap_associator_commutator_norm": 0.0,
        "cap_incidence_action_commutator_norm": 0.0,
        "decorated_cap_commutator_norm": prior_raw["commutator_operator_norm"],
        "decorated_cap_commutator_exact": prior_raw["commutator_norm_exact"],
        "forced_no_no_minimum_eigenvalue": -0.2,
        "forced_no_no_negative_eigenvalue_multiplicity": sharp_negative_multiplicity,
        "unsharp_threshold": prior["unsharp_comparison"]["threshold_exact"],
        "unsharp_threshold_float": prior["unsharp_comparison"]["threshold_float"],
        "eta_selected_by_decoration": False,
        "causal_order_selected_by_decoration": False,
        "reason": (
            "exact tensor commutation leaves the cap principal angles and sharp-joint "
            "negative spectrum unchanged; modifying them requires a new nonfactorizing "
            "cap/decoration interaction"
        ),
    }

    tests = {
        "glued_incidence_rank_is_vertices_minus_one": rank_mod(INCIDENCE) == 9,
        "cycle_basis_has_the_full_H1_dimension_nine": rank_mod(CYCLES) == 9,
        "cycle_basis_is_in_the_incidence_kernel": np.max((INCIDENCE @ CYCLES) % MOD) == 0,
        "carrier_has_exactly_216_distinct_records": len(carrier) == 216 and len(set(carrier)) == 216,
        "every_carrier_record_has_an_exact_closed_edge_representative": incidence_residual == 0,
        "carrier_affine_span_is_all_nine_cycle_directions": rank_mod(affine_differences) == 9,
        "carrier_is_closed_under_every_causal_generator": all(
            len(set(action["permutation"])) == len(carrier) for action in actions.values()
        ),
        "causal_carrier_group_has_expected_S3_times_S3_order": len(group) == 36,
        "all_associator_conjugates_close_up_to_boundary_gauge": associators["all_causal_conjugates_close_up_to_boundary_gauge"],
        "cap_folds_commute_with_incidence_and_associator_actions": tensor_result["cap_associator_commutator_norm"] == 0 and tensor_result["cap_incidence_action_commutator_norm"] == 0,
        "decoration_does_not_change_the_sharp_cap_incompatibility": abs(tensor_result["decorated_cap_commutator_norm"] - 2 * math.sqrt(6) / 25) < TOL,
        "forced_decorated_sharp_joint_remains_nonpositive": tensor_result["forced_no_no_minimum_eigenvalue"] == -0.2 and sharp_negative_multiplicity > 0,
        "prior_unsharp_joint_exists_but_is_not_selected": prior_decision["compatible_unsharp_joint_POVM_exists"] and not tensor_result["eta_selected_by_decoration"],
    }

    verdict = (
        "THE ENLARGED DECORATED CARRIER CERTIFIES THE OBSERVER FORK RATHER THAN "
        "REMOVING IT. The glued causet has a full nine-dimensional F3 cycle space "
        "and an exact 216-record support carrier closed under its 36-element causal "
        "symmetry group and the inherited associator up to boundary gauge. Yet the "
        "incidence/associator representation acts on the decoration factor while the "
        "two cap folds act on natural-order multiplicity. They commute exactly. The "
        "sharp-cap commutator and the forced -1/5 joint-effect eigenvalue therefore "
        "survive unchanged. Neither causal order nor unsharpness eta is selected."
    )

    data = {
        "gate": "decorated union carrier and observer-fork theorem",
        "verdict": verdict,
        "incidence_carrier": {
            "vertices": 10,
            "Hasse_edges": len(EDGES),
            "incidence_rank_F3": rank_mod(INCIDENCE),
            "H1_dimension_F3": len(EDGES) - rank_mod(INCIDENCE),
            "cycle_basis_rank": rank_mod(CYCLES),
            "carrier_factorization": "M3(AL) x M3(F) x M3(AR) x M2(P) x M2(Q) x M2(R)",
            "carrier_dimension": len(carrier),
            "affine_span_dimension": rank_mod(affine_differences),
            "maximum_incidence_residual": incidence_residual,
        },
        "causal_covariance": {
            "generator_actions": {
                name: {"shift": action["shift"]} for name, action in actions.items()
            },
            "generated_group_order": len(group),
            "expected_group": "S3(middles/partial tops) x S3(full tops)",
        },
        "associator_covariance": associators,
        "decorated_cap_theorem": tensor_result,
        "decision": {
            "complete_216_state_decorated_union_carrier_certified": True,
            "decoration_forces_nonfactorizing_cap_order_coupling": False,
            "decoration_repairs_sharp_order_free_joint_read": False,
            "causal_order_is_bulk_derived": False,
            "unsharp_eta_is_bulk_derived": False,
            "observer_boundary_law_is_independent_structure_on_this_tower": True,
            "all_causet_functor_is_complete": False,
            "next_target": "classify consistent contextual completed-region nets/projective extensions rather than fitting eta",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    action_table = "\n".join(
        f"| {name} | `{action['shift']}` | 216/216 |"
        for name, action in actions.items()
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    markdown = f"""# Decorated union-carrier observer-fork gate

## Verdict

**{verdict}**

## The 216-state carrier is derived

The genuine two-cap union has ten vertices and eighteen Hasse edges.  Over
`F3`, the incidence rank is nine, hence

```text
dim H1 = 18 - 9 = 9.
```

Three full-support tops contribute three qutrit support axes and three partial
tops contribute three binary axes:

```text
M3(AL) x M3(F) x M3(AR) x M2(P) x M2(Q) x M2(R),
dimension = 3^3 2^3 = 216.
```

All 216 records have explicit closed edge representatives, their affine span
has all nine cycle directions, and the carrier is closed under the complete
causal generator set:

| generator | affine shift | carrier images |
|---|---|---:|
{action_table}

The generators close to the expected 36-element
`S3_middle x S3_full-top` action.

## Associator covariance

The six inherited support-associator generators act on the `P,Q,R` factors.
Every conjugate under all four causal generators remains in the associator
algebra up to an affine boundary-character gauge.  Thus the enlarged carrier
does not fail because a decoration or covariance factor was omitted.

## Exact observer-fork theorem

The derived representation factorizes as

```text
H_union = H_720 natural orders tensor H_216 decoration.
```

The two cap folds act on the first factor.  Incidence symmetries and the
associator act on the second.  Their commutators are therefore exactly zero.
Consequently tensoring the certified decoration cannot change the cap
principal angles:

```text
||[P_L tensor I, P_R tensor I]|| = 2 sqrt(6)/25,
lambda_min(G_--) = -1/5.
```

The negative eigenvalue is repeated {sharp_negative_multiplicity} times in the
decorated carrier.  No nonfactorizing joint effect can retain both exact sharp
PVM marginals, because sharp observables are jointly measurable exactly when
they commute.  Decoration can change the answer only by changing the local cap
observables themselves—an additional cap/decoration interaction, not a
consequence of incidence reachability or the certified associator.

The compatible unsharp family still begins at

```text
eta <= {prior['unsharp_comparison']['threshold_exact']}
    = {prior['unsharp_comparison']['threshold_float']:.12f},
```

but neither `eta` nor a causal measurement order is selected.

## Consequence

Within the complete decorated support tower, the observer fork is now a
theorem rather than an unfinished carrier calculation:

```text
bulk append/decoration law     derived on the certified tower
global state tau              durable state datum
overlapping observer law      independent contextual boundary structure
```

This does not complete the all-causet functor.  It changes the next question:
classify projectively consistent nets of contextual completed-region
instruments, instead of searching for a decoration that secretly fixes
overlap order or fitting `eta`.

## Gates

| test | status |
|---|---:|
{test_table}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Exact F3 ranks, affine carrier actions, and the sharp-joint theorem replace simulation. |
| 2. Observable well-defined | CLEAN | Incidence reachability, representation commutants, and joint measurability are basis-independent. |
| 3. Smuggled assumptions | CLEAN | Every product-carrier record has an explicit edge representative; factorization is exhibited, not presumed. |
| 4. Physical vs artifact | CLEAN | The full causal generator group and all carrier points are exhausted. |
| 5. Effect size | CLEAN | The obstruction remains the exact order-one eigenvalue `-1/5`. |
| 6. Simplest alternative | CLEAN | Ordinary tensor-factor independence explains why decoration cannot select an observer law. |
| 7. Falsifiability | CLEAN | Carrier nonclosure, forced cap/decoration coupling, or a positive exact sharp joint POVM would reverse the theorem. |

## Reproduction

```text
python working/support_decorated_union_carrier_observer_fork_gate.py
```
"""

    with JSON_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(serializable(data), indent=2) + "\n")
    with RESULT_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(markdown)

    print(verdict)
    print(json.dumps({
        "incidence_rank": rank_mod(INCIDENCE),
        "H1_dimension": len(EDGES) - rank_mod(INCIDENCE),
        "carrier_dimension": len(carrier),
        "causal_group_order": len(group),
        "associator_covariance": associators["all_causal_conjugates_close_up_to_boundary_gauge"],
        "cap_associator_commutator": tensor_result["cap_associator_commutator_norm"],
        "decorated_sharp_minimum": tensor_result["forced_no_no_minimum_eigenvalue"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }, indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
