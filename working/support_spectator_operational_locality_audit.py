"""Audit distinct locality contracts; no replacement law or signalling verdict.

The quantum tensor example is a semantic control, not an implementation of
the native geometry process. All new calculations below use exact arithmetic.
"""
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path

import sympy as sp

import support_joint_record_geometry_feasibility_gate as joint

HERE = Path(__file__).resolve().parent
old = joint.old
ROOT = joint.ROOT


def trace_second(matrix):
    return sp.Matrix(2, 2, lambda i, j: sum(matrix[2*i+b, 2*j+b] for b in range(2)))


def tensor_control():
    identity = sp.eye(2)
    p0, p1 = sp.diag(1, 0), sp.diag(0, 1)
    x = sp.Matrix([[0, 1], [1, 0]])
    reset_one = sp.Matrix([[0, 1], [0, 0]])
    channels = {"identity": [identity], "flip": [x],
                "dephase": [p0, p1], "reset_zero": [p0, reset_one]}
    tp_failures = marginal_failures = 0
    for kraus in channels.values():
        tp_failures += sum((k.H*k for k in kraus), sp.zeros(2)) != identity
        lifted = [sp.kronecker_product(identity, k) for k in kraus]
        # A full operator basis, not just sampled input density matrices.
        for i, j in itertools.product(range(4), repeat=2):
            basis = sp.zeros(4)
            basis[i, j] = 1
            output = sum((k*basis*k.H for k in lifted), sp.zeros(4))
            marginal_failures += trace_second(output) != trace_second(basis)
    bell = sp.Matrix([1, 0, 0, 1])
    rho = bell * bell.T / 2
    effect = sp.kronecker_product(identity, p0)
    selected = effect*rho*effect
    mass = sp.trace(selected)
    return {"channels": list(channels), "operator_basis_comparisons": 64,
            "trace_preservation_failures": tp_failures,
            "marginal_failures": marginal_failures,
            "unconditioned_A_probability_zero": str(trace_second(rho)[0, 0]),
            "conditioned_A_probability_zero": str((trace_second(selected)/mass)[0, 0]),
            "selected_remote_outcome_mass": str(mass)}


def main():
    solved = joint.solve(2)
    potential = solved["witness"]

    def kernel(P, J):
        return old.kernel(P, J, old.P_OLD)*potential[joint.key(P+(J,))]/potential[joint.key(P)]

    parents = {"reduced_source": ROOT, "descendant_spectator": ROOT+(7,),
               "outside_spectator": ROOT+(0,)}
    odds = {name: kernel(P, 7)/kernel(P, 0) for name, P in parents.items()}
    baseline = {name: old.kernel(P, 7, old.P_OLD)/old.kernel(P, 0, old.P_OLD)
                for name, P in parents.items()}
    probabilities = {name: [kernel(P, J) for J in (7, 0)] for name, P in parents.items()}

    # Actual base-plus-future Hasse archives. Restriction to an ideal preserves
    # internal covers, but discards a crossing edge and its incidence read.
    source = old.shapes.lift(ROOT)
    kept = (1 << len(source))-1
    source_edges = set(old.a.hasse_edges(source))
    edge_reports = {}
    groups = list(itertools.product(range(3), repeat=2))
    loop = {(5, 6): 1, (5, 7): -1, (6, 8): 1, (7, 8): -1}
    gauge_boundary = [sum(c*((v == e[0])-(v == e[1])) for e, c in loop.items())
                      for v in range(len(source))]
    for name in ("descendant_spectator", "outside_spectator"):
        C = old.shapes.lift(parents[name])
        edges = set(old.a.hasse_edges(C))
        internal = {e for e in edges if e[1] < len(source)}
        crossing = sorted(edges-source_edges)
        # The unsigned incidence map changes the old endpoint charge by g.
        # Relative to arbitrary old charges, this linear difference suffices.
        changes = []
        for g in groups:
            delta = [[0, 0] for _ in source]
            for u, v in crossing:
                if u < len(source):
                    delta[u] = [(delta[u][a]+g[a]) % 3 for a in range(2)]
            changes.append({"g": g, "old_charge_delta": delta,
                            "all_old_charges_unchanged": not any(map(any, delta))})
        restricted, _ = old.prior.restrict(C, kept)
        edge_reports[name] = {
            "restricted_causet_equals_source": restricted == source,
            "internal_Hasse_edges_identical": internal == source_edges,
            "crossing_edges": crossing,
            "publication_loop_edges_retained": set(loop) <= internal,
            "loop_ignores_crossing_edge": not (set(loop) & set(crossing)),
            "charge_shift_cases": changes,
            "zero_edge_charge_match": changes[0]["all_old_charges_unchanged"],
            "nonzero_edge_changes_read": all(not r["all_old_charges_unchanged"] for r in changes[1:]),
        }

    # Generic order-ideal control on the represented native parents.
    ideal_checks = ideal_failures = 0
    for P in solved["reps"].values():
        C = old.shapes.lift(P)
        edges = old.a.hasse_edges(C)
        for J in old.a.downsets(P):
            mask = 63 | (J << 6)
            Q, _ = old.prior.restrict(C, mask)
            vertices = [i for i in range(len(C)) if mask & (1 << i)]
            relabel = {v: i for i, v in enumerate(vertices)}
            retained = {(relabel[u], relabel[v]) for u, v in edges
                        if u in relabel and v in relabel}
            ideal_checks += 1
            ideal_failures += retained != set(old.a.hasse_edges(Q))

    quantum = tensor_control()
    source_path = HERE / "support_joint_record_geometry_feasibility_gate.json"
    source_cert = json.loads(source_path.read_text(encoding="utf-8"))
    # Local-rate blindness does not imply normalized next-choice blindness.
    # Arithmetic control only; no physical clock/rate ontology is installed.
    reference_probabilities = [F(1, 1+r) for r in (1, 2)]
    checks = {
        "upstream_diagnostic_certificate_passes": source_cert["all_checks_pass"],
        "prior_Bell_failure_reproduced": (odds["descendant_spectator"], odds["reduced_source"]) == (F(27, 16), F(9, 8)),
        "baseline_passes_all_three_comparisons": len(set(baseline.values())) == 1,
        "same_size_same_cutoff_Bell_failure": len(parents["descendant_spectator"]) == len(parents["outside_spectator"]) and odds["descendant_spectator"] != odds["outside_spectator"],
        "same_size_outside_reference_probability_matches": probabilities["descendant_spectator"][1] == probabilities["outside_spectator"][1],
        "all_tested_ideal_restrictions_preserve_internal_covers": ideal_failures == 0,
        "publisher_loop_and_native_source_preserved": all(r["restricted_causet_equals_source"] and r["publication_loop_edges_retained"] and r["loop_ignores_crossing_edge"] for r in edge_reports.values()) and not any(gauge_boundary),
        "zero_edge_sector_preserves_all_old_incidence_charges": all(r["zero_edge_charge_match"] for r in edge_reports.values()),
        "generic_nonzero_crossing_charge_is_not_silently_preserved": all(r["nonzero_edge_changes_read"] for r in edge_reports.values()),
        "complete_tensor_channels_preserve_remote_marginal": quantum["trace_preservation_failures"] == quantum["marginal_failures"] == 0,
        "conditioning_changes_remote_statistics_without_channel_signal": (quantum["unconditioned_A_probability_zero"], quantum["conditioned_A_probability_zero"]) == ("1/2", "1"),
        "constant_local_weight_does_not_fix_normalized_choice_probability": reference_probabilities == [F(1, 2), F(1, 3)],
    }
    payload = {"status": "assumption audit, not a locality pass or adopted law",
               "source_certificate_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
               "scalar_odds": odds, "baseline_odds": baseline, "scalar_probabilities_I7_J0": probabilities,
               "remaining_horizon_equal_size_control": 1,
               "native_restriction": edge_reports, "ideal_restriction_checks": ideal_checks,
               "ideal_restriction_failures": ideal_failures, "tensor_semantic_control": quantum,
               "constant_weight_normalized_probabilities": reference_probabilities,
               "zero_edge_sector_Haar_mass": F(1, 9),
               "limitations": ["No native operational signalling verdict",
                               "No common infinite-horizon extension",
                               "Zero crossing edge is a comparison control, not an imposed growth outcome",
                               "Tensor control does not establish native subsystem factorization"],
               "checks": checks, "all_checks_pass": all(checks.values())}
    (HERE / "support_spectator_operational_locality_audit.json").write_text(
        json.dumps(payload, indent=2, default=old.prior.serialize), encoding="utf-8")
    print(f"Spectator/operational audit: {sum(checks.values())}/{len(checks)}")
    print("Odds:", odds)
    print("Ideal restrictions:", ideal_checks, "failures:", ideal_failures)
    if not all(checks.values()):
        raise SystemExit(str([name for name, passed in checks.items() if not passed]))


if __name__ == "__main__":
    main()
