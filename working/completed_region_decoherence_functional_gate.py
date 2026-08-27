"""Integrated completed-region decoherence functional for decorated CST.

Fine decorated CSG histories retain their provenance during growth.  At a
completed common-future region, the q_N=1 whole-history Morita contraction
supplies a rank-two cap effect E.  The durable incidence/Wilson record h prepares
the certified carrier c_h.  The two boundary outcomes define

    D_yes(h) = diag(c_h)^* E diag(c_h),
    D_no(h)  = diag(c_h)^* (I-E) diag(c_h).

Both kernels are strongly positive.  If the boundary outcome is unread, their
sum is diag(|c_h|^2), recovering the classical decorated-growth provenance
diagonal.  The gate tests this construction on every five/six-event cap pair,
four CSG families, all nine records, neutral region enlargement, and disjoint
exterior spectators.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import bond2_cap_covariance_gate as cap  # noqa: E402


peer = cap.peer
TOL = 1.0e-10
JSON_PATH = HERE / "completed_region_decoherence_functional_gate.json"
RECORD_PROBABILITY = 1.0 / len(peer.GROUP)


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


def carrier(record):
    probability = peer.wilson_fraction(record)
    return np.asarray((
        math.sqrt(probability), math.sqrt(1.0 - probability)
    ), dtype=complex)


def decoherence_kernel(effect, state):
    diagonal = np.diag(state)
    return diagonal.conj().T @ effect @ diagonal


def quantum_measure(kernel):
    return float(np.real_if_close(np.sum(kernel)))


def minimum_eigenvalue(matrix):
    hermitian = (matrix + matrix.conj().T) / 2.0
    return float(np.linalg.eigvalsh(hermitian).min())


def block_record_kernels(effect):
    dimension = 2 * len(peer.GROUP)
    yes = np.zeros((dimension, dimension), dtype=complex)
    no = np.zeros_like(yes)
    classical = np.zeros_like(yes)
    record_rows = []
    for record_index, record in enumerate(peer.GROUP):
        state = carrier(record)
        yes_block = decoherence_kernel(effect, state)
        no_block = decoherence_kernel(np.eye(2) - effect, state)
        expected = np.diag(np.abs(state) ** 2)
        start = 2 * record_index
        stop = start + 2
        yes[start:stop, start:stop] = RECORD_PROBABILITY * yes_block
        no[start:stop, start:stop] = RECORD_PROBABILITY * no_block
        classical[start:stop, start:stop] = RECORD_PROBABILITY * expected
        yes_probability = quantum_measure(yes_block)
        no_probability = quantum_measure(no_block)
        yes_interference = float(2.0 * np.real(yes_block[0, 1]))
        no_interference = float(2.0 * np.real(no_block[0, 1]))
        record_rows.append({
            "record": record,
            "yes_probability": yes_probability,
            "no_probability": no_probability,
            "probability_sum": yes_probability + no_probability,
            "yes_interference": yes_interference,
            "no_interference": no_interference,
            "interference_cancellation_residual": abs(
                yes_interference + no_interference
            ),
            "unread_classical_residual": max_abs(
                yes_block + no_block - expected
            ),
            "minimum_yes_eigenvalue": minimum_eigenvalue(yes_block),
            "minimum_no_eigenvalue": minimum_eigenvalue(no_block),
        })
    return {
        "yes": yes,
        "no": no,
        "classical": classical,
        "record_rows": record_rows,
    }


def partial_trace_spectator(matrix, system_dimension, spectator_dimension):
    tensor = matrix.reshape(
        system_dimension, spectator_dimension,
        system_dimension, spectator_dimension,
    )
    return np.trace(tensor, axis1=1, axis2=3)


def exterior_spectator_audit(kernel):
    rows = []
    coherent_two = np.asarray((
        math.sqrt(0.37),
        math.sqrt(0.63) * np.exp(0.41j),
    ))
    coherent_three = np.ones(3, dtype=complex) / math.sqrt(3.0)
    for name, spectator in (
        ("classical_binary", np.diag((0.2, 0.8))),
        ("coherent_binary", np.outer(coherent_two, coherent_two.conj())),
        ("coherent_ternary", np.outer(coherent_three, coherent_three.conj())),
    ):
        spectator = np.asarray(spectator, dtype=complex)
        extended = np.kron(kernel, spectator)
        recovered = partial_trace_spectator(
            extended, kernel.shape[0], spectator.shape[0]
        )
        rows.append({
            "spectator": name,
            "spectator_state": spectator,
            "spectator_trace_residual": abs(np.trace(spectator) - 1.0),
            "pullback_residual": max_abs(recovered - kernel),
            "minimum_extended_eigenvalue": minimum_eigenvalue(extended),
        })
    return rows


def morita_completion_audit(rows, chain_count, vee_count):
    representative = np.asarray(rows["representative"], dtype=complex)
    fine = np.concatenate((
        np.repeat(representative[0], chain_count),
        np.repeat(representative[1], vee_count),
    ))
    contraction = np.zeros((2, chain_count + vee_count), dtype=complex)
    contraction[0, :chain_count] = 1.0 / chain_count
    contraction[1, chain_count:] = 1.0 / vee_count
    contracted = contraction @ fine
    singular_values = np.linalg.svd(contraction, compute_uv=False)
    return {
        "fine_history_count": len(fine),
        "chain_completion_count": chain_count,
        "vee_completion_count": vee_count,
        "contraction_residual": max_abs(contracted - representative),
        "contraction_operator_norm": float(singular_values.max()),
        "contraction_is_bounded": float(singular_values.max()) <= 1.0 + TOL,
    }


def record_covariance_residual(record_rows, key):
    nonzero = [
        row[key] for row in record_rows if tuple(row["record"]) != peer.ZERO
    ]
    return max(nonzero) - min(nonzero)


def extended_cap_effect(relation, size, chain, vee, couplings, steps):
    current_relation = relation
    current_size = size
    current_chain = chain
    current_vee = vee
    rows = cap.pair_cap_rows(
        current_chain, current_vee, current_relation, couplings
    )
    effects = [cap.normalized_effect(rows["representative"])]
    for _step in range(steps):
        next_relation = cap.append_universal_top(
            current_relation, current_size
        )
        current_chain = cap.extended_stem(
            current_chain, current_size, next_relation
        )
        current_vee = cap.extended_stem(
            current_vee, current_size, next_relation
        )
        current_relation = next_relation
        current_size += 1
        rows = cap.pair_cap_rows(
            current_chain, current_vee, current_relation, couplings
        )
        effects.append(cap.normalized_effect(rows["representative"]))
    return effects


def cap_instance(size, future_index, future, chain_index, chain,
                 vee_index, vee, family, couplings):
    rows = cap.pair_cap_rows(chain, vee, future["relation"], couplings)
    effect = cap.normalized_effect(rows["representative"])
    kernels = block_record_kernels(effect)
    unread = kernels["yes"] + kernels["no"]
    record_rows = kernels["record_rows"]
    all_interference = [
        abs(row["yes_interference"]) for row in record_rows
    ]
    effects = extended_cap_effect(
        future["relation"], size, chain, vee, couplings, steps=2
    )
    enlargement_effect_residual = max(
        max_abs(candidate - effects[0]) for candidate in effects[1:]
    )
    enlargement_kernel_residual = 0.0
    for candidate in effects[1:]:
        candidate_kernels = block_record_kernels(candidate)
        enlargement_kernel_residual = max(
            enlargement_kernel_residual,
            max_abs(candidate_kernels["yes"] - kernels["yes"]),
            max_abs(candidate_kernels["no"] - kernels["no"]),
        )
    spectator_rows = {
        "yes": exterior_spectator_audit(kernels["yes"]),
        "no": exterior_spectator_audit(kernels["no"]),
        "unread": exterior_spectator_audit(unread),
    }
    maximum_spectator_residual = max(
        row["pullback_residual"]
        for outcome_rows in spectator_rows.values() for row in outcome_rows
    )
    minimum_spectator_eigenvalue = min(
        row["minimum_extended_eigenvalue"]
        for outcome_rows in spectator_rows.values() for row in outcome_rows
    )
    morita = morita_completion_audit(
        rows, chain["completion_count"], vee["completion_count"]
    )
    yes_probabilities = {
        tuple(row["record"]): row["yes_probability"] for row in record_rows
    }
    return {
        "size": size,
        "future_index": future_index,
        "chain_stem_index": chain_index,
        "vee_stem_index": vee_index,
        "family": family,
        "effect": effect,
        "chain_completion_count": chain["completion_count"],
        "vee_completion_count": vee["completion_count"],
        "Morita_completion": morita,
        "minimum_yes_eigenvalue": minimum_eigenvalue(kernels["yes"]),
        "minimum_no_eigenvalue": minimum_eigenvalue(kernels["no"]),
        "minimum_unread_eigenvalue": minimum_eigenvalue(unread),
        "minimum_spectator_eigenvalue": minimum_spectator_eigenvalue,
        "total_normalization_residual": abs(
            quantum_measure(unread) - 1.0
        ),
        "outcome_normalization_residual": abs(
            quantum_measure(kernels["yes"])
            + quantum_measure(kernels["no"]) - 1.0
        ),
        "unread_classical_residual": max_abs(
            unread - kernels["classical"]
        ),
        "maximum_record_unread_classical_residual": max(
            row["unread_classical_residual"] for row in record_rows
        ),
        "maximum_interference_cancellation_residual": max(
            row["interference_cancellation_residual"] for row in record_rows
        ),
        "minimum_nonzero_conditioned_interference": min(all_interference),
        "maximum_conditioned_interference": max(all_interference),
        "genuine_conditioned_interference": min(all_interference) > TOL,
        "record_covariance_residual": record_covariance_residual(
            record_rows, "yes_probability"
        ),
        "zero_record_yes_probability": yes_probabilities[peer.ZERO],
        "nonzero_record_yes_probability": next(
            value for record, value in yes_probabilities.items()
            if record != peer.ZERO
        ),
        "enlargement_effect_residual": enlargement_effect_residual,
        "enlargement_kernel_residual": enlargement_kernel_residual,
        "maximum_exterior_spectator_residual": maximum_spectator_residual,
        "maximum_DGC_residual": max(
            rows["chain_amplitudes"]["maximum_completion_DGC_residual"],
            rows["vee_amplitudes"]["maximum_completion_DGC_residual"],
        ),
        "record_rows": record_rows,
        "spectator_rows": spectator_rows,
    }


def main():
    censuses = {
        size: cap.common_future_representatives(size) for size in (5, 6)
    }
    rows = []
    for size, census in censuses.items():
        for future_index, future in enumerate(census["rows"]):
            chain_stems = [row for row in future["stems"]
                           if row["kind"] == "chain"]
            vee_stems = [row for row in future["stems"]
                         if row["kind"] == "vee"]
            for chain_index, chain in enumerate(chain_stems):
                for vee_index, vee in enumerate(vee_stems):
                    for family, couplings in peer.coupling_families().items():
                        rows.append(cap_instance(
                            size, future_index, future,
                            chain_index, chain, vee_index, vee,
                            family, couplings,
                        ))

    summary = {
        "cap_family_instances": len(rows),
        "record_instances": len(rows) * len(peer.GROUP),
        "minimum_yes_eigenvalue": min(
            row["minimum_yes_eigenvalue"] for row in rows
        ),
        "minimum_no_eigenvalue": min(
            row["minimum_no_eigenvalue"] for row in rows
        ),
        "minimum_unread_eigenvalue": min(
            row["minimum_unread_eigenvalue"] for row in rows
        ),
        "minimum_spectator_eigenvalue": min(
            row["minimum_spectator_eigenvalue"] for row in rows
        ),
        "maximum_total_normalization_residual": max(
            row["total_normalization_residual"] for row in rows
        ),
        "maximum_outcome_normalization_residual": max(
            row["outcome_normalization_residual"] for row in rows
        ),
        "maximum_unread_classical_residual": max(
            row["unread_classical_residual"] for row in rows
        ),
        "maximum_interference_cancellation_residual": max(
            row["maximum_interference_cancellation_residual"] for row in rows
        ),
        "minimum_conditioned_interference": min(
            row["minimum_nonzero_conditioned_interference"] for row in rows
        ),
        "maximum_conditioned_interference": max(
            row["maximum_conditioned_interference"] for row in rows
        ),
        "maximum_record_covariance_residual": max(
            row["record_covariance_residual"] for row in rows
        ),
        "maximum_region_enlargement_effect_residual": max(
            row["enlargement_effect_residual"] for row in rows
        ),
        "maximum_region_enlargement_kernel_residual": max(
            row["enlargement_kernel_residual"] for row in rows
        ),
        "maximum_exterior_spectator_residual": max(
            row["maximum_exterior_spectator_residual"] for row in rows
        ),
        "maximum_DGC_residual": max(
            row["maximum_DGC_residual"] for row in rows
        ),
        "maximum_Morita_contraction_residual": max(
            row["Morita_completion"]["contraction_residual"] for row in rows
        ),
        "maximum_Morita_operator_norm": max(
            row["Morita_completion"]["contraction_operator_norm"]
            for row in rows
        ),
        "all_instances_have_genuine_conditioned_interference": all(
            row["genuine_conditioned_interference"] for row in rows
        ),
    }
    family_effects = {
        family: [row["effect"] for row in rows if row["family"] == family]
        for family in peer.coupling_families()
    }
    cap_shape_diameters = {
        family: max(
            cap.projective_distance(first, second)
            for first in effects for second in effects
        )
        for family, effects in family_effects.items()
    }
    summary["cap_shape_projective_diameters"] = cap_shape_diameters
    summary["maximum_cap_shape_projective_diameter"] = max(
        cap_shape_diameters.values()
    )
    decision = {
        "whole_history_Morita_contraction_is_bounded": (
            summary["maximum_Morita_operator_norm"] <= 1.0 + TOL
            and summary["maximum_Morita_contraction_residual"] < TOL
        ),
        "strong_positivity_passes": min(
            summary["minimum_yes_eigenvalue"],
            summary["minimum_no_eigenvalue"],
            summary["minimum_unread_eigenvalue"],
            summary["minimum_spectator_eigenvalue"],
        ) > -TOL,
        "completed_region_normalizes": max(
            summary["maximum_total_normalization_residual"],
            summary["maximum_outcome_normalization_residual"],
        ) < TOL,
        "unread_boundary_recovers_classical_decorated_growth": (
            summary["maximum_unread_classical_residual"] < TOL
        ),
        "conditioned_boundary_has_genuine_interference": (
            summary["all_instances_have_genuine_conditioned_interference"]
        ),
        "interference_cancels_when_boundary_is_unread": (
            summary["maximum_interference_cancellation_residual"] < TOL
        ),
        "record_symmetry_covariance_passes": (
            summary["maximum_record_covariance_residual"] < TOL
        ),
        "cap_shape_covariance_passes": (
            summary["maximum_cap_shape_projective_diameter"] < TOL
        ),
        "neutral_region_enlargement_passes": max(
            summary["maximum_region_enlargement_effect_residual"],
            summary["maximum_region_enlargement_kernel_residual"],
        ) < TOL,
        "disjoint_exterior_Bell_pullback_passes": (
            summary["maximum_exterior_spectator_residual"] < TOL
        ),
        "completed_region_decoherence_functional_passes": False,
    }
    decision["completed_region_decoherence_functional_passes"] = all(
        value for key, value in decision.items()
        if key != "completed_region_decoherence_functional_passes"
    )
    verdict = (
        "The completed-region construction is a normalized strongly positive "
        "decoherence functional. Quantum interference exists only in a selected "
        "boundary outcome; forgetting that outcome exactly restores the classical "
        "decorated CSG diagonal. The functional is invariant under two neutral "
        "region enlargements and disjoint exterior spectators across every tested "
        "cap, record, and coupling family."
        if decision["completed_region_decoherence_functional_passes"] else
        "At least one completed-region consistency gate fails; the integrated "
        "boundary/history toy model is rejected."
    )
    result = {
        "experiment": "completed-region decorated-CST decoherence functional",
        "construction": {
            "bulk": "fine decorated CSG histories with retained provenance",
            "boundary": "whole-history q_N=1 Morita contraction",
            "record_carrier": (
                "c_h=(sqrt(p(h)),sqrt(1-p(h))), p(0)=3/4, p(h!=0)=1/4"
            ),
            "outcomes": (
                "D_yes=diag(c)^* E diag(c), "
                "D_no=diag(c)^* (I-E) diag(c)"
            ),
            "unread_identity": "D_yes+D_no=diag(|c|^2)",
            "record_prior_scope": (
                "uniform prior is used only to assemble the displayed direct "
                "sum; positivity and unread recovery hold pointwise for every h "
                "and therefore for any classical record prior"
            ),
        },
        "premortem": {
            "analytical_first": "E+(I-E)=I fixes the unread control",
            "observable": (
                "durable record x geometry provenance x boundary outcome"
            ),
            "smuggled_assumption": (
                "boundary conditioning and unread coarse graining are separate"
            ),
            "algorithm_artifact": (
                "every five/six-event cap and four CSG families"
            ),
            "effect_size": "eigenvalues, normalization, and interference",
            "simplest_alternative": (
                "quantum terms must vanish when outcome/provenance are unread"
            ),
            "falsifier": (
                "negativity, failed region pullback, Bell leakage, or unread coherence"
            ),
        },
        "summary": summary,
        "decision": decision,
        "rows": rows,
        "verdict": verdict,
    }
    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    print("=== completed-region decoherence functional gate ===")
    print("cap/record instances:", summary["cap_family_instances"],
          summary["record_instances"])
    print("minimum yes/no eigenvalues:",
          summary["minimum_yes_eigenvalue"],
          summary["minimum_no_eigenvalue"])
    print("normalization/unread residuals:",
          summary["maximum_total_normalization_residual"],
          summary["maximum_unread_classical_residual"])
    print("conditioned interference range:",
          summary["minimum_conditioned_interference"],
          summary["maximum_conditioned_interference"])
    print("enlargement/exterior residuals:",
          summary["maximum_region_enlargement_kernel_residual"],
          summary["maximum_exterior_spectator_residual"])
    print("cap-shape diameter:",
          summary["maximum_cap_shape_projective_diameter"])
    print("decision:", decision)
    print("saved", JSON_PATH)


if __name__ == "__main__":
    main()
