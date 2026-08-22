"""Analytic premortem for two Hasse diamonds sharing one edge.

Before sewing two quantum backreaction instruments, verify that the two local
alternating cycle reads are independent coordinates on the fixed-charge
incidence fibres.  They are not over Z3: the shared-edge cycle Gram matrix has
determinant 15, hence becomes singular in characteristics 3 and 5.

The graph has six vertices and seven Hasse edges

    diamond A: (01,02,13,23)
    diamond B: (01,04,15,45),

with the edge 01 shared.  Its first homology has dimension two, but the two
naive self-pairing reads see only one of those two directions over Z3.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
EDGE_NAMES = ("01", "02", "13", "23", "04", "15", "45")
INCIDENCE = np.array([
    [1, 1, 0, 0, 1, 0, 0],  # vertex 0
    [1, 0, 1, 0, 0, 1, 0],  # vertex 1, shared middle
    [0, 1, 0, 1, 0, 0, 0],  # vertex 2
    [0, 0, 1, 1, 0, 0, 0],  # vertex 3
    [0, 0, 0, 0, 1, 0, 1],  # vertex 4
    [0, 0, 0, 0, 0, 1, 1],  # vertex 5
], dtype=int)
CYCLE_A = np.array([1, -1, -1, 1, 0, 0, 0], dtype=int)
CYCLE_B = np.array([1, 0, 0, 0, -1, -1, 1], dtype=int)
LOCAL_READS = np.vstack((CYCLE_A, CYCLE_B))


def mod_rank(matrix, modulus):
    a = np.asarray(matrix, dtype=int).copy() % modulus
    rows, cols = a.shape
    rank = 0
    for col in range(cols):
        pivot = next((row for row in range(rank, rows)
                      if a[row, col] % modulus), None)
        if pivot is None:
            continue
        a[[rank, pivot]] = a[[pivot, rank]]
        inverse = pow(int(a[rank, col]), -1, modulus)
        a[rank] = (a[rank] * inverse) % modulus
        for row in range(rows):
            if row != rank and a[row, col]:
                a[row] = (a[row] - a[row, col] * a[rank]) % modulus
        rank += 1
    return rank


def charges(edges):
    return tuple(int(x) for x in (INCIDENCE @ np.asarray(edges)) % MOD)


def local_fluxes(edges):
    return tuple(int(x) for x in (LOCAL_READS @ np.asarray(edges)) % MOD)


def main():
    print("=== shared-edge incidence homology ===")
    incidence_rank = mod_rank(INCIDENCE, MOD)
    kernel_dimension = INCIDENCE.shape[1] - incidence_rank
    kernel_residual = max(
        int(np.max(np.abs((INCIDENCE @ cycle) % MOD)))
        for cycle in (CYCLE_A, CYCLE_B)
    )
    cycle_rank = mod_rank(np.column_stack((CYCLE_A, CYCLE_B)), MOD)
    gram_integer = LOCAL_READS @ np.column_stack((CYCLE_A, CYCLE_B))
    gram_mod = gram_integer % MOD
    gram_rank = mod_rank(gram_mod, MOD)
    augmented_rank = mod_rank(np.vstack((INCIDENCE, LOCAL_READS)), MOD)
    hidden_cycle = (CYCLE_A - CYCLE_B) % MOD
    hidden_incidence = int(np.max(np.abs((INCIDENCE @ hidden_cycle) % MOD)))
    hidden_read = int(np.max(np.abs((LOCAL_READS @ hidden_cycle) % MOD)))
    print("incidence rank / H1 dimension             : %d / %d" %
          (incidence_rank, kernel_dimension))
    print("displayed cycle rank / kernel residual    : %d / %d" %
          (cycle_rank, kernel_residual))
    print("local cycle Gram over Z:\n%s" % gram_integer)
    print("local cycle Gram over Z3 / rank           :\n%s / %d" %
          (gram_mod, gram_rank))
    print("rank(B plus two local reads)               : %d / 7" %
          augmented_rank)
    print("hidden H1 direction incidence/read residual: %d / %d" %
          (hidden_incidence, hidden_read))
    if incidence_rank != 5 or kernel_dimension != 2 or cycle_rank != 2:
        raise AssertionError("shared-edge graph does not have H1 rank two")
    if kernel_residual or gram_rank != 1 or augmented_rank != 6:
        raise AssertionError("expected Z3 local-read degeneracy was not found")
    if hidden_incidence or hidden_read:
        raise AssertionError("cycle_A-cycle_B is not the invisible homology mode")

    print("\n=== exact fixed-charge fibres ===")
    configurations = tuple(itertools.product(range(MOD), repeat=7))
    fibres = {}
    joint = set()
    for edges in configurations:
        q = charges(edges)
        f = local_fluxes(edges)
        fibres.setdefault(q, []).append(edges)
        joint.add((q, f))
    fibre_sizes = sorted({len(fibre) for fibre in fibres.values()})
    local_pair_counts = sorted({len({local_fluxes(e) for e in fibre})
                                for fibre in fibres.values()})
    local_pair_multiplicities = sorted({
        len([e for e in fibre if local_fluxes(e) == flux])
        for fibre in fibres.values()
        for flux in {local_fluxes(e) for e in fibre}
    })
    difference_is_charge_fixed = all(
        len({(f[0] - f[1]) % MOD for f in
             {local_fluxes(e) for e in fibre}}) == 1
        for fibre in fibres.values()
    )
    print("edge configurations / charge fibres       : %d / %d" %
          (len(configurations), len(fibres)))
    print("configurations per charge fibre           : %s" % fibre_sizes)
    print("distinct naive flux pairs per fibre       : %s / expected H1 size 9" %
          local_pair_counts)
    print("configs per naive flux pair in each fibre : %s" %
          local_pair_multiplicities)
    print("flux_A - flux_B fixed by vertex charges   : %s" %
          difference_is_charge_fixed)
    print("joint (charge,naive-flux-pair) count       : %d / 2187" %
          len(joint))
    if len(configurations) != 2187 or len(fibres) != 243:
        raise AssertionError("configuration/fibre count mismatch")
    if fibre_sizes != [9] or local_pair_counts != [3]:
        raise AssertionError("naive local fluxes unexpectedly separate H1")
    if local_pair_multiplicities != [3] or not difference_is_charge_fixed:
        raise AssertionError("shared-edge flux correlation was not exact")
    if len(joint) != 729:
        raise AssertionError("joint read should retain one unresolved trit")

    print("\n=== characteristic dependence of the self-pairing ===")
    characteristic_rows = []
    for prime in (2, 3, 5, 7, 11):
        rank = mod_rank(gram_integer, prime)
        characteristic_rows.append({"prime": prime, "gram_rank": rank})
        print("characteristic %-2d Gram rank %d; det mod p = %d" %
              (prime, rank, int(round(np.linalg.det(gram_integer))) % prime))
    if {row["prime"] for row in characteristic_rows if row["gram_rank"] < 2} != {3, 5}:
        raise AssertionError("determinant-15 resonance classification failed")

    result = {
        "experiment": "shared-edge two-diamond homology premortem",
        "incidence": {
            "vertices": 6,
            "edges": 7,
            "rank_z3": incidence_rank,
            "h1_dimension_z3": kernel_dimension,
            "cycle_basis_rank": cycle_rank,
        },
        "naive_local_reads": {
            "integer_gram": gram_integer.tolist(),
            "z3_gram": gram_mod.tolist(),
            "z3_gram_rank": gram_rank,
            "augmented_rank": augmented_rank,
            "hidden_cycle": hidden_cycle.tolist(),
        },
        "fibres": {
            "edge_configurations": len(configurations),
            "charge_fibres": len(fibres),
            "fibre_size": fibre_sizes[0],
            "distinct_naive_flux_pairs_per_fibre": local_pair_counts[0],
            "configurations_per_naive_flux_pair": local_pair_multiplicities[0],
            "joint_read_count": len(joint),
        },
        "characteristic_scan": characteristic_rows,
        "verdict": (
            "Two shared-edge diamonds have H1 dimension two, but their two "
            "obvious alternating self-pairing reads have rank one over Z3. "
            "They cannot label two independent trine instruments. A dual "
            "cohomology basis or a larger joint tube memory must be supplied "
            "before outcome-resolved sewing is a well-defined test."
        ),
    }
    output = HERE / "overlapping_diamond_homology.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("PREMORTEM FLAG CONFIRMED: the two local alternating flux labels are not")
    print("independent over Z3.  Each fixed-charge fibre has 9 histories but only")
    print("3 naive flux pairs, with a residual invisible homology trit.  Sewing two")
    print("independent trine instruments would therefore test the wrong state space.")
    print("saved", output)
    print("ANALYTIC GATE COMPLETE")


if __name__ == "__main__":
    main()
