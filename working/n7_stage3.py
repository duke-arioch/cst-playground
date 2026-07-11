"""Stage-3-based effective kernels rho_3^(N), N = 4..7, for the decorated RS
instance (41-dim base). Independent clock series: per-horizon angle steps must
match the stage-2 series if the rotation is a property of the growth.
Also stores T32 (stage-2 -> stage-3 transfer) for the exact pullback check
T32^dag rho_3^(N) T32 proportional to rho_2^(N).
Saves rho3_kernels.npz progressively. Expected ~90-120 min (6.4M sectors at N=7)."""
import io, time, contextlib, itertools
from collections import defaultdict
import numpy as np

t0 = time.time()
with contextlib.redirect_stdout(io.StringIO()):
    from dsg_rideout_sorkin import ideals, maxelts, sig, a_fac as _a, c_fac as _c, all_histories

def canon_int(n, rel, ch):
    dn = [frozenset(i for i in range(n) if (i, j) in rel) for j in range(n)]
    up = [frozenset(j for j in range(n) if (i, j) in rel) for i in range(n)]
    inv = [(ch[x], len(dn[x]), len(up[x])) for x in range(n)]
    for _ in range(3):
        inv = [(inv[x], tuple(sorted(inv[y] for y in dn[x])),
                tuple(sorted(inv[y] for y in up[x]))) for x in range(n)]
    cls = defaultdict(list)
    for x in range(n): cls[inv[x]].append(x)
    groups = [cls[k] for k in sorted(cls)]
    best = None
    for parts in itertools.product(*(itertools.permutations(g) for g in groups)):
        perm = [0] * n
        pos = 0
        for g, p in zip(groups, parts):
            for old in p:
                perm[old] = pos; pos += 1
        m = 0
        for (i, j) in rel:
            m |= 1 << (perm[i] * n + perm[j])
        for old in range(n):
            m |= ch[old] << (n * n + 2 * perm[old])
        if best is None or m < best: best = m
    return best

def dp_transitions(n, rel, ch):
    for P in ideals(n, rel):
        M = maxelts(P, rel)
        rel_base = frozenset(set(rel) | {(x, n) for x in P})
        for combo in itertools.product(range(4), repeat=len(M)):
            ch2 = list(ch) + [0]
            w = 1 + 0j
            for m, phi in zip(M, combo):
                w *= _a(phi) * _c((ch[m] + phi) % 4) / _c(ch[m])
                ch2[m] = (ch2[m] + phi) % 4
                ch2[n] = (ch2[n] + phi) % 4
            w *= _c(ch2[n])
            yield rel_base, tuple(ch2), w

# ---- stage-2 sector reps (S2 order matches the stage-2 run) ----
with contextlib.redirect_stdout(io.StringIO()):
    H2 = all_histories(2)
reps = {}
for r, l, c, W in H2:
    reps.setdefault(sig(2, r, c), (r, l, c))
S2 = sorted(reps)

# ---- one DP step: stage-2 -> stage-3 classes, building T32 ----
stage3 = {}
for si, s in enumerate(S2):
    r, l, c = reps[s]
    for r2, c2, w in dp_transitions(2, r, c):
        k2 = canon_int(3, r2, c2)
        if k2 not in stage3: stage3[k2] = [(r2, c2), np.zeros(5, complex)]
        stage3[k2][1][si] += w
keys3 = sorted(stage3)
D3 = len(keys3)
print(f"stage-3 classes: {D3}", flush=True)
assert D3 == 41
T32 = np.array([stage3[k][1] for k in keys3])          # 41 x 5

# J permutation on stage-3 sectors (negate all charges)
jperm = []
for k in keys3:
    r, c = stage3[k][0]
    jperm.append(keys3.index(canon_int(3, r, tuple((-q) % 4 for q in c))))
jperm = np.array(jperm)

# ---- re-seed: identity amplitudes on the 41 stage-3 sectors ----
dp = {}
for i, k in enumerate(keys3):
    e = np.zeros(D3, complex); e[i] = 1.0
    dp[k] = [stage3[k][0], e]

kernels = {}
saved = {"T32": T32, "jperm": jperm, "keys3": np.array([str(k) for k in keys3])}
for n in range(3, 7):
    last = (n == 6)
    new = {}
    for k, ((r, c), amp) in dp.items():
        for r2, c2, w in dp_transitions(n, r, c):
            k2 = canon_int(n + 1, r2, c2)
            ent = new.get(k2)
            if last:
                if ent is None: new[k2] = amp * w
                else: new[k2] = ent + amp * w
            else:
                if ent is None: new[k2] = [(r2, c2), amp * w]
                else: ent[1] = ent[1] + amp * w
    dp = new
    if last:
        A = np.array(list(dp.values()))
    else:
        A = np.array([v[1] for v in dp.values()])
    rho = A.conj().T @ A
    rho = rho / np.trace(rho).real
    rho = (rho + rho.conj().T) / 2
    kernels[n + 1] = rho
    saved[f"N{n+1}"] = rho
    np.savez("rho3_kernels.npz", **saved)
    ev = np.linalg.eigvalsh(rho)[::-1]
    print(f"N={n+1}: sectors={len(dp)}  ratio={ev[0]/ev[1]:.4f}  mass2={ev[0]+ev[1]:.4f}  "
          f"ev2/ev3={ev[1]/ev[2]:.2f}  ({(time.time()-t0)/60:.1f} min)", flush=True)
print(f"done in {(time.time()-t0)/60:.1f} min", flush=True)
