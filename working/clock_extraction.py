"""
clock_extraction.py -- extract the non-stationary clock phase from the
decorated Rideout-Sorkin stage-2 effective kernels rho_2^(N), N = 3..6.

Theory (qsg_nonstationary.tex, Prop. clock-signature): if the dominant
2-block of the truncation kernels is a balanced rotating block in a fixed
oblique frame, then in a fixed basis of the (converged) block subspace

    K_N  ~  s_N * G M(Theta_N) G,   M(Theta) = R(Theta)^T diag(kH,1) R(Theta),
    G symmetric positive (obliqueness kG, axis aG),  Theta_N = Theta0 + N*theta.

Observables per N: within-block eigenvalue ratio r_N and principal-axis
angle phi_N (mod pi). The RATIO oscillates; the ANGLE advances; theta is
the clock frequency (rad per growth stage).

Protocol (windows-not-limits):
  1. recompute rho_2^(N), N=3..6, by the sector DP of qsgc_truncation.py
     (same code path; sanity-pinned against its published ratios);
  2. rotate to the J-real basis (kernels become real symmetric -- exact
     J-symmetry is a theorem-level fact for this instance);
  3. check P4 (block subspace Cauchy), P1 (tail decay), P2 (ev2/ev3);
  4. extract (r_N, phi_N) in the common N=6 block frame;
  5. fit the 5-parameter rotating model to the 8 numbers (r_N, phi_N),
     N=3..6, and the 1-parameter null model (no rotation);
  6. OUT-OF-SAMPLE: predict r_7 and compare with the recorded offline
     N=7 value 1.6399 (the fit never sees it).

numpy only. Deterministic. Kernels saved to rho2_kernels.npz for reuse.
"""
import io
import time
import contextlib
import itertools
from collections import defaultdict
import numpy as np

t0 = time.time()

with contextlib.redirect_stdout(io.StringIO()):
    from dsg_rideout_sorkin import ideals, maxelts, grow, sig, a_fac as _a, c_fac as _c, all_histories

# ---------------------------------------------------------------- DP (verbatim logic from qsgc_truncation.py)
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

with contextlib.redirect_stdout(io.StringIO()):
    H2 = all_histories(2)
reps = {}
for r, l, c, W in H2:
    reps.setdefault(sig(2, r, c), (r, l, c))
S2 = sorted(reps)
assert len(S2) == 5

dp = {}
for si, s in enumerate(S2):
    r, l, c = reps[s]
    k = canon_int(2, r, c)
    if k not in dp: dp[k] = [(r, c), np.zeros(5, complex)]
    dp[k][1][si] += 1.0

kernels = {}
for n in range(2, 6):
    new = {}
    for k, ((r, c), amp) in dp.items():
        for r2, c2, w in dp_transitions(n, r, c):
            k2 = canon_int(n + 1, r2, c2)
            ent = new.get(k2)
            if ent is None: new[k2] = [(r2, c2), amp * w]
            else: ent[1] = ent[1] + amp * w
    dp = new
    A = np.array([v[1] for v in dp.values()])
    rho = A.conj().T @ A
    rho = rho / np.trace(rho).real
    kernels[n + 1] = (rho + rho.conj().T) / 2
    print(f"  DP N={n+1}: sectors={len(dp)}  ({time.time()-t0:.0f}s)")

np.savez("rho2_kernels.npz", **{f"N{N}": kernels[N] for N in kernels}, S2=np.array([str(s) for s in S2]))

# sanity: reproduce the published full-kernel top-2 ratios
PUB = {3: 1.6158, 4: 1.6402, 5: 1.4956, 6: 1.2735}
print("\n=== sanity: full-kernel top-2 ratios vs published ===")
for N in (3, 4, 5, 6):
    ev = np.linalg.eigvalsh(kernels[N])[::-1]
    print(f"  N={N}: ratio={ev[0]/ev[1]:.4f} (pub {PUB[N]})  mass={ev[0]+ev[1]:.4f}  ev2/ev3={ev[1]/ev[2]:.2f}")
    assert abs(ev[0]/ev[1] - PUB[N]) < 5e-4, "regression vs published ratios"

# ---------------------------------------------------------------- J-real basis
def negch(s): return (s[0], tuple((-q) % 4 for q in s[1]))
perm = [S2.index(negch(s)) for s in S2]           # J permutation on sectors
Pj = np.eye(5)[perm]
for N in (3, 4, 5, 6):                             # exact J-symmetry
    assert np.abs(kernels[N].conj() - Pj @ kernels[N] @ Pj.T).max() < 1e-9

# J-real orthonormal basis: self-paired sectors as-is; the pair -> (e+Je)/sqrt2, i(e-Je)/sqrt2
cols = []
done = set()
for i, s in enumerate(S2):
    j = perm[i]
    if i == j:
        v = np.zeros(5, complex); v[i] = 1.0; cols.append(v)
    elif i not in done:
        u = np.zeros(5, complex); u[i] = u[j] = 1/np.sqrt(2)
        w = np.zeros(5, complex); w[i] = 1j/np.sqrt(2); w[j] = -1j/np.sqrt(2)
        cols += [u, w]; done.add(j)
U = np.array(cols).T                               # unitary, columns J-fixed
K = {}
for N in (3, 4, 5, 6):
    Kr = U.conj().T @ kernels[N] @ U
    assert np.abs(Kr.imag).max() < 1e-9, "kernel not real in J-real basis"
    K[N] = Kr.real

# ---------------------------------------------------------------- P4 / P1 / P2 diagnostics
print("\n=== P4: block-subspace Cauchy; P1: tail decay; P2: gap growth ===")
tops = {}
for N in (3, 4, 5, 6):
    w, V = np.linalg.eigh(K[N])
    idx = np.argsort(w)[::-1]
    tops[N] = V[:, idx[:2]]
    tail = 1 - (w[idx[0]] + w[idx[1]])
    print(f"  N={N}: tail={tail:.4f}", end="")
    if N > 3:
        Pnow = tops[N] @ tops[N].T; Pprev = tops[N-1] @ tops[N-1].T
        print(f"  subspace dist to N-1 = {np.linalg.norm(Pnow - Pprev, 2):.4f}", end="")
    print()

# ---------------------------------------------------------------- block observables in the common frame
F = tops[6]                                        # reference frame (best-converged subspace)
obs = {}
print("\n=== block observables in the N=6 frame ===")
for N in (3, 4, 5, 6):
    B = F.T @ K[N] @ F                             # 2x2 real symmetric
    B = (B + B.T) / 2
    lam, vec = np.linalg.eigh(B)
    r = lam[1] / lam[0] if lam[0] > 0 else np.inf  # >=1 ratio
    r = max(r, 1/r)
    phi = 0.5 * np.arctan2(2*B[0,1], B[0,0]-B[1,1])  # principal axis angle mod pi
    obs[N] = (r, phi % np.pi)
    print(f"  N={N}: block ratio={r:.4f}  phi={np.degrees(obs[N][1]):7.2f} deg")
steps = [np.degrees((obs[N+1][1]-obs[N][1]) % np.pi) for N in (3,4,5)]
steps = [s if s <= 90 else s-180 for s in steps]   # wrap to (-90,90]
print("  principal-axis steps (deg, mod 180):", ", ".join(f"{s:+.2f}" for s in steps))

# ---------------------------------------------------------------- model fit
def model_block(theta_acc, kH, kG, aG):
    """K ~ G M(Theta) G, G=R(aG)^T diag(sqrt kG,1/sqrt kG) R(aG), M=R^T diag(kH,1) R."""
    c, s = np.cos(theta_acc), np.sin(theta_acc)
    R = np.array([[c, -s], [s, c]])
    M = R.T @ np.diag([kH, 1.0]) @ R
    cg, sg = np.cos(aG), np.sin(aG)
    Rg = np.array([[cg, -sg], [sg, cg]])
    G = Rg.T @ np.diag([np.sqrt(kG), 1/np.sqrt(kG)]) @ Rg
    Km = G @ M @ G
    lam, _ = np.linalg.eigh(Km)
    r = lam[1]/lam[0]; r = max(r, 1/r)
    phi = 0.5*np.arctan2(2*Km[0,1], Km[0,0]-Km[1,1])
    return r, phi % np.pi

def ang_d(a, b):
    d = (a - b) % np.pi
    return min(d, np.pi - d)

NS = (3, 4, 5, 6)
def loss(p, rotating=True):
    th, th0, lkH, lkG, aG = p
    kH, kG = np.exp(lkH), np.exp(lkG)
    L = 0.0
    for N in NS:
        Theta = th0 + (N * th if rotating else 0.0)
        r, phi = model_block(Theta, kH, kG, aG)
        L += (np.log(r) - np.log(obs[N][0]))**2 + (ang_d(phi, obs[N][1]))**2
    return L

def nelder_mead(f, x0, scale=0.3, iters=4000):
    n = len(x0)
    simplex = [np.array(x0, float)]
    for i in range(n):
        p = np.array(x0, float); p[i] += scale
        simplex.append(p)
    vals = [f(p) for p in simplex]
    for _ in range(iters):
        order = np.argsort(vals)
        simplex = [simplex[i] for i in order]; vals = [vals[i] for i in order]
        c = np.mean(simplex[:-1], axis=0)
        xr = c + (c - simplex[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = c + 2*(c - simplex[-1]); fe = f(xe)
            simplex[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            simplex[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5*(simplex[-1] - c); fc = f(xc)
            if fc < vals[-1]:
                simplex[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n+1):
                    simplex[i] = simplex[0] + 0.5*(simplex[i]-simplex[0])
                    vals[i] = f(simplex[i])
        if max(vals) - min(vals) < 1e-14: break
    i = int(np.argmin(vals))
    return simplex[i], vals[i]

rng = np.random.default_rng(20260709)
best, bl = None, np.inf
for trial in range(400):
    x0 = [rng.uniform(0.05, 1.5), rng.uniform(0, np.pi),
          rng.uniform(0, 1.5), rng.uniform(0, 1.5), rng.uniform(0, np.pi)]
    p, v = nelder_mead(lambda q: loss(q, True), x0)
    if v < bl: best, bl = p, v
bestn, bln = None, np.inf
for trial in range(200):
    x0 = [0.0, rng.uniform(0, np.pi), rng.uniform(0, 1.5), rng.uniform(0, 1.5), rng.uniform(0, np.pi)]
    p, v = nelder_mead(lambda q: loss(q, False), x0)
    if v < bln: bestn, bln = p, v

th, th0, lkH, lkG, aG = best
th = th % np.pi
print("\n=== rotating-block model fit (N=3..6; 5 params, 8 data) ===")
print(f"  theta (clock frequency)   = {th:.4f} rad/stage = {np.degrees(th):.2f} deg/stage (mod 180)")
print(f"  kappa_H (block balance)   = {np.exp(lkH):.4f}")
print(f"  kappa_G (frame obliqueness)= {np.exp(lkG):.4f}   axis {np.degrees(aG%np.pi):.1f} deg")
print(f"  fit residual (rotating)   = {bl:.3e}")
print(f"  fit residual (null theta=0)= {bln:.3e}   ratio null/rotating = {bln/max(bl,1e-300):.1f}")
for N in NS:
    r, phi = model_block(th0 + N*th, np.exp(lkH), np.exp(lkG), aG)
    print(f"  N={N}: model ratio={r:.4f} (obs {obs[N][0]:.4f})   model phi={np.degrees(phi):7.2f} (obs {np.degrees(obs[N][1]):7.2f})")

# ---------------------------------------------------------------- out-of-sample N=7
r7, phi7 = model_block(th0 + 7*th, np.exp(lkH), np.exp(lkG), aG)
print("\n=== OUT-OF-SAMPLE prediction at N=7 (fit never saw N=7) ===")
print(f"  predicted block ratio at N=7 = {r7:.4f}")
print(f"  recorded offline full-kernel ratio at N=7 = 1.6399")
print(f"  predicted principal-axis angle at N=7 = {np.degrees(phi7):.2f} deg (testable when the N=7 kernel is computed)")

# caveat: obs are block-projected ratios in the N=6 frame; published are full-kernel ratios.
full = {N: np.linalg.eigvalsh(kernels[N])[::-1] for N in NS}
print("\n  (block-projected vs full-kernel ratio, same N: " +
      ", ".join(f"N={N}: {obs[N][0]:.3f}/{full[N][0]/full[N][1]:.3f}" for N in NS) + ")")
print(f"\ntotal time {time.time()-t0:.0f}s")
