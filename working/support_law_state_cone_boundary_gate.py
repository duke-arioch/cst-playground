"""Audit the law/state compatibility-cone boundary before scaling simulation.

The synthesis gate found the strict-admissibility condition

    0 < q0 < min(1, r^-2),  r=(1-t)/(2t),

for the Z3 fusion survival coboundary.  This file tests the tempting but
unproved interpretation that the equality r^2 q0=1 is a critical surface.

We isolate the finite charge subsystem of the fixed-width active frontier.
Pairs are selected uniformly.  A surviving pair (g,h) is replaced by its
fused charge g+h and one newborn charge; a retiring pair is replaced by two
newborn charges.  The one-newborn marginal is p=(t,(1-t)/2,(1-t)/2).  Because
the cosmological state does not fix two-newborn correlations, three extreme
couplings with this same marginal are audited: independent, equal-pair, and
conjugate-pair births.  Results are therefore properties of the declared
finite model choices, not consequences of bare CST.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_law_state_cone_boundary_gate.json"
RESULT_PATH = HERE / "support_law_state_cone_boundary_gate_result.md"


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def json_value(value: object) -> object:
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, np.floating):
        return float(value)
    if isinstance(value, tuple):
        return [json_value(item) for item in value]
    if isinstance(value, list):
        return [json_value(item) for item in value]
    if isinstance(value, dict):
        return {str(key): json_value(item) for key, item in value.items()}
    return value


def state_marginal(t_value: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    side = (1 - t_value) / 2
    return t_value, side, side


def survival_table(q0: Fraction, t_value: Fraction) -> dict[tuple[int, int], Fraction]:
    ratio = (1 - t_value) / (2 * t_value)
    evaluation = (q0, ratio * q0, ratio * q0)
    return {
        (left, right): evaluation[left] * evaluation[right] / evaluation[(left + right) % 3]
        for left in range(3)
        for right in range(3)
    }


def joint_birth_laws(t_value: Fraction) -> dict[str, tuple[tuple[Fraction, ...], ...]]:
    marginal = state_marginal(t_value)
    independent = tuple(
        tuple(marginal[left] * marginal[right] for right in range(3))
        for left in range(3)
    )
    equal = tuple(
        tuple(marginal[left] if right == left else Fraction(0) for right in range(3))
        for left in range(3)
    )
    conjugate = tuple(
        tuple(marginal[left] if right == (-left) % 3 else Fraction(0) for right in range(3))
        for left in range(3)
    )
    laws = {
        "independent": independent,
        "equal_pair": equal,
        "conjugate_pair": conjugate,
    }
    for law in laws.values():
        assert sum(sum(row, Fraction(0)) for row in law) == 1
        assert tuple(sum(row, Fraction(0)) for row in law) == marginal
        assert tuple(sum(law[left][right] for left in range(3)) for right in range(3)) == marginal
    return laws


def count_states(width: int) -> tuple[tuple[int, int, int], ...]:
    return tuple(
        (count0, count1, width - count0 - count1)
        for count0 in range(width + 1)
        for count1 in range(width - count0 + 1)
    )


def selected_pair_probabilities(state: tuple[int, int, int]) -> tuple[tuple[int, int, Fraction], ...]:
    width = sum(state)
    pair_count = math.comb(width, 2)
    rows = []
    for left in range(3):
        for right in range(left, 3):
            multiplicity = (
                math.comb(state[left], 2)
                if left == right
                else state[left] * state[right]
            )
            if multiplicity:
                rows.append((left, right, Fraction(multiplicity, pair_count)))
    assert sum((row[2] for row in rows), Fraction(0)) == 1
    return tuple(rows)


def add_charges(base: list[int], *charges: int) -> tuple[int, int, int]:
    result = list(base)
    for charge in charges:
        result[charge] += 1
    return tuple(result)


def transition_rows(
    width: int,
    q0: Fraction,
    t_value: Fraction,
    joint_birth: tuple[tuple[Fraction, ...], ...],
) -> tuple[tuple[tuple[int, int, int], ...], list[dict[int, Fraction]], dict[str, object]]:
    states = count_states(width)
    index = {state: position for position, state in enumerate(states)}
    survival = survival_table(q0, t_value)
    newborn = state_marginal(t_value)
    rows: list[dict[int, Fraction]] = []
    max_row_residual = Fraction(0)

    for state in states:
        row: dict[int, Fraction] = {}
        for left, right, pair_probability in selected_pair_probabilities(state):
            after_removal = list(state)
            after_removal[left] -= 1
            after_removal[right] -= 1
            survive_probability = survival[(left, right)]
            retire_probability = 1 - survive_probability

            for birth, birth_probability in enumerate(newborn):
                target = add_charges(after_removal, (left + right) % 3, birth)
                target_index = index[target]
                contribution = pair_probability * survive_probability * birth_probability
                row[target_index] = row.get(target_index, Fraction(0)) + contribution

            for birth_left, birth_right in itertools.product(range(3), repeat=2):
                birth_probability = joint_birth[birth_left][birth_right]
                if not birth_probability:
                    continue
                target = add_charges(after_removal, birth_left, birth_right)
                target_index = index[target]
                contribution = pair_probability * retire_probability * birth_probability
                row[target_index] = row.get(target_index, Fraction(0)) + contribution

        residual = abs(sum(row.values(), Fraction(0)) - 1)
        max_row_residual = max(max_row_residual, residual)
        rows.append(row)

    return states, rows, {
        "maximum_exact_row_sum_residual": max_row_residual,
        "minimum_transition_probability": min(
            probability for row in rows for probability in row.values() if probability > 0
        ),
    }


def strongly_connected_components(rows: list[dict[int, Fraction]]) -> list[list[int]]:
    index_counter = 0
    indices = [-1] * len(rows)
    lowlink = [0] * len(rows)
    stack: list[int] = []
    on_stack = [False] * len(rows)
    components: list[list[int]] = []

    def visit(vertex: int) -> None:
        nonlocal index_counter
        indices[vertex] = index_counter
        lowlink[vertex] = index_counter
        index_counter += 1
        stack.append(vertex)
        on_stack[vertex] = True

        for target, probability in rows[vertex].items():
            if probability <= 0:
                continue
            if indices[target] == -1:
                visit(target)
                lowlink[vertex] = min(lowlink[vertex], lowlink[target])
            elif on_stack[target]:
                lowlink[vertex] = min(lowlink[vertex], indices[target])

        if lowlink[vertex] == indices[vertex]:
            component = []
            while True:
                target = stack.pop()
                on_stack[target] = False
                component.append(target)
                if target == vertex:
                    break
            components.append(component)

    for vertex in range(len(rows)):
        if indices[vertex] == -1:
            visit(vertex)
    return components


def recurrent_components(rows: list[dict[int, Fraction]], components: list[list[int]]) -> list[list[int]]:
    membership = {}
    for component_index, component in enumerate(components):
        for vertex in component:
            membership[vertex] = component_index
    recurrent = []
    for component_index, component in enumerate(components):
        has_exit = any(
            probability > 0 and membership[target] != component_index
            for vertex in component
            for target, probability in rows[vertex].items()
        )
        if not has_exit:
            recurrent.append(component)
    return recurrent


def dense_matrix(rows: list[dict[int, Fraction]]) -> np.ndarray:
    matrix = np.zeros((len(rows), len(rows)), dtype=float)
    for source, row in enumerate(rows):
        for target, probability in row.items():
            matrix[source, target] = float(probability)
    return matrix


def stationary_distribution(matrix: np.ndarray) -> np.ndarray:
    system = matrix.T - np.eye(matrix.shape[0])
    system[-1, :] = 1.0
    target = np.zeros(matrix.shape[0])
    target[-1] = 1.0
    stationary = np.linalg.solve(system, target)
    stationary[np.abs(stationary) < 1e-14] = 0.0
    return stationary


def state_retirement_probability(
    state: tuple[int, int, int], survival: dict[tuple[int, int], Fraction]
) -> Fraction:
    return sum(
        pair_probability * (1 - survival[(left, right)])
        for left, right, pair_probability in selected_pair_probabilities(state)
    )


def analyze_chain(
    width: int,
    q0: Fraction,
    t_value: Fraction,
    policy_name: str,
    joint_birth: tuple[tuple[Fraction, ...], ...],
) -> dict[str, object]:
    states, rows, exact = transition_rows(width, q0, t_value, joint_birth)
    components = strongly_connected_components(rows)
    recurrent = recurrent_components(rows, components)
    matrix = dense_matrix(rows)
    eigenvalues = np.linalg.eigvals(matrix)
    unit_index = int(np.argmin(np.abs(eigenvalues - 1)))
    nonunit = np.delete(eigenvalues, unit_index)
    slem = float(max(abs(value) for value in nonunit)) if len(nonunit) else 0.0
    stationary = stationary_distribution(matrix)
    stationary_residual = float(np.max(np.abs(stationary @ matrix - stationary)))
    survival = survival_table(q0, t_value)
    retirement_by_state = np.array(
        [float(state_retirement_probability(state, survival)) for state in states]
    )
    opposite_pair_fraction = np.array(
        [
            float(Fraction(state[1] * state[2], math.comb(width, 2)))
            for state in states
        ]
    )
    charge_fractions = [
        float(sum(stationary[index] * state[charge] / width for index, state in enumerate(states)))
        for charge in range(3)
    ]
    return {
        "width": width,
        "q0": q0,
        "t": t_value,
        "policy": policy_name,
        "state_count": len(states),
        "strong_component_count": len(components),
        "recurrent_class_count": len(recurrent),
        "recurrent_class_sizes": sorted(len(component) for component in recurrent),
        "irreducible": len(components) == 1,
        "has_self_loop": any(source in row and row[source] > 0 for source, row in enumerate(rows)),
        "spectral_gap": 1 - slem,
        "slem": slem,
        "width_times_gap": width * (1 - slem),
        "stationary_residual": stationary_residual,
        "stationary_minimum": float(stationary.min()),
        "stationary_mean_retirement": float(stationary @ retirement_by_state),
        "stationary_opposite_nonzero_pair_fraction": float(stationary @ opposite_pair_fraction),
        "stationary_charge_fractions": charge_fractions,
        **exact,
    }


def boundary_identity(q0: Fraction) -> dict[str, object]:
    root = Fraction(math.isqrt(q0.numerator), math.isqrt(q0.denominator))
    assert root * root == q0
    t_value = root / (2 + root)
    survival = survival_table(q0, t_value)
    zero_retirement_pairs = sorted(
        (left, right)
        for left in range(3)
        for right in range(left, 3)
        if survival[(left, right)] == 1
    )
    newborn = state_marginal(t_value)
    iid_mean_retirement = sum(
        newborn[left] * newborn[right] * (1 - survival[(left, right)])
        for left in range(3)
        for right in range(3)
    )
    return {
        "q0": q0,
        "sqrt_q0": root,
        "boundary_t": t_value,
        "ratio_r": (1 - t_value) / (2 * t_value),
        "survival_table": survival,
        "zero_retirement_unordered_pairs": zero_retirement_pairs,
        "exceptional_fusion_output": (1 + 2) % 3,
        "exceptional_pair_is_self_destroying": zero_retirement_pairs == [(1, 2)],
        "iid_input_mean_retirement": iid_mean_retirement,
    }


def main() -> None:
    audit = boundary_identity(Fraction(1, 4))
    boundary_t = audit["boundary_t"]
    policies = joint_birth_laws(boundary_t)
    widths = (2, 3, 4, 6, 8, 12, 16, 20)
    boundary_rows = [
        analyze_chain(width, Fraction(1, 4), boundary_t, name, law)
        for width in widths
        for name, law in policies.items()
    ]

    # Approach the face from its admissible side at fixed q0.  This tests for a
    # boundary-specific loss of gap rather than the generic 1/K local-update
    # slowdown.
    near_face_t = (Fraction(1, 5), Fraction(21, 100), Fraction(1, 4), Fraction(1, 3))
    near_face_rows = [
        analyze_chain(12, Fraction(1, 4), t_value, "independent", joint_birth_laws(t_value)["independent"])
        for t_value in near_face_t
    ]

    # Move along the equality face toward its only all-zero-retirement endpoint.
    face_roots = (Fraction(1, 2), Fraction(3, 4), Fraction(9, 10), Fraction(99, 100), Fraction(1))
    face_endpoint_rows = []
    for root in face_roots:
        q0 = root * root
        t_value = root / (2 + root)
        face_endpoint_rows.append(
            analyze_chain(12, q0, t_value, "independent", joint_birth_laws(t_value)["independent"])
        )

    boundary_iid = [row for row in boundary_rows if row["policy"] == "independent"]
    gap_scaled_values = [row["width_times_gap"] for row in boundary_iid]
    policy_gap_ratios = []
    for width in widths:
        same_width = [row for row in boundary_rows if row["width"] == width]
        gaps = [row["spectral_gap"] for row in same_width]
        policy_gap_ratios.append(min(gaps) / max(gaps))

    tests = {
        "equality_face_has_only_the_opposite_nonzero_zero_retirement_pair": audit["zero_retirement_unordered_pairs"] == [(1, 2)],
        "zero_retirement_pair_fuses_to_zero_and_is_not_preserved": audit["exceptional_pair_is_self_destroying"],
        "representative_boundary_iid_retirement_is_exactly_43_over_100": audit["iid_input_mean_retirement"] == Fraction(43, 100),
        "all_exact_transition_rows_are_normalized": all(row["maximum_exact_row_sum_residual"] == 0 for row in boundary_rows),
        "all_boundary_chains_are_irreducible_for_every_width_and_correlation_control": all(row["irreducible"] for row in boundary_rows),
        "all_boundary_chains_are_aperiodic": all(row["has_self_loop"] for row in boundary_rows),
        "all_boundary_chains_have_one_recurrent_class": all(row["recurrent_class_count"] == 1 for row in boundary_rows),
        "all_boundary_stationary_retirement_rates_are_strictly_positive": all(row["stationary_mean_retirement"] > 0 for row in boundary_rows),
        "boundary_gap_is_positive_on_every_tested_finite_width": all(row["spectral_gap"] > 1e-10 for row in boundary_rows),
        "every_correlation_policy_control_has_positive_boundary_gap": all(row["spectral_gap"] > 1e-10 for row in boundary_rows),
        "fixed_width_gap_is_not_smaller_on_reaching_the_face": near_face_rows[0]["spectral_gap"] >= near_face_rows[1]["spectral_gap"],
        "retirement_activity_vanishes_at_the_q0_one_endpoint_control": face_endpoint_rows[-1]["stationary_mean_retirement"] < 1e-12,
        "generic_face_points_have_positive_retirement_activity": all(row["stationary_mean_retirement"] > 1e-4 for row in face_endpoint_rows[:-1]),
    }

    verdict = (
        "THE GENERIC LAW/STATE CONE FACE IS NOT A CRITICAL LOCUS IN THE MINIMAL "
        "CHARGE-RESOLVED ACTIVE-FRONT MODEL. At equality the unique zero-retirement "
        "pair 1+2 deterministically fuses to charge 0, so it is self-destroying rather "
        "than absorbing. Exact finite-K chains remain irreducible, aperiodic, and have "
        "positive stationary retirement for three maximally different two-birth "
        "correlation policies. The only inherited gelling point is the closure endpoint "
        "q0=1,t=1/3, where every retirement channel vanishes."
    )

    data = {
        "gate": "law/state cone boundary criticality audit",
        "verdict": verdict,
        "scope": {
            "geometry_variant": "bounded fixed-width active frontier with uniform pair selection",
            "charge_update": "survive: (g,h)->(g+h,b); retire: (g,h)->(b1,b2)",
            "one_birth_state": "p=(t,(1-t)/2,(1-t)/2)",
            "two_birth_controls": list(policies),
            "qualification": "the joint newborn law is a model input because the all-causet Omega is open",
        },
        "analytic_boundary_identity": audit,
        "boundary_width_scan": boundary_rows,
        "fixed_width_near_face_scan": near_face_rows,
        "face_endpoint_scan": face_endpoint_rows,
        "summary": {
            "boundary_width_times_gap_range_independent": [min(gap_scaled_values), max(gap_scaled_values)],
            "minimum_policy_gap_ratio": min(policy_gap_ratios),
            "interpretation": "loss of a one-step uniform retirement floor is not a phase transition; no extra gap collapse is seen at the generic face",
            "remaining_scaling_target": "the q0->1,t->1/3 endpoint, where retirement activity genuinely vanishes",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    width_table = "\n".join(
        f"| {row['width']} | {row['policy']} | {row['state_count']} | "
        f"{row['recurrent_class_count']} | {row['spectral_gap']:.6f} | "
        f"{row['width_times_gap']:.6f} | {row['stationary_mean_retirement']:.6f} |"
        for row in boundary_rows
    )
    near_table = "\n".join(
        f"| {fraction_text(row['t'])} | {float(row['t']-boundary_t):.6f} | "
        f"{row['spectral_gap']:.6f} | {row['stationary_mean_retirement']:.6f} |"
        for row in near_face_rows
    )
    endpoint_table = "\n".join(
        f"| {math.sqrt(float(row['q0'])):.2f} | "
        f"{float(row['q0']):.6f} | {float(row['t']):.6f} | "
        f"{row['spectral_gap']:.6f} | {row['stationary_mean_retirement']:.6f} |"
        for row in face_endpoint_rows
    )

    markdown = f"""# Law/state cone-boundary criticality gate

## Verdict

**{verdict}**

## Exact boundary mechanism

For fixed `q0=1/4`, the equality face is `t=1/5`, `r=2`, with survival
values `(1/4,1/2,1)`.  The only unordered pair with zero retirement is
`(1,2)`.  But its forced survival update is

```text
(1,2) -> (0,b),
```

so the exceptional pair destroys itself and creates a charge-zero handle.
It is not an absorbing sector.  With independent input charges, the exact
one-step mean retirement on this face is `43/100`; loss of the minimum
one-step retirement bound is therefore not loss of retirement activity.

## Exact finite-width charge chains

The chain uses uniform handle-pair selection and the certified fusion update.
The one-newborn marginal is fixed to `p=(t,(1-t)/2,(1-t)/2)`.  The still-open
two-newborn state is not hidden: independent, perfectly equal, and perfectly
conjugate joint births are tested as three extreme correlation controls with
the same marginals.

| K | two-birth policy | states | recurrent classes | spectral gap | K times gap | stationary retirement |
|---:|---|---:|---:|---:|---:|---:|
{width_table}

Every displayed chain is exactly row-normalized, irreducible, aperiodic, and
has one recurrent class.  Thus no closed zero-retirement charge sector appears
at the generic cone face, even under extreme changes of newborn correlation.

## Approach to the face at fixed law scale

For `K=12`, `q0=1/4`, and independent newborns:

| t | distance above face | spectral gap | stationary retirement |
|---:|---:|---:|---:|
{near_table}

The gap remains finite on reaching equality.  Any decrease with `K` is the
ordinary local-update slowdown already present away from the face, not a new
boundary singularity.

## The actual zero-retirement endpoint

Along the equality face write `sqrt(q0)=s`, so `t=s/(2+s)`.  Only the closure
endpoint `s=1` makes all three survival values equal to one:

| s | q0 | t | charge spectral gap | stationary retirement |
|---:|---:|---:|---:|---:|
{endpoint_table}

The charge chain can continue mixing when retirement vanishes, so its spectral
gap is not itself the mass critical observable.  The physically relevant fact
is that stationary retirement tends to zero; at the endpoint the active-mass
process is exactly the previously proved `rho=0` gelling model.

## Consequence

The compatibility cone remains a genuine law/state restriction, but its
generic equality face should be called the **zero-retirement-channel face** or
**loss-of-uniform-ellipticity face**, not a critical surface.  The only
intrinsically selected continuum candidate supplied by this mechanism is its
endpoint `(q0,t)=(1,1/3)`.  Even there, the present evidence establishes a
gelling instability, not a spacetime continuum limit.

Large boundary simulations are therefore rejected.  If this direction is
continued, the next analytic target is endpoint scaling of active mass as
`q0->1` with `K->infinity`, with charge/mass correlations retained.

## Gates

| test | status |
|---|---:|
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"
    markdown += """

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The self-destroying exceptional pair and exact finite transition matrices replace a scaling simulation. |
| 2. Observable well-defined | CLEAN | Recurrent classes, spectral gap, and stationary retirement are properties of the charge transition operator. |
| 3. Smuggled assumptions | FLAG PRICED | The two-newborn joint state is not derived; three extreme fixed-marginal controls are reported separately. |
| 4. Physical vs artifact | CLEAN | Unordered charge counts remove handle labels, birth order, and random-seed dependence. |
| 5. Effect size | CLEAN | The representative face has exact iid retirement `43/100`; numerical gaps and activities are reported directly. |
| 6. Simplest alternative | CLEAN | The result favors the boring explanation: a one-step ellipticity bound was lost, not a phase transition found. |
| 7. Falsifiability | CLEAN | A closed zero-retirement class, boundary-specific gap collapse, or vanishing generic-face activity would reverse the verdict. |

## Reproduction

```text
python working/support_law_state_cone_boundary_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(json_value(data), indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(json.dumps({
        "representative_iid_retirement": fraction_text(audit["iid_input_mean_retirement"]),
        "boundary_width_times_gap_range": [min(gap_scaled_values), max(gap_scaled_values)],
        "minimum_policy_gap_ratio": min(policy_gap_ratios),
        "near_face_gap_ratio": near_face_rows[0]["spectral_gap"] / near_face_rows[1]["spectral_gap"],
        "endpoint_retirement": face_endpoint_rows[-1]["stationary_mean_retirement"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }, indent=2))
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
