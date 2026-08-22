"""Legal CST branch growth and top-closure transfers.

A completed K2,3 theta cannot grow into completed K2,4 by adding a fourth
middle branch: that would insert an element below an existing top.  The legal
sequence is open fan3 -> open fan4 -> K2,4, with all cycles created when the
common future top is born.

This script certifies the order obstruction, builds the rectangular
Stinespring top-closure maps for n=3,4, and distinguishes exact probability
marginalization from an unjustified projection of the M4 post-state to M3.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    collective = runpy.run_path(str(HERE / "collective_qutrit_backreaction.py"))
    global4 = runpy.run_path(str(HERE / "overlapping_theta_global_sewing.py"))

TOL = 8e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def transitive_relations(n_branches, closed):
    """Elements are bottom=0, branches=1..n, and optional top=n+1."""
    relations = {(0, branch) for branch in range(1, n_branches + 1)}
    if closed:
        top = n_branches + 1
        relations |= {(branch, top) for branch in range(1, n_branches + 1)}
        relations.add((0, top))
    return relations


def topological_orders(elements, relations):
    return tuple(
        permutation
        for permutation in itertools.permutations(elements)
        if all(permutation.index(first) < permutation.index(second)
               for first, second in relations)
    )


def is_stem(subset, relations):
    subset = set(subset)
    return all(second not in subset or first in subset
               for first, second in relations)


def incidence_matrix(n_branches, closed):
    vertices = n_branches + (2 if closed else 1)
    edges = [(0, branch) for branch in range(1, n_branches + 1)]
    if closed:
        top = n_branches + 1
        edges += [(branch, top) for branch in range(1, n_branches + 1)]
    matrix = np.zeros((vertices, len(edges)), dtype=int)
    for column, (first, second) in enumerate(edges):
        matrix[first, column] = 1
        matrix[second, column] = 1
    return matrix


def mod_rank(matrix, modulus=3):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        pivot = next((row for row in range(rank, rows) if a[row, col]), None)
        if pivot is None:
            continue
        a[[rank, pivot]] = a[[pivot, rank]]
        a[rank] = a[rank] * pow(int(a[rank, col]), -1, modulus) % modulus
        for row in range(rows):
            if row != rank and a[row, col]:
                a[row] = (a[row] - a[row, col] * a[rank]) % modulus
        rank += 1
    return rank


def h1_dimension(n_branches, closed):
    incidence = incidence_matrix(n_branches, closed)
    return incidence.shape[1] - mod_rank(incidence)


def stinespring(effects):
    kraus = tuple(collective["positive_sqrt"](effect) for effect in effects)
    return np.vstack(kraus), kraus


def outcome_coisometry():
    """Forget h23 coherently: |a,b,c> -> |a,b>/sqrt(3)."""
    global_labels, _states, _effects = global4["global_endpoint_effects"]()
    local_labels, _effects3 = global4["local_canonical_endpoint"]()
    operator = np.zeros((9, 27), dtype=complex)
    for column, (a, b, _c) in enumerate(global_labels):
        row = local_labels.index((a, b))
        operator[row, column] = 1.0 / np.sqrt(3.0)
    return operator


def main():
    print("=== append-only legality ===")
    relations4 = transitive_relations(4, closed=True)
    elements4 = tuple(range(6))
    orders4 = topological_orders(elements4, relations4)
    candidate_theta3 = (0, 1, 2, 3, 5)  # omits branch 4 below the top 5
    candidate_is_stem = is_stem(candidate_theta3, relations4)
    prefix_theta_count = sum(
        set(order[:5]) == set(candidate_theta3) for order in orders4
    )
    # Every natural labeling has bottom first, four middle births, then top.
    prefix_fan4_count = sum(order[0] == 0 and order[-1] == 5 for order in orders4)
    print("K2,4 natural labelings             : %d" % len(orders4))
    print("completed K2,3 subset is a stem     : %s" % candidate_is_stem)
    print("natural labelings with K2,3 prefix  : %d" % prefix_theta_count)
    print("natural labelings with fan4 prefix  : %d" % prefix_fan4_count)
    if len(orders4) != 24 or candidate_is_stem or prefix_theta_count != 0:
        raise AssertionError("completed theta3 can legally grow to theta4")
    if prefix_fan4_count != 24:
        raise AssertionError("legal fan4-before-top order is not forced")

    print("\n=== when homology is actually created ===")
    dimensions = {
        "fan3": h1_dimension(3, False),
        "fan4": h1_dimension(4, False),
        "theta3": h1_dimension(3, True),
        "theta4": h1_dimension(4, True),
    }
    print("H1 dimensions fan3/fan4/theta3/theta4: %d / %d / %d / %d" %
          tuple(dimensions[key] for key in ("fan3", "fan4", "theta3", "theta4")))
    if dimensions != {"fan3": 0, "fan4": 0, "theta3": 2, "theta4": 3}:
        raise AssertionError("cycle memory exists before legal top closure")

    print("\n=== legal rectangular top-closure maps ===")
    endpoint3, _states3, _intertwiners3, _residual3, _p3 = collective["frame_data"]()
    labels4, _states4, endpoint4 = global4["global_endpoint_effects"]()
    local_labels, canonical3 = global4["local_canonical_endpoint"]()
    anchor_distance, anchor_bijection = global4["set_distance"](
        canonical3, endpoint3
    )
    if anchor_distance > TOL or not anchor_bijection:
        raise AssertionError("canonical local closure is not the derived qutrit endpoint")
    sample_lambdas = (0.0, 0.25, 0.5, 0.75, 1.0)
    closure_rows = []
    print(" lambda  V3 isometry  V4 isometry  probability marginal")
    marginal_residual = 0.0
    for lam in sample_lambdas:
        effects3 = global4["local_family"](lam, canonical3)
        effects4 = global4["global_family"](lam, endpoint4)
        v3, _kraus3 = stinespring(effects3)
        v4, _kraus4 = stinespring(effects4)
        iso3 = max_abs(v3.conj().T @ v3 - np.eye(3))
        iso4 = max_abs(v4.conj().T @ v4 - np.eye(4))
        local_canonical = global4["local_family"](lam, canonical3)
        for a, b in local_labels:
            summed = sum(
                effects4[labels4.index((a, b, c))] for c in range(3)
            )
            restricted = summed[:3, :3]
            marginal_residual = max(
                marginal_residual,
                max_abs(restricted
                        - local_canonical[local_labels.index((a, b))]),
            )
        closure_rows.append({
            "lambda": lam,
            "v3_isometry_residual": iso3,
            "v4_isometry_residual": iso4,
        })
        print("  %.2f     %.3e     %.3e       %.3e" %
              (lam, iso3, iso4, marginal_residual))
        if max(iso3, iso4, marginal_residual) > TOL:
            raise AssertionError("legal top closure is not isometric/marginally natural")

    print("\n=== rejected post-state projection square ===")
    # This is deliberately a control, not a physical requirement.  It embeds a
    # three-branch input into H4, then projects the post-closure H4 memory back to
    # H3 after coherently forgetting the third holonomy coordinate.
    embedding = np.zeros((4, 3), dtype=complex)
    embedding[:3, :3] = np.eye(3)
    coisometry = outcome_coisometry()
    output_projection = np.kron(coisometry, embedding.conj().T)
    projection_rows = []
    print(" lambda  projected-state square residual")
    for lam in sample_lambdas:
        effects3 = global4["local_family"](lam, canonical3)
        effects4 = global4["global_family"](lam, endpoint4)
        v3, _ = stinespring(effects3)
        v4, _ = stinespring(effects4)
        projected = output_projection @ v4 @ embedding
        residual = float(np.linalg.norm(projected - v3) / np.linalg.norm(v3))
        projection_rows.append({"lambda": lam, "relative_residual": residual})
        print("  %.2f          %.6f" % (lam, residual))
    if projection_rows[0]["relative_residual"] > TOL:
        raise AssertionError("trivial closure does not pass the projection control")
    if min(row["relative_residual"] for row in projection_rows[1:]) < 1e-4:
        raise AssertionError("unjustified post-state projection accidentally became natural")

    print("\n=== selector decision ===")
    # V^dag V=I is the natural Hilbert metric-adjoint/co-isometry identity for
    # the rectangular closure transfer.  It passes for every lambda.
    metric_pass_count = sum(
        max(row["v3_isometry_residual"], row["v4_isometry_residual"]) < TOL
        for row in closure_rows
    )
    print("legal metric-adjoint pass points    : %d / %d" %
          (metric_pass_count, len(closure_rows)))
    print("lambda selected                      : no")
    if metric_pass_count != len(closure_rows):
        raise AssertionError("legal closure unexpectedly rejects part of the family")

    result = {
        "experiment": "legal branch growth and top-closure transfer",
        "append_only": {
            "k24_natural_labelings": len(orders4),
            "completed_k23_is_stem": candidate_is_stem,
            "completed_k23_prefix_count": prefix_theta_count,
            "fan4_prefix_count": prefix_fan4_count,
            "legal_sequence": "fan3 -> fan4 -> K2,4",
        },
        "homology_dimensions": dimensions,
        "top_closure": {
            "sample_rows": closure_rows,
            "probability_marginal_residual": marginal_residual,
            "metric_adjoint_pass_count": metric_pass_count,
            "lambda_selected": False,
        },
        "projection_control": projection_rows,
        "verdict": (
            "A completed K2,3 theta is not a stem of K2,4 and cannot grow into "
            "it by an append-only CST move.  Legal branch addition occurs in the "
            "open fan, where H1 is still zero; the common future top then creates "
            "all cycle memory at once.  The resulting n=3 and n=4 rectangular "
            "Stinespring closure maps are isometries for every lambda, and their "
            "probability effects marginalize exactly.  A projected post-state "
            "M4-to-M3 square fails away from lambda=0, but that square is not a "
            "legal growth requirement because it deletes the newborn branch. "
            "Therefore legal branch closure does not select lambda."
        ),
    }
    output = HERE / "legal_branch_closure_transfer.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nVERDICT")
    print("The proposed M3->M4 growth move is causally illegal.  In legal CST growth,")
    print("the fourth branch is born while the fan is still acyclic, and the later top")
    print("birth creates the entire M4 cycle memory.  Those rectangular closure maps")
    print("are isometric and marginally consistent for every lambda, so no coupling is")
    print("selected.  Only an unjustified projection of the M4 post-state back to M3")
    print("would manufacture a nontrivial constraint.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
