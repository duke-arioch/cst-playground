"""Audit a specific native-new-edge/live-port identification; do not merge laws.

The obstruction assumes unchanged vertex gauge action and a receiver using
only its new Hasse-edge factors, with no added phase reference or older live
carrier. It is not a no-go for charged matter or general quantum transport.
"""
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_port_consuming_marked_core_growth_gate as ports

HERE = Path(__file__).resolve().parent
TOL = 1e-12


def main():
    group = np.array(list(itertools.product(range(3), repeat=2)), dtype=int)

    def gid(pair):
        pair = pair % 3
        return 3*pair[..., 0]+pair[..., 1]

    # Rerun the actual previously implemented tip update, not a lookalike.
    composition = ports.composition_geometry_audit()
    source = ports.append_pair(ports.append_pair(ports.genesis_state(), (0, 1)), (2, 3))
    first = ports.append_pair(source, (0, 2))
    second = ports.append_pair(first, (0, 2))
    before = ports.hasse_edges(first["ancestors"])
    after = ports.hasse_edges(second["ancestors"])
    new_edges = after-before
    first_in = [e for e in before if e[1] == 3]

    # Newborn gauge transformation acts as simultaneous translation on all
    # m incoming edge factors. Each orbit gives one trivial-character vector;
    # every other character has the same multiplicity, since action is free.
    ranks = []
    for m in range(1, 5):
        assignments = np.array(list(itertools.product(range(9), repeat=m)))
        values = group[assignments]
        relative = gid(values-values[:, :1, :])
        orbit_keys = {tuple(row) for row in relative}
        ranks.append({"incoming_edges": m, "raw_dimension": 9**m,
                      "newborn_character_sectors": 9,
                      "dimension_per_character_sector": len(orbit_keys)})

    shifts = []
    for g in group:
        x = np.zeros((9, 9), dtype=complex)
        x[gid(group+g), np.arange(9)] = 1
        shifts.append(x)
    projector = sum(shifts)/9
    one_edge_rank = int(np.linalg.matrix_rank(projector, tol=TOL))
    two_edge_projector = sum(np.kron(x, x) for x in shifts)/9
    two_edge_rank = int(np.linalg.matrix_rank(two_edge_projector, tol=TOL))

    # A desired identity transfer of a 9-dimensional mode must preserve this
    # reference entanglement. Averaging only the newborn gauge transformation
    # makes explicit what input-blind newborn covariance permits on one edge.
    bell = np.eye(9, dtype=complex).reshape(81)/3
    rho = np.outer(bell, bell.conj())
    transformed = [np.kron(np.eye(9), x) @ bell for x in shifts]
    twirled = sum(np.outer(v, v.conj()) for v in transformed)/9
    fidelity = float(np.vdot(bell, twirled @ bell).real)
    purity = float(np.trace(twirled @ twirled).real)
    distance = float(np.sum(abs(np.linalg.eigvalsh(twirled-rho)))/2)
    pt = twirled.reshape(9, 9, 9, 9).transpose(0, 3, 2, 1).reshape(81, 81)
    min_pt = float(np.min(np.linalg.eigvalsh(pt)))
    # Directly verify the separable Fourier-sector decomposition; PPT alone
    # would not be a separability certificate in this dimension.
    fourier = np.exp(2j*np.pi*(group @ group.T)/3)/3
    separable = np.zeros((81, 81), dtype=complex)
    classical_residual = 0.0
    for k in range(9):
        state = fourier[:, k]
        projector_k = np.outer(state, state.conj())
        classical_residual = max(classical_residual, max(float(np.max(abs(x @ projector_k @ x.conj().T-projector_k))) for x in shifts))
        product = np.kron(state.conj(), state)
        separable += np.outer(product, product.conj())/9
    separable_residual = float(np.max(abs(twirled-separable)))

    # The routed relative mode at x still transforms by phi_u-phi_v. Merely
    # keeping tip=x does not turn it into a scalar under those older gauges.
    # Coordinates here are (s,u,v,x,y).
    relative_rep = np.array([0, 1, -1, 0, 0])
    outgoing_edge_rep = np.array([0, 0, 0, -1, 1])
    source_gauge = np.array([0, 1, 0, 0, 0])
    newborn_gauge = np.array([0, 0, 0, 0, 1])

    # Anchor marks distinguish gauge transformation laws, but adding a purely
    # classical unchanged mark does not enlarge each one-edge sector.
    fixed_anchor_rank = one_edge_rank  # factor is one fixed classical sector
    paths = {"port": HERE/"support_port_consuming_marked_core_growth_gate.json",
             "route": HERE/"support_relative_mode_routing_gate.json"}
    certs = {name: json.loads(path.read_text(encoding="utf-8")) for name, path in paths.items()}
    checks = {
        "both_upstream_certificates_pass": certs["port"]["all_tests_pass"] and certs["route"]["all_checks_pass"],
        "existing_disjoint_port_square_reproduced": composition["disjoint_final_decorated_state_residual"] == 0,
        "existing_shared_port_consumption_is_serialized": composition["overlap_is_causally_serialized"] and bool(second["ancestors"][4] & (1 << 3)),
        "serialization_changes_the_unmarked_incomparable_support": second["ancestors"] == (0, 1, 1, 7, 15) and second["ancestors"] != (0, 1, 1, 7, 7),
        "repeated_pair_has_two_live_qutrits_but_only_one_new_edge": len(first_in) == 2 and new_edges == {(3, 4)} and second["tips"][0] == second["tips"][2] == 4,
        "newborn_sector_multiplicities_exact": [r["dimension_per_character_sector"] for r in ranks] == [1, 9, 81, 729],
        "one_and_two_edge_group_projector_ranks_confirm_counts": one_edge_rank == 1 and two_edge_rank == 9,
        "equal_raw_dimension_does_not_give_a_gauge_intertwiner": int(relative_rep @ newborn_gauge) == 0 and int(outgoing_edge_rep @ newborn_gauge) == 1,
        "tip_only_description_loses_relative_mode_anchor_action": int(relative_rep @ source_gauge) == 1 and source_gauge[3] == 0,
        "fixed_classical_anchor_tag_does_not_repair_quantum_dimension": fixed_anchor_rank < 9,
        "one_edge_newborn_twirl_fails_entanglement_transfer": abs(fidelity-1/9) < TOL and abs(purity-1/9) < TOL and abs(distance-8/9) < TOL,
        "twirled_reference_output_has_explicit_separable_decomposition": separable_residual < TOL and min_pt > -TOL,
        "nine_classical_fourier_sectors_remain_distinguishable": classical_residual < TOL and float(np.max(abs(fourier.conj().T @ fourier-np.eye(9)))) < TOL,
    }
    checks = {name: bool(passed) for name, passed in checks.items()}
    payload = {"status": "minimal new-edge/live-port identification rejected; old port model and native routing certificates retain their separate scopes",
               "source_sha256": {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in paths.items()},
               "recomputed_port_composition": composition,
               "continuation_witness": {"source_ancestors": source["ancestors"], "after_first": first["ancestors"],
                    "after_repeat": second["ancestors"], "first_incoming_edges": first_in,
                    "repeat_new_edges": sorted(new_edges), "live_pair_dimension": 9},
               "newborn_gauge_capacity": ranks,
               "one_edge_projector_rank": one_edge_rank, "two_edge_projector_rank": two_edge_rank,
               "one_edge_twirl": {"reference_fidelity": fidelity, "purity": purity, "trace_distance": distance,
                    "partial_transpose_min_eigenvalue": min_pt, "separable_decomposition_residual": separable_residual},
               "boundary_representations": {"relative_at_old_anchors": relative_rep.tolist(), "new_chain_edge": outgoing_edge_rep.tolist()},
               "limitations": ["Only the specified identification with fresh Hasse-edge factors is rejected",
                    "Older multi-edge live carriers, gauge reference systems and independently specified matter ports are not ruled out",
                    "No four-port or fixed-degree axiom is derived",
                    "No historical record is deleted; no merged dynamics is implemented",
                    "The twirl is a diagnostic, not an adopted evolution"],
               "checks": checks, "all_checks_pass": all(checks.values())}
    def serialize(value):
        if isinstance(value, np.generic):
            return value.item()
        if isinstance(value, F):
            return str(value)
        raise TypeError(type(value).__name__)
    (HERE/"support_native_live_port_bridge_gate.json").write_text(json.dumps(payload, indent=2, default=serialize), encoding="utf-8")
    print(f"Native/live-port bridge: {sum(checks.values())}/{len(checks)} diagnostics")
    print("Repeated-pair new edges:", sorted(new_edges), "live dimension 9, sector dimension", one_edge_rank)
    print("Sector dimensions:", [r["dimension_per_character_sector"] for r in ranks])
    print("Reference fidelity after diagnostic twirl:", fidelity)
    if not all(checks.values()):
        raise SystemExit(str([name for name, passed in checks.items() if not passed]))


if __name__ == "__main__":
    main()
