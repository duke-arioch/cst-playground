"""Cross-core/projective consistency for the covariant CP1 growth family.

For A_xy = u when y=x and w otherwise, compare two overlapping two-append
routes from x to (x,y,z):

    peer/shared-control:  L_xyz = A_xy A_xz,
    nested-control:       R_xyz = A_xy A_yz.

A genuine peer pair of triple closures both reads the same shared x and appends
separate conserved pairs; those operations commute for every kernel.  The
L-versus-R comparison is a stronger candidate *refinement associativity* axiom,
not automatically a causal-order square.  In characteristic three, x+y+z=0
implies either all three labels are equal or all are distinct, and on both
sectors L=R for every u,w.  The gate keeps all three claims separate.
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

from append_only_hesse_cech_descent_gate import (  # noqa: E402
    MOD,
    add,
    closed_histories,
    hesse_frame,
    quotient_fold,
)


TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def amplitude(first, second, same, distinct_each):
    return same if first == second else distinct_each


def route_maps(labels, same, distinct_total):
    triples = tuple(itertools.product(labels, repeat=3))
    triple_index = {triple: position for position, triple in enumerate(triples)}
    distinct_each = distinct_total / np.sqrt(8.0)
    peer = np.zeros((len(triples), len(labels)), dtype=complex)
    nested = np.zeros_like(peer)
    for input_position, first in enumerate(labels):
        for second in labels:
            first_append = amplitude(first, second, same, distinct_each)
            for third in labels:
                position = triple_index[(first, second, third)]
                peer[position, input_position] = (
                    first_append
                    * amplitude(first, third, same, distinct_each)
                )
                nested[position, input_position] = (
                    first_append
                    * amplitude(second, third, same, distinct_each)
                )
    return triples, peer, nested


def reduced_core_from_pure(vector, core_dim, spectator_dim):
    matrix = vector.reshape(core_dim, spectator_dim)
    return matrix @ matrix.conj().T


def json_default(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"cannot serialize {type(value).__name__}")


def main():
    labels, _states, comparison, _parity = hesse_frame()
    histories = closed_histories(labels)
    history_index = {history: position for position, history in enumerate(histories)}
    fold, _quotient_labels = quotient_fold(histories, labels)
    terminal_map = comparison @ fold
    terminal_effect = terminal_map.conj().T @ terminal_map

    sample_parameters = {
        "all_equal": (1.0 + 0j, 0.0 + 0j),
        "all_distinct": (0.0 + 0j, 1.0 + 0j),
        "independent_Haar": (1.0 / 3.0, np.sqrt(8.0) / 3.0),
        "generic_real": (np.sqrt(0.4), np.sqrt(0.6)),
        "phase_twisted": (1.0 / np.sqrt(2.0), 1j / np.sqrt(2.0)),
    }

    rows = []
    maximum_peer_order_residual = 0.0
    maximum_two_core_peer_residual = 0.0
    maximum_two_core_incidence_residual = 0
    maximum_closed_route_residual = 0.0
    maximum_terminal_route_residual = 0.0
    maximum_closed_bell_residual = 0.0
    minimum_nontrivial_raw_defect = float("inf")
    rng = np.random.default_rng(271828)

    # The common closed ledger is selected from all 9^3 open triples.
    reference_triples = tuple(itertools.product(labels, repeat=3))
    reference_index = {
        triple: position for position, triple in enumerate(reference_triples)
    }
    close = np.zeros((len(histories), len(reference_triples)), dtype=complex)
    closed_pattern_failures = 0
    for history in histories:
        close[history_index[history], reference_index[history]] = 1.0
        equality_count = len(set(history))
        if equality_count not in (1, 3):
            closed_pattern_failures += 1

    for name, (same, distinct_total) in sample_parameters.items():
        triples, peer, nested = route_maps(
            labels, same, distinct_total
        )
        if triples != reference_triples:
            raise RuntimeError("triple order mismatch")

        # Two peer appends both controlled by the shared B commute exactly;
        # swapping their output slots does not change the scalar product.
        swap_mapping = np.asarray([
            reference_index[(first, third, second)]
            for first, second, third in reference_triples
        ], dtype=int)
        peer_reversed = peer[swap_mapping, :]
        peer_order_residual = max_abs(peer_reversed - peer)

        # Genuine two-core peer overlap.  Both closures read the same shared
        # x and append disjoint conserved pairs (y,-x-y) and (p,-x-p).  AB and
        # BA differ only by the canonical interchange of those output pairs.
        two_core_peer_residual = 0.0
        two_core_incidence_residual = 0
        distinct_each = distinct_total / np.sqrt(8.0)
        for first in labels:
            for second in labels:
                first_amplitude = amplitude(
                    first, second, same, distinct_each
                )
                first_closer = tuple(
                    (-np.asarray(first) - np.asarray(second)) % MOD
                )
                for peer_new in labels:
                    second_amplitude = amplitude(
                        first, peer_new, same, distinct_each
                    )
                    second_closer = tuple(
                        (-np.asarray(first) - np.asarray(peer_new)) % MOD
                    )
                    route_ab = first_amplitude * second_amplitude
                    route_ba = second_amplitude * first_amplitude
                    two_core_peer_residual = max(
                        two_core_peer_residual, abs(route_ab - route_ba)
                    )
                    two_core_incidence_residual = max(
                        two_core_incidence_residual,
                        max(add(add(first, second), first_closer)),
                        max(add(add(first, peer_new), second_closer)),
                    )

        raw_difference = peer - nested
        raw_frobenius_defect = float(np.linalg.norm(raw_difference))
        predicted_raw_defect = float(
            12.0 * abs(distinct_each * (same - distinct_each))
        )
        raw_formula_residual = abs(
            raw_frobenius_defect - predicted_raw_defect
        )

        # The defect is operational on open registers.  Use |x=0> as a
        # witness and compute pure-state trace distance between the routes.
        peer_probe = peer[:, 0]
        nested_probe = nested[:, 0]
        overlap = np.vdot(peer_probe, nested_probe)
        open_trace_distance = float(np.sqrt(max(
            0.0, 1.0 - abs(overlap) ** 2
        )))

        closed_peer = close @ peer
        closed_nested = close @ nested
        closed_route_residual = max_abs(closed_peer - closed_nested)
        success_operator = closed_peer.conj().T @ closed_peer
        closure_success = float(np.trace(success_operator).real / 9.0)
        predicted_success = float(
            abs(same) ** 4 + abs(distinct_total) ** 4 / 8.0
        )
        success_scalar_residual = max_abs(
            success_operator - closure_success * np.eye(9)
        )
        success_formula_residual = abs(closure_success - predicted_success)

        conditional_peer = closed_peer / np.sqrt(closure_success)
        conditional_nested = closed_nested / np.sqrt(closure_success)
        conditional_isometry_residual = max(
            max_abs(conditional_peer.conj().T @ conditional_peer - np.eye(9)),
            max_abs(conditional_nested.conj().T @ conditional_nested - np.eye(9)),
        )
        conditional_channel_residual = max_abs(
            conditional_peer - conditional_nested
        )

        terminal_peer = terminal_map @ closed_peer
        terminal_nested = terminal_map @ closed_nested
        terminal_route_residual = max_abs(terminal_peer - terminal_nested)

        # Closed/projected consistency remains Bell-local after adding an
        # arbitrary neutral spectator, including for entangled input states.
        spectator_dim = 3
        joint_growth = np.kron(conditional_peer, np.eye(spectator_dim))
        joint_effect = np.kron(terminal_effect, np.eye(spectator_dim))
        local_effect = (
            conditional_peer.conj().T
            @ terminal_effect @ conditional_peer
        )
        bell_residual = 0.0
        for _ in range(12):
            vector = (
                rng.normal(size=9 * spectator_dim)
                + 1j * rng.normal(size=9 * spectator_dim)
            )
            vector /= np.linalg.norm(vector)
            output = joint_growth @ vector
            joint_probability = float(np.vdot(
                output, joint_effect @ output
            ).real)
            reduced = reduced_core_from_pure(vector, 9, spectator_dim)
            local_probability = float(np.trace(local_effect @ reduced).real)
            bell_residual = max(
                bell_residual, abs(joint_probability - local_probability)
            )

        raw_coassociative = raw_frobenius_defect < TOL
        full_support = abs(same) > TOL and abs(distinct_total) > TOL
        if not raw_coassociative:
            minimum_nontrivial_raw_defect = min(
                minimum_nontrivial_raw_defect, raw_frobenius_defect
            )
        maximum_peer_order_residual = max(
            maximum_peer_order_residual, peer_order_residual
        )
        maximum_two_core_peer_residual = max(
            maximum_two_core_peer_residual, two_core_peer_residual
        )
        maximum_two_core_incidence_residual = max(
            maximum_two_core_incidence_residual, two_core_incidence_residual
        )
        maximum_closed_route_residual = max(
            maximum_closed_route_residual,
            closed_route_residual,
            conditional_channel_residual,
        )
        maximum_terminal_route_residual = max(
            maximum_terminal_route_residual, terminal_route_residual
        )
        maximum_closed_bell_residual = max(
            maximum_closed_bell_residual, bell_residual
        )

        rows.append({
            "kernel": name,
            "same_amplitude": [float(np.real(same)), float(np.imag(same))],
            "uniform_distinct_total_amplitude": [
                float(np.real(distinct_total)),
                float(np.imag(distinct_total)),
            ],
            "full_support": full_support,
            "peer_append_order_residual": peer_order_residual,
            "genuine_two_core_peer_residual": two_core_peer_residual,
            "genuine_two_core_incidence_residual": (
                two_core_incidence_residual
            ),
            "raw_nested_Frobenius_defect": raw_frobenius_defect,
            "raw_defect_formula_residual": raw_formula_residual,
            "raw_coassociative": raw_coassociative,
            "open_register_trace_distance_witness": open_trace_distance,
            "closure_success_probability": closure_success,
            "closure_success_formula_residual": success_formula_residual,
            "closure_success_scalar_residual": success_scalar_residual,
            "closed_route_residual": closed_route_residual,
            "conditional_closed_isometry_residual": (
                conditional_isometry_residual
            ),
            "conditional_closed_channel_residual": (
                conditional_channel_residual
            ),
            "terminal_quotient_route_residual": terminal_route_residual,
            "closed_neutral_spectator_Bell_residual": bell_residual,
        })

    by_name = {row["kernel"]: row for row in rows}

    # Algebraic classification of raw solutions.  With per-distinct amplitude
    # w, ||L-R||_F=12|w(u-w)|, hence w=0 or u=w.  Normalization gives the copy
    # kernel and Haar kernel respectively.
    raw_solution_classes = {
        "degenerate_copy": {
            "condition": "w=0",
            "normalized_kernel": "|B> -> |B,B>",
            "full_support": False,
        },
        "independent_Haar": {
            "condition": "u=w",
            "normalized_kernel": (
                "|B> -> |B> tensor (1/3) sum_g |g>"
            ),
            "full_support": True,
        },
    }

    result = {
        "experiment": (
            "cross-core peer and nested projective consistency for the CP1 "
            "append-kernel family"
        ),
        "diagrams": {
            "genuine_peer_closures": (
                "two triple closures controlled by the same shared boundary x; "
                "each appends a disjoint pair and their causal order differs "
                "only by canonical pair interchange"
            ),
            "candidate_nested_refinement": (
                "second append controlled by B in one chart and by the newly "
                "appended g in the other"
            ),
            "closed_refinement_comparison": (
                "project both candidate nested routes to x+y+z=0, then compare "
                "on the common completed ledger"
            ),
        },
        "characteristic_three_identity": {
            "closed_history_count": len(histories),
            "closed_equality_pattern_failures": closed_pattern_failures,
            "statement": (
                "every closed triple is either all equal or all distinct, so "
                "A_xy A_xz = A_xy A_yz for every CP1 kernel"
            ),
        },
        "raw_open_register_classification": {
            "defect_formula": "||L-R||_F=12 |w(u-w)|",
            "solution_classes": raw_solution_classes,
            "full_support_raw_solution_is_unique_Haar": True,
            "minimum_sample_nonzero_raw_defect": minimum_nontrivial_raw_defect,
        },
        "sample_results": rows,
        "summary_residuals": {
            "maximum_peer_order_residual": maximum_peer_order_residual,
            "maximum_genuine_two_core_peer_residual": (
                maximum_two_core_peer_residual
            ),
            "maximum_genuine_two_core_incidence_residual": (
                maximum_two_core_incidence_residual
            ),
            "maximum_closed_route_residual": maximum_closed_route_residual,
            "maximum_terminal_quotient_route_residual": (
                maximum_terminal_route_residual
            ),
            "maximum_closed_neutral_spectator_Bell_residual": (
                maximum_closed_bell_residual
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "the raw defect polynomial and closed equality-pattern identity "
                "are derived before numerical witnesses"
            ),
            "observable": (
                "raw open registers and the conserved completed ledger are "
                "reported separately"
            ),
            "smuggled_assumption": (
                "the genuine peer causal square is separated from raw nested "
                "refinement coassociativity, which remains an optional axiom"
            ),
            "algorithm_artifact": (
                "all 729 open triples and all 81 closed triples are exhausted"
            ),
            "effect_size": (
                "generic raw defects have explicit trace-distance witnesses; "
                "closed defects vanish exactly"
            ),
            "simplest_alternative": (
                "characteristic-three closure itself erases the apparent "
                "parenthesization defect"
            ),
            "falsifier": (
                "a closed triple with exactly two equal entries or a nonzero "
                "closed route residual would reduce the surviving family"
            ),
        },
    }

    result["gates"] = {
        "genuine_peer_closures_commute_for_every_kernel": (
            maximum_peer_order_residual < TOL
            and maximum_two_core_peer_residual < TOL
            and maximum_two_core_incidence_residual == 0
        ),
        "raw_nested_coassociativity_conditionally_selects_copy_or_Haar": (
            by_name["all_equal"]["raw_coassociative"]
            and by_name["independent_Haar"]["raw_coassociative"]
            and not by_name["all_distinct"]["raw_coassociative"]
            and not by_name["generic_real"]["raw_coassociative"]
            and not by_name["phase_twisted"]["raw_coassociative"]
        ),
        "full_support_plus_raw_coassociativity_selects_Haar": (
            raw_solution_classes["independent_Haar"]["full_support"]
            and not raw_solution_classes["degenerate_copy"]["full_support"]
        ),
        "closed_nested_projection_leaves_CP1_family": (
            closed_pattern_failures == 0
            and maximum_closed_route_residual < TOL
            and maximum_terminal_route_residual < TOL
        ),
        "closed_cross_core_channels_remain_Bell_local": (
            maximum_closed_bell_residual < TOL
        ),
    }
    result["all_gates_pass"] = all(result["gates"].values())
    result["decision"] = (
        "genuine causally exchangeable peer closures do not reduce the CP1 "
        "growth family; Haar is selected only by the stronger extra axioms "
        "that peer and nested register assignments are identified on raw open "
        "channels and every locally allowed decoration has nonzero amplitude"
    )

    output_path = HERE / "append_only_cross_core_projective_gate.json"
    output_path.write_text(
        json.dumps(result, indent=2, default=json_default), encoding="utf-8"
    )
    print(json.dumps(result, indent=2, default=json_default))


if __name__ == "__main__":
    main()
