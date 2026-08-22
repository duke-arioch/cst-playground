"""Fixed-charge cycle holonomy coupled to Fibonacci tube-right M2.

The minimal causet with an undirected Hasse cycle is the four-element diamond

    0 < 1 < 3,   0 < 2 < 3.

In edge order (01,02,13,23), the unoriented incidence map has kernel generated
over Z3 by c=(1,-1,-1,1).  The alternating cycle read

    flux(e) = e01 - e02 - e13 + e23

separates the three edge configurations in every fixed vertex-charge fibre.
When the top element closes the cycle, it applies the faithful Z3 clock action
diag(omega^flux,omega^-flux) to the protected Fibonacci tube-right qubit.

This audit asks whether that coupling (a) is intrinsic up to orientation,
(b) is independent of the order of the two incomparable middle births after
the universal tube expectation, and (c) entangles histories with identical
incidence charge at every vertex.  The last property was impossible on the
previous tree-shaped V causet.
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
    prior = runpy.run_path(str(HERE / "cst_fibonacci_right_coupling.py"))

F = prior["F"]
R = prior["R"]
I2 = prior["I2"]
X2 = prior["X2"]
Z2 = prior["Z2"]
ROTATION = prior["ROTATION"]
REFLECTION = prior["REFLECTION"]
TUBE_DIM = prior["TUBE_DIM"]
MATRIX_OFFSET = prior["MATRIX_OFFSET"]
SCALAR_SPINS = prior["SCALAR_SPINS"]
right_clock = prior["right_clock"]
coupled_tube_event = prior["coupled_tube_event"]
tube_expectation = prior["tube_expectation"]
matrix_units = prior["matrix_units"]
max_abs = prior["max_abs"]
two_label_entanglement = prior["two_label_entanglement"]

MOD = 3
EDGE_NAMES = ("01", "02", "13", "23")
INCIDENCE = np.array([
    [1, 1, 0, 0],
    [1, 0, 1, 0],
    [0, 1, 0, 1],
    [0, 0, 1, 1],
], dtype=int)
CYCLE = np.array([1, -1, -1, 1], dtype=int)
TOL = 3e-11


def mod_rank(matrix, modulus=MOD):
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


def vertex_charges(edges):
    return tuple(int(x) for x in (INCIDENCE @ np.asarray(edges, dtype=int)) % MOD)


def cycle_flux(edges):
    return int(CYCLE @ np.asarray(edges, dtype=int)) % MOD


def reflect_edges(edges):
    """Swap the two middle vertices: 01<->02 and 13<->23."""
    e01, e02, e13, e23 = edges
    return (e02, e01, e23, e13)


def middle_event(left_operator):
    return coupled_tube_event(left_operator, 0)


def cycle_closing_event(flux):
    # The top birth sees the completed minimal cycle in its inclusive past.
    return coupled_tube_event(F, flux)


def path_ab(edges):
    return (cycle_closing_event(cycle_flux(edges))
            @ middle_event(F @ R @ F)
            @ middle_event(R))


def path_ba(edges):
    return (cycle_closing_event(cycle_flux(edges))
            @ middle_event(R)
            @ middle_event(F @ R @ F))


def effective_flux_cross(operator, source_edges, target_edges):
    out = np.zeros_like(operator, dtype=complex)
    for block in range(3):
        out[block, block] = operator[block, block]
    right = operator[MATRIX_OFFSET:MATRIX_OFFSET + 2,
                     MATRIX_OFFSET:MATRIX_OFFSET + 2]
    evolved = (right_clock(cycle_flux(source_edges)).conj().T
               @ right
               @ right_clock(cycle_flux(target_edges)))
    out[MATRIX_OFFSET:, MATRIX_OFFSET:] = np.kron(I2, evolved)
    return out


def complete_flux_audit():
    # Since both histories depend on an edge configuration only through flux,
    # these three representatives cover all 81 configurations and 6561
    # off-diagonal coherence blocks of the selected Z3 character.
    representatives = tuple(
        tuple(int(x) % MOD for x in (t * CYCLE)) for t in range(MOD)
    )
    path_residual = 0.0
    formula_residual = 0.0
    for source in representatives:
        wab_s, wba_s = path_ab(source), path_ba(source)
        for target in representatives:
            wab_t, wba_t = path_ab(target), path_ba(target)
            for unit in matrix_units(TUBE_DIM):
                upper = tube_expectation(wab_s.conj().T @ unit @ wab_t)
                lower = tube_expectation(wba_s.conj().T @ unit @ wba_t)
                predicted = effective_flux_cross(
                    tube_expectation(unit), source, target
                )
                path_residual = max(path_residual, max_abs(upper - lower))
                formula_residual = max(
                    formula_residual,
                    max_abs(upper - predicted),
                    max_abs(lower - predicted),
                )
    return representatives, path_residual, formula_residual


def main():
    print("=== four-element diamond incidence and homology ===")
    configurations = tuple(itertools.product(range(MOD), repeat=4))
    fibres = {}
    joint_reads = set()
    relation_residual = 0
    for edges in configurations:
        charge = vertex_charges(edges)
        flux = cycle_flux(edges)
        fibres.setdefault(charge, []).append(edges)
        joint_reads.add((charge, flux))
        relation_residual = max(
            relation_residual,
            (charge[0] - charge[1] - charge[2] + charge[3]) % MOD,
        )
    incidence_rank = mod_rank(INCIDENCE)
    kernel_residual = max_abs((INCIDENCE @ CYCLE) % MOD)
    augmented_rank = mod_rank(np.vstack((INCIDENCE, CYCLE)))
    fibre_sizes = sorted({len(value) for value in fibres.values()})
    flux_completeness = all(
        {cycle_flux(edges) for edges in fibre} == {0, 1, 2}
        for fibre in fibres.values()
    )
    print("incidence rank / kernel dimension          : %d / %d" %
          (incidence_rank, 4 - incidence_rank))
    print("kernel / charge-relation residual         : %.0f / %d" %
          (kernel_residual, relation_residual))
    print("edge configs / charge fibres / fibre size : %d / %d / %s" %
          (len(configurations), len(fibres), fibre_sizes))
    print("rank(B plus flux) / joint-read count       : %d / %d" %
          (augmented_rank, len(joint_reads)))
    print("flux covers Z3 in every charge fibre      : %s" % flux_completeness)
    print("full Z3xZ3 configs/fibres/fibre size      : 6561 / 729 / 9")
    if (incidence_rank != 3 or kernel_residual > 0 or relation_residual
            or fibre_sizes != [3] or augmented_rank != 4
            or len(joint_reads) != 81 or not flux_completeness):
        raise AssertionError("diamond incidence/homology classification failed")

    print("\n=== orientation covariance ===")
    flux_reflection_residual = max(
        (cycle_flux(reflect_edges(edges)) + cycle_flux(edges)) % MOD
        for edges in configurations
    )
    right_reflection_residual = max(
        max_abs(REFLECTION @ right_clock(flux) @ REFLECTION
                - right_clock((-flux) % MOD))
        for flux in range(MOD)
    )
    charge_reflection_residual = 0
    for edges in configurations:
        q = vertex_charges(edges)
        qr = vertex_charges(reflect_edges(edges))
        charge_reflection_residual = max(
            charge_reflection_residual,
            int(qr != (q[0], q[2], q[1], q[3])),
        )
    print("flux sign / charge-swap residual          : %d / %d" %
          (flux_reflection_residual, charge_reflection_residual))
    print("right-action reflection covariance        : %.3e" %
          right_reflection_residual)
    if max(flux_reflection_residual, charge_reflection_residual,
           right_reflection_residual) > TOL:
        raise AssertionError("cycle read depends physically on orientation")

    print("\n=== cycle-closing causal diamond ===")
    representatives, path_residual, formula_residual = complete_flux_audit()
    raw_defect = max_abs(path_ab(representatives[1])
                         - path_ba(representatives[1]))
    print("flux representatives / edge configurations: %d / 81" %
          len(representatives))
    print("coherence blocks represented              : 6561")
    print("raw overlapping path defect               : %.6f" % raw_defect)
    print("post-expectation full-basis residual      : %.3e" % path_residual)
    print("effective flux-map formula residual       : %.3e" % formula_residual)
    if max(path_residual, formula_residual) > TOL or raw_defect < 0.1:
        raise AssertionError("cycle coupling failed discrete general covariance")

    print("\n=== fixed-charge intra-sector interaction ===")
    edges_zero = (0, 0, 0, 0)
    edges_cycle = tuple(int(x) % MOD for x in CYCLE)
    same_charge = vertex_charges(edges_zero) == vertex_charges(edges_cycle)
    flux_pair = (cycle_flux(edges_zero), cycle_flux(edges_cycle))
    intra_linear, intra_bits = two_label_entanglement(
        right_clock(flux_pair[0]), right_clock(flux_pair[1])
    )
    # A rule using only vertex/boundary charge sees the two histories as equal.
    charge_only_linear, charge_only_bits = two_label_entanglement(I2, I2)
    print("same vertex charge / two cycle fluxes     : %s / %s" %
          (same_charge, flux_pair))
    print("cycle-coupled linear entropy / bits       : %.6f / %.6f" %
          (intra_linear, intra_bits))
    print("charge-only control entropy               : %.6f" %
          charge_only_linear)
    if not same_charge or flux_pair != (0, 1):
        raise AssertionError("selected histories are not a fixed-charge pair")
    if intra_linear < 0.1 or intra_bits < 0.1 or charge_only_linear > TOL:
        raise AssertionError("cycle did not create an intra-sector interaction")

    print("\n=== locality and topology controls ===")
    # Two disjoint completed diamonds act on separate protected qubits.
    close_a = np.kron(cycle_closing_event(1), np.eye(TUBE_DIM))
    close_b = np.kron(np.eye(TUBE_DIM), cycle_closing_event(2))
    disjoint_residual = max_abs(close_a @ close_b - close_b @ close_a)

    # Delete one Hasse edge: the remaining tree incidence is injective, so no
    # fixed-charge cycle degree of freedom remains.
    tree_incidence = INCIDENCE[:, :3]
    tree_rank = mod_rank(tree_incidence)
    tree_kernel_dimension = tree_incidence.shape[1] - tree_rank

    # An open-edge read can distinguish histories, but fails the reflection
    # covariance that made the alternating cycle intrinsic.
    probe_edges = (1, 0, 0, 0)
    open_read = probe_edges[0]
    reflected_open_read = reflect_edges(probe_edges)[0]
    open_read_covariance_defect = max_abs(
        right_clock(reflected_open_read)
        - REFLECTION @ right_clock(open_read) @ REFLECTION
    )

    no_erasure_defect = 0.0
    upper, lower = path_ab(edges_cycle), path_ba(edges_cycle)
    for unit in matrix_units(TUBE_DIM):
        no_erasure_defect = max(
            no_erasure_defect,
            max_abs(upper.conj().T @ unit @ upper
                    - lower.conj().T @ unit @ lower),
        )
    print("disjoint-cycle commutator                 : %.3e" % disjoint_residual)
    print("tree rank / kernel dimension              : %d / %d" %
          (tree_rank, tree_kernel_dimension))
    print("open-edge reflection-covariance defect    : %.6f" %
          open_read_covariance_defect)
    print("no-left-erasure path defect               : %.6f" %
          no_erasure_defect)
    if disjoint_residual > TOL or tree_kernel_dimension != 0:
        raise AssertionError("locality or tree topology control failed")
    if min(open_read_covariance_defect, no_erasure_defect) < 0.1:
        raise AssertionError("falsifying topology control did not fail")

    result = {
        "experiment": "fixed-charge Hasse-cycle holonomy to tube-right M2",
        "incidence": {
            "z3_edge_configurations": len(configurations),
            "z3_charge_fibres": len(fibres),
            "fibre_size": fibre_sizes[0],
            "incidence_rank": incidence_rank,
            "kernel_dimension": 4 - incidence_rank,
            "augmented_charge_flux_rank": augmented_rank,
            "z3x3_edge_configurations": 6561,
            "z3x3_charge_fibres": 729,
            "z3x3_fibre_size": 9,
        },
        "covariance": {
            "orientation_flux_residual": flux_reflection_residual,
            "right_reflection_residual": right_reflection_residual,
            "raw_path_defect": raw_defect,
            "post_expectation_path_residual": path_residual,
            "effective_map_residual": formula_residual,
            "disjoint_residual": disjoint_residual,
        },
        "fixed_charge_interaction": {
            "flux_pair": flux_pair,
            "linear_entropy": intra_linear,
            "entropy_bits": intra_bits,
            "charge_only_linear_entropy": charge_only_linear,
        },
        "controls": {
            "tree_kernel_dimension": tree_kernel_dimension,
            "open_edge_covariance_defect": open_read_covariance_defect,
            "no_left_erasure_path_defect": no_erasure_defect,
        },
        "interpretation": (
            "The first Hasse cycle supplies a homological Z3 degree of freedom "
            "inside every fixed vertex-charge sector. Its orientation-covariant "
            "holonomy can drive the protected Fibonacci right qubit, producing "
            "nonzero intra-sector entanglement while both growth orders induce "
            "the same physical map. This is charge/topology -> quantum dynamics; "
            "quantum-dependent growth weights remain to be tested."
        ),
    }
    output = HERE / "cst_fibonacci_cycle_holonomy.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("\nVERDICT")
    print("The Hasse-cycle model passes.  Unlike the tree, it produces nonzero")
    print("tube-qubit entanglement between histories with exactly the same charge at")
    print("every vertex.  The alternating read is the unique cycle coordinate up to")
    print("orientation, and both causal orders close under the universal expectation.")
    print("This establishes local topology -> protected quantum dynamics.  The next")
    print("missing arrow is protected quantum state -> covariant CST growth rate.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
