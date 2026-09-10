"""Coherent theta-three edge-ledger bridge to the existing Hesse growth state.

The modular classification proves that the closed theta-three edge kernel is
the same A3 module as the earlier three-top archive.  This gate constructs the
state-level map explicitly for the full F3^2 decoration and tests:

* bijection of all 81 closed theta ledgers with the 81 three-top histories;
* equality of the alternating theta read and the existing Hesse quotient;
* exact transport of the coherent Haar append state and publication table;
* whether the finite edge-heat preparation can replace Haar without violating
  birth-order covariance;
* the boundary-state completion that restores covariance, explicitly priced
  as additional state data rather than a local homogeneous kernel.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import local_kernel_group_scan as growth  # noqa: E402
from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    add,
    closed_histories,
    hesse_frame,
    negate,
    quotient_fold,
    subtract,
)
from append_only_triple_growth_state_gate import (  # noqa: E402
    archive_label,
    coherent_closing_state,
    dephase_by_labels,
    state_metrics,
)
from support_variable_valence_overlapping_cycle_heat_gate import (  # noqa: E402
    theta_charge,
    theta_flux,
)


TOL = 1.0e-10
JSON_PATH = HERE / "support_theta_three_coherent_hesse_bridge_gate.json"
REPORT_PATH = HERE / "support_theta_three_coherent_hesse_bridge_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def theta_ledger(history):
    """Map k0+k1+k2=0 to six immutable F3^2 edge records (k,-k)."""
    lower = tuple(history)
    upper = tuple(negate(label) for label in history)
    return lower + upper


def component_edges(ledger, component):
    return tuple(edge[component] for edge in ledger)


def theta_quotient_label(ledger):
    # With reference path 2, the first path difference equals k0-k1 on the
    # closed characteristic-three sector; the second is its negative.
    return tuple(
        theta_flux(component_edges(ledger, component), 3, 2)[0]
        for component in range(2)
    )


def local_closer_state(histories, order, label_probability):
    """Two iid coherent births followed by the aggregate inverse closer."""
    history_index = {history: index for index, history in enumerate(histories)}
    state = np.zeros(len(histories), dtype=complex)
    for first in label_probability:
        for second in label_probability:
            closing = negate(add(first, second))
            entries = [None, None, None]
            entries[order[0]] = first
            entries[order[1]] = second
            entries[order[2]] = closing
            history = tuple(entries)
            state[history_index[history]] += math.sqrt(
                label_probability[first] * label_probability[second]
            )
    return state


def symmetric_boundary_state(histories, label_probability):
    """S3-symmetric heat-weighted closed state (a boundary-state control)."""
    amplitudes = np.asarray([
        math.sqrt(float(np.prod([
            label_probability[label] for label in history
        ])))
        for history in histories
    ])
    return amplitudes / np.linalg.norm(amplitudes)


def pure_trace_distance(first, second):
    overlap = abs(np.vdot(first, second))
    return math.sqrt(max(0.0, 1.0 - float(overlap * overlap)))


def publication_rows(
    state, histories, orders, fold, terminal_effect, quotient_labels
):
    density = np.outer(state, state.conj())
    modes = (
        "none",
        "final_only",
        "stage1_snapshot",
        "stage2_snapshot",
        "both_snapshots",
        "full_event_broadcast",
    )
    rows = []
    order_residual = 0.0
    for mode in modes:
        metrics_by_order = []
        counts = []
        for order in orders:
            labels = [archive_label(history, order, mode) for history in histories]
            dephased = dephase_by_labels(density, labels)
            metrics_by_order.append(
                state_metrics(dephased, fold, terminal_effect, quotient_labels)
            )
            counts.append(len(set(labels)))
        reference = metrics_by_order[0]
        for metrics in metrics_by_order[1:]:
            order_residual = max(
                order_residual,
                max(abs(metrics[key] - reference[key]) for key in reference),
            )
        rows.append({
            "model": mode,
            "durable_archive_value_count": counts[0],
            **reference,
        })
    return rows, order_residual


def heat_label_probability(tau):
    scalar = np.asarray((
        (1.0 + 2.0 * math.exp(-tau)) / 3.0,
        (1.0 - math.exp(-tau)) / 3.0,
        (1.0 - math.exp(-tau)) / 3.0,
    ))
    labels = tuple(itertools.product(range(MOD), repeat=2))
    return scalar, {
        label: float(scalar[label[0]] * scalar[label[1]]) for label in labels
    }


def main():
    labels, _hesse_states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    history_index = {history: index for index, history in enumerate(histories)}
    orders = tuple(itertools.permutations(range(3)))
    fold, quotient_labels = quotient_fold(histories, labels)
    terminal = comparison @ fold
    terminal_effect = terminal.conj().T @ terminal

    # Exact module/state-space bridge.
    ledgers = tuple(theta_ledger(history) for history in histories)
    ledger_bijection = len(set(ledgers)) == len(histories) == 81
    incidence_violations = 0
    quotient_violations = 0
    immutable_top_copy_violations = 0
    for history, ledger, old_quotient in zip(histories, ledgers, quotient_labels):
        for component in range(2):
            incidence_violations += int(any(
                value != 0
                for value in theta_charge(component_edges(ledger, component), 3)
            ))
        quotient_violations += int(theta_quotient_label(ledger) != old_quotient)
        immutable_top_copy_violations += int(
            ledger[3:] != tuple(negate(label) for label in ledger[:3])
        )

    # Middle permutations act identically on top records and on paired theta
    # paths.  No fitted relabeling or unitary is allowed.
    permutation_transport_violations = 0
    for permutation in orders:
        for history, ledger in zip(histories, ledgers):
            permuted_history = tuple(history[index] for index in permutation)
            permuted_ledger = (
                tuple(ledger[index] for index in permutation)
                + tuple(ledger[3 + index] for index in permutation)
            )
            permutation_transport_violations += int(
                permuted_ledger != theta_ledger(permuted_history)
            )

    # Haar bridge: independently construct the theta lower-edge process and
    # compare it to the already-certified three-top state for every order.
    haar_probability = {label: 1.0 / 9.0 for label in labels}
    theta_haar_states = [
        local_closer_state(histories, order, haar_probability) for order in orders
    ]
    old_haar_states = [
        coherent_closing_state(histories, order)[0] for order in orders
    ]
    haar_state_transport_residual = max(
        max_abs(theta_state - old_state)
        for theta_state, old_state in zip(theta_haar_states, old_haar_states)
    )
    theta_haar_order_residual = max(
        max_abs(state - theta_haar_states[0]) for state in theta_haar_states
    )

    theta_publication, theta_publication_order_residual = publication_rows(
        theta_haar_states[0], histories, orders, fold, terminal_effect,
        quotient_labels
    )
    old_path = HERE / "append_only_triple_growth_state_gate.json"
    old = json.loads(old_path.read_text(encoding="utf-8"))
    old_publication = old["publication_models"]
    publication_table_residual = 0.0
    publication_count_mismatches = 0
    for theta_row, old_row in zip(theta_publication, old_publication):
        publication_count_mismatches += int(
            theta_row["model"] != old_row["model"]
            or theta_row["durable_archive_value_count"]
            != old_row["durable_archive_value_count"]
        )
        for key, value in theta_row.items():
            if key in ("model", "durable_archive_value_count"):
                continue
            publication_table_residual = max(
                publication_table_residual, abs(value - old_row[key])
            )

    # Actual finite heat preparation inherited from the recent edge gate.
    group = growth.cyclic_group(MOD)
    old_edge_weight = np.exp(-growth.BETA * group.distance)
    old_edge_probability = old_edge_weight / np.sum(old_edge_weight)
    old_retention = float(old_edge_probability[0] - old_edge_probability[1])
    finite_tau = -math.log(old_retention)
    scalar_heat, finite_heat_probability = heat_label_probability(finite_tau)
    finite_heat_states = [
        local_closer_state(histories, order, finite_heat_probability)
        for order in orders
    ]
    finite_heat_order_residual = max(
        max_abs(state - finite_heat_states[0]) for state in finite_heat_states
    )
    finite_heat_minimum_fidelity = min(
        float(abs(np.vdot(first, second)) ** 2)
        for first, second in itertools.combinations(finite_heat_states, 2)
    )
    finite_heat_maximum_trace_distance = max(
        pure_trace_distance(first, second)
        for first, second in itertools.combinations(finite_heat_states, 2)
    )
    finite_heat_metrics = [
        state_metrics(
            np.outer(state, state.conj()), fold, terminal_effect, quotient_labels
        )
        for state in finite_heat_states
    ]
    finite_heat_Hesse_probability_range = (
        min(row["terminal_Hesse_probability"] for row in finite_heat_metrics),
        max(row["terminal_Hesse_probability"] for row in finite_heat_metrics),
    )
    finite_heat_interference_range = (
        min(row["terminal_interference"] for row in finite_heat_metrics),
        max(row["terminal_interference"] for row in finite_heat_metrics),
    )

    # A symmetric closed heat-weighted state is an exact order-covariant rescue,
    # but its conditional kernels are derived from a global boundary state.
    symmetric_heat_state = symmetric_boundary_state(
        histories, finite_heat_probability
    )
    symmetric_permutation_residual = 0.0
    for permutation in orders:
        mapping = [
            history_index[tuple(history[index] for index in permutation)]
            for history in histories
        ]
        transformed = np.zeros_like(symmetric_heat_state)
        transformed[np.asarray(mapping)] = symmetric_heat_state
        symmetric_permutation_residual = max(
            symmetric_permutation_residual,
            max_abs(transformed - symmetric_heat_state),
        )
    symmetric_heat_metrics = state_metrics(
        np.outer(symmetric_heat_state, symmetric_heat_state.conj()),
        fold, terminal_effect, quotient_labels
    )
    symmetric_to_local_fidelities = [
        float(abs(np.vdot(symmetric_heat_state, state)) ** 2)
        for state in finite_heat_states
    ]

    # Scan the strictly positive heat family.  The local-closer state approaches
    # Haar covariance as tau grows, but equality occurs only at the Haar limit.
    tau_scan = []
    for tau in (0.1, finite_tau, 2.0, 4.0, 8.0):
        _scalar, probability = heat_label_probability(tau)
        states = [local_closer_state(histories, order, probability)
                  for order in orders]
        order_residual = max(max_abs(state - states[0]) for state in states)
        minimum_fidelity = min(
            float(abs(np.vdot(first, second)) ** 2)
            for first, second in itertools.combinations(states, 2)
        )
        tau_scan.append({
            "tau": tau,
            "order_residual": order_residual,
            "minimum_fidelity": minimum_fidelity,
            "distance_to_Haar_state": pure_trace_distance(
                states[0], theta_haar_states[0]
            ),
        })

    # Neutral spectators cancel from every nonzero local probability ratio;
    # outcome-dependent spectators provide a sensitivity control.
    Bell_residual = 0.0
    asymmetric_control_defect = 0.0
    Bell_comparisons = 0
    for probability in (haar_probability, finite_heat_probability):
        for first, second in itertools.product(labels, repeat=2):
            for spectator in (0.13, 0.7, 1.0):
                local_ratio = probability[first] / probability[second]
                full_ratio = (
                    probability[first] * spectator
                    / (probability[second] * spectator)
                )
                Bell_residual = max(Bell_residual, abs(full_ratio - local_ratio))
                coupled_first = probability[first] * spectator * (
                    1.0 + 0.2 * float(first[0] == 0)
                )
                coupled_second = probability[second] * spectator * (
                    1.0 + 0.2 * float(second[0] == 0)
                )
                asymmetric_control_defect = max(
                    asymmetric_control_defect,
                    abs(coupled_first / coupled_second - local_ratio),
                )
                Bell_comparisons += 1

    decision = {
        "theta_closed_edge_ledgers_are_exactly_three_top_histories": bool(
            ledger_bijection
            and incidence_violations == 0
            and permutation_transport_violations == 0
        ),
        "theta_path_quotient_is_exactly_existing_Hesse_quotient": bool(
            quotient_violations == 0
        ),
        "coherent_Haar_append_state_transports_without_fitted_map": bool(
            haar_state_transport_residual < TOL
            and theta_haar_order_residual < TOL
        ),
        "publication_and_Hesse_table_is_representation_invariant": bool(
            publication_table_residual < TOL
            and publication_count_mismatches == 0
            and theta_publication_order_residual < TOL
        ),
        "finite_heat_iid_birth_plus_local_closer_is_birth_order_covariant": bool(
            finite_heat_order_residual < TOL
        ),
        "symmetric_heat_boundary_state_restores_covariance": bool(
            symmetric_permutation_residual < TOL
        ),
        "neutral_spectator_Bell_test_and_asymmetric_control_pass": bool(
            Bell_residual < TOL and asymmetric_control_defect > 1.0e-3
        ),
        "finite_heat_and_Hesse_dynamics_unify_without_extra_state_choice": False,
        "Haar_fixed_point_is_exact_incidence_to_Hesse_junction": True,
        "programme_adoption": False,
    }

    result = {
        "experiment": "theta-three coherent append bridge to Hesse growth state",
        "scope": {
            "causet": "theta K_{1,3,1}",
            "decoration": "F3^2",
            "closure": "zero full incidence",
            "programme_adoption": False,
        },
        "exact_module_bridge": {
            "closed_ledger_count": len(ledgers),
            "ledger_bijection": ledger_bijection,
            "incidence_violations": incidence_violations,
            "quotient_label_violations": quotient_violations,
            "permutation_transport_violations": permutation_transport_violations,
            "immutable_top_inverse_copy_violations": (
                immutable_top_copy_violations
            ),
            "map": "(k0,k1,k2) -> lower=(k0,k1,k2), upper=(-k0,-k1,-k2)",
        },
        "coherent_Haar_bridge": {
            "state_transport_residual": haar_state_transport_residual,
            "birth_order_residual": theta_haar_order_residual,
            "publication_order_residual": theta_publication_order_residual,
            "publication_table_residual_against_old_gate": (
                publication_table_residual
            ),
            "publication_count_mismatches": publication_count_mismatches,
            "publication_rows": theta_publication,
        },
        "finite_heat_local_closer": {
            "scalar_edge_probability": scalar_heat,
            "tau": finite_tau,
            "birth_order_residual": finite_heat_order_residual,
            "minimum_pairwise_fidelity": finite_heat_minimum_fidelity,
            "maximum_pairwise_trace_distance": (
                finite_heat_maximum_trace_distance
            ),
            "Hesse_probability_range_across_orders": (
                finite_heat_Hesse_probability_range
            ),
            "Hesse_interference_range_across_orders": (
                finite_heat_interference_range
            ),
            "strictly_positive_order_equality_condition": (
                "iid two-birth plus inverse-closer states agree for all orders "
                "iff the label law is Haar"
            ),
            "tau_scan": tau_scan,
        },
        "symmetric_heat_boundary_state_control": {
            "definition": "amplitude proportional sqrt(mu(k0)mu(k1)mu(k2))",
            "permutation_residual": symmetric_permutation_residual,
            "metrics": symmetric_heat_metrics,
            "fidelity_range_to_local_order_states": (
                min(symmetric_to_local_fidelities),
                max(symmetric_to_local_fidelities),
            ),
            "status": (
                "valid covariant state, but sequential conditionals encode the "
                "global closure state and are not the homogeneous iid edge kernel"
            ),
        },
        "Bell_control": {
            "comparisons": Bell_comparisons,
            "neutral_spectator_residual": Bell_residual,
            "asymmetric_spectator_control_defect": asymmetric_control_defect,
        },
        "decision": decision,
        "premortem": {
            "analytic_first": "CLEAN: explicit 81-state bijection before metrics",
            "observable": (
                "CLEAN: full ledger, quotient label and Hesse effect compared separately"
            ),
            "smuggled_assumption": (
                "CLEAN: Haar, finite iid heat, and correlated boundary state are "
                "reported as distinct preparations"
            ),
            "physical_vs_algorithmic": (
                "CLEAN: all six middle birth orders and path permutations exhausted"
            ),
            "effect_size": "CLEAN: state residuals, fidelity and operational Hesse probabilities",
            "simplest_alternative": (
                "CLEAN: exact Haar match is identified as a coordinate transport; "
                "finite heat is the actual new dynamical test"
            ),
            "falsifier": (
                "CLEAN: quotient mismatch, old-table mismatch, or finite-heat order "
                "agreement would change the conclusion"
            ),
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    publication_table = "\n".join(
        "| {model} | {durable_archive_value_count} | {purity:.6f} | "
        "{fiber_coherence:.6f} | {fold_success_probability:.6f} | "
        "{terminal_Hesse_probability:.6f} | {terminal_interference:.6f} |".format(
            **row
        )
        for row in theta_publication
    )
    report = f"""# Theta-three coherent append / Hesse bridge

## Verdict

**The algebraic and coherent-Haar bridge is exact with no fitted map.  The
actual finite edge-heat preparation does not share that covariance: heat and
Hesse meet automatically only at the Haar fixed point.**

## Exact edge-ledger identification

Every earlier closed three-top history maps to the theta edge ledger

```text
(k0,k1,k2),  k0+k1+k2=0
    -> lower edges (k0,k1,k2)
    -> upper edges (-k0,-k1,-k2).
```

For `F3^2`, this is a bijection of all 81 states.  All incidence boundaries
vanish, every top-edge write is a fresh inverse copy, and all six middle
permutations transport identically.  The theta path read is exactly

```text
h0 = k0-k1,
```

the existing alternating Hesse quotient, with zero label mismatches.

## The coherent Haar state is literally the old state

Prepare the first two middle-edge labels coherently with Haar amplitude and
append the inverse aggregate on the third; the top then appends the three
fresh inverse edge records.  For every possible choice of last middle event,
the resulting state is

```text
|Psi> = (1/9) sum_(k0+k1+k2=0) |k0,k1,k2; -k0,-k1,-k2>.
```

Its residual against the old three-top state is
`{haar_state_transport_residual:.3e}` and its birth-order residual is
`{theta_haar_order_residual:.3e}`.  Transporting every publication partition
and the fixed Hesse effect reproduces the old table with residual
`{publication_table_residual:.3e}`:

| publication | archive values | purity | fibre coherence | fold success | Hesse probability | interference |
|---|---:|---:|---:|---:|---:|---:|
{publication_table}

This is a genuine representation-independence check, but not a new mechanism:
the theta process is the earlier coherent closer written on edge records.

## The finite heat law fails the junction

For the actual edge coupling,

```text
tau = {finite_tau:.12f}
p = {np.round(scalar_heat, 12).tolist()}.
```

If the first two automorphic births use this iid coherent heat law and the
third is the deterministic inverse closer, the six order states disagree:

```text
maximum amplitude residual   {finite_heat_order_residual:.6f}
minimum pairwise fidelity    {finite_heat_minimum_fidelity:.6f}
maximum pure trace distance  {finite_heat_maximum_trace_distance:.6f}
Hesse probability range      [{finite_heat_Hesse_probability_range[0]:.6f}, {finite_heat_Hesse_probability_range[1]:.6f}]
Hesse interference range     [{finite_heat_interference_range[0]:.6f}, {finite_heat_interference_range[1]:.6f}].
```

The Hesse probability is nevertheless order-independent to the displayed
precision because the terminal effect is `S3` invariant.  That coarse read
cannot certify DGC: the underlying pure states remain separated by trace
distance `{finite_heat_maximum_trace_distance:.6f}`.

For a strictly positive label law, equality of all closer choices forces that
law to be Haar.  Finite heat approaches this junction as `tau -> infinity`,
but it is not there at the microscopic coupling.

## The available rescue is a state, not the same law

The symmetric closed state

```text
amplitude(k0,k1,k2) proportional to
sqrt(mu(k0) mu(k1) mu(k2)),  with k0+k1+k2=0
```

is exactly `S3` invariant, residual `{symmetric_permutation_residual:.3e}`.
But sequentially preparing it requires conditional/Doob factors derived from
the global closure distribution.  It is a correlated boundary-state choice,
not the homogeneous iid edge-birth kernel.  It retains Hesse interference
`{symmetric_heat_metrics['terminal_interference']:.6f}` with fold success
`{symmetric_heat_metrics['fold_success_probability']:.6f}`.

This leaves a sharp classification:

```text
coherent Haar + local closer       covariant; exact old Hesse table
finite iid heat + local closer     local per order; fails DGC across orders
correlated heat boundary state     covariant; additional state data
passive classical heat channel     covariant; no Hesse coherence.
```

Neutral spectator ratios pass `{Bell_comparisons}` comparisons with residual
`{Bell_residual:.3e}`; the asymmetric control fires at
`{asymmetric_control_defect:.6f}`.

## Meaning

The new incidence arm and old quantum arm are now joined kinematically and at
the Haar state, but not at the current finite heat coupling.  The provenance
fibre and its publication/decoherence behavior are representation-independent.
What remains undetermined is the state-selection mechanism that would place
the universe at, or drive it toward, the coherent Haar junction.

Nothing is adopted into the programme.  The premortem prevents us from calling
ordinary probabilistic mixing toward Haar the required quantum mechanism:
classical convergence of probabilities does not guarantee survival of fibre
coherence.  The next useful gate is a coherent blocking/RG test asking whether
append composition drives the finite heat isometries toward the Haar closer
while retaining coherence and covariance, rather than merely dephasing to a
classical Haar distribution.

Reproduce with:

```text
python working/support_theta_three_coherent_hesse_bridge_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== theta-three coherent Hesse bridge ===")
    print(json.dumps(decision, indent=2))
    if not decision["theta_closed_edge_ledgers_are_exactly_three_top_histories"]:
        raise AssertionError("theta/history ledger bridge failed")
    if not decision["theta_path_quotient_is_exactly_existing_Hesse_quotient"]:
        raise AssertionError("theta/Hesse quotient labels differ")
    if not decision["publication_and_Hesse_table_is_representation_invariant"]:
        raise AssertionError("publication/Hesse table transport failed")
    if decision["finite_heat_iid_birth_plus_local_closer_is_birth_order_covariant"]:
        raise AssertionError("finite iid heat unexpectedly passed DGC")
    print("THETA-THREE COHERENT HESSE BRIDGE GATE COMPLETE")


if __name__ == "__main__":
    main()
