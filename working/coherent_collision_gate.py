"""Analytic gate for coherent, overlapping, same-child incidence collisions."""

import functools
import itertools
import json
from pathlib import Path

import numpy as np

import conserved_flow_closure as closure
import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


GROUP = joint.GROUP


def mask_blocks(states):
    blocks = {}
    for index, (mask, _) in enumerate(states):
        blocks.setdefault(mask, []).append(index)
    return blocks


def child_event(mask, charges, ideal, maxima, decorations):
    n = len(charges)
    raw_mask = growth.child_mask(mask, n, ideal)
    child_mask, permutation, automorphisms = growth.canon_poset(raw_mask, n + 1)
    raw = list(charges) + [0]
    qnew = 0
    for vertex, decoration in zip(maxima, decorations):
        raw[vertex] = int(GROUP.add[raw[vertex], decoration])
        qnew = int(GROUP.add[qnew, decoration])
    raw[n] = qnew
    child_charge = growth.canonical_charge(
        raw, permutation, automorphisms, GROUP.order)
    return (child_mask, child_charge)


@functools.lru_cache(maxsize=None)
def histories(mask, charges, support_edges):
    """Raw overlapping histories grouped only after canonical child burial."""
    support_vertices = set().union(*(set(edge) for edge in support_edges))
    grouped = {}
    raw_count = 0
    for ideal, maxima in growth.ideals_and_maxelts(mask, len(charges)):
        if support_vertices.isdisjoint(maxima):
            continue
        for decorations in itertools.product(range(GROUP.order), repeat=len(maxima)):
            child = child_event(mask, charges, ideal, maxima, decorations)
            amplitude = growth.event_weight(GROUP, charges, maxima, decorations)
            label = (ideal, tuple(maxima), decorations)
            grouped.setdefault(child, []).append((label, amplitude))
            raw_count += 1
    return grouped, raw_count


def incidence_neighbors(mask, local_states):
    """For each ordered state pair, collect every Hasse support realizing it."""
    lookup = {charges: row for row, (_, charges) in enumerate(local_states)}
    supports = {}
    multiplicities = {}
    for row, (_, charges) in enumerate(local_states):
        for edge in closure.hasse_edges(mask, len(charges)):
            for element in range(1, GROUP.order):
                target = closure.flow_target(mask, charges, edge, element,
                                             "incidence")
                column = lookup[target]
                if column == row:
                    continue
                supports.setdefault((row, column), set()).add(edge)
                multiplicities[(row, column)] = (
                    multiplicities.get((row, column), 0) + 1)
    return supports, multiplicities


def pair_collision(left_grouped, right_grouped):
    shared = set(left_grouped) & set(right_grouped)
    coherent = 0.0j
    matched = 0.0j
    phase_aligned = 0.0
    collision_pairs = 0
    cross_event_pairs = 0
    for child in shared:
        left = left_grouped[child]
        right = right_grouped[child]
        coherent += np.conj(sum(value for _, value in left)) * sum(
            value for _, value in right)
        phase_aligned += sum(abs(value) for _, value in left) * sum(
            abs(value) for _, value in right)
        right_by_label = {label: value for label, value in right}
        for label, value in left:
            if label in right_by_label:
                matched += np.conj(value) * right_by_label[label]
        collision_pairs += len(left) * len(right)
        cross_event_pairs += len(left) * len(right) - len(
            set(label for label, _ in left) & set(right_by_label))
    return (coherent, matched, phase_aligned, len(shared), collision_pairs,
            cross_event_pairs)


def audit_stage(states):
    total_matrix = np.zeros((len(states), len(states)), complex)
    matched_matrix = np.zeros_like(total_matrix)
    aligned_matrix = np.zeros_like(total_matrix)
    pair_count = shared_pair_count = cross_pair_count = 0
    shared_children = collision_pairs = cross_event_pairs = 0
    raw_histories = 0
    for mask, global_indices in mask_blocks(states).items():
        local = [states[index] for index in global_indices]
        supports, multiplicities = incidence_neighbors(mask, local)
        for left in range(len(local)):
            for right in range(left + 1, len(local)):
                left_support = tuple(sorted(supports.get((left, right), set())))
                right_support = tuple(sorted(supports.get((right, left), set())))
                if not left_support or not right_support:
                    continue
                pair_count += 1
                left_grouped, left_raw = histories(
                    mask, local[left][1], left_support)
                right_grouped, right_raw = histories(
                    mask, local[right][1], right_support)
                raw_histories += left_raw + right_raw
                (coherent, matched, aligned, child_count, pair_total,
                 cross_total) = pair_collision(left_grouped, right_grouped)
                multiplicity = 0.5 * (
                    multiplicities[(left, right)] +
                    multiplicities[(right, left)])
                i, j = global_indices[left], global_indices[right]
                total_matrix[i, j] += multiplicity * coherent
                total_matrix[j, i] += multiplicity * np.conj(coherent)
                matched_matrix[i, j] += multiplicity * matched
                matched_matrix[j, i] += multiplicity * np.conj(matched)
                aligned_matrix[i, j] += multiplicity * aligned
                aligned_matrix[j, i] += multiplicity * aligned
                shared_pair_count += int(child_count > 0)
                cross_pair_count += int(abs(coherent - matched) > 1e-12)
                shared_children += child_count
                collision_pairs += pair_total
                cross_event_pairs += cross_total

    total_norm = float(np.linalg.norm(total_matrix))
    matched_norm = float(np.linalg.norm(matched_matrix))
    cross_norm = float(np.linalg.norm(total_matrix - matched_matrix))
    active = abs(total_matrix) > 1e-12 * max(float(np.max(abs(total_matrix))), 1e-30)
    offdiagonal = ~np.eye(len(states), dtype=bool)
    active &= offdiagonal
    return dict(
        state_count=len(states), incidence_neighbor_pairs=pair_count,
        pairs_with_shared_child=shared_pair_count,
        pairs_with_cross_event_term=cross_pair_count,
        shared_canonical_children=shared_children,
        raw_history_uses=raw_histories,
        colliding_history_pairs=collision_pairs,
        cross_event_history_pairs=cross_event_pairs,
        coherent_matrix_norm=total_norm,
        orthogonal_label_matrix_norm=matched_norm,
        cross_event_matrix_norm=cross_norm,
        cross_event_relative_norm=(cross_norm / max(total_norm, 1e-30)),
        imaginary_relative_norm=(float(np.linalg.norm(total_matrix.imag)) /
                                 max(total_norm, 1e-30)),
        active_negative_real_fraction=(
            float(np.mean(total_matrix.real[active] < 0))
            if np.any(active) else 0.0),
        active_complex_fraction=(
            float(np.mean(abs(total_matrix.imag[active]) > 1e-12))
            if np.any(active) else 0.0),
        hermitian_residual=float(np.max(abs(total_matrix - total_matrix.conj().T))),
        coherent_matrix=total_matrix,
        matched_matrix=matched_matrix, phase_aligned_matrix=aligned_matrix)


def serializable(row):
    return {key: value for key, value in row.items()
            if key not in ("coherent_matrix", "matched_matrix",
                           "phase_aligned_matrix")}


def main():
    states, _, _ = growth.build_growth(GROUP, 3)
    results = {}
    matrices = {}
    for n in (2, 3):
        row = audit_stage(states[n])
        results[str(n)] = serializable(row)
        matrices[str(n)] = dict(coherent=row["coherent_matrix"],
                                matched=row["matched_matrix"],
                                aligned=row["phase_aligned_matrix"])
        print("stage %d: shared %d/%d, cross-term pairs %d, relative norm %.6f, complex %.6f" %
              (n, row["pairs_with_shared_child"],
               row["incidence_neighbor_pairs"],
               row["pairs_with_cross_event_term"],
               row["cross_event_relative_norm"],
               row["imaginary_relative_norm"]))
    gates = dict(
        shared_children_exist=all(row["pairs_with_shared_child"] > 0
                                  for row in results.values()),
        cross_event_interference_exists=all(
            row["pairs_with_cross_event_term"] > 0 and
            row["cross_event_relative_norm"] > 1e-6
            for row in results.values()),
        complex_or_signed_survives=all(
            row["active_complex_fraction"] > 0 or
            row["active_negative_real_fraction"] > 0
            for row in results.values()),
        hermitian=all(row["hermitian_residual"] < 1e-12
                      for row in results.values()))
    output = dict(
        experiment="coherent same-child incidence collision gate",
        definition=(
            "For incidence-neighbor parents, raw next-growth amplitudes are "
            "summed inside each canonical-child fibre before parent overlaps "
            "are formed. The orthogonal-label control retains only matched raw "
            "event labels."),
        stages=results, gates=gates, all_gates_pass=all(gates.values()))
    root = Path(__file__).parent
    path = root / "coherent_collision_gate.json"
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    np.savez_compressed(root / "coherent_collision_gate_matrices.npz",
                        stage2_coherent=matrices["2"]["coherent"],
                        stage2_matched=matrices["2"]["matched"],
                        stage2_aligned=matrices["2"]["aligned"],
                        stage3_coherent=matrices["3"]["coherent"],
                        stage3_matched=matrices["3"]["matched"],
                        stage3_aligned=matrices["3"]["aligned"])
    for name, passed in gates.items():
        print("PASS" if passed else "FAIL", name)
    print("ALL GATES", all(gates.values()))
    print("saved", path)


if __name__ == "__main__":
    main()
