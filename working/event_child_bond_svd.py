"""Rank gate for the retained support-overlapping event/child bond."""

import itertools
import json
import math
from pathlib import Path

import numpy as np

import conserved_flow_closure as closure
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


GROUP = joint.GROUP


def overlap_transfer(states):
    """Next-event amplitude matrix, retaining only events touching Hasse support."""
    n = len(states[0][1])
    columns = []
    children = set()
    raw_events = 0
    retained_events = 0
    for mask, charges in states:
        support = set().union(*(set(edge) for edge in closure.hasse_edges(mask, n)))
        column = {}
        for ideal, maxima in growth.ideals_and_maxelts(mask, n):
            count = GROUP.order ** len(maxima)
            raw_events += count
            if not support or support.isdisjoint(maxima):
                continue
            raw_mask = growth.child_mask(mask, n, ideal)
            child_mask, permutation, automorphisms = growth.canon_poset(
                raw_mask, n + 1)
            for decorations in itertools.product(
                    range(GROUP.order), repeat=len(maxima)):
                raw = list(charges) + [0]
                qnew = 0
                for vertex, decoration in zip(maxima, decorations):
                    raw[vertex] = int(GROUP.add[raw[vertex], decoration])
                    qnew = int(GROUP.add[qnew, decoration])
                raw[n] = qnew
                child_charge = growth.canonical_charge(
                    raw, permutation, automorphisms, GROUP.order)
                child = (child_mask, child_charge)
                amplitude = growth.event_weight(
                    GROUP, charges, maxima, decorations)
                column[child] = column.get(child, 0.0j) + amplitude
                children.add(child)
                retained_events += 1
        columns.append(column)
    children = sorted(children, key=lambda state: (
        state[0], growth.packed(state[1], GROUP.order)))
    index = {state: row for row, state in enumerate(children)}
    matrix = np.zeros((len(children), len(states)), complex)
    for column_index, column in enumerate(columns):
        for child, amplitude in column.items():
            matrix[index[child], column_index] = amplitude
    return matrix, children, dict(raw_events=raw_events,
                                  retained_events=retained_events,
                                  retained_children=len(children),
                                  nonzero_entries=int(np.count_nonzero(matrix)))


def spectrum_summary(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    if not len(singular) or singular[0] == 0:
        return dict(singular_values=[], rank=0, stable_rank=0.0,
                    entropy_effective_rank=0.0, energy_ranks={})
    tolerance = max(1e-10 * singular[0], 1e-12)
    rank = int(np.sum(singular > tolerance))
    squared = singular ** 2
    probabilities = squared / np.sum(squared)
    entropy = -float(np.sum(probabilities[probabilities > 0] *
                            np.log(probabilities[probabilities > 0])))
    cumulative = np.cumsum(probabilities)
    energy_ranks = {
        str(target): int(np.searchsorted(cumulative, target) + 1)
        for target in (0.9, 0.95, 0.99, 0.999)
    }
    return dict(
        singular_values=singular.tolist(), rank=rank,
        rank_fraction=rank / matrix.shape[1],
        stable_rank=float(np.sum(squared) / squared[0]),
        entropy_effective_rank=float(math.exp(entropy)),
        energy_ranks=energy_ranks,
        leading_ratios=(singular[:min(12, len(singular))] / singular[0]).tolist(),
        condition_nonzero=float(singular[0] / singular[rank - 1]))


def gram_controls(matrix, states):
    gram = matrix.conj().T @ matrix
    permutation = joint.common.j_permutation(states)
    j = np.eye(len(permutation))[permutation]
    return dict(
        min_eigenvalue=float(np.linalg.eigvalsh(gram)[0]),
        j_residual=float(np.max(abs(gram.conj() - j @ gram @ j.T))),
        offdiagonal_fraction=float(
            np.linalg.norm(gram - np.diag(np.diag(gram))) ** 2 /
            max(np.linalg.norm(gram) ** 2, 1e-30)))


def main():
    states, transfers, _ = growth.build_growth(GROUP, 4)
    rows = {}
    matrices = {}
    for n in (2, 3):
        matrix, children, counts = overlap_transfer(states[n])
        summary = spectrum_summary(matrix)
        full_summary = spectrum_summary(transfers[n])
        rows[str(n)] = dict(
            parent_states=len(states[n]), counts=counts,
            overlap_shape=list(matrix.shape), spectrum=summary,
            full_transfer_spectrum=full_summary,
            gram_controls=gram_controls(matrix, states[n]))
        matrices[str(n)] = matrix
        print("stage %d: overlap %s rank %d stable %.2f effective %.2f; r99 %d" %
              (n, matrix.shape, summary["rank"], summary["stable_rank"],
               summary["entropy_effective_rank"],
               summary["energy_ranks"]["0.99"]))

    # A finite-bond signal requires substantially sublinear effective ranks at
    # both available nontrivial training stages and a common modest 99% cap.
    rank_gate = bool(
        rows["2"]["spectrum"]["energy_ranks"]["0.99"] <= 8 and
        rows["3"]["spectrum"]["energy_ranks"]["0.99"] <= 32 and
        rows["3"]["spectrum"]["entropy_effective_rank"] <= 32 and
        rows["3"]["gram_controls"]["j_residual"] < 1e-10)
    candidate_ranks = sorted(set(
        [2, 4, 8, 16, 32,
         rows["2"]["spectrum"]["energy_ranks"]["0.99"],
         rows["3"]["spectrum"]["energy_ranks"]["0.99"]]))
    candidate_ranks = [rank for rank in candidate_ranks if rank <= 32]
    output = dict(
        experiment="support-overlapping event/child bond rank gate",
        definition=(
            "Rows are canonical next children; columns are current decorated "
            "states. Raw amplitudes are coherently summed within a child, but "
            "only events whose maximal support touches an existing Hasse edge "
            "are retained."),
        stages=rows, acceptance=dict(
            max_stage2_rank99=8, max_stage3_rank99=32,
            max_stage3_entropy_effective_rank=32,
            max_j_residual=1e-10),
        candidate_bond_ranks=candidate_ranks,
        finite_bond_gate_pass=rank_gate,
        next_step=("fit common truncated bond" if rank_gate else
                   "regroup: event/child bond is not finitely compressible"))
    root = Path(__file__).parent
    path = root / "event_child_bond_svd.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    np.savez_compressed(root / "event_child_bond_training.npz",
                        stage2=matrices["2"], stage3=matrices["3"])
    print("PASS" if rank_gate else "REJECT", "finite event/child bond gate")
    print("candidates", candidate_ranks)
    print("saved", path)


if __name__ == "__main__":
    main()
