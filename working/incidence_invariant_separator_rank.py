"""Predictive-rank census over true incidence-cokernel sectors.

The parent is the first nontrivial causal separator: a two-event chain with
one Hasse edge.  Its unsigned incidence cokernel over Z3 gives one Z3 label
per component of the physical charge group G=Z3 x Z3.  We retain all nine
ambient sectors for the census and separately identify the sector actually
generated from the neutral CST seed.

No unique quantum read is assumed.  The exact existing growth transfer is
audited with fully resolved child states, a coherent public-cokernel read, and
an incoherent/classical public-cokernel read.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import conserved_flow_closure as flow  # noqa: E402
import joint_geometry_charge_cp as joint  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


MOD = 3
TOL = 1.0e-10
GROUP = joint.GROUP
ELEMENTS = tuple(tuple(int(v) for v in item) for item in joint.ELEMENTS)


def rref_mod3(matrix):
    work = np.asarray(matrix, dtype=int).copy() % MOD
    pivots = []
    row = 0
    for column in range(work.shape[1]):
        pivot = next(
            (candidate for candidate in range(row, work.shape[0])
             if work[candidate, column]),
            None,
        )
        if pivot is None:
            continue
        work[[row, pivot]] = work[[pivot, row]]
        work[row] = work[row] * pow(int(work[row, column]), -1, MOD) % MOD
        for candidate in range(work.shape[0]):
            if candidate != row and work[candidate, column]:
                work[candidate] = (
                    work[candidate]
                    - work[candidate, column] * work[row]
                ) % MOD
        pivots.append(column)
        row += 1
        if row == work.shape[0]:
            break
    return work, tuple(pivots)


def nullspace_mod3(matrix):
    """Deterministic basis for the right nullspace over F3."""
    reduced, pivots = rref_mod3(matrix)
    free = [column for column in range(reduced.shape[1])
            if column not in pivots]
    basis = []
    for free_column in free:
        vector = np.zeros(reduced.shape[1], dtype=int)
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row, free_column] % MOD
        basis.append(vector)
    return np.asarray(basis, dtype=int)


def incidence_matrix(mask, n):
    edges = flow.hasse_edges(mask, n)
    matrix = np.zeros((n, len(edges)), dtype=int)
    for column, (first, second) in enumerate(edges):
        matrix[first, column] = 1
        matrix[second, column] = 1
    return matrix, edges


def cokernel_basis(mask, n):
    matrix, _edges = incidence_matrix(mask, n)
    # A cokernel character y satisfies y^T B=0, hence B^T y=0.
    return nullspace_mod3(matrix.T)


def syndrome(mask, charges):
    basis = cokernel_basis(mask, len(charges))
    components = np.asarray([ELEMENTS[value] for value in charges], dtype=int)
    values = []
    for coordinate in range(2):
        values.extend(int(value) for value in
                      (basis @ components[:, coordinate]) % MOD)
    return tuple(values)


def matrix_rank(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    scale = max(1.0, float(singular[0]) if singular.size else 0.0)
    return int(np.sum(singular > TOL * scale)), singular


def aggregate(children, transfer, key_function, mode):
    keys = [key_function(state) for state in children]
    unique = sorted(set(keys), key=repr)
    index = {key: position for position, key in enumerate(unique)}
    dtype = complex if mode == "amplitude" else float
    output = np.zeros((len(unique), transfer.shape[1]), dtype=dtype)
    for row, key in enumerate(keys):
        if mode == "amplitude":
            output[index[key]] += transfer[row]
        elif mode == "probability":
            output[index[key]] += np.abs(transfer[row]) ** 2
        elif mode == "support":
            output[index[key]] = np.maximum(
                output[index[key]], np.abs(transfer[row]) > TOL
            )
        else:
            raise ValueError(mode)
    if mode == "probability":
        totals = output.sum(axis=0)
        output[:, totals > TOL] /= totals[totals > TOL]
    return output, unique


def rank_rows(matrix, parent_states, sector_indices):
    rows = {}
    for key, columns in sector_indices.items():
        selected = matrix[:, columns]
        rank, singular = matrix_rank(selected)
        rows[str(key)] = {
            "parent_count": len(columns),
            "rank": rank,
            "singular_values": [float(value) for value in singular],
        }
    return rows


def rank_spectrum(rows):
    counts = {}
    for row in rows.values():
        key = str(row["rank"])
        counts[key] = counts.get(key, 0) + 1
    return counts


def column_profile_classes(matrix, states):
    classes = []
    for column, state in enumerate(states):
        for row in classes:
            if np.allclose(matrix[:, column], matrix[:, row["representative"]],
                           atol=1.0e-10, rtol=1.0e-10):
                row["members"].append(list(state[1]))
                break
        else:
            classes.append({
                "representative": column,
                "members": [list(state[1])],
            })
    return [{"members": row["members"]} for row in classes]


def main():
    raw_chain = growth.child_mask(0, 1, 1)
    chain_mask, _permutation, _automorphisms = growth.canon_poset(raw_chain, 2)
    matrix, edges = incidence_matrix(chain_mask, 2)
    basis = cokernel_basis(chain_mask, 2)

    ambient = [
        (chain_mask, (first, second))
        for first in range(GROUP.order)
        for second in range(GROUP.order)
    ]
    sectors = {}
    for index, state in enumerate(ambient):
        sectors.setdefault(syndrome(*state), []).append(index)

    generated, _transfers, _events = growth.build_growth(GROUP, 2)
    generated_chain = [state for state in generated[2] if state[0] == chain_mask]
    generated_syndromes = sorted({syndrome(*state) for state in generated_chain})

    invariance_failures = []
    for state in ambient:
        mask, charges = state
        before = syndrome(mask, charges)
        for element in range(GROUP.order):
            shifted = flow.flow_target(mask, charges, edges[0], element, "incidence")
            after = syndrome(mask, shifted)
            if before != after:
                invariance_failures.append({
                    "state": list(charges), "element": element,
                    "before": list(before), "after": list(after),
                })

    children, transfer, event_count = growth.grow_transfer(GROUP, ambient)
    resolved_amplitude = transfer
    resolved_probability = np.abs(transfer) ** 2
    probability_totals = resolved_probability.sum(axis=0)
    resolved_probability[:, probability_totals > TOL] /= (
        probability_totals[probability_totals > TOL]
    )

    public_key = lambda state: (state[0], syndrome(*state))
    geometry_key = lambda state: state[0]
    public_amplitude, public_keys = aggregate(
        children, transfer, public_key, "amplitude"
    )
    public_probability, _ = aggregate(
        children, transfer, public_key, "probability"
    )
    public_support, _ = aggregate(children, transfer, public_key, "support")
    geometry_probability, geometry_keys = aggregate(
        children, transfer, geometry_key, "probability"
    )

    reads = {
        "resolved_amplitude": resolved_amplitude,
        "resolved_probability": resolved_probability,
        "public_cokernel_amplitude": public_amplitude,
        "public_cokernel_probability": public_probability,
        "public_cokernel_support": public_support,
        "geometry_probability": geometry_probability,
    }
    read_rows = {}
    for name, read in reads.items():
        rows = rank_rows(read, ambient, sectors)
        read_rows[name] = {
            "shape": list(read.shape),
            "rank_spectrum_over_nine_parent_sectors": rank_spectrum(rows),
            "sectors": rows,
        }

    # Horizon control on the actually generated (trivial-cokernel) sector.
    chain_children, chain_t1, chain_events1 = growth.grow_transfer(
        GROUP, generated_chain
    )
    grandchildren, chain_next, chain_events2 = growth.grow_transfer(
        GROUP, chain_children
    )
    chain_t2 = chain_next @ chain_t1
    horizon_reads = {}
    for horizon, final_states, matrix_read in (
            (1, chain_children, chain_t1),
            (2, grandchildren, chain_t2)):
        public_amp, horizon_public_keys = aggregate(
            final_states, matrix_read, public_key, "amplitude"
        )
        public_prob, _ = aggregate(
            final_states, matrix_read, public_key, "probability"
        )
        public_sup, _ = aggregate(
            final_states, matrix_read, public_key, "support"
        )
        geom_prob, horizon_geometry_keys = aggregate(
            final_states, matrix_read, geometry_key, "probability"
        )
        horizon_reads[str(horizon)] = {
            "final_state_count": len(final_states),
            "public_key_count": len(horizon_public_keys),
            "geometry_count": len(horizon_geometry_keys),
            "resolved_amplitude_rank": matrix_rank(matrix_read)[0],
            "public_cokernel_amplitude_rank": matrix_rank(public_amp)[0],
            "public_cokernel_probability_rank": matrix_rank(public_prob)[0],
            "public_cokernel_support_rank": matrix_rank(public_sup)[0],
            "geometry_probability_rank": matrix_rank(geom_prob)[0],
            "public_probability_profile_classes": column_profile_classes(
                public_prob, generated_chain
            ),
            "public_amplitude_profile_class_count": len(
                column_profile_classes(public_amp, generated_chain)
            ),
        }

    trivial = (0, 0)
    result = {
        "experiment": "incidence-invariant causal-separator predictive rank",
        "parent_geometry": {
            "name": "two-event chain",
            "mask": chain_mask,
            "hasse_edges": [list(edge) for edge in edges],
            "unsigned_incidence_matrix": matrix.tolist(),
            "cokernel_basis_per_Z3_coordinate": basis.tolist(),
            "cokernel_dimension_per_Z3_coordinate": int(len(basis)),
        },
        "ambient_parent_states": len(ambient),
        "cokernel_sector_count": len(sectors),
        "states_per_sector": sorted({len(value) for value in sectors.values()}),
        "incidence_translation_checks": len(ambient) * GROUP.order,
        "incidence_invariance_failures": invariance_failures,
        "generated_from_neutral_seed": {
            "chain_state_count": len(generated_chain),
            "occupied_syndromes": [list(value) for value in generated_syndromes],
            "occupies_only_trivial_cokernel_sector": (
                generated_syndromes == [trivial]
            ),
        },
        "one_step_growth": {
            "raw_event_count": event_count,
            "distinct_child_states": len(children),
            "public_child_keys": len(public_keys),
            "child_geometries": len(geometry_keys),
            "reads": read_rows,
        },
        "generated_trivial_sector_horizon_control": {
            "raw_event_counts": [chain_events1, chain_events2],
            "horizons": horizon_reads,
            "rank2_public_probability_stable_through_two_steps": all(
                row["public_cokernel_probability_rank"] == 2
                for row in horizon_reads.values()
            ),
        },
        "premortem": {
            "analytical_test_first": "clean: invariant and reachable sector derived exactly",
            "observable_well_defined": (
                "clean: resolved, coherent-public and classical-public reads "
                "are reported separately"
            ),
            "new_assumption": (
                "clean for census; no one read is promoted to a unique quantum law"
            ),
            "algorithm_artifact": "clean: canonical exact enumeration, no sampling",
            "effect_scale": "clean: algebraic ranks, not statistical effect sizes",
            "simplest_alternative": (
                "controlled by geometry-only and support-only reads"
            ),
            "falsifier": (
                "rank growth or failure of invariant-sector closure rejects "
                "bounded invariant-conditioned memory"
            ),
        },
        "decision": {
            "cokernel_is_incidence_invariant": not invariance_failures,
            "nine_ambient_superselection_sectors": len(sectors) == 9,
            "neutral_CST_selects_one_sector": generated_syndromes == [trivial],
            "variable_rank_translation_obstruction_removed": True,
            "incidence_invariant_alone_is_predictively_sufficient": False,
            "unique_quantum_predictive_read_selected": False,
            "bounded_all_stage_fiber_proved": False,
        },
    }

    output = HERE / "incidence_invariant_separator_rank.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("chain edges", edges, "cokernel basis", basis.tolist())
    print("ambient sectors", len(sectors), "sizes", result["states_per_sector"])
    print("incidence invariance failures", len(invariance_failures))
    print("generated syndromes", generated_syndromes)
    print("children", len(children), "public keys", len(public_keys),
          "geometries", len(geometry_keys))
    for name, row in read_rows.items():
        print("%-30s shape=%s ranks=%s" % (
            name, row["shape"], row["rank_spectrum_over_nine_parent_sectors"]
        ))
    print("trivial-sector horizon control", {
        horizon: {
            "states": row["final_state_count"],
            "public_probability_rank": row["public_cokernel_probability_rank"],
            "public_amplitude_rank": row["public_cokernel_amplitude_rank"],
            "support_rank": row["public_cokernel_support_rank"],
        }
        for horizon, row in horizon_reads.items()
    })
    print(json.dumps(result["decision"], indent=2))
    print("saved", output)


if __name__ == "__main__":
    main()
