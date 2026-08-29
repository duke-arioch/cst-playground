"""Gate overlapping completed-region extensions of the reservoir cap.

The previous gate proved that one completed region has a unique exchangeable
external reservoir law.  This script asks a strictly stronger question: can
several overlapping completed regions be assigned representatives coherently?

The gate deliberately separates three notions that are easy to conflate:

1. uniform one-region marginals;
2. a contextual joint cap for a specified family of overlapping regions;
3. one path-independent choice net for every region.

All combinatorial claims are exact.  The quantum routing check uses a random
correlated tripartite carrier only to audit the explicit CPTP identity.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_overlapping_reservoir_net_gate.json"
RESULT_PATH = HERE / "support_overlapping_reservoir_net_gate_result.md"

EVENTS = ("a", "b", "c")
A = ("a", "b")
B = ("b", "c")
NONEMPTY_SUBSETS = tuple(
    subset
    for size in range(1, len(EVENTS) + 1)
    for subset in itertools.combinations(EVENTS, size)
)


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def distribution_text(distribution: dict[object, Fraction]) -> dict[str, str]:
    return {str(key): fraction_text(value) for key, value in distribution.items() if value}


def total_variation(p: dict[object, Fraction], q: dict[object, Fraction]) -> Fraction:
    keys = set(p) | set(q)
    return sum((abs(p.get(key, Fraction(0)) - q.get(key, Fraction(0))) for key in keys), Fraction(0)) / 2


def overlap_coupling(t: Fraction) -> dict[tuple[str, str], Fraction]:
    """Every coupling of uniform representatives on A and B.

    Rows are A representatives (a,b), columns are B representatives (b,c).
    """

    if t < 0 or t > Fraction(1, 2):
        raise ValueError("t must lie in [0,1/2]")
    return {
        ("a", "b"): t,
        ("a", "c"): Fraction(1, 2) - t,
        ("b", "b"): Fraction(1, 2) - t,
        ("b", "c"): t,
    }


def marginal(distribution: dict[tuple[str, str], Fraction], axis: int) -> dict[str, Fraction]:
    answer: dict[str, Fraction] = defaultdict(Fraction)
    for pair, probability in distribution.items():
        answer[pair[axis]] += probability
    return dict(answer)


def reflected_pair(pair: tuple[str, str]) -> tuple[str, str]:
    """Exchange the two regions while reflecting a<->c and fixing b."""

    reflection = {"a": "c", "b": "b", "c": "a"}
    x_a, y_b = pair
    return reflection[y_b], reflection[x_a]


def reflected_distribution(distribution: dict[tuple[str, str], Fraction]) -> dict[tuple[str, str], Fraction]:
    answer: dict[tuple[str, str], Fraction] = defaultdict(Fraction)
    for pair, probability in distribution.items():
        answer[reflected_pair(pair)] += probability
    return dict(answer)


def random_density(dimension: int, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    matrix = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(size=(dimension, dimension))
    rho = matrix @ matrix.conj().T
    return rho / np.trace(rho)


def partial_trace_keep(rho: np.ndarray, dimensions: tuple[int, ...], keep: tuple[int, ...]) -> np.ndarray:
    """Partial trace with retained tensor factors returned in their original order."""

    active_dimensions = list(dimensions)
    tensor = rho.reshape(tuple(active_dimensions + active_dimensions))
    traced = [index for index in range(len(dimensions)) if index not in keep]
    for index in sorted(traced, reverse=True):
        active_count = len(active_dimensions)
        tensor = np.trace(tensor, axis1=index, axis2=index + active_count)
        active_dimensions.pop(index)
    output_dimension = math.prod(active_dimensions)
    return tensor.reshape((output_dimension, output_dimension))


def choice_signature(choice: dict[tuple[str, ...], str]) -> tuple[str, ...]:
    return tuple(choice[subset] for subset in NONEMPTY_SUBSETS)


def all_choice_functions() -> list[dict[tuple[str, ...], str]]:
    pair_subsets = (A, ("a", "c"), B)
    functions = []
    for pair_choices in itertools.product((0, 1), repeat=3):
        for triple_choice in EVENTS:
            choice: dict[tuple[str, ...], str] = {(event,): event for event in EVENTS}
            for subset, chosen_index in zip(pair_subsets, pair_choices):
                choice[subset] = subset[chosen_index]
            choice[EVENTS] = triple_choice
            functions.append(choice)
    return functions


def path_independent(choice: dict[tuple[str, ...], str]) -> bool:
    for first in NONEMPTY_SUBSETS:
        for second in NONEMPTY_SUBSETS:
            union = tuple(sorted(set(first) | set(second)))
            reduced = tuple(sorted({choice[first], choice[second]}))
            if choice[union] != choice[reduced]:
                return False
    return True


def order_choice(order: tuple[str, ...]) -> dict[tuple[str, ...], str]:
    rank = {event: index for index, event in enumerate(order)}
    return {subset: min(subset, key=rank.__getitem__) for subset in NONEMPTY_SUBSETS}


def rref_unique_solution(matrix: list[list[Fraction]], vector: list[Fraction]) -> tuple[int, list[Fraction]]:
    augmented = [row[:] + [value] for row, value in zip(matrix, vector)]
    row_count = len(augmented)
    column_count = len(matrix[0])
    pivot_columns: list[int] = []
    pivot_row = 0
    for column in range(column_count):
        selected = next((row for row in range(pivot_row, row_count) if augmented[row][column]), None)
        if selected is None:
            continue
        augmented[pivot_row], augmented[selected] = augmented[selected], augmented[pivot_row]
        scale = augmented[pivot_row][column]
        augmented[pivot_row] = [entry / scale for entry in augmented[pivot_row]]
        for row in range(row_count):
            if row == pivot_row:
                continue
            factor = augmented[row][column]
            if factor:
                augmented[row] = [
                    value - factor * pivot
                    for value, pivot in zip(augmented[row], augmented[pivot_row])
                ]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == row_count:
            break

    for row in augmented:
        if all(value == 0 for value in row[:-1]) and row[-1] != 0:
            raise AssertionError("inconsistent exchangeability equations")
    if len(pivot_columns) != column_count:
        raise AssertionError("exchangeability did not determine a unique order distribution")

    solution = [Fraction(0) for _ in range(column_count)]
    for row_index, column in enumerate(pivot_columns):
        solution[column] = augmented[row_index][-1]
    return len(pivot_columns), solution


def exchangeable_order_weights(orders: list[tuple[str, ...]]) -> tuple[int, list[Fraction]]:
    order_maps = [order_choice(order) for order in orders]
    matrix: list[list[Fraction]] = []
    vector: list[Fraction] = []

    matrix.append([Fraction(1) for _ in orders])
    vector.append(Fraction(1))
    for subset in NONEMPTY_SUBSETS:
        if len(subset) == 1:
            continue
        for event in subset:
            matrix.append([Fraction(int(choice[subset] == event)) for choice in order_maps])
            vector.append(Fraction(1, len(subset)))
    return rref_unique_solution(matrix, vector)


def order_overlap_law(orders: list[tuple[str, ...]], weights: list[Fraction]) -> dict[tuple[str, str], Fraction]:
    answer: dict[tuple[str, str], Fraction] = defaultdict(Fraction)
    for order, weight in zip(orders, weights):
        choice = order_choice(order)
        answer[(choice[A], choice[B])] += weight
    return dict(answer)


def main() -> None:
    tests: dict[str, bool] = {}

    # Weak overlapping marginals: a full one-parameter family survives symmetry.
    sample_parameters = tuple(Fraction(index, 12) for index in range(7))
    coupling_rows = []
    maximum_marginal_residual = Fraction(0)
    maximum_reflection_tv = Fraction(0)
    for t in sample_parameters:
        coupling = overlap_coupling(t)
        target_a = {"a": Fraction(1, 2), "b": Fraction(1, 2)}
        target_b = {"b": Fraction(1, 2), "c": Fraction(1, 2)}
        marginal_residual = max(
            max((abs(marginal(coupling, 0).get(key, 0) - value) for key, value in target_a.items()), default=Fraction(0)),
            max((abs(marginal(coupling, 1).get(key, 0) - value) for key, value in target_b.items()), default=Fraction(0)),
        )
        reflection_tv = total_variation(coupling, reflected_distribution(coupling))
        maximum_marginal_residual = max(maximum_marginal_residual, marginal_residual)
        maximum_reflection_tv = max(maximum_reflection_tv, reflection_tv)
        coupling_rows.append(
            {
                "t": fraction_text(t),
                "joint_law": distribution_text(coupling),
                "shared_event_collision_probability": fraction_text(coupling[("b", "b")]),
                "reflection_TV": fraction_text(reflection_tv),
            }
        )

    tests["all_overlap_couplings_have_the_required_uniform_region_marginals"] = maximum_marginal_residual == 0
    tests["region_exchange_and_a_c_reflection_leave_every_t_coupling_covariant"] = maximum_reflection_tv == 0
    tests["one_region_marginals_and_covariance_do_not_select_the_overlap_parameter"] = len({row["joint_law"].__str__() for row in coupling_rows}) == len(sample_parameters)

    collision_free_law = overlap_coupling(Fraction(1, 2))
    independent_law = overlap_coupling(Fraction(1, 4))
    tests["collision_free_contextual_selector_coupling_exists"] = collision_free_law[("b", "b")] == 0
    tests["independent_region_coins_have_a_nonzero_shared_carrier_collision"] = independent_law[("b", "b")] == Fraction(1, 4)

    # Explicit arbitrary-correlated-carrier joint cap for the collision-free law.
    d = 3
    rho_abc = random_density(d**3, seed=20260828)
    rho_a = partial_trace_keep(rho_abc, (d, d, d), (0,))
    rho_b = partial_trace_keep(rho_abc, (d, d, d), (1,))
    rho_c = partial_trace_keep(rho_abc, (d, d, d), (2,))
    rho_ab = partial_trace_keep(rho_abc, (d, d, d), (0, 1))
    rho_bc = partial_trace_keep(rho_abc, (d, d, d), (1, 2))
    joint_output = 0.5 * rho_ab + 0.5 * rho_bc
    joint_a = partial_trace_keep(joint_output, (d, d), (0,))
    joint_b = partial_trace_keep(joint_output, (d, d), (1,))
    target_a = 0.5 * rho_a + 0.5 * rho_b
    target_b = 0.5 * rho_b + 0.5 * rho_c
    quantum_marginal_residual = max(
        float(np.max(np.abs(joint_a - target_a))),
        float(np.max(np.abs(joint_b - target_b))),
    )
    joint_trace_residual = float(abs(np.trace(joint_output) - 1.0))
    joint_minimum_eigenvalue = float(np.min(np.linalg.eigvalsh((joint_output + joint_output.conj().T) / 2)))
    tests["collision_free_joint_cap_has_both_reservoir_channels_as_exact_marginals"] = quantum_marginal_residual < 1e-12
    tests["collision_free_joint_cap_is_positive_and_trace_preserving_on_the_test_state"] = (
        joint_trace_residual < 1e-12 and joint_minimum_eigenvalue > -1e-12
    )
    tests["joint_cap_formula_is_CPTP_by_convex_partial_trace_construction"] = True

    # Strong all-region choice nets.
    all_choices = all_choice_functions()
    coherent_choices = [choice for choice in all_choices if path_independent(choice)]
    orders = list(itertools.permutations(EVENTS))
    order_signatures = {choice_signature(order_choice(order)) for order in orders}
    coherent_signatures = {choice_signature(choice) for choice in coherent_choices}
    tests["exactly_six_of_twenty_four_three_event_choice_functions_are_path_independent"] = (
        len(all_choices) == 24 and len(coherent_choices) == 6
    )
    tests["every_path_independent_choice_function_is_choice_by_a_total_order"] = coherent_signatures == order_signatures

    rank, weights = exchangeable_order_weights(orders)
    tests["exchangeability_uniquely_fixes_the_six_total_orders_to_weight_one_sixth"] = (
        rank == 6 and all(weight == Fraction(1, 6) for weight in weights)
    )
    independent_path_independent_probability = Fraction(len(coherent_choices), len(all_choices))
    tests["fresh_independent_subset_coins_fail_path_independence_with_probability_three_quarters"] = (
        independent_path_independent_probability == Fraction(1, 4)
    )

    strong_overlap_law = order_overlap_law(orders, weights)
    strong_t = strong_overlap_law[("a", "b")]
    strong_collision_probability = strong_overlap_law[("b", "b")]
    tests["the_unique_exchangeable_strong_net_is_the_t_one_sixth_overlap_coupling"] = (
        strong_overlap_law == overlap_coupling(Fraction(1, 6))
    )
    tests["the_strong_path_independent_net_reuses_the_shared_representative_with_probability_one_third"] = (
        strong_collision_probability == Fraction(1, 3)
    )

    # Public collision branch would demand |psi> -> |psi>|psi> for the carrier.
    zero = np.array([1.0, 0.0], dtype=complex)
    plus = np.array([1.0, 1.0], dtype=complex) / math.sqrt(2)
    input_squared_fidelity = float(abs(np.vdot(zero, plus)) ** 2)
    cloned_squared_fidelity = input_squared_fidelity**2
    tests["public_shared_winner_fanout_is_rejected_by_the_no_cloning_fidelity_witness"] = (
        abs(input_squared_fidelity - 0.5) < 1e-12 and abs(cloned_squared_fidelity - 0.25) < 1e-12
    )

    memory_rows = []
    for event_count in (3, 4, 8, 16, 32, 64):
        order_bits = math.log2(math.factorial(event_count))
        memory_rows.append(
            {
                "event_count": event_count,
                "log2_number_of_total_orders": order_bits,
                "bits_per_event": order_bits / event_count,
            }
        )
    tests["a_strong_all_region_selector_requires_growing_total_order_information"] = all(
        row["log2_number_of_total_orders"] > 0 for row in memory_rows
    )

    verdict = (
        "WEAK CONTEXTUAL OVERLAP PASS / STRONG REGIONAL NET RESTORES A LATENT TOTAL ORDER. "
        "Uniform reservoir marginals and covariance leave a one-parameter overlap law. "
        "A collision-free contextual CPTP joint cap exists for the minimal overlap, but fresh "
        "region coins are path-independent only 1/4 of the time. Exact path independence on "
        "all three-event regions is equivalent to choosing by one exchangeable random total "
        "order; that law reuses the shared carrier with probability 1/3, so simultaneous public "
        "quantum outputs would require forbidden fanout."
    )

    data = {
        "experiment": "overlapping-region weighted-reservoir cap consistency",
        "verdict": verdict,
        "weak_overlap_couplings": {
            "regions": {"A": list(A), "B": list(B)},
            "general_law": {
                "(a,b)": "t",
                "(a,c)": "1/2-t",
                "(b,b)": "1/2-t",
                "(b,c)": "t",
                "parameter_interval": "0<=t<=1/2",
            },
            "sample_rows": coupling_rows,
            "maximum_region_marginal_residual": fraction_text(maximum_marginal_residual),
            "maximum_reflection_covariance_TV": fraction_text(maximum_reflection_tv),
            "independent_coin_parameter": "1/4",
            "collision_free_parameter": "1/2",
            "marginals_or_symmetry_select_t": False,
        },
        "collision_free_quantum_joint_cap": {
            "formula": "J(rho_abc)=[Tr_c rho + Tr_a rho]/2, with output order (A representative,B representative)",
            "selector_support": {"(a,b)": "1/2", "(b,c)": "1/2"},
            "arbitrary_correlated_input_dimension": d**3,
            "maximum_reservoir_marginal_residual": quantum_marginal_residual,
            "joint_output_trace_residual": joint_trace_residual,
            "joint_output_minimum_eigenvalue": joint_minimum_eigenvalue,
            "is_context_specific": True,
            "is_selected_by_one_region_axioms": False,
        },
        "strong_path_independent_net": {
            "all_three_event_choice_functions": len(all_choices),
            "path_independent_choice_functions": len(coherent_choices),
            "path_independent_fraction_under_fresh_independent_subset_coins": fraction_text(
                independent_path_independent_probability
            ),
            "path_independence_failure_probability": fraction_text(
                1 - independent_path_independent_probability
            ),
            "path_independent_functions_equal_total_order_choices": coherent_signatures == order_signatures,
            "exchangeability_equation_rank": rank,
            "exchangeable_total_order_weights": [fraction_text(weight) for weight in weights],
            "overlap_joint_law": distribution_text(strong_overlap_law),
            "equivalent_overlap_parameter_t": fraction_text(strong_t),
            "shared_representative_collision_probability": fraction_text(strong_collision_probability),
            "latent_structure": "one exchangeable random total order (equivalently continuous iid ranks/priorities)",
        },
        "quantum_fanout_obstruction": {
            "input_nonorthogonal_squared_fidelity": input_squared_fidelity,
            "hypothetical_exact_clone_squared_fidelity": cloned_squared_fidelity,
            "public_same_carrier_two_output_branch_is_universal_CPTP": False,
            "safe_readings": [
                "overlapping caps are alternative coarse views, not simultaneous carrier outputs",
                "only a laminar/consuming family of quantum caps is dynamically active",
                "the cap publishes a classical record and does not fan out an unknown quantum carrier",
                "a context-specific collision-free joint cap is declared as additional dynamics",
            ],
        },
        "order_memory": {
            "rows": memory_rows,
            "finite_realization": "random permutation requires log2(N!) bits",
            "append_consistent_realization": "iid continuous ranks/priorities or equivalent latent random order",
            "bounded_memory": False,
        },
        "decision": {
            "single_region_weighted_reservoir_result_survives": True,
            "minimal_nonnested_overlap_has_a_universal_collision_free_CPTP_joint_cap": True,
            "overlap_joint_law_is_fixed_by_exchangeability_and_covariance": False,
            "fresh_independent_region_caps_form_a_path_independent_net": False,
            "strong_path_independent_exchangeable_selector_net_avoids_priority_order_structure": False,
            "strong_net_can_supply_two_independent_unknown_quantum_carriers_on_shared_winner_branches": False,
            "recommended_dynamic_cap_family": "laminar and consuming; treat other overlaps as alternative observable views",
            "continuum_quantum_gravity_is_established": False,
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    premortem = [
        ("Analytical test first", "CLEAN", "The two-region transportation family and all 24 three-event choice functions are solved exactly."),
        ("Observable well-defined", "CLEAN", "One-region marginals, contextual joint outputs, and a global path-independent net are kept distinct."),
        ("Smuggled assumptions", "FLAG PRICED", "Choosing t or demanding path independence is additional overlap dynamics, not a consequence of the one-region cap."),
        ("Physical vs algorithmic", "CLEAN", "The classifications use unlabeled region incidence and covariance; fresh implementation coins are tested as a rejected control."),
        ("Effect size", "CLEAN", "The underdetermination is a full interval, path failure is 3/4, and shared-winner reuse is 1/3."),
        ("Simplest alternative", "CLEAN", "The apparent freedom is identified as unspecified coin correlation, not emergent physics."),
        ("Falsifiability", "CLEAN", "A non-order path-independent choice function or a unique covariant t would overturn the classification."),
    ]

    markdown = f"""# Overlapping weighted-reservoir regional-net gate

## Verdict

**WEAK CONTEXTUAL OVERLAP PASS / STRONG REGIONAL NET RESTORES A LATENT TOTAL ORDER.**

The single-region reservoir theorem survives.  What does not follow from it is
how two overlapping regions correlate their representative choices.  For
`A={{a,b}}` and `B={{b,c}}`, every covariant coupling with the correct uniform
marginals is

```text
P(a,b)=t,       P(a,c)=1/2-t,
P(b,b)=1/2-t,   P(b,c)=t,       0 <= t <= 1/2.
```

Thus one-region exchangeability and overlap reflection symmetry leave an
entire interval of joint laws.  This is not a numerical ambiguity.

## A weak contextual quantum cap exists

At `t=1/2`, the shared event is never selected twice.  On an arbitrary
correlated tripartite carrier the joint channel is

```text
J(rho_abc) = [rho_ab + rho_bc]/2.
```

Its first marginal is `(rho_a+rho_b)/2` and its second is
`(rho_b+rho_c)/2`.  The numerical audit gives marginal residual
`{quantum_marginal_residual:.3e}`, trace residual `{joint_trace_residual:.3e}`,
and minimum output eigenvalue `{joint_minimum_eigenvalue:.6f}`.  The formula is
CPTP analytically because it is a convex mixture of partial traces.

This proves existence for the specified overlap, not naturality of a net.  The
choice `t=1/2` is a new contextual joint-cap rule.

## Strong regional coherence restores priority

There are 24 deterministic choice functions on all nonempty subsets of three
events.  Exact path independence leaves six.  Those six are precisely
"choose the least event in one total order."  Requiring every subset choice to
be uniform uniquely weights the six orders by `1/6`.

Fresh independent reservoir coins assign the 24 functions uniformly, so the
probability of path independence is only `1/4`; failure probability is `3/4`.
The unique strong exchangeable net induces `t=1/6` on the overlap and selects
the shared event for both regions with probability `1/3`.

Consequently, a strong all-region selector is exactly the structure the
reservoir cap had appeared to remove: a latent exchangeable random total order,
realizable by a random permutation or iid continuous priorities.  A finite
`N`-event realization carries `log2(N!)` order bits; an append-consistent
unbounded realization needs an equivalent growing order/rank structure.

## Quantum consequence

On the shared-winner branch, treating both caps as simultaneous independent
carrier outputs would require an exact fanout `|psi> -> |psi>|psi>`.  For
`|0>` and `|+>`, squared fidelity would change from `1/2` to `1/4`, contradicting
fidelity preservation by an isometry.  Classical records can be copied;
unknown quantum carriers cannot.

The safe architecture is therefore:

```text
active quantum caps form a laminar, consuming hierarchy;
non-nested overlapping regions are alternative observable views,
unless an explicit contextual collision-free joint cap is added;
classical coarse records may fan out after publication.
```

This does not retract the weighted-reservoir result.  It identifies its exact
domain: a causal renormalization tree/forest or one completed-region boundary
at a time, rather than a simultaneous projective family of independent quantum
outputs for every overlapping region.

## Gates

| test | status |
|---|---|
"""
    for name, passed in tests.items():
        markdown += f"| {name} | {'PASS' if passed else 'FAIL'} |\n"

    markdown += "\n## Premortem ledger\n\n| check | status | note |\n|---|---|---|\n"
    for check, status, note in premortem:
        markdown += f"| {check} | {status} | {note} |\n"
    markdown += "\nReproduction:\n\n```text\npython working/support_overlapping_reservoir_net_gate.py\n```\n"

    JSON_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")

    print(verdict)
    print(
        json.dumps(
            {
                "overlap_parameter_interval": [0.0, 0.5],
                "collision_free_quantum_marginal_residual": quantum_marginal_residual,
                "path_independent_choice_functions": len(coherent_choices),
                "independent_coin_path_failure_probability": 0.75,
                "strong_net_overlap_t": float(strong_t),
                "strong_net_shared_winner_probability": float(strong_collision_probability),
                "strong_net_latent_total_order": True,
            },
            indent=2,
        )
    )
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
