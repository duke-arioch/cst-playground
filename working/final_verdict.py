"""THE N=8 ARBITRATION: append rho_2^(8), measure the 7->8 principal-axis step
in three frame conventions, score the falsifier table, and check P1/P2/P4."""
import numpy as np

d8 = np.load("rho2_kernels_n8.npz", allow_pickle=True)
dS = np.load("rho2_kernels.npz", allow_pickle=True)
NS = (3, 4, 5, 6, 7, 8)
K0 = {N: d8[f"N{N}"] for N in NS}

S2 = [tuple(eval(s)) for s in dS["S2"]]
def negch(s): return (s[0], tuple((-q) % 4 for q in s[1]))
perm = [S2.index(negch(s)) for s in S2]
Pj = np.eye(5)[perm]
for N in NS:
    assert np.abs(K0[N].conj() - Pj @ K0[N] @ Pj.T).max() < 1e-9, f"J-symmetry fails at N={N}"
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

print("=== diagnostics through N=8 ===")
tops, lams = {}, {}
for N in NS:
    w, V = np.linalg.eigh(K[N])
    idx = np.argsort(w)[::-1]
    tops[N] = V[:, idx[:2]]
    lams[N] = w[idx]
    line = f"  N={N}: ratio={lams[N][0]/lams[N][1]:.4f}  tail={1-lams[N][0]-lams[N][1]:.4f}  ev2/ev3={lams[N][1]/lams[N][2]:.2f}"
    if N > 3:
        line += f"  subspace dist to N-1 = {np.linalg.norm(tops[N]@tops[N].T - tops[N-1]@tops[N-1].T, 2):.4f}"
    print(line)

print("\n=== principal-axis steps, three frame conventions ===")
def steps_in_frame(F, label):
    phis = {}
    for N in NS:
        B = F.T @ K[N] @ F; B = (B + B.T)/2
        phis[N] = 0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) % np.pi
    out = []
    for N in NS[:-1]:
        d = (phis[N+1] - phis[N]) % np.pi
        out.append(d if d <= np.pi/2 else d - np.pi)
    print(f"  ({label}) " + "  ".join(f"{N}->{N+1}: {np.degrees(s):+7.2f}" for N, s in zip(NS[:-1], out)))
    return out

steps_in_frame(tops[8], "fixed N=8 frame  ")
Kavg = sum(K[N] for N in (6, 7, 8)) / 3
w, V = np.linalg.eigh(Kavg)
steps_avg = steps_in_frame(V[:, np.argsort(w)[::-1][:2]], "averaged 6-8 frame")
print("  (pairwise Procrustes) ", end="")
pw = []
for N in NS[:-1]:
    M = tops[N+1].T @ tops[N]
    Uu, s, Vt = np.linalg.svd(M)
    O = Uu @ Vt
    B = O @ np.diag(lams[N][:2]) @ O.T
    ph = 0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) % np.pi
    st = (0.0 - ph) % np.pi
    st = st if st <= np.pi/2 else st - np.pi
    pw.append(st)
    print(f"{N}->{N+1}: {np.degrees(st):+7.2f}  ", end="")
print()

s78 = np.degrees(pw[-1])
print(f"\n=== FALSIFIER TABLE, 7->8 apparent axis step ===")
print(f"  parametric settling predicted:  ~ -2 deg   (ratio 2.12)")
print(f"  parametric constant predicted:  ~ -11 deg  (ratio 1.60)")
print(f"  model-free geometric predicted: ~ -38 deg  (ratio recovering high)")
print(f"  MEASURED:                       {s78:+.2f} deg  (ratio {lams[8][0]/lams[8][1]:.4f})")
print(f"\n  measured step sequence (pairwise): " + " / ".join(f"{np.degrees(s):+.1f}" for s in pw))
print(f"  measured rates (rad/stage) on isolated block (5->6 on): " +
      " / ".join(f"{abs(s):.3f}" for s in pw[2:]))
