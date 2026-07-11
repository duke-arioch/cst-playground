"""The arbitration: principal-axis rotation steps through N=7, in three frame
conventions; then the constant-theta model refit on the isolated-block stages
(5,6,7) with the early stages as out-of-sample checks."""
import numpy as np

dat7 = np.load("rho2_kernels_n7.npz", allow_pickle=True)
dat = np.load("rho2_kernels.npz", allow_pickle=True)
kernels = {N: dat7[f"N{N}"] for N in (3, 4, 5, 6, 7)}
assert max(np.abs(kernels[N] - dat[f"N{N}"]).max() for N in (3, 4, 5, 6)) < 1e-12

S2 = [tuple(eval(s)) for s in dat["S2"]]
def negch(s): return (s[0], tuple((-q) % 4 for q in s[1]))
perm = [S2.index(negch(s)) for s in S2]
cols, done = [], set()
for i, s in enumerate(S2):
    j = perm[i]
    if i == j:
        v = np.zeros(5, complex); v[i] = 1.0; cols.append(v)
    elif i not in done:
        u = np.zeros(5, complex); u[i] = u[j] = 1/np.sqrt(2)
        w = np.zeros(5, complex); w[i] = 1j/np.sqrt(2); w[j] = -1j/np.sqrt(2)
        cols += [u, w]; done.add(j)
U = np.array(cols).T
K = {N: (U.conj().T @ kernels[N] @ U).real for N in kernels}
NS = (3, 4, 5, 6, 7)

tops, lams = {}, {}
for N in NS:
    w, V = np.linalg.eigh(K[N])
    idx = np.argsort(w)[::-1]
    tops[N] = V[:, idx[:2]]
    lams[N] = w[idx]

print("=== diagnostics through N=7 ===")
for N in NS:
    line = f"  N={N}: ratio={lams[N][0]/lams[N][1]:.4f}  tail={1-lams[N][0]-lams[N][1]:.4f}  ev2/ev3={lams[N][1]/lams[N][2]:.2f}"
    if N > 3:
        Pnow = tops[N] @ tops[N].T; Pprev = tops[N-1] @ tops[N-1].T
        line += f"  subspace dist to N-1 = {np.linalg.norm(Pnow-Pprev,2):.4f}"
    print(line)

print("\n=== principal-axis steps, three frame conventions ===")
# (a) fixed frame = N=7's own top-2 eigenbasis
F = tops[7]
phis = {}
for N in NS:
    B = F.T @ K[N] @ F; B = (B + B.T)/2
    phis[N] = 0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) % np.pi
print("  (a) fixed N=7 frame: " + "  ".join(
    f"{N}->{N+1}: {np.degrees(min((phis[N+1]-phis[N])%np.pi, np.pi-((phis[N+1]-phis[N])%np.pi))) * (1 if ((phis[N+1]-phis[N])%np.pi)<=np.pi/2 else -1):+7.2f}"
    for N in NS[:-1]))

# (b) fixed averaged frame (N=5..7)
Kavg = sum(K[N] for N in (5, 6, 7)) / 3
w, V = np.linalg.eigh(Kavg)
Fa = V[:, np.argsort(w)[::-1][:2]]
phia = {}
for N in NS:
    B = Fa.T @ K[N] @ Fa; B = (B + B.T)/2
    phia[N] = 0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) % np.pi
steps_a = []
for N in NS[:-1]:
    d = (phia[N+1]-phia[N]) % np.pi
    steps_a.append(d if d <= np.pi/2 else d - np.pi)
print("  (b) averaged frame:  " + "  ".join(f"{N}->{N+1}: {np.degrees(s):+7.2f}" for N, s in zip(NS[:-1], steps_a)))

# (c) pairwise Procrustes
print("  (c) pairwise:        ", end="")
for N in NS[:-1]:
    M = tops[N+1].T @ tops[N]
    Uu, s, Vt = np.linalg.svd(M)
    O = Uu @ Vt
    B = O @ np.diag(lams[N][:2]) @ O.T
    ph = 0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) % np.pi
    st = (0.0 - ph) % np.pi
    st = st if st <= np.pi/2 else st - np.pi
    print(f"{N}->{N+1}: {np.degrees(st):+7.2f} (|angles| {np.degrees(np.arccos(np.clip(s,0,1))).max():.2f})  ", end="")
print()

# ===== constant-theta model refit on the isolated stages 5,6,7 =====
def model_block(Theta, kH, kG, aG):
    c, s = np.cos(Theta), np.sin(Theta)
    R = np.array([[c, -s], [s, c]])
    M = R.T @ np.diag([kH, 1.0]) @ R
    cg, sg = np.cos(aG), np.sin(aG)
    Rg = np.array([[cg, -sg], [sg, cg]])
    G = Rg.T @ np.diag([np.sqrt(kG), 1/np.sqrt(kG)]) @ Rg
    Km = G @ M @ G
    lam, _ = np.linalg.eigh(Km)
    r = lam[1]/lam[0]; r = max(r, 1/r)
    ph = 0.5*np.arctan2(2*Km[0,1], Km[0,0]-Km[1,1])
    return r, ph % np.pi

def ang_d(a, b):
    d = (a - b) % np.pi
    return min(d, np.pi - d)

FIT_NS = (5, 6, 7)
obs = {N: (max(lams[N][0]/lams[N][1], lams[N][1]/lams[N][0]), phia[N]) for N in NS}

def loss(p):
    th, th0, lkH, lkG, aG = p
    kH, kG = np.exp(lkH), np.exp(lkG)
    L = 0.0
    for N in FIT_NS:
        r, ph = model_block(th0 + N*th, kH, kG, aG)
        L += (np.log(r) - np.log(obs[N][0]))**2 + ang_d(ph, obs[N][1])**2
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
            if fc < vals[-1]: simplex[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n+1):
                    simplex[i] = simplex[0] + 0.5*(simplex[i]-simplex[0])
                    vals[i] = f(simplex[i])
        if max(vals) - min(vals) < 1e-16: break
    i = int(np.argmin(vals))
    return simplex[i], vals[i]

rng = np.random.default_rng(20260709)
best, bl = None, np.inf
for _ in range(600):
    x0 = [rng.uniform(0.05, 1.55), rng.uniform(0, np.pi),
          rng.uniform(0, 1.5), rng.uniform(0, 1.5), rng.uniform(0, np.pi)]
    p, v = nelder_mead(loss, x0)
    if v < bl: best, bl = p, v

th, th0, lkH, lkG, aG = best
th = th % np.pi
print(f"\n=== constant-theta refit on the ISOLATED block window N=5,6,7 ===")
print(f"  theta = {th:.4f} rad/stage = {np.degrees(th):.2f} deg/stage;  kH={np.exp(lkH):.3f}  kG={np.exp(lkG):.3f}  residual={bl:.2e}")
for N in NS:
    r, ph = model_block(th0 + N*th, np.exp(lkH), np.exp(lkG), aG)
    tag = "fit " if N in FIT_NS else "OOS "
    print(f"  {tag}N={N}: model ratio={r:.4f} (obs {obs[N][0]:.4f})   model phi={np.degrees(ph):7.2f} (obs {np.degrees(obs[N][1]):7.2f})")
r8, ph8 = model_block(th0 + 8*th, np.exp(lkH), np.exp(lkG), aG)
print(f"  PREDICTION N=8: ratio={r8:.4f}  phi={np.degrees(ph8):.2f} deg")
