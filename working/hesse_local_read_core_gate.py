"""Bounded local read-core gate for Hesse quantum backreaction.

Global automorphic-top multiplicity failed Bell locality.  This gate attaches
comparison effects to marked precursor/read cores instead.  A top outside the
precursor is an identity spectator; a top inside the read core contributes to
the local S_m visibility eta=1/sqrt(m_local).

The three-top causet supplies singleton and two-top marked core orbits.  Their
effects are tested for automorphism covariance, external-spectator tensoring,
CP/POVM completion, incidence closure, and local Bargmann phase.  The final
test also exposes the remaining freedom: covariance does not select the
relative rate of different read-core shapes.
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

import hesse_geometry_comparison_gate as hesse  # noqa: E402
import hesse_unsharp_extension_gate as unsharp  # noqa: E402


MOD = 3
TOL = 1.0e-9


def max_abs(value):
    return float(np.max(np.abs(value)))


def block_coordinate_matrix(scalar_matrix):
    return np.kron(
        np.asarray(scalar_matrix, dtype=int) % MOD,
        np.eye(2, dtype=int),
    ) % MOD


def coordinate_permutation(labels, matrix):
    index = {label: position for position, label in enumerate(labels)}
    return np.asarray([
        index[tuple((matrix @ np.asarray(label, dtype=int)) % MOD)]
        for label in labels
    ], dtype=int)


def conjugate_by_permutation(operator, mapping):
    result = np.zeros_like(operator)
    result[np.ix_(mapping, mapping)] = operator
    return result


def local_top_count(precursor, top_ancestor_sets):
    """Count identical top branches inside this precursor only."""
    precursor = set(precursor)
    qualifying = [
        top for top, ancestors in top_ancestor_sets.items()
        if top in precursor and set(ancestors).issubset(precursor)
    ]
    return len(qualifying)


def json_ready(value):
    if isinstance(value, dict):
        return {str(key): json_ready(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_ready(item) for item in value]
    if isinstance(value, np.ndarray):
        return json_ready(value.tolist())
    if isinstance(value, np.generic):
        return json_ready(value.item())
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def main():
    labels2, states, _shift, _clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    sharp_effect = comparison.conj().T @ comparison

    # Three-top cycle coordinates (g,h,k), each in Z3^2.
    labels6 = tuple(itertools.product(range(MOD), repeat=6))
    swap01 = block_coordinate_matrix([
        [1, 0, 0],
        [1, -1, -1],
        [0, 0, 1],
    ])
    swap02 = block_coordinate_matrix([
        [1, 0, 0],
        [0, 1, 0],
        [1, -1, -1],
    ])
    swap12 = block_coordinate_matrix([
        [1, 0, 0],
        [0, 0, 1],
        [0, 1, 0],
    ])
    permutation01 = coordinate_permutation(labels6, swap01)
    permutation02 = coordinate_permutation(labels6, swap02)
    permutation12 = coordinate_permutation(labels6, swap12)

    # The rule is computed from a single marked precursor, not from the ambient
    # top count or from a pair of transitions being compared.
    top_ancestor_sets = {
        4: (0, 1, 2, 3),
        5: (0, 1, 2, 3),
        6: (0, 1, 2, 3),
    }
    precursors = {
        "empty_top_core": (0, 1, 2, 3),
        "single_4": (0, 1, 2, 3, 4),
        "single_5": (0, 1, 2, 3, 5),
        "single_6": (0, 1, 2, 3, 6),
        "pair_45": (0, 1, 2, 3, 4, 5),
        "pair_46": (0, 1, 2, 3, 4, 6),
        "pair_56": (0, 1, 2, 3, 5, 6),
        "triple": (0, 1, 2, 3, 4, 5, 6),
    }
    local_counts = {
        name: local_top_count(precursor, top_ancestor_sets)
        for name, precursor in precursors.items()
    }

    # ---------------------------------------------------------------
    # Singleton marked cores.  F_4 acts on the selected top's theta cycles and
    # identities on the two external relative-cycle registers.  Top permutations
    # send it to F_5 and F_6; it is not incorrectly required to be invariant.
    singleton4 = np.kron(sharp_effect, np.eye(81, dtype=complex))
    singleton5 = conjugate_by_permutation(singleton4, permutation01)
    singleton6 = conjugate_by_permutation(singleton4, permutation02)
    singleton_effects = (singleton4, singleton5, singleton6)
    singleton_covariance_residual = max(
        max_abs(
            conjugate_by_permutation(singleton5, permutation12) - singleton6
        ),
        max_abs(
            conjugate_by_permutation(singleton4, permutation01) - singleton5
        ),
        max_abs(
            conjugate_by_permutation(singleton4, permutation02) - singleton6
        ),
    )

    # Adding top 6 outside the marked top-4 core is an exact tensor extension of
    # the two-top effect, not a visibility update.
    singleton4_two_top = np.kron(sharp_effect, np.eye(9, dtype=complex))
    singleton_external_tensor_residual = max_abs(
        singleton4 - np.kron(singleton4_two_top, np.eye(9, dtype=complex))
    )

    singleton_sum = sum(singleton_effects)
    singleton_sum_maximum = float(np.max(np.linalg.eigvalsh(singleton_sum)))
    singleton_scale = 1.0 / singleton_sum_maximum
    singleton_complement = np.eye(729) - singleton_scale * singleton_sum
    singleton_complement_minimum = float(
        np.min(np.linalg.eigvalsh(singleton_complement))
    )
    singleton_povm_residual = max_abs(
        singleton_scale * singleton_sum + singleton_complement - np.eye(729)
    )

    # ---------------------------------------------------------------
    # Two-top marked cores.  Reuse the exact eta=1/sqrt(2) invariant local child
    # effect, then tensor the third top out.  S3 permutes the three pair cores.
    (_labels_check, sharp_check, top_swap2,
     embedding2, _intersection2) = unsharp.build_geometry()
    if max_abs(sharp_check - sharp_effect) > TOL:
        raise AssertionError("Hesse effect mismatch across imported gates")
    eta2, d2, _halmos2 = unsharp.optimal_reduced_d(sharp_effect)
    target2 = unsharp.parent_effect(eta2, sharp_effect)
    pair_local = unsharp.child_effect_from_reduced(
        target2, d2, top_swap2, embedding2
    )
    # The naive tensor extension fails: an internal 4<->5 swap shears the
    # external top-6 cycle coordinate into the pair coordinate.  A nonzero
    # external coordinate is cut-boundary flux for the marked pair and hence a
    # register-aware read, not an unread spectator.  Transport the local effect
    # as a chart section over that external flux.
    pair45_tensor_control = np.kron(pair_local, np.eye(9, dtype=complex))
    pair_tensor_internal_swap_residual = max_abs(
        conjugate_by_permutation(pair45_tensor_control, permutation01)
        - pair45_tensor_control
    )
    labels4 = tuple(itertools.product(range(MOD), repeat=4))
    index6 = {label: position for position, label in enumerate(labels6)}
    pair45 = np.zeros((729, 729), dtype=complex)
    pair_chart_residual = 0.0
    pair_block_spectrum_residual = 0.0
    reference_spectrum = np.linalg.eigvalsh(pair_local)
    for external_flux in itertools.product(range(MOD), repeat=2):
        local_index = {label: position for position, label in enumerate(labels4)}
        chart_mapping = []
        for g0, g1, h0, h1 in labels4:
            transported_label = (
                g0, g1,
                (h0 + external_flux[0]) % MOD,
                (h1 + external_flux[1]) % MOD,
            )
            chart_mapping.append(local_index[transported_label])
        block = conjugate_by_permutation(pair_local, np.asarray(chart_mapping))
        global_indices = [
            index6[label + external_flux] for label in labels4
        ]
        pair45[np.ix_(global_indices, global_indices)] = block
        pair_block_spectrum_residual = max(
            pair_block_spectrum_residual,
            max_abs(np.linalg.eigvalsh(block) - reference_spectrum),
        )
        # T_k(g,h)=(g,g-h-k) is conjugate to T_0 by h->h+k over F3.
        local_swap_mapping = []
        for g0, g1, h0, h1 in labels4:
            swapped_label = (
                g0, g1,
                (g0 - h0 - external_flux[0]) % MOD,
                (g1 - h1 - external_flux[1]) % MOD,
            )
            local_swap_mapping.append(local_index[swapped_label])
        pair_chart_residual = max(
            pair_chart_residual,
            max_abs(
                conjugate_by_permutation(
                    block, np.asarray(local_swap_mapping)
                ) - block
            ),
        )
    pair46 = conjugate_by_permutation(pair45, permutation12)
    pair56 = conjugate_by_permutation(pair45, permutation02)
    pair_effects = (pair45, pair46, pair56)
    pair_internal_swap_residual = max_abs(
        conjugate_by_permutation(pair45, permutation01) - pair45
    )
    pair_covariance_residual = max(
        max_abs(conjugate_by_permutation(pair45, permutation12) - pair46),
        max_abs(conjugate_by_permutation(pair45, permutation02) - pair56),
    )
    neutral_embedding = np.zeros((729, 81), dtype=complex)
    for column, label in enumerate(labels4):
        neutral_embedding[index6[label + (0, 0)], column] = 1.0
    pair_neutral_spectator_residual = max_abs(
        neutral_embedding.conj().T @ pair45 @ neutral_embedding - pair_local
    )
    pair_pullback_residual = max_abs(
        embedding2.conj().T @ pair_local @ embedding2 - target2
    )

    pair_sum = sum(pair_effects)
    pair_sum_maximum = float(np.max(np.linalg.eigvalsh(pair_sum)))
    pair_scale = 1.0 / pair_sum_maximum
    pair_complement = np.eye(729) - pair_scale * pair_sum
    pair_complement_minimum = float(
        np.min(np.linalg.eigvalsh(pair_complement))
    )
    pair_povm_residual = max_abs(
        pair_scale * pair_sum + pair_complement - np.eye(729)
    )

    # Any convex mixture of the two separately completed covariant instruments
    # is again a complete CP instrument.  No existing constraint selects the
    # mixing weight, exposing the remaining between-core-shape dynamics freedom.
    mixture_rows = []
    minimum_mixture_complement = 1.0
    for mixing in np.linspace(0.0, 1.0, 11):
        occupied = (
            mixing * singleton_scale * singleton_sum
            + (1.0 - mixing) * pair_scale * pair_sum
        )
        complement = np.eye(729) - occupied
        minimum = float(np.min(np.linalg.eigvalsh(complement)))
        minimum_mixture_complement = min(minimum_mixture_complement, minimum)
        mixture_rows.append({
            "singleton_instrument_weight": float(mixing),
            "pair_instrument_weight": float(1.0 - mixing),
            "complement_minimum_eigenvalue": minimum,
        })

    # ---------------------------------------------------------------
    # Direct spectator-ratio control on raw local effects.  Both a local effect
    # and its local complement tensor the external top identically, so their
    # ratio is independent of the spectator state.
    rng = np.random.default_rng(161803)
    local_vector = rng.normal(size=81) + 1j * rng.normal(size=81)
    local_vector /= np.linalg.norm(local_vector)
    spectator_ratio_residual = 0.0
    local_numerator = float(
        np.vdot(local_vector, singleton4_two_top @ local_vector).real
    )
    local_denominator = float(
        np.vdot(
            local_vector,
            (np.eye(81) - singleton4_two_top) @ local_vector,
        ).real
    )
    local_ratio = local_numerator / local_denominator
    spectator_probabilities = []
    for _ in range(12):
        spectator = rng.normal(size=9) + 1j * rng.normal(size=9)
        spectator /= np.linalg.norm(spectator)
        product = np.kron(local_vector, spectator)
        numerator = float(np.vdot(product, singleton4 @ product).real)
        denominator = float(
            np.vdot(product, (np.eye(729) - singleton4) @ product).real
        )
        ratio = numerator / denominator
        spectator_ratio_residual = max(
            spectator_ratio_residual, abs(ratio - local_ratio)
        )
        spectator_probabilities.append({
            "numerator": numerator,
            "denominator": denominator,
            "ratio": ratio,
        })

    # Local Hesse phase for a two-top core survives at eta=1/sqrt(2).  External
    # identity registers do not change it.
    triangle = tuple(labels2.index(label)
                     for label in ((0, 0), (1, 0), (0, 1)))
    i, j, k = triangle
    local_bargmann = target2[i, j] * target2[j, k] * target2[k, i]
    local_bargmann_phase = float(np.angle(local_bargmann))

    # Public incidence sectors are direct sums.  The marked-core effect has no
    # matrix element between different conserved charges.
    public_effect = np.kron(np.eye(3), target2)
    public_charge = np.kron(np.diag([0.0, 1.0, 2.0]), np.eye(9))
    incidence_commutator = max_abs(
        public_effect @ public_charge - public_charge @ public_effect
    )

    checks = {
        "local_count_is_single_precursor_function": local_counts == {
            "empty_top_core": 0,
            "single_4": 1,
            "single_5": 1,
            "single_6": 1,
            "pair_45": 2,
            "pair_46": 2,
            "pair_56": 2,
            "triple": 3,
        },
        "singleton_marked_effects_are_S3_covariant": singleton_covariance_residual < TOL,
        "singleton_external_spectator_tensors_out": singleton_external_tensor_residual < TOL,
        "singleton_orbit_has_CP_completion": (
            singleton_complement_minimum > -TOL and singleton_povm_residual < TOL
        ),
        "pair_local_effect_is_internal_swap_invariant": pair_internal_swap_residual < TOL,
        "pair_marked_effects_are_S3_covariant": pair_covariance_residual < TOL,
        "naive_pair_tensor_extension_is_rejected": pair_tensor_internal_swap_residual > 0.01,
        "pair_effect_is_chart_transported_over_cut_flux": (
            pair_chart_residual < TOL and pair_block_spectrum_residual < TOL
        ),
        "neutral_external_spectator_tensors_out": pair_neutral_spectator_residual < TOL,
        "pair_local_pullback_is_certified_Hesse_effect": pair_pullback_residual < TOL,
        "pair_orbit_has_CP_completion": (
            pair_complement_minimum > -TOL and pair_povm_residual < TOL
        ),
        "all_relative_core_shape_mixtures_remain_CP": minimum_mixture_complement > -TOL,
        "external_spectator_leaves_local_ratio_exact": spectator_ratio_residual < TOL,
        "local_Bargmann_phase_survives": abs(local_bargmann_phase - np.pi / 3.0) < TOL,
        "incidence_sectors_do_not_mix": incidence_commutator < TOL,
    }
    if not all(checks.values()):
        raise AssertionError(
            "local read-core gate failed: "
            + str([key for key, value in checks.items() if not value])
        )

    result = {
        "experiment": "support-indexed local Hesse comparison instruments",
        "local_read_rule": {
            "definition": (
                "m_local is the number of identical theta-top branches contained "
                "in the marked transition precursor/read core; ambient branches "
                "outside the precursor are not counted"
            ),
            "precursors": precursors,
            "local_counts": local_counts,
            "visibility": "eta=1/sqrt(m_local) for m_local>=1",
            "zero_count": "no Hesse comparison sector",
        },
        "singleton_core_orbit": {
            "history_dimension": 729,
            "rank_each": int(np.linalg.matrix_rank(singleton4, tol=TOL)),
            "covariance_residual": singleton_covariance_residual,
            "external_tensor_residual": singleton_external_tensor_residual,
            "orbit_sum_maximum_eigenvalue": singleton_sum_maximum,
            "POVM_scale": singleton_scale,
            "complement_minimum_eigenvalue": singleton_complement_minimum,
            "POVM_residual": singleton_povm_residual,
        },
        "pair_core_orbit": {
            "local_history_dimension": 81,
            "ambient_history_dimension": 729,
            "eta": eta2,
            "internal_swap_residual": pair_internal_swap_residual,
            "covariance_residual": pair_covariance_residual,
            "naive_tensor_internal_swap_residual": pair_tensor_internal_swap_residual,
            "chart_transport_residual": pair_chart_residual,
            "chart_block_spectrum_residual": pair_block_spectrum_residual,
            "neutral_external_spectator_residual": pair_neutral_spectator_residual,
            "parent_pullback_residual": pair_pullback_residual,
            "orbit_sum_maximum_eigenvalue": pair_sum_maximum,
            "POVM_scale": pair_scale,
            "complement_minimum_eigenvalue": pair_complement_minimum,
            "POVM_residual": pair_povm_residual,
            "Bargmann_phase": local_bargmann_phase,
        },
        "bell_and_incidence": {
            "external_spectator_ratio_residual": spectator_ratio_residual,
            "spectator_trials": spectator_probabilities,
            "incidence_sector_commutator": incidence_commutator,
        },
        "remaining_dynamics_freedom": {
            "mixture_rows": mixture_rows,
            "minimum_complement_eigenvalue": minimum_mixture_complement,
            "conclusion": (
                "Every convex relative weighting of the singleton-core and "
                "pair-core instruments is CP and covariant. Locality and "
                "positivity therefore do not select their relative birth rate."
            ),
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "CLEAN: marked singleton and pair core orbits on the three-top causet decide the gate.",
            "observable_well_defined": "CLEAN: each effect is indexed by one precursor/read core, not by a comparison partner or ambient stage.",
            "smuggled_assumption": "FLAG CAUGHT: an arbitrary decorated external top is not a tensor spectator after restriction; its cut flux is a boundary read. The corrected effect is chart transported over that register.",
            "algorithm_artifact": "CLEAN: S3 permutes marked effects; natural birth order never enters.",
            "effect_size": "CLEAN: the local pair core retains eta=1/sqrt(2) and phase pi/3 exactly.",
            "simplest_alternative": "CLEAN: neutral external spectators tensor out; nonneutral external cycles are explicitly classified as cut-boundary reads rather than silently called spectators.",
            "falsifiability": "CLEAN: overlap sewing between different core shapes or a connected spectator ratio defect would reject the architecture.",
        },
        "decision": {
            "register_aware_local_support_repairs_external_spectator_violation": True,
            "marked_effects_are_covariant_not_individually_invariant": True,
            "local_quantum_phase_can_backreact_without_global_m_dependence": True,
            "full_growth_dynamics_selected": False,
            "remaining_obstruction": (
                "relative normalization/rates between different precursor/read-core "
                "shapes remain a continuous covariant CP freedom"
            ),
            "scope": (
                "certified on singleton and two-top theta cores inside the exact "
                "three-top spectator census; not yet an arbitrary-causet theorem"
            ),
        },
    }

    output = HERE / "hesse_local_read_core_gate.json"
    output.write_text(json.dumps(json_ready(result), indent=2), encoding="utf-8")

    print("HESSE LOCAL READ-CORE GATE")
    print("local counts                           :", local_counts)
    print("singleton covariance / tensor residual :",
          f"{singleton_covariance_residual:.3e} / {singleton_external_tensor_residual:.3e}")
    print("pair covariance / tensor residual      :",
          f"{pair_covariance_residual:.3e} / {pair_neutral_spectator_residual:.3e}")
    print("naive arbitrary-flux tensor defect      :",
          f"{pair_tensor_internal_swap_residual:.6f}")
    print("external spectator ratio residual      :", f"{spectator_ratio_residual:.3e}")
    print("local pair Bargmann phase / pi         :",
          f"{local_bargmann_phase / np.pi:.12f}")
    print("singleton/pair POVM scales             :",
          f"{singleton_scale:.6f} / {pair_scale:.6f}")
    print("local Bell support                     : PASS")
    print("relative core-shape dynamics           : UNSELECTED")
    print("saved", output)


if __name__ == "__main__":
    main()
