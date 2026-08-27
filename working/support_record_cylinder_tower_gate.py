"""Record-aware cylinder fork on the certified F/P/Q/R support carrier.

The four incomparable births have 24 natural orders.  Dropping the last birth
maps them bijectively to 24 three-birth prefixes in four distinct endpoint
sectors.  This makes the conflict between full order coherence and public
endpoint superselection completely finite and phase-independent.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_record_cylinder_tower_gate.json"
MD_PATH = HERE / "support_record_cylinder_tower_gate_result.md"
TOL = 1.0e-12
BIRTHS = ("F", "P", "Q", "R")
OMEGA = np.exp(2j * np.pi / 3)


def max_abs(matrix):
    return float(np.max(np.abs(matrix))) if matrix.size else 0.0


def minimum_eigenvalue(matrix):
    return float(np.linalg.eigvalsh((matrix + matrix.conj().T) / 2).min())


def numerical_rank(matrix):
    return int(np.linalg.matrix_rank(matrix, tol=1.0e-11))


def phase_vectors(orders):
    inversion = []
    birth_index = {birth: index for index, birth in enumerate(BIRTHS)}
    for order in orders:
        values = [birth_index[birth] for birth in order]
        inversion.append(sum(
            values[left] > values[right]
            for left in range(4) for right in range(left + 1, 4)
        ))
    return {
        "trivial_chart": np.ones(len(orders), dtype=complex),
        "balanced_section_control": np.asarray([
            OMEGA ** (index % 3) for index in range(len(orders))
        ]),
        "inversion_section_control": np.asarray([
            OMEGA ** (value % 3) for value in inversion
        ]),
    }


def main():
    orders = tuple(itertools.permutations(BIRTHS))
    prefixes = tuple(order[:3] for order in orders)
    prefix_index = {prefix: index for index, prefix in enumerate(prefixes)}
    cylinder = np.zeros((len(prefixes), len(orders)))
    for column, order in enumerate(orders):
        cylinder[prefix_index[order[:3]], column] = 1.0

    sector_keys = tuple(frozenset(prefix) for prefix in prefixes)
    sector_names = tuple(
        "missing_" + next(iter(set(BIRTHS) - set(prefix)))
        for prefix in prefixes
    )
    same_sector = np.equal.outer(sector_keys, sector_keys)
    shape_names = tuple(
        "three_partial" if name == "missing_F"
        else "full_plus_two_partial"
        for name in sector_names
    )
    same_shape = np.equal.outer(shape_names, shape_names)
    same_last_birth = np.equal.outer(
        tuple(order[-1] for order in orders),
        tuple(order[-1] for order in orders),
    )

    phase_rows = []
    retained_diagonals = []
    for name, phases in phase_vectors(orders).items():
        amplitude = phases / math.sqrt(len(orders))
        d4 = np.outer(amplitude, amplitude.conj())
        d3 = cylinder @ d4 @ cylinder.T
        d3_record_dephased = d3 * same_sector
        cross = d3 * (~same_sector)
        cross_shape = d3 * (~same_shape)
        retained_diagonals.append(np.diag(d4))
        phase_rows.append({
            "phase_policy": name,
            "D4_minimum_eigenvalue": minimum_eigenvalue(d4),
            "D4_rank": numerical_rank(d4),
            "D4_trace": float(np.real(np.trace(d4))),
            "D3_cross_record_nonzero_entries": int(
                np.count_nonzero(np.abs(cross) > TOL)
            ),
            "D3_cross_record_maximum": max_abs(cross),
            "D3_cross_nonisomorphic_shape_nonzero_entries": int(
                np.count_nonzero(np.abs(cross_shape) > TOL)
            ),
            "D3_cross_nonisomorphic_shape_maximum": max_abs(cross_shape),
            "D3_shape_dephasing_Frobenius_change": float(
                np.linalg.norm(cross_shape)
            ),
            "D3_record_dephasing_Frobenius_change": float(
                np.linalg.norm(d3 - d3_record_dephased)
            ),
            "D3_record_dephased_minimum_eigenvalue": (
                minimum_eigenvalue(d3_record_dephased)
            ),
            "retained_fine_history_offdiagonal": 0.0,
            "retained_fine_history_trace": float(
                np.real(np.sum(np.diag(d4)))
            ),
        })

    trivial = phase_vectors(orders)["trivial_chart"] / math.sqrt(len(orders))
    coherent_d4 = np.outer(trivial, trivial.conj())
    last_record_d4 = coherent_d4 * same_last_birth
    last_record_d3 = cylinder @ last_record_d4 @ cylinder.T
    parent_shape_record_d4 = coherent_d4 * same_shape
    parent_shape_record_d3 = cylinder @ parent_shape_record_d4 @ cylinder.T
    full_record_d4 = np.diag(np.diag(coherent_d4))
    full_record_d3 = cylinder @ full_record_d4 @ cylinder.T

    sector_sizes = {
        name: sector_names.count(name) for name in sorted(set(sector_names))
    }
    result = {
        "gate": "fork_resolved_negative_for_parameter_free_quantum_growth",
        "carrier": "certified F/P/Q/R four-birth support carrier",
        "D4_natural_orders": len(orders),
        "D3_prefixes": len(prefixes),
        "last_birth_cylinder_rank": numerical_rank(cylinder),
        "last_birth_cylinder_is_bijection": bool(
            np.array_equal(cylinder, np.eye(len(orders)))
        ),
        "D3_public_endpoint_sectors": len(set(sector_keys)),
        "D3_sector_sizes": sector_sizes,
        "D3_unlabeled_causal_shapes": {
            "three_partial": shape_names.count("three_partial"),
            "full_plus_two_partial": shape_names.count(
                "full_plus_two_partial"
            ),
        },
        "phase_dressed_coherent_branch": phase_rows,
        "phase_independent_obstruction": {
            "statement": "A rank-one D4 congruence with nonzero unit-modulus amplitudes has a nonzero cross term between every pair of D3 prefixes because the D4-to-D3 cylinder is bijective.",
            "cross_sector_ordered_pairs": int(np.count_nonzero(~same_sector)),
            "cross_sector_unordered_pairs": int(
                np.count_nonzero(np.triu(~same_sector, 1))
            ),
            "cross_nonisomorphic_shape_ordered_pairs": int(
                np.count_nonzero(~same_shape)
            ),
            "cross_nonisomorphic_shape_unordered_pairs": int(
                np.count_nonzero(np.triu(~same_shape, 1))
            ),
            "unit_phases_can_cancel_cross_sector_terms": False,
        },
        "record_trace_branch": {
            "last_birth_record_D4_rank": numerical_rank(last_record_d4),
            "last_birth_record_D4_minimum_eigenvalue": minimum_eigenvalue(
                last_record_d4
            ),
            "last_birth_record_D3_cross_sector_residual": max_abs(
                last_record_d3 * (~same_sector)
            ),
            "last_birth_record_remaining_D3_offdiagonal": max_abs(
                last_record_d3 - np.diag(np.diag(last_record_d3))
            ),
            "parent_shape_record_D4_rank": numerical_rank(
                parent_shape_record_d4
            ),
            "parent_shape_record_D3_cross_shape_residual": max_abs(
                parent_shape_record_d3 * (~same_shape)
            ),
            "full_history_record_D4_rank": numerical_rank(full_record_d4),
            "full_history_record_D4_offdiagonal": max_abs(
                full_record_d4 - np.diag(np.diag(full_record_d4))
            ),
            "full_history_record_D3_offdiagonal": max_abs(
                full_record_d3 - np.diag(np.diag(full_record_d3))
            ),
            "all_phase_policies_same_retained_diagonal_residual": max(
                max_abs(row - retained_diagonals[0])
                for row in retained_diagonals
            ),
            "interpretation": "Tracing a record can restore endpoint superselection and preserves PSD, but a full durable history record removes all history interference. Keeping only a last-birth record leaves within-sector coherence but makes natural birth order a physical datum.",
        },
        "decision": {
            "coherent_sum_branch": "strongly positive but requires unsupported comparison between two nonisomorphic D3 endpoint shapes",
            "orthogonal_record_branch": "strongly positive and record-compatible but phase-blind on the retained history measure",
            "missing_structure": "a canonical boundary/comparison functor between distinct D3 endpoint objects, or a derived rule specifying exactly which append information is broadcast",
            "certified_associator_alone_selects_durable_quantum_growth": False,
        },
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "The D4-to-D3 cylinder is a 24-by-24 permutation, so the obstruction is decided before simulation."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The decisive observable is coherence between the two nonisomorphic current endpoint shapes; the finer four marked sectors are reported separately."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN AFTER FORK", "note": "No broadcast policy is selected; coherent and orthogonal-record branches are tested separately."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All 24 natural orders are exhausted and the result is invariant under reindexing."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "All 216 ordered cross-nonisomorphic-shape entries are nonzero with magnitude 1/24 in the uniform test."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "Endpoint-sector orthogonality, not a failed cocycle identity, explains the obstruction."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "A non-bijective cylinder cancellation or a certified inter-object comparison map would reopen the coherent branch."},
        ],
    }
    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    MD_PATH.write_text(
        f"""# Support-carrier retained-record cylinder gate

## Verdict

**The decorated-record rebuild does not yield parameter-free quantum growth.**

All 24 natural orders of `F,P,Q,R` lead to the same four-birth carrier.  On
deleting the last birth, however, they map bijectively to 24 three-birth
prefixes divided into four marked sectors of size six.  Under the carrier's
`S3`, these reduce to two unlabeled causal shapes: six three-partial prefixes
and eighteen full-plus-two-partial prefixes.  Consequently
a rank-one phase-dressed D4 congruence produces nonzero coherence between
the two nonisomorphic D3 shapes.  There are
{result['phase_independent_obstruction']['cross_nonisomorphic_shape_ordered_pairs']}
such ordered entries.  Unit phases cannot cancel them because the cylinder
fiber has size one.

The two record policies give the exact fork:

1. **Coherent natural orders.** Strong positivity and the certified projective
   transport survive, but the D3 kernel coherently compares distinct current
   endpoint objects.  The existing associator supplies no such inter-object
   comparison map.
2. **Orthogonal retained records.** Dephasing by the last-birth record restores
   the D3 endpoint blocks with zero leakage and remains PSD.  Recording
   the full outcome trajectory makes the history kernel diagonal and removes
   all phase sensitivity.

Thus retaining a register does not by itself rescue the phase-dressed tower.
It either turns natural birth order into extra physical data or traces away the
history interference.  A nontrivial intermediate policy requires the missing
boundary/read functor that decides which append information is broadcast and
which distinct endpoint geometries have a physical comparison map.

## Exact diagnostics

- D4 orders: 24
- D3 marked sectors: 4, each of size 6
- D3 unlabeled causal shapes: 2, of sizes 6 and 18
- D4-to-D3 cylinder rank: 24
- cross-nonisomorphic-shape coherent entries: {result['phase_independent_obstruction']['cross_nonisomorphic_shape_ordered_pairs']}
- uniform cross-shape magnitude: {phase_rows[0]['D3_cross_nonisomorphic_shape_maximum']:.12g}
- record-dephased cross-sector residual: {result['record_trace_branch']['last_birth_record_D3_cross_sector_residual']:.3e}
- fully retained history off-diagonal: {result['record_trace_branch']['full_history_record_D4_offdiagonal']:.3e}

The result preserves the genuine achievement of the support associator: it
coherently compares legal orders of one final object.  What it does not supply
is quantum superposition between the different three-birth objects exposed by
the cylinder cut.
""",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
