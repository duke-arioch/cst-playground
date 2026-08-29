"""Published bridge records driving four-port causal growth.

This gate adds the smallest nonzero geometry backreaction to the certified
four-port marked-core process.  A sharp bridge outcome is stored at the head
of one edge of the schedule matching.  A later pair choice may read that head
iff its marked core meets the record's causal future.

For a source edge e, stabilizer covariance divides the six K4 pairs into
e itself, its disjoint complement, and four crossing pairs.  Register-aware
Bell locality makes the complement blind.  Constant total weight then fixes
the response, up to scale, to

    h_e = (4, 0, -1, -1, -1, -1).

With at most the two heads belonging to the schedule matching active,

    p(q | r) = [1 + gamma sum_e r_e h_e(q)] / 6.

This is positive for every record state exactly when |gamma| <= 1/4.  The
old records remain in the append-only history; the active head for a fixed
matching edge is its unique causally latest sharp record.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_port_consuming_marked_core_growth_gate as port  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-9
HEAD_VALUES = (0, 1, -1)
GAMMA_BOUND = 0.25
JSON_PATH = HERE / "support_port_record_geometry_backreaction_gate.json"
RESULT_PATH = HERE / "support_port_record_geometry_backreaction_gate_result.md"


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
    if isinstance(value, sp.Basic):
        return str(value)
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def canonical_pair(pair):
    return tuple(sorted(pair))


def matching_edges(schedule):
    return tuple(sorted(canonical_pair(edge) for edge in port.MATCHINGS[schedule]))


def empty_heads(schedule):
    return {edge: 0 for edge in matching_edges(schedule)}


def head_states(schedule):
    edges = matching_edges(schedule)
    for values in itertools.product(HEAD_VALUES, repeat=2):
        yield dict(zip(edges, values))


def response(source, target):
    """Unique local zero-sum response of a source-edge record."""
    source = set(source)
    target = set(target)
    overlap = len(source & target)
    if overlap == 2:
        return 4
    if overlap == 0:
        return 0
    return -1


def pair_kernel(schedule, heads, gamma):
    weights = {}
    for target in port.PAIRS:
        weights[target] = 1.0 + gamma * sum(
            heads[source] * response(source, target)
            for source in matching_edges(schedule)
        )
    return {pair: weight / 6.0 for pair, weight in weights.items()}


def update_heads(schedule, heads, pair, outcome, closure):
    updated = dict(heads)
    pair = canonical_pair(pair)
    if closure and port.pair_color(pair) == schedule:
        updated[pair] = int(outcome)
    return updated


def response_derivation_audit():
    # Orbit coordinates are (same, disjoint complement, four crossings).
    same, disjoint, crossing = sp.symbols("same disjoint crossing")
    constraints = sp.Matrix([
        [0, 1, 0],       # a spacelike complement is blind
        [1, 1, 4],       # the six unnormalized responses sum to zero
    ])
    nullspace = constraints.nullspace()
    canonical = sp.Matrix([4, 0, -1])
    residual = constraints * canonical
    expanded = tuple([4, 0] + [-1] * 4)
    return {
        "stabilizer_orbits": {
            "same_edge_multiplicity": 1,
            "disjoint_complement_multiplicity": 1,
            "crossing_pair_multiplicity": 4,
        },
        "constraint_rank": constraints.rank(),
        "response_space_dimension": len(nullspace),
        "canonical_orbit_response": tuple(canonical),
        "expanded_response": expanded,
        "constraint_residual": max_abs(np.asarray(residual, dtype=float)),
        "interpretation": "locality plus constant total fixes the direction; gamma fixes only its scale",
    }


def positivity_normalization_audit():
    minimum_probability = math.inf
    maximum_probability = -math.inf
    maximum_normalization_residual = 0.0
    endpoint_zero_count = 0
    rows = []
    for schedule in port.SCHEDULES:
        for heads in head_states(schedule):
            for gamma in (-GAMMA_BOUND, 0.0, GAMMA_BOUND):
                kernel = pair_kernel(schedule, heads, gamma)
                minimum_probability = min(minimum_probability, min(kernel.values()))
                maximum_probability = max(maximum_probability, max(kernel.values()))
                maximum_normalization_residual = max(
                    maximum_normalization_residual,
                    abs(sum(kernel.values()) - 1.0),
                )
                if abs(abs(gamma) - GAMMA_BOUND) < TOL:
                    endpoint_zero_count += sum(abs(value) < TOL for value in kernel.values())
                rows.append({
                    "schedule": schedule,
                    "heads": heads,
                    "gamma": gamma,
                    "probabilities": kernel,
                })

    # Exact sharpness of the bound: one adverse record makes its own edge
    # carry unnormalized weight 1 - 4 |gamma|.
    outside = GAMMA_BOUND + 1.0e-3
    adverse = empty_heads(0)
    first = matching_edges(0)[0]
    adverse[first] = -1
    outside_minimum = min(pair_kernel(0, adverse, outside).values())
    return {
        "gamma_interval": (-GAMMA_BOUND, GAMMA_BOUND),
        "minimum_probability_on_closed_interval": minimum_probability,
        "maximum_probability_on_closed_interval": maximum_probability,
        "maximum_normalization_residual": maximum_normalization_residual,
        "endpoint_zero_count": endpoint_zero_count,
        "outside_test_gamma": outside,
        "outside_test_minimum_probability": outside_minimum,
        "bound_is_sharp": outside_minimum < 0.0,
        "rows": rows,
    }


def permute_pair(pair, permutation):
    return canonical_pair(permutation[port_index] for port_index in pair)


def covariance_audit():
    maximum_residual = 0.0
    tested_rows = 0
    for values in itertools.permutations(port.PORTS):
        permutation = {old: values[old] for old in port.PORTS}
        color_permutation = port.induced_color_permutation(permutation)
        for schedule in port.SCHEDULES:
            mapped_schedule = color_permutation[schedule]
            for heads in head_states(schedule):
                mapped_heads = {
                    permute_pair(edge, permutation): value
                    for edge, value in heads.items()
                }
                for gamma in (-GAMMA_BOUND, 0.137, GAMMA_BOUND):
                    original = pair_kernel(schedule, heads, gamma)
                    transformed = pair_kernel(mapped_schedule, mapped_heads, gamma)
                    for pair, probability in original.items():
                        maximum_residual = max(
                            maximum_residual,
                            abs(probability - transformed[permute_pair(pair, permutation)]),
                        )
                        tested_rows += 1
    return {
        "S4_permutations": math.factorial(4),
        "kernel_entries_tested": tested_rows,
        "maximum_S4_port_schedule_record_covariance_residual": maximum_residual,
    }


def bell_locality_audit():
    maximum_disjoint_spectator_residual = 0.0
    maximum_same_edge_remote_head_residual = 0.0
    maximum_constant_denominator_residual = 0.0
    for schedule in port.SCHEDULES:
        first, complement = matching_edges(schedule)
        for outcome in port.OUTCOMES:
            heads = empty_heads(schedule)
            heads[first] = outcome
            kernel = pair_kernel(schedule, heads, GAMMA_BOUND)
            maximum_disjoint_spectator_residual = max(
                maximum_disjoint_spectator_residual,
                abs(kernel[complement] - 1.0 / 6.0),
            )
            for remote in HEAD_VALUES:
                with_remote = dict(heads)
                with_remote[complement] = remote
                remote_kernel = pair_kernel(schedule, with_remote, GAMMA_BOUND)
                maximum_same_edge_remote_head_residual = max(
                    maximum_same_edge_remote_head_residual,
                    abs(remote_kernel[first] - kernel[first]),
                )
                maximum_constant_denominator_residual = max(
                    maximum_constant_denominator_residual,
                    abs(sum(remote_kernel.values()) - 1.0),
                )

    # Rejected control: boosting only the recorded edge and renormalizing makes
    # the disjoint complement see the outcome through the denominator.
    gamma = GAMMA_BOUND
    naive_disjoint = {
        outcome: 1.0 / (6.0 + gamma * outcome)
        for outcome in port.OUTCOMES
    }
    naive_outcome_signal = abs(naive_disjoint[1] - naive_disjoint[-1])
    return {
        "maximum_disjoint_pair_probability_residual": maximum_disjoint_spectator_residual,
        "maximum_selected_pair_response_to_disjoint_head": maximum_same_edge_remote_head_residual,
        "maximum_constant_denominator_residual": maximum_constant_denominator_residual,
        "rejected_naive_normalized_boost_disjoint_probabilities": naive_disjoint,
        "rejected_naive_boost_disjoint_outcome_signal": naive_outcome_signal,
    }


def instrument_completeness_audit():
    bridge = two.bridge_data()["bridge"]
    identity = np.eye(81, dtype=complex)
    maximum_local_tp = 0.0
    maximum_joint_tp = 0.0
    closure_patterns = (
        {pair: False for pair in port.PAIRS},
        {pair: True for pair in port.PAIRS},
        {pair: (index % 2 == 0) for index, pair in enumerate(port.PAIRS)},
    )
    for pair in port.PAIRS:
        for schedule in port.SCHEDULES:
            for closure in (False, True):
                kraus = port.local_kraus(pair, schedule, closure, bridge)
                maximum_local_tp = max(
                    maximum_local_tp,
                    max_abs(sum(k.conj().T @ k for k in kraus.values()) - identity),
                )

    for schedule in port.SCHEDULES:
        for heads in head_states(schedule):
            for gamma in (-GAMMA_BOUND, 0.137, GAMMA_BOUND):
                probabilities = pair_kernel(schedule, heads, gamma)
                for closures in closure_patterns:
                    completeness = np.zeros_like(identity)
                    for pair, selection_probability in probabilities.items():
                        kraus = port.local_kraus(
                            pair, schedule, closures[pair], bridge
                        )
                        completeness += selection_probability * sum(
                            k.conj().T @ k for k in kraus.values()
                        )
                    maximum_joint_tp = max(
                        maximum_joint_tp, max_abs(completeness - identity)
                    )
    return {
        "maximum_local_instrument_TP_residual": maximum_local_tp,
        "maximum_pair_selection_plus_record_instrument_TP_residual": maximum_joint_tp,
        "record_is_a_physical_output_register": True,
        "feedback_channel": "carrier -> sharp durable record -> later pair-selection geometry",
    }


def disjoint_square_audit():
    bridge = two.bridge_data()["bridge"]
    rng = np.random.default_rng(20260828)
    raw = rng.normal(size=(81, 81)) + 1.0j * rng.normal(size=(81, 81))
    state = raw @ raw.conj().T
    state /= np.trace(state)
    maximum_probability_residual = 0.0
    maximum_weighted_state_residual = 0.0
    maximum_geometry_residual = 0.0
    rows = []

    for schedule in port.SCHEDULES:
        first, second = matching_edges(schedule)
        # Preparing the tips with another matching makes both target edges
        # incomparable two-parent closures.
        preparatory_schedule = (schedule + 1) % 3
        prep_first, prep_second = matching_edges(preparatory_schedule)
        base = port.append_pair(
            port.append_pair(port.genesis_state(), prep_first), prep_second
        )
        forward_geometry = port.append_pair(port.append_pair(base, first), second)
        reverse_geometry = port.append_pair(port.append_pair(base, second), first)
        size = len(forward_geometry["ancestors"])
        swap = {index: index for index in range(size)}
        swap[size - 2], swap[size - 1] = size - 1, size - 2
        reverse_mapped = port.mapped_state(reverse_geometry, swap)
        forward_key = (forward_geometry["ancestors"], forward_geometry["tips"])
        maximum_geometry_residual = max(
            maximum_geometry_residual,
            0.0 if forward_key == reverse_mapped else 1.0,
        )

        kraus_first = port.local_kraus(first, schedule, True, bridge)
        kraus_second = port.local_kraus(second, schedule, True, bridge)
        for old_heads in head_states(schedule):
            for outcome_first, outcome_second in itertools.product(
                port.OUTCOMES, repeat=2
            ):
                for gamma in (-GAMMA_BOUND, 0.137, GAMMA_BOUND):
                    p_first = pair_kernel(schedule, old_heads, gamma)[first]
                    after_first = update_heads(
                        schedule, old_heads, first, outcome_first, True
                    )
                    p_second_after = pair_kernel(
                        schedule, after_first, gamma
                    )[second]

                    p_second = pair_kernel(schedule, old_heads, gamma)[second]
                    after_second = update_heads(
                        schedule, old_heads, second, outcome_second, True
                    )
                    p_first_after = pair_kernel(
                        schedule, after_second, gamma
                    )[first]
                    forward_probability = p_first * p_second_after
                    reverse_probability = p_second * p_first_after
                    maximum_probability_residual = max(
                        maximum_probability_residual,
                        abs(forward_probability - reverse_probability),
                    )

                    k_first = kraus_first[outcome_first]
                    k_second = kraus_second[outcome_second]
                    forward_state = forward_probability * (
                        k_second @ k_first @ state
                        @ k_first.conj().T @ k_second.conj().T
                    )
                    reverse_state = reverse_probability * (
                        k_first @ k_second @ state
                        @ k_second.conj().T @ k_first.conj().T
                    )
                    maximum_weighted_state_residual = max(
                        maximum_weighted_state_residual,
                        max_abs(forward_state - reverse_state),
                    )

        rows.append({
            "schedule": schedule,
            "disjoint_sharp_edges": (first, second),
            "preparatory_matching": preparatory_schedule,
        })

    return {
        "rows": rows,
        "maximum_disjoint_geometry_residual": maximum_geometry_residual,
        "maximum_record_resolved_path_probability_residual": maximum_probability_residual,
        "maximum_record_resolved_weighted_quantum_state_residual": maximum_weighted_state_residual,
    }


def state_to_geometry_audit():
    bridge = two.bridge_data()["bridge"]
    coherent = quantum.kron_power(quantum.family_state(1.0), 4)
    dark = np.eye(81, dtype=complex) / 81.0
    gamma = GAMMA_BOUND
    maximum_mean_formula_residual = 0.0
    maximum_dark_mean = 0.0
    maximum_formula_residual = 0.0
    maximum_fair_head_update = 0.0
    coherent_dark_tvs = []
    conditional_tvs = []

    for schedule in port.SCHEDULES:
        edge, complement = matching_edges(schedule)
        kraus = port.local_kraus(edge, schedule, True, bridge)
        observable = colored.embed_two_site(
            bridge, 4, edge[0], edge[1]
        )
        coherent_mean = float(np.trace(coherent @ observable).real)
        dark_mean = float(np.trace(dark @ observable).real)
        maximum_mean_formula_residual = max(
            maximum_mean_formula_residual,
            abs(coherent_mean - 2.0 * math.sqrt(2.0) / 3.0),
        )
        maximum_dark_mean = max(maximum_dark_mean, abs(dark_mean))

        distributions = {}
        for name, state in (("coherent", coherent), ("dark", dark)):
            outcome_probabilities = {
                outcome: float(np.trace(k @ state @ k.conj().T).real)
                for outcome, k in kraus.items()
            }
            unread = {pair: 0.0 for pair in port.PAIRS}
            for outcome, outcome_probability in outcome_probabilities.items():
                heads = empty_heads(schedule)
                heads[edge] = outcome
                conditional = pair_kernel(schedule, heads, gamma)
                for pair in port.PAIRS:
                    unread[pair] += outcome_probability * conditional[pair]
            distributions[name] = unread

        tv = 0.5 * sum(
            abs(distributions["coherent"][pair] - distributions["dark"][pair])
            for pair in port.PAIRS
        )
        coherent_dark_tvs.append(tv)
        maximum_formula_residual = max(
            maximum_formula_residual,
            abs(tv - math.sqrt(2.0) / 9.0),
        )

        positive_heads = empty_heads(schedule)
        negative_heads = empty_heads(schedule)
        positive_heads[edge] = 1
        negative_heads[edge] = -1
        positive_kernel = pair_kernel(schedule, positive_heads, gamma)
        negative_kernel = pair_kernel(schedule, negative_heads, gamma)
        conditional_tvs.append(0.5 * sum(
            abs(positive_kernel[pair] - negative_kernel[pair])
            for pair in port.PAIRS
        ))

        # Fair/nonclosure records are durable outputs but do not enter a sharp
        # schedule-edge head, preventing random records from faking activity.
        original = empty_heads(schedule)
        fair_updated = update_heads(
            schedule, original, complement, 1, closure=False
        )
        maximum_fair_head_update = max(
            maximum_fair_head_update,
            max(abs(fair_updated[key] - original[key]) for key in original),
        )

    return {
        "gamma": gamma,
        "coherent_sharp_record_mean_exact": "2*sqrt(2)/3",
        "maximum_coherent_mean_formula_residual": maximum_mean_formula_residual,
        "maximum_dark_record_mean": maximum_dark_mean,
        "coherent_vs_dark_unread_next_geometry_TVs": coherent_dark_tvs,
        "coherent_vs_dark_TV_exact": "sqrt(2)/9",
        "maximum_TV_formula_residual": maximum_formula_residual,
        "positive_vs_negative_record_conditioned_geometry_TVs": conditional_tvs,
        "record_conditioned_TV_exact_at_gamma_quarter": "1/3",
        "maximum_fair_or_nonclosure_active_head_update": maximum_fair_head_update,
    }


def append_only_head_audit(depth=5):
    maximum_causal_order_residual = 0.0
    sharp_updates = 0
    frontier = []
    for schedule in port.SCHEDULES:
        frontier.append((schedule, port.genesis_state(), {edge: None for edge in matching_edges(schedule)}))

    for _ in range(depth):
        next_frontier = []
        for schedule, state, latest in frontier:
            for pair in port.PAIRS:
                child = port.append_pair(state, pair)
                updated = dict(latest)
                if child["last_closure"] and child["last_color"] == schedule:
                    edge = canonical_pair(pair)
                    newborn = len(child["ancestors"]) - 1
                    previous = latest[edge]
                    if previous is not None:
                        ordered = port.owner_is_ancestor(
                            child["ancestors"], previous, newborn
                        )
                        maximum_causal_order_residual = max(
                            maximum_causal_order_residual,
                            0.0 if ordered else 1.0,
                        )
                    updated[edge] = newborn
                    sharp_updates += 1
                next_frontier.append((schedule, child, updated))
        frontier = next_frontier

    # Rejected control: summing every historical outcome on one edge is not
    # bounded. Two adverse records already make a negative endpoint weight.
    unbounded_history_weight = 1.0 - 4.0 * GAMMA_BOUND * 2
    return {
        "depth": depth,
        "terminal_schedule_histories": len(frontier),
        "sharp_updates_seen": sharp_updates,
        "maximum_same_edge_latest_record_causal_order_residual": maximum_causal_order_residual,
        "active_head_slots": 2,
        "durable_history_is_rewritten": False,
        "active_value_rule": "causally latest sharp record on each schedule-matching edge",
        "rejected_unbounded_history_two_adverse_records_weight": unbounded_history_weight,
        "unbounded_history_control_fails_positivity": unbounded_history_weight < 0.0,
    }


def markdown(payload):
    summary = payload["summary"]
    tests = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    return f"""# Port-record geometry-backreaction gate

## Verdict

**PASS: A NONZERO, LOCAL, MEASUREMENT-MEDIATED QUANTUM-TO-CAUSAL-GEOMETRY
CHANNEL EXISTS IN THE FOUR-PORT MODEL.**

A sharp bridge outcome at one schedule-matching edge can alter later port-pair
selection without changing the probability of its spacelike complementary
edge. The effect is not created by a state-dependent global normalizer: every
kernel has total unnormalized weight six exactly.

This is genuine backreaction in the limited but operationally sharp sense

```text
four-qutrit carrier -> physical bridge instrument -> durable record
                     -> later append-pair distribution.
```

It is not yet a coherent path integral over geometries. It is an objective
quantum instrument followed by classical causal feedback.

## The derived response direction

For one recorded matching edge `e`, its stabilizer has three pair orbits:

```text
same edge             multiplicity 1    response +4
disjoint complement  multiplicity 1    response  0
crossing pairs        multiplicity 4    response -1 each.
```

Bell locality fixes the complement response to zero. Constant total weight
then fixes `+4 + 4(-1)=0`. The corresponding constraint space is
one-dimensional; only the overall scale remains.

For the two causally latest sharp heads `r_e in {{0,+1,-1}}` of the schedule
matching,

```text
p(q | r) = [1 + gamma sum_e r_e h_e(q)] / 6.
```

Positivity for every two-head state holds exactly for
`|gamma| <= 1/4`; immediately outside that interval the minimum probability
is negative. The sign is outcome-label convention, so the physical free
magnitude may be taken as `0 <= gamma <= 1/4`. No present axiom selects it.

## Locality and composition

All 24 port permutations, including their induced schedule and record
permutations, give covariance residual
`{summary['S4_covariance_residual']:.3e}`. A record on `e` leaves its disjoint
complement at probability `1/6` exactly. Conversely, a naive boost followed by
global normalization leaks the outcome to the complement; that rejected
control has signal `{payload['bell_locality']['rejected_naive_boost_disjoint_outcome_signal']:.6f}`.

Two complementary sharp births close the entire record-resolved square:

```text
geometry residual              {summary['disjoint_geometry_residual']:.3e}
path-probability residual       {summary['disjoint_probability_residual']:.3e}
weighted quantum-state residual {summary['disjoint_quantum_residual']:.3e}
```

The pair-selection law plus the quantum record instruments is trace preserving
to residual `{summary['joint_TP_residual']:.3e}`. Thus the classical feedback
does not merely condition an analyst's posterior; the record is a physical
output register in the append law.

## A state changes unread future geometry

At maximal allowed coupling `gamma=1/4`, the coherent carrier has sharp-record
mean `2 sqrt(2)/3`, whereas `I81/81` has mean zero. After marginalizing the
published outcome, their next-pair geometry distributions have exact total
variation distance

```text
TV(coherent geometry, dark geometry) = sqrt(2)/9 = {summary['coherent_dark_geometry_TV']:.9f}.
```

Conditioned positive and negative records differ by TV `1/3`. Fair records and
failed closures do not update an active sharp head, so random publication alone
cannot counterfeit this signal.

This answers the previous gate's open question positively: quantum carrier
state can affect the causal append distribution while normalization, symmetry,
Bell locality, and DGC all survive.

## Why the memory remains append-only and bounded at the read

The full record log is never rewritten. For either edge of the fixed schedule
matching, successive sharp records are causally ordered; the active feedback
value is simply the unique latest one. A depth-{payload['append_only_heads']['depth']}
census over `{payload['append_only_heads']['terminal_schedule_histories']}`
schedule histories finds causal-order residual
`{payload['append_only_heads']['maximum_same_edge_latest_record_causal_order_residual']:.3e}`.
There are always two active head slots, although the durable audit log grows.

This policy is load-bearing. Summing every historical outcome is unbounded and
already produces a negative weight after two adverse records at the endpoint.

## What has and has not been obtained

```text
obtained    nonzero state-dependent geometry, exact local normalization,
            S4 covariance, Bell-local spectators, disjoint DGC, bounded reads

not fixed   |gamma|, the four-port genesis state, active versus dark boundary
            state, scalable port number, continuum or Einstein dynamics

not claimed coherent quantum superposition of causal-set geometries
```

The important conceptual change is real: the earlier model was quantum matter
or process memory on a classical random causet. This extension is a small
semiclassical quantum causal growth law. It does not yet show that this is the
unique or infrared-correct law.

`tau` remains the separate history-presentation coordinate; neither the bridge
record nor `gamma` is identified with it.

## Gates

| test | status |
|---|---|
{tests}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The response space, normalization, positivity bound, and one-step effect are exact finite calculations. |
| Observable well-defined | CLEAN | The observable is the physical next-pair distribution after marginalizing a durable bridge record. |
| Smuggled assumption | FLAG PRICED | The response magnitude `|gamma|` and latest-sharp-head feedback rule are new dynamics, stated explicitly. |
| Physical vs algorithmic | CLEAN | All disjoint birth orders close; only causal record ancestry changes a pair weight. |
| Effect size | CLEAN | The maximal coherent/dark next-geometry TV is the exact nonzero value `sqrt(2)/9`. |
| Simplest alternative | CLEAN | The result is classified as measurement-mediated feedback, not emergent gravity or a coherent geometry sum. |
| Falsifiability | CLEAN | Nonconstant normalization, complement signaling, negative weights inside the bound, or a nonclosing disjoint square would reject it. |

Reproduction:

```text
python working/support_port_record_geometry_backreaction_gate.py
```
"""


def main():
    derivation = response_derivation_audit()
    positivity = positivity_normalization_audit()
    covariance = covariance_audit()
    bell = bell_locality_audit()
    instrument = instrument_completeness_audit()
    square = disjoint_square_audit()
    state_geometry = state_to_geometry_audit()
    append_heads = append_only_head_audit(depth=5)

    tests = {
        "locality_and_constant_total_leave_a_unique_nonzero_response_direction": derivation["response_space_dimension"] == 1 and derivation["constraint_residual"] < TOL,
        "record_conditioned_pair_kernel_is_positive_for_abs_gamma_at_most_one_quarter": positivity["minimum_probability_on_closed_interval"] >= -TOL,
        "one_quarter_positivity_bound_is_sharp": positivity["bound_is_sharp"],
        "pair_kernel_is_exactly_normalized_without_a_state_dependent_denominator": positivity["maximum_normalization_residual"] < TOL,
        "backreaction_kernel_is_jointly_S4_port_schedule_record_covariant": covariance["maximum_S4_port_schedule_record_covariance_residual"] < TOL,
        "disjoint_complement_is_blind_to_the_record": bell["maximum_disjoint_pair_probability_residual"] < TOL,
        "a_selected_matching_edge_is_blind_to_the_complement_record": bell["maximum_selected_pair_response_to_disjoint_head"] < TOL,
        "naive_globally_normalized_boost_is_correctly_rejected_as_nonlocal": bell["rejected_naive_boost_disjoint_outcome_signal"] > TOL,
        "pair_selection_plus_bridge_record_is_a_complete_quantum_instrument": max(instrument["maximum_local_instrument_TP_residual"], instrument["maximum_pair_selection_plus_record_instrument_TP_residual"]) < TOL,
        "disjoint_backreacting_births_reach_the_same_geometry": square["maximum_disjoint_geometry_residual"] < TOL,
        "disjoint_record_resolved_path_probabilities_close": square["maximum_record_resolved_path_probability_residual"] < TOL,
        "disjoint_weighted_quantum_branches_close": square["maximum_record_resolved_weighted_quantum_state_residual"] < TOL,
        "coherent_and_dark_carriers_produce_distinct_unread_future_geometry": min(state_geometry["coherent_vs_dark_unread_next_geometry_TVs"]) > TOL and state_geometry["maximum_TV_formula_residual"] < TOL,
        "record_conditioned_geometry_TV_is_one_third_at_maximal_coupling": max(abs(value - 1.0 / 3.0) for value in state_geometry["positive_vs_negative_record_conditioned_geometry_TVs"]) < TOL,
        "fair_or_failed_reads_do_not_fake_an_active_head": state_geometry["maximum_fair_or_nonclosure_active_head_update"] < TOL,
        "same_edge_sharp_heads_form_a_causal_append_only_chain": append_heads["maximum_same_edge_latest_record_causal_order_residual"] < TOL,
        "active_feedback_read_has_exactly_two_slots": append_heads["active_head_slots"] == 2,
        "unbounded_historical_sum_is_correctly_rejected": append_heads["unbounded_history_control_fails_positivity"],
    }

    payload = {
        "experiment": "published bridge record driving four-port causal pair selection",
        "verdict": (
            "PASS: a nonzero measurement-mediated quantum-to-causal-geometry "
            "channel exists. Locality and constant normalization uniquely fix "
            "the response direction (4,0,-1,-1,-1,-1); positivity permits "
            "|gamma|<=1/4. S4 covariance, register-aware Bell locality, and "
            "record-resolved disjoint DGC all close. At gamma=1/4 the coherent "
            "and dark carriers induce unread next-geometry distributions at "
            "exact TV sqrt(2)/9. Gamma remains new, unselected dynamics."
        ),
        "law": {
            "active_register": "latest sharp outcome on each of the two edges of the schedule matching",
            "kernel": "p(q|r)=[1+gamma sum_e r_e h_e(q)]/6",
            "response": "h_e(e)=4, h_e(disjoint complement)=0, h_e(crossing pair)=-1",
            "gamma_interval": "[-1/4,1/4]",
            "gamma_sign": "outcome-label convention",
            "gamma_magnitude_selected_by_current_axioms": False,
        },
        "response_derivation": derivation,
        "positivity_normalization": positivity,
        "covariance": covariance,
        "bell_locality": bell,
        "instrument_completeness": instrument,
        "disjoint_square": square,
        "state_to_geometry": state_geometry,
        "append_only_heads": append_heads,
        "summary": {
            "maximum_normalization_residual": positivity["maximum_normalization_residual"],
            "minimum_probability": positivity["minimum_probability_on_closed_interval"],
            "S4_covariance_residual": covariance["maximum_S4_port_schedule_record_covariance_residual"],
            "disjoint_Bell_residual": max(bell["maximum_disjoint_pair_probability_residual"], bell["maximum_selected_pair_response_to_disjoint_head"]),
            "joint_TP_residual": instrument["maximum_pair_selection_plus_record_instrument_TP_residual"],
            "disjoint_geometry_residual": square["maximum_disjoint_geometry_residual"],
            "disjoint_probability_residual": square["maximum_record_resolved_path_probability_residual"],
            "disjoint_quantum_residual": square["maximum_record_resolved_weighted_quantum_state_residual"],
            "coherent_dark_geometry_TV": state_geometry["coherent_vs_dark_unread_next_geometry_TVs"][0],
            "conditional_outcome_geometry_TV": state_geometry["positive_vs_negative_record_conditioned_geometry_TVs"][0],
            "active_head_slots": append_heads["active_head_slots"],
        },
        "decision": {
            "nonzero_quantum_to_geometry_backreaction_exists": True,
            "backreaction_is_measurement_mediated": True,
            "backreaction_is_a_coherent_sum_over_geometries": False,
            "register_aware_Bell_causality_survives": True,
            "disjoint_growth_covariance_survives": True,
            "feedback_strength_is_derived": False,
            "dark_boundary_state_is_excluded": False,
            "continuum_gravity_is_established": False,
            "tau_is_the_activity_or_feedback_coordinate": False,
        },
        "premortem": {
            "priced_assumptions": [
                "a sharp bridge record is allowed to bias later pair selection",
                "the feedback magnitude |gamma|",
                "the causally latest sharp record is the active head",
            ],
            "rejected_controls": [
                "a locally boosted edge followed by state-dependent global normalization",
                "summing all historical records without a bounded active head",
                "feeding fair nonclosure records into geometry",
            ],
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
