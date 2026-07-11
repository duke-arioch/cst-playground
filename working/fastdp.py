"""fastdp.py -- poset-class-factored vectorized sector DP for the decorated RS
instance, built to reach N = 8 (~2e8 sectors) in workstation time.

Key structural facts exploited:
  * stage-N sectors = (canonical N-poset, Aut-canonical charge vector); the
    number of DISTINCT POSETS is tiny (A000112: 2045 at n=7, 16999 at n=8) --
    all the blowup is in charges;
  * the child poset and its canonicalization depend only on (parent poset
    class, growth ideal P) -- computed ONCE per pair, reused for every parent
    sector and every decoration combo;
  * weights and charge updates are elementwise over all sectors sharing a
    poset -> numpy vectorization;
  * merging is grouped by child poset class -> the full stage-8 layer is
    never materialized; each child class is merged, contracted into
    rho += V^H V, and discarded.

Validation: sector counts AND the 5x5 kernels rho_2^(N) must reproduce the
slow-DP results (rho2_kernels_n7.npz) at N = 3..7 before stage 8 runs.
"""
import io, sys, time, contextlib, itertools
from collections import defaultdict
import numpy as np

T0 = time.time()
def log(msg):
    print(f"[{(time.time()-T0)/60:6.1f} min] {msg}", flush=True)

with contextlib.redirect_stdout(io.StringIO()):
    from dsg_rideout_sorkin import all_histories, sig, BETA, GAMMA
from z4core import face_amp, charge_cost

AF = np.array([face_amp(p, BETA) for p in range(4)], complex)
CF = np.array([charge_cost(q, GAMMA) for q in range(4)], float)
CRATIO = np.array([[charge_cost((q + p) % 4, GAMMA) / charge_cost(q, GAMMA)
                    for q in range(4)] for p in range(4)], float)   # [phi, q]

# ---------------------------------------------------------------- poset canon
_canon_memo = {}

def canon_poset(mask, n):
    """canonical (min-bitmask) form of an n-poset given as bit i*n+j.
    Returns (cmask, perm, auts): perm maps input label i -> canonical label
    perm[i]; auts = automorphisms of the canonical form (perm tuples)."""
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
    """all down-closed subsets of the n-poset with their maximal elements."""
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

_combo_memo = {}
def combos(k):
    """decoration combos over k links: (4^k x k) uint8, amplitude products,
    new-element charges, base weights aprod*CF[qnew]."""
    hit = _combo_memo.get(k)
    if hit is not None:
        return hit
    if k == 0:
        C = np.zeros((1, 0), dtype=np.uint8)
    else:
        C = np.array(list(itertools.product(range(4), repeat=k)), dtype=np.uint8).reshape(-1, k)
    ap = np.prod(AF[C], axis=1) if k else np.ones(1, complex)
    qn = C.sum(axis=1).astype(np.int64) % 4 if k else np.zeros(1, np.int64)
    wb = ap * CF[qn]
    out = (C, qn, wb)
    _combo_memo[k] = out
    return out

# ---------------------------------------------------------------- layer step
COMPACT_ROWS = 6_000_000

def _merge(bufk, bufa):
    keys = np.concatenate(bufk)
    amps = np.concatenate(bufa)
    uk, inv = np.unique(keys, return_inverse=True)
    out = np.zeros((len(uk), 5), complex)
    np.add.at(out, inv, amps)
    return uk, out

def step(layer, n, keep, save_rho_only_into=None):
    """evolve stage-n layer {cmask: (ch uint8 (s,n), amp complex (s,5))} to n+1.
    keep=True -> return the new layer; else accumulate rho (5x5) and count."""
    n1 = n + 1
    # phase A: transition templates grouped by child class
    templates = defaultdict(list)   # cmask_child -> list of (pmask, M, perm, auts)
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
    log(f"  stage {n}->{n1}: {sum(len(v) for v in templates.values())} templates, "
        f"{len(templates)} child classes, canon memo {len(_canon_memo)}")

    pow4 = 4 ** np.arange(n1, dtype=np.int64)
    rho = np.zeros((5, 5), complex)
    total = 0
    newlayer = {}
    done = 0
    for cmask, tlist in sorted(templates.items()):
        bufk, bufa, rows = [], [], 0
        for (pmask, M, perm, auts) in tlist:
            ch, amp = layer[pmask]
            ns = ch.shape[0]
            k = len(M)
            C, qn, wb = combos(k)
            # per-link precomputes over this parent class
            CH4 = [np.stack([(ch[:, m].astype(np.int64) + p) % 4 for p in range(4)])
                   for m in M]                       # k arrays (4, ns)
            WR = [CRATIO[:, ch[:, m].astype(np.int64)] for m in M]   # k arrays (4, ns)
            # power vectors per automorphism (composed with perm)
            pvs = [np.array([pow4[a[perm[i]]] for i in range(n1)], dtype=np.int64)
                   for a in auts]
            # static key part: labels not in M and not the new element
            others = [i for i in range(n) if i not in M]
            stat = [ (ch[:, others].astype(np.int64) @ pv[others]) if others
                     else np.zeros(ns, np.int64) for pv in pvs ]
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
                    uk, ua = _merge(bufk, bufa)
                    bufk, bufa, rows = [uk], [ua], len(uk)
        uk, ua = _merge(bufk, bufa)
        if keep:
            chn = ((uk[:, None] >> (2 * np.arange(n1))) & 3).astype(np.uint8)
            newlayer[cmask] = (chn, ua)
        else:
            rho += ua.conj().T @ ua
        total += len(uk)
        done += 1
        if done % 2000 == 0:
            log(f"    ...{done}/{len(templates)} child classes, {total} sectors so far")
    if keep:
        return newlayer, total
    return rho, total

# ---------------------------------------------------------------- seeds (stage 2)
with contextlib.redirect_stdout(io.StringIO()):
    H2 = all_histories(2)
reps = {}
for r, l, c, W in H2:
    reps.setdefault(sig(2, r, c), (r, c))
S2 = sorted(reps)
assert len(S2) == 5
layer = {}
for si, s in enumerate(S2):
    rel, ch = reps[s]
    mask = 0
    for (i, j) in rel:
        mask |= 1 << (i * 2 + j)
    cmask, perm, auts = canon_poset(mask, 2)
    ch2 = [0, 0]
    for i in range(2):
        ch2[perm[i]] = ch[i]
    # Aut-minimal charge layout
    best = min(tuple(ch2[list(a).index(k)] for k in range(2)) for a in auts) if len(auts) > 1 else tuple(ch2)
    ent = layer.setdefault(cmask, [[], []])
    ent[0].append(best)
    ent[1].append(np.eye(5, dtype=complex)[si])
layer = {m: (np.array(v0, np.uint8), np.array(v1, complex)) for m, (v0, v1) in layer.items()}

# ---------------------------------------------------------------- run
ref = np.load("rho2_kernels_n7.npz", allow_pickle=True)
EXPECT = {3: 41, 4: 493, 5: 8547, 6: 203675, 7: 6422017}
kernels = {}
for n in range(2, 7):
    layer, total = step(layer, n, keep=True)
    rho = np.zeros((5, 5), complex)
    for (chn, ua) in layer.values():
        rho += ua.conj().T @ ua
    rho = rho / np.trace(rho).real
    rho = (rho + rho.conj().T) / 2
    kernels[n + 1] = rho
    dev = np.abs(rho - ref[f"N{n+1}"]).max()
    log(f"stage N={n+1}: sectors={total} (expect {EXPECT[n+1]})  kernel dev vs slow DP = {dev:.2e}")
    assert total == EXPECT[n + 1], "sector count mismatch -- canonical partition differs!"
    assert dev < 1e-9, "kernel mismatch vs validated slow DP!"

log("N<=7 fully validated against the slow DP; starting stage 8...")
rho8, total8 = step(layer, 7, keep=False)
rho8 = rho8 / np.trace(rho8).real
rho8 = (rho8 + rho8.conj().T) / 2
kernels[8] = rho8
log(f"stage N=8: sectors={total8}")
ev = np.linalg.eigvalsh(rho8)[::-1]
log(f"N=8: ratio={ev[0]/ev[1]:.4f}  mass2={ev[0]+ev[1]:.4f}  ev2/ev3={ev[1]/ev[2]:.2f}")
np.savez("rho2_kernels_n8.npz", **{f"N{N}": kernels[N] for N in kernels})
log("saved rho2_kernels_n8.npz")
