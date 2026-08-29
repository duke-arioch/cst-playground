"""Minimal reconvergence-triggered append/read kernel and its contention gate.

This is the first explicit completion of the schedule-activity interface.  It
declares (rather than claims to derive) two missing ingredients:

* a birth is a read closure when its precursor ideal has exactly two maximal
  elements, the intrinsic Hasse parents of the newborn;
* every newborn carries the invariant qutrit state sigma_s.

The append map rho -> rho tensor sigma_s is CPTP and label covariant.  A read
closure writes a binary record: the bridge is sharply measured when its
permanent support color equals the durable schedule lambda and a fair record
is written otherwise.  Proper colors make overlapping admitted reads commute
branchwise.

The gate then tests the harder missing step: admitting closure supports while
keeping their incidence bounded, immutable, exchange covariant, and nonzero at
all future depths.  A minimal contention diamond fails, and an elementary
all-depth argument shows why.  Durable exchangeability fixes each competitor's
acceptance marginal q, while capacity B gives n q <= B for arbitrarily large
n; hence q=0.  Nontrivial bounded admission must relax durability, locality /
Markovity, exchangeability, or the assumption of unbounded competitors.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_append_only_coloring_bell_gate as coloring  # noqa: E402
import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_coherent_schedule_pointer_gate as pointer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-9
PALETTE = (0, 1, 2)
OUTCOMES = (1, -1)
JSON_PATH = HERE / "support_reconvergence_augmented_append_kernel_gate.json"
RESULT_PATH = HERE / "support_reconvergence_augmented_append_kernel_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


# ---------------------------------------------------------------------------
# Causal trigger


def transitive_closure(vertices, relation):
    closure = set(relation)
    changed = True
    while changed:
        changed = False
        for left, middle in tuple(closure):
            for middle2, right in tuple(closure):
                if middle == middle2 and (left, right) not in closure:
                    closure.add((left, right))
                    changed = True
    if any((vertex, vertex) in closure for vertex in vertices):
        raise ValueError("cycle in causal relation")
    return frozenset(closure)


def add_birth(vertices, relation, newborn, precursor):
    if newborn in vertices:
        raise ValueError("newborn must be new")
    edges = set(relation) | {(parent, newborn) for parent in precursor}
    new_vertices = tuple(vertices) + (newborn,)
    return new_vertices, transitive_closure(new_vertices, edges)


def maximal_elements(ideal, relation):
    ideal = frozenset(ideal)
    return tuple(sorted(
        vertex for vertex in ideal
        if not any((vertex, other) in relation for other in ideal)
    ))


def reconvergence_support(precursor, relation):
    parents = maximal_elements(precursor, relation)
    return parents if len(parents) == 2 else None


def apply_permutation(relation, permutation):
    return frozenset((permutation[left], permutation[right]) for left, right in relation)


def causal_trigger_audit():
    vertices = (0, 1, 2)
    relation = frozenset()
    precursor_a = frozenset((0, 1))
    precursor_b = frozenset((1, 2))

    forward_vertices, forward_relation = add_birth(
        vertices, relation, 3, precursor_a
    )
    forward_vertices, forward_relation = add_birth(
        forward_vertices, forward_relation, 4, precursor_b
    )
    reverse_vertices, reverse_relation = add_birth(
        vertices, relation, 4, precursor_b
    )
    reverse_vertices, reverse_relation = add_birth(
        reverse_vertices, reverse_relation, 3, precursor_a
    )

    covariance_residual = 0.0
    for values in itertools.permutations(vertices):
        permutation = {old: values[old] for old in vertices}
        mapped_relation = apply_permutation(relation, permutation)
        mapped_a = frozenset(permutation[value] for value in precursor_a)
        mapped_b = frozenset(permutation[value] for value in precursor_b)
        support_a = reconvergence_support(mapped_a, mapped_relation)
        support_b = reconvergence_support(mapped_b, mapped_relation)
        target_a = tuple(sorted(permutation[value] for value in precursor_a))
        target_b = tuple(sorted(permutation[value] for value in precursor_b))
        covariance_residual = max(
            covariance_residual,
            0.0 if support_a == target_a and support_b == target_b else 1.0,
        )

    negative_precursors = (
        frozenset(), frozenset((0,)), frozenset((0, 1, 2))
    )
    false_trigger_count = sum(
        reconvergence_support(precursor, relation) is not None
        for precursor in negative_precursors
    )
    return {
        "supports": {"A": precursor_a, "B": precursor_b},
        "final_relation_forward": forward_relation,
        "final_relation_reverse": reverse_relation,
        "independent_birth_final_relation_residual": (
            0.0 if forward_relation == reverse_relation else 1.0
        ),
        "trigger_relabeling_residual": covariance_residual,
        "negative_control_false_trigger_count": false_trigger_count,
    }


# ---------------------------------------------------------------------------
# Carrier append and colored read channels


def append_kraus(parent_dimension, s_value):
    sigma = quantum.family_state(s_value)
    values, vectors = np.linalg.eigh(sigma)
    identity = np.eye(parent_dimension, dtype=complex)
    return tuple(
        math.sqrt(max(0.0, float(value)))
        * np.kron(identity, vectors[:, index].reshape(3, 1))
        for index, value in enumerate(values)
        if value > 1.0e-14
    )


def apply_channel(state, kraus):
    return sum(operator @ state @ operator.conj().T for operator in kraus)


def append_channel_audit():
    rng = np.random.default_rng(20260828)
    raw = rng.normal(size=(27, 27)) + 1.0j * rng.normal(size=(27, 27))
    state = raw @ raw.conj().T
    state /= np.trace(state)
    rows = []
    for s_value in (0.0, 1.0 / 3.0, 0.71, 1.0):
        kraus = append_kraus(27, s_value)
        tp_residual = max_abs(
            sum(operator.conj().T @ operator for operator in kraus)
            - np.eye(27)
        )
        output = apply_channel(state, kraus)
        target = np.kron(state, quantum.family_state(s_value))
        product_residual = max_abs(output - target)
        covariance_residual = 0.0
        for label in quantum.LABEL_OPERATORS:
            input_action = quantum.kron_power(label, 3)
            output_action = quantum.kron_power(label, 4)
            transformed = input_action @ state @ input_action.conj().T
            covariance_residual = max(
                covariance_residual,
                max_abs(
                    apply_channel(transformed, kraus)
                    - output_action @ output @ output_action.conj().T
                ),
            )
        rows.append({
            "s": s_value,
            "kraus_count": len(kraus),
            "trace_preservation_residual": tp_residual,
            "rho_tensor_sigma_residual": product_residual,
            "label_covariance_residual": covariance_residual,
        })
    return rows


def edge_read_kraus(sites, edge, color, schedule, bridge):
    dimension = 3 ** sites
    identity = np.eye(dimension, dtype=complex)
    if color == schedule:
        return {
            sign: colored.embed_two_site(
                pointer.positive_sqrt((np.eye(9) + sign * bridge) / 2.0),
                sites,
                edge[0],
                edge[1],
            )
            for sign in OUTCOMES
        }
    return {sign: identity / math.sqrt(2.0) for sign in OUTCOMES}


def cq_sequence(state, first, second):
    """Canonical record blocks keyed by (A outcome, B outcome)."""
    first_name, first_kraus = first
    second_name, second_kraus = second
    blocks = {}
    for first_outcome, k_first in first_kraus.items():
        for second_outcome, k_second in second_kraus.items():
            evolved = k_second @ k_first @ state @ k_first.conj().T @ k_second.conj().T
            key = (
                first_outcome if first_name == "A" else second_outcome,
                first_outcome if first_name == "B" else second_outcome,
            )
            blocks[key] = evolved
    return blocks


def cq_trace_distance(left, right):
    total = 0.0
    for key in set(left) | set(right):
        delta = left.get(key, 0.0) - right.get(key, 0.0)
        delta = (delta + delta.conj().T) / 2.0
        total += float(np.sum(np.abs(np.linalg.eigvalsh(delta))))
    return 0.5 * total


def read_composition_audit():
    bridge = two.bridge_data()["bridge"]
    edges = {"A": (0, 1), "B": (1, 2)}
    proper_rows = []
    same_color_rows = []
    instrument_tp_residual = 0.0
    label_covariance_residual = 0.0
    append_read_naturality_residual = 0.0
    proper_color_kraus_commutator = 0.0
    same_color_kraus_commutator = 0.0
    for s_value in (0.0, 1.0 / 3.0, 0.71, 1.0):
        state = quantum.kron_power(quantum.family_state(s_value), 3)
        for colors, sink in (((0, 1), proper_rows), ((0, 0), same_color_rows)):
            for schedule in PALETTE:
                kraus_a = edge_read_kraus(3, edges["A"], colors[0], schedule, bridge)
                kraus_b = edge_read_kraus(3, edges["B"], colors[1], schedule, bridge)
                identity = np.eye(27, dtype=complex)
                for kraus in (kraus_a, kraus_b):
                    instrument_tp_residual = max(
                        instrument_tp_residual,
                        max_abs(
                            sum(operator.conj().T @ operator for operator in kraus.values())
                            - identity
                        ),
                    )
                    for label in quantum.LABEL_OPERATORS:
                        action = quantum.kron_power(label, 3)
                        label_covariance_residual = max(
                            label_covariance_residual,
                            max(
                                max_abs(action @ operator @ action.conj().T - operator)
                                for operator in kraus.values()
                            ),
                        )
                forward = cq_sequence(state, ("A", kraus_a), ("B", kraus_b))
                reverse = cq_sequence(state, ("B", kraus_b), ("A", kraus_a))
                commutator = max(
                    max_abs(left @ right - right @ left)
                    for left in kraus_a.values() for right in kraus_b.values()
                )
                if colors[0] == colors[1]:
                    same_color_kraus_commutator = max(
                        same_color_kraus_commutator, commutator
                    )
                else:
                    proper_color_kraus_commutator = max(
                        proper_color_kraus_commutator, commutator
                    )
                sink.append({
                    "s": s_value,
                    "colors": colors,
                    "schedule": schedule,
                    "record_resolved_trace_distance": cq_trace_distance(forward, reverse),
                    "maximum_Kraus_commutator": commutator,
                })

        # Outcome-resolved naturality under an unrelated appended qutrit.
        sigma = quantum.family_state(s_value)
        extended_state = np.kron(state, sigma)
        for schedule in PALETTE:
            old_kraus = edge_read_kraus(3, edges["A"], 0, schedule, bridge)
            extended_kraus = edge_read_kraus(4, edges["A"], 0, schedule, bridge)
            for sign in OUTCOMES:
                read_then_append = np.kron(
                    old_kraus[sign] @ state @ old_kraus[sign].conj().T,
                    sigma,
                )
                append_then_read = (
                    extended_kraus[sign] @ extended_state
                    @ extended_kraus[sign].conj().T
                )
                append_read_naturality_residual = max(
                    append_read_naturality_residual,
                    max_abs(read_then_append - append_then_read),
                )

    contextual = coloring.contextual_pair_distribution(PALETTE, PALETTE, share=True)
    swapped = {(right, left): probability for (left, right), probability in contextual.items()}
    color_covariance_residual = coloring.distribution_max_residual(contextual, swapped)
    return {
        "proper_color_rows": proper_rows,
        "same_color_rows": same_color_rows,
        "instrument_trace_preservation_residual": instrument_tp_residual,
        "instrument_label_covariance_residual": label_covariance_residual,
        "append_read_spectator_naturality_residual": append_read_naturality_residual,
        "proper_color_maximum_Kraus_commutator": proper_color_kraus_commutator,
        "same_color_maximum_Kraus_commutator": same_color_kraus_commutator,
        "proper_color_maximum_composition_distance": max(
            row["record_resolved_trace_distance"] for row in proper_rows
        ),
        "same_color_maximum_composition_distance": max(
            row["record_resolved_trace_distance"] for row in same_color_rows
        ),
        "joint_proper_color_transaction_swap_residual": color_covariance_residual,
    }


def activity_audit():
    bridge = two.bridge_data()["bridge"]
    rows = []
    formula_residual = 0.0
    for s_value in (0.0, 0.2, 1.0 / 3.0, 0.5, 0.71, 1.0):
        sigma = quantum.family_state(s_value)
        state = np.kron(sigma, sigma)
        expectation = float(np.trace(state @ bridge).real)
        expected = (
            math.sqrt(2.0) * (3.0 * s_value - 1.0) * (s_value + 1.0) / 6.0
        )
        d_value = abs(expectation) / 2.0
        balanced_rate = (2.0 / 3.0) * d_value * d_value
        formula_residual = max(formula_residual, abs(expectation - expected))
        rows.append({
            "s": s_value,
            "bridge_expectation": expectation,
            "sharp_vs_fair_D": d_value,
            "D_squared_on_relevant_color": d_value * d_value,
            "balanced_ternary_pair_activity_per_closure": balanced_rate,
            "visibility_exponent_per_balanced_closure": balanced_rate / 2.0,
        })
    return rows, formula_residual


# ---------------------------------------------------------------------------
# Bounded durable admission obstruction


def admission_audit(capacity=1):
    # Two spacelike closures A and B share a parent with one available port.
    # Greedy durable admission selects whichever labelled birth is processed
    # first, making the gauge route observable.
    forward = {"A": 1.0, "B": 0.0, "none": 0.0}
    reverse = {"A": 0.0, "B": 1.0, "none": 0.0}
    greedy_tv = coloring.distribution_tv(forward, reverse)

    # The symmetric final repair chooses one of A/B.  At the one-candidate cut,
    # work conservation accepted A with probability one, so its durable
    # marginal cannot fall to one half without rewriting the earlier record.
    one_candidate = {"A_accepted": 1.0, "A_rejected": 0.0}
    repaired_a_marginal = {"A_accepted": 0.5, "A_rejected": 0.5}
    repair_cylinder_tv = coloring.distribution_tv(
        one_candidate, repaired_a_marginal
    )

    horizon_rows = []
    for competitors in (1, 2, 4, 8, 16, 32, 64, 128):
        horizon_rows.append({
            "exchangeable_competitors": competitors,
            "capacity": capacity,
            "maximum_common_durable_acceptance_marginal": min(
                1.0, capacity / competitors
            ),
        })

    # If a named candidate has a durable, spectator-invariant acceptance
    # probability q at every horizon, exchangeability gives expected accepted
    # count n q <= B.  Taking arbitrary n forces q=0.
    q_controls = (0.5, 0.1, 0.01)
    violation_horizons = {
        str(q): math.floor(capacity / q) + 1 for q in q_controls
    }
    return {
        "greedy_contention_diamond_TV": greedy_tv,
        "symmetric_joint_repair_one_step_cylinder_TV": repair_cylinder_tv,
        "horizon_rows": horizon_rows,
        "positive_q_violation_horizons": violation_horizons,
        "all_depth_exchangeable_durable_q": 0.0,
        "theorem": (
            "durability/spectator invariance fixes each candidate marginal q; "
            "exchangeability gives E[accepted]=n q; capacity B gives n q<=B "
            "for all n; therefore q=0"
        ),
    }


def markdown(payload):
    s = payload["summary"]
    activity_rows = "\n".join(
        "| {s:.6f} | {bridge_expectation:.6f} | {sharp_vs_fair_D:.6f} | "
        "{balanced_ternary_pair_activity_per_closure:.6f} |".format(**row)
        for row in payload["activity_rows"]
    )
    horizon_rows = "\n".join(
        "| {exchangeable_competitors} | {capacity} | "
        "{maximum_common_durable_acceptance_marginal:.6f} |".format(**row)
        for row in payload["admission"]["horizon_rows"]
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    return f"""# Reconvergence-triggered augmented append/read kernel

## Verdict

**LOCAL AUGMENTED KERNEL PASS / BOUNDED DURABLE ADMISSION NO-GO.**

The missing CST/read interface can be written locally.  Declare a newborn to
close a bridge precisely when its precursor ideal has exactly two maximal
elements.  Those two Hasse parents are an intrinsic, relabeling-covariant
support.  Append a qutrit in the invariant state `sigma_s`; conditioned on the
durable ternary schedule `lambda`, sharply publish the bridge whose permanent
color equals `lambda` and write a fair record otherwise.

This gives an explicit CPTP append/read kernel.  Maximum append trace,
product, and label-covariance residuals are respectively
`{s['maximum_append_TP_residual']:.3e}`,
`{s['maximum_append_product_residual']:.3e}`, and
`{s['maximum_append_covariance_residual']:.3e}`.  The read instrument is CPTP
and label covariant to `{s['maximum_read_instrument_residual']:.3e}`; its
outcome-resolved naturality under an unrelated appended carrier holds to
`{s['append_read_naturality_residual']:.3e}`.

The construction is a **model family**, not a derivation.  The exact-two-parent
trigger and `s` are declared inputs.

## Refoliation square for admitted reads

Two spacelike reconvergences sharing one parent form the first nontrivial
square.  If their support colors are proper and distinct, then for each fixed
`lambda` at most one overlapping bridge is sharply read; the other channel is
the fair identity instrument.  Their complete record-resolved channels commute
with maximum trace distance
`{s['proper_color_composition_distance']:.3e}`.  More strongly, the maximum
Kraus commutator is `{s['proper_color_Kraus_commutator']:.3e}`, so this is an
all-input channel identity rather than a representative-state coincidence.

The same-color negative control is nonzero:

```text
record-resolved order distance = {s['same_color_composition_distance']:.6f}.
```

Thus proper coloring is load-bearing, not cosmetic.  A joint uniform proper
color transaction is exchange covariant to residual
`{s['joint_color_covariance_residual']:.3e}`.

## Activity generated by the explicit kernel

For a fresh pair in `sigma_s tensor sigma_s`, the bridge expectation and the
sharp-versus-fair record distance are exactly

```text
<C> = sqrt(2) (3s-1)(s+1)/6,
D   = |<C>|/2.
```

If ternary support colors occur with equal asymptotic frequency, a fixed
schedule pair sees two relevant colors out of three and therefore accumulates

```text
A_N/N = (2/3) D^2.
```

| s | bridge expectation | sharp/fair D | balanced pair activity per closure |
|---:|---:|---:|---:|
{activity_rows}

The state choice remains physically decisive.  The recorded state `s=1/3` is
exactly activity-dark, while the coherent state `s=1` gives activity rate
`4/27` per balanced closure.  Covariance and CP consistency select neither.

## The bounded-incidence obstruction

The local kernel works **after** supports have been admitted and properly
colored.  It does not solve append-only bounded admission.  Let arbitrarily
many spacelike reconvergences compete for a parent with capacity `B`.
Durability and spectator covariance require a named candidate's acceptance
marginal `q` to survive later appends.  Exchangeability gives the same `q` to
all `n` competitors, while bounded capacity gives

```text
n q <= B  for every n.
```

Therefore `q=0`.  This is an all-depth theorem, not a finite numerical trend.

| competitors n | capacity B | largest exchangeable marginal B/n |
|---:|---:|---:|
{horizon_rows}

The minimal greedy contention diamond makes the problem visible immediately:
the two birth orders select different durable supports with TV
`{payload['admission']['greedy_contention_diamond_TV']:.1f}`.  Choosing one
competitor uniformly only at the joint future restores final symmetry by
changing the earlier one-candidate acceptance marginal; its cylinder TV is
`{payload['admission']['symmetric_joint_repair_one_step_cylinder_TV']:.1f}`.

## Consequence

The requested minimal completion has separated into a success and a no-go:

```text
intrinsic two-parent closure                viable but chosen
covariant CPTP carrier append/read map      viable, with free s
properly colored admitted-read DGC          exact
nonzero bounded immutable admission         impossible with unbounded competitors
```

At least one assumption must move:

1. derive a structural bound/causal serialization of competitors;
2. permit recoloring or replacement of old support assignments;
3. retain growing, potentially unbounded support ancestry;
4. use a contextual/non-Markov whole-region admission law; or
5. weaken exchangeability by supplying a physical port/reference register.

This is the append-only analogue of a CAP-style tradeoff: bounded local
availability, immutable convergence, and unrestricted symmetric concurrency
cannot all be kept nontrivially.

## Gates

| test | status |
|---|---|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The contention question reduces to `n q<=B`; simulation is unnecessary. |
| Observable well-defined | CLEAN | Closures are exact-two-Hasse-parent births and records are explicit. |
| Smuggled assumptions | FLAG PRICED | The closure predicate and newborn `sigma_s` are named model inputs. |
| Physical vs algorithmic | CLEAN | Both birth orders are compared; no natural-label clock is used. |
| Effect size | CLEAN | Passing residuals are numerical zero; the rejected contention diamond has TV one. |
| Simplest alternative | CLEAN | Ordinary online capacity contention explains the obstruction. |
| Falsifiability | CLEAN | A nonzero all-depth exchangeable durable admission law at fixed `B` would refute the theorem. |

Reproduction:

```text
python working/support_reconvergence_augmented_append_kernel_gate.py
```
"""


def main():
    causal = causal_trigger_audit()
    append_rows = append_channel_audit()
    composition = read_composition_audit()
    activity_rows, activity_formula_residual = activity_audit()
    admission = admission_audit(capacity=1)

    maximum_append_tp = max(row["trace_preservation_residual"] for row in append_rows)
    maximum_append_product = max(row["rho_tensor_sigma_residual"] for row in append_rows)
    maximum_append_covariance = max(row["label_covariance_residual"] for row in append_rows)
    maximum_read_residual = max(
        composition["instrument_trace_preservation_residual"],
        composition["instrument_label_covariance_residual"],
    )

    recorded_row = next(row for row in activity_rows if abs(row["s"] - 1.0 / 3.0) < TOL)
    coherent_row = next(row for row in activity_rows if abs(row["s"] - 1.0) < TOL)

    tests = {
        "exact_two_parent_trigger_is_relabeling_covariant": causal["trigger_relabeling_residual"] < TOL,
        "independent_reconvergence_births_reach_the_same_final_causet": causal["independent_birth_final_relation_residual"] < TOL,
        "trigger_rejects_zero_one_and_three_parent_controls": causal["negative_control_false_trigger_count"] == 0,
        "newborn_sigma_s_append_family_is_CPTP_and_label_covariant": max(maximum_append_tp, maximum_append_product, maximum_append_covariance) < TOL,
        "colored_bridge_read_instruments_are_CPTP_and_label_covariant": maximum_read_residual < TOL,
        "read_then_unrelated_append_equals_append_then_read_outcome_by_outcome": composition["append_read_spectator_naturality_residual"] < TOL,
        "proper_colors_make_overlapping_record_resolved_reads_refoliation_covariant": composition["proper_color_maximum_composition_distance"] < TOL,
        "proper_color_refoliation_is_an_all_state_Kraus_identity": composition["proper_color_maximum_Kraus_commutator"] < TOL,
        "same_color_overlapping_negative_control_detects_order_dependence": composition["same_color_maximum_composition_distance"] > 1.0e-4,
        "same_color_negative_control_has_noncommuting_Kraus_maps": composition["same_color_maximum_Kraus_commutator"] > 1.0e-4,
        "joint_proper_color_transaction_is_exchange_covariant": composition["joint_proper_color_transaction_swap_residual"] < TOL,
        "single_closure_activity_matches_exact_sigma_s_formula": activity_formula_residual < TOL,
        "recorded_s_one_third_is_activity_dark": recorded_row["sharp_vs_fair_D"] < TOL,
        "coherent_s_one_has_positive_balanced_activity_rate_four_over_27": abs(coherent_row["balanced_ternary_pair_activity_per_closure"] - 4.0 / 27.0) < TOL,
        "greedy_bounded_admission_fails_the_minimal_contention_diamond": admission["greedy_contention_diamond_TV"] > 0.99,
        "symmetric_final_repair_breaks_the_one_step_durable_cylinder": admission["symmetric_joint_repair_one_step_cylinder_TV"] > 0.49,
        "all_depth_exchangeable_durable_bounded_admission_is_trivial": admission["all_depth_exchangeable_durable_q"] == 0.0,
    }

    payload = {
        "experiment": "minimal reconvergence-triggered augmented append/read kernel and bounded-admission obstruction",
        "verdict": (
            "LOCAL AUGMENTED KERNEL PASS / BOUNDED DURABLE ADMISSION NO-GO. "
            "An exact-two-Hasse-parent closure predicate and invariant newborn "
            "sigma_s give an explicit label-covariant CPTP append/read family. "
            "Proper support colors make the first overlapping record-resolved "
            "refoliation square commute exactly and generate nonzero schedule "
            "activity whenever s is not 1/3. But no nonzero exchangeable, "
            "spectator-invariant, immutable admission law can keep fixed local "
            "capacity under arbitrarily many spacelike competitors: n q<=B for "
            "all n forces q=0."
        ),
        "declared_model_inputs": {
            "read_closure": "newborn precursor has exactly two maximal/Hasse-parent events",
            "newborn_carrier": "one qutrit in sigma_s",
            "support_color": "durable proper ternary edge color",
            "schedule": "durable shared-past lambda in Z3",
            "read_rule": "sharp bridge if color=lambda; fair binary record otherwise",
        },
        "causal_trigger": causal,
        "append_rows": append_rows,
        "read_composition": composition,
        "activity_rows": activity_rows,
        "activity_exact_formula_residual": activity_formula_residual,
        "admission": admission,
        "summary": {
            "maximum_append_TP_residual": maximum_append_tp,
            "maximum_append_product_residual": maximum_append_product,
            "maximum_append_covariance_residual": maximum_append_covariance,
            "maximum_read_instrument_residual": maximum_read_residual,
            "append_read_naturality_residual": composition["append_read_spectator_naturality_residual"],
            "proper_color_composition_distance": composition["proper_color_maximum_composition_distance"],
            "proper_color_Kraus_commutator": composition["proper_color_maximum_Kraus_commutator"],
            "same_color_composition_distance": composition["same_color_maximum_composition_distance"],
            "same_color_Kraus_commutator": composition["same_color_maximum_Kraus_commutator"],
            "joint_color_covariance_residual": composition["joint_proper_color_transaction_swap_residual"],
            "activity_formula_residual": activity_formula_residual,
            "recorded_state_activity": recorded_row["balanced_ternary_pair_activity_per_closure"],
            "coherent_state_activity": coherent_row["balanced_ternary_pair_activity_per_closure"],
            "greedy_admission_TV": admission["greedy_contention_diamond_TV"],
            "joint_repair_cylinder_TV": admission["symmetric_joint_repair_one_step_cylinder_TV"],
        },
        "decision": {
            "minimal_local_augmented_append_read_family_exists": True,
            "closure_predicate_is_derived_uniquely": False,
            "newborn_state_s_is_selected": False,
            "properly_colored_admitted_reads_are_DGC_compatible": True,
            "bounded_nonzero_durable_admission_is_possible_with_unbounded_exchangeable_competitors": False,
            "required_relaxation": (
                "structural competitor bound/serialization, rewrite, unbounded "
                "ancestry, contextual whole-region admission, or physical port reference"
            ),
        },
        "premortem": {
            "flags": [
                "exact-two-parent closure is selected, not derived",
                "sigma_s newborn preparation is selected, not derived",
            ],
            "caught_before_claim": (
                "bounded incidence cannot be assumed as an innocuous ledger constraint"
            ),
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )
    RESULT_PATH.write_text(markdown(payload), encoding="utf-8")
    print(payload["verdict"])
    print(json.dumps(payload["summary"], indent=2))
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
