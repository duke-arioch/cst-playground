"""Decoherence functional of the coarse-sector partition.

Fine sector at stage n: (canonical poset, charge vector) as in fastdp.
Coarse sector for a kept subset S of size m: (canonical thinned poset on S, charges of S).
The deleted vertices are traced out coherently: u_sigma = sum_{s in sigma} A_past[s] e_s.
Coarse gram G[sigma, sigma'] = <A_{N,n} u_sigma, A_{N,n} u_sigma'>, averaged over all S.

Variants: with_charges=True keeps the charges of S as part of the record;
with_charges=False keeps only the thinned poset (coherent sum over everything else).

Engine helpers (ClassicalEngine, grow_to) mirror geomfp_checks.py, which cannot be
imported without running its assertions.

    python coarse/coarse_gram.py
"""
import contextlib
import io
import itertools
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from fastdp import Engine, canon_poset  # noqa: E402

BETA, GAMMA = 1.1, 0.7
RES = os.path.join(HERE, "results")


class ClassicalEngine(Engine):
    def __init__(self, beta, gamma):
        super().__init__(beta, gamma)
        self.AF = np.abs(self.AF).astype(complex)
        self._combos = {}


def grow_to(eng, n):
    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    for m in range(1, n):
        layer = eng.step(layer, m)
    return layer


def packed(t):
    return sum(v << (2 * k) for k, v in enumerate(t))


def thin_sector(mask, n, ch, keep, with_charges=True):
    m = len(keep)
    pos = {v: i for i, v in enumerate(keep)}
    cm = 0
    for i in keep:
        for j in keep:
            if (mask >> (i * n + j)) & 1:
                cm |= 1 << (pos[i] * m + pos[j])
    cmask, perm, auts = canon_poset(cm, m)
    if not with_charges:
        return (cmask,)
    cc = [0] * m
    for i in range(m):
        cc[perm[i]] = ch[keep[i]]
    best = min((tuple(cc[a.index(k)] for k in range(m)) for a in auts), key=packed)
    return (cmask, best)


def soft_keys(mask, n, ch, m, with_charges):
    """P(coarse key | fine sector): uniformly random deletion of n-m vertices.
    Automorphism-invariant because it averages over every kept subset."""
    out = {}
    subsets = list(itertools.combinations(range(n), m))
    for S in subsets:
        key = thin_sector(mask, n, ch, S, with_charges)
        out[key] = out.get(key, 0.0) + 1.0 / len(subsets)
    return out


def coarse_gram(engine, n, N, m, with_charges=True, base=None):
    """Gram of the fuzzy coarse events at horizon N: u_sigma = sum_s P(sigma|s) A_past[s] e_s.
    Deleting the same canonical labels in two different sectors is not covariant (the
    canonical labels of distinct sectors are unrelated), so the deletion is independent
    on the two sides and the event is fuzzy. Returns (keys, G)."""
    if base is None:
        base = grow_to(engine, n)
    soft = {}
    for mask in sorted(base):
        ch, amps = base[mask]
        for r, row in enumerate(ch):
            soft[(mask, r)] = soft_keys(mask, n, tuple(int(x) for x in row), m, with_charges)
    keys = sorted({k for d in soft.values() for k in d})
    idx = {k: i for i, k in enumerate(keys)}
    K = len(keys)
    layer = {}
    for mask in sorted(base):
        ch, amps = base[mask]
        wide = np.zeros((ch.shape[0], K), complex)
        for r in range(ch.shape[0]):
            for key, p in soft[(mask, r)].items():
                wide[r, idx[key]] += p * amps[r, 0]
        layer[mask] = (ch.copy(), wide)
    for mm in range(n, N):
        layer = engine.step(layer, mm)
    G = np.zeros((K, K), complex)
    for (_, a) in layer.values():
        G += a.conj().T @ a
    return keys, G


def normalized_offdiag(G):
    d = np.sqrt(np.abs(np.diag(G)))
    d[d == 0] = 1
    D = G / np.outer(d, d)
    np.fill_diagonal(D, 0)
    return D


def spearman(a, b):
    from scipy.stats import spearmanr
    return float(spearmanr(a, b).correlation)


def j_key(key):
    """charge conjugation on a coarse key: negate charges, re-canonicalize."""
    if len(key) == 1:
        return key
    cmask, ch = key
    m = len(ch)
    _, _, auts = canon_poset(cmask, m)
    neg = tuple((-q) % 4 for q in ch)
    return (cmask, min((tuple(neg[a.index(k)] for k in range(m)) for a in auts), key=packed))


def compare(n, N, m, with_charges, eng, ce, base_q, base_c):
    t0 = time.time()
    keys, Gq = coarse_gram(eng, n, N, m, with_charges, base_q)
    keys_c, Gc = coarse_gram(ce, n, N, m, with_charges, base_c)
    assert keys == keys_c
    idx = {k: i for i, k in enumerate(keys)}
    P = np.zeros((len(keys), len(keys)))
    for k in keys:
        P[idx[j_key(k)], idx[k]] = 1
    j_defect = float(np.abs(Gq.conj() - P @ Gq @ P.T).max() / np.abs(Gq).max())
    assert j_defect < 1e-10, f"coarse gram not J-covariant: {j_defect:.2e}"
    tag = f"n{n}_N{N}_m{m}_{'charges' if with_charges else 'order'}"
    np.savez(os.path.join(RES, f"gram_{tag}.npz"), Gq=Gq, Gc=Gc, keys=np.array([str(k) for k in keys]))
    dq, dc = np.abs(np.diag(Gq)), np.abs(np.diag(Gc))
    Gq, Gc = Gq / dq.sum(), Gc / dc.sum()
    dq, dc = dq / dq.sum(), dc / dc.sum()
    Dq, Dc = normalized_offdiag(Gq), normalized_offdiag(Gc)
    heavy = dc >= 1e-3
    out = {"n": n, "N": N, "m": m, "with_charges": with_charges, "coarse_sectors": len(keys),
           "heavy_sectors": int(heavy.sum()), "heavy_mass": float(dc[heavy].sum()),
           "diag_spearman": spearman(dq, dc), "diag_max_abs_dev": float(np.abs(dq - dc).max()),
           "diag_max_ratio_dev_heavy": float(np.abs(dq / np.where(dc > 0, dc, 1) - 1)[heavy].max()),
           "diag_tv": float(0.5 * np.abs(dq - dc).sum()),
           "offdiag_max_coherence_q": float(np.abs(Dq).max()),
           "offdiag_max_imag_q": float(np.abs(Dq.imag).max()),
           "offdiag_max_imag_q_unnormalized": float(np.abs(Gq.imag).max()),
           "offdiag_max_qc_complex_dev": float(np.abs(Dq - Dc).max()),
           "offdiag_max_qc_dev_heavy": float(np.abs(Dq - Dc)[np.ix_(heavy, heavy)].max()) if heavy.sum() > 1 else 0.0,
           "gram_hs_rel_dev": float(np.linalg.norm(Gq - Gc) / np.linalg.norm(Gc)),
           "gram_max_abs_dev_over_trace": float(np.abs(Gq - Gc).max()),
           "j_covariance_defect": j_defect, "seconds": time.time() - t0}
    if with_charges:
        pq, pc = {}, {}
        for k, a, b in zip(keys, dq, dc):
            pq[k[0]] = pq.get(k[0], 0) + a
            pc[k[0]] = pc.get(k[0], 0) + b
        ps = sorted(pq)
        out["order_marginal_max_abs_dev"] = float(max(abs(pq[p] - pc[p]) for p in ps))
        out["order_marginal_max_ratio_dev"] = float(max(abs(pq[p] / pc[p] - 1) for p in ps if pc[p] > 0))
        out["order_marginal"] = {str(p): [pq[p], pc[p]] for p in ps}
    return out


def brute_gate(n, m, eng):
    """Coarse diagonal at horizon N=n from the engine vs from every decorated history (no shared code)."""
    with contextlib.redirect_stdout(io.StringIO()):
        import dsg_rideout_sorkin as dsg
        H = dsg.all_histories(n)
    fine_amp = {}
    for rel, links, ch, W in H:
        mask = 0
        for (i, j) in rel:
            mask |= 1 << (i * n + j)
        cmask, perm, auts = canon_poset(mask, n)
        cc = [0] * n
        for i in range(n):
            cc[perm[i]] = ch[i]
        ch_c = min((tuple(cc[a.index(k)] for k in range(n)) for a in auts), key=packed)
        fine_amp[(cmask, ch_c)] = fine_amp.get((cmask, ch_c), 0) + W
    brute_mu = {}
    for (cmask, ch_c), a in fine_amp.items():
        for key, p in soft_keys(cmask, n, ch_c, m, True).items():
            brute_mu[key] = brute_mu.get(key, 0) + p * p * abs(a) ** 2
    keys, G = coarse_gram(eng, n, n, m, True)
    worst = 0.0
    for k, g in zip(keys, np.diag(G)):
        worst = max(worst, abs(g.real - brute_mu.get(k, 0)))
    return worst


def main():
    os.makedirs(RES, exist_ok=True)
    eng, ce = Engine(BETA, GAMMA), ClassicalEngine(BETA, GAMMA)
    for n in (3, 4):
        g = brute_gate(n, n - 1, eng)
        print(f"brute-force gate n={n} m={n - 1}: max |mu_engine - mu_brute| = {g:.2e}")
        assert g < 1e-12
    plan = [(3, 4, 2), (4, 5, 3), (4, 5, 2), (4, 6, 3), (5, 6, 3), (5, 6, 4)]
    results = []
    bases = {}
    for n, N, m in plan:
        if n not in bases:
            bases[n] = (grow_to(eng, n), grow_to(ce, n))
        for wc in (True, False):
            r = compare(n, N, m, wc, eng, ce, *bases[n])
            results.append(r)
            print(f"n={n} N={N} m={m} charges={wc}: K={r['coarse_sectors']} heavy={r['heavy_sectors']} "
                  f"diagTV={r['diag_tv']:.2e} ratioDevHeavy={r['diag_max_ratio_dev_heavy']:.2e} "
                  f"| offdiag coh={r['offdiag_max_coherence_q']:.3f} maxIm={r['offdiag_max_imag_q']:.2e} "
                  f"|Dq-Dc|={r['offdiag_max_qc_complex_dev']:.2e} heavy={r['offdiag_max_qc_dev_heavy']:.2e} "
                  f"HSrel={r['gram_hs_rel_dev']:.2e} | J={r['j_covariance_defect']:.1e} "
                  + (f"| orderMarg dev={r['order_marginal_max_abs_dev']:.2e} ratio={r['order_marginal_max_ratio_dev']:.2e} " if wc else "")
                  + f"({r['seconds']:.0f}s)", flush=True)
            with open(os.path.join(RES, "coarse_gram.json"), "w") as f:
                json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
