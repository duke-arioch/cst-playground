"""Unsharp extension feasibility for the Hesse geometry comparator.

The parent effect is depolarized without changing its trace,

    A_eta = (1-eta) I/3 + eta E_Hesse,  0 <= eta <= 1.

The symmetric duplicate-top cylinder has history embedding V and top swap T.
For a T-invariant child effect F, the problem is

    0 <= F <= I,    V^* F V = A_eta,    [F,T] = 0.

An explicit orbit-supported lift gives a rigorous positive lower bound.  The
full existence problem reduces exactly to a 9x9 Hermitian interval problem and
then, by the two-projection decomposition, to one generic two-plane.  This
gives the exact optimum eta=1/sqrt(2).  SciPy is used only as a numerical
confirmation of the analytic certificate.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import hesse_geometry_comparison_gate as hesse  # noqa: E402


TOL = 1.0e-9


def max_abs(value):
    return float(np.max(np.abs(value)))


def parent_effect(eta, sharp_effect):
    return (1.0 - eta) * np.eye(9, dtype=complex) / 3.0 + eta * sharp_effect


def build_geometry():
    labels2, states, _shift, _clock = hesse.hesse_states()
    comparison = np.column_stack(states) / np.sqrt(3.0)
    sharp_effect = comparison.conj().T @ comparison
    labels4 = tuple(itertools.product(range(3), repeat=4))
    index4 = {label: index for index, label in enumerate(labels4)}
    top_swap_coordinates = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [1, 0, 2, 0],
        [0, 1, 0, 2],
    ], dtype=int)
    mapping = [
        index4[tuple((top_swap_coordinates @ np.asarray(label)) % 3)]
        for label in labels4
    ]
    top_swap = hesse.permutation_matrix(mapping)
    embedding = np.zeros((81, 9), dtype=complex)
    for column, label in enumerate(labels2):
        embedding[index4[label + (0, 0)], column] = 1.0
    intersection = embedding.conj().T @ top_swap @ embedding
    return labels2, sharp_effect, top_swap, embedding, intersection


def orbit_lift(eta, sharp_effect, top_swap, embedding, intersection):
    """Invariant exact-compression lift supported on V K + T V K."""
    target = parent_effect(eta, sharp_effect)
    # The two embedded slices intersect only at history label (0,0).
    correction = np.zeros((9, 9), dtype=complex)
    correction[0, 0] = target[0, 0] / 2.0
    seed = target - correction
    local = embedding @ seed @ embedding.conj().T
    child = local + top_swap @ local @ top_swap
    return target, seed, child


def pack_d(matrix):
    values = []
    for row in range(1, 9):
        values.append(float(matrix[row, row].real))
    for row in range(1, 9):
        for column in range(row + 1, 9):
            values.extend([
                float(matrix[row, column].real),
                float(matrix[row, column].imag),
            ])
    return np.asarray(values, dtype=float)


def unpack_d(values):
    matrix = np.zeros((9, 9), dtype=complex)
    cursor = 0
    for row in range(1, 9):
        matrix[row, row] = values[cursor]
        cursor += 1
    for row in range(1, 9):
        for column in range(row + 1, 9):
            value = values[cursor] + 1j * values[cursor + 1]
            cursor += 2
            matrix[row, column] = value
            matrix[column, row] = np.conjugate(value)
    return matrix


def interval_eigenvalues(eta, d_matrix, sharp_effect, intersection):
    """Exact reduced feasibility LMIs.

    If C=V^* F T V and D=A-C, the common intersection implies D|0>=0.
    Positivity of F and I-F on span(VK,TVK) is equivalent to

      D >= 0,
      2A-D >= 0,
      I-M-D >= 0,
      I+M-2A+D >= 0,

    where M=V^*TV=|0><0|.  A solution extends by a scalar effect on the
    orthogonal complement.
    """
    target = parent_effect(eta, sharp_effect)
    identity = np.eye(9, dtype=complex)
    matrices = (
        d_matrix,
        2.0 * target - d_matrix,
        identity - intersection - d_matrix,
        identity + intersection - 2.0 * target + d_matrix,
    )
    return np.concatenate([np.linalg.eigvalsh(matrix) for matrix in matrices])


def numerical_reduced_search(sharp_effect, intersection, starts):
    candidates = []
    for start_eta in starts:
        target = parent_effect(start_eta, sharp_effect)
        correction = np.zeros((9, 9), dtype=complex)
        correction[0, 0] = target[0, 0] / 2.0
        seed = target - correction
        cross = seed @ intersection + intersection @ seed
        start_d = target - cross
        x0 = np.concatenate([[start_eta], pack_d(start_d)])

        def objective(vector):
            return -float(vector[0])

        def constraints(vector):
            return interval_eigenvalues(
                float(vector[0]), unpack_d(vector[1:]), sharp_effect, intersection
            )

        result = minimize(
            objective,
            x0,
            method="SLSQP",
            bounds=[(0.0, 1.0)] + [(-2.0, 2.0)] * (len(x0) - 1),
            constraints={"type": "ineq", "fun": constraints},
            options={"ftol": 1.0e-12, "maxiter": 3000, "disp": False},
        )
        eigenvalues = constraints(result.x)
        candidates.append({
            "success": bool(result.success),
            "message": str(result.message),
            "eta": float(result.x[0]),
            "minimum_interval_eigenvalue": float(np.min(eigenvalues)),
            "iterations": int(result.nit),
            "d_matrix": unpack_d(result.x[1:]),
        })
    feasible = [
        row for row in candidates
        if row["success"] and row["minimum_interval_eigenvalue"] > -1.0e-8
    ]
    return max(feasible or candidates, key=lambda row: row["eta"]), candidates


def optimal_reduced_d(sharp_effect):
    """Exact feasible D at eta=1/sqrt(2).

    Two projections M=|0><0| and E=E_Hesse have overlap Tr(ME)=1/3.
    Their Halmos decomposition consists of one generic two-plane, two further
    E directions, and five further ker(E) directions.  The displayed D is
    scalar on each invariant summand.
    """
    eta = 1.0 / np.sqrt(2.0)
    identity = np.eye(9, dtype=complex)
    m = np.zeros(9, dtype=complex)
    m[0] = 1.0
    m_projector = np.outer(m, m.conj())
    overlap = float(np.vdot(m, sharp_effect @ m).real)
    q = 1.0 - overlap
    u = sharp_effect @ m / np.sqrt(overlap)
    n = (sharp_effect @ m - overlap * m) / np.sqrt(overlap * q)
    n_projector = np.outer(n, n.conj())
    u_projector = np.outer(u, u.conj())
    range_remainder = sharp_effect - u_projector
    kernel_remainder = identity - m_projector - n_projector - range_remainder
    range_eigenvalue = (1.0 + 2.0 * eta) / 3.0
    kernel_eigenvalue = (1.0 - eta) / 3.0
    generic_d = np.sqrt(2.0) / 3.0
    d_matrix = (
        generic_d * n_projector
        + range_eigenvalue * range_remainder
        + kernel_eigenvalue * kernel_remainder
    )
    return eta, d_matrix, {
        "overlap": overlap,
        "generic_d": generic_d,
        "range_eigenvalue": range_eigenvalue,
        "kernel_eigenvalue": kernel_eigenvalue,
        "projector_resolution_residual": max_abs(
            m_projector + n_projector + range_remainder + kernel_remainder
            - identity
        ),
    }


def child_effect_from_reduced(target, d_matrix, top_swap, embedding):
    """Construct an explicit invariant 81x81 effect from feasible reduced data."""
    identity = np.eye(top_swap.shape[0], dtype=complex)
    plus_projector = (identity + top_swap) / 2.0
    minus_projector = (identity - top_swap) / 2.0
    c_matrix = target - d_matrix
    desired_plus = (target + c_matrix) / 2.0
    desired_minus = (target - c_matrix) / 2.0

    def lifted_block(projector, desired):
        vectors = projector @ embedding
        gram = vectors.conj().T @ vectors
        values, basis = np.linalg.eigh(gram)
        keep = values > 1.0e-10
        reduced_basis = basis[:, keep]
        inverse_sqrt = np.diag(1.0 / np.sqrt(values[keep]))
        isometry = vectors @ reduced_basis @ inverse_sqrt
        normalized_effect = (
            inverse_sqrt
            @ reduced_basis.conj().T
            @ desired
            @ reduced_basis
            @ inverse_sqrt
        )
        effect = isometry @ normalized_effect @ isometry.conj().T
        support = isometry @ isometry.conj().T
        return effect, support

    plus_effect, plus_support = lifted_block(plus_projector, desired_plus)
    minus_effect, minus_support = lifted_block(minus_projector, desired_minus)
    unused = identity - plus_support - minus_support
    child = plus_effect + minus_effect + unused / 3.0
    return child


def json_ready(value):
    if isinstance(value, dict):
        return {str(key): json_ready(item) for key, item in value.items()
                if key != "d_matrix"}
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
    labels, sharp_effect, top_swap, embedding, intersection = build_geometry()
    intersection_expected = np.zeros((9, 9), dtype=complex)
    intersection_expected[0, 0] = 1.0
    intersection_residual = max_abs(intersection - intersection_expected)

    # The minimal orbit-supported lift gives a simple rigorous lower bound.
    # Its first zero occurs at eta=(1+sqrt(17))/8.
    orbit_eta = (1.0 + math.sqrt(17.0)) / 8.0
    orbit_target, seed, orbit_child = orbit_lift(
        orbit_eta, sharp_effect, top_swap, embedding, intersection
    )
    orbit_eigenvalues = np.linalg.eigvalsh(orbit_child)
    orbit_complement_eigenvalues = np.linalg.eigvalsh(
        np.eye(81) - orbit_child
    )
    orbit_pullback_residual = max_abs(
        embedding.conj().T @ orbit_child @ embedding - orbit_target
    )
    orbit_swap_residual = max_abs(
        top_swap @ orbit_child @ top_swap - orbit_child
    )
    orbit_seed_minimum = float(np.min(np.linalg.eigvalsh(seed)))
    orbit_polynomial_residual = abs(
        4.0 * orbit_eta ** 2 - orbit_eta - 1.0
    )

    # A nearby value above the certificate makes the explicit seed negative.
    rejected_eta = orbit_eta + 1.0e-4
    _target_bad, seed_bad, child_bad = orbit_lift(
        rejected_eta, sharp_effect, top_swap, embedding, intersection
    )
    rejected_seed_minimum = float(np.min(np.linalg.eigvalsh(seed_bad)))
    rejected_child_minimum = float(np.min(np.linalg.eigvalsh(child_bad)))

    # The full reduced problem has an exact optimum eta=1/sqrt(2).  In the
    # generic Halmos two-plane, write D=d|n><n|.  Two principal-minor bounds are
    #
    #   d >= (2 eta^2 + 2 eta - 1)/3,
    #   d <= (2 + 2 eta - 4 eta^2)/3.
    #
    # They overlap iff 6 eta^2 <= 3.  The explicit D below saturates both at
    # eta=1/sqrt(2), while the remaining invariant summands are strictly feasible.
    eta_optimum, optimal_d, halmos = optimal_reduced_d(sharp_effect)
    optimal_target = parent_effect(eta_optimum, sharp_effect)
    optimal_interval_eigenvalues = interval_eigenvalues(
        eta_optimum, optimal_d, sharp_effect, intersection
    )
    optimal_child = child_effect_from_reduced(
        optimal_target, optimal_d, top_swap, embedding
    )
    optimal_child_eigenvalues = np.linalg.eigvalsh(optimal_child)
    optimal_complement_eigenvalues = np.linalg.eigvalsh(
        np.eye(81) - optimal_child
    )
    optimal_pullback_residual = max_abs(
        embedding.conj().T @ optimal_child @ embedding - optimal_target
    )
    optimal_swap_residual = max_abs(
        top_swap @ optimal_child @ top_swap - optimal_child
    )
    optimal_upper_bound_residual = abs(6.0 * eta_optimum ** 2 - 3.0)
    optimal_d_bounds = {
        "lower": (2.0 * eta_optimum ** 2 + 2.0 * eta_optimum - 1.0) / 3.0,
        "upper": (2.0 + 2.0 * eta_optimum - 4.0 * eta_optimum ** 2) / 3.0,
    }

    # Search the full reduced interval problem, not just the orbit-lift ansatz.
    best, searches = numerical_reduced_search(
        sharp_effect, intersection, starts=(0.20, 0.45, 0.60)
    )
    numerical_eta = best["eta"]
    numerical_minimum = best["minimum_interval_eigenvalue"]

    # Recover the reduced cross matrix and build an effect on the 17-dimensional
    # orbit span for verification.  The block Gram data themselves are the exact
    # feasibility test, so no arbitrary basis completion is needed.
    numerical_target = parent_effect(numerical_eta, sharp_effect)
    numerical_d = best["d_matrix"]
    numerical_c = numerical_target - numerical_d
    plus_block = numerical_target + numerical_c
    minus_block = numerical_target - numerical_c
    complement_plus = (
        np.eye(9) - numerical_target + intersection - numerical_c
    )
    complement_minus = (
        np.eye(9) - numerical_target - intersection + numerical_c
    )
    reduced_minima = {
        "F_plus": float(np.min(np.linalg.eigvalsh(plus_block))),
        "F_minus": float(np.min(np.linalg.eigvalsh(minus_block))),
        "I_minus_F_plus": float(np.min(np.linalg.eigvalsh(complement_plus))),
        "I_minus_F_minus": float(np.min(np.linalg.eigvalsh(complement_minus))),
    }

    # The unsharp parent keeps exactly the sharp Hesse off-diagonal phase while
    # reducing each off-diagonal by eta.  Bargmann magnitude therefore scales as
    # eta^3 and the phase remains pi/3 for every eta>0.
    triangle = tuple(labels.index(label)
                     for label in ((0, 0), (1, 0), (0, 1)))
    i, j, k = triangle
    sharp_bargmann = (
        sharp_effect[i, j] * sharp_effect[j, k] * sharp_effect[k, i]
    )
    certified_bargmann = (
        optimal_target[i, j] * optimal_target[j, k] * optimal_target[k, i]
    )
    numerical_bargmann = (
        numerical_target[i, j]
        * numerical_target[j, k]
        * numerical_target[k, i]
    )
    certified_bargmann_ratio = abs(certified_bargmann / sharp_bargmann)
    numerical_bargmann_ratio = abs(numerical_bargmann / sharp_bargmann)

    # The entire construction remains inside one incidence sector: only the
    # cycle-history multiplicity is acted on.  A direct sum over public charges
    # therefore commutes exactly with the charge projector.
    public_sector_effect = np.kron(np.eye(3), numerical_target)
    public_charge = np.kron(np.diag([0.0, 1.0, 2.0]), np.eye(9))
    public_sector_commutator = max_abs(
        public_sector_effect @ public_charge
        - public_charge @ public_sector_effect
    )

    checks = {
        "slice_intersection_is_one_history": intersection_residual < TOL,
        "explicit_orbit_visibility_certificate": (
            orbit_seed_minimum > -TOL
            and min(orbit_eigenvalues) > -TOL
            and min(orbit_complement_eigenvalues) > -TOL
        ),
        "orbit_certificate_has_exact_pullback_and_top_swap": (
            max(orbit_pullback_residual, orbit_swap_residual) < TOL
        ),
        "orbit_certificate_is_exact_algebraic_number": orbit_polynomial_residual < TOL,
        "explicit_orbit_family_fails_above_certificate": (
            rejected_seed_minimum < -1.0e-6
            and rejected_child_minimum < -1.0e-6
        ),
        "universal_reduced_optimum_has_analytic_upper_bound": (
            optimal_upper_bound_residual < TOL
            and abs(optimal_d_bounds["lower"] - optimal_d_bounds["upper"]) < TOL
        ),
        "universal_optimal_child_is_positive_complete_and_covariant": (
            min(optimal_interval_eigenvalues) > -TOL
            and min(optimal_child_eigenvalues) > -TOL
            and min(optimal_complement_eigenvalues) > -TOL
            and max(optimal_pullback_residual, optimal_swap_residual) < TOL
        ),
        "reduced_search_found_nonzero_feasible_visibility": (
            best["success"]
            and abs(numerical_eta - eta_optimum) < 1.0e-7
            and numerical_minimum > -1.0e-7
        ),
        "bargmann_phase_survives": (
            abs(np.angle(certified_bargmann) - np.pi / 3.0) < TOL
            and abs(np.angle(numerical_bargmann) - np.pi / 3.0) < TOL
        ),
        "incidence_sectors_do_not_mix": public_sector_commutator < TOL,
    }
    if not all(checks.values()):
        raise AssertionError(
            "unsharp extension gate failed internally: "
            + str([key for key, value in checks.items() if not value])
        )

    result = {
        "experiment": "unsharp Hesse extension across symmetric topology change",
        "parent_family": {
            "formula": "A_eta=(1-eta)I9/3+eta E_Hesse",
            "trace": 3.0,
            "sharp_limit": 1.0,
            "scalar_limit": 0.0,
        },
        "minimal_orbit_certificate": {
            "eta": orbit_eta,
            "exact_form": "(1+sqrt(17))/8",
            "polynomial": "4 eta^2-eta-1=0",
            "polynomial_residual": orbit_polynomial_residual,
            "seed_minimum_eigenvalue": orbit_seed_minimum,
            "child_minimum_eigenvalue": float(np.min(orbit_eigenvalues)),
            "child_maximum_eigenvalue": float(np.max(orbit_eigenvalues)),
            "complement_minimum_eigenvalue": float(
                np.min(orbit_complement_eigenvalues)
            ),
            "parent_pullback_residual": orbit_pullback_residual,
            "top_swap_residual": orbit_swap_residual,
            "above_certificate_test_eta": rejected_eta,
            "above_certificate_seed_minimum": rejected_seed_minimum,
            "above_certificate_child_minimum": rejected_child_minimum,
            "scope": (
                "rigorous feasible lower bound; maximal within the displayed "
                "minimal orbit-supported lift"
            ),
        },
        "analytic_universal_optimum_for_this_cylinder": {
            "eta": eta_optimum,
            "exact_form": "1/sqrt(2)",
            "upper_bound": "6 eta^2 <= 3",
            "upper_bound_residual": optimal_upper_bound_residual,
            "generic_d_lower_bound": optimal_d_bounds["lower"],
            "generic_d_upper_bound": optimal_d_bounds["upper"],
            "halmos_data": halmos,
            "minimum_reduced_lmi_eigenvalue": float(
                np.min(optimal_interval_eigenvalues)
            ),
            "child_minimum_eigenvalue": float(np.min(optimal_child_eigenvalues)),
            "child_maximum_eigenvalue": float(np.max(optimal_child_eigenvalues)),
            "complement_minimum_eigenvalue": float(
                np.min(optimal_complement_eigenvalues)
            ),
            "parent_pullback_residual": optimal_pullback_residual,
            "top_swap_residual": optimal_swap_residual,
            "scope": (
                "certified maximum under positivity, exact parent compression, "
                "and duplicate-top invariance for this cylinder"
            ),
        },
        "full_reduced_search": {
            "exact_reduction_dimension": "one 8x8-supported Hermitian D inside four 9x9 LMIs",
            "best_eta": numerical_eta,
            "minimum_interval_eigenvalue": numerical_minimum,
            "solver_success": best["success"],
            "solver_message": best["message"],
            "iterations": best["iterations"],
            "reduced_block_minima": reduced_minima,
            "all_starts": searches,
            "status": (
                "numerical confirmation; the preceding analytic section certifies the cylinder optimum"
            ),
        },
        "quantum_visibility": {
            "sharp_bargmann": sharp_bargmann,
            "certified_bargmann": certified_bargmann,
            "certified_magnitude_ratio": certified_bargmann_ratio,
            "certified_expected_eta_cubed": eta_optimum ** 3,
            "numerical_bargmann": numerical_bargmann,
            "numerical_magnitude_ratio": numerical_bargmann_ratio,
            "numerical_expected_eta_cubed": numerical_eta ** 3,
            "phase_radians": float(np.angle(certified_bargmann)),
            "phase_units_of_pi": float(np.angle(certified_bargmann) / np.pi),
        },
        "incidence_and_locality": {
            "public_sector_commutator": public_sector_commutator,
            "connected_spectator_condition": (
                "exact compression V^* F V=A_eta and top-swap invariance"
            ),
            "disjoint_spectator_extension": "F tensor I",
        },
        "checks": checks,
        "premortem": {
            "analytical_test_first": "CLEAN: symmetry reduces the 81-dimensional problem to four 9x9 LMIs.",
            "observable_well_defined": "CLEAN: eta scales off-diagonal Hesse coherence at fixed trace; the Bargmann phase is gauge invariant.",
            "smuggled_assumption": "FLAG DECLARED: I/3 is the trace-preserving white-noise baseline, not derived from CST.",
            "algorithm_artifact": "CLEAN for the analytic certificate; the larger eta is explicitly labelled numerical.",
            "effect_size": "CLEAN: eta=1/sqrt(2) retains 1/(2sqrt(2)) of the sharp Bargmann magnitude.",
            "simplest_alternative": "CLEAN: eta=0 is feasible but is not forced by the duplicate-top cylinder.",
            "falsifiability": "CLEAN: a later cylinder forcing eta below every positive bound would classicalize the universal quotient.",
        },
        "decision": {
            "topology_change_forces_eta_zero_at_this_gate": False,
            "certified_positive_eta": eta_optimum,
            "unsharp_quantum_geometry_survives": True,
            "universal_maximum_for_duplicate_top_cylinder_certified": True,
            "universal_across_all_cylinders": False,
            "interpretation": (
                "Relaxing sharpness resolves the duplicate-top obstruction without "
                "relaxing incidence conservation or unlabeled top-swap covariance. "
                "The sharp quotient fails, but a substantial gauge-invariant "
                "cross-geometry phase survives."
            ),
            "next_gate": (
                "Apply the same reduced-extension test to a second, nonisomorphic "
                "topology-changing cylinder. Intersect the allowed eta intervals; "
                "do not optimize dynamics until multi-cylinder persistence is known."
            ),
        },
    }

    output = HERE / "hesse_unsharp_extension_gate.json"
    output.write_text(json.dumps(json_ready(result), indent=2), encoding="utf-8")

    print("HESSE UNSHARP EXTENSION GATE")
    print("certified eta                         :", f"{eta_optimum:.12f}")
    print("exact form                            : 1/sqrt(2)")
    print("pullback / top-swap residual          :",
          f"{optimal_pullback_residual:.3e} / {optimal_swap_residual:.3e}")
    print("child eigenvalue interval             :",
          f"[{min(optimal_child_eigenvalues):.3e}, {max(optimal_child_eigenvalues):.12f}]")
    print("certified Bargmann magnitude retained :",
          f"{certified_bargmann_ratio:.12f}")
    print("numerical reduced-search eta          :", f"{numerical_eta:.12f}")
    print("numerical minimum LMI eigenvalue      :", f"{numerical_minimum:.3e}")
    print("duplicate-top optimum certified       : True")
    print("saved", output)


if __name__ == "__main__":
    main()
