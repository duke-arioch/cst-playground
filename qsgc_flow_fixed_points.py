"""
qsgc_flow_fixed_points.py -- verification artifact for the consistency /
flow-equation results of "Consistent Quantum Sequential Growth: the Flow
Equation and the Conservation-Law Theorem" (companion note).
[paper: QSG Consistency; canonical, self-checking]

Setting: a growth decoherence system D(g,g') = Z^-1 conj(W(g)) W(g')
rho(sigma(g), sigma(g')) with scalar weights W, Markov interface sigma, and a
PSD matching kernel rho on interface space. Truncation-consistency of the
family {D_N} is equivalent to the CONSISTENCY EQUATION  T^dag rho T = lambda rho
(called the "consistency equation" in earlier drafts; the filename is retained).

CHECKS (all assertions; script fails loudly on any regression):
 A. Superoperator spectrum: eigenvalues of rho -> T^dag rho T are exactly
    {mu_i conj(mu_j)} for mu_i the eigenvalues of T^dag (random T, d=6).
 B. Classification, generic case: every left-eigenvector dyad u u^dag is a
    fixed point; each |mu|^2 eigenspace of the superoperator is 1-dimensional
    (only rank-1 solutions exist when all eigenvalue moduli are distinct);
    cross-modulus mixtures violate the consistency equation.
 C. Jordan exclusion: for T with a Jordan block, no PSD fixed point touches
    the Jordan partner direction (support = geometric eigenvector only).
 D. Symmetry => coherent core: for T x I_2 (non-abelian commutant), every
    kron(u u^dag, M) with M PSD is a rank-2(rank M) fixed point.
 E. Emergent unitarity: the consistency equation is equivalent to the polar form
    rho^(1/2) T = sqrt(lambda) U rho^(1/2) with U an isometry of the GNS
    core; verified on the engineered rank-2 fixed point.
 F. Z4 instance (J-closed slab): J-closure makes the spectrum conjugation-
    symmetric; a genuinely complex eigenvalue gives an EXACTLY degenerate
    conjugate pair; the pair's rank-2 kernel solves the consistency equation to
    machine precision and is PSD and J-symmetric.
 G. Repaired truncation: with rho = identity (naive endpoint matching) the
    stage-2 measure ratio drifts with truncation stage N; with the fixed-
    point rho it is constant across N = 2..8 to machine precision.
 H. CSG corner / h-transform: a left eigenvector psi gives the rank-1 fixed
    point psi psi^dag, and the h-transformed weights w(e) psi(sigma(e)) /
    (mu psi(sigma)) satisfy the scalar Markov sum rule exactly -- the
    classical normalization of Rideout-Sorkin is the rank-1 flow solution.
"""
import itertools
import numpy as np
from z4core import face_amp, charge_cost, Checks

chk = Checks("qsgc_flow_fixed_points: consistency equation, classification, conserved charge")
rng = np.random.default_rng(7)
TOL = 1e-10

def superop(T):
    """Matrix of rho -> T^dag rho T acting on row-major vec(rho)."""
    Td = T.conj().T
    return np.kron(Td, T.T)          # vec_r(A X B) = (A kron B^T) vec_r(X)

# sanity-pin the kron convention itself
_A, _X, _B = (rng.normal(size=(3, 3)) for _ in range(3))
assert np.allclose((_A @ _X @ _B).reshape(-1), np.kron(_A, _B.T) @ _X.reshape(-1))

# ============================ CHECK A ============================
print("=== A. superoperator spectrum = {mu_i conj(mu_j)} (random T, d=6) ===")
d = 6
T = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
mu, U_L = np.linalg.eig(T.conj().T)          # T^dag u_i = mu_i u_i
S = superop(T)
sp = np.linalg.eigvals(S)
pred = np.array([m1 * np.conj(m2) for m1 in mu for m2 in mu])
# Hausdorff distance between the two spectra (robust pairing)
match = max(np.abs(sp[:, None] - pred[None, :]).min(axis=1).max(),
            np.abs(pred[:, None] - sp[None, :]).min(axis=1).max())
print(f"  max |spec(S) - {{mu_i mu_j*}}| = {match:.2e}")
chk.zero("superoperator spectrum is {mu_i conj(mu_j)}", match, tol=1e-8)

# ============================ CHECK B ============================
print("\n=== B. generic classification: only rank-1 fixed points ===")
mods = np.abs(mu)
gap = np.min(np.abs(mods[:, None] - mods[None, :]) + np.eye(d))
chk.greater("genericity: eigenvalue moduli all distinct", gap, 1e-3)
worst = 0.0
for i in range(d):
    u = U_L[:, i]
    rho1 = np.outer(u, u.conj())
    worst = max(worst, np.abs(T.conj().T @ rho1 @ T - abs(mu[i])**2 * rho1).max() / np.abs(rho1).max())
chk.zero("every left-eigenvector dyad solves the consistency equation", worst, tol=1e-8)
# each lambda = |mu_i|^2 eigenspace of S is exactly 1-dimensional
dims = [int(np.sum(np.abs(sp - abs(m)**2) < 1e-6)) for m in mu]
print(f"  dim of superoperator eigenspace at each |mu_i|^2: {dims}")
chk.is_true("each |mu_i|^2 eigenspace is 1-dim (rank-1 solutions only)", all(x == 1 for x in dims), str(dims))
u12 = U_L[:, 0] + U_L[:, 1]
rho_mix = np.outer(u12, u12.conj())
res_mix = np.abs(T.conj().T @ rho_mix @ T - abs(mu[0])**2 * rho_mix).max() / np.abs(rho_mix).max()
chk.greater("cross-modulus mixture violates the consistency equation", res_mix, 1e-2)

# ============================ CHECK C ============================
print("\n=== C. Jordan exclusion ===")
muJ = 0.8 + 0.4j
TJor = np.array([[muJ, 1.0], [0.0, muJ]], dtype=complex)
# T^dag = [[conj(mu),0],[1,conj(mu)]]: geometric eigenvector e_1, Jordan partner e_0
SJ = superop(TJor)
w, V = np.linalg.eig(SJ)
lamJ = abs(muJ)**2
psd_hits = []
for k in np.where(np.abs(w - lamJ) < 1e-8)[0]:
    M = V[:, k].reshape(2, 2)
    H = (M + M.conj().T) / 2
    ev, evec = np.linalg.eigh(H)
    if (ev > -1e-9).all() and ev.max() > 1e-9:                      # PSD candidate
        top = evec[:, np.argmax(ev)]
        psd_hits.append((int(np.sum(ev > 1e-9)), abs(top[0])))      # (rank, weight on Jordan partner e_0)
print(f"  PSD fixed points (rank, partner-component): {psd_hits}")
chk.is_true("Jordan partner direction excluded from every PSD fixed point",
            all(r == 1 and c < 1e-9 for r, c in psd_hits) and len(psd_hits) > 0, str(psd_hits))

# ============================ CHECK D ============================
print("\n=== D. symmetry (T x I2, non-abelian commutant) => coherent rank-2 core ===")
T2 = np.kron(T, np.eye(2))
u0 = U_L[:, 0]
Mr = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
Mpsd = Mr @ Mr.conj().T
rho2 = np.kron(np.outer(u0, u0.conj()), Mpsd)
lam2 = abs(mu[0])**2
res2 = np.abs(T2.conj().T @ rho2 @ T2 - lam2 * rho2).max() / np.abs(rho2).max()
rank2 = np.linalg.matrix_rank(rho2, tol=1e-9)
print(f"  residual = {res2:.2e}, rank = {rank2}")
chk.zero("kron(u u^dag, M_PSD) solves the consistency equation", res2, tol=1e-8)
chk.near("coherent core has rank 2", rank2, 2, tol=0.5)

# ============================ CHECK E ============================
print("\n=== E. emergent unitarity: rho^(1/2) T = sqrt(lambda) U rho^(1/2), U isometry ===")
ev, W2 = np.linalg.eigh(rho2)
keep = ev > 1e-11
sq = (W2[:, keep] * np.sqrt(ev[keep])) @ W2[:, keep].conj().T       # rho^(1/2)
pinv = (W2[:, keep] / np.sqrt(ev[keep])) @ W2[:, keep].conj().T     # rho^(-1/2) on support
Uc = sq @ T2 @ pinv / np.sqrt(lam2)
P = W2[:, keep] @ W2[:, keep].conj().T                              # projector onto core
iso_dev = np.abs(Uc.conj().T @ Uc - P).max()
polar_dev = np.abs(sq @ T2 - np.sqrt(lam2) * Uc @ sq).max()
print(f"  ||U^dag U - P_core|| = {iso_dev:.2e},  ||rho^1/2 T - sqrt(l) U rho^1/2|| = {polar_dev:.2e}")
chk.zero("U is an isometry of the GNS core", iso_dev, tol=1e-8)
chk.zero("polar form of the consistency equation holds", polar_dev, tol=1e-8)

# ============================ CHECK F ============================
print("\n=== F. Z4 J-closed slab: exact conjugate-pair degeneracy, rank-2 kernel ===")
SIGMAS = list(itertools.product(range(4), repeat=2))
idx = {s: i for i, s in enumerate(SIGMAS)}
Traw = np.zeros((16, 16), dtype=complex)
for sigma in SIGMAS:
    for (c1, c2, kind) in [(1, 1, +1), (1, 3, +1), (3, 1, +1), (1, 1, 0)]:
        ph = (1j)**kind if kind else 1.0
        for g in range(4):
            Traw[idx[(sigma[1], g)], idx[sigma]] += \
                ph * face_amp((c1 * sigma[0] + c2 * sigma[1] + g) % 4, 1.0) * charge_cost((sigma[1] + g) % 4, 0.8)
Jperm = [idx[((-a) % 4, (-b) % 4)] for (a, b) in SIGMAS]
Sj = np.zeros((16, 16)); Sj[Jperm, range(16)] = 1
TJc = Traw + Sj @ Traw.conj() @ Sj                                   # J-closed ensemble
chk.zero("J-covariance of the J-closed flow: conj(T) = S T S",
         np.abs(TJc.conj() - Sj @ TJc @ Sj).max())
evL, L = np.linalg.eig(TJc.conj().T)
o = np.argsort(-np.abs(evL)); evL, L = evL[o], L[:, o]
pair = next(i for i in range(len(evL) - 1)
            if abs(evL[i].imag) > 1e-8 and abs(evL[i].conj() - evL[i + 1]) < 1e-8)
print(f"  first complex pair at |mu| = {abs(evL[pair]):.6f} (positions {pair},{pair+1})")
chk.zero("conjugate pair EXACTLY degenerate in modulus",
         abs(abs(evL[pair]) - abs(evL[pair + 1])))
w1, w2 = L[:, pair], L[:, pair + 1]
rhoF = np.outer(w1, w1.conj()) + np.outer(w2, w2.conj())
lamF = abs(evL[pair])**2
resF = np.abs(TJc.conj().T @ rhoF @ TJc - lamF * rhoF).max() / np.abs(rhoF).max()
evF = np.linalg.eigvalsh(rhoF)
print(f"  flow residual = {resF:.2e}, rank = {np.sum(evF > 1e-10)}, min eig = {evF.min():.1e}")
chk.zero("rank-2 conjugate-pair kernel solves the consistency equation", resF, tol=1e-9)
chk.near("kernel rank is 2", int(np.sum(evF > 1e-10)), 2, tol=0.5)
chk.greater("kernel is PSD", evF.min(), -1e-12)
chk.zero("kernel is J-symmetric: conj(rho) = S rho S",
         np.abs(rhoF.conj() - Sj @ rhoF @ Sj).max(), tol=1e-9)

# ============================ CHECK G ============================
print("\n=== G. truncation repair: rho=I drifts, fixed-point rho is exact ===")
e_a, e_b = np.zeros(16, complex), np.zeros(16, complex)
e_a[idx[(1, 2)]] = 1.0; e_b[idx[(2, 3)]] = 1.0                       # two stage-2 interface states
def ratio(rho, k):
    M = np.linalg.matrix_power(TJc, k)
    va, vb = M @ e_a, M @ e_b
    return (va.conj() @ rho @ va).real / (vb.conj() @ rho @ vb).real
drift_id = [ratio(np.eye(16), k) for k in range(0, 7)]
drift_fx = [ratio(rhoF, k) for k in range(0, 7)]
rel_id = (max(drift_id) - min(drift_id)) / abs(np.mean(drift_id))
rel_fx = (max(drift_fx) - min(drift_fx)) / abs(np.mean(drift_fx))
print(f"  rho=I     : measure ratio over N-n=0..6 varies by {100*rel_id:.1f}%")
print(f"  rho=fixed : measure ratio over N-n=0..6 varies by {rel_fx:.2e}")
chk.greater("naive endpoint matching (rho=I) is truncation-DEPENDENT", rel_id, 0.05)
chk.zero("fixed-point kernel is truncation-INDEPENDENT", rel_fx, tol=1e-9)

# ============================ CHECK H ============================
print("\n=== H. CSG corner: rank-1 fixed point = h-transform normalization ===")
psi = L[:, 0]; mu0 = evL[0]
rho1 = np.outer(psi, psi.conj())
res1 = np.abs(TJc.conj().T @ rho1 @ TJc - abs(mu0)**2 * rho1).max() / np.abs(rho1).max()
chk.zero("left-eigenvector dyad is a rank-1 fixed point", res1, tol=1e-9)
# h-transform: normalized amplitudes a(s->s') = T[s',s] psi*(s') / (mu0* psi*(s))
# MSR: sum_{s'} a(s->s') = (T^dag psi)(s)* / (mu0* psi(s)*) = 1 exactly
msr_dev = np.abs((TJc.conj().T @ psi) / (mu0 * psi) - 1).max()
print(f"  h-transformed scalar MSR deviation = {msr_dev:.2e}")
chk.zero("h-transformed weights satisfy the scalar MSR exactly", msr_dev, tol=1e-9)

chk.finish()
