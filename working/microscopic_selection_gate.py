"""Can local equilibrium or bare order reversal select the qutrit instrument?

The physical coupling domain is the tetrahedron z=(p,q,r,s).  This audit
separates three increasingly strong candidate principles:

1. unitality and Hilbert--Schmidt detailed balance of the unread channel;
2. equality of the two fine causal orders without a coherent interchanger;
3. exact canonical RG self-similarity.

It also computes the Kraus commutant, which diagnoses whether the local system
retains a nontrivial observable algebra instead of transferring the complete
qutrit to the coherent archive.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
TOL = 1e-10


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


retained = load_module("selection_retained", "retained_information_rg.py")
fixed = retained.fixed
closure = retained.closure
LABELS = closure.LABELS


def max_abs(value):
    return float(np.max(np.abs(value)))


def superoperator(kraus):
    return sum(np.kron(item.conj(), item) for item in kraus)


def channel_controls(point):
    kraus = retained.kraus_from_point(point)
    identity = np.eye(3)
    unital = max_abs(sum(item @ item.conj().T for item in kraus)-identity)
    trace_preserving = max_abs(
        sum(item.conj().T @ item for item in kraus)-identity
    )
    transfer = superoperator(kraus)
    detailed_balance = max_abs(transfer-transfer.conj().T)
    return unital, trace_preserving, detailed_balance


def frame_projector(label):
    vector = closure.unitary(label) @ np.ones(3, dtype=complex)
    vector /= np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


PROJECTORS = tuple(frame_projector(label) for label in LABELS)
FLUXES = tuple(closure.rg.dot(label) for label in LABELS)


def commutator_norm_squared(left, right):
    commutator = left @ right-right @ left
    return float(np.vdot(commutator, commutator).real)


def reversal_coefficients():
    zero_curved = 0.0
    curved_curved = 0.0
    same_fibre = 0.0
    for first, second in itertools.product(range(9), repeat=2):
        value = commutator_norm_squared(
            PROJECTORS[first], PROJECTORS[second]
        )
        left_flux, right_flux = FLUXES[first], FLUXES[second]
        if left_flux == right_flux:
            same_fibre += value
        elif left_flux == 0 or right_flux == 0:
            zero_curved += value
        else:
            curved_curved += value
    return zero_curved, curved_curved, same_fibre


COEFFICIENT_01, COEFFICIENT_11, SAME_FIBRE = reversal_coefficients()


def square_root_gaps(point):
    p, q, r, s = np.asarray(point, dtype=float)
    delta0 = np.sqrt(max(q, 0.0))-np.sqrt(max(p/2.0, 0.0))
    delta1 = np.sqrt(max(s/2.0, 0.0))-np.sqrt(max(r/4.0, 0.0))
    return delta0, delta1


def analytic_reversal_defect(point):
    delta0, delta1 = square_root_gaps(point)
    return (COEFFICIENT_01*delta0**2*delta1**2
            + COEFFICIENT_11*delta1**4)


def direct_reversal_defect(point):
    kraus = retained.kraus_from_point(point)
    return sum(
        commutator_norm_squared(left, right)
        for left, right in itertools.product(kraus, repeat=2)
    )


def commutant_dimension(point):
    """Complex dimension of {X:[X,K_h]=0 for every h}."""
    rows = []
    identity = np.eye(3)
    # Discard exact-zero outcomes before testing boundary points.  The generic
    # eigensolver used for positive square roots can leave ~1e-8 null-space
    # dust at a rank-deficient endpoint, which is not a physical Kraus leg.
    kraus = tuple(item for item in retained.kraus_from_point(point)
                  if np.linalg.norm(item) > 1e-7)
    for item in kraus:
        # vec(XK-KX)=(K^T tensor I-I tensor K)vec(X).
        rows.append(np.kron(item.T, identity)-np.kron(identity, item))
    singular = np.linalg.svd(np.vstack(rows), compute_uv=False)
    rank = int(np.sum(singular > 1e-7))
    return 9-rank


def main():
    rng = np.random.default_rng(20260818)
    random_points = rng.dirichlet(np.ones(4), size=128)

    # Premortem control: equilibrium properties of the unread channel.
    controls = np.asarray([channel_controls(point) for point in random_points])
    worst_unital = float(np.max(controls[:, 0]))
    worst_trace = float(np.max(controls[:, 1]))
    worst_balance = float(np.max(controls[:, 2]))

    # Exact projector decomposition of the order-reversal defect.
    analytic_residual = max(
        abs(direct_reversal_defect(point)-analytic_reversal_defect(point))
        for point in random_points
    )
    same_fibre_residual = SAME_FIBRE

    # The analytic zero locus is delta1=0, equivalently r=2s.  Check both the
    # plane and perturbations away from it without using the scan as proof.
    plane_points = []
    for _ in range(32):
        p, q, curved = rng.dirichlet(np.ones(3))
        plane_points.append(np.asarray((p, q, 2*curved/3, curved/3)))
    plane_defect = max(direct_reversal_defect(point)
                       for point in plane_points)
    off_plane_points = [point for point in random_points
                        if abs(point[2]-2*point[3]) > 1e-4]
    minimum_off_plane_defect = min(
        direct_reversal_defect(point) for point in off_plane_points
    )

    special = {
        "flat_sharp_S": np.asarray((0.0, 1.0, 0.0, 0.0)),
        "uniform_U": np.asarray((2/9, 1/9, 4/9, 2/9)),
        "flat_scalar_D": np.asarray((2/3, 1/3, 0.0, 0.0)),
        "generic_archive_transfer": retained.point_from_scale_lambda(0.7, 0.6),
        "reversible_nontrivial_read": np.asarray((0.45, 0.15, 0.2666666666666667,
                                                   0.1333333333333333)),
    }
    rows = {}
    for name, point in special.items():
        rows[name] = {
            "point": point.tolist(),
            "canonical_RG_residual": float(np.linalg.norm(
                fixed.tetrahedral_map(point)-point
            )),
            "bare_order_reversal_defect": direct_reversal_defect(point),
            "Kraus_commutant_dimension": commutant_dimension(point),
        }

    fixed_reversal = all(
        rows[name]["bare_order_reversal_defect"] < TOL
        for name in ("flat_sharp_S", "uniform_U", "flat_scalar_D")
    )
    fixed_primitive = any(
        rows[name]["Kraus_commutant_dimension"] == 1
        for name in ("flat_sharp_S", "uniform_U", "flat_scalar_D")
    )
    generic_primitive = (
        rows["generic_archive_transfer"]["Kraus_commutant_dimension"] == 1
    )
    generic_order_sensitive = (
        rows["generic_archive_transfer"]["bare_order_reversal_defect"] > TOL
    )

    result = {
        "experiment": "microscopic equilibrium and bare-order selection gate",
        "unread_channel_controls": {
            "worst_unital_residual": worst_unital,
            "worst_trace_preserving_residual": worst_trace,
            "worst_Hilbert_Schmidt_detailed_balance_residual": worst_balance,
            "selector_rank": 0,
        },
        "bare_order_reversal": {
            "definition": "sum_(a,b) ||K_a K_b-K_b K_a||_F^2",
            "coefficient_delta0_squared_delta1_squared": COEFFICIENT_01,
            "coefficient_delta1_fourth": COEFFICIENT_11,
            "same_fibre_projector_residual": same_fibre_residual,
            "analytic_formula_residual": analytic_residual,
            "zero_locus": "delta1=0 iff r=2s",
            "maximum_plane_defect": plane_defect,
            "minimum_sampled_off_plane_defect": minimum_off_plane_defect,
        },
        "distinguished_points": rows,
        "decision": {
            "all_three_canonical_fixed_points_are_bare_reversible": (
                fixed_reversal
            ),
            "any_canonical_fixed_point_has_scalar_commutant": fixed_primitive,
            "generic_archive_transfer_point_has_scalar_commutant": (
                generic_primitive
            ),
            "generic_archive_transfer_point_is_order_sensitive": (
                generic_order_sensitive
            ),
            "equilibrium_or_reversal_selects_unique_point": False,
            "fixed_plus_bare_reversal_plus_full_quantum_transfer_exists": False,
        },
        "verdict": (
            "Unitality and Hilbert-Schmidt detailed balance are identities. "
            "Bare causal-order equality cuts the tetrahedron to r=2s but "
            "contains all three RG fixed points. None of those points has a "
            "scalar Kraus commutant, whereas the generic full-archive-transfer "
            "instrument does and is necessarily order-sensitive. The desired "
            "dynamics therefore requires a coherent causal interchanger, not "
            "microscopic equilibrium or literal commuting growth."
        ),
    }
    result["pass"] = bool(
        worst_unital < TOL
        and worst_trace < TOL
        and worst_balance < TOL
        and same_fibre_residual < TOL
        and analytic_residual < TOL
        and plane_defect < TOL
        and minimum_off_plane_defect > 0.0
        and fixed_reversal
        and not fixed_primitive
        and generic_primitive
        and generic_order_sensitive
    )

    output = HERE / "microscopic_selection_gate.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== microscopic selection gate ===")
    print("unital / TP / detailed balance : %.3e / %.3e / %.3e" %
          (worst_unital, worst_trace, worst_balance))
    print("reversal coefficients          : %.12g / %.12g" %
          (COEFFICIENT_01, COEFFICIENT_11))
    print("formula / reversible-plane     : %.3e / %.3e" %
          (analytic_residual, plane_defect))
    for name, row in rows.items():
        print("%-30s RG %.3e  reverse %.3e  commutant %d" %
              (name, row["canonical_RG_residual"],
               row["bare_order_reversal_defect"],
               row["Kraus_commutant_dimension"]))
    print("pass:", result["pass"])
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("microscopic selection gate failed")
    print("MICROSCOPIC SELECTION NO-GO CERTIFIED")


if __name__ == "__main__":
    main()
