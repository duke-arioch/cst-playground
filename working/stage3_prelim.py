"""Preliminary stage-3 analysis on N=4..6: exact pullback check against the
archived stage-2 kernels, J-structure, and dominant-block angle steps (with
isolation flags)."""
import numpy as np

d3 = np.load("rho3_kernels.npz", allow_pickle=True)
d2 = np.load("rho2_kernels_n7.npz", allow_pickle=True)
NS3 = [int(k[1:]) for k in d3.files if k.startswith("N")]
NS3.sort()
K3 = {N: d3[f"N{N}"] for N in NS3}
K2 = {N: d2[f"N{N}"] for N in (3, 4, 5, 6, 7)}
T32 = d3["T32"]              # 41 x 5
jperm = d3["jperm"]

print("stage-3 kernels available:", NS3)

# ---- 1. exact pullback: T32^dag rho3^(N) T32 proportional to rho2^(N) ----
print("\n=== pullback identity T32^dag rho_3^(N) T32 ~ rho_2^(N) ===")
for N in NS3:
    P = T32.conj().T @ K3[N] @ T32
    P = P / np.trace(P).real
    err = np.abs(P - K2[N]).max()
    print(f"  N={N}: max deviation after trace normalization = {err:.2e}")

# ---- 2. J-symmetry and J-pairing of the stage-3 dominant block ----
Pj = np.eye(41)[jperm]
print("\n=== J structure ===")
for N in NS3:
    err = np.abs(K3[N].conj() - Pj @ K3[N] @ Pj.T).max()
    print(f"  N={N}: J-symmetry deviation = {err:.2e}")
n_paired = int(np.sum(jperm != np.arange(41)))
print(f"  J-paired (non-self-paired) stage-3 sectors: {n_paired} of 41")

# J-real basis
cols, done = [], set()
for i in range(41):
    j = int(jperm[i])
    if i == j:
        v = np.zeros(41, complex); v[i] = 1.0; cols.append(v)
    elif i not in done:
        u = np.zeros(41, complex); u[i] = u[j] = 1/np.sqrt(2)
        w = np.zeros(41, complex); w[i] = 1j/np.sqrt(2); w[j] = -1j/np.sqrt(2)
        cols += [u, w]; done.add(j)
U = np.array(cols).T
KR = {}
for N in NS3:
    Kr = U.conj().T @ K3[N] @ U
    assert np.abs(Kr.imag).max() < 1e-9
    KR[N] = Kr.real

# ---- 3. dominant-block angles (flagged by isolation) ----
print("\n=== dominant-block angles (pairwise Procrustes; isolation flagged) ===")
tops, lams = {}, {}
for N in NS3:
    w, V = np.linalg.eigh(KR[N])
    idx = np.argsort(w)[::-1]
    tops[N] = V[:, idx[:2]]
    lams[N] = w[idx]
    print(f"  N={N}: ratio={lams[N][0]/lams[N][1]:.4f}  mass2={lams[N][0]+lams[N][1]:.4f}  ev2/ev3={lams[N][1]/lams[N][2]:.2f}")
for N in NS3[:-1]:
    M = tops[N+1].T @ tops[N]
    Uu, s, Vt = np.linalg.svd(M)
    O = Uu @ Vt
    B = O @ np.diag(lams[N][:2]) @ O.T
    ph = 0.5*np.arctan2(2*B[0,1], B[0,0]-B[1,1]) % np.pi
    st = (0.0 - ph) % np.pi
    st = st if st <= np.pi/2 else st - np.pi
    print(f"  step {N}->{N+1}: {np.degrees(st):+7.2f} deg  (subspace principal angles max "
          f"{np.degrees(np.arccos(np.clip(s,0,1))).max():.2f} deg; isolation at {N}: {lams[N][1]/lams[N][2]:.2f})")

# ---- 4. where does the stage-2 block sit inside the stage-3 kernel? ----
# lift the stage-2 dominant subspace through T32 (its image spans the reachable directions)
d2S = np.load("rho2_kernels.npz", allow_pickle=True)
S2 = [tuple(eval(s)) for s in d2S["S2"]]
def negch(s): return (s[0], tuple((-q) % 4 for q in s[1]))
perm2 = [S2.index(negch(s)) for s in S2]
cols2, done2 = [], set()
for i, s in enumerate(S2):
    j = perm2[i]
    if i == j:
        v = np.zeros(5, complex); v[i] = 1.0; cols2.append(v)
    elif i not in done2:
        u = np.zeros(5, complex); u[i] = u[j] = 1/np.sqrt(2)
        w = np.zeros(5, complex); w[i] = 1j/np.sqrt(2); w[j] = -1j/np.sqrt(2)
        cols2 += [u, w]; done2.add(j)
U2 = np.array(cols2).T
for N in NS3:
    K2r = (U2.conj().T @ K2[N] @ U2).real
    w2, V2 = np.linalg.eigh(K2r)
    top2 = V2[:, np.argsort(w2)[::-1][:2]]           # stage-2 dominant block (J-real basis)
    lift = T32 @ (U2 @ top2)                          # push into stage-3 space (complex 41x2)
    lift = U.conj().T @ lift                          # to stage-3 J-real coords
    q, _ = np.linalg.qr(lift.real)
    ov = np.linalg.svd(tops[N].T @ q[:, :2])[1]
    print(f"  N={N}: overlap singulars of lifted stage-2 block with stage-3 top-2: {ov.round(3)}")
