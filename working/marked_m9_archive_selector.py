"""Selector audit for the minimal marked-CST channel in the fixed M9 archive.

The public one-link record has ten outcomes: absence, or presence with one of
the nine F_3^2 marks.  The hidden qutrit Weyl archive has only nine operator
directions, because absence and the zero mark both induce the identity.  This
script tests exactly what the archive can therefore select about the geometry
parameter p and the zero-mark parameter theta.
"""

from __future__ import annotations

import json
from itertools import product
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
LABELS = tuple(product(range(MOD), repeat=2))
ZERO = (0, 0)


def max_abs(value):
    return float(np.max(np.abs(value)))


def matrix_rank(matrix, tolerance=1.0e-10):
    return int(np.linalg.matrix_rank(np.asarray(matrix, dtype=float), tol=tolerance))


def weyl_operators():
    omega = np.exp(2j * np.pi / 3.0)
    shift = np.zeros((3, 3), dtype=complex)
    for column in range(3):
        shift[(column + 1) % 3, column] = 1.0
    clock = np.diag((1.0, omega, omega**2))
    return tuple(
        np.linalg.matrix_power(shift, first)
        @ np.linalg.matrix_power(clock, second)
        for first, second in LABELS
    )


WEYL = weyl_operators()
IDENTITY = np.eye(3, dtype=complex)
RHO_STAR = IDENTITY / 3.0


def conditional_mark_weights(theta):
    return np.asarray([
        theta if label == ZERO else (1.0 - theta) / 8.0
        for label in LABELS
    ])


def public_weights(p, theta):
    """Absence followed by the nine presence/mark outcomes."""
    return np.concatenate(([1.0 - p], p * conditional_mark_weights(theta)))


def compressed_archive_weights(p, theta):
    """Nine Weyl weights after merging absence and the zero mark."""
    q = p * (1.0 - theta)
    return np.asarray([
        1.0 - q if label == ZERO else q / 8.0
        for label in LABELS
    ])


def public_kraus(p, theta):
    mark = conditional_mark_weights(theta)
    return (
        np.sqrt(1.0 - p) * IDENTITY,
        *(np.sqrt(p * probability) * operator
          for probability, operator in zip(mark, WEYL)),
    )


def compressed_kraus(p, theta):
    return tuple(
        np.sqrt(probability) * operator
        for probability, operator in zip(compressed_archive_weights(p, theta), WEYL)
    )


def channel(kraus, operator):
    return sum(item @ operator @ item.conj().T for item in kraus)


def superoperator(kraus):
    return sum(np.kron(item.conj(), item) for item in kraus)


def completeness_residual(kraus):
    return max_abs(sum(item.conj().T @ item for item in kraus) - IDENTITY)


def unital_residual(kraus):
    return max_abs(sum(item @ item.conj().T for item in kraus) - IDENTITY)


def sl_2_3():
    matrices = []
    for a, b, c, d in product(range(MOD), repeat=4):
        if (a * d - b * c) % MOD == 1:
            matrices.append(((a, b), (c, d)))
    return tuple(matrices)


def act(matrix, label):
    return (
        (matrix[0][0] * label[0] + matrix[0][1] * label[1]) % MOD,
        (matrix[1][0] * label[0] + matrix[1][1] * label[1]) % MOD,
    )


def covariance_residual(weights):
    index = {label: position for position, label in enumerate(LABELS)}
    return max(
        abs(weights[index[label]] - weights[index[act(matrix, label)]])
        for matrix in sl_2_3()
        for label in LABELS
    )


def weyl_spectrum(kraus):
    eigenvalues = []
    residual = 0.0
    for operator in WEYL:
        image = channel(kraus, operator)
        eigenvalue = np.trace(operator.conj().T @ image) / 3.0
        eigenvalues.append(eigenvalue)
        residual = max(residual, max_abs(image - eigenvalue * operator))
    return tuple(eigenvalues), residual


def spectator_residual(kraus):
    """A local archive channel cannot change a disjoint qutrit marginal."""
    vector = np.zeros(9, dtype=complex)
    vector[0] = 1.0
    vector[4] = np.exp(0.37j)
    vector[8] = np.exp(-0.21j)
    vector /= np.linalg.norm(vector)
    state = np.outer(vector, vector.conj())
    lifted = tuple(np.kron(item, IDENTITY) for item in kraus)
    image = sum(item @ state @ item.conj().T for item in lifted)

    def trace_first(operator):
        tensor = operator.reshape(3, 3, 3, 3)
        return np.einsum("abad->bd", tensor)

    return max_abs(trace_first(image) - trace_first(state))


def projective_residual(weights):
    joint = np.outer(weights, weights)
    return max_abs(np.sum(joint, axis=1) - weights)


def public_jacobian(p, theta):
    dp = np.asarray([-1.0, theta] + [(1.0 - theta) / 8.0] * 8)
    dt = np.asarray([0.0, p] + [-p / 8.0] * 8)
    return np.column_stack((dp, dt))


def archive_jacobian(p, theta):
    dp = np.asarray([-(1.0 - theta)] + [(1.0 - theta) / 8.0] * 8)
    dt = np.asarray([p] + [-p / 8.0] * 8)
    return np.column_stack((dp, dt))


def one_point_audit(p, theta):
    raw = public_kraus(p, theta)
    compressed = compressed_kraus(p, theta)
    spectrum, diagonal_residual = weyl_spectrum(compressed)
    q = p * (1.0 - theta)
    predicted_traceless = 1.0 - 9.0 * q / 8.0
    raw_super = superoperator(raw)
    compressed_super = superoperator(compressed)
    return {
        "p": p,
        "theta": theta,
        "visible_nontrivial_rate_q": q,
        "normalization_residual": abs(float(np.sum(public_weights(p, theta))) - 1.0),
        "cptp_residual": completeness_residual(compressed),
        "unital_residual": unital_residual(compressed),
        "raw_to_M9_compression_residual": max_abs(raw_super - compressed_super),
        "stationary_density_residual": max_abs(channel(compressed, RHO_STAR) - RHO_STAR),
        "SL_2_3_covariance_residual": covariance_residual(compressed_archive_weights(p, theta)),
        "disjoint_spectator_residual": spectator_residual(compressed),
        "two_site_projective_residual": projective_residual(public_weights(p, theta)),
        "weyl_diagonalization_residual": diagonal_residual,
        "identity_eigenvalue_residual": abs(spectrum[0] - 1.0),
        "traceless_eigenvalue_residual": max(
            abs(value - predicted_traceless) for value in spectrum[1:]
        ),
        "traceless_eigenvalue": predicted_traceless,
        "public_parameter_rank": matrix_rank(public_jacobian(p, theta)),
        "hidden_archive_parameter_rank": matrix_rank(archive_jacobian(p, theta)),
    }


def main():
    grid = tuple(
        one_point_audit(p, theta)
        for p in (0.0, 0.2, 0.4, 0.75, 1.0)
        for theta in (0.0, 1.0 / 9.0, 1.0 / 3.0, 0.8, 1.0)
    )
    residual_names = tuple(
        key for key in grid[0]
        if key.endswith("residual")
    )
    maximum_residual = max(
        float(row[name])
        for row in grid
        for name in residual_names
    )

    # Two publicly distinct points with exactly the same hidden archive channel.
    first = (1.0, 1.0 / 3.0)
    second = (0.75, 1.0 / 9.0)
    same_q = first[0] * (1.0 - first[1])
    archive_equivalence = max_abs(
        superoperator(compressed_kraus(*first))
        - superoperator(compressed_kraus(*second))
    )
    public_separation = max_abs(public_weights(*first) - public_weights(*second))

    # Stronger, optional RG condition: the unread link channel is idempotent.
    # Its Weyl spectrum is (1,d,...,d), so idempotence is d(d-1)=0.
    primitive_fixed_q = 8.0 / 9.0
    fixed_curve_samples = tuple(
        (p, 1.0 - primitive_fixed_q / p)
        for p in (8.0 / 9.0, 0.9, 0.95, 1.0)
    )
    fixed_curve_residual = max(
        max_abs(
            superoperator(compressed_kraus(p, theta))
            @ superoperator(compressed_kraus(p, theta))
            - superoperator(compressed_kraus(p, theta))
        )
        for p, theta in fixed_curve_samples
    )
    fixed_curve_rank = max(
        matrix_rank(np.asarray([[1.0 - theta, -p]]))
        for p, theta in fixed_curve_samples
    )

    interior = one_point_audit(0.4, 1.0 / 3.0)
    structural_selector_rank = 0
    result = {
        "experiment": "minimal marked-CST to fixed-M9 archive selector",
        "public_outcomes": "absence plus presence marked by F_3^2",
        "hidden_archive_basis": "nine qutrit Weyl operators",
        "analytic_reduction": {
            "archive_visible_combination": "q = p(1-theta)",
            "compressed_identity_weight": "1-q",
            "each_compressed_nonzero_weight": "q/8",
            "traceless_transfer_eigenvalue": "d = 1-9q/8",
        },
        "structural_gates": {
            "grid_points": len(grid),
            "maximum_residual": maximum_residual,
            "selector_rank_on_p_theta": structural_selector_rank,
            "interior_public_parameter_rank": interior["public_parameter_rank"],
            "interior_hidden_archive_parameter_rank": interior["hidden_archive_parameter_rank"],
            "primitive_for": "q>0; then |d|<1 and I/3 is the unique fixed density",
        },
        "explicit_nonidentifiability_witness": {
            "first_p_theta": first,
            "second_p_theta": second,
            "common_q": same_q,
            "hidden_archive_channel_residual": archive_equivalence,
            "public_distribution_separation": public_separation,
        },
        "optional_strong_RG_idempotence": {
            "condition": "Phi^2=Phi, equivalently d(d-1)=0",
            "nonmixing_branch": "q=0",
            "primitive_branch": "q=8/9",
            "primitive_curve": "p(1-theta)=8/9",
            "feasible_domain": "8/9 <= p <= 1 and theta=1-8/(9p)",
            "selector_rank_on_p_theta": fixed_curve_rank,
            "maximum_curve_residual": fixed_curve_residual,
            "curve_samples": fixed_curve_samples,
            "interpretation": "uniform weights 1/9 on all nine Weyl actions",
            "status": "extra scale-idempotence postulate, not implied by projective gluing",
        },
        "grid": grid,
        "conclusion": (
            "CPTP, covariance, Bell locality, projective gluing, stationarity, "
            "and even primitive mixing do not select p or theta.  The public "
            "record identifies both, but the unread M9 archive has rank one "
            "and sees only p(1-theta).  Strong channel idempotence would select "
            "the rank-one curve p(1-theta)=8/9, but is a new assumption."
        ),
    }

    tolerance = 2.0e-12
    if len(sl_2_3()) != 24:
        raise AssertionError("SL(2,3) enumeration failed")
    if maximum_residual > tolerance:
        raise AssertionError(f"structural archive gate failed: {maximum_residual}")
    if archive_equivalence > tolerance or public_separation < 0.1:
        raise AssertionError("archive nonidentifiability witness failed")
    if interior["public_parameter_rank"] != 2:
        raise AssertionError("the public record should identify p and theta")
    if interior["hidden_archive_parameter_rank"] != 1:
        raise AssertionError("the hidden archive should see one parameter combination")
    if fixed_curve_rank != 1 or fixed_curve_residual > tolerance:
        raise AssertionError("strong idempotence curve audit failed")

    output = HERE / "marked_m9_archive_selector.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== minimal marked-CST / M9 archive selector ===")
    print(f"structural grid/max residual : {len(grid)} / {maximum_residual:.3e}")
    print("selector rank (structural)   : 0")
    print("parameter rank public/archive: 2 / 1")
    print(f"same-q archive residual      : {archive_equivalence:.3e}")
    print(f"same-q public separation     : {public_separation:.6f}")
    print("primitive idempotent curve   : p(1-theta)=8/9")
    print(f"idempotent rank/residual     : {fixed_curve_rank} / {fixed_curve_residual:.3e}")
    print("MARKED M9 SELECTOR AUDIT PASSES")


if __name__ == "__main__":
    main()
