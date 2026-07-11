"""Final refit of the oblique-rotation clock model on the full N=4..8 arc,
constant vs settling true rate, with N=9 predictions for the record."""
import numpy as np

d8 = np.load("rho2_kernels_n8.npz", allow_pickle=True)
dS = np.load("rho2_kernels.npz", allow_pickle=True)
NS = (3, 4, 5, 6, 7, 8)
K0 = {N: d8[f"N{N}"] for N in NS}
S2 = [tuple(eval(s)) for s in dS["S2"]]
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
K = {N: (U.conj().T @ K0[N] @ U).real for N in NS}
Kavg = sum(K[N] for N in (6, 7, 8)) / 3
w, V = np.linalg.eigh(Kavg)
Fa = V[:, np.argsort(w)[::-1][:2]]
obs = {}
for N in NS:
    B = Fa.T @ K[N] @ Fa; B = (B + B.T) / 2
    phi = 0.5 * np.arctan2(2 * B[0, 1], B[0, 0] - B[1, 1]) % np.pi
    lam = np.linalg.eigvalsh(B)
    r = lam[1] / lam[0]; r = max(r, 1 / r)
    obs[N] = (r, phi)

def model_block(Theta, kH, kG, aG):
    c, s = np.cos(Theta), np.sin(Theta)
    R = np.array([[c, -s], [s, c]])
    M = R.T @ np.diag([kH, 1.0]) @ R
    cg, sg = np.cos(aG), np.sin(aG)
    Rg = np.array([[cg, -sg], [sg, cg]])
    G = Rg.T @ np.diag([np.sqrt(kG), 1 / np.sqrt(kG)]) @ Rg
    Km = G @ M @ G
    lam = np.linalg.eigvalsh(Km)
    r = lam[1] / lam[0]; r = max(r, 1 / r)
    ph = 0.5 * np.arctan2(2 * Km[0, 1], Km[0, 0] - Km[1, 1])
    return r, ph % np.pi

def ang_d(a, b):
    d = (a - b) % np.pi
    return min(d, np.pi - d)
def sig(x, lo, hi):
    return lo + (hi - lo) * 0.5 * (np.tanh(x) + 1)
def Theta_of(N, th, a, Th0, settling):
    if not settling:
        return Th0 - (N - 2) * th
    js = np.arange(3, N + 1)
    return Th0 - np.sum(th * (1 - np.exp(-a * (js - 2))))

FIT = (4, 5, 6, 7, 8)
def make_loss(settling):
    def loss(p):
        th, la, Th0, xH, xG, aG = p
        a = np.exp(min(la, 8.0))
        kH = sig(xH, 1.0, 8.0); kG = sig(xG, 1.0, 8.0)
        L = 0.0
        for N in FIT:
            r, ph = model_block(Theta_of(N, abs(th), a, Th0, settling), kH, kG, aG)
            L += (np.log(r) - np.log(obs[N][0]))**2 + ang_d(ph, obs[N][1])**2
        return L
    return loss

def nelder_mead(f, x0, scale=0.3, iters=3000):
    n = len(x0)
    simplex = [np.array(x0, float)]
    for i in range(n):
        p = np.array(x0, float); p[i] += scale
        simplex.append(p)
    vals = [f(p) for p in simplex]
    for _ in range(iters):
        o = np.argsort(vals)
        simplex = [simplex[i] for i in o]; vals = [vals[i] for i in o]
        c = np.mean(simplex[:-1], axis=0)
        xr = c + (c - simplex[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = c + 2 * (c - simplex[-1]); fe = f(xe)
            simplex[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            simplex[-1], vals[-1] = xr, fr
        else:
            xc = c + 0.5 * (simplex[-1] - c); fc = f(xc)
            if fc < vals[-1]: simplex[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    simplex[i] = simplex[0] + 0.5 * (simplex[i] - simplex[0])
                    vals[i] = f(simplex[i])
        if max(vals) - min(vals) < 1e-15: break
    i = int(np.argmin(vals))
    return simplex[i], vals[i]

rng = np.random.default_rng(42)
for name, settling in (("constant", False), ("settling", True)):
    best, bl = None, np.inf
    for _ in range(400):
        x0 = [rng.uniform(0.05, 1.5), rng.normal(-0.5, 1.0), rng.uniform(0, np.pi),
              rng.normal(0, 1.2), rng.normal(0, 1.2), rng.uniform(0, np.pi)]
        p, v = nelder_mead(make_loss(settling), x0)
        if v < bl: best, bl = p, v
    th, la, Th0, xH, xG, aG = best
    a = np.exp(min(la, 8.0)); kH = sig(xH, 1.0, 8.0); kG = sig(xG, 1.0, 8.0)
    th = abs(th)                       # exactly what the loss used -- no remap
    tmod = th % np.pi
    theta_eff = min(tmod, np.pi - tmod)
    print(f"{name} (kappa<=8, fit N=4..8): residual={bl:.3e}  theta_raw={th:.4f} rad "
          f"({np.degrees(th):.1f} deg; mod-pi axis equiv {np.degrees(theta_eff):.1f} deg)  "
          f"kH={kH:.2f} kG={kG:.2f}" + (f"  a={a:.2f}" if settling else ""), flush=True)
    for N in NS + (9,):
        r, ph = model_block(Theta_of(N, th, a, Th0, settling), kH, kG, aG)
        tag = "fit" if N in FIT else ("OOS" if N == 3 else "PRD")
        o = f"(obs {obs[N][0]:.4f} / {np.degrees(obs[N][1]):6.2f})" if N in obs else "<- N=9 PREDICTION"
        print(f"  {tag} N={N}: ratio={r:.4f}  phi={np.degrees(ph):7.2f}  {o}", flush=True)
    print(flush=True)
