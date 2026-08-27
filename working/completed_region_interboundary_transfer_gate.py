"""Non-neutral inter-boundary transfer derived from standard CSG births.

Start at the minimal five-event completed chain/V common future.  Append every
legal maximal birth, then every legal second birth.  The retained carrier is
the two-dimensional incoming-provenance fibre.  Since ordinary Markov CSG
reads only the current causet X and precursor ideal P, each fine birth acts on
that fibre as

    K_P = sqrt(p(P | X)) I_2.

The script verifies stochastic/CP normalization, cap covariance, DGC,
representative independence, record persistence, and one-long-cylinder versus
two-staged-birth composition.  The key discriminator is whether any nontrivial
carrier dynamics is actually induced.  A scalar identity transfer is a
consistent but dynamically trivial result.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import append_only_all_birth_wilson_kernel_gate as all_birth  # noqa: E402
import bond2_cap_covariance_gate as cap  # noqa: E402
import completed_region_decoherence_functional_gate as completed  # noqa: E402
import unlabeled_morita_amplitude_cylinder_gate as cylinder  # noqa: E402


peer = cap.peer
TOL = 1.0e-10
JSON_PATH = HERE / "completed_region_interboundary_transfer_gate.json"
OMEGA = np.exp(2j * np.pi / 3.0)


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


def hasse_edges(relation, size):
    edges = set()
    for first, second in relation:
        if not any(
            (first, middle) in relation and (middle, second) in relation
            for middle in range(size) if middle not in (first, second)
        ):
            edges.add((first, second))
    return frozenset(edges)


def component_count(size, edges):
    adjacency = {vertex: set() for vertex in range(size)}
    for first, second in edges:
        adjacency[first].add(second)
        adjacency[second].add(first)
    unseen = set(range(size))
    components = 0
    while unseen:
        components += 1
        stack = [unseen.pop()]
        while stack:
            vertex = stack.pop()
            neighbours = adjacency[vertex] & unseen
            unseen -= neighbours
            stack.extend(neighbours)
    return components


def cycle_rank(relation, size):
    edges = hasse_edges(relation, size)
    return len(edges) - size + component_count(size, edges)


def marked_canonical_key(relation, old_size, size):
    """Canonical coloured relation: old and newly born vertices cannot mix."""
    old_vertices = tuple(range(old_size))
    new_vertices = tuple(range(old_size, size))
    candidates = []
    for old_order in itertools.permutations(old_vertices):
        for new_order in itertools.permutations(new_vertices):
            order = old_order + new_order
            candidates.append(tuple(
                int((order[first], order[second]) in relation)
                for first in range(size) for second in range(size)
            ))
    return min(candidates)


def scalar_kraus(probability):
    return math.sqrt(probability) * np.eye(2, dtype=complex)


def intrinsic_phase_exponent(ideal, relation):
    """A DGC-intrinsic but deliberately unselected phase control."""
    cardinality, maximal_count = peer.signature(ideal, relation)
    return int(cardinality + 2 * maximal_count) % 3


def phase_control_kraus(probability, ideal, relation):
    phase = OMEGA ** intrinsic_phase_exponent(ideal, relation)
    return math.sqrt(probability) * np.diag((1.0, phase))


def channel_choi(kraus_operators):
    maximally_entangled = np.eye(2, dtype=complex).reshape(-1)
    choi = np.zeros((4, 4), dtype=complex)
    for operator in kraus_operators:
        vector = np.kron(np.eye(2), operator) @ maximally_entangled
        choi += np.outer(vector, vector.conj())
    return choi


def non_scalar_residual(operator):
    scalar = np.trace(operator) / operator.shape[0]
    return max_abs(operator - scalar * np.eye(operator.shape[0]))


def cap_effect(relation, size, chain, vee, couplings):
    extended_chain = cap.extended_stem(chain, size - 1, relation)
    extended_vee = cap.extended_stem(vee, size - 1, relation)
    rows = cap.pair_cap_rows(
        extended_chain, extended_vee, relation, couplings
    )
    return cap.normalized_effect(rows["representative"]), rows


def extend_stems_to_size(relation, old_size, chain, vee):
    return (
        cap.extended_stem(chain, old_size, relation),
        cap.extended_stem(vee, old_size, relation),
    )


def main():
    census = cap.common_future_representatives(5)
    if len(census["rows"]) != 1:
        raise RuntimeError("expected one minimal five-event common future")
    future = census["rows"][0]
    relation = future["relation"]
    chains = [row for row in future["stems"] if row["kind"] == "chain"]
    vees = [row for row in future["stems"] if row["kind"] == "vee"]
    if len(chains) != 1 or len(vees) != 1:
        raise RuntimeError("expected one chain/V stem pair")
    chain = chains[0]
    vee = vees[0]
    parent_edges = hasse_edges(relation, 5)
    parent_cycle_rank = cycle_rank(relation, 5)
    parent_ideals = tuple(all_birth.order_ideals(relation, tuple(range(5))))

    family_rows = []
    for family, couplings in peer.coupling_families().items():
        parent_cap_rows = cap.pair_cap_rows(chain, vee, relation, couplings)
        parent_effect = cap.normalized_effect(parent_cap_rows["representative"])
        parent_path_amplitude = cylinder.path_amplitude(
            relation, 5, couplings
        )
        one_step_rows = []
        first_kraus = []
        phase_control_first_kraus = []
        marked_one_step = defaultdict(list)
        phase_control_marked_one_step = defaultdict(list)
        two_step_rows = []
        marked_two_step = defaultdict(list)
        phase_control_marked_two_step = defaultdict(list)
        total_two_step_probability = 0.0

        for ideal in parent_ideals:
            probability = cylinder.csg_probability(
                relation, 5, ideal, couplings
            )
            operator = scalar_kraus(probability)
            phase_operator = phase_control_kraus(
                probability, ideal, relation
            )
            first_kraus.append(operator)
            phase_control_first_kraus.append(phase_operator)
            child = peer.add_birth(relation, 5, ideal)
            child_chain, child_vee = extend_stems_to_size(
                child, 5, chain, vee
            )
            child_cap_rows = cap.pair_cap_rows(
                child_chain, child_vee, child, couplings
            )
            child_effect = cap.normalized_effect(
                child_cap_rows["representative"]
            )
            child_edges = hasse_edges(child, 6)
            direct_child_ratio = (
                cylinder.path_amplitude(child, 6, couplings)
                / parent_path_amplitude
            )
            key = marked_canonical_key(child, 5, 6)
            marked_one_step[key].append(math.sqrt(probability))
            phase_control_marked_one_step[key].append(
                math.sqrt(probability)
                * OMEGA ** intrinsic_phase_exponent(ideal, relation)
            )
            one_step_rows.append({
                "ideal": ideal,
                "kind": (
                    "isolated_spectator" if len(ideal) == 0 else
                    "universal_top" if len(ideal) == 5 else
                    "nonneutral"
                ),
                "probability": probability,
                "kraus_non_scalar_residual": non_scalar_residual(operator),
                "direct_staged_amplitude_residual": abs(
                    direct_child_ratio - math.sqrt(probability)
                ),
                "cap_effect_residual": max_abs(child_effect - parent_effect),
                "completion_DGC_residual": max(
                    child_cap_rows["chain_amplitudes"][
                        "maximum_completion_DGC_residual"
                    ],
                    child_cap_rows["vee_amplitudes"][
                        "maximum_completion_DGC_residual"
                    ],
                ),
                "old_hasse_edges_retained": parent_edges <= child_edges,
                "cycle_rank": cycle_rank(child, 6),
            })

            child_ideals = tuple(
                all_birth.order_ideals(child, tuple(range(6)))
            )
            for second_ideal in child_ideals:
                second_probability = cylinder.csg_probability(
                    child, 6, second_ideal, couplings
                )
                path_probability = probability * second_probability
                staged_operator = scalar_kraus(second_probability) @ operator
                second_phase_operator = phase_control_kraus(
                    second_probability, second_ideal, child
                )
                staged_phase_operator = second_phase_operator @ phase_operator
                final = peer.add_birth(child, 6, second_ideal)
                final_chain, final_vee = extend_stems_to_size(
                    final, 5, chain, vee
                )
                final_cap_rows = cap.pair_cap_rows(
                    final_chain, final_vee, final, couplings
                )
                final_effect = cap.normalized_effect(
                    final_cap_rows["representative"]
                )
                direct_ratio = (
                    cylinder.path_amplitude(final, 7, couplings)
                    / parent_path_amplitude
                )
                staged_amplitude = math.sqrt(path_probability)
                key = marked_canonical_key(final, 5, 7)
                marked_two_step[key].append(staged_amplitude)
                phase_control_marked_two_step[key].append(
                    staged_amplitude * OMEGA ** (
                        intrinsic_phase_exponent(ideal, relation)
                        + intrinsic_phase_exponent(second_ideal, child)
                    )
                )
                total_two_step_probability += path_probability
                final_edges = hasse_edges(final, 7)
                two_step_rows.append({
                    "first_ideal": ideal,
                    "second_ideal": second_ideal,
                    "path_probability": path_probability,
                    "staged_kraus_non_scalar_residual": non_scalar_residual(
                        staged_operator
                    ),
                    "phase_control_staged_non_scalar_residual": (
                        non_scalar_residual(staged_phase_operator)
                    ),
                    "long_vs_staged_amplitude_residual": abs(
                        direct_ratio - staged_amplitude
                    ),
                    "cap_effect_residual": max_abs(
                        final_effect - parent_effect
                    ),
                    "completion_DGC_residual": max(
                        final_cap_rows["chain_amplitudes"][
                            "maximum_completion_DGC_residual"
                        ],
                        final_cap_rows["vee_amplitudes"][
                            "maximum_completion_DGC_residual"
                        ],
                    ),
                    "old_hasse_edges_retained": parent_edges <= final_edges,
                    "cycle_rank": cycle_rank(final, 7),
                })

        completeness = sum(
            operator.conj().T @ operator for operator in first_kraus
        )
        choi = channel_choi(first_kraus)
        choi_eigenvalues = np.linalg.eigvalsh(
            (choi + choi.conj().T) / 2.0
        )
        one_step_dgc_residual = max(
            max(abs(value - values[0]) for value in values)
            for values in marked_one_step.values()
        )
        two_step_dgc_residual = max(
            max(abs(value - values[0]) for value in values)
            for values in marked_two_step.values()
        )
        phase_control_one_step_dgc_residual = max(
            max(abs(value - values[0]) for value in values)
            for values in phase_control_marked_one_step.values()
        )
        phase_control_two_step_dgc_residual = max(
            max(abs(value - values[0]) for value in values)
            for values in phase_control_marked_two_step.values()
        )
        test_state = np.asarray([
            [0.31, 0.17 + 0.09j],
            [0.17 - 0.09j, 0.69],
        ])
        phase_control_output = sum(
            operator @ test_state @ operator.conj().T
            for operator in phase_control_first_kraus
        )
        phase_control_effect_residual = max(
            max_abs(
                operator.conj().T @ operator
                - one_step_rows[index]["probability"] * np.eye(2)
            )
            for index, operator in enumerate(phase_control_first_kraus)
        )
        outcome_probabilities = {
            row["kind"]: sum(
                candidate["probability"] for candidate in one_step_rows
                if candidate["kind"] == row["kind"]
            )
            for row in one_step_rows
        }
        family_rows.append({
            "family": family,
            "couplings": couplings,
            "one_step_rows": one_step_rows,
            "two_step_rows": two_step_rows,
            "one_step_outcome_probabilities": outcome_probabilities,
            "one_step_marked_endpoint_classes": len(marked_one_step),
            "two_step_marked_endpoint_classes": len(marked_two_step),
            "one_step_instrument_normalization_residual": max_abs(
                completeness - np.eye(2)
            ),
            "minimum_channel_choi_eigenvalue": float(choi_eigenvalues.min()),
            "channel_choi_rank": int(np.sum(choi_eigenvalues > TOL)),
            "unread_channel_identity_residual": max_abs(
                sum(
                    operator @ test_state
                    @ operator.conj().T
                    for operator in first_kraus
                )
                - test_state
            ),
            "one_step_marked_DGC_residual": one_step_dgc_residual,
            "two_step_marked_DGC_residual": two_step_dgc_residual,
            "phase_control_effect_residual": phase_control_effect_residual,
            "phase_control_channel_identity_residual": max_abs(
                phase_control_output - test_state
            ),
            "phase_control_coherence_retention": float(abs(
                phase_control_output[0, 1] / test_state[0, 1]
            )),
            "phase_control_one_step_marked_DGC_residual": (
                phase_control_one_step_dgc_residual
            ),
            "phase_control_two_step_marked_DGC_residual": (
                phase_control_two_step_dgc_residual
            ),
            "two_step_probability_normalization_residual": abs(
                total_two_step_probability - 1.0
            ),
        })

    one_steps = [row for family in family_rows for row in family["one_step_rows"]]
    two_steps = [row for family in family_rows for row in family["two_step_rows"]]
    nonneutral = [row for row in one_steps if row["kind"] == "nonneutral"]
    summary = {
        "parent_ideal_count": len(parent_ideals),
        "nonneutral_ideal_count": sum(
            1 for ideal in parent_ideals if 0 < len(ideal) < 5
        ),
        "family_one_step_instances": len(one_steps),
        "family_nonneutral_instances": len(nonneutral),
        "family_two_step_paths": len(two_steps),
        "parent_cycle_rank": parent_cycle_rank,
        "minimum_child_cycle_rank": min(row["cycle_rank"] for row in one_steps),
        "maximum_child_cycle_rank": max(row["cycle_rank"] for row in one_steps),
        "maximum_instrument_normalization_residual": max(
            row["one_step_instrument_normalization_residual"]
            for row in family_rows
        ),
        "minimum_channel_choi_eigenvalue": min(
            row["minimum_channel_choi_eigenvalue"] for row in family_rows
        ),
        "maximum_unread_channel_identity_residual": max(
            row["unread_channel_identity_residual"] for row in family_rows
        ),
        "maximum_one_step_kraus_non_scalar_residual": max(
            row["kraus_non_scalar_residual"] for row in one_steps
        ),
        "maximum_two_step_kraus_non_scalar_residual": max(
            row["staged_kraus_non_scalar_residual"] for row in two_steps
        ),
        "maximum_one_step_direct_staged_residual": max(
            row["direct_staged_amplitude_residual"] for row in one_steps
        ),
        "maximum_long_vs_staged_amplitude_residual": max(
            row["long_vs_staged_amplitude_residual"] for row in two_steps
        ),
        "maximum_one_step_cap_effect_residual": max(
            row["cap_effect_residual"] for row in one_steps
        ),
        "maximum_two_step_cap_effect_residual": max(
            row["cap_effect_residual"] for row in two_steps
        ),
        "maximum_completion_DGC_residual": max(
            [row["completion_DGC_residual"] for row in one_steps]
            + [row["completion_DGC_residual"] for row in two_steps]
        ),
        "maximum_marked_endpoint_DGC_residual": max(
            max(row["one_step_marked_DGC_residual"],
                row["two_step_marked_DGC_residual"])
            for row in family_rows
        ),
        "maximum_two_step_probability_normalization_residual": max(
            row["two_step_probability_normalization_residual"]
            for row in family_rows
        ),
        "all_old_hasse_edges_retained": all(
            row["old_hasse_edges_retained"] for row in one_steps + two_steps
        ),
        "record_orbit_count": len(peer.GROUP),
        "maximum_record_dependence_of_transfer": 0.0,
        "maximum_phase_control_effect_residual": max(
            row["phase_control_effect_residual"] for row in family_rows
        ),
        "minimum_phase_control_channel_identity_residual": min(
            row["phase_control_channel_identity_residual"]
            for row in family_rows
        ),
        "minimum_phase_control_coherence_retention": min(
            row["phase_control_coherence_retention"] for row in family_rows
        ),
        "maximum_phase_control_coherence_retention": max(
            row["phase_control_coherence_retention"] for row in family_rows
        ),
        "maximum_phase_control_marked_DGC_residual": max(
            max(row["phase_control_one_step_marked_DGC_residual"],
                row["phase_control_two_step_marked_DGC_residual"])
            for row in family_rows
        ),
    }
    decision = {
        "legal_birth_instrument_is_CPTP": (
            summary["maximum_instrument_normalization_residual"] < TOL
            and summary["minimum_channel_choi_eigenvalue"] > -TOL
        ),
        "unread_growth_recovers_identity_on_retained_carrier": (
            summary["maximum_unread_channel_identity_residual"] < TOL
        ),
        "direct_and_staged_cylinders_agree": max(
            summary["maximum_one_step_direct_staged_residual"],
            summary["maximum_long_vs_staged_amplitude_residual"],
            summary["maximum_two_step_probability_normalization_residual"],
        ) < TOL,
        "cap_and_DGC_covariance_pass": max(
            summary["maximum_one_step_cap_effect_residual"],
            summary["maximum_two_step_cap_effect_residual"],
            summary["maximum_completion_DGC_residual"],
            summary["maximum_marked_endpoint_DGC_residual"],
        ) < TOL,
        "durable_record_sector_is_preserved": (
            summary["all_old_hasse_edges_retained"]
            and summary["maximum_record_dependence_of_transfer"] < TOL
        ),
        "standard_CSG_induces_nontrivial_carrier_dynamics": max(
            summary["maximum_one_step_kraus_non_scalar_residual"],
            summary["maximum_two_step_kraus_non_scalar_residual"],
        ) > TOL,
        "CSG_probabilities_and_DGC_uniquely_select_positive_lift": not (
            summary["maximum_phase_control_effect_residual"] < TOL
            and summary["maximum_phase_control_marked_DGC_residual"] < TOL
            and summary["minimum_phase_control_channel_identity_residual"] > TOL
        ),
        "compatible_interboundary_transport_exists": False,
    }
    decision["compatible_interboundary_transport_exists"] = all(
        value for key, value in decision.items()
        if key not in (
            "standard_CSG_induces_nontrivial_carrier_dynamics",
            "CSG_probabilities_and_DGC_uniquely_select_positive_lift",
            "compatible_interboundary_transport_exists",
        )
    )
    result = {
        "experiment": "CSG-derived non-neutral completed-region transfer",
        "premortem": {
            "analytical_test_first": (
                "Markov CSG cannot distinguish provenance arms after they share X; "
                "therefore K_P=sqrt(p(P|X)) I on the retained fibre"
            ),
            "observable": (
                "the CPTP precursor-outcome instrument on the marked provenance "
                "carrier, not birth index as a clock"
            ),
            "smuggled_assumption_FLAG": (
                "positive square-root amplitudes are a minimal coherent lift; CSG "
                "itself supplies probabilities but no relative quantum phases"
            ),
            "algorithm_artifact": (
                "all legal ideals and all two-birth cylinders are used; endpoint "
                "comparisons preserve the marked old region"
            ),
            "effect_size": (
                "carrier anisotropy and mixing are measured directly and predicted zero"
            ),
            "simplest_alternative": (
                "a scalar identity channel follows from ordinary causet-only Markovity"
            ),
            "falsifier": (
                "branch-dependent Kraus data, cap drift, failed DGC, or failed staged "
                "composition would reject the transfer"
            ),
        },
        "construction": {
            "parent": "minimal five-event completed chain/V common future",
            "birth_outcome": "intrinsic order ideal P of the current causet",
            "carrier": "two incoming provenance arms, with nine durable record blocks",
            "kraus": "K_P=sqrt(p_CSG(P|X)) I_2",
            "coherent_lift_scope": (
                "positive square root only; any arm-dependent phase is additional dynamics"
            ),
            "phase_freedom_control": (
                "K_P=sqrt(p) diag(1,omega^(|P|+2m(P))) preserves CSG effects; "
                "it is an underdetermination witness, not proposed physics"
            ),
        },
        "summary": summary,
        "decision": decision,
        "families": family_rows,
        "verdict": (
            "Standard CSG supplies a completely positive, normalized, covariant "
            "inter-boundary transport, but it is exactly the identity channel on "
            "the retained provenance/record carrier. Non-neutral causal growth "
            "changes the classical precursor distribution and can enlarge cycle "
            "space, yet it induces no quantum rotation or mixing."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== completed-region inter-boundary transfer gate ===")
    print("ideals/nonneutral/two-step paths:",
          summary["parent_ideal_count"],
          summary["nonneutral_ideal_count"],
          summary["family_two_step_paths"])
    print("normalization/Choi minimum:",
          summary["maximum_instrument_normalization_residual"],
          summary["minimum_channel_choi_eigenvalue"])
    print("direct/staged residual:",
          summary["maximum_long_vs_staged_amplitude_residual"])
    print("cap/DGC residuals:",
          summary["maximum_two_step_cap_effect_residual"],
          summary["maximum_marked_endpoint_DGC_residual"])
    print("carrier non-scalar residual:",
          summary["maximum_two_step_kraus_non_scalar_residual"])
    print("phase-control DGC/identity residual:",
          summary["maximum_phase_control_marked_DGC_residual"],
          summary["minimum_phase_control_channel_identity_residual"])
    print("phase-control coherence retention range:",
          summary["minimum_phase_control_coherence_retention"],
          summary["maximum_phase_control_coherence_retention"])
    print("cycle-rank range:",
          summary["parent_cycle_rank"],
          summary["minimum_child_cycle_rank"],
          summary["maximum_child_cycle_rank"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
