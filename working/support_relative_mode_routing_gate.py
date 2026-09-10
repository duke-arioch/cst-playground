"""Gauge-compatible relative-mode routing in the native carrier algebra.

This is not a certified local implementation or an adopted growth map.
Old edge states change. Competing readers and unchanged shared-past access
are tested as rejection controls, not repaired by an invented selector.
"""
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_open_native_shape_family as shape

HERE = Path(__file__).resolve().parent


def route(values, cap=2):
    """Swap a-b with d-c, preserving a+b and c+d; 1/2=2 in F3."""
    out = values.copy()
    a, b, c, d = (values[..., j, :] for j in (0, 1, cap, cap+1))
    s, r, t_sum, t = (a+b) % 3, (a-b) % 3, (c+d) % 3, (d-c) % 3
    out[..., 0, :] = 2*(s+t) % 3
    out[..., 1, :] = 2*(s-t) % 3
    out[..., cap, :] = 2*(t_sum-r) % 3
    out[..., cap+1, :] = 2*(t_sum+r) % 3
    return out


def main():
    group = np.array(list(itertools.product(range(3), repeat=2)), dtype=np.int16)

    def gid(pair):
        pair = pair % 3
        return 3*pair[..., 0]+pair[..., 1]

    codes = np.indices((9,)*4, dtype=np.int16).reshape(4, -1).T
    values = group[codes]
    routed = route(values)
    destination = np.ravel_multi_index(gid(routed).T, (9,)*4)
    old_s, old_r = gid(values[:, 0]+values[:, 1]), gid(values[:, 0]-values[:, 1])
    cap_s, cap_t = gid(values[:, 2]+values[:, 3]), gid(values[:, 3]-values[:, 2])
    new_s, new_r = gid(routed[:, 0]+routed[:, 1]), gid(routed[:, 0]-routed[:, 1])
    new_cap_s, new_cap_t = gid(routed[:, 2]+routed[:, 3]), gid(routed[:, 3]-routed[:, 2])

    # Extract the exact one-field linear map. Components of G act in parallel.
    basis = np.zeros((4, 4, 2), dtype=int)
    basis[:, :, 0] = np.eye(4, dtype=int)
    linear = route(basis)[:, :, 0].T
    edges = ((0, 1), (0, 2), (1, 3), (2, 3))
    gradient = np.zeros((4, 4), dtype=int)
    incidence = np.zeros((4, 4), dtype=int)
    for e, (u, v) in enumerate(edges):
        gradient[e, u], gradient[e, v] = -1, 1
        incidence[u, e] = incidence[v, e] = 1
    gauge_residual = (linear @ gradient-gradient) % 3
    naive_swap = np.eye(4, dtype=int)[[2, 1, 0, 3]]
    naive_residual = (naive_swap @ gradient-gradient) % 3
    arm_cross_block = linear[np.ix_([0, 2], [1, 3])]
    charges = np.einsum('ve,nec->nvc', incidence, values) % 3
    new_charges = np.einsum('ve,nec->nvc', incidence, routed) % 3
    h = gid(values[:, 0]-values[:, 1]+values[:, 2]-values[:, 3])
    new_h = gid(routed[:, 0]-routed[:, 1]+routed[:, 2]-routed[:, 3])

    # Reference-bearing, non-Haar input on the native old pair, expressed in
    # the invertible (sum,relative) chart. New cap factors start in |+,+>.
    rng = np.random.default_rng(903)
    psi = rng.normal(size=(9, 9, 3))+1j*rng.normal(size=(9, 9, 3))
    psi /= np.linalg.norm(psi)
    input_amplitude = psi[old_s, old_r]/9
    output_amplitude = np.zeros_like(input_amplitude)
    output_amplitude[destination] = input_amplitude
    # The expected NEW edge-basis amplitude factorizes as Haar(old relative,
    # cap sum) times the original state on (old sum, cap relative, reference).
    expected = psi[old_s, cap_t]/9
    route_error = float(np.max(abs(output_amplitude-expected)))

    # Entanglement witness in exact mode coordinates: one relative G mode,
    # reference R, two destination modes X,Y. Old relative goes to Haar.
    # Native Haar vacua are fixed by any such swap, so Haar-only checks hide
    # the competing-reader defect; use an entangled reference instead.
    plus = np.ones(9)/3
    bell = np.eye(9)/3
    first_x = np.einsum('rx,y->rxy', bell, plus)
    first_y = np.einsum('ry,x->rxy', bell, plus)
    overlap = float(np.vdot(first_x, first_y).real)
    x_rho = np.einsum('rxy,szy->rxsz', first_x, first_x.conj()).reshape(81, 81)
    target_bell = bell.reshape(81)
    reference_fidelity = float(np.vdot(target_bell, x_rho @ target_bell).real)
    other_rho = np.einsum('rxy,rxz->yz', first_x, first_x.conj())
    private_vacuum_error = float(np.max(abs(other_rho-np.outer(plus, plus))))

    # Endpoint competition and unchanged shared-past read tests on actual
    # six active native edges. No auxiliary routing flag is introduced.
    six_codes = np.indices((9,)*6, dtype=np.int16).reshape(6, -1).T
    six = group[six_codes]
    x_then_y = route(route(six, 2), 4)
    y_then_x = route(route(six, 4), 2)
    competition_differences = int(np.count_nonzero(np.any(x_then_y != y_then_x, axis=(1, 2))))
    hx_route = route(six, 2)
    hy_before = gid(six[:, 0]-six[:, 1]+six[:, 4]-six[:, 5])
    hy_after = gid(hx_route[:, 0]-hx_route[:, 1]+hx_route[:, 4]-hx_route[:, 5])
    shared_read_changes = int(np.count_nonzero(hy_before != hy_after))
    # If y merely appends, its new coordinates are untouched by the one fixed
    # x route: restrictions of the six-edge map equal the four-edge map.
    tagged_square = np.array_equal(hx_route[:, :4], route(six[:, :4])) and np.array_equal(hx_route[:, 4:], six[:, 4:])

    # No change to the graph: active edges really are the stated diamond.
    source = shape.lift((0, 0))
    cap = (1 << len(source))-1
    child = source+(cap,)
    native_active_edges = set(shape.a.hasse_edges(child))-set(shape.a.hasse_edges(shape.BASE))
    source_path = HERE / "support_two_reader_transport_gate.json"
    prior = json.loads(source_path.read_text(encoding="utf-8"))
    checks = {
        "prior_transport_audit_passes": prior["all_checks_pass"],
        "route_uses_only_actual_native_diamond_edges": native_active_edges == {(5, 6), (5, 7), (6, 8), (7, 8)},
        "native_basis_route_is_bijective_and_involutive": len(set(destination.tolist())) == 9**4 and np.array_equal(route(routed), values),
        "relative_modes_swap_and_both_sum_modes_persist": np.array_equal(new_r, cap_t) and np.array_equal(new_cap_t, old_r) and np.array_equal(new_s, old_s) and np.array_equal(new_cap_s, cap_s),
        "full_vertex_gauge_covariance_exact": not np.any(gauge_residual),
        "naive_individual_edge_swap_rejected_by_gauge_control": bool(np.any(naive_residual)),
        "four_edge_gate_not_assumed_to_be_two_independent_arm_gates": bool(np.any(arm_cross_block)),
        "all_reference_bearing_amplitudes_match_route_factorization": route_error < 2e-14 and abs(np.vdot(output_amplitude, output_amplitude).real-1) < 2e-14,
        "routed_relative_mode_retains_reference_entanglement": abs(reference_fidelity-1) < 2e-14,
        "unselected_receiver_remains_in_input_independent_Haar_state": private_vacuum_error < 2e-14,
        "uniform_native_Haar_state_is_fixed_by_the_permutation": np.array_equal(np.ones(9**4)[destination], np.ones(9**4)),
        "derived_incidence_remains_consistent_but_middle_values_exchange": np.array_equal(new_charges[:, 0], charges[:, 0]) and np.array_equal(new_charges[:, 3], charges[:, 3]) and np.array_equal(new_charges[:, 1], charges[:, 2]) and np.array_equal(new_charges[:, 2], charges[:, 1]),
        "old_edge_immutability_is_not_claimed": bool(np.any(routed[:, :2] != values[:, :2])),
        "current_loop_read_is_sign_relabelled": np.array_equal(new_h, gid(-group[h])),
        "one_preassigned_recipient_commutes_with_passive_other_append": tagged_square,
        "two_active_consumers_fail_native_endpoint_interchange": competition_differences*81 == 80*len(six) and abs(overlap-1/9) < 2e-14,
        "unchanged_other_read_access_cannot_be_retained": shared_read_changes*9 == 8*len(six),
    }
    checks = {name: bool(passed) for name, passed in checks.items()}
    payload = {"status": "coherent gauge-compatible carrier route; old archive changes; local implementation and unmarked competition not solved",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "single_cap_native_assignments": len(values), "two_cap_native_assignments": len(six),
               "one_field_route_matrix_mod3": linear.tolist(),
               "gauge_covariance_residual": gauge_residual.tolist(), "naive_swap_residual": naive_residual.tolist(),
               "reference_amplitude_residual": route_error, "reference_entanglement_fidelity": reference_fidelity,
               "unselected_receiver_vacuum_residual": private_vacuum_error,
               "competition_different_endpoint_columns": competition_differences,
               "competition_entangled_output_overlap": overlap,
               "competition_trace_distance": float(np.sqrt(1-overlap**2)),
               "other_loop_read_changed_columns": shared_read_changes,
               "extra_carriers": 0, "publication_records_created_by_routing": 0,
               "limits": ["Native edge support is preserved, not frozen endpoint charges",
                          "Old edge state changes: not the D45 immutable-archive append",
                          "A gauge-compatible four-edge unitary is not yet a local transport circuit",
                          "Preassigned recipient is supplied protocol data, not a selected birth",
                          "Relative mode is gauge covariant, not an invariant public pointer",
                          "No all-depth, signalling-free growth, or geometry conclusion"],
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_relative_mode_routing_gate.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Relative-mode routing: {sum(checks.values())}/{len(checks)} diagnostics")
    print("Gauge residual:", int(np.max(gauge_residual)), "reference fidelity:", reference_fidelity)
    print("Competing endpoint columns:", competition_differences, "of", len(six))
    print("Unchanged other-loop read failures:", shared_read_changes)
    print("Competition output overlap:", overlap)
    if not all(checks.values()):
        raise SystemExit(str([name for name, passed in checks.items() if not passed]))


if __name__ == "__main__":
    main()
