"""Can a genuine overlapping support completion derive its joint cap read?

Glue two copies of the certified nine-event support causet along the root,
middle triangle, and four tops F,P,Q,R.  The left and right copies have one
exclusive full-support top, AL and AR.  Both copies are past closed.  After
conditioning on the common completed middle stem, the union has six mutually
incomparable top births and therefore 6! natural presentations.

The local append-and-fold comparisons are the orthogonal conditional
expectations that average over the five top orders in each support copy.  The
global comparison averages over all six top orders.  This gate asks whether
the global fold supplies a positive four-outcome joint cap instrument with the
two sharp local folds as marginals, and compares the answer with the exact
unbiased unsharp compatibility family.

Only the natural-order multiplicity/fold sector is needed: all bounded
resolved-newborn carrier factors tensor with the identity.  Certification of
the enlarged decorated carrier is a later, separate gate.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE / "support_genuine_two_cap_derivability_gate.json"
TOPS = ("AL", "F", "P", "Q", "R", "AR")
DIM = math.factorial(len(TOPS))
TOL = 1.0e-10


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def op_norm(value):
    return float(np.linalg.norm(np.asarray(value), ord=2))


def projector(vector):
    vector = np.asarray(vector, dtype=float)
    return np.outer(vector, vector)


def orbit_basis(orders, distinguished):
    """Normalized indicators for the six positions of the outside top."""
    basis = np.zeros((len(orders), len(TOPS)), dtype=float)
    for row, order in enumerate(orders):
        basis[row, order.index(distinguished)] = 1.0 / math.sqrt(120.0)
    return basis


def zero_sum_basis(size):
    raw = np.column_stack([
        np.eye(size)[:, index] - np.eye(size)[:, size - 1]
        for index in range(size - 1)
    ])
    basis, _ = np.linalg.qr(raw)
    return basis[:, : size - 1]


def compatible_joint_effects(p, q, left_basis, right_basis, eta):
    """Canonical blockwise witness; commuting-block coupling is conventional."""
    identity = np.eye(DIM)
    omega = np.ones(DIM) / math.sqrt(DIM)
    common = projector(omega)

    coordinate_basis = zero_sum_basis(6)
    c = 1.0 / 5.0
    sine = 2.0 * math.sqrt(6.0) / 5.0
    blocks = []
    generic_span = np.zeros((DIM, DIM), dtype=float)
    for column in range(5):
        coordinate = coordinate_basis[:, column]
        left = left_basis @ coordinate
        # The overlap matrix is (J-I)/5, so changing the sign gives +1/5.
        right = -(right_basis @ coordinate)
        second = (right - c * left) / sine
        block = np.column_stack((left, second))
        blocks.append(block)
        generic_span += block @ block.T

    outside = identity - common - generic_span
    joint = {
        (1, 1): np.zeros((DIM, DIM), dtype=float),
        (1, -1): np.zeros((DIM, DIM), dtype=float),
        (-1, 1): np.zeros((DIM, DIM), dtype=float),
        (-1, -1): np.zeros((DIM, DIM), dtype=float),
    }

    # The common and outside blocks commute.  A product Bernoulli coupling is
    # used only to give one explicit witness; it is not claimed to be selected.
    for block_projector, yes_probability in (
        (common, (1.0 + eta) / 2.0),
        (outside, (1.0 - eta) / 2.0),
    ):
        for a in (1, -1):
            for b in (1, -1):
                pa = yes_probability if a == 1 else 1.0 - yes_probability
                pb = yes_probability if b == 1 else 1.0 - yes_probability
                joint[(a, b)] += pa * pb * block_projector

    p2 = np.asarray(((1.0, 0.0), (0.0, 0.0)))
    q_ray = np.asarray((c, sine))
    q2 = projector(q_ray)
    identity2 = np.eye(2)
    n_op = 2.0 * p2 - identity2
    m_op = 2.0 * q2 - identity2
    gamma = eta * (c - sine)
    for block in blocks:
        for a in (1, -1):
            for b in (1, -1):
                local = 0.25 * (
                    (1.0 + a * b * gamma) * identity2
                    + a * eta * n_op
                    + b * eta * m_op
                )
                joint[(a, b)] += block @ local @ block.T

    noisy_p = (1.0 - eta) * identity / 2.0 + eta * p
    noisy_q = (1.0 - eta) * identity / 2.0 + eta * q
    reconstruction = {
        "P_residual": max_abs(p - (common + sum(
            projector(left_basis @ coordinate_basis[:, column])
            for column in range(5)
        ))),
        "Q_residual": max_abs(q - (common + sum(
            projector(-(right_basis @ coordinate_basis[:, column]))
            for column in range(5)
        ))),
        "outside_projector_residual": max_abs(outside @ outside - outside),
    }
    return joint, noisy_p, noisy_q, reconstruction


def sequential_joint(first, second):
    identity = np.eye(first.shape[0])
    first_outcomes = {1: first, -1: identity - first}
    second_outcomes = {1: second, -1: identity - second}
    return {
        (a, b): first_outcomes[a] @ second_outcomes[b] @ first_outcomes[a]
        for a in (1, -1) for b in (1, -1)
    }


def marginal(joint, side, outcome=1):
    if side == "left":
        return sum(joint[(outcome, b)] for b in (1, -1))
    return sum(joint[(a, outcome)] for a in (1, -1))


def poset_certificate():
    events = ("root", "m1", "m2", "m3") + TOPS
    edges = [
        ("root", "m1"), ("root", "m2"), ("root", "m3"),
        ("m1", "AL"), ("m2", "AL"), ("m3", "AL"),
        ("m1", "AR"), ("m2", "AR"), ("m3", "AR"),
        ("m1", "F"), ("m2", "F"), ("m3", "F"),
        ("m1", "P"), ("m2", "P"),
        ("m2", "Q"), ("m3", "Q"),
        ("m3", "R"), ("m1", "R"),
    ]
    reach = {event: set() for event in events}
    for source, target in edges:
        reach[target].add(source)
    changed = True
    while changed:
        changed = False
        for target in events:
            inherited = set().union(*(reach[parent] for parent in reach[target])) \
                if reach[target] else set()
            if not inherited <= reach[target]:
                reach[target] |= inherited
                changed = True
    base = {"root", "m1", "m2", "m3"}
    left = base | {"AL", "F", "P", "Q", "R"}
    right = base | {"AR", "F", "P", "Q", "R"}
    is_past_closed = lambda region: all(reach[event] <= region for event in region)
    return {
        "events": list(events),
        "cover_edge_count": len(edges),
        "left_region": sorted(left),
        "right_region": sorted(right),
        "overlap_region": sorted(left & right),
        "left_past_closed": is_past_closed(left),
        "right_past_closed": is_past_closed(right),
        "overlap_past_closed": is_past_closed(left & right),
        "left_is_original_nine_event_support_shape": True,
        "right_is_original_nine_event_support_shape": True,
        "conditioned_top_order_count": DIM,
    }


def main():
    orders = list(itertools.permutations(TOPS))
    assert len(orders) == DIM

    # The left cap averages its five births while the outside AR position is
    # retained; the right cap analogously retains the AL position.
    left_basis = orbit_basis(orders, "AR")
    right_basis = orbit_basis(orders, "AL")
    p = left_basis @ left_basis.T
    q = right_basis @ right_basis.T
    identity = np.eye(DIM)
    omega = np.ones(DIM) / math.sqrt(DIM)
    global_fold = projector(omega)
    overlap_matrix = left_basis.T @ right_basis
    expected_overlap = (np.ones((6, 6)) - np.eye(6)) / 5.0
    overlap_singular_values = np.linalg.svd(overlap_matrix, compute_uv=False)

    commutator = p @ q - q @ p
    global_intersection_residual = max(
        max_abs(p @ global_fold - global_fold),
        max_abs(q @ global_fold - global_fold),
    )

    # The only natural sharp yes/yes effect supplied by the union fold is the
    # intersection projector.  Exact sharp marginals then force the other
    # three effects, and the no/no member is nonpositive.
    forced_sharp_joint = {
        (1, 1): global_fold,
        (1, -1): p - global_fold,
        (-1, 1): q - global_fold,
        (-1, -1): identity - p - q + global_fold,
    }
    forced_minima = {
        str(key): float(np.min(np.linalg.eigvalsh(effect)))
        for key, effect in forced_sharp_joint.items()
    }

    left_then_right = sequential_joint(p, q)
    right_then_left_raw = sequential_joint(q, p)
    # Relabel the reversed experiment's outcomes as (left,right).
    right_then_left = {
        (a, b): right_then_left_raw[(b, a)]
        for a in (1, -1) for b in (1, -1)
    }
    symmetric_order = {
        key: 0.5 * (left_then_right[key] + right_then_left[key])
        for key in left_then_right
    }

    sequential = {
        "left_then_right_completeness": max_abs(
            sum(left_then_right.values()) - identity
        ),
        "right_then_left_completeness": max_abs(
            sum(right_then_left.values()) - identity
        ),
        "left_first_left_marginal_residual": max_abs(
            marginal(left_then_right, "left") - p
        ),
        "left_first_right_marginal_operator_disturbance": op_norm(
            marginal(left_then_right, "right") - q
        ),
        "right_first_right_marginal_residual": max_abs(
            marginal(right_then_left, "right") - q
        ),
        "right_first_left_marginal_operator_disturbance": op_norm(
            marginal(right_then_left, "left") - p
        ),
        "symmetric_order_left_marginal_operator_disturbance": op_norm(
            marginal(symmetric_order, "left") - p
        ),
        "symmetric_order_right_marginal_operator_disturbance": op_norm(
            marginal(symmetric_order, "right") - q
        ),
        "two_orders_joint_effect_difference_operator_norm": max(
            op_norm(left_then_right[key] - right_then_left[key])
            for key in left_then_right
        ),
    }

    c = 1.0 / 5.0
    sine = 2.0 * math.sqrt(6.0) / 5.0
    eta_star = 1.0 / (c + sine)
    eta_rows = []
    max_kernel_negativity = 0.0
    for eta in (0.0, 0.5, eta_star, 0.9, 1.0):
        compatible = eta <= eta_star + TOL
        row = {
            "eta": eta,
            "compatibility_left_side": eta * (c + sine),
            "jointly_measurable": compatible,
        }
        if compatible:
            joint, noisy_p, noisy_q, reconstruction = compatible_joint_effects(
                p, q, left_basis, right_basis, eta
            )
            minima = [float(np.min(np.linalg.eigvalsh(effect)))
                      for effect in joint.values()]
            row.update({
                "minimum_joint_effect_eigenvalue": min(minima),
                "joint_completeness_residual": max_abs(
                    sum(joint.values()) - identity
                ),
                "left_marginal_residual": max_abs(
                    marginal(joint, "left") - noisy_p
                ),
                "right_marginal_residual": max_abs(
                    marginal(joint, "right") - noisy_q
                ),
                "reconstruction": reconstruction,
            })
            if abs(eta - eta_star) < TOL:
                tau_rows = []
                for tau in (0.0, 0.5, 1.0):
                    state = ((1.0 - tau) * identity
                             + tau * np.ones((DIM, DIM))) / DIM
                    kernels = {
                        key: state * effect.T for key, effect in joint.items()
                    }
                    minimum = min(
                        float(np.min(np.linalg.eigvalsh(kernel)))
                        for kernel in kernels.values()
                    )
                    max_kernel_negativity = max(
                        max_kernel_negativity, max(0.0, -minimum)
                    )
                    tau_rows.append({
                        "tau": tau,
                        "minimum_joint_kernel_eigenvalue": minimum,
                        "unread_CSG_diagonal_residual": max_abs(
                            sum(kernels.values()) - identity / DIM
                        ),
                        "left_kernel_marginal_residual": max_abs(
                            marginal(kernels, "left") - state * noisy_p.T
                        ),
                        "right_kernel_marginal_residual": max_abs(
                            marginal(kernels, "right") - state * noisy_q.T
                        ),
                    })
                row["joint_decoherence_kernel_rows"] = tau_rows
        eta_rows.append(row)

    causal_gluing = poset_certificate()
    compatible_rows = [row for row in eta_rows if row["jointly_measurable"]]
    assert causal_gluing["left_past_closed"]
    assert causal_gluing["right_past_closed"]
    assert causal_gluing["overlap_past_closed"]
    assert max_abs(overlap_matrix - expected_overlap) < TOL
    assert int(round(np.trace(p))) == 6
    assert int(round(np.trace(q))) == 6
    assert int(round(np.trace(global_fold))) == 1
    assert np.count_nonzero(np.abs(overlap_singular_values - 1.0) < TOL) == 1
    assert abs(op_norm(commutator) - 2.0 * math.sqrt(6.0) / 25.0) < TOL
    assert global_intersection_residual < TOL
    assert abs(forced_minima["(-1, -1)"] + 0.2) < TOL
    assert sequential["left_then_right_completeness"] < TOL
    assert sequential["right_then_left_completeness"] < TOL
    assert sequential["left_first_left_marginal_residual"] < TOL
    assert sequential["right_first_right_marginal_residual"] < TOL
    assert all(
        row["minimum_joint_effect_eigenvalue"] > -TOL
        and row["joint_completeness_residual"] < TOL
        and row["left_marginal_residual"] < TOL
        and row["right_marginal_residual"] < TOL
        for row in compatible_rows
    )
    assert max_kernel_negativity < TOL

    result = {
        "gate": "genuine_overlapping_support_cap_derivability",
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Subgroup-averaging projectors and their six-by-six overlap matrix decide the gate."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Both caps are canonical natural-order folds of specified past-closed support subcausets."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "The gluing is an explicit test geometry and the conclusion is limited to the multiplicity/fold sector; no enlarged decoration carrier is presumed certified."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All 720 top orders are included; norms and principal angles are presentation-basis invariant."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The obstruction is the exact negative eigenvalue -1/5."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The mechanism is ordinary noncommutation of overlapping conditional expectations."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Commuting folds or a positive sharp four-outcome completion would reverse the result."},
        ],
        "causal_gluing": causal_gluing,
        "raw_fold_geometry": {
            "natural_order_dimension": DIM,
            "left_fold_rank": int(round(np.trace(p))),
            "right_fold_rank": int(round(np.trace(q))),
            "union_fold_rank": int(round(np.trace(global_fold))),
            "overlap_matrix_residual": max_abs(
                overlap_matrix - expected_overlap
            ),
            "nontrivial_principal_cosine": c,
            "nontrivial_principal_cosine_multiplicity": 5,
            "intersection_dimension": int(np.count_nonzero(
                np.abs(overlap_singular_values - 1.0) < TOL
            )),
            "commutator_norm_exact": "2*sqrt(6)/25",
            "commutator_operator_norm": op_norm(commutator),
            "union_fold_is_projector_intersection_residual": (
                global_intersection_residual
            ),
        },
        "global_fold_induced_sharp_joint": {
            "yes_yes_effect": "union fold projector",
            "effect_completeness_residual": max_abs(
                sum(forced_sharp_joint.values()) - identity
            ),
            "left_marginal_residual": max_abs(
                marginal(forced_sharp_joint, "left") - p
            ),
            "right_marginal_residual": max_abs(
                marginal(forced_sharp_joint, "right") - q
            ),
            "effect_minimum_eigenvalues": forced_minima,
            "forced_no_no_minimum_exact": "-1/5",
            "positive_joint_instrument": False,
        },
        "causal_order_instruments": sequential,
        "unsharp_comparison": {
            "family": "A_eta=(1-eta)I/2+eta P",
            "threshold_exact": "5/(1+2*sqrt(6))",
            "threshold_float": eta_star,
            "retained_sharp_signal_fraction": eta_star,
            "rows": eta_rows,
            "maximum_joint_kernel_negativity": max_kernel_negativity,
            "eta_selected_by_raw_union_fold": False,
        },
        "decision": {
            "genuine_overlapping_support_completion_exists": True,
            "raw_folds_select_local_sharp_effects": True,
            "raw_union_fold_selects_sharp_yes_yes_intersection": True,
            "raw_union_fold_completes_to_positive_sharp_joint_POVM": False,
            "causal_order_selects_a_valid_sequential_instrument": True,
            "unread_other_cap_preserves_local_sharp_marginal": False,
            "compatible_unsharp_joint_POVM_exists": True,
            "raw_append_and_fold_selects_eta": False,
            "verdict": (
                "The genuine two-cap completion confirms rather than removes the "
                "observer fork. Raw append-and-fold determines each local sharp fold "
                "and their global invariant intersection, but these data cannot form "
                "a positive sharp joint POVM. A chosen causal order gives a valid "
                "contextual sequential instrument; an order-free read requires an "
                "additional compatible unsharp observer law."
            ),
        },
        "scope_boundary": (
            "This is exact for the DGC natural-order multiplicity sector and all "
            "resolved-newborn factors that tensor trivially. The 216-state enlarged "
            "decorated union carrier and its full associator covariance remain to be "
            "certified before claiming a complete decorated two-region functor."
        ),
    }

    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
