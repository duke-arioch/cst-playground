"""The conclusion package for the RS clock track.

Part 1 (exact): clock frequencies arg(mu) of the dominant conjugate pair for
every complex-leading J-closed Z4 slab ensemble (kinds in {0..3}^4, coupling
grid) -- exact spectral quantities, no truncation. Includes the deformed
benchmark (0,0,2,1) at (0.4,0.8) and the RS couplings (1.1,0.7).

Part 2 (model selection on the RS data): settling-rate model
theta_N = theta_inf*(1 - exp(-a(N-2))) vs constant-rate model, both with the
SAME bounded obliqueness (kappa <= 5), fit to the 5-horizon stage-2 series
(ratios + angles). Constant is nested in settling (a -> infinity), so the
residual improvement measures the evidence for settling. Reports theta_inf
and the model-free geometric extrapolation of the measured steps.
"""
import itertools
import numpy as np
from z4core import face_amp, charge_cost

# ---------------- Part 1: exact slab clock frequencies ----------------
SIG = list(itertools.product(range(4), repeat=2))
IDX = {s: i for i, s in enumerate(SIG)}
Jp = [IDX[((-a) % 4, (-b) % 4)] for (a, b) in SIG]
S = np.zeros((16, 16)); S[Jp, range(16)] = 1
PATTERNS = [(1, 1), (1, 3), (3, 1), (1, 1)]

def build(kinds, beta, gamma):
    T = np.zeros((16, 16), complex)
    for (a, b) in SIG:
        for (c1, c2), kind in zip(PATTERNS, kinds):
            ph = (1j) ** (kind % 4)
            for g in range(4):
                T[IDX[(b, g)], IDX[(a, b)]] += \
                    ph * face_amp((c1 * a + c2 * b + g) % 4, beta) * charge_cost((b + g) % 4, gamma)
    return T + S @ T.conj() @ S

def clock_freq(TJ):
    ev = np.linalg.eigvals(TJ)
    ev = ev[np.argsort(-np.abs(ev))]
    mu = ev[0]
    if abs(mu.imag) <= 1e-9 * abs(mu):
        return None, 0.0
    other = [m for m in ev if abs(m.imag) <= 1e-9 * max(abs(m), 1e-30)]
    margin = (abs(mu) - abs(other[0])) / abs(mu) if other else 1.0
    return abs(np.angle(mu)), margin

print("=== Part 1: exact Z4 slab clock frequencies (quantum-phase points) ===")
th, mg = clock_freq(build((0, 0, 2, 1), 0.4, 0.8))
print(f"  deformed benchmark (0,0,2,1) at (0.4,0.8):  theta = {th:.4f} rad/step = {np.degrees(th):.1f} deg  (margin {mg:.2f})")

freqs = []
rs_point = []
for kinds in itertools.product(range(4), repeat=4):
    for beta in (0.4, 0.8, 1.1):
        for gamma in (0.3, 0.7, 1.0):
            t, m = clock_freq(build(kinds, beta, gamma))
            if t is not None and m > 0.02:
                freqs.append(t)
                if (beta, gamma) == (1.1, 0.7):
                    rs_point.append((kinds, t, m))
freqs = np.array(freqs)
print(f"  complex-leading points found: {len(freqs)} (margin > 2%)")
print(f"  clock-frequency distribution: min={freqs.min():.3f}  25%={np.percentile(freqs,25):.3f}  "
      f"median={np.median(freqs):.3f}  75%={np.percentile(freqs,75):.3f}  max={freqs.max():.3f} rad/step")
print(f"  at the RS couplings (beta,gamma)=(1.1,0.7): {len(rs_point)} complex-leading ensembles")
if rs_point:
    ts = np.array([t for _, t, _ in rs_point])
    print(f"    their clock frequencies: min={ts.min():.3f}  median={np.median(ts):.3f}  max={ts.max():.3f} rad/step")
    best = max(rs_point, key=lambda x: x[2])
    print(f"    largest-margin ensemble kinds={best[0]}: theta = {best[1]:.4f} rad/step = {np.degrees(best[1]):.1f} deg (margin {best[2]:.2f})")

# ---------------- Part 2: settling vs constant on the RS series ----------------
print("\n=== Part 2: settling-rate vs constant-rate model selection (RS stage-2 data) ===")
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
dat7 = np.load("rho2_kernels_n7.npz", allow_pickle=True)
dat = np.load("rho2_kernels.npz", allow_pickle=True)
kernels = {N: dat7[f"N{N}"] for N in (3, 4, 5, 6, 7)}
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
Kavg = sum(K[N] for N in (5, 6, 7)) / 3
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

def Theta_of(N, th_inf, a, Th0, settling):
    if not settling:
        return Th0 - (N - 2) * th_inf
    # cumulative sum of theta_j = th_inf*(1-exp(-a*(j-2))) for j = 3..N
    js = np.arange(3, N + 1)
    return Th0 - np.sum(th_inf * (1 - np.exp(-a * (js - 2))))

def make_loss(settling):
    def loss(p):
        th_inf, la, Th0, xH, xG, aG = p
        a = np.exp(la)
        kH = sig(xH, 1.0, 5.0); kG = sig(xG, 1.0, 5.0)
        L = 0.0
        for N in NS:
            r, ph = model_block(Theta_of(N, abs(th_inf), a, Th0, settling), kH, kG, aG)
            L += (np.log(r) - np.log(obs[N][0]))**2 + ang_d(ph, obs[N][1])**2
        return L
    return loss

def nelder_mead(f, x0, scale=0.3, iters=6000):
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
        if max(vals) - min(vals) < 1e-16: break
    i = int(np.argmin(vals))
    return simplex[i], vals[i]

rng = np.random.default_rng(11)
results = {}
for name, settling in (("settling", True), ("constant", False)):
    best, bl = None, np.inf
    for _ in range(1000):
        x0 = [rng.uniform(0.1, 1.2), rng.normal(-0.5, 1.0), rng.uniform(0, np.pi),
              rng.normal(0, 1.2), rng.normal(0, 1.2), rng.uniform(0, np.pi)]
        p, v = nelder_mead(make_loss(settling), x0)
        if v < bl: best, bl = p, v
    results[name] = (best, bl)
    th_inf, la, Th0, xH, xG, aG = best
    a = np.exp(la); kH = sig(xH, 1.0, 5.0); kG = sig(xG, 1.0, 5.0)
    print(f"\n  {name} model (kappa <= 5): residual = {bl:.3e}")
    print(f"    theta_inf = {abs(th_inf):.4f} rad/stage = {np.degrees(abs(th_inf)):.1f} deg"
          + (f"   settling rate a = {a:.3f}" if settling else "") + f"   kH={kH:.2f} kG={kG:.2f}")
    for N in NS + (8,):
        r, ph = model_block(Theta_of(N, abs(th_inf), a, Th0, settling), kH, kG, aG)
        o = f"(obs {obs[N][0]:.4f} / {np.degrees(obs[N][1]):6.2f})" if N in obs else "PREDICTION"
        print(f"    N={N}: ratio={r:.4f}  phi={np.degrees(ph):7.2f}  {o}")
    if settling:
        steps = [np.degrees(abs(th_inf) * (1 - np.exp(-a * (j - 2)))) for j in (4, 5, 6, 7, 8)]
        print(f"    implied per-stage rates at N=4..8: " + " / ".join(f"{s:.1f}" for s in steps) + " deg")

rs, rc = results["settling"][1], results["constant"][1]
print(f"\n  residual ratio constant/settling = {rc/max(rs,1e-300):.1f}  "
      f"(constant is nested in settling; ratio >> 1 favors a settling rate)")

# model-free geometric extrapolation of the measured steps on the isolated block
s56, s67 = 25.36, 33.67   # pairwise-frame magnitudes, deg
s45 = 5.92
r1 = (s67 - s56) / (s56 - s45)
s_inf = s67 + (s67 - s56) * r1 / (1 - r1) if r1 < 1 else float("nan")
print(f"\n  model-free geometric extrapolation of measured steps: theta_inf ~ {s_inf:.1f} deg = {np.radians(s_inf):.3f} rad/stage")
