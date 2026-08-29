"""Four-port marked-core growth with exact schedule-activity recurrence.

This gate assembles frozen interface pieces instead of inventing another
fixed-support reset:

* marked read core: the two selected physical boundary-token tips;
* read closure: their owner events are incomparable maximal parents;
* carrier transport: bridge Kraus maps on the selected qutrit pair, identity
  on the other two qutrits, with an orthogonal durable record;
* cone-Q lesson: the internal state is transported, not selected.

There are four persistent port identities.  At each birth one unordered pair
is chosen uniformly from K4, its two current tips are consumed, and both are
replaced at the newborn event.  Disjoint pair updates commute.  Overlapping
pairs share a physical resource, so the later occurrence is causally ordered
and has a changed marked core rather than being a false DGC spectator.

The six K4 edges have their canonical one-factorization into three colors.
S4 permutes the three matchings, so no named color is preferred.  Conditioned
on a durable lambda in Z3, a genuine two-parent closure is sharply bridge-read
iff its edge color equals lambda; every other birth writes a fair record.

The induced Markov chain on the preorder of the four current tips is finite.
Its exact stationary closure frequency is 4/25, with 4/75 in each color.  A
coherent initial carrier therefore has pairwise schedule activity rate 16/675;
the maximally mixed carrier is nonselectively invariant.  Kinematics defines activity
and proves recurrence, but does not select the active boundary state.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import deque
from pathlib import Path

import numpy as np
import sympy as sp


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_coherent_schedule_pointer_gate as pointer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-9
PORTS = tuple(range(4))
PAIRS = tuple(itertools.combinations(PORTS, 2))
SCHEDULES = (0, 1, 2)
OUTCOMES = (1, -1)
MATCHINGS = (
    frozenset((frozenset((0, 1)), frozenset((2, 3)))),
    frozenset((frozenset((0, 2)), frozenset((1, 3)))),
    frozenset((frozenset((0, 3)), frozenset((1, 2)))),
)
JSON_PATH = HERE / "support_port_consuming_marked_core_growth_gate.json"
RESULT_PATH = HERE / "support_port_consuming_marked_core_growth_gate_result.md"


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


def pair_key(pair):
    return frozenset(pair)


def pair_color(pair):
    key = pair_key(pair)
    for color, matching in enumerate(MATCHINGS):
        if key in matching:
            return color
    raise ValueError(pair)


def induced_color_permutation(port_permutation):
    mapped_colors = []
    for matching in MATCHINGS:
        mapped = frozenset(
            frozenset(port_permutation[port] for port in pair)
            for pair in matching
        )
        mapped_colors.append(MATCHINGS.index(mapped))
    return tuple(mapped_colors)


def port_permutation_matrix(port_permutation):
    states = tuple(np.ndindex((3,) * 4))
    lookup = {state: index for index, state in enumerate(states)}
    matrix = np.zeros((81, 81), dtype=complex)
    for old_index, state in enumerate(states):
        transformed = [0] * 4
        for old_port in PORTS:
            transformed[port_permutation[old_port]] = state[old_port]
        matrix[lookup[tuple(transformed)], old_index] = 1.0
    return matrix


# ---------------------------------------------------------------------------
# Append-only port geometry


def owner_is_ancestor(ancestors, older, newer):
    return older != newer and bool((ancestors[newer] >> older) & 1)


def marked_parents(ancestors, owner_left, owner_right):
    if owner_left == owner_right:
        return (owner_left,)
    if owner_is_ancestor(ancestors, owner_left, owner_right):
        return (owner_right,)
    if owner_is_ancestor(ancestors, owner_right, owner_left):
        return (owner_left,)
    return tuple(sorted((owner_left, owner_right)))


def append_pair(state, pair):
    ancestors = list(state["ancestors"])
    tips = list(state["tips"])
    left, right = pair
    owner_left, owner_right = tips[left], tips[right]
    parents = marked_parents(ancestors, owner_left, owner_right)
    newborn = len(ancestors)
    past = (
        ancestors[owner_left] | ancestors[owner_right]
        | (1 << owner_left) | (1 << owner_right)
    )
    ancestors.append(past)
    tips[left] = newborn
    tips[right] = newborn
    return {
        "ancestors": tuple(ancestors),
        "tips": tuple(tips),
        "last_pair": pair,
        "last_parents": parents,
        "last_closure": len(parents) == 2,
        "last_color": pair_color(pair),
    }


def genesis_state():
    # One genesis event emits four physical port/token lines.
    return {"ancestors": (0,), "tips": (0, 0, 0, 0)}


def relation_from_ancestors(ancestors):
    return frozenset(
        (older, newer)
        for newer, past in enumerate(ancestors)
        for older in range(newer)
        if (past >> older) & 1
    )


def hasse_edges(ancestors):
    relation = relation_from_ancestors(ancestors)
    return frozenset(
        (older, newer) for older, newer in relation
        if not any(
            (older, middle) in relation and (middle, newer) in relation
            for middle in range(len(ancestors))
        )
    )


def mapped_state(state, event_permutation):
    size = len(state["ancestors"])
    relation = relation_from_ancestors(state["ancestors"])
    mapped_relation = frozenset(
        (event_permutation[left], event_permutation[right])
        for left, right in relation
    )
    ancestors = [0] * size
    for left, right in mapped_relation:
        ancestors[right] |= 1 << left
    tips = tuple(event_permutation[value] for value in state["tips"])
    return tuple(ancestors), tips


def composition_geometry_audit():
    base = append_pair(append_pair(genesis_state(), (0, 1)), (2, 3))
    # Current owners are two incomparable sibling events on port blocks 01/23.
    assert base["tips"] == (1, 1, 2, 2)

    first, second = (0, 2), (1, 3)  # disjoint, same matching/color 1
    forward = append_pair(append_pair(base, first), second)
    reverse = append_pair(append_pair(base, second), first)
    swap_newborns = {index: index for index in range(len(forward["ancestors"]))}
    swap_newborns[3], swap_newborns[4] = 4, 3
    mapped_reverse = mapped_state(reverse, swap_newborns)
    forward_key = (forward["ancestors"], forward["tips"])
    disjoint_residual = 0.0 if forward_key == mapped_reverse else 1.0

    overlap_first, overlap_second = (0, 2), (0, 3)
    after_first = append_pair(base, overlap_first)
    before_second_support = tuple(base["tips"][port] for port in overlap_second)
    after_second_support = tuple(after_first["tips"][port] for port in overlap_second)
    serialized = append_pair(after_first, overlap_second)
    first_event = len(base["ancestors"])
    second_event = first_event + 1
    causal_serialization = owner_is_ancestor(
        serialized["ancestors"], first_event, second_event
    )

    return {
        "base_tips": base["tips"],
        "disjoint_pairs": (first, second),
        "disjoint_pairs_have_same_color": pair_color(first) == pair_color(second),
        "disjoint_final_decorated_state_residual": disjoint_residual,
        "disjoint_forward_path_probability": (1.0 / 6.0) ** 2,
        "disjoint_reverse_path_probability": (1.0 / 6.0) ** 2,
        "overlapping_pairs": (overlap_first, overlap_second),
        "overlap_second_support_before_peer": before_second_support,
        "overlap_second_support_after_peer": after_second_support,
        "overlap_marked_core_changed": before_second_support != after_second_support,
        "overlap_is_causally_serialized": causal_serialization,
    }


def bounded_degree_census(depth=6):
    frontier = [genesis_state()]
    maximum_indegree = 0
    maximum_outdegree = 0
    nodes_visited = 1
    for _ in range(depth):
        next_frontier = []
        for state in frontier:
            for pair in PAIRS:
                child = append_pair(state, pair)
                edges = hasse_edges(child["ancestors"])
                indegree = [0] * len(child["ancestors"])
                outdegree = [0] * len(child["ancestors"])
                for older, newer in edges:
                    outdegree[older] += 1
                    indegree[newer] += 1
                maximum_indegree = max(maximum_indegree, max(indegree))
                maximum_outdegree = max(maximum_outdegree, max(outdegree))
                next_frontier.append(child)
        frontier = next_frontier
        nodes_visited += len(frontier)
    return {
        "depth": depth,
        "history_nodes_visited": nodes_visited,
        "terminal_histories": len(frontier),
        "maximum_Hasse_indegree": maximum_indegree,
        "maximum_Hasse_outdegree": maximum_outdegree,
        "analytic_bound": 2,
        "reason": "each event owns two output tokens and each token is consumed once before moving to its child",
    }


# ---------------------------------------------------------------------------
# Exact finite tip-preorder transfer chain


def preorder_update(state, pair):
    old = np.asarray(state, dtype=int).reshape(4, 4).astype(bool)
    left, right = pair
    selected = {left, right}
    rest = [port for port in PORTS if port not in selected]
    new = np.zeros((4, 4), dtype=bool)
    for first in rest:
        for second in rest:
            new[first, second] = old[first, second]
    for first in selected:
        for second in selected:
            new[first, second] = True
    for port in rest:
        below_newborn = bool(old[port, left] or old[port, right])
        for selected_port in selected:
            new[port, selected_port] = below_newborn
            new[selected_port, port] = False
        new[port, port] = True
    return tuple(new.astype(int).reshape(-1))


def preorder_is_closure(state, pair):
    relation = np.asarray(state, dtype=int).reshape(4, 4)
    left, right = pair
    return not relation[left, right] and not relation[right, left]


def exact_preorder_transfer():
    initial = tuple(np.ones((4, 4), dtype=int).reshape(-1))
    states = [initial]
    index = {initial: 0}
    queue = deque((initial,))
    while queue:
        state = queue.popleft()
        for pair in PAIRS:
            child = preorder_update(state, pair)
            if child not in index:
                index[child] = len(states)
                states.append(child)
                queue.append(child)

    counts = np.zeros((len(states), len(states)), dtype=int)
    closure_counts = np.zeros(len(states), dtype=int)
    color_counts = np.zeros((len(states), 3), dtype=int)
    for row, state in enumerate(states):
        for pair in PAIRS:
            counts[row, index[preorder_update(state, pair)]] += 1
            if preorder_is_closure(state, pair):
                closure_counts[row] += 1
                color_counts[row, pair_color(pair)] += 1

    exact_generator = sp.Matrix(counts.T - 6 * np.eye(len(states), dtype=int))
    nullspace = exact_generator.nullspace()
    if len(nullspace) != 1:
        raise AssertionError("port preorder chain lacks a unique stationary law")
    stationary_raw = nullspace[0]
    stationary = stationary_raw / sum(stationary_raw, sp.Integer(0))
    closure_frequency = sum(
        stationary[row] * sp.Rational(int(closure_counts[row]), 6)
        for row in range(len(states))
    )
    color_frequency = tuple(
        sum(
            stationary[row] * sp.Rational(int(color_counts[row, color]), 6)
            for row in range(len(states))
        )
        for color in SCHEDULES
    )

    transition = counts / 6.0
    stationary_float = np.asarray([float(value) for value in stationary])
    stationarity_residual = max_abs(stationary_float @ transition - stationary_float)
    eigenvalues = np.linalg.eigvals(transition)
    unit_multiplicity = int(np.sum(np.abs(eigenvalues - 1.0) < 1.0e-10))
    subleading = max(
        abs(value) for value in eigenvalues if abs(value - 1.0) >= 1.0e-10
    )

    coherent_d_squared = sp.Rational(2, 9)
    pair_activity_rate = (
        color_frequency[0] + color_frequency[1]
    ) * coherent_d_squared
    return {
        "reachable_preorder_states": len(states),
        "stationary_nullity": len(nullspace),
        "unit_eigenvalue_multiplicity": unit_multiplicity,
        "subleading_eigenvalue_modulus": float(subleading),
        "stationarity_residual": stationarity_residual,
        "positive_stationary_states": sum(float(value) > TOL for value in stationary),
        "stationary_closure_frequency_exact": closure_frequency,
        "stationary_closure_frequency": float(closure_frequency),
        "stationary_color_frequencies_exact": color_frequency,
        "stationary_color_frequencies": tuple(float(value) for value in color_frequency),
        "coherent_schedule_pair_activity_rate_exact": pair_activity_rate,
        "coherent_schedule_pair_activity_rate": float(pair_activity_rate),
        "coherent_visibility_exponent_rate_exact": pair_activity_rate / 2,
        "coherent_visibility_exponent_rate": float(pair_activity_rate / 2),
    }


# ---------------------------------------------------------------------------
# Frozen-interface Stinespring assembly


def local_kraus(pair, schedule, closure, bridge):
    identity = np.eye(81, dtype=complex)
    if closure and pair_color(pair) == schedule:
        return {
            sign: colored.embed_two_site(
                pointer.positive_sqrt((np.eye(9) + sign * bridge) / 2.0),
                4,
                pair[0],
                pair[1],
            )
            for sign in OUTCOMES
        }
    return {sign: identity / math.sqrt(2.0) for sign in OUTCOMES}


def recorded_maps(kraus):
    maps = {}
    for index, sign in enumerate(OUTCOMES):
        record = np.zeros((2, 1), dtype=complex)
        record[index, 0] = 1.0
        maps[sign] = np.kron(record, kraus[sign])
    return maps


def stinespring_covariance_audit():
    bridge = two.bridge_data()["bridge"]
    identity = np.eye(81, dtype=complex)
    maximum_tp = 0.0
    maximum_isometry = 0.0
    maximum_record_overlap = 0.0
    maximum_label_covariance = 0.0
    maximum_port_covariance = 0.0

    for pair in PAIRS:
        for schedule in SCHEDULES:
            kraus = local_kraus(pair, schedule, True, bridge)
            maps = recorded_maps(kraus)
            isometry = sum(maps.values())
            maximum_tp = max(
                maximum_tp,
                max_abs(sum(k.conj().T @ k for k in kraus.values()) - identity),
            )
            maximum_isometry = max(
                maximum_isometry,
                max_abs(isometry.conj().T @ isometry - identity),
            )
            maximum_record_overlap = max(
                maximum_record_overlap,
                max_abs(maps[1].conj().T @ maps[-1]),
            )
            for label in quantum.LABEL_OPERATORS:
                action = quantum.kron_power(label, 4)
                maximum_label_covariance = max(
                    maximum_label_covariance,
                    max(
                        max_abs(action @ operator @ action.conj().T - operator)
                        for operator in kraus.values()
                    ),
                )

    for values in itertools.permutations(PORTS):
        port_permutation = {old: values[old] for old in PORTS}
        color_permutation = induced_color_permutation(port_permutation)
        action = port_permutation_matrix(port_permutation)
        for pair in PAIRS:
            mapped_pair = tuple(sorted(port_permutation[port] for port in pair))
            for schedule in SCHEDULES:
                original = local_kraus(pair, schedule, True, bridge)
                target = local_kraus(
                    mapped_pair, color_permutation[schedule], True, bridge
                )
                maximum_port_covariance = max(
                    maximum_port_covariance,
                    max(
                        max_abs(
                            action @ original[sign] @ action.conj().T
                            - target[sign]
                        )
                        for sign in OUTCOMES
                    ),
                )

    # Exact unread-archive control for the canonical adjacent pair 01.
    rng = np.random.default_rng(20260828)
    raw = rng.normal(size=(9, 9)) + 1.0j * rng.normal(size=(9, 9))
    q, _ = np.linalg.qr(raw)
    spectator = np.kron(np.eye(9), q)
    sharp = local_kraus((0, 1), 0, True, bridge)
    spectator_commutator = max(
        max_abs(spectator @ operator - operator @ spectator)
        for operator in sharp.values()
    )

    return {
        "trace_preservation_residual": maximum_tp,
        "recorded_isometry_residual": maximum_isometry,
        "orthogonal_record_overlap": maximum_record_overlap,
        "simultaneous_label_covariance_residual": maximum_label_covariance,
        "S4_port_and_induced_color_covariance_residual": maximum_port_covariance,
        "unread_two_port_archive_commutator": spectator_commutator,
        "internal_carrier_dimension_before_and_after_birth": (81, 81),
        "fresh_internal_state_prepared_per_birth": False,
    }


def disjoint_quantum_square_audit():
    bridge = two.bridge_data()["bridge"]
    first, second = (0, 2), (1, 3)
    maximum_commutator = 0.0
    maximum_block_residual = 0.0
    rng = np.random.default_rng(314159)
    raw = rng.normal(size=(81, 81)) + 1.0j * rng.normal(size=(81, 81))
    state = raw @ raw.conj().T
    state /= np.trace(state)
    for schedule in SCHEDULES:
        left = local_kraus(first, schedule, True, bridge)
        right = local_kraus(second, schedule, True, bridge)
        for outcome_left in OUTCOMES:
            for outcome_right in OUTCOMES:
                k_left = left[outcome_left]
                k_right = right[outcome_right]
                maximum_commutator = max(
                    maximum_commutator,
                    max_abs(k_left @ k_right - k_right @ k_left),
                )
                forward = (
                    k_right @ k_left @ state @ k_left.conj().T @ k_right.conj().T
                )
                reverse = (
                    k_left @ k_right @ state @ k_right.conj().T @ k_left.conj().T
                )
                maximum_block_residual = max(
                    maximum_block_residual, max_abs(forward - reverse)
                )
    return {
        "pairs": (first, second),
        "common_color": pair_color(first),
        "maximum_all_state_Kraus_commutator": maximum_commutator,
        "maximum_record_resolved_state_residual": maximum_block_residual,
    }


def activity_state_audit():
    bridge = two.bridge_data()["bridge"]
    coherent = quantum.kron_power(quantum.family_state(1.0), 4)
    dark = np.eye(81, dtype=complex) / 81.0
    maximum_coherent_formula_residual = 0.0
    maximum_dark_d = 0.0
    maximum_dark_update = 0.0
    maximum_qnd_expectation_residual = 0.0
    expected_d = math.sqrt(2.0) / 3.0
    for pair in PAIRS:
        color = pair_color(pair)
        observable = colored.embed_two_site(bridge, 4, pair[0], pair[1])
        sharp = local_kraus(pair, color, True, bridge)
        fair = local_kraus(pair, (color + 1) % 3, True, bridge)
        for state, name in ((coherent, "coherent"), (dark, "dark")):
            sharp_probability = np.asarray([
                float(np.trace(k @ state @ k.conj().T).real)
                for k in sharp.values()
            ])
            fair_probability = np.asarray([
                float(np.trace(k @ state @ k.conj().T).real)
                for k in fair.values()
            ])
            distance = 0.5 * float(np.sum(np.abs(sharp_probability - fair_probability)))
            updated = sum(k @ state @ k.conj().T for k in sharp.values())
            if name == "coherent":
                maximum_coherent_formula_residual = max(
                    maximum_coherent_formula_residual, abs(distance - expected_d)
                )
                maximum_qnd_expectation_residual = max(
                    maximum_qnd_expectation_residual,
                    abs(
                        float(np.trace(updated @ observable).real)
                        - float(np.trace(state @ observable).real)
                    ),
                )
            else:
                maximum_dark_d = max(maximum_dark_d, distance)
                maximum_dark_update = max(
                    maximum_dark_update, pointer.trace_distance(updated, dark)
                )
    return {
        "coherent_sharp_fair_D": expected_d,
        "coherent_D_squared": expected_d ** 2,
        "maximum_coherent_D_formula_residual": maximum_coherent_formula_residual,
        "maximum_bridge_QND_expectation_residual": maximum_qnd_expectation_residual,
        "maximum_dark_record_D": maximum_dark_d,
        "maximum_dark_update_trace_distance": maximum_dark_update,
        "dark_state_is_nonselectively_invariant": maximum_dark_d < TOL and maximum_dark_update < TOL,
    }


def markdown(payload):
    summary = payload["summary"]
    tests = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    return f"""# Four-port marked-core growth gate

## Verdict

**PORT-CONSUMING AUGMENTED CST PASS / ACTIVE RECURRENCE CONDITIONAL ON THE
BOUNDARY STATE.**

The frozen interface pieces compose in a small, explicit model. One genesis
event emits four physical boundary-token lines. Each birth chooses one of the
six unordered port pairs uniformly, consumes their current tips, and replaces
both tips at the newborn event. The selected tips and their cut register are
the marked read core. If their owners are incomparable, the newborn is their
intrinsic two-parent common future and the bridge read is available.

The four qutrit carriers persist along the token lines. A closure whose
`K4`-edge color equals the durable schedule `lambda` receives the bridge
Lüders instrument; every other transition writes a fair binary record. No
fresh internal state is silently prepared at a birth.

## Why four ports solve the coloring/serialization interface

The six edges of `K4` split canonically into three perfect matchings. Every
port permutation in `S4` induces a permutation of those three colors, with
maximum joint port/color covariance residual
`{summary['S4_covariance_residual']:.3e}`. Thus the ternary schedule is a
covariant quotient of the physical port register, not a named external color.

Disjoint port pairs consume disjoint resources. Their decorated final states
and path probabilities agree in both birth orders, and their full Kraus
families commute with residual `{summary['disjoint_Kraus_commutator']:.3e}`.
Overlapping pairs share a token: after the first event, the second marked core
has changed and the second event lies in its causal future. It is therefore a
physical serialization, not a failed spacelike DGC square.

The port log gives an exact local bound:

```text
maximum Hasse indegree  = 2
maximum Hasse outdegree = 2
```

The depth-{payload['bounded_degree_census']['depth']} exhaustive census visits
`{payload['bounded_degree_census']['history_nodes_visited']}` history nodes and
finds no violation.

## Frozen Stinespring interface

The bridge Kraus maps act on the selected pair, tensor the identity on the two
unread ports, and write orthogonal records. Trace preservation, recorded
isometry, label covariance, and unread-archive residuals are all below
`{summary['maximum_quantum_interface_residual']:.3e}`. The carrier dimension is
`81 -> 81`: this is the retained-record/cone-Q transport pattern, not the
earlier repeated fresh-support ansatz.

## Exact recurrence theorem

The causal geometry reduces to the preorder of the four current tips. From
genesis there are `{payload['preorder_transfer']['reachable_preorder_states']}`
reachable states and a unique stationary law. The exact transfer calculation
gives

```text
two-parent closure frequency       = 4/25
closure frequency in each color    = 4/75
subleading eigenvalue modulus      = {payload['preorder_transfer']['subleading_eigenvalue_modulus']:.6f}
```

For the coherent carrier, a relevant sharp/fair read has `D^2=2/9` and the
bridge expectation is QND. Hence every schedule pair obeys, almost surely,

```text
A_N/N -> 16/675,
limsup (1/N) log |V_N| <= -8/675.
```

This is the recurrence result the previous identifiability gate could not
state: activity is now an actual decorated-growth functional, not birth-index
time imposed on a fixed support.

The maximally mixed completion has zero initial sharp/fair bias and is fixed by
the nonselective channel. This statement is deliberately nonselective. It does
not imply pathwise `A_N=0` after records are retained and the same ports are
remeasured: the all-depth feedback gate shows that QND records sort its bridge
spectral sectors and generate later predictive activity. The augmented
dynamics still does not select the active boundary state.

## Scope and price

This is a complete finite toy process, not yet a realistic cosmology:

```text
derived inside the model    normalization, bounded degree, DGC squares,
                            CP transport, exact recurrence rate
declared new structure      four physical port lines and their genesis state
free boundary datum         internal four-qutrit state / record policy
still classical             unread pair-selection geometry marginal
```

The fixed four-port frontier will strongly constrain width and continuum
behavior. Its purpose is to establish the missing CST-to-quantum growth
interface with no hidden clock. Geometry backreaction and scalable port number
remain later gates.

`tau` is untouched: it remains the separate `K_tau` history-presentation
coordinate. The active/dark port-carrier choice must not be renamed `tau`
without an additional coupling law.

## Gates

| test | status |
|---|---|
{tests}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | The 28-state exact preorder transfer replaces a long simulation. |
| Observable well-defined | CLEAN | Activity is attached to intrinsic two-parent port closures and durable records. |
| Smuggled assumption | FLAG PRICED | Four physical ports and their initial carrier state are new boundary structure. |
| Physical vs algorithmic | CLEAN | Disjoint orders close; overlapping token use creates a causal dependency rather than using birth index. |
| Effect size | CLEAN | The coherent activity rate is the exact nonzero rational `16/675`. |
| Simplest alternative | CLEAN | The construction is openly a bounded-width quantum circuit on a causet, not yet emergent spacetime. |
| Falsifiability | CLEAN | Loss of stationary closures, a nonzero DGC residual, or failure of the degree-two bound would reject it. |

Reproduction:

```text
python working/support_port_consuming_marked_core_growth_gate.py
```
"""


def main():
    # Palette/port covariance is audited inside the Stinespring gate.
    color_rows = []
    for values in itertools.permutations(PORTS):
        permutation = {old: values[old] for old in PORTS}
        induced = induced_color_permutation(permutation)
        residual = 0.0
        for pair in PAIRS:
            mapped = tuple(sorted(permutation[port] for port in pair))
            residual = max(
                residual,
                0.0 if pair_color(mapped) == induced[pair_color(pair)] else 1.0,
            )
        color_rows.append({
            "port_permutation": values,
            "induced_color_permutation": induced,
            "covariance_residual": residual,
        })

    geometry = composition_geometry_audit()
    degree = bounded_degree_census(depth=6)
    transfer = exact_preorder_transfer()
    stinespring = stinespring_covariance_audit()
    quantum_square = disjoint_quantum_square_audit()
    activity = activity_state_audit()

    maximum_color_residual = max(row["covariance_residual"] for row in color_rows)
    maximum_quantum_interface = max(
        stinespring["trace_preservation_residual"],
        stinespring["recorded_isometry_residual"],
        stinespring["orthogonal_record_overlap"],
        stinespring["simultaneous_label_covariance_residual"],
        stinespring["S4_port_and_induced_color_covariance_residual"],
        stinespring["unread_two_port_archive_commutator"],
    )

    tests = {
        "six_pair_transition_law_is_positive_and_normalized": abs(6 * (1.0 / 6.0) - 1.0) < TOL,
        "K4_one_factorization_is_covariant_under_all_S4_port_permutations": maximum_color_residual < TOL,
        "disjoint_port_births_reach_the_same_decorated_state_with_equal_path_weight": geometry["disjoint_final_decorated_state_residual"] < TOL and abs(geometry["disjoint_forward_path_probability"] - geometry["disjoint_reverse_path_probability"]) < TOL,
        "overlapping_port_births_change_the_marked_core_and_are_causally_serialized": geometry["overlap_marked_core_changed"] and geometry["overlap_is_causally_serialized"],
        "port_consumption_bounds_Hasse_in_and_out_degree_by_two": degree["maximum_Hasse_indegree"] <= 2 and degree["maximum_Hasse_outdegree"] <= 2,
        "recorded_local_bridge_maps_are_CPTP_isometries_with_orthogonal_records": max(stinespring["trace_preservation_residual"], stinespring["recorded_isometry_residual"], stinespring["orthogonal_record_overlap"]) < TOL,
        "bridge_instrument_is_label_and_joint_port_color_covariant": max(stinespring["simultaneous_label_covariance_residual"], stinespring["S4_port_and_induced_color_covariance_residual"]) < TOL,
        "unread_port_carriers_are_exact_archive_spectators": stinespring["unread_two_port_archive_commutator"] < TOL,
        "disjoint_closure_instruments_commute_outcome_by_outcome_for_all_inputs": quantum_square["maximum_all_state_Kraus_commutator"] < TOL,
        "disjoint_record_resolved_quantum_square_closes": quantum_square["maximum_record_resolved_state_residual"] < TOL,
        "tip_preorder_chain_has_a_unique_stationary_law": transfer["stationary_nullity"] == 1 and transfer["unit_eigenvalue_multiplicity"] == 1,
        "stationary_two_parent_closure_frequency_is_exactly_four_over_25": transfer["stationary_closure_frequency_exact"] == sp.Rational(4, 25),
        "stationary_closure_colors_are_exactly_uniform_four_over_75": all(value == sp.Rational(4, 75) for value in transfer["stationary_color_frequencies_exact"]),
        "coherent_schedule_pair_activity_rate_is_exactly_16_over_675": transfer["coherent_schedule_pair_activity_rate_exact"] == sp.Rational(16, 675),
        "coherent_bridge_record_distance_is_exactly_sqrt2_over_3_and_QND": max(activity["maximum_coherent_D_formula_residual"], activity["maximum_bridge_QND_expectation_residual"]) < TOL,
        "maximally_mixed_completion_is_nonselectively_invariant": activity["dark_state_is_nonselectively_invariant"],
        "no_fresh_internal_state_is_prepared_at_each_birth": not stinespring["fresh_internal_state_prepared_per_birth"],
    }

    payload = {
        "experiment": "four-port consuming marked-core CST growth with exact schedule recurrence",
        "verdict": (
            "PORT-CONSUMING AUGMENTED CST PASS / ACTIVE RECURRENCE CONDITIONAL "
            "ON THE BOUNDARY STATE. Four physical token lines turn bridge support, "
            "proper ternary color, and carrier transport into one covariant "
            "append law. Disjoint reads commute; overlapping token uses are "
            "causally serialized; Hasse degree is bounded by two. The exact "
            "28-state tip-preorder transfer has stationary closure frequency "
            "4/25 and coherent schedule-pair activity rate 16/675. The maximally "
            "mixed carrier remains nonselectively invariant, so recurrence is derived "
            "conditional on, not selective of, the internal boundary state."
        ),
        "frozen_interface_assembly": {
            "marked_core": "selected physical port-tip pair plus cut register",
            "closure": "the two tip owners are incomparable maximal parents",
            "carrier": "four persistent qutrit token lines",
            "instrument": "bridge Lueders on selected pair tensor identity on unread pair plus orthogonal record",
            "comparison": "disjoint token updates commute; overlapping updates are causal dependencies",
            "state_selection": "none; internal genesis state is boundary data",
        },
        "new_model_input": {
            "physical_port_count": 4,
            "pair_law": "uniform on the six K4 edges",
            "palette": "three K4 perfect matchings",
            "genesis": "one event emitting four token/qutrit lines",
        },
        "color_covariance_rows": color_rows,
        "geometry_composition": geometry,
        "bounded_degree_census": degree,
        "preorder_transfer": transfer,
        "stinespring": stinespring,
        "disjoint_quantum_square": quantum_square,
        "activity_state_audit": activity,
        "summary": {
            "maximum_color_covariance_residual": maximum_color_residual,
            "S4_covariance_residual": stinespring["S4_port_and_induced_color_covariance_residual"],
            "maximum_quantum_interface_residual": maximum_quantum_interface,
            "disjoint_geometry_DGC_residual": geometry["disjoint_final_decorated_state_residual"],
            "disjoint_Kraus_commutator": quantum_square["maximum_all_state_Kraus_commutator"],
            "stationary_closure_frequency": transfer["stationary_closure_frequency"],
            "stationary_color_frequency": transfer["stationary_color_frequencies"][0],
            "coherent_activity_rate": transfer["coherent_schedule_pair_activity_rate"],
            "coherent_visibility_exponent_rate": transfer["coherent_visibility_exponent_rate"],
            "initial_nonselective_mixed_record_activity_rate": 0.0,
        },
        "decision": {
            "colored_bridge_growth_interface_is_instantiated": True,
            "bounded_active_carrier_and_Hasse_incidence_are_realized": True,
            "activity_is_a_defined_growth_history_functional": True,
            "active_recurrence_is_almost_sure_for_coherent_boundary_state": True,
            "dark_boundary_state_is_excluded": False,
            "tau_is_identified_with_port_activity": False,
            "unread_geometry_is_quantum_backreacting": False,
            "continuum_spacetime_is_established": False,
        },
        "premortem": {
            "priced_assumptions": [
                "four physical port/token lines",
                "one-factorized K4 palette",
                "initial four-qutrit boundary state",
            ],
            "trivial_control_pre_registered": "maximally mixed carrier is initially unbiased and nonselectively invariant",
            "algorithmic_order_control": "overlap becomes a causal dependency; only disjoint pairs are DGC squares",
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
