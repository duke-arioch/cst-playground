"""Local-kernel and finite-group rigidity scan for decorated CST growth.

The scan is deliberately predictive rather than stage-fitted:

* build exact covariant interface transfers through stage 4;
* fit one intrinsic, stage-independent PSD kernel only on 1->2->3;
* test the same kernel without refitting on 3->4;
* compare Z2, Z3, Z4, Z5 and the Klein four group;
* include order-closure and Hasse-link geometry kernels, and both the full
  translation-invariant charge cone and its conjugation/automorphism-even
  subcone;
* report sewing closure, interface collisions, noncommutativity, recursion
  residuals, and metric conditioning.

The intrinsic kernel is the permutation-averaged product

  K_n(s,t) = (1/n!) sum_pi r^m(s,pi t) prod_i k(q_i - q'_{pi(i)}),

where m counts disagreements of either order relations or Hasse links,
0<r<1, and k is a positive-definite group function parameterized by
nonnegative Fourier weights.  It is a Gram kernel by construction.  No
stage-specific entries are fitted.
"""

from dataclasses import dataclass
import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize, minimize_scalar


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from fastdp import canon_poset, ideals_and_maxelts


@dataclass(frozen=True)
class FiniteAbelianGroup:
    name: str
    order: int
    add: np.ndarray
    neg: np.ndarray
    char: np.ndarray
    distance: np.ndarray
    aut_orbits: tuple
    phase: np.ndarray

    def sub(self, a, b):
        return self.add[np.asarray(a), self.neg[np.asarray(b)]]


def cyclic_group(q):
    vals = np.arange(q)
    add = (vals[:, None] + vals[None, :]) % q
    neg = (-vals) % q
    char = np.exp(2j * np.pi * vals[:, None] * vals[None, :] / q)
    dist = np.minimum(vals, q - vals)
    orbits = [(0,)]
    for k in range(1, q):
        orb = tuple(sorted({k, (-k) % q}))
        if orb not in orbits:
            orbits.append(orb)
    phase = char[1] if q > 1 else np.ones(q)
    return FiniteAbelianGroup("Z%d" % q, q, add, neg, char, dist,
                              tuple(orbits), phase)


def klein_group():
    q = 4
    vals = np.arange(q)
    add = vals[:, None] ^ vals[None, :]
    neg = vals.copy()
    # Characters indexed by two-bit dot products.
    char = np.empty((q, q), complex)
    for k in vals:
        for x in vals:
            dot = ((k & 1) * (x & 1) + ((k >> 1) & 1) * ((x >> 1) & 1)) % 2
            char[k, x] = (-1) ** dot
    dist = np.array([0, 1, 1, 1])
    # Full Aut(V4)=S3 invariance ties the three nontrivial frequencies.
    phase = np.ones(q, complex)
    return FiniteAbelianGroup("V4", q, add, neg, char, dist,
                              ((0,), (1, 2, 3)), phase)


GROUPS = [cyclic_group(q) for q in (2, 3, 4, 5)] + [klein_group()]
BETA, GAMMA = 1.1, 0.7


def packed(ch, q):
    return sum(int(x) * (q ** i) for i, x in enumerate(ch))


def canonical_charge(raw, perm, auts, q):
    n = len(raw)
    mapped = [0] * n
    for i, x in enumerate(raw):
        mapped[perm[i]] = int(x)
    variants = [tuple(mapped[a.index(k)] for k in range(n)) for a in auts]
    return min(variants, key=lambda x: packed(x, q))


def child_mask(parent_mask, n, ideal):
    n1 = n + 1
    out = 0
    for i in range(n):
        for j in range(n):
            if (parent_mask >> (i * n + j)) & 1:
                out |= 1 << (i * n1 + j)
    for i in range(n):
        if (ideal >> i) & 1:
            out |= 1 << (i * n1 + n)
    return out


def event_weight(group, charges, maxima, decorations):
    af = np.exp(-0.5 * BETA * group.distance) * group.phase
    cf = np.exp(-GAMMA * group.distance)
    w = 1.0 + 0.0j
    qnew = 0
    for m, phi in zip(maxima, decorations):
        old = int(charges[m])
        new = int(group.add[old, phi])
        w *= af[phi] * cf[new] / cf[old]
        qnew = int(group.add[qnew, phi])
    return w * cf[qnew]


def grow_transfer(group, states):
    n = len(states[0][1])
    columns = []
    children = set()
    event_count = 0
    for pmask, ch in states:
        col = {}
        for ideal, maxima in ideals_and_maxelts(pmask, n):
            raw_mask = child_mask(pmask, n, ideal)
            cmask, perm, auts = canon_poset(raw_mask, n + 1)
            for dec in itertools.product(range(group.order), repeat=len(maxima)):
                raw = list(ch) + [0]
                qnew = 0
                for m, phi in zip(maxima, dec):
                    raw[m] = int(group.add[raw[m], phi])
                    qnew = int(group.add[qnew, phi])
                raw[n] = qnew
                cch = canonical_charge(raw, perm, auts, group.order)
                child = (cmask, cch)
                children.add(child)
                col[child] = col.get(child, 0.0j) + event_weight(group, ch, maxima, dec)
                event_count += 1
        columns.append(col)
    children = sorted(children, key=lambda s: (s[0], packed(s[1], group.order)))
    index = {s: i for i, s in enumerate(children)}
    T = np.zeros((len(children), len(states)), complex)
    for j, col in enumerate(columns):
        for state, weight in col.items():
            T[index[state], j] = weight
    return children, T, event_count


def build_growth(group, max_stage=4):
    states = {1: [(0, (0,))]}
    transfers, events = {}, {}
    for n in range(1, max_stage):
        states[n + 1], transfers[n], events[n] = grow_transfer(group, states[n])
    return states, transfers, events


def hasse_mask(mask, n):
    out = 0
    for i in range(n):
        for j in range(n):
            if not ((mask >> (i * n + j)) & 1):
                continue
            covered = any(((mask >> (i * n + k)) & 1)
                          and ((mask >> (k * n + j)) & 1)
                          for k in range(n))
            if not covered:
                out |= 1 << (i * n + j)
    return out


def relation_arrays(states, mode):
    n = len(states[0][1])
    rels, charges = [], []
    for mask, ch in states:
        use = mask if mode == "order" else hasse_mask(mask, n)
        rels.append([[(use >> (i * n + j)) & 1 for j in range(n)] for i in range(n)])
        charges.append(ch)
    return np.asarray(rels, dtype=np.int8), np.asarray(charges, dtype=np.int16)


def intrinsic_kernel(states, group, geom_r, charge_k, mode):
    """Permutation-averaged orbit Gram kernel, vectorized by permutations."""
    n = len(states[0][1])
    rel, ch = relation_arrays(states, mode)
    d = len(states)
    K = np.zeros((d, d), complex)
    for perm in itertools.permutations(range(n)):
        pp = np.asarray(perm)
        relp = rel[:, pp][:, :, pp]
        mismatch = np.sum(rel[:, None, :, :] != relp[None, :, :, :], axis=(2, 3))
        chp = ch[:, pp]
        diff = group.sub(ch[:, None, :], chp[None, :, :])
        charge = np.prod(charge_k[diff], axis=2)
        K += (geom_r ** mismatch) * charge
    K /= math.factorial(n)
    return 0.5 * (K + K.conj().T)


def softmax(x):
    z = np.exp(np.asarray(x) - np.max(x))
    return z / z.sum()


def parameters(x, group, symmetry):
    geom_r = 1.0 / (1.0 + np.exp(-x[0]))
    if symmetry == "full":
        freq = softmax(x[1:1 + group.order])
    else:
        orbit_mass = softmax(x[1:1 + len(group.aut_orbits)])
        freq = np.zeros(group.order)
        for mass, orbit in zip(orbit_mass, group.aut_orbits):
            for k in orbit:
                freq[k] = mass / len(orbit)
    charge_k = freq @ group.char
    return geom_r, freq, charge_k


def recursion_residual(Kn, Knp1, T):
    R = T.conj().T @ Knp1 @ T
    denom = np.vdot(Kn, Kn).real
    lam = np.vdot(Kn, R).real / denom if denom else 0.0
    residual = np.linalg.norm(R - lam * Kn) / max(np.linalg.norm(R), 1e-30)
    return float(residual), float(lam)


def kernel_diagnostics(K):
    ev = np.linalg.eigvalsh(K)
    tol = max(1e-10 * ev.max(), 1e-12)
    pos = ev[ev > tol]
    rank = len(pos)
    cond = float(pos.max() / pos.min()) if len(pos) else float("inf")
    return float(ev.min()), rank, cond


def fit_local_kernel(group, states, transfers, mode, symmetry, starts=7):
    dim = 1 + (group.order if symmetry == "full" else len(group.aut_orbits))

    def objective(x, details=False):
        r, freq, ck = parameters(x, group, symmetry)
        Ks = {n: intrinsic_kernel(states[n], group, r, ck, mode) for n in (1, 2, 3)}
        rec = [recursion_residual(Ks[n], Ks[n + 1], transfers[n]) for n in (1, 2)]
        # Keep the fit in the interior; a rank-one all-ones kernel is not an explanation.
        diags = [kernel_diagnostics(Ks[n]) for n in (1, 2, 3)]
        penalty = sum(max(0.0, math.log10(c) - 7.0) ** 2 for _, _, c in diags) * 1e-4
        loss = sum(r0 * r0 for r0, _ in rec) + penalty
        return (loss, r, freq, Ks, rec, diags) if details else loss

    rng = np.random.default_rng(20260817 + group.order * 101
                                + (0 if mode == "order" else 13)
                                + (0 if symmetry == "even" else 29))
    best = None
    for start in range(starts):
        x0 = np.zeros(dim)
        x0[0] = -1.2 + 0.3 * rng.standard_normal()
        x0[1:] = 0.2 * rng.standard_normal(dim - 1)
        result = minimize(objective, x0, method="L-BFGS-B",
                          bounds=[(-4.0, 4.0)] * dim,
                          options={"maxiter": 350, "ftol": 1e-14, "gtol": 1e-10})
        detail = objective(result.x, details=True)
        if best is None or detail[0] < best[0][0]:
            best = (detail, result.x, result.success)
    return best


def sewing_residual(group):
    w1 = np.exp(-0.8 * group.distance)
    w2 = np.exp(-1.3 * group.distance)
    conv = np.zeros(group.order)
    for h in range(group.order):
        conv[h] = sum(w1[g] * w2[group.add[group.neg[g], h]]
                      for g in range(group.order))
    conv /= conv[0]

    def dev(beta):
        target = np.exp(-beta * group.distance)
        return np.max(np.abs(conv - target))

    fit = minimize_scalar(dev, bounds=(1e-6, 8.0), method="bounded")
    return float(fit.fun), float(fit.x)


def diamond_collision(group):
    """Count inequivalent decorated diamond records per conserved interface."""
    configs = {}
    for a, b, c, e in itertools.product(range(group.order), repeat=4):
        raw = (a, b, c, e)
        swap = (b, a, e, c)
        conf = min((raw, swap), key=lambda z: packed(z, group.order))
        q0 = int(group.add[a, b])
        q1 = int(group.add[a, c])
        q2 = int(group.add[b, e])
        q3 = int(group.add[c, e])
        ch = (q0, q1, q2, q3)
        chs = (q0, q2, q1, q3)
        iface = min((ch, chs), key=lambda z: packed(z, group.order))
        configs.setdefault(iface, set()).add(conf)
    sizes = [len(v) for v in configs.values()]
    return len(configs), max(sizes), sum(x > 1 for x in sizes)


def phase_order(group):
    vals = group.phase
    if np.max(np.abs(vals.imag)) < 1e-12:
        return "real"
    return "complex"


def run_scan():
    rows = []
    print("Local-kernel finite-group rigidity scan")
    print("Fit: stages 1->2->3.  Prediction: stage 3->4.\n")
    for group in GROUPS:
        print("=== %s ===" % group.name)
        states, transfers, events = build_growth(group, 4)
        dims = tuple(len(states[n]) for n in range(1, 5))
        ranks = tuple(np.linalg.matrix_rank(transfers[n]) for n in range(1, 4))
        sew, beta3 = sewing_residual(group)
        iface_count, max_fiber, multi = diamond_collision(group)
        print("  sectors %s; transfer ranks %s; events %s" %
              (dims, ranks, tuple(events[n] for n in range(1, 4))))
        print("  diamond interfaces=%d, max fibre=%d, multi-fibres=%d" %
              (iface_count, max_fiber, multi))
        print("  sewing residual %.3e; scalar phase %s" % (sew, phase_order(group)))

        if group.name == "Z4" and dims != (1, 5, 41, 493):
            raise AssertionError("Z4 sector-count regression: %s" % (dims,))

        for mode in ("order", "links"):
            for symmetry in ("even", "full"):
                detail, x, success = fit_local_kernel(group, states, transfers,
                                                      mode, symmetry)
                loss, r, freq, Ks, train_rec, train_diag = detail
                K4 = intrinsic_kernel(states[4], group, r,
                                      parameters(x, group, symmetry)[2], mode)
                test_res, lam3 = recursion_residual(Ks[3], K4, transfers[3])
                d4 = kernel_diagnostics(K4)
                max_train = max(z[0] for z in train_rec)
                full_rank = all(diag[1] == len(states[n])
                                for n, diag in zip((1, 2, 3), train_diag))
                full_rank = full_rank and d4[1] == len(states[4])
                row = dict(group=group.name, geometry=mode, symmetry=symmetry,
                           sectors=dims, transfer_ranks=ranks,
                           diamond_max_fiber=max_fiber,
                           diamond_multi_interfaces=multi,
                           sewing_residual=sew, phase=phase_order(group),
                           geom_r=r, fourier_weights=freq.tolist(),
                           train_residual=max_train, stage4_residual=test_res,
                           lambdas=[z[1] for z in train_rec] + [lam3],
                           kernel_min_eigs=[z[0] for z in train_diag] + [d4[0]],
                           kernel_ranks=[z[1] for z in train_diag] + [d4[1]],
                           kernel_conditions=[z[2] for z in train_diag] + [d4[2]],
                           full_rank=full_rank, optimizer_success=bool(success))
                rows.append(row)
                print("  %-5s %-4s train %.3e -> stage4 %.3e; r=%.3f; "
                      "rank4=%d/%d cond4=%.2e" %
                      (mode, symmetry, max_train, test_res, r,
                       d4[1], len(states[4]), d4[2]))
        print()

    out = Path(__file__).with_name("local_kernel_group_scan.json")
    out.write_text(json.dumps(
        rows, indent=2,
        default=lambda value: value.item() if isinstance(value, np.generic)
        else str(value)), encoding="utf-8")
    print("saved %s" % out)

    # Constraint funnel: local sewing, genuine interface collision, full-rank
    # kernel, and predictive recursion residual below 5%.
    survivors = [r for r in rows
                 if r["sewing_residual"] < 1e-6
                 and r["diamond_max_fiber"] > 1
                 and r["full_rank"]
                 and r["stage4_residual"] < 0.05]
    print("\nSURVIVORS (sewing + collision + full rank + stage4 residual < 5%):")
    if survivors:
        for r in survivors:
            print("  %(group)s %(geometry)s/%(symmetry)s: train=%(train_residual).3e, "
                  "stage4=%(stage4_residual).3e" % r)
    else:
        print("  none")
    return rows


if __name__ == "__main__":
    run_scan()
