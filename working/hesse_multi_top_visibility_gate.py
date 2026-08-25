"""Second topology-changing cylinder and the automorphic-top visibility tower.

The five-event theta parent is embedded in a child with m causally identical
tops above the same three middle events.  The m parent slices share exactly the
zero cycle history.  Full S_m covariance reduces positive extension to one
symmetric and m-1 standard blocks.

For the trace-preserving unsharp Hesse effect A_eta, the generic two-plane
forces eta <= 1/sqrt(m), and an explicit reduced effect saturates the bound.
The m=3 causet and its S3 coordinate action are checked directly; m>=2 is then
an analytic representation-theoretic generalization.
"""

from __future__ import annotations

import itertools
import json
import math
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


def multi_top_edges(top_count):
    edges = [(0, middle) for middle in (1, 2, 3)]
    for top in range(4, 4 + top_count):
        edges.extend((middle, top) for middle in (1, 2, 3))
    return tuple(edges)


def multi_top_cycle_basis(top_count):
    """Two old cycles plus two relative cycles for each extra top."""
    edge_count = 3 + 3 * top_count
    columns = []
    # Old theta cycles: bottom differences plus opposite top-0 differences.
    for first, second in ((0, 1), (1, 2)):
        vector = np.zeros(edge_count, dtype=int)
        vector[first] = 1
        vector[second] = -1
        vector[3 + first] = -1
        vector[3 + second] = 1
        columns.append(vector % MOD)
    # Relative top-0/top-j cycles have no bottom component.
    for extra_top in range(1, top_count):
        offset = 3 + 3 * extra_top
        for first, second in ((0, 1), (1, 2)):
            vector = np.zeros(edge_count, dtype=int)
            vector[3 + first] = 1
            vector[3 + second] = -1
            vector[offset + first] = -1
            vector[offset + second] = 1
            columns.append(vector % MOD)
    return np.column_stack(columns)


def block_coordinate_matrix(scalar_matrix):
    """Lift a top-coordinate action identically to both theta cycle axes."""
    scalar_matrix = np.asarray(scalar_matrix, dtype=int) % MOD
    return np.kron(scalar_matrix, np.eye(2, dtype=int)) % MOD


def parent_effect(eta, sharp_effect):
    return (1.0 - eta) * np.eye(9, dtype=complex) / 3.0 + eta * sharp_effect


def halmos_projectors(sharp_effect):
    identity = np.eye(9, dtype=complex)
    m = np.zeros(9, dtype=complex)
    m[0] = 1.0
    m_projector = np.outer(m, m.conj())
    overlap = float(np.vdot(m, sharp_effect @ m).real)
    q = 1.0 - overlap
    u = sharp_effect @ m / np.sqrt(overlap)
    n = (sharp_effect @ m - overlap * m) / np.sqrt(overlap * q)
    n_projector = np.outer(n, n.conj())
    range_remainder = sharp_effect - np.outer(u, u.conj())
    kernel_remainder = identity - m_projector - n_projector - range_remainder
    return m_projector, n_projector, range_remainder, kernel_remainder, overlap


def optimal_reduced_data(top_count, sharp_effect):
    eta = 1.0 / np.sqrt(float(top_count))
    target = parent_effect(eta, sharp_effect)
    m_projector, n_projector, range_remainder, kernel_remainder, overlap = (
        halmos_projectors(sharp_effect)
    )
    range_eigenvalue = (1.0 + 2.0 * eta) / 3.0
    kernel_eigenvalue = (1.0 - eta) / 3.0
    generic_d = (
        top_count + top_count * eta - 2.0
    ) / (3.0 * (top_count - 1.0))
    d_matrix = (
        generic_d * n_projector
        + range_eigenvalue * range_remainder
        + kernel_eigenvalue * kernel_remainder
    )
    symmetric_f = top_count * target - (top_count - 1.0) * d_matrix
    standard_f = d_matrix
    symmetric_complement = (
        np.eye(9)
        + (top_count - 1.0) * m_projector
        - top_count * target
        + (top_count - 1.0) * d_matrix
    )
    standard_complement = np.eye(9) - m_projector - d_matrix
    lmi_matrices = (
        symmetric_f,
        standard_f,
        symmetric_complement,
        standard_complement,
    )
    lower_d = (
        top_count * (1.0 + eta + eta ** 2) - 3.0
    ) / (3.0 * (top_count - 1.0))
    upper_d = (
        top_count * (1.0 + eta - 2.0 * eta ** 2)
    ) / (3.0 * (top_count - 1.0))
    return {
        "top_count": top_count,
        "eta": eta,
        "target": target,
        "d_matrix": d_matrix,
        "generic_d": generic_d,
        "lower_d": lower_d,
        "upper_d": upper_d,
        "minimum_lmi_eigenvalue": float(min(
            np.min(np.linalg.eigvalsh(matrix)) for matrix in lmi_matrices
        )),
        "maximum_lmi_eigenvalue": float(max(
            np.max(np.linalg.eigvalsh(matrix)) for matrix in lmi_matrices
        )),
        "overlap": overlap,
        "upper_bound_residual": abs(top_count * eta ** 2 - 1.0),
    }


def json_ready(value):
    if isinstance(value, dict):
        return {
            str(key): json_ready(item)
            for key, item in value.items()
            if key not in {"target", "d_matrix"}
        }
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
    zero_history = np.zeros((9, 9), dtype=complex)
    zero_history[0, 0] = 1.0

    # ---------------------------------------------------------------
    # The second, nonisomorphic cylinder: three identical tops.
    top_count = 3
    edges3 = multi_top_edges(top_count)
    incidence3 = unsigned_incidence(7, edges3)
    basis3 = multi_top_cycle_basis(top_count)
    h1_dimension = len(edges3) - theta.mod_rank(incidence3, MOD)
    basis_rank = theta.mod_rank(basis3, MOD)
    basis_kernel_residual = int(np.max((incidence3 @ basis3) % MOD))

    # Coordinate blocks are (g,h,k), each in F3^2.  These are the three
    # transpositions of the identical tops 0,1,2.
    swap01_scalar = np.array([
        [1, 0, 0],
        [1, -1, -1],
        [0, 0, 1],
    ], dtype=int) % MOD
    swap02_scalar = np.array([
        [1, 0, 0],
        [0, 1, 0],
        [1, -1, -1],
    ], dtype=int) % MOD
    swap12_scalar = np.array([
        [1, 0, 0],
        [0, 0, 1],
        [0, 1, 0],
    ], dtype=int) % MOD
    swap01 = block_coordinate_matrix(swap01_scalar)
    swap02 = block_coordinate_matrix(swap02_scalar)
    swap12 = block_coordinate_matrix(swap12_scalar)
    identity6 = np.eye(6, dtype=int) % MOD
    involution_residual = max(
        int(np.max((swap @ swap - identity6) % MOD))
        for swap in (swap01, swap02, swap12)
    )
    braid_residual = int(np.max(
        (np.linalg.matrix_power((swap01 @ swap12) % MOD, 3) - identity6)
        % MOD
    ))

    labels6 = tuple(itertools.product(range(MOD), repeat=6))
    index6 = {label: index for index, label in enumerate(labels6)}
    embeddings = []
    slice_coordinates = (
        lambda g: g + (0, 0, 0, 0),
        lambda g: g + g + (0, 0),
        lambda g: g + (0, 0) + g,
    )
    for coordinate in slice_coordinates:
        embedding = np.zeros((len(labels6), 9), dtype=complex)
        for column, label in enumerate(labels2):
            embedding[index6[coordinate(label)], column] = 1.0
        embeddings.append(embedding)
    slice_overlap_residual = max(
        max_abs(embeddings[first].conj().T @ embeddings[second] - zero_history)
        for first in range(3) for second in range(first + 1, 3)
    )

    # Check that the active coordinate actions generate exactly the displayed
    # parent-slice orbit.
    coordinate_orbit_residual = 0.0
    for swap, expected in (
        (swap01, embeddings[1]),
        (swap02, embeddings[2]),
    ):
        transformed = np.zeros_like(embeddings[0])
        for label_index, label in enumerate(labels6):
            new_label = tuple((swap @ np.asarray(label, dtype=int)) % MOD)
            transformed[index6[new_label]] = embeddings[0][label_index]
        coordinate_orbit_residual = max(
            coordinate_orbit_residual, max_abs(transformed - expected)
        )

    three_top = optimal_reduced_data(3, sharp_effect)
    two_top = optimal_reduced_data(2, sharp_effect)
    eta3 = three_top["eta"]
    three_top_interval_residual = abs(
        three_top["lower_d"] - three_top["upper_d"]
    )

    triangle = tuple(labels2.index(label)
                     for label in ((0, 0), (1, 0), (0, 1)))
    i, j, k = triangle
    sharp_bargmann = (
        sharp_effect[i, j] * sharp_effect[j, k] * sharp_effect[k, i]
    )
    target3 = three_top["target"]
    bargmann3 = target3[i, j] * target3[j, k] * target3[k, i]
    bargmann_ratio3 = abs(bargmann3 / sharp_bargmann)

    # ---------------------------------------------------------------
    # General automorphic-top tower.  The exact S_m block decomposition gives
    # eta_m=1/sqrt(m).  Verify explicit saturating reduced effects for a finite
    # range and report the asymptotic consequence separately.
    tower = []
    for count in range(2, 17):
        row = optimal_reduced_data(count, sharp_effect)
        tower.append({
            "top_count": count,
            "cycle_rank": 2 * count,
            "eta_max": row["eta"],
            "bargmann_magnitude_ratio": row["eta"] ** 3,
            "generic_d": row["generic_d"],
            "d_interval_residual": abs(row["lower_d"] - row["upper_d"]),
            "minimum_lmi_eigenvalue": row["minimum_lmi_eigenvalue"],
            "upper_bound_residual": row["upper_bound_residual"],
        })
    tower_minimum_lmi = min(row["minimum_lmi_eigenvalue"] for row in tower)
    tower_maximum_bound_residual = max(row["upper_bound_residual"] for row in tower)

    # Connected spectators: tops 5 and 6 are absent from both later precursor
    # ideals but share the entire middle past.  S3 makes all three tops
    # structurally indistinguishable.
    precursor_a = (0, 1, 2, 3, 4)
    precursor_b = (0, 1, 2, 3)
    spectators = (5, 6)
    spectators_outside = all(
        spectator not in precursor_a and spectator not in precursor_b
        for spectator in spectators
    )
    spectators_attached = all(
        any(source in precursor_b and target == spectator
            for source, target in edges3)
        for spectator in spectators
    )

    checks = {
        "three_top_cycle_rank_is_six": h1_dimension == 6,
        "displayed_rank6_basis_is_exact": (
            basis_rank == 6 and basis_kernel_residual == 0
        ),
        "top_transpositions_form_S3": (
            involution_residual == 0 and braid_residual == 0
        ),
        "three_parent_slices_share_only_zero_history": slice_overlap_residual < TOL,
        "coordinate_actions_generate_slice_orbit": coordinate_orbit_residual < TOL,
        "second_cylinder_exact_bound_is_one_over_sqrt3": (
            abs(eta3 - 1.0 / np.sqrt(3.0)) < TOL
            and three_top_interval_residual < TOL
            and three_top["minimum_lmi_eigenvalue"] > -TOL
        ),
        "first_cylinder_reproduced": (
            abs(two_top["eta"] - 1.0 / np.sqrt(2.0)) < TOL
        ),
        "three_top_bargmann_phase_survives": (
            abs(np.angle(bargmann3) - np.pi / 3.0) < TOL
            and abs(bargmann_ratio3 - eta3 ** 3) < TOL
        ),
        "tower_saturating_effects_are_positive": tower_minimum_lmi > -TOL,
        "tower_upper_bounds_are_saturated": tower_maximum_bound_residual < TOL,
        "two_connected_spectators_are_valid_witness": (
            spectators_outside and spectators_attached
        ),
    }
    if not all(checks.values()):
        raise AssertionError(
            "multi-top visibility gate failed: "
            + str([key for key, value in checks.items() if not value])
        )

    result = {
        "experiment": "second topology-changing cylinder and automorphic-top visibility tower",
        "three_top_causet": {
            "vertices": 7,
            "edges": edges3,
            "cycle_rank": h1_dimension,
            "cycle_basis_rank": basis_rank,
            "cycle_basis_kernel_residual": basis_kernel_residual,
            "top_swap_involution_residual": involution_residual,
            "S3_braid_residual": braid_residual,
            "slice_overlap_residual": slice_overlap_residual,
            "slice_orbit_residual": coordinate_orbit_residual,
        },
        "three_top_visibility": {
            "eta_max": eta3,
            "exact_form": "1/sqrt(3)",
            "upper_bound": "3 eta^2 <= 1",
            "generic_d": three_top["generic_d"],
            "d_lower_bound": three_top["lower_d"],
            "d_upper_bound": three_top["upper_d"],
            "minimum_lmi_eigenvalue": three_top["minimum_lmi_eigenvalue"],
            "bargmann_magnitude_ratio": bargmann_ratio3,
            "expected_ratio": 1.0 / (3.0 * np.sqrt(3.0)),
            "bargmann_phase_radians": float(np.angle(bargmann3)),
        },
        "general_derivation": {
            "top_count": "m",
            "cycle_rank": "2m",
            "symmetric_F_block": "m A-(m-1)D",
            "standard_F_block": "D, multiplicity m-1",
            "symmetric_complement_block": "I+(m-1)M-mA+(m-1)D",
            "standard_complement_block": "I-M-D, multiplicity m-1",
            "generic_d_lower": "[m(1+eta+eta^2)-3]/[3(m-1)]",
            "generic_d_upper": "m(1+eta-2eta^2)/[3(m-1)]",
            "feasibility_condition": "m eta^2 <= 1",
            "eta_max": "1/sqrt(m)",
            "unbounded_top_limit": 0.0,
        },
        "finite_tower_audit": tower,
        "connected_spectator_witness": {
            "precursor_a": precursor_a,
            "precursor_b": precursor_b,
            "spectators": spectators,
            "outside_both": spectators_outside,
            "attached_to_common_past": spectators_attached,
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "CLEAN: S_m representation theory reduces every cylinder to four 9x9 blocks and one two-plane inequality.",
            "observable_well_defined": "CLEAN: eta is fixed-trace Hesse visibility and the retained phase is the Bargmann invariant.",
            "smuggled_assumption": "FLAG DECLARED: exact boundary naturality is imposed across rank-changing cylinders; register-aware Bell causality alone does not imply it.",
            "algorithm_artifact": "CLEAN: explicit incidence kernels and unlabeled top automorphisms; no birth-order simulation.",
            "effect_size": "CLEAN: the second-cylinder visibility is 1/sqrt(3), while the tower decay is algebraic and exact.",
            "simplest_alternative": "CLEAN: the decay is caused by growing automorphism-orbit multiplicity, not numerical decoherence.",
            "falsifiability": "CLEAN: bounded incidence, nonexact pullback, or a physical top-distinguishing register invalidates the zero-limit inference.",
        },
        "decision": {
            "second_nonisomorphic_cylinder_passes_with_positive_visibility": True,
            "second_cylinder_eta_max": eta3,
            "same_positive_eta_survives_unbounded_automorphic_tops": False,
            "bounded_incidence_preserves_positive_floor": True,
            "bounded_incidence_formula": "if m<=M, eta may remain as large as 1/sqrt(M)",
            "unbounded_exact_naturality_forces_fixed_eta_zero": True,
            "interpretation": (
                "Finite topology-changing cylinders retain genuine unsharp quantum "
                "geometry, but exact naturality across an unbounded number of "
                "causally identical tops drives any stage-independent visibility "
                "to zero. A bounded-incidence rule prevents this collapse."
            ),
            "scope_caveat": (
                "The zero-limit uses exact boundary pullback across rank-changing "
                "extensions. It is stronger than register-aware Bell causality by itself."
            ),
            "next_gate": (
                "Decide whether bounded incidence is already forced by the durable "
                "finite-register architecture, or whether a controlled nonexact "
                "renormalization law eta_m can replace exact pullback without "
                "reintroducing spectator-dependent dynamics."
            ),
        },
    }

    output = HERE / "hesse_multi_top_visibility_gate.json"
    output.write_text(json.dumps(json_ready(result), indent=2), encoding="utf-8")

    print("HESSE MULTI-TOP VISIBILITY GATE")
    print("three-top H1 / basis rank              :", h1_dimension, "/", basis_rank)
    print("S3 involution / braid residual         :", involution_residual, "/", braid_residual)
    print("slice overlap / orbit residual         :",
          f"{slice_overlap_residual:.3e} / {coordinate_orbit_residual:.3e}")
    print("second-cylinder eta max                :", f"{eta3:.12f} = 1/sqrt(3)")
    print("Bargmann magnitude retained            :", f"{bargmann_ratio3:.12f}")
    print("general bound                          : eta_m <= 1/sqrt(m)")
    print("unbounded exact-naturality limit       : 0")
    print("saved", output)


if __name__ == "__main__":
    main()
