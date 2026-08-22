"""Finite causal network built from the selected Fibonacci tube interaction.

Persistent right-M2 tube memories occupy a homogeneous spatial ring.  One
append-only event creates a geometry mediator in |+>, applies the shortest
derived entangling word GA GB B GB GA to an oriented neighbouring pair, and
records the outgoing geometry channel.  Forgetting that record gives a local
CPTP memory channel; retaining it gives the corresponding quantum instrument.

Spatial relabeling covariance selects a uniform event frequency on the ring.
The script tests this selection, exact Markov locality, its biased-rate
positive control, finite-speed signal propagation, and the emitted coarse
geometry record.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    selected = runpy.run_path(str(HERE / "fusion_tube_interaction_selection.py"))

F = selected["F"]
R = selected["R"]
R_su = selected["R_su"]
I2 = selected["I2"]
Z = selected["Z"]
plus = selected["plus"]
zero = selected["zero"]
one = selected["one"]
pair_interaction = selected["pair_interaction"]


def max_abs(value):
    return float(np.max(np.abs(value)))


def trace_distance(first, second):
    difference = (first - second + (first - second).conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(difference))))


def partial_density(density, keep, number):
    keep = tuple(keep)
    rest = tuple(site for site in range(number) if site not in keep)
    tensor = density.reshape((2,) * (2 * number))
    permutation = keep + rest + tuple(number + site for site in keep) + tuple(
        number + site for site in rest
    )
    kept_dimension = 2 ** len(keep)
    rest_dimension = 2 ** len(rest)
    tensor = tensor.transpose(permutation).reshape(
        kept_dimension, rest_dimension, kept_dimension, rest_dimension
    )
    return np.einsum("arbr->ab", tensor)


def product_vector(states):
    out = np.array([1.0], dtype=complex)
    for state in states:
        out = np.kron(out, state)
    return out


def embed_operator(operator, sites, number):
    """Embed an ordered two-qubit operator at arbitrary sites."""
    dimension = 2 ** number
    out = np.zeros((dimension, dimension), dtype=complex)
    for column in range(dimension):
        bits = list(np.unravel_index(column, (2,) * number))
        local_in = 2 * bits[sites[0]] + bits[sites[1]]
        for local_out in range(4):
            amplitude = operator[local_out, local_in]
            if abs(amplitude) < 1e-15:
                continue
            output_bits = bits.copy()
            output_bits[sites[0]] = local_out // 2
            output_bits[sites[1]] = local_out % 2
            row = np.ravel_multi_index(tuple(output_bits), (2,) * number)
            out[row, column] += amplitude
    return out


def negativity(density):
    partial = density.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    return float(np.sum(np.maximum(0.0, -np.linalg.eigvalsh(partial))))


print("=== local event instrument ===")
GA = pair_interaction("A")
GB = pair_interaction("B")
B = np.kron(F @ R @ F, np.eye(4))
EVENT = GA @ GB @ B @ GB @ GA
event_unitarity = max_abs(EVENT.conj().T @ EVENT - np.eye(8))

# K_g = <g| EVENT |+> maps the two persistent memories through an event whose
# outgoing geometry bit g is appended to the log.
event_tensor = EVENT.reshape(2, 2, 2, 2, 2, 2)
STATIC_KRAUS = []
for geometry_out in range(2):
    component = np.tensordot(
        event_tensor[geometry_out], plus, axes=([2], [0])
    ).reshape(4, 4)
    STATIC_KRAUS.append(component)

# If the target event advances the fusion-tree incidence, comparison with the
# next event is not in the old resolved-channel basis: F is the required
# associator.  This supplies a derived kinetic branch with no new angle.
TARGET_RECOUPLING = np.kron(I2, F)
KRAUS = [TARGET_RECOUPLING @ k for k in STATIC_KRAUS]
tp_residual = max_abs(sum(k.conj().T @ k for k in KRAUS) - np.eye(4))
choi = sum(np.outer(k.reshape(-1), k.reshape(-1).conj()) for k in KRAUS)
choi_rank = int(np.sum(np.linalg.eigvalsh(choi) > 1e-10))
choi_minimum = float(np.min(np.linalg.eigvalsh(choi)))

rho_plus_plus = np.outer(np.kron(plus, plus), np.kron(plus, plus).conj())
rho_after = sum(k @ rho_plus_plus @ k.conj().T for k in KRAUS)
event_negativity = negativity(rho_after)
outcome_probability = np.array([
    np.trace(k @ rho_plus_plus @ k.conj().T).real for k in KRAUS
])
print("event unitarity / instrument TP      : %.3e / %.3e" %
      (event_unitarity, tp_residual))
print("Choi rank / minimum eigenvalue       : %d / %.3e" %
      (choi_rank, choi_minimum))
print("tree-advancing A-B negativity         : %.6f" % event_negativity)
print("geometry record probabilities       : %.6f / %.6f" %
      tuple(outcome_probability))
ZA = np.kron(Z, I2)
ZB = np.kron(I2, Z)
static_charge_residual = max(
    max_abs(sum(k.conj().T @ ZA @ k for k in STATIC_KRAUS) - ZA),
    max_abs(sum(k.conj().T @ ZB @ k for k in STATIC_KRAUS) - ZB),
)
kinetic_charge_change = max_abs(
    sum(k.conj().T @ ZB @ k for k in KRAUS) - ZB
)
print("fixed-tree local-Z invariance        : %.3e" % static_charge_residual)
print("tree-advance target-Z change         : %.3e" % kinetic_charge_change)
if max(event_unitarity, tp_residual) > 1e-10 or choi_minimum < -1e-10:
    raise AssertionError("selected local event is not a CPTP instrument")
if event_negativity < 1e-5:
    raise AssertionError("selected local event lost its quantum interaction")
if static_charge_residual > 1e-10 or kinetic_charge_change < 1e-5:
    raise AssertionError("fixed-tree/recoupling propagation fork is inactive")


print("\n=== event-frequency selection ===")
N = 6
# Translation covariance gives p_i=p_{i+1}; event-count time fixes sum p_i=1.
frequency_constraints = []
frequency_rhs = []
for edge in range(N - 1):
    row = np.zeros(N)
    row[edge] = 1.0
    row[edge + 1] = -1.0
    frequency_constraints.append(row)
    frequency_rhs.append(0.0)
frequency_constraints.append(np.ones(N))
frequency_rhs.append(1.0)
frequency_constraints = np.asarray(frequency_constraints)
frequency_rhs = np.asarray(frequency_rhs)
frequency_rank = int(np.linalg.matrix_rank(frequency_constraints))
frequencies = np.linalg.solve(frequency_constraints, frequency_rhs)
frequency_residual = max_abs(frequencies - np.ones(N) / N)
print("frequency constraint rank/nullity    : %d / %d" %
      (frequency_rank, N - frequency_rank))
print("selected per-edge frequency          : %.12f" % frequencies[0])
print("uniform-law residual                 : %.3e" % frequency_residual)
if frequency_rank != N or frequency_residual > 1e-14:
    raise AssertionError("homogeneous causal covariance did not select uniform rates")


print("\n=== finite ring instrument and locality ===")
FULL_KRAUS = []
FULL_STATIC_KRAUS = []
for edge in range(N):
    sites = (edge, (edge + 1) % N)
    FULL_KRAUS.append([embed_operator(k, sites, N) for k in KRAUS])
    FULL_STATIC_KRAUS.append([
        embed_operator(k, sites, N) for k in STATIC_KRAUS
    ])


def edge_channel(density, edge):
    return sum(k @ density @ k.conj().T for k in FULL_KRAUS[edge])


def static_edge_channel(density, edge):
    return sum(k @ density @ k.conj().T for k in FULL_STATIC_KRAUS[edge])


def network_channel(density, weights=frequencies):
    return sum(weights[edge] * edge_channel(density, edge) for edge in range(N))


def static_network_channel(density):
    return sum(frequencies[edge] * static_edge_channel(density, edge)
               for edge in range(N))


def shift_operator():
    dimension = 2 ** N
    out = np.zeros((dimension, dimension), dtype=complex)
    for column in range(dimension):
        bits = list(np.unravel_index(column, (2,) * N))
        shifted = [0] * N
        for site, bit in enumerate(bits):
            shifted[(site + 1) % N] = bit
        row = np.ravel_multi_index(tuple(shifted), (2,) * N)
        out[row, column] = 1.0
    return out


rng = np.random.default_rng(260325503)
trial = rng.normal(size=(2 ** N, 2 ** N)) + 1j * rng.normal(size=(2 ** N, 2 ** N))
trial = trial @ trial.conj().T
trial /= np.trace(trial)
SHIFT = shift_operator()
translation_residual = max_abs(
    network_channel(SHIFT @ trial @ SHIFT.conj().T)
    - SHIFT @ network_channel(trial) @ SHIFT.conj().T
)

biased = np.ones(N)
biased[0] = 2.0
biased /= np.sum(biased)
biased_residual = max_abs(
    network_channel(SHIFT @ trial @ SHIFT.conj().T, biased)
    - SHIFT @ network_channel(trial, biased) @ SHIFT.conj().T
)

commuting_residual = max_abs(
    edge_channel(edge_channel(trial, 0), 3)
    - edge_channel(edge_channel(trial, 3), 0)
)
adjacent_residual = max_abs(
    edge_channel(edge_channel(trial, 0), 1)
    - edge_channel(edge_channel(trial, 1), 0)
)
static_adjacent_residual = max_abs(
    static_edge_channel(static_edge_channel(trial, 0), 1)
    - static_edge_channel(static_edge_channel(trial, 1), 0)
)

spectator_before = partial_density(trial, (4,), N)
spectator_after = partial_density(edge_channel(trial, 0), (4,), N)
spectator_residual = max_abs(spectator_before - spectator_after)

instrument_tp = max_abs(
    sum(
        frequencies[edge] * k.conj().T @ k
        for edge in range(N) for k in FULL_KRAUS[edge]
    ) - np.eye(2 ** N)
)
print("ring instrument TP residual          : %.3e" % instrument_tp)
print("translation covariance residual      : %.3e" % translation_residual)
print("biased-rate positive control         : %.3e" % biased_residual)
print("disjoint / adjacent order residual   : %.3e / %.3e" %
      (commuting_residual, adjacent_residual))
print("fixed-tree adjacent order residual    : %.3e" % static_adjacent_residual)
print("one-event remote spectator residual  : %.3e" % spectator_residual)
if max(instrument_tp, translation_residual, commuting_residual,
       static_adjacent_residual, spectator_residual) > 1e-10:
    raise AssertionError("finite network failed covariance or Markov locality")
if min(biased_residual, adjacent_residual) < 1e-8:
    raise AssertionError("biased-rate rejection control is inactive")


print("\n=== exact averaged propagation ===")
states_zero = [plus.copy() for _ in range(N)]
states_one = [plus.copy() for _ in range(N)]
states_zero[0] = zero
states_one[0] = one
vector_zero = product_vector(states_zero)
vector_one = product_vector(states_one)
rho_zero = np.outer(vector_zero, vector_zero.conj())
rho_one = np.outer(vector_one, vector_one.conj())


def signal_profile(first, second):
    return np.array([
        trace_distance(
            partial_density(first, (site,), N),
            partial_density(second, (site,), N),
        ) for site in range(N)
    ])


def geometry_profile(density):
    return np.array([
        np.trace(FULL_KRAUS[edge][1] @ density
                 @ FULL_KRAUS[edge][1].conj().T).real
        for edge in range(N)
    ])


checkpoints = {0, 1, 2, 3, 6, 12, 24}
profiles = {}
geometry_differences = {}
global_distances = {}
activities = {}
causal_residual = 0.0
for step in range(25):
    profile = signal_profile(rho_zero, rho_one)
    geometry_difference = np.abs(
        geometry_profile(rho_zero) - geometry_profile(rho_one)
    )
    if step in checkpoints:
        profiles[step] = profile
        geometry_differences[step] = geometry_difference
        global_distances[step] = trace_distance(rho_zero, rho_one)
        activities[step] = (
            float(np.mean(geometry_profile(rho_zero))),
            float(np.mean(geometry_profile(rho_one))),
        )
    if step <= 2:
        for site in range(N):
            distance = min(site, N - site)
            if distance > step:
                causal_residual = max(causal_residual, profile[site])
    rho_zero = network_channel(rho_zero)
    rho_one = network_channel(rho_one)

for step in sorted(checkpoints):
    print("t=%2d local signal                  : %s" %
          (step, " ".join("%.6f" % value for value in profiles[step])))
print("outside-light-cone residual          : %.3e" % causal_residual)
print("global distance t=0/6/12/24          : %.6f / %.6f / %.6f / %.6f" %
      tuple(global_distances[step] for step in (0, 6, 12, 24)))
print("geometry-profile response t=1/2/3   : %.6f / %.6f / %.6f" %
      tuple(np.max(geometry_differences[step]) for step in (1, 2, 3)))
print("coarse activity t=0 (zero/one)       : %.6f / %.6f" % activities[0])
print("coarse activity t=24 (zero/one)      : %.6f / %.6f" % activities[24])

distance_two_signal = profiles[3][2]
contractivity_residual = max(
    global_distances[later] - global_distances[earlier]
    for earlier, later in ((0, 6), (6, 12), (12, 24))
)
if causal_residual > 1e-10 or distance_two_signal < 1e-7:
    raise AssertionError("signal did not propagate inside the exact causal cone")
if contractivity_residual > 1e-10:
    raise AssertionError("averaged CPTP evolution violated trace-distance contraction")
if max(geometry_differences[1]) < 1e-7:
    raise AssertionError("the append-only geometry record is insensitive to matter")


print("\n=== fixed-tree no-propagation control ===")
static_zero = np.outer(vector_zero, vector_zero.conj())
static_one = np.outer(vector_one, vector_one.conj())
for _step in range(4):
    static_zero = static_network_channel(static_zero)
    static_one = static_network_channel(static_one)
static_profile = signal_profile(static_zero, static_one)
static_beyond_neighbour = float(np.max(static_profile[2:N - 1]))
print("fixed-tree signal after four events  : %s" %
      " ".join("%.6f" % value for value in static_profile))
print("fixed-tree beyond-neighbour signal   : %.3e" % static_beyond_neighbour)
if static_beyond_neighbour > 1e-10:
    raise AssertionError("diagonal fixed-tree branch evaded its local-Z no-go")


print("\n=== retained-log quantum branch ===")
EVENT_ADVANCING = np.kron(I2, TARGET_RECOUPLING) @ EVENT


def apply_unitary_state(vector, operator, sites, number):
    rest = tuple(site for site in range(number) if site not in sites)
    permutation = tuple(sites) + rest
    inverse = np.argsort(permutation)
    tensor = vector.reshape((2,) * number).transpose(permutation)
    tensor = operator @ tensor.reshape(2 ** len(sites), -1)
    return tensor.reshape((2,) * number).transpose(inverse).reshape(-1)


def pure_partial_density(vector, keep, number):
    keep = tuple(keep)
    rest = tuple(site for site in range(number) if site not in keep)
    matrix = vector.reshape((2,) * number).transpose(keep + rest).reshape(
        2 ** len(keep), 2 ** len(rest)
    )
    return matrix @ matrix.conj().T


# Select the propagation log by exhaustive shortest-word search on an open
# four-memory chain.  This avoids choosing a favorable schedule by hand.
MEMORIES = 4
OPEN_KRAUS = [
    [embed_operator(k, (edge, edge + 1), MEMORIES) for k in KRAUS]
    for edge in range(MEMORIES - 1)
]
open_zero_vector = product_vector([zero] + [plus] * (MEMORIES - 1))
open_one_vector = product_vector([one] + [plus] * (MEMORIES - 1))
open_zero_initial = np.outer(open_zero_vector, open_zero_vector.conj())
open_one_initial = np.outer(open_one_vector, open_one_vector.conj())


def open_edge_channel(density, edge):
    return sum(k @ density @ k.conj().T for k in OPEN_KRAUS[edge])


selected_log = None
selected_endpoint_signal = 0.0
for length in range(3, 9):
    length_best_log = None
    length_best_signal = 0.0
    for log in itertools.product(range(MEMORIES - 1), repeat=length):
        if any(edge not in log for edge in range(MEMORIES - 1)):
            continue
        first = open_zero_initial
        second = open_one_initial
        for edge in log:
            first = open_edge_channel(first, edge)
            second = open_edge_channel(second, edge)
        endpoint_signal = trace_distance(
            partial_density(first, (MEMORIES - 1,), MEMORIES),
            partial_density(second, (MEMORIES - 1,), MEMORIES),
        )
        if endpoint_signal > length_best_signal:
            length_best_signal = endpoint_signal
            length_best_log = log
    if length_best_signal > 1e-8:
        selected_log = length_best_log
        selected_endpoint_signal = length_best_signal
        break

if selected_log is None:
    raise AssertionError("no propagating causal log found through length eight")
EVENTS = len(selected_log)
TOTAL_QUBITS = EVENTS + MEMORIES
retained_zero = product_vector(
    [plus] * EVENTS + [zero] + [plus] * (MEMORIES - 1)
)
retained_one = product_vector(
    [plus] * EVENTS + [one] + [plus] * (MEMORIES - 1)
)
for event, edge in enumerate(selected_log):
    sites = (event, EVENTS + edge, EVENTS + edge + 1)
    retained_zero = apply_unitary_state(
        retained_zero, EVENT_ADVANCING, sites, TOTAL_QUBITS
    )
    retained_one = apply_unitary_state(
        retained_one, EVENT_ADVANCING, sites, TOTAL_QUBITS
    )

retained_overlap = abs(np.vdot(retained_zero, retained_one))
retained_global_distance = np.sqrt(max(0.0, 1.0 - retained_overlap ** 2))
retained_final_signal = trace_distance(
    pure_partial_density(
        retained_zero,
        (TOTAL_QUBITS - 1,), TOTAL_QUBITS,
    ),
    pure_partial_density(
        retained_one,
        (TOTAL_QUBITS - 1,), TOTAL_QUBITS,
    ),
)
print("shortest propagating edge log        : %s" %
      " ".join(str(edge) for edge in selected_log))
print("coarse / retained endpoint signal    : %.6f / %.6f" %
      (selected_endpoint_signal, retained_final_signal))
print("retained global distance             : %.12f" % retained_global_distance)
if abs(retained_global_distance - 1.0) > 1e-10 or retained_final_signal < 1e-7:
    raise AssertionError("retained append-only branch failed stable propagation")


print("\nVERDICT")
print("Homogeneous relabeling covariance and event-count normalization uniquely")
print("select one event per edge per N events; the continuous common rate remains")
print("a choice of clock.  The resulting Fibonacci instrument is CPTP,")
print("translation covariant, exactly spectator-local, and has a strict causal")
print("light cone.  A local charge signal propagates through the persistent tube")
print("memories only when event incidence supplies the required F recoupling;")
print("the fixed-tree branch is an exact local-charge no-propagation sector.")
print("Retaining the append-only geometry log preserves global distinguishability,")
print("whereas forgetting it gives a contractive classical coarse-geometry regime.")
print("ALL CHECKS PASSED")
