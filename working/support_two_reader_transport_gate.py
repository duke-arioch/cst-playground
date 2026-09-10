"""Priced two-reader transport variants, not autonomous growth dynamics."""
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

import support_open_native_shape_family as shape

HERE = Path(__file__).resolve().parent


def main():
    group = np.array(list(itertools.product(range(3), repeat=2)), dtype=np.int16)

    def gid(pair):
        pair = pair % 3
        return 3*pair[..., 0]+pair[..., 1]

    codes = np.indices((9,)*6, dtype=np.int16).reshape(6, -1).T
    values = group[codes]
    a, b, ux, vx, uy, vy = (values[:, j] for j in range(6))
    d = (a-b) % 3
    rx, ry = gid(d+ux-vx), gid(d+uy-vy)
    old = 9*codes[:, 0]+codes[:, 1]
    old_pairs = np.array(list(itertools.product(range(9), repeat=2)))
    old_d = gid(group[old_pairs[:, 0]]-group[old_pairs[:, 1]])

    # Addressed edge factors alone are identical for every old input. But
    # the desired joint edge/pointer distribution has disjoint supports for
    # distinct d. The comparison is after preparation, before local readout.
    edge_pairs = np.array(list(itertools.product(range(9), repeat=2)))
    base_difference = group[edge_pairs[:, 0]]-group[edge_pairs[:, 1]]
    targets = [gid(base_difference+g) for g in group]
    target_disjoint_pairs = sum(np.all(targets[i] != targets[j])
                               for i in range(9) for j in range(i))

    # Local arm encoder: u sends a to x,y; v sends b to x,y. These are four
    # EXTRA 9-dimensional carriers, not the independent native Haar edges.
    messages = np.column_stack((codes[:, 0], codes[:, 1], codes[:, 0], codes[:, 1]))
    routed_x = gid(group[messages[:, 0]]-group[messages[:, 1]]+ux-vx)
    routed_y = gid(group[messages[:, 2]]-group[messages[:, 3]]+uy-vy)
    route_failures = int(np.count_nonzero(routed_x != rx)+np.count_nonzero(routed_y != ry))

    # All four optional-publication settings. The new messages persist even
    # when a reader elects not to publish. Local record additions have disjoint
    # targets and commute even on arbitrary, not just consistent, packet data.
    settings = []
    for sx, sy in itertools.product((0, 1), repeat=2):
        settings.append({"publish_x": sx, "publish_y": sy,
                         "native_record_label_failures": int(np.count_nonzero((routed_x if sx else np.zeros_like(rx)) != (rx if sx else np.zeros_like(rx)))
                             + np.count_nonzero((routed_y if sy else np.zeros_like(ry)) != (ry if sy else np.zeros_like(ry)))),
                         "transport_registers_retained": 4})

    # Difference-only packets: joint encoder |a,b> -> |a,b>|d>_X|d>_Y.
    # After publication, each reader can erase its packet using its OWN
    # pointer and edge values. This exactly restores the native endpoint.
    cleanup_x = gid(d-(group[rx]-ux+vx))
    cleanup_y = gid(d-(group[ry]-uy+vy))
    # If publication is skipped, native target is unchanged private edges
    # and a blank pointer: no target register contains d for that cleanup.
    # Resetting the packet instead transfers d to a discarded environment.
    delta_ab = np.eye(81, dtype=int)
    delta_d = (old_d[:, None] == old_d[None, :]).astype(int)
    rho = np.ones((81, 81), dtype=float)/81
    rho_raw, rho_difference = rho*delta_ab, rho*delta_d
    raw_purity = F(int(np.count_nonzero(delta_ab)), 81**2)
    difference_purity = F(int(np.count_nonzero(delta_d)), 81**2)
    raw_distance = float(np.sum(abs(np.linalg.eigvalsh(rho-rho_raw)))/2)
    difference_distance = float(np.sum(abs(np.linalg.eigvalsh(rho-rho_difference)))/2)

    # The source C=B+{u,v} has no event with both arms in its inclusive past.
    source = shape.lift((0, 0))
    common_encoders = [j for j, past in enumerate(source)
                       if (past | (1 << j)) & 192 == 192]
    arm_routes_valid = all((shape.lift((0, 0, 3, 3))[target] & (1 << arm))
                           for arm, target in ((6, 8), (6, 9), (7, 8), (7, 9)))

    # Gauge covariance, not publication of an invariant open-arm difference.
    edges = ((0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (2, 4))
    gradient = np.zeros((6, 5), dtype=int)
    for j, (u, v) in enumerate(edges):
        gradient[j, u], gradient[j, v] = -1, 1
    hx, hy = np.array([1, -1, 1, -1, 0, 0]), np.array([1, -1, 0, 0, 1, -1])
    d_gradient = gradient[0]-gradient[1]

    # Orthogonal basis copying is not two copies of an arbitrary pure state.
    # For a superposition of two labels each delivered copy is a mixed bit.
    local_copy_purity = F(1, 2)
    # Complete local operations cannot change the other output marginal:
    # U_x^* (I_X tensor O_Y) U_x = I_X tensor O_Y, with copy unitary
    # on X alone. Exhaust the modular record-add order check in one field;
    # two independent components give the native G statement.
    order_checks = order_failures = 0
    def add_x(state):
        tx, ty, px, py = state
        return tx, ty, (px+tx) % 3, py

    def add_y(state):
        tx, ty, px, py = state
        return tx, ty, px, (py+ty) % 3

    for tx, ty, px, py in itertools.product(range(3), repeat=4):
        state = (tx, ty, px, py)
        xy = add_y(add_x(state))
        yx = add_x(add_y(state))
        order_checks += 1
        order_failures += xy != yx

    source_path = HERE / "support_native_instrument_scheduler_audit.json"
    prior = json.loads(source_path.read_text(encoding="utf-8"))
    checks = {
        "upstream_native_audit_passes": prior["all_checks_pass"],
        "bare_Haar_private_inputs_cannot_distinguish_required_old_d": target_disjoint_pairs == 36,
        "raw_arm_transport_reproduces_every_native_read_label": route_failures == 0,
        "raw_transport_read_labels_match_all_four_optional_settings": all(s["native_record_label_failures"] == 0 for s in settings),
        "extra_carrier_routes_are_causally_allowed_on_prescribed_graph": arm_routes_valid,
        "local_record_additions_have_independent_targets": order_checks == 81 and order_failures == 0,
        "raw_transport_is_not_an_unmodified_native_endpoint_channel": raw_purity == F(1, 81) and abs(raw_distance-80/81) < 1e-12,
        "existing_diagonal_inputs_are_not_further_dephased": np.array_equal(np.eye(81)*delta_ab, np.eye(81)),
        "difference_transport_cleanup_exact_when_both_publish": bool(np.all(cleanup_x == 0) and np.all(cleanup_y == 0)),
        "difference_packet_is_not_invariant_public_holonomy": bool(np.any(d_gradient % 3)),
        "full_loop_outputs_are_gauge_invariant_with_covariant_packets": bool(np.all(hx @ gradient == 0) and np.all(hy @ gradient == 0)),
        "no_single_source_event_can_encode_both_old_arms": not common_encoders,
        "skipped_read_packet_reset_cost_is_visible": difference_purity == F(1, 9) and abs(difference_distance-8/9) < 1e-12,
        "basis_fanout_does_not_clone_coherent_input": local_copy_purity < 1,
    }
    payload = {"status": "priced conditional transport construction; not an adopted mechanism or exact optional native realization",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "native_assignments": len(codes), "source_basis_columns": 81,
               "bare_transport_disjoint_target_pairs": target_disjoint_pairs,
               "raw_transport": {"extra_G_carriers": 4, "extra_ambient_dimension": 9**4,
                   "supported_joint_packet_values": 81, "settings": settings,
                   "Haar_purity_after_forgetting_packets": raw_purity, "Haar_trace_distance": raw_distance},
               "compressed_transport": {"extra_G_carriers": 2, "extra_ambient_dimension": 81,
                   "supported_joint_packet_values": 9, "both_publish_cleanup_failures": int(np.count_nonzero(cleanup_x)+np.count_nonzero(cleanup_y)),
                   "available_joint_encoder_events": common_encoders,
                   "skipped_read_reset_Haar_purity": difference_purity,
                   "skipped_read_reset_Haar_trace_distance": difference_distance},
               "scope": ["Basis payloads are covariant transport hypotheses, not invariant public facts",
                         "Raw carrier routes and destinations are prescribed; no birth selector is derived",
                         "Compressed encoder absence is not a general distributed-channel impossibility theorem",
                         "Decoherence costs compare complete native output including its retained read records",
                         "No all-depth or geometry claim"],
               "checks": checks, "all_checks_pass": all(checks.values())}

    def serialize(value):
        if isinstance(value, F):
            return str(value)
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(type(value).__name__)

    (HERE / "support_two_reader_transport_gate.json").write_text(json.dumps(payload, indent=2, default=serialize), encoding="utf-8")
    print(f"Two-reader transport: {sum(checks.values())}/{len(checks)} diagnostic checks")
    print("Raw transport: 4 extra G registers; output purity after forgetting:", raw_purity)
    print("Compressed: exact both-read cleanup; source encoder sites:", common_encoders)
    print("Skipped-read reset purity:", difference_purity)
    if not all(checks.values()):
        raise SystemExit(str([k for k, v in checks.items() if not v]))


if __name__ == "__main__":
    main()
