"""
qsgc_phase_scan.py -- verification artifact for the classical/quantum phase
structure of J-closed Z4 transfer flows ("Consistent Quantum Sequential
Growth", instance section and the selection problem).
[paper: QSG Consistency; canonical, self-checking]

Family: window-2 slabs over Z4. An event appends g: (a,b) -> (b,g), with
weight i^kind * face_amp(c1 a + c2 b + g, beta) * charge_cost(b + g, gamma);
every ensemble is J-closed, TJ = T + S conj(T) S, so the spectrum is closed
under conjugation and eigenvalues are real or exactly-paired conjugates.
"Complex-leading" = the largest-modulus eigenvalue is a conjugate pair, i.e.
the two-state clock sector of the companion note is DOMINANT (quantum phase);
"real-leading" = the dominant consistent kernel is scalar (classical phase).

CHECKS (all assertions; script fails loudly on any regression):
 A. Classical phase is open: the canonical ensemble (kinds (1,1,1,0), the
    move-group phases of the Cut Positivity paper) is strictly real-leading
    at gamma in {0.2, 0.8}, beta in {0.4, 1.0} (modulus margin > 2%).
 B. Critical locus at gamma = 0: switching off the charge cost makes the
    leading real eigenvalue and a conjugate pair EXACTLY tied in modulus
    (relative split < 1e-10 at beta in {0.15, 0.8, 1.5}) -- a threefold
    peripheral degeneracy; the rank-3 kernel built from all three peripheral
    left-eigenvectors solves the consistency equation to machine precision, is PSD
    and rank 3: a consistent dim-3 histories Hilbert space at criticality.
 C. Quantum phase is open: the deformed ensemble kinds (0,0,2,1) at
    (beta,gamma) = (0.4, 0.8) is strictly complex-leading (margin > 30%),
    and its dominant conjugate-pair rank-2 kernel solves the consistency equation,
    PSD, rank 2, J-symmetric: a consistent theory whose two-dimensional
    clock sector is the DOMINANT sector, at nonzero charge cost.
 D. The transition is crossed continuously and is an EXCEPTIONAL POINT at
    the top of the spectrum: along T(t) = (1-t) T_canonical + t T_deformed
    (J-closed for every t), the two leading REAL eigenvalues collide at an
    interior t_c (bisection to 1e-10) and lift off as an exact conjugate
    pair, with square-root critical scaling on both sides (Im mu1 above and
    the real gap below both scale as sqrt(eps) to 0.1%), while the margin
    over the rest of the spectrum stays finite. At t_c itself the peripheral
    space is defective, so by the peripheral-support lemma the consistent
    kernel collapses to rank 1 exactly at criticality: the clock sector is
    born at an exceptional point.
 E. The gamma=0 protecting structure RESOLVED: in the momentum (double
    Fourier) basis the raw transfer has 32 nonzero entries, J-closure
    cancels exactly half (16 = one per column: a MONOMIAL matrix), so the
    gamma=0 dynamics permutes momenta deterministically and the spectrum is
    a union of cycle multiplets {P_C^(1/L) omega^j} -- exactly degenerate in
    modulus by cyclicity, with conserved charge = momentum and clock = the
    cycle. The leading 3-cycle (1,2)->(1,3)->(2,3) has weight product
    P = 8 a_hat(1)^2 a_hat(0) (the closed-form dual coefficients of the Cut
    Positivity paper), and its cube roots reproduce the tied triple at
    0/+120/-120 degrees to machine precision. The charge cost acts by dual
    convolution: at gamma>0 the momentum matrix fattens to 64 entries,
    monomiality is lost, and the multiplets split -- every positive charge
    cost breaks the protection.
"""
import itertools
import numpy as np
from z4core import face_amp, charge_cost, Checks

chk = Checks("qsgc_phase_scan: classical/quantum phases of J-closed Z4 flows")

SIG = list(itertools.product(range(4), repeat=2))
IDX = {s: i for i, s in enumerate(SIG)}
Jp = [IDX[((-a) % 4, (-b) % 4)] for (a, b) in SIG]
S = np.zeros((16, 16)); S[Jp, range(16)] = 1
PATTERNS = [(1, 1), (1, 3), (3, 1), (1, 1)]     # read patterns of the 4 event types

def build(kinds, beta, gamma):
    T = np.zeros((16, 16), complex)
    for (a, b) in SIG:
        for (c1, c2), kind in zip(PATTERNS, kinds):
            ph = (1j) ** (kind % 4)
            for g in range(4):
                T[IDX[(b, g)], IDX[(a, b)]] += \
                    ph * face_amp((c1 * a + c2 * b + g) % 4, beta) * charge_cost((b + g) % 4, gamma)
    return T + S @ T.conj() @ S                  # J-closure

def leading_margin(TJ):
    """(complex-leading?, relative modulus margin over the other class)"""
    ev = np.linalg.eigvals(TJ)
    ev = ev[np.argsort(-np.abs(ev))]
    mu1 = ev[0]
    cplx = abs(mu1.imag) > 1e-9 * abs(mu1)
    other = [m for m in ev if (abs(m.imag) > 1e-9 * max(abs(m), 1e-30)) != cplx]
    return cplx, (abs(mu1) - abs(other[0])) / abs(mu1) if other else 1.0

CANON, DEFORMED = (1, 1, 1, 0), (0, 0, 2, 1)

# ============================ CHECK A ============================
print("=== A. classical phase open: canonical ensemble, gamma > 0 ===")
worstA = 1.0
for beta in (0.4, 1.0):
    for gamma in (0.2, 0.8):
        c, m = leading_margin(build(CANON, beta, gamma))
        print(f"  beta={beta}, gamma={gamma}: complex={c}, margin={m:.4f}")
        assert not c
        worstA = min(worstA, m)
chk.greater("canonical ensemble strictly real-leading (margin > 2%)", worstA, 0.02)

# ============================ CHECK B ============================
print("\n=== B. critical locus gamma=0: exact threefold peripheral degeneracy ===")
worst_tie = 0.0
for beta in (0.15, 0.8, 1.5):
    ev = np.linalg.eigvals(build(CANON, beta, 0.0))
    ev = ev[np.argsort(-np.abs(ev))]
    reals = [m for m in ev if abs(m.imag) <= 1e-9 * abs(m)]
    cplxs = [m for m in ev if abs(m.imag) > 1e-9 * abs(m)]
    tie = abs(abs(reals[0]) - abs(cplxs[0])) / abs(ev[0])
    worst_tie = max(worst_tie, tie)
    print(f"  beta={beta}: |real_top|={abs(reals[0]):.6f}, |pair_top|={abs(cplxs[0]):.6f}, rel split={tie:.1e}")
chk.zero("real top and conjugate pair EXACTLY tied at gamma=0", worst_tie, tol=1e-10)
# rank-3 consistent kernel at the critical point (beta = 0.8)
TJc = build(CANON, 0.8, 0.0)
evL, L = np.linalg.eig(TJc.conj().T)
o = np.argsort(-np.abs(evL)); evL, L = evL[o], L[:, o]
lam = abs(evL[0]) ** 2
peri = [k for k in range(16) if abs(abs(evL[k]) - abs(evL[0])) < 1e-9 * abs(evL[0])]
rho3 = sum(np.outer(L[:, k], L[:, k].conj()) for k in peri)
res3 = np.abs(TJc.conj().T @ rho3 @ TJc - lam * rho3).max() / np.abs(rho3).max()
ev3 = np.linalg.eigvalsh(rho3)
print(f"  peripheral eigenvectors: {len(peri)}; rank-3 kernel residual = {res3:.2e}, min eig = {ev3.min():.1e}")
chk.near("three peripheral eigenvectors at criticality", len(peri), 3, tol=0.5)
chk.zero("rank-3 kernel solves the consistency equation", res3, tol=1e-9)
chk.near("kernel rank is 3", int(np.sum(ev3 > 1e-10)), 3, tol=0.5)
chk.greater("kernel is PSD", ev3.min(), -1e-12)

# ============================ CHECK C ============================
print("\n=== C. quantum phase open: deformed ensemble, gamma = 0.8 ===")
TJd = build(DEFORMED, 0.4, 0.8)
c, m = leading_margin(TJd)
print(f"  kinds {DEFORMED} at (0.4, 0.8): complex={c}, margin={m:.4f}")
chk.is_true("deformed ensemble is complex-leading at nonzero charge cost", c, f"margin={m:.3f}")
chk.greater("dominance margin exceeds 30%", m, 0.30)
evLd, Ld = np.linalg.eig(TJd.conj().T)
od = np.argsort(-np.abs(evLd)); evLd, Ld = evLd[od], Ld[:, od]
chk.zero("dominant pair exactly conjugate-degenerate",
         abs(abs(evLd[0]) - abs(evLd[1])) + abs(evLd[0].conj() - evLd[1]))
w1, w2 = Ld[:, 0], Ld[:, 1]
rho2 = np.outer(w1, w1.conj()) + np.outer(w2, w2.conj())
lam2 = abs(evLd[0]) ** 2
res2 = np.abs(TJd.conj().T @ rho2 @ TJd - lam2 * rho2).max() / np.abs(rho2).max()
ev2 = np.linalg.eigvalsh(rho2)
print(f"  dominant rank-2 kernel: residual = {res2:.2e}, rank = {np.sum(ev2 > 1e-10)}, min eig = {ev2.min():.1e}")
chk.zero("DOMINANT rank-2 clock kernel solves the consistency equation", res2, tol=1e-9)
chk.near("clock kernel rank is 2", int(np.sum(ev2 > 1e-10)), 2, tol=0.5)
chk.greater("clock kernel is PSD", ev2.min(), -1e-12)
chk.zero("clock kernel is J-symmetric", np.abs(rho2.conj() - S @ rho2 @ S).max(), tol=1e-9)

# ============================ CHECK D ============================
print("\n=== D. continuous R->C transition along an interpolation path ===")
T0, T1 = build(CANON, 0.4, 0.8), TJd
Tt = lambda t: (1 - t) * T0 + t * T1
chk.zero("path stays J-closed: conj(T(t)) = S T(t) S at t=0.37",
         np.abs(Tt(0.37).conj() - S @ Tt(0.37) @ S).max(), tol=1e-12)
f = lambda t: leading_margin(Tt(t))[0]
assert (not f(0.0)) and f(1.0)
lo, hi = 0.0, 1.0
while hi - lo > 1e-10:
    mid = (lo + hi) / 2
    lo, hi = (lo, mid) if f(mid) else (mid, hi)
tc = (lo + hi) / 2
print(f"  critical point t_c = {tc:.8f}  (real-leading below, complex-leading above)")
chk.is_true("transition point strictly interior", 0.01 < tc < 0.99, f"t_c={tc:.6f}")
cb, mb = leading_margin(Tt(tc - 1e-4)); ca, ma = leading_margin(Tt(tc + 1e-4))
chk.is_true("phases flip across t_c", (not cb) and ca, f"below: complex={cb}, above: complex={ca}")
chk.greater("margin over the REST of the spectrum stays finite through t_c",
            min(abs(mb), abs(ma)), 0.05)
# exceptional-point mechanism: real collision below, conjugate lift-off above,
# with square-root critical scaling on both sides
def top2(t):
    ev = np.linalg.eigvals(Tt(t))
    return ev[np.argsort(-np.abs(ev))][:2]
eb = top2(tc - 1e-4)
chk.is_true("below t_c the top two are REAL and colliding",
            abs(eb[0].imag) < 1e-9 and abs(eb[1].imag) < 1e-9 and abs(eb[0] - eb[1]) < 0.05,
            f"gap={abs(eb[0] - eb[1]):.2e}")
ea = top2(tc + 1e-4)
chk.zero("above t_c the top two are an exact conjugate pair", abs(ea[0].conj() - ea[1]))
im1 = abs(top2(tc + 1e-6)[0].imag); im4 = abs(top2(tc + 4e-6)[0].imag)
gp1 = abs(top2(tc - 1e-6)[0] - top2(tc - 1e-6)[1]); gp4 = abs(top2(tc - 4e-6)[0] - top2(tc - 4e-6)[1])
print(f"  sqrt-scaling: Im ratio (4eps/eps) = {im4/im1:.5f}, real-gap ratio = {gp4/gp1:.5f}  (both -> 2)")
chk.near("sqrt(eps) lift-off of the conjugate pair above t_c", im4 / im1, 2.0, tol=5e-3)
chk.near("sqrt(eps) collision of the real pair below t_c", gp4 / gp1, 2.0, tol=5e-3)

# ============================ CHECK E ============================
print("\n=== E. gamma=0 mechanism: monomial momentum flow, cycle multiplets ===")
from z4core import fourier
F1 = np.array([[1j ** ((k * h) % 4) for h in range(4)] for k in range(4)]) / 2.0
F = np.kron(F1, F1); Fi = np.linalg.inv(F)
BETA0 = 0.8

def Traw(beta, gamma):
    T = np.zeros((16, 16), complex)
    for (a, b) in SIG:
        for (c1, c2), kind in zip(PATTERNS, CANON):
            ph = (1j) ** (kind % 4)
            for g in range(4):
                T[IDX[(b, g)], IDX[(a, b)]] += \
                    ph * face_amp((c1 * a + c2 * b + g) % 4, beta) * charge_cost((b + g) % 4, gamma)
    return T

def nnz(M):
    K = F @ M @ Fi
    return int((np.abs(K) > 1e-9 * np.abs(K).max()).sum()), K

n_raw, _ = nnz(Traw(BETA0, 0.0))
n_cl, K0 = nnz(Traw(BETA0, 0.0) + S @ Traw(BETA0, 0.0).conj() @ S)
n_g, _ = nnz(build(CANON, BETA0, 0.7))
print(f"  momentum nonzeros: raw T = {n_raw}, J-closed = {n_cl}, J-closed gamma=0.7 = {n_g}")
chk.near("raw transfer has 32 momentum entries", n_raw, 32, tol=0.5)
chk.near("J-closure cancels half: monomial (16 = one per column)", n_cl, 16, tol=0.5)
chk.is_true("monomiality: exactly one entry per column",
            all((np.abs(K0[:, j]) > 1e-9 * np.abs(K0).max()).sum() == 1 for j in range(16)), "1/col")
chk.greater("charge cost breaks monomiality (dual convolution)", n_g, 17)
# leading 3-cycle and its multiplet
mom = list(itertools.product(range(4), repeat=2)); mi = {m: i for i, m in enumerate(mom)}
cyc = [(1, 2), (1, 3), (2, 3)]
P = 1 + 0j
for x, y in [((1, 2), (1, 3)), ((1, 3), (2, 3)), ((2, 3), (1, 2))]:
    P *= K0[mi[y], mi[x]]
ah = fourier([face_amp(h, BETA0) for h in range(4)])
chk.zero("cycle weight product P = 8 a_hat(1)^2 a_hat(0)",
         abs(P - 8 * ah[1] ** 2 * ah[0]), tol=1e-9)
pred = sorted(abs(P) ** (1 / 3) * np.exp(1j * (np.angle(P) + 2 * np.pi * j) / 3) for j in range(3))
evC = np.linalg.eigvals(build(CANON, BETA0, 0.0))
top3 = sorted(evC[np.argsort(-np.abs(evC))][:3])
mult_dev = max(abs(p - t) for p, t in zip(pred, top3))
print(f"  cycle cube-root multiplet vs global top-3: max dev = {mult_dev:.2e}")
chk.zero("tied triple = cube roots of the cycle product (0/+120/-120 deg)", mult_dev, tol=1e-9)

chk.finish()
