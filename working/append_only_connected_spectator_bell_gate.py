"""Connected-spectator Bell gate for the delayed-publication append process.

The three-top core is the K_(3,3) Hasse graph underlying the 81 closed cut
histories.  The smallest nontrivial connected but boundary-neutral spectator
is a causal diamond attached to one core minimum.  Their intersection is one
vertex, so the final cycle space should be the direct sum H1(core) + H1(diamond).

For every publication choice from the delayed-publication gate, the selected
Hesse branch and its complement are treated as two competing decorated
continuations with an appended orthogonal outcome record.  The script proves
their effects extend as E tensor I on the connected spectator factor, checks
the cross-multiplied Bell ratios for arbitrary-ledger operator identities and
state controls, and verifies CP normalization and append-order sewing.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_delayed_publication_instrument as delayed  # noqa: E402
from append_only_homology_pushforward_gate import (  # noqa: E402
    mod_rank,
    nullspace_mod,
    span_set,
)


MOD = 3
TOL = 1.0e-10
PUBLICATIONS = (
    "none",
    "final_aggregate",
    "event_0",
    "event_1",
    "event_2",
    "event_pair_01",
    "event_pair_12",
    "event_pair_20",
    "quotient_d",
    "full_log",
)


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def oriented_incidence(vertex_count, edges):
    incidence = np.zeros((vertex_count, len(edges)), dtype=int)
    for column, (source, target) in enumerate(edges):
        incidence[source, column] = -1
        incidence[target, column] = 1
    return incidence % MOD


def geometry():
    # Core vertices: minima a0,a1,a2 and maxima t0,t1,t2.
    # Spectator vertices: x,y,s.  The spectator diamond
    # a0 -> {x,y} -> s shares only a0 with the core.
    core_edges = tuple(
        (minimum, top)
        for top in (3, 4, 5)
        for minimum in (0, 1, 2)
    )
    spectator_edges = ((0, 6), (0, 7), (6, 8), (7, 8))
    final_edges = core_edges + spectator_edges
    final_incidence = oriented_incidence(9, final_edges)
    core_incidence = final_incidence[np.ix_(range(6), range(9))]
    spectator_incidence = final_incidence[np.ix_((0, 6, 7, 8), range(9, 13))]

    core_basis = nullspace_mod(core_incidence)
    spectator_basis = nullspace_mod(spectator_incidence)
    final_basis = nullspace_mod(final_incidence)

    core_push = np.zeros((13, core_basis.shape[0]), dtype=int)
    core_push[:9, :] = np.eye(9, dtype=int)
    core_push = core_push @ core_basis % MOD
    spectator_push = np.zeros((13, spectator_basis.shape[0]), dtype=int)
    spectator_push[9:, :] = np.eye(4, dtype=int)
    spectator_push = spectator_push @ spectator_basis % MOD
    combined = np.column_stack((core_push, spectator_push)) % MOD

    return {
        "core_edges": core_edges,
        "spectator_edges": spectator_edges,
        "final_edges": final_edges,
        "final_incidence": final_incidence,
        "core_incidence": core_incidence,
        "spectator_incidence": spectator_incidence,
        "core_basis": core_basis,
        "spectator_basis": spectator_basis,
        "final_basis": final_basis,
        "core_push": core_push,
        "spectator_push": spectator_push,
        "combined": combined,
    }


def core_edge_chain(history):
    # For k=(a,b), the three star-edge coefficients are (a,b,-a-b).
    result = []
    for first, second in history:
        result.extend((first, second, (-first - second) % MOD))
    return np.asarray(result, dtype=int) % MOD


def spectator_edge_chain(value):
    # The oriented diamond cycle on (a0x,a0y,xs,ys).
    return np.asarray((value, -value, value, -value), dtype=int) % MOD


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def partial_trace_spectator_pure(state, core_dimension=81, spectator_dimension=3):
    matrix = np.asarray(state).reshape(core_dimension, spectator_dimension)
    return matrix @ matrix.conj().T


def tensor_swap_mapping(first_dimension, second_dimension):
    # Maps first x second ordering to second x first ordering.
    return np.asarray([
        second * first_dimension + first
        for first in range(first_dimension)
        for second in range(second_dimension)
    ], dtype=int)


def main():
    geo = geometry()
    labels, _states, comparison, _parity = delayed.hesse_frame()
    histories = delayed.closed_histories(labels)
    history_count = len(histories)
    identity_core = np.eye(history_count, dtype=complex)
    identity_spectator = np.eye(3, dtype=complex)
    identity_final = np.eye(3 * history_count, dtype=complex)

    # Exact geometry: K3,3 contributes rank four, the attached diamond rank
    # one, and their one-vertex wedge contributes no connecting correction.
    core_rank = geo["core_basis"].shape[1]
    spectator_rank = geo["spectator_basis"].shape[1]
    final_rank = geo["final_basis"].shape[1]
    combined_rank = mod_rank(geo["combined"])
    intersection_dimension = core_rank + spectator_rank - combined_rank
    direct_sum_span_residual = int(
        span_set(geo["combined"]) != span_set(geo["final_basis"])
    )

    core_records = {tuple(core_edge_chain(history)) for history in histories}
    core_boundary_residual = max(
        int(np.max((geo["core_incidence"] @ core_edge_chain(history)) % MOD))
        for history in histories
    )
    final_records = set()
    final_boundary_residual = 0
    canonical_edge_records = []
    for history in histories:
        for spectator_value in range(MOD):
            record = np.concatenate((
                core_edge_chain(history),
                spectator_edge_chain(spectator_value),
            )) % MOD
            final_records.add(tuple(record.tolist()))
            canonical_edge_records.append(tuple(record.tolist()))
            final_boundary_residual = max(
                final_boundary_residual,
                int(np.max((geo["final_incidence"] @ record) % MOD)),
            )

    reverse_edge_records = []
    for spectator_value in range(MOD):
        for history in histories:
            record = np.concatenate((
                core_edge_chain(history),
                spectator_edge_chain(spectator_value),
            )) % MOD
            reverse_edge_records.append(tuple(record.tolist()))
    physical_order = {record: index for index, record in enumerate(sorted(final_records))}
    canonical_to_physical = np.asarray(
        [physical_order[record] for record in canonical_edge_records], dtype=int
    )
    reverse_to_physical = np.asarray(
        [physical_order[record] for record in reverse_edge_records], dtype=int
    )
    swap_mapping = tensor_swap_mapping(history_count, 3)
    record_order_residual = int(not np.array_equal(
        canonical_to_physical,
        reverse_to_physical[swap_mapping],
    ))

    fold, _quotient_labels = delayed.quotient_fold(histories, labels)
    hesse_map = comparison @ fold
    hesse_effect = hesse_map.conj().T @ hesse_map
    complement_effect = identity_core - hesse_effect

    rows = []
    worst_cp = 0.0
    worst_positive = 0.0
    worst_local_effect = 0.0
    worst_spectator_publication = 0.0
    worst_order_sewing = 0.0
    worst_bell_cross = 0.0
    worst_bell_ratio = 0.0

    rng = np.random.default_rng(8252026)
    state_controls = []
    for core_index in (0, 1, 8, 9, 40, 80):
        for spectator_index in range(3):
            state = np.zeros(3 * history_count, dtype=complex)
            state[3 * core_index + spectator_index] = 1.0
            state_controls.append(state)
    for _ in range(36):
        state = (
            rng.normal(size=3 * history_count)
            + 1j * rng.normal(size=3 * history_count)
        )
        state /= np.linalg.norm(state)
        state_controls.append(state)

    spectator_full_mask = np.kron(
        np.ones((history_count, history_count), dtype=bool),
        np.eye(3, dtype=bool),
    )

    for publication_name in PUBLICATIONS:
        partition = delayed.partition_data(histories, publication_name)
        # Pinching is self-adjoint, so these are the Heisenberg effects for a
        # publication followed by the terminal binary Hesse instrument.
        selected = hesse_effect * partition["mask"]
        rejected = complement_effect * partition["mask"]
        normalization_residual = max_abs(selected + rejected - identity_core)
        eigen_selected = np.linalg.eigvalsh(selected)
        eigen_rejected = np.linalg.eigvalsh(rejected)
        positivity_residual = max(
            0.0,
            float(-np.min(eigen_selected)),
            float(-np.min(eigen_rejected)),
        )

        selected_kraus = positive_sqrt(selected)
        rejected_kraus = positive_sqrt(rejected)
        cp_residual = max_abs(
            selected_kraus.conj().T @ selected_kraus
            + rejected_kraus.conj().T @ rejected_kraus
            - identity_core
        )

        joint_selected = np.kron(selected, identity_spectator)
        joint_rejected = np.kron(rejected, identity_spectator)
        joint_selected_kraus = np.kron(selected_kraus, identity_spectator)
        joint_rejected_kraus = np.kron(rejected_kraus, identity_spectator)
        joint_cp_residual = max_abs(
            joint_selected_kraus.conj().T @ joint_selected_kraus
            + joint_rejected_kraus.conj().T @ joint_rejected_kraus
            - identity_final
        )

        # Exact register-aware locality: each joint effect has only diagonal
        # spectator blocks, and every such block is the same core effect.
        selected_blocks = joint_selected.reshape(history_count, 3, history_count, 3)
        rejected_blocks = joint_rejected.reshape(history_count, 3, history_count, 3)
        local_effect_residual = 0.0
        for first in range(3):
            for second in range(3):
                selected_target = selected if first == second else 0.0 * selected
                rejected_target = rejected if first == second else 0.0 * rejected
                local_effect_residual = max(
                    local_effect_residual,
                    max_abs(selected_blocks[:, first, :, second] - selected_target),
                    max_abs(rejected_blocks[:, first, :, second] - rejected_target),
                )

        # Publishing the spectator cycle, even completely, cannot alter a
        # local effect.  This is the Heisenberg no-signalling identity.
        spectator_publication_residual = max(
            max_abs(joint_selected * spectator_full_mask - joint_selected),
            max_abs(joint_rejected * spectator_full_mask - joint_rejected),
        )

        # The reverse append order uses spectator x core coordinates.  The
        # edge-chain census above supplies the canonical factor swap.
        reverse_selected = np.kron(identity_spectator, selected)
        reverse_rejected = np.kron(identity_spectator, rejected)
        reordered_selected = reverse_selected[np.ix_(
            swap_mapping, swap_mapping
        )]
        reordered_rejected = reverse_rejected[np.ix_(
            swap_mapping, swap_mapping
        )]
        order_sewing_residual = max(
            max_abs(reordered_selected - joint_selected),
            max_abs(reordered_rejected - joint_rejected),
        )

        bell_cross_residual = 0.0
        bell_ratio_residual = 0.0
        for state in state_controls:
            core_density = partial_trace_spectator_pure(state)
            selected_base = delayed.trace_real(selected @ core_density)
            rejected_base = delayed.trace_real(rejected @ core_density)
            selected_joint = float(np.real_if_close(
                np.vdot(state, joint_selected @ state)
            ))
            rejected_joint = float(np.real_if_close(
                np.vdot(state, joint_rejected @ state)
            ))
            bell_cross_residual = max(
                bell_cross_residual,
                abs(selected_joint * rejected_base
                    - rejected_joint * selected_base),
            )
            if rejected_base > 1.0e-9 and rejected_joint > 1.0e-9:
                bell_ratio_residual = max(
                    bell_ratio_residual,
                    abs(selected_joint / rejected_joint
                        - selected_base / rejected_base),
                )

        response = float(np.max(eigen_selected) - np.min(eigen_selected))
        rows.append({
            "publication": publication_name,
            "selected_effect_minimum_eigenvalue": float(np.min(eigen_selected)),
            "selected_effect_maximum_eigenvalue": float(np.max(eigen_selected)),
            "local_probability_response": response,
            "core_CP_normalization_residual": max(cp_residual, normalization_residual),
            "joint_CP_normalization_residual": joint_cp_residual,
            "positivity_residual": positivity_residual,
            "connected_spectator_effect_factorization_residual": local_effect_residual,
            "spectator_full_publication_residual": spectator_publication_residual,
            "append_order_sewing_residual": order_sewing_residual,
            "Bell_cross_ratio_residual": bell_cross_residual,
            "Bell_direct_ratio_residual": bell_ratio_residual,
        })
        worst_cp = max(worst_cp, cp_residual, joint_cp_residual,
                       normalization_residual)
        worst_positive = max(worst_positive, positivity_residual)
        worst_local_effect = max(worst_local_effect, local_effect_residual)
        worst_spectator_publication = max(
            worst_spectator_publication, spectator_publication_residual
        )
        worst_order_sewing = max(worst_order_sewing, order_sewing_residual)
        worst_bell_cross = max(worst_bell_cross, bell_cross_residual)
        worst_bell_ratio = max(worst_bell_ratio, bell_ratio_residual)

    # Sensitivity control: a small, still-positive dependence on the unread
    # diamond cycle violates the Bell ratio even though normalization survives.
    full_partition = delayed.partition_data(histories, "full_log")
    full_selected = hesse_effect * full_partition["mask"]
    spectator_observable = np.diag((-1.0, 0.0, 1.0))
    epsilon = 1.0 / 54.0
    bad_selected = (
        np.kron(full_selected, identity_spectator)
        + epsilon * np.kron(identity_core, spectator_observable)
    )
    bad_rejected = identity_final - bad_selected
    bad_minimum_eigenvalue = min(
        float(np.min(np.linalg.eigvalsh(bad_selected))),
        float(np.min(np.linalg.eigvalsh(bad_rejected))),
    )
    core_probe = np.zeros(history_count, dtype=complex)
    core_probe[0] = 1.0
    bad_ratios = []
    for spectator_index in (0, 2):
        spectator_probe = np.zeros(3, dtype=complex)
        spectator_probe[spectator_index] = 1.0
        state = np.kron(core_probe, spectator_probe)
        p_selected = float(np.real_if_close(np.vdot(state, bad_selected @ state)))
        p_rejected = float(np.real_if_close(np.vdot(state, bad_rejected @ state)))
        bad_ratios.append(p_selected / p_rejected)
    bad_ratio_shift = abs(bad_ratios[1] - bad_ratios[0])
    bad_local_average = np.trace(
        bad_selected.reshape(history_count, 3, history_count, 3),
        axis1=1,
        axis2=3,
    ) / 3.0
    bad_factorization_residual = max_abs(
        bad_selected - np.kron(bad_local_average, identity_spectator)
    )

    checks = {
        "core_spectator_final_cycle_ranks_are_4_1_5": (
            core_rank, spectator_rank, final_rank
        ) == (4, 1, 5),
        "one_vertex_overlap_gives_intrinsic_direct_sum": (
            combined_rank == 5
            and intersection_dimension == 0
            and direct_sum_span_residual == 0
        ),
        "all_81_core_histories_are_exactly_core_H1": (
            len(core_records) == 81 and core_boundary_residual == 0
        ),
        "all_243_joint_records_are_exactly_final_H1": (
            len(final_records) == 243 and final_boundary_residual == 0
        ),
        "core_and_spectator_append_orders_have_same_edge_records": (
            record_order_residual == 0
        ),
        "all_publication_conditioned_branch_instruments_are_CP": (
            worst_cp < TOL and worst_positive < TOL
        ),
        "all_connected_spectator_effects_are_register_local": (
            worst_local_effect < TOL
        ),
        "publishing_only_the_spectator_cannot_change_local_weights": (
            worst_spectator_publication < TOL
        ),
        "both_append_orders_sew_for_every_publication": worst_order_sewing < TOL,
        "register_aware_Bell_ratios_hold_for_every_publication": (
            worst_bell_cross < TOL and worst_bell_ratio < TOL
        ),
        "negative_control_is_positive_but_Bell_nonlocal": (
            bad_minimum_eigenvalue > -TOL
            and bad_factorization_residual > 1.0e-3
            and bad_ratio_shift > 1.0e-3
        ),
    }

    result = {
        "experiment": (
            "connected causal-diamond spectator Bell gate for delayed publication"
        ),
        "geometry": {
            "core": "K3,3 triple-cover Hasse graph",
            "spectator": "causal diamond a0 -> {x,y} -> s",
            "intersection": "single core minimum a0",
            "spectator_is_order_connected": True,
            "spectator_cycle_has_zero_public_boundary": True,
            "cycle_ranks": {
                "core": core_rank,
                "spectator": spectator_rank,
                "final": final_rank,
            },
            "combined_pushforward_rank": combined_rank,
            "summand_intersection_dimension": intersection_dimension,
            "core_history_count": len(core_records),
            "joint_history_count": len(final_records),
            "core_boundary_residual": core_boundary_residual,
            "final_boundary_residual": final_boundary_residual,
            "append_order_edge_record_residual": record_order_residual,
        },
        "publication_rows": rows,
        "worst_residuals": {
            "CP_normalization": worst_cp,
            "positivity": worst_positive,
            "connected_spectator_effect_factorization": worst_local_effect,
            "spectator_publication": worst_spectator_publication,
            "append_order_sewing": worst_order_sewing,
            "Bell_cross_ratio": worst_bell_cross,
            "Bell_direct_ratio": worst_bell_ratio,
        },
        "negative_control": {
            "coupling_epsilon": epsilon,
            "minimum_effect_or_complement_eigenvalue": bad_minimum_eigenvalue,
            "best_local_factorization_residual": bad_factorization_residual,
            "same_core_two_spectator_ratios": bad_ratios,
            "Bell_ratio_shift": bad_ratio_shift,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": (
                "exact F3 incidence kernels and Heisenberg effect identities"
            ),
            "observable": (
                "normalized binary continuation probabilities and their "
                "cross-multiplied register-matched Bell ratios"
            ),
            "smuggled_assumption": (
                "the Hesse selected/complement outcome is explicitly a candidate "
                "decorated continuation tag, not a scalar law derived from bare CST"
            ),
            "algorithm_artifact": (
                "all 81 core cycles, all 243 final cycles, and all ten publication "
                "choices are exhausted; random states only supplement operator identities"
            ),
            "effect_size": (
                "exact locality in the model; the forbidden epsilon=1/54 control "
                "produces an order-one relative change between matched ratios"
            ),
            "simplest_alternative": (
                "the pass follows from the one-vertex wedge direct sum and a local "
                "effect tensor identity"
            ),
            "falsifier": (
                "a nonzero cycle-space intersection, nonfactorizing pulled effect, "
                "or nonzero cross-ratio residual"
            ),
        },
        "decision": {
            "connected_unread_spectator_Bell_gate_passes": all(checks.values()),
            "delayed_publication_architecture_survives_this_connected_embedding": all(
                checks.values()
            ),
            "binary_Hesse_continuation_selected_by_CST": False,
            "arbitrary_causet_Bell_theorem_proved": False,
            "scope": (
                "exact for the K3,3 closed ledger wedged to the minimal connected "
                "boundary-neutral causal-diamond spectator"
            ),
            "next_gate": (
                "replace the one-vertex wedge by a two-vertex overlap carrying "
                "nonzero cut flux; test whether the reduced-H0 public boundary is "
                "exactly the additional read needed to restore register-aware Bell locality"
            ),
        },
    }

    def default(value):
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    output = HERE / "append_only_connected_spectator_bell_gate.json"
    output.write_text(
        json.dumps(result, indent=2, default=default) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=default))
    if not all(checks.values()):
        raise AssertionError("connected-spectator Bell gate failed")


if __name__ == "__main__":
    main()
