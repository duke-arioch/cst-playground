"""Stage-independent vertex+edge kernel scan through decorated CST stage 4.

This is the next rung after local_kernel_group_scan.py.  Each matched vertex
contributes a positive-definite charge kernel.  Each ordered causal pair has
feature EMPTY or LINK(delta q); the PSD feature kernel is

  <EMPTY|EMPTY> = 1,
  <EMPTY|LINK(g)> = r,
  <LINK(g)|LINK(h)> = r^2 + (1-r^2) ell(g-h),

where ell is another positive-definite group function.  Products over local
features and permutation averaging preserve PSD.  Parameters are fitted only
on stages 1->2->3 and tested unchanged on 3->4.
"""

import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

import local_kernel_group_scan as base


def orbit_count(group, symmetry):
    return group.order if symmetry == "full" else len(group.aut_orbits)


def frequency_weights(x, group, symmetry):
    if symmetry == "full":
        return base.softmax(x[:group.order])
    mass = base.softmax(x[:len(group.aut_orbits)])
    out = np.zeros(group.order)
    for value, orbit in zip(mass, group.aut_orbits):
        for k in orbit:
            out[k] = value / len(orbit)
    return out


def parameters(x, group, symmetry):
    r = 1.0 / (1.0 + np.exp(-x[0]))
    d = orbit_count(group, symmetry)
    pv = frequency_weights(x[1:1 + d], group, symmetry)
    pe = frequency_weights(x[1 + d:1 + 2 * d], group, symmetry)
    return r, pv, pe, pv @ group.char, pe @ group.char


def intrinsic_edge_kernel(states, group, geom_r, vertex_k, edge_k, mode):
    n = len(states[0][1])
    rel, ch = base.relation_arrays(states, mode)
    d = len(states)
    # Edge feature is the charge difference along an ordered causal pair.
    edge = group.sub(ch[:, :, None], ch[:, None, :])
    K = np.zeros((d, d), complex)
    for perm in __import__("itertools").permutations(range(n)):
        pp = np.asarray(perm)
        relp = rel[:, pp][:, :, pp]
        chp = ch[:, pp]
        edgep = edge[:, pp][:, :, pp]

        vdiff = group.sub(ch[:, None, :], chp[None, :, :])
        vertex_factor = np.prod(vertex_k[vdiff], axis=2)

        left = rel[:, None, :, :].astype(bool)
        right = relp[None, :, :, :].astype(bool)
        mismatch = np.sum(left ^ right, axis=(2, 3))
        both = left & right
        ediff = group.sub(edge[:, None, :, :], edgep[None, :, :, :])
        matched = geom_r ** 2 + (1.0 - geom_r ** 2) * edge_k[ediff]
        pair_factor = (geom_r ** mismatch) * np.prod(
            np.where(both, matched, 1.0), axis=(2, 3))
        K += vertex_factor * pair_factor
    K /= math.factorial(n)
    return 0.5 * (K + K.conj().T)


def fit(group, states, transfers, mode, symmetry, starts=8):
    d = orbit_count(group, symmetry)
    dim = 1 + 2 * d

    def objective(x, details=False):
        r, pv, pe, vk, ek = parameters(x, group, symmetry)
        Ks = {n: intrinsic_edge_kernel(states[n], group, r, vk, ek, mode)
              for n in (1, 2, 3)}
        rec = [base.recursion_residual(Ks[n], Ks[n + 1], transfers[n])
               for n in (1, 2)]
        diag = [base.kernel_diagnostics(Ks[n]) for n in (1, 2, 3)]
        penalty = sum(max(0.0, math.log10(c) - 7.0) ** 2
                      for _, _, c in diag) * 1e-4
        loss = sum(z[0] ** 2 for z in rec) + penalty
        return (loss, r, pv, pe, vk, ek, Ks, rec, diag) if details else loss

    rng = np.random.default_rng(20260821 + 71 * group.order
                                + (0 if mode == "order" else 11)
                                + (0 if symmetry == "even" else 23))
    best = None
    for _ in range(starts):
        x0 = np.zeros(dim)
        x0[0] = -1.0 + 0.25 * rng.standard_normal()
        x0[1:] = 0.25 * rng.standard_normal(dim - 1)
        res = minimize(objective, x0, method="L-BFGS-B",
                       bounds=[(-4.0, 4.0)] * dim,
                       options={"maxiter": 450, "ftol": 1e-14, "gtol": 1e-10})
        detail = objective(res.x, True)
        if best is None or detail[0] < best[0][0]:
            best = (detail, res.x, res.success)
    return best


def main():
    rows = []
    print("Vertex+causal-edge local-kernel scan")
    print("Fit: stages 1->2->3.  Prediction: stage 3->4.\n")
    for group in base.GROUPS:
        states, T, _ = base.build_growth(group, 4)
        print("=== %s: sectors %s ===" %
              (group.name, tuple(len(states[n]) for n in range(1, 5))))
        for mode in ("order", "links"):
            for symmetry in ("even", "full"):
                detail, x, success = fit(group, states, T, mode, symmetry)
                loss, r, pv, pe, vk, ek, Ks, rec, diag = detail
                K4 = intrinsic_edge_kernel(states[4], group, r, vk, ek, mode)
                test, lam = base.recursion_residual(Ks[3], K4, T[3])
                d4 = base.kernel_diagnostics(K4)
                max_train = max(z[0] for z in rec)
                full_rank = all(z[1] == len(states[n])
                                for n, z in zip((1, 2, 3), diag))
                full_rank = full_rank and d4[1] == len(states[4])
                row = dict(group=group.name, geometry=mode, symmetry=symmetry,
                           geom_r=r, vertex_fourier=pv.tolist(),
                           edge_fourier=pe.tolist(), train_residual=max_train,
                           stage4_residual=test,
                           kernel_ranks=[z[1] for z in diag] + [d4[1]],
                           kernel_conditions=[z[2] for z in diag] + [d4[2]],
                           full_rank=full_rank, optimizer_success=bool(success))
                rows.append(row)
                print("  %-5s %-4s train %.3e -> stage4 %.3e; r=%.3f; "
                      "rank4=%d/%d cond4=%.2e" %
                      (mode, symmetry, max_train, test, r,
                       d4[1], len(states[4]), d4[2]))
        print()

    out = Path(__file__).with_name("edge_kernel_group_scan.json")
    out.write_text(json.dumps(rows, indent=2,
                              default=lambda x: x.item() if isinstance(x, np.generic)
                              else str(x)), encoding="utf-8")
    print("saved %s" % out)
    survivors = [r for r in rows if r["full_rank"] and r["stage4_residual"] < 0.05]
    print("\nSURVIVORS (full rank + stage4 residual < 5%):")
    for row in survivors:
        print("  %(group)s %(geometry)s/%(symmetry)s: train=%(train_residual).3e, "
              "stage4=%(stage4_residual).3e" % row)
    if not survivors:
        print("  none")


if __name__ == "__main__":
    main()
