"""Diagnose why the stage-independent local product kernels fail recursion.

For every group in local_kernel_group_scan.py, compare the best fitted local
kernel with the exact horizon-4 pullback family

    rho_4 = I,  rho_n = T_n^H rho_(n+1) T_n.

The pullback family obeys recursion identically, so its off-diagonal and
cross-geometry content identifies correlations missing from the local ansatz.
We also compare the stage-2 kernels induced by horizons 3 and 4; large drift
means that a fixed finite-lookahead boundary is not yet an all-stage law.
"""

import json
from pathlib import Path

import numpy as np

import local_kernel_group_scan as scan


def normalize(A):
    return A / np.trace(A).real


def rel(A, B):
    scale = np.vdot(A, B).real / max(np.vdot(A, A).real, 1e-30)
    return float(np.linalg.norm(B - scale * A) / max(np.linalg.norm(B), 1e-30))


def fractions(A, states):
    total2 = np.linalg.norm(A) ** 2
    diag = np.diag(np.diag(A))
    off = np.linalg.norm(A - diag) ** 2 / total2
    masks = np.array([s[0] for s in states])
    cross_mask = masks[:, None] != masks[None, :]
    cross = np.sum(np.abs(A[cross_mask]) ** 2) / total2
    same_off = max(0.0, off - cross)
    return float(off), float(cross), float(same_off)


def spectrum(A):
    ev = np.linalg.eigvalsh(A)[::-1]
    ev = np.maximum(ev, 0.0)
    p = ev / ev.sum()
    erank = float(np.exp(-np.sum(p[p > 0] * np.log(p[p > 0]))))
    cond = float(ev[0] / ev[-1]) if ev[-1] > 1e-14 else float("inf")
    return float(ev[0]), float(ev[1] if len(ev) > 1 else 0), erank, cond


def j_residual(A, states, group):
    idx = {s: i for i, s in enumerate(states)}
    p = []
    for mask, ch in states:
        n = len(ch)
        _, _, auts = scan.canon_poset(mask, n)
        neg = tuple(int(group.neg[x]) for x in ch)
        cj = scan.canonical_charge(neg, tuple(range(n)), auts, group.order)
        p.append(idx[(mask, cj)])
    P = np.eye(len(states))[p]
    return float(np.max(np.abs(A.conj() - P @ A @ P.T)))


def main():
    rows_path = Path(__file__).with_name("local_kernel_group_scan.json")
    fitted = json.loads(rows_path.read_text(encoding="utf-8"))
    report = []
    print("Exact future-kernel anatomy\n")

    for group in scan.GROUPS:
        states, T, _ = scan.build_growth(group, 4)
        rho = {4: np.eye(len(states[4]), dtype=complex)}
        for n in (3, 2, 1):
            rho[n] = T[n].conj().T @ rho[n + 1] @ T[n]
        rho = {n: normalize(A) for n, A in rho.items()}

        # Same base stage with two different terminal horizons.
        rho2_h3 = normalize(T[2].conj().T @ T[2])
        rho2_h4 = rho[2]
        horizon_drift = float(np.linalg.norm(rho2_h4 - rho2_h3))
        horizon_angle = 1.0 - float(
            np.vdot(rho2_h3, rho2_h4).real /
            (np.linalg.norm(rho2_h3) * np.linalg.norm(rho2_h4)))

        candidates = [r for r in fitted if r["group"] == group.name]
        best = min(candidates, key=lambda r: r["train_residual"] + r["stage4_residual"])
        freq = np.asarray(best["fourier_weights"])
        ck = freq @ group.char
        local3 = scan.intrinsic_kernel(states[3], group, best["geom_r"], ck,
                                       best["geometry"])
        local4 = scan.intrinsic_kernel(states[4], group, best["geom_r"], ck,
                                       best["geometry"])
        fit3, fit4 = rel(local3, rho[3]), rel(local4, rho[4])

        off3, cross3, same3 = fractions(rho[3], states[3])
        off2, cross2, same2 = fractions(rho[2], states[2])
        sp2, sp3 = spectrum(rho[2]), spectrum(rho[3])
        jr = max(j_residual(rho[n], states[n], group) for n in (2, 3, 4))
        exact_rec = max(scan.recursion_residual(rho[n], rho[n + 1], T[n])[0]
                        for n in (1, 2, 3))

        row = dict(group=group.name, best_local_geometry=best["geometry"],
                   best_local_symmetry=best["symmetry"],
                   local_to_pullback_stage3=fit3,
                   local_to_identity_stage4=fit4,
                   rho2_offdiag_fraction=off2,
                   rho2_cross_geometry_fraction=cross2,
                   rho2_same_geometry_offdiag_fraction=same2,
                   rho3_offdiag_fraction=off3,
                   rho3_cross_geometry_fraction=cross3,
                   rho3_same_geometry_offdiag_fraction=same3,
                   horizon3_to4_frobenius_drift=horizon_drift,
                   horizon3_to4_angle=horizon_angle,
                   rho2_effective_rank=sp2[2], rho3_effective_rank=sp3[2],
                   rho2_condition=sp2[3], rho3_condition=sp3[3],
                   charge_conjugation_residual=jr,
                   exact_recursion_residual=exact_rec)
        report.append(row)

        print("%-3s  future rho3 offdiag %.3f (cross-geometry %.3f); "
              "local mismatch %.3f" % (group.name, off3, cross3, fit3))
        print("     horizon rho2 drift %.3f, angle %.3f; effective ranks %.2f -> %.2f; "
              "J residual %.1e" %
              (horizon_drift, horizon_angle, sp2[2], sp3[2], jr))

    out = Path(__file__).with_name("kernel_defect_anatomy.json")
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("\nsaved %s" % out)


if __name__ == "__main__":
    main()
