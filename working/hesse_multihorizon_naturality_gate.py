"""Multi-horizon naturality gate for the Hesse geometry quotient.

The gate follows the five-event theta causet through three exact extensions:

* one-parent extension: H1 rank stays two;
* two-parent extension: one new cycle is born;
* symmetric three-parent extension: a second top duplicates the old top and
  H1 rank grows from two to four.

It tests the Hesse quotient as a natural transformation, classifies the
retain-versus-erase choice for a newborn cycle, and uses the top-swap
automorphism to give an exact obstruction to a sharp universal extension.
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
import theta_hasse_basis_change as theta  # noqa: E402


MOD = 3
TOL = 1.0e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def unsigned_incidence(vertex_count, edges):
    matrix = np.zeros((vertex_count, len(edges)), dtype=int)
    for column, (source, target) in enumerate(edges):
        matrix[source, column] = 1
        matrix[target, column] = 1
    return matrix


def graph_h1_dimension(vertex_count, edges):
    incidence = unsigned_incidence(vertex_count, edges)
    return len(edges) - theta.mod_rank(incidence, MOD)


def history_permutation(labels, matrix):
    index = {label: position for position, label in enumerate(labels)}
    mapping = [
        index[tuple((matrix @ np.asarray(label, dtype=int)) % MOD)]
        for label in labels
    ]
    return hesse.permutation_matrix(mapping)


def coordinate_embedding(parent_count, child_labels, child_coordinate):
    index = {label: position for position, label in enumerate(child_labels)}
    operator = np.zeros((len(child_labels), parent_count), dtype=complex)
    for parent_index in range(parent_count):
        operator[index[child_coordinate(parent_index)], parent_index] = 1.0
    return operator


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
    comparison2 = np.column_stack(states) / np.sqrt(3.0)
    effect2 = comparison2.conj().T @ comparison2
    identity9 = np.eye(9, dtype=complex)

    # Parent theta graph: 0 < {1,2,3} < 4.
    parent_edges = (
        (0, 1), (0, 2), (0, 3),
        (1, 4), (2, 4), (3, 4),
    )
    fixed_edges = parent_edges + ((4, 5),)
    rank3_edges = parent_edges + ((1, 5), (2, 5))
    rank4_edges = parent_edges + ((1, 5), (2, 5), (3, 5))
    h1_dimensions = {
        "theta_parent": graph_h1_dimension(5, parent_edges),
        "one_parent_extension": graph_h1_dimension(6, fixed_edges),
        "two_parent_extension": graph_h1_dimension(6, rank3_edges),
        "symmetric_three_parent_extension": graph_h1_dimension(6, rank4_edges),
    }

    # Displayed kernel bases.  Old theta cycles are extended by zeros; D12 and
    # D23 compare the two top paths through adjacent middle vertices.
    old_c12_rank3 = np.concatenate([theta.C12, np.zeros(2, dtype=int)]) % MOD
    old_c23_rank3 = np.concatenate([theta.C23, np.zeros(2, dtype=int)]) % MOD
    d12_rank3 = np.array([0, 0, 0, 1, 2, 0, 2, 1], dtype=int)
    basis3 = np.column_stack((old_c12_rank3, old_c23_rank3, d12_rank3))
    incidence3 = unsigned_incidence(6, rank3_edges)
    basis3_kernel_residual = int(np.max((incidence3 @ basis3) % MOD))
    basis3_rank = theta.mod_rank(basis3, MOD)

    old_c12_rank4 = np.concatenate([theta.C12, np.zeros(3, dtype=int)]) % MOD
    old_c23_rank4 = np.concatenate([theta.C23, np.zeros(3, dtype=int)]) % MOD
    d12_rank4 = np.array([0, 0, 0, 1, 2, 0, 2, 1, 0], dtype=int)
    d23_rank4 = np.array([0, 0, 0, 0, 1, 2, 0, 2, 1], dtype=int)
    basis4 = np.column_stack(
        (old_c12_rank4, old_c23_rank4, d12_rank4, d23_rank4)
    )
    incidence4 = unsigned_incidence(6, rank4_edges)
    basis4_kernel_residual = int(np.max((incidence4 @ basis4) % MOD))
    basis4_rank = theta.mod_rank(basis4, MOD)

    # ------------------------------------------------------------------
    # Fixed-rank extension: the cycle coordinates and quotient are unchanged.
    fixed_history_growth = np.eye(9, dtype=complex)
    fixed_boundary_growth = np.eye(3, dtype=complex)
    fixed_naturality_residual = max_abs(
        comparison2 @ fixed_history_growth
        - fixed_boundary_growth @ comparison2
    )

    # ------------------------------------------------------------------
    # One new cycle.  Durable retention Q3=Q2 tensor I3 is a coisometry and
    # gives an exact natural square on the zero-new-cycle growth embedding.
    labels3 = tuple(itertools.product(range(MOD), repeat=3))
    comparison3_retain = np.kron(comparison2, np.eye(3, dtype=complex))
    parent_to_rank3 = coordinate_embedding(
        9,
        labels3,
        lambda parent_index: labels2[parent_index] + (0,),
    )
    boundary_to_rank3 = np.zeros((9, 3), dtype=complex)
    for old_boundary in range(3):
        boundary_to_rank3[3 * old_boundary, old_boundary] = 1.0
    rank3_retain_coisometry = max_abs(
        comparison3_retain @ comparison3_retain.conj().T - np.eye(9)
    )
    rank3_retain_naturality = max_abs(
        comparison3_retain @ parent_to_rank3
        - boundary_to_rank3 @ comparison2
    )

    # Uniform coherent erasure is translation covariant, but its pullback is
    # smaller by 1/sqrt(3); selecting the zero trit is natural, but translating
    # the newborn cycle moves it to an orthogonal sector.
    plus_bra = np.ones((1, 3), dtype=complex) / np.sqrt(3.0)
    zero_bra = np.array([[1.0, 0.0, 0.0]], dtype=complex)
    comparison3_uniform_erase = np.kron(comparison2, plus_bra)
    comparison3_zero_select = np.kron(comparison2, zero_bra)
    uniform_pullback = comparison3_uniform_erase @ parent_to_rank3
    uniform_parent_shrink = float(
        np.linalg.svd(uniform_pullback, compute_uv=False)[0]
        / np.linalg.svd(comparison2, compute_uv=False)[0]
    )
    uniform_naturality_residual = max_abs(uniform_pullback - comparison2)
    zero_naturality_residual = max_abs(
        comparison3_zero_select @ parent_to_rank3 - comparison2
    )
    cycle_shift = np.roll(np.eye(3, dtype=complex), 1, axis=0)
    rank3_cycle_translation = np.kron(np.eye(9), cycle_shift)
    zero_effect = (
        comparison3_zero_select.conj().T @ comparison3_zero_select
    )
    zero_translation_residual = max_abs(
        rank3_cycle_translation.conj().T
        @ zero_effect
        @ rank3_cycle_translation
        - zero_effect
    )
    uniform_effect = (
        comparison3_uniform_erase.conj().T @ comparison3_uniform_erase
    )
    uniform_translation_residual = max_abs(
        rank3_cycle_translation.conj().T
        @ uniform_effect
        @ rank3_cycle_translation
        - uniform_effect
    )

    # ------------------------------------------------------------------
    # Symmetric duplicate top.  Coordinates x=(g,h) use two old theta cycles
    # and two relative-top cycles.  Swapping tops acts as (g,h)->(g,g-h).
    labels4 = tuple(itertools.product(range(MOD), repeat=4))
    top_swap_coordinates = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [1, 0, 2, 0],
        [0, 1, 0, 2],
    ], dtype=int)
    top_swap_history = history_permutation(labels4, top_swap_coordinates)

    comparison4_provenance = np.kron(comparison2, np.eye(9, dtype=complex))
    effect4_provenance = (
        comparison4_provenance.conj().T @ comparison4_provenance
    )
    top_swap_effect = (
        top_swap_history.conj().T
        @ effect4_provenance
        @ top_swap_history
    )
    top_swap_effect_residual = max_abs(top_swap_effect - effect4_provenance)
    top_swap_magnitude_residual = max_abs(
        np.abs(top_swap_effect) - np.abs(effect4_provenance)
    )

    parent_to_rank4 = coordinate_embedding(
        9,
        labels4,
        lambda parent_index: labels2[parent_index] + (0, 0),
    )
    boundary_to_rank4 = np.zeros((27, 3), dtype=complex)
    for old_boundary in range(3):
        boundary_to_rank4[9 * old_boundary, old_boundary] = 1.0
    rank4_provenance_coisometry = max_abs(
        comparison4_provenance @ comparison4_provenance.conj().T
        - np.eye(27)
    )
    rank4_provenance_naturality = max_abs(
        comparison4_provenance @ parent_to_rank4
        - boundary_to_rank4 @ comparison2
    )

    # Exact extension obstruction.  If a top-swap-invariant child effect F is
    # to pull back to the sharp parent projector E, saturation at eigenvalues
    # zero and one forces the embedded range/kernel of E into the range/kernel
    # of F.  Top-swap invariance then requires the two subspaces to stay
    # orthogonal under the swap.  This is equivalent to the following cross
    # block vanishing.  It does not vanish.
    slice_overlap = (
        parent_to_rank4.conj().T
        @ top_swap_history
        @ parent_to_rank4
    )
    sharp_extension_cross_block = max_abs(
        effect2 @ slice_overlap @ (identity9 - effect2)
    )
    sharp_extension_reverse_cross_block = max_abs(
        (identity9 - effect2) @ slice_overlap @ effect2
    )

    # The obvious symmetry repairs confirm the obstruction rather than curing
    # it.  Averaging is positive but fails exact parent pullback.  Taking the
    # invariant support restores a sharp projector at the cost of rank 51 and
    # still fails pullback.
    orbit_sum = effect4_provenance + top_swap_effect
    orbit_average = orbit_sum / 2.0
    orbit_values, orbit_vectors = np.linalg.eigh(orbit_sum)
    occupied = orbit_values > TOL
    orbit_support = (
        orbit_vectors[:, occupied] @ orbit_vectors[:, occupied].conj().T
    )
    orbit_support_rank = int(np.sum(occupied))
    orbit_average_pullback_residual = max_abs(
        parent_to_rank4.conj().T
        @ orbit_average
        @ parent_to_rank4
        - effect2
    )
    orbit_support_pullback_residual = max_abs(
        parent_to_rank4.conj().T
        @ orbit_support
        @ parent_to_rank4
        - effect2
    )

    # Reflection/complex-conjugate orientation has the same obstruction; a
    # doubled orientation ledger cannot repair the top-provenance problem.
    conjugate_cross_block = max_abs(
        effect2.conj() @ slice_overlap @ (identity9 - effect2.conj())
    )

    # Connected-spectator witness.  The duplicate top 5 is attached to the
    # entire middle antichain but can be omitted from both future precursor
    # ideals.  Removing it returns the theta parent.  It is exchanged with top
    # 4 by an unlabeled causet automorphism, so retaining which top came first is
    # provenance, not causal structure.
    precursor_a = (0, 1, 2, 3, 4)
    precursor_b = (0, 1, 2, 3)
    connected_spectator = 5
    spectator_outside_both = (
        connected_spectator not in precursor_a
        and connected_spectator not in precursor_b
    )
    spectator_attached_to_union = any(
        edge[1] == connected_spectator and edge[0] in set(precursor_a) | set(precursor_b)
        for edge in rank4_edges
    )

    checks = {
        "homology_dimensions_are_2_2_3_4": tuple(h1_dimensions.values()) == (2, 2, 3, 4),
        "displayed_cycle_bases_are_exact": (
            basis3_kernel_residual == 0
            and basis3_rank == 3
            and basis4_kernel_residual == 0
            and basis4_rank == 4
        ),
        "fixed_rank_naturality": fixed_naturality_residual < TOL,
        "one_new_cycle_retain_is_coisometric_and_natural": (
            max(rank3_retain_coisometry, rank3_retain_naturality) < TOL
        ),
        "uniform_new_cycle_erasure_is_translation_covariant": uniform_translation_residual < TOL,
        "uniform_new_cycle_erasure_is_not_natural": uniform_naturality_residual > 0.1,
        "zero_cycle_selection_is_natural": zero_naturality_residual < TOL,
        "zero_cycle_selection_breaks_translation_covariance": zero_translation_residual > 0.1,
        "rank4_provenance_quotient_is_coisometric_and_natural": (
            max(rank4_provenance_coisometry, rank4_provenance_naturality) < TOL
        ),
        "rank4_provenance_quotient_fails_top_swap_even_up_to_phase": top_swap_magnitude_residual > 0.1,
        "no_top_swap_invariant_sharp_extension_of_parent_effect": sharp_extension_cross_block > 0.1,
        "orientation_doubling_does_not_remove_obstruction": conjugate_cross_block > 0.1,
        "duplicate_top_is_connected_spectator_witness": (
            spectator_outside_both and spectator_attached_to_union
        ),
    }
    if not all(checks.values()):
        raise AssertionError(
            "multi-horizon gate failed internally: "
            + str([key for key, value in checks.items() if not value])
        )

    result = {
        "experiment": "multi-horizon naturality of the Hesse geometry quotient",
        "causal_cylinders": {
            "h1_dimensions": h1_dimensions,
            "rank3_basis_kernel_residual": basis3_kernel_residual,
            "rank3_basis_rank": basis3_rank,
            "rank4_basis_kernel_residual": basis4_kernel_residual,
            "rank4_basis_rank": basis4_rank,
        },
        "fixed_rank_extension": {
            "naturality_residual": fixed_naturality_residual,
            "decision": "PASS: the Hesse quotient transports unchanged.",
        },
        "one_new_cycle": {
            "retained_boundary_dimension": 9,
            "retain_coisometry_residual": rank3_retain_coisometry,
            "retain_naturality_residual": rank3_retain_naturality,
            "uniform_erase_parent_singular_value_ratio": uniform_parent_shrink,
            "uniform_erase_naturality_residual": uniform_naturality_residual,
            "uniform_erase_translation_residual": uniform_translation_residual,
            "zero_select_naturality_residual": zero_naturality_residual,
            "zero_select_translation_residual": zero_translation_residual,
            "decision": (
                "A newborn independent cycle cannot be immediately erased while "
                "keeping coisometry, exact parent naturality and cycle-translation "
                "covariance. Retaining one trit passes all three."
            ),
        },
        "symmetric_two_top_extension": {
            "history_dimension": 81,
            "provenance_boundary_dimension": 27,
            "provenance_coisometry_residual": rank4_provenance_coisometry,
            "provenance_naturality_residual": rank4_provenance_naturality,
            "top_swap_coordinate_matrix": top_swap_coordinates,
            "top_swap_effect_residual": top_swap_effect_residual,
            "top_swap_magnitude_residual": top_swap_magnitude_residual,
            "sharp_extension_cross_block": sharp_extension_cross_block,
            "sharp_extension_reverse_cross_block": sharp_extension_reverse_cross_block,
            "orbit_average_pullback_residual": orbit_average_pullback_residual,
            "orbit_support_rank": orbit_support_rank,
            "orbit_support_pullback_residual": orbit_support_pullback_residual,
            "conjugate_orientation_cross_block": conjugate_cross_block,
            "decision": (
                "FAIL: exact parent naturality and unlabeled top-swap covariance "
                "are incompatible for the sharp Hesse projector. The obstruction "
                "is independent of a factorized child ansatz."
            ),
        },
        "connected_spectator_witness": {
            "precursor_a": precursor_a,
            "precursor_b": precursor_b,
            "spectator": connected_spectator,
            "outside_both_precursors": spectator_outside_both,
            "causally_attached_to_union": spectator_attached_to_union,
            "interpretation": (
                "The duplicate top is a common connected spectator for this Bell "
                "comparison and is automorphic with the old top. A quotient that "
                "remembers which top was born first is provenance-dependent."
            ),
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "CLEAN: three six-event exact cylinders decide the issue.",
            "observable_well_defined": "CLEAN: naturality pullbacks and automorphism-covariant effects are basis-independent tests.",
            "smuggled_assumption": "FLAG CAUGHT: tensoring the old quotient with new memory distinguishes old from new topology.",
            "algorithm_artifact": "CLEAN: no stochastic growth order is used; the rejecting swap is a causet automorphism.",
            "effect_size": "CLEAN: the sharp-extension cross block is 2/9, not numerical noise.",
            "simplest_alternative": "CLEAN: orbit averaging and the minimal invariant support both fail exact pullback.",
            "falsifiability": "TRIGGERED: the symmetric duplicate-top cylinder rejects the universal sharp quotient.",
        },
        "decision": {
            "fixed_topology_hesse_quotient_survives": True,
            "new_cycle_requires_durable_memory": True,
            "sharp_hesse_quotient_is_universal_across_topology_change": False,
            "bare_orientation_doubling_repairs_it": False,
            "fundamental_claim": (
                "The Hesse quotient is a valid fixed-topology/interface quantum "
                "comparison, but cannot be the universal sharp CST boundary functor."
            ),
            "next_minimal_relaxation": (
                "Replace the sharp coisometric quotient by an unsharp CP comparison "
                "effect and solve the symmetric extension feasibility problem. The "
                "question is whether a nonzero Bargmann invariant survives before "
                "the only natural solution becomes the diagonal/scalar read."
            ),
        },
    }

    output = HERE / "hesse_multihorizon_naturality_gate.json"
    output.write_text(json.dumps(json_ready(result), indent=2), encoding="utf-8")

    print("HESSE MULTI-HORIZON NATURALITY GATE")
    print("H1 dimensions                         :", tuple(h1_dimensions.values()))
    print("fixed-rank naturality                 :", f"{fixed_naturality_residual:.3e}")
    print("new-cycle retained naturality         :", f"{rank3_retain_naturality:.3e}")
    print("uniform erase shrink / defect         :",
          f"{uniform_parent_shrink:.6f} / {uniform_naturality_residual:.6f}")
    print("zero-select translation defect        :", f"{zero_translation_residual:.6f}")
    print("top-swap magnitude defect             :", f"{top_swap_magnitude_residual:.6f}")
    print("sharp-extension obstruction           :", f"{sharp_extension_cross_block:.6f}")
    print("symmetrized support rank / defect     :",
          orbit_support_rank, f"/ {orbit_support_pullback_residual:.6f}")
    print("universal sharp quotient              : REJECTED")
    print("saved", output)


if __name__ == "__main__":
    main()
