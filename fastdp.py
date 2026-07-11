"""
fastdp.py -- the poset-class-factored vectorized sector DP as a library, with
self-checks. [paper: Non-stationary note, Section 6; library + self-checking]

The engine behind the N=8 clock measurement (see working/fastdp.py for the
campaign artifact). Structural facts exploited: stage-N sectors are
(canonical N-poset, Aut-canonical charge vector) classes; the number of
DISTINCT POSETS is tiny (OEIS A000112: 63 at n=5, 2045 at n=7, 16999 at n=8)
-- all sector blowup is in the charges -- so canonicalization is computed once
per (parent poset class, growth ideal) and every per-sector operation
vectorizes over numpy arrays of sectors sharing a poset. Merging is grouped
by child poset class, so no layer is ever enumerated history by history.

Library use:
    from fastdp import Engine
    eng = Engine(beta=1.1, gamma=0.7)          # decorated RS couplings
    rho, count, basis = eng.kernel(N=6, base=2)  # effective kernel rho_base^(N)

Self-checks (python fastdp.py): sector counts 5/41/493/8547/203675 at stages
2..6; the published stage-2 kernel ratios 1.6158/1.6402/1.4956/1.2735 at
N=3..6; PSD and exact J-symmetry at every stage; base-3 kernels J-symmetric.
"""
import itertools
from collections import defaultdict
import numpy as np
from z4core import face_amp, charge_cost, Checks

# ---------------------------------------------------------------- poset canon
_canon_memo = {}

def canon_poset(mask, n):
    """canonical (min-bitmask) form of an n-poset given as bits i*n+j.
    Returns (cmask, perm, auts): perm maps input label i to canonical label
    perm[i]; auts are the automorphisms of the canonical form."""
    key = (mask, n)
    hit = _canon_memo.get(key)
    if hit is not None:
        return hit
    pairs = [(i, j) for i in range(n) for j in range(n) if (mask >> (i * n + j)) & 1]
    dn = [frozenset(i for (i, j) in pairs if j == x) for x in range(n)]
    up = [frozenset(j for (i, j) in pairs if i == x) for x in range(n)]
    inv = [(len(dn[x]), len(up[x])) for x in range(n)]
    for _ in range(3):
        inv = [(inv[x], tuple(sorted(inv[y] for y in dn[x])),
                tuple(sorted(inv[y] for y in up[x]))) for x in range(n)]
    cls = defaultdict(list)
    for x in range(n):
        cls[inv[x]].append(x)
    groups = [cls[k] for k in sorted(cls)]
    best, achievers = None, []
    for parts in itertools.product(*(itertools.permutations(g) for g in groups)):
        perm = [0] * n
        pos = 0
        for g, p in zip(groups, parts):
            for old in p:
                perm[old] = pos
                pos += 1
        m = 0
        for (i, j) in pairs:
            m |= 1 << (perm[i] * n + perm[j])
        if best is None or m < best:
            best, achievers = m, [tuple(perm)]
        elif m == best:
            achievers.append(tuple(perm))
    p0 = achievers[0]
    p0inv = [0] * n
    for i, v in enumerate(p0):
        p0inv[v] = i
    auts = sorted({tuple(p[p0inv[k]] for k in range(n)) for p in achievers})
    out = (best, p0, auts)
    _canon_memo[key] = out
    return out

def ideals_and_maxelts(mask, n):
    """all down-closed subsets (as bitmasks) of the n-poset, with maximal elements."""
    dnm = [0] * n
    upm = [0] * n
    for i in range(n):
        for j in range(n):
            if (mask >> (i * n + j)) & 1:
                dnm[j] |= 1 << i
                upm[i] |= 1 << j
    out = []
    for S in range(1 << n):
        ok = True
        s = S
        while s:
            j = (s & -s).bit_length() - 1
            if dnm[j] & ~S:
                ok = False
                break
            s &= s - 1
        if ok:
            M = [x for x in range(n) if (S >> x) & 1 and not (upm[x] & S)]
            out.append((S, M))
    return out

# ---------------------------------------------------------------- the engine
COMPACT_ROWS = 6_000_000

class Engine:
    """Poset-class-factored sector DP for the Z4-decorated Rideout-Sorkin
    instance at couplings (beta, gamma). Layers are dicts
    {canonical poset mask: (charges uint8 (n_s, n), amplitudes complex (n_s, d))}."""

    def __init__(self, beta, gamma):
        self.beta, self.gamma = beta, gamma
        self.AF = np.array([face_amp(p, beta) for p in range(4)], complex)
        self.CF = np.array([charge_cost(q, gamma) for q in range(4)], float)
        self.CRATIO = np.array([[charge_cost((q + p) % 4, gamma) / charge_cost(q, gamma)
                                 for q in range(4)] for p in range(4)], float)
        self._combos = {}

    def combos(self, k):
        hit = self._combos.get(k)
        if hit is not None:
            return hit
        if k == 0:
            C = np.zeros((1, 0), dtype=np.uint8)
        else:
            C = np.array(list(itertools.product(range(4), repeat=k)),
                         dtype=np.uint8).reshape(-1, k)
        ap = np.prod(self.AF[C], axis=1) if k else np.ones(1, complex)
        qn = C.sum(axis=1).astype(np.int64) % 4 if k else np.zeros(1, np.int64)
        out = (C, qn, ap * self.CF[qn])
        self._combos[k] = out
        return out

    @staticmethod
    def _merge(bufk, bufa):
        keys = np.concatenate(bufk)
        amps = np.concatenate(bufa)
        uk, inv = np.unique(keys, return_inverse=True)
        out = np.zeros((len(uk), amps.shape[1]), complex)
        np.add.at(out, inv, amps)
        return uk, out

    def step(self, layer, n):
        """evolve a stage-n layer to stage n+1 (amplitudes carried along)."""
        n1 = n + 1
        templates = defaultdict(list)
        for pmask in layer:
            for S, M in ideals_and_maxelts(pmask, n):
                cm = 0
                for i in range(n):
                    for j in range(n):
                        if (pmask >> (i * n + j)) & 1:
                            cm |= 1 << (i * n1 + j)
                s = S
                while s:
                    x = (s & -s).bit_length() - 1
                    cm |= 1 << (x * n1 + n)
                    s &= s - 1
                cmask, perm, auts = canon_poset(cm, n1)
                templates[cmask].append((pmask, M, perm, auts))
        pow4 = 4 ** np.arange(n1, dtype=np.int64)
        newlayer = {}
        for cmask, tlist in sorted(templates.items()):
            bufk, bufa, rows = [], [], 0
            for (pmask, M, perm, auts) in tlist:
                ch, amp = layer[pmask]
                ns = ch.shape[0]
                k = len(M)
                C, qn, wb = self.combos(k)
                CH4 = [np.stack([(ch[:, m].astype(np.int64) + p) % 4 for p in range(4)])
                       for m in M]
                WR = [self.CRATIO[:, ch[:, m].astype(np.int64)] for m in M]
                pvs = [np.array([pow4[a[perm[i]]] for i in range(n1)], dtype=np.int64)
                       for a in auts]
                others = [i for i in range(n) if i not in M]
                stat = [(ch[:, others].astype(np.int64) @ pv[others]) if others
                        else np.zeros(ns, np.int64) for pv in pvs]
                for ci in range(C.shape[0]):
                    w = np.full(ns, wb[ci], complex)
                    for t in range(k):
                        w = w * WR[t][C[ci, t]]
                    keymin = None
                    for ai, pv in enumerate(pvs):
                        kk = stat[ai] + qn[ci] * pv[n]
                        for t, m in enumerate(M):
                            kk = kk + CH4[t][C[ci, t]] * pv[m]
                        keymin = kk if keymin is None else np.minimum(keymin, kk)
                    bufk.append(keymin)
                    bufa.append(amp * w[:, None])
                    rows += ns
                    if rows >= COMPACT_ROWS:
                        uk, ua = self._merge(bufk, bufa)
                        bufk, bufa, rows = [uk], [ua], len(uk)
            uk, ua = self._merge(bufk, bufa)
            chn = ((uk[:, None] >> (2 * np.arange(n1))) & 3).astype(np.uint8)
            newlayer[cmask] = (chn, ua)
        return newlayer

    @staticmethod
    def layer_count(layer):
        return sum(v[0].shape[0] for v in layer.values())

    @staticmethod
    def reseed_identity(layer):
        """replace amplitudes by the identity over this layer's sectors, in the
        canonical (mask, charge-key) order; returns (layer, basis list)."""
        basis = []
        for mask in sorted(layer):
            ch = layer[mask][0]
            for row in ch:
                basis.append((mask, tuple(int(x) for x in row)))
        d = len(basis)
        idx = {b: i for i, b in enumerate(basis)}
        out = {}
        for mask in sorted(layer):
            ch = layer[mask][0]
            amp = np.zeros((ch.shape[0], d), complex)
            for r, row in enumerate(ch):
                amp[r, idx[(mask, tuple(int(x) for x in row))]] = 1.0
            out[mask] = (ch, amp)
        return out, basis

    def kernel(self, N, base=2):
        """effective kernel rho_base^(N): grow to `base`, reseed identity over
        the base sectors, grow to N, return (rho, stage-N sector count, basis)."""
        layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
        for n in range(1, base):
            layer = self.step(layer, n)
        layer, basis = self.reseed_identity(layer)
        for n in range(base, N):
            layer = self.step(layer, n)
        rho = np.zeros((len(basis), len(basis)), complex)
        for (_, ua) in layer.values():
            rho += ua.conj().T @ ua
        rho = rho / np.trace(rho).real
        return (rho + rho.conj().T) / 2, self.layer_count(layer), basis

def jperm_of(basis):
    """the charge-conjugation permutation on a kernel basis (negate charges,
    re-canonicalize within the same poset class)."""
    idx = {b: i for i, b in enumerate(basis)}
    def packed(t):
        return sum(v << (2 * k) for k, v in enumerate(t))
    out = []
    for (mask, ch) in basis:
        n = len(ch)
        _, _, auts = canon_poset(mask, n)
        neg = tuple((-q) % 4 for q in ch)
        best = min((tuple(neg[a.index(k)] for k in range(n)) for a in auts), key=packed)
        out.append(idx[(mask, best)])
    return np.array(out)

# ---------------------------------------------------------------- self-checks
if __name__ == "__main__":
    import time
    chk = Checks("fastdp: poset-class-factored sector DP (library self-checks)")
    t0 = time.time()
    eng = Engine(beta=1.1, gamma=0.7)

    layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
    counts = []
    for n in range(1, 6):
        layer = eng.step(layer, n)
        counts.append(eng.layer_count(layer))
    chk.is_true("sector counts 5/41/493/8547/203675 at stages 2..6",
                counts == [5, 41, 493, 8547, 203675], str(counts))

    EXPECT_R = {3: 1.6158, 4: 1.6402, 5: 1.4956, 6: 1.2735}
    for N in (3, 4, 5, 6):
        rho, cnt, basis = eng.kernel(N, base=2)
        ev = np.linalg.eigvalsh(rho)[::-1]
        chk.near(f"stage-2 kernel ratio at N={N} matches manuscript",
                 ev[0] / ev[1], EXPECT_R[N], tol=5e-4)
        chk.greater(f"rho_2^({N}) PSD", ev[-1], -1e-12)
        Pj = np.eye(5)[jperm_of(basis)]
        chk.zero(f"rho_2^({N}) exactly J-symmetric",
                 np.abs(rho.conj() - Pj @ rho @ Pj.T).max(), tol=1e-12)

    rho3, cnt3, basis3 = eng.kernel(5, base=3)
    chk.near("base-3 kernel dimension = 41 sectors", len(basis3), 41, tol=0.5)
    Pj3 = np.eye(41)[jperm_of(basis3)]
    chk.zero("rho_3^(5) exactly J-symmetric",
             np.abs(rho3.conj() - Pj3 @ rho3 @ Pj3.T).max(), tol=1e-12)

    print(f"  (total {time.time()-t0:.1f} s)")
    chk.finish()
