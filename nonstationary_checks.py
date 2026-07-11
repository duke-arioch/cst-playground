"""
Numerical verification of the non-stationary consistency-equation theorem package
(Open Problem prob:non-stationary of qsg_consistency.tex).

Coherent family: {rho_n PSD on l^2(Sigma_n), lambda_n > 0} with
    T_n^dag rho_{n+1} T_n = lambda_n rho_n,   T_n : l^2(Sigma_n) -> l^2(Sigma_{n+1}) tall, injective.

Checks (all numpy-only, seeded, tolerances ~1e-10 where exactness is expected):
 1. LIFTING/EXISTENCE      right-inverse construction rho_{n+1} = lambda_n R_n rho_n R_n^dag,
                           R_n = T_n (T_n^dag T_n)^{-1};  PSD, exact recursion, rank preservation;
                           kernel-junk variant with strictly growing rank.
 2. NON-UNIQUENESS         two right inverses differing by ker(T_n^dag) give distinct families
                           from identical rho_0.
 3. NAIVE FAILURE          rho_n = Identity fails the recursion at O(1) relative error.
 4. POLAR FORM (Douglas)   V_n = rho_{n+1}^{1/2} T_n (rho_n^{1/2})^+ / sqrt(lambda_n) is an
                           isometry ran(rho_n) -> ran(rho_{n+1}):  V^dag V = P_{ran rho_n},
                           ran V_n inside ran rho_{n+1}.  (Non-stationary polar lemma.)
 5. FORWARD-DECAY EXCLUSION structured cocycle (balanced |mu|=1 pair + slow 0.3 line + junk<=0.6):
                           pullback family annihilates the slow line at rate 0.09^m.
 6. DOMINATED SPLITTING +  top-2 mass -> 1 geometrically; top-2 right-singular subspace of
    CLOCK OSCILLATION      A_{N,n} Cauchy in N (genuinely convergent under coupling);
                           within-block eigenvalue ratio oscillates boundedly with the
                           (mu/conj(mu))^m cross-phase (frequency 2*theta per step);
                           unbalanced pair (r1>r2) collapses to rank 1.
 7. FAST-DIRECTION         finite chain 2->2->2, T = diag(2,1), lambda_n = 1: explicit rank-1
    COUNTEREXAMPLE         coherent family charging the fast direction -> pointwise above-rate
                           exclusion FAILS non-stationarily; asymptotic form survives.
 8. STATIONARY REDUCTION   T_n = T invertible 5x5 with known peripheral pair |mu|=1.3:
                           right inverse -> T^{-dag}; kernel freedom collapses (uniqueness);
                           pullback support -> peripheral eigenspace of T^dag, rate -> |mu|^2;
                           exact rank-2 peripheral kernel with unitary polar V, eigenphases
                           +-theta; non-peripheral lifts consistent but below top rate.
"""
import sys
import time

import numpy as np

t_start = time.time()
rng = np.random.default_rng(20260709)
results = []


def report(name, ok, detail):
    results.append((name, bool(ok), detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}\n       {detail}\n")


# ----------------------------------------------------------------------------- helpers
def crand(m, n):
    return (rng.standard_normal((m, n)) + 1j * rng.standard_normal((m, n))) / np.sqrt(2)


def haar(n):
    q, r = np.linalg.qr(crand(n, n))
    d = np.diag(r)
    return q * (d / np.abs(d))


def herm(x):
    return 0.5 * (x + x.conj().T)


def rel(a, b):
    """relative Frobenius deviation of a from b"""
    return np.linalg.norm(a - b) / max(np.linalg.norm(b), 1e-300)


def rank_psd(rho, tolrel=1e-9):
    ev = np.linalg.eigvalsh(herm(rho))
    return int(np.sum(ev > tolrel * ev.max()))


def psd_min_rel(rho):
    ev = np.linalg.eigvalsh(herm(rho))
    return ev.min() / ev.max()


def sqrt_psd(rho, tolrel=1e-12):
    """rank-aware PSD square root: eigenvalues below tolrel*max are numerical noise of
    exact zeros and are set to 0 (sqrt of +1e-16 noise would inject 1e-8 spurious range)"""
    ev, U = np.linalg.eigh(herm(rho))
    ev = np.where(ev > tolrel * ev.max(), ev, 0.0)
    return (U * np.sqrt(ev)) @ U.conj().T


def pinv_sqrt_psd(rho, tolrel=1e-11):
    """pseudo-inverse of rho^{1/2} on the support of rho"""
    ev, U = np.linalg.eigh(herm(rho))
    keep = ev > tolrel * ev.max()
    Uk = U[:, keep]
    return (Uk / np.sqrt(ev[keep])) @ Uk.conj().T


def range_basis(rho, tolrel=1e-9):
    ev, U = np.linalg.eigh(herm(rho))
    keep = ev > tolrel * ev.max()
    return U[:, keep]


def subdist(U, W):
    """2-norm distance between the orthoprojectors onto col spans (sin of max principal
    angle for equidimensional subspaces); computed via the projector difference to stay
    accurate at small angles."""
    PU = U @ U.conj().T
    PW = W @ W.conj().T
    return float(np.linalg.norm(PU - PW, 2))


def rand_tall(m, n, smin=0.7, smax=1.4):
    """random injective tall matrix with controlled singular spectrum (Haar factors);
    keeps the lifted family well-conditioned so 1e-10 checks measure algebra, not fp."""
    W = haar(m)[:, :n]
    V = haar(n)
    s = rng.uniform(smin, smax, size=n)
    return (W * s) @ V.conj().T


def right_inv(T):
    """Moore-Penrose left-annihilator-free right inverse of T^dag:  T^dag R = I"""
    return T @ np.linalg.inv(T.conj().T @ T)


def wrap_angle(a):
    return (a + np.pi) % (2 * np.pi) - np.pi


# =============================================================================
# CHECK 1: LIFTING / EXISTENCE  (dims 3->5->8->12->17)
# =============================================================================
dims1 = [3, 5, 8, 12, 17]
Ts1 = [rand_tall(dims1[k + 1], dims1[k]) for k in range(4)]
sigmin1 = min(np.linalg.svd(T, compute_uv=False)[-1] for T in Ts1)
lams1 = rng.uniform(0.5, 2.0, size=4)
B0 = haar(3)[:, :2] * rng.uniform(0.8, 1.2, size=2)  # random rank-2 factor, mild condition
rho0 = B0 @ B0.conj().T  # PSD, rank 2

# right-inverse identity: T^dag R = I
ri_err = max(
    rel(Ts1[k].conj().T @ right_inv(Ts1[k]), np.eye(dims1[k])) for k in range(4)
)

# plain family: rank exactly preserved
plain = [rho0]
for k in range(4):
    R = right_inv(Ts1[k])
    plain.append(lams1[k] * R @ plain[k] @ R.conj().T)
rec_res_plain = max(
    rel(Ts1[k].conj().T @ plain[k + 1] @ Ts1[k], lams1[k] * plain[k]) for k in range(4)
)
psd_plain = min(psd_min_rel(p) for p in plain)
ranks_plain = [rank_psd(p) for p in plain]

# junk variant: add PSD junk on (ran T_n)^perp = ker(T_n^dag) -> rank strictly grows
junkfam = [rho0]
for k in range(4):
    R = right_inv(Ts1[k])
    Pperp = np.eye(dims1[k + 1]) - Ts1[k] @ np.linalg.inv(
        Ts1[k].conj().T @ Ts1[k]
    ) @ Ts1[k].conj().T
    g = Pperp @ crand(dims1[k + 1], 1)
    K = g @ g.conj().T
    core = lams1[k] * R @ junkfam[k] @ R.conj().T
    K *= 0.5 * np.trace(core).real / np.trace(K).real
    junkfam.append(core + K)
rec_res_junk = max(
    rel(Ts1[k].conj().T @ junkfam[k + 1] @ Ts1[k], lams1[k] * junkfam[k])
    for k in range(4)
)
psd_junk = min(psd_min_rel(p) for p in junkfam)
ranks_junk = [rank_psd(p) for p in junkfam]

ok1 = (
    sigmin1 > 1e-3
    and ri_err < 1e-10
    and rec_res_plain < 1e-10
    and psd_plain > -1e-12
    and ranks_plain == [2, 2, 2, 2, 2]
    and rec_res_junk < 1e-10
    and psd_junk > -1e-12
    and ranks_junk == [2, 3, 4, 5, 6]
)
report(
    "1 LIFTING/EXISTENCE (right-inverse construction, dims 3->5->8->12->17)",
    ok1,
    f"T_n^dag R_n = I to {ri_err:.2e}; recursion residual plain {rec_res_plain:.2e}, "
    f"junk-variant {rec_res_junk:.2e}; min rel eigenvalue plain {psd_plain:.2e}, junk {psd_junk:.2e}; "
    f"ranks plain {ranks_plain} (exactly preserved), junk-variant {ranks_junk} (strictly growing, "
    f"coherence intact since junk lives in ker T_n^dag); min sigma_min(T_n) = {sigmin1:.3f} (injective).",
)

# =============================================================================
# CHECK 2: NON-UNIQUENESS  (same rho_0, different right inverses / kernel junk)
# =============================================================================
famA = [rho0]
famB = [rho0]
riB_err = 0.0
for k in range(4):
    RA = right_inv(Ts1[k])
    Pperp = np.eye(dims1[k + 1]) - Ts1[k] @ np.linalg.inv(
        Ts1[k].conj().T @ Ts1[k]
    ) @ Ts1[k].conj().T
    RB = RA + 0.5 * Pperp @ crand(dims1[k + 1], dims1[k])  # still T^dag RB = I
    riB_err = max(riB_err, rel(Ts1[k].conj().T @ RB, np.eye(dims1[k])))
    famA.append(lams1[k] * RA @ famA[k] @ RA.conj().T)
    famB.append(lams1[k] * RB @ famB[k] @ RB.conj().T)
recA = max(rel(Ts1[k].conj().T @ famA[k + 1] @ Ts1[k], lams1[k] * famA[k]) for k in range(4))
recB = max(rel(Ts1[k].conj().T @ famB[k + 1] @ Ts1[k], lams1[k] * famB[k]) for k in range(4))
diff1 = rel(famB[1], famA[1])
diffJ = rel(junkfam[1], famA[1])
ok2 = recA < 1e-10 and recB < 1e-10 and riB_err < 1e-10 and diff1 > 0.05 and diffJ > 0.05
report(
    "2 NON-UNIQUENESS (kernel freedom of the lift)",
    ok2,
    f"both families coherent (residuals {recA:.2e}, {recB:.2e}); alternative right inverse exact to "
    f"{riB_err:.2e}; identical rho_0 but rel difference at stage 1: skewed right-inverse {diff1:.3f}, "
    f"kernel-junk variant {diffJ:.3f} (O(1), genuinely different families). Freedom = ker(T_n^dag), "
    f"dim = |Sigma_(n+1)|-|Sigma_n| > 0; vanishes iff dims stop growing.",
)

# =============================================================================
# CHECK 3: NAIVE FAILURE  (rho_n = Identity)
# =============================================================================
def naive_err(T, d):
    M = T.conj().T @ T  # = T^dag . I . T
    lam_best = (np.trace(M) / d).real  # Frobenius-optimal lambda
    return np.linalg.norm(M - lam_best * np.eye(d)) / np.linalg.norm(M)


naive_errs = [naive_err(Ts1[k], dims1[k]) for k in range(4)]
Ts_gauss = [crand(dims1[k + 1], dims1[k]) for k in range(4)]  # fully generic Gaussian chain
naive_errs_g = [naive_err(Ts_gauss[k], dims1[k]) for k in range(4)]
ok3 = min(naive_errs) > 0.1 and min(naive_errs_g) > 0.1
report(
    "3 NAIVE FAILURE (rho_n = Identity violates the recursion)",
    ok3,
    f"relative residual ||T_n^dag T_n - lambda I||/||T_n^dag T_n|| at the optimal lambda, per stage: "
    f"{[f'{e:.3f}' for e in naive_errs]} (controlled-spectrum chain), "
    f"{[f'{e:.3f}' for e in naive_errs_g]} (Gaussian chain) -- O(1) failure at every stage "
    f"(record-matching identity is not coherent; this is the truncation-drift discovery).",
)

# =============================================================================
# CHECK 4: POLAR FORM (Douglas factorization, non-stationary)
# =============================================================================
def polar_stats(fam, lams, Ts, dims):
    w_iso = w_rng = w_rec = 0.0
    coiso = []
    for k in range(len(Ts)):
        rn, rn1 = fam[k], fam[k + 1]
        A = sqrt_psd(rn1) @ Ts[k] / np.sqrt(lams[k])
        V = A @ pinv_sqrt_psd(rn)
        Un = range_basis(rn)
        Un1 = range_basis(rn1)
        Pn = Un @ Un.conj().T
        Qn1 = Un1 @ Un1.conj().T
        w_iso = max(w_iso, np.linalg.norm(V.conj().T @ V - Pn, 2))
        w_rng = max(w_rng, np.linalg.norm((np.eye(dims[k + 1]) - Qn1) @ V, 2))
        w_rec = max(w_rec, rel(A, V @ sqrt_psd(rn)))
        coiso.append(np.linalg.norm(V @ V.conj().T - Qn1, 2))
    return w_iso, w_rng, w_rec, coiso


iso_p, rng_p, rec_p, _ = polar_stats(plain, lams1, Ts1, dims1)
iso_j, rng_j, rec_j, coiso_j = polar_stats(junkfam, lams1, Ts1, dims1)
ok4 = max(iso_p, iso_j) < 1e-10 and max(rng_p, rng_j) < 1e-10 and max(rec_p, rec_j) < 1e-10
report(
    "4 POLAR FORM (V_n isometry ran rho_n -> ran rho_(n+1))",
    ok4,
    f"V_n^dag V_n = P_(ran rho_n) to {max(iso_p, iso_j):.2e}; ran V_n inside ran rho_(n+1) to "
    f"{max(rng_p, rng_j):.2e}; polar identity rho_(n+1)^(1/2) T_n = sqrt(lambda_n) V_n rho_n^(1/2) to "
    f"{max(rec_p, rec_j):.2e} (plain and rank-growing families). NOTE: V_n V_n^dag - P_(ran rho_(n+1)) "
    f"norms on rank-growing family: {[f'{c:.2f}' for c in coiso_j]} -- V_n is an isometry, NOT unitary, "
    f"when rank grows; stationary unitarity is recovered in check 8.",
)

# =============================================================================
# structured cocycle builder for checks 5-6
# =============================================================================
THETA = 0.7
P2 = np.array([[1.0 + 0.0j, 0.55 + 0.25j], [-0.35 + 0.15j, 1.05 - 0.20j]])
P2i = np.linalg.inv(P2)
G2 = P2.conj().T @ P2


def build_chain(theta, r2, couple, n_maps, d0):
    """canonical blocks per stage: coords {0,1}=pair block C2 = P2 diag(mu1,mu2) P2^{-1},
    coord {2}=slow 0.3 line (exactly uncoupled), coords {3+}=junk, sigma_max = 0.6;
    optional lower-triangular coupling X (pair leaks into junk; junk never feeds the pair);
    ambient mixing T_n = O_(n+1) B_n O_n^dag with Haar unitaries O_n."""
    mu1 = np.exp(1j * theta)
    mu2 = r2 * np.exp(-1j * theta)
    D2 = np.diag([mu1, mu2])
    C2 = P2 @ D2 @ P2i
    dims = [d0 + k for k in range(n_maps + 1)]
    Os = [haar(dims[0])]
    Bs, Ts = [], []
    for k in range(n_maps):
        dn, dm = dims[k], dims[k + 1]
        B = np.zeros((dm, dn), complex)
        B[0:2, 0:2] = C2
        B[2, 2] = 0.3
        J = crand(dm - 3, dn - 3)
        J *= 0.6 / np.linalg.svd(J, compute_uv=False)[0]
        B[3:, 3:] = J
        if couple > 0:
            B[3:, 0:2] = couple * crand(dm - 3, 2)
        O = haar(dm)
        Ts.append(O @ B @ Os[k].conj().T)
        Bs.append(B)
        Os.append(O)
    return dims, Bs, Os, Ts, mu1, mu2, D2


N_MAPS, D0, N0 = 26, 4, 4  # margins m = N - N0 up to 22
dimsS, BsS, OsS, TsS, mu1, mu2, D2 = build_chain(THETA, 1.0, 0.0, N_MAPS, D0)

# pullbacks of the identity seed from stage N to stage N0 (ambient and canonical)
A_amb = np.eye(dimsS[N0], dtype=complex)
B_can = np.eye(dimsS[N0], dtype=complex)
pull = {}  # m -> dict of measured quantities
v_slow = OsS[N0][:, 2]
can_top = OsS[N0][:, 0:2]
for N in range(N0 + 1, N_MAPS + 1):
    A_amb = TsS[N - 1] @ A_amb
    B_can = BsS[N - 1] @ B_can
    m = N - N0
    rho = herm(A_amb.conj().T @ A_amb)
    tr = np.trace(rho).real
    ev, U = np.linalg.eigh(rho)
    rho_can = herm(B_can.conj().T @ B_can)
    M2 = rho_can[0:2, 0:2]
    pull[m] = dict(
        tr=tr,
        ev=ev[::-1],
        top2=U[:, [-1, -2]],
        mass2=(ev[-1] + ev[-2]) / tr,
        ratio=ev[-1] / ev[-2],
        slow_comp=abs(v_slow.conj() @ rho @ v_slow) / tr,
        slow_col=np.linalg.norm(rho @ v_slow) / tr,
        F=P2.conj().T @ M2 @ P2,
    )
ms = sorted(pull)

# coherence sanity of the pullback family (recursion with lambda_n = 1, unnormalized)
Asuf = [None] * (N_MAPS + 1)
Asuf[N_MAPS] = np.eye(dimsS[N_MAPS], dtype=complex)
for n in range(N_MAPS - 1, N0 - 1, -1):
    Asuf[n] = Asuf[n + 1] @ TsS[n]
coh_res = max(
    rel(
        TsS[n].conj().T @ (Asuf[n + 1].conj().T @ Asuf[n + 1]) @ TsS[n],
        Asuf[n].conj().T @ Asuf[n],
    )
    for n in [N0, N0 + 3, N0 + 7]
)

# =============================================================================
# CHECK 5: FORWARD-DECAY EXCLUSION (pullback family annihilates the slow line)
# =============================================================================
slow_pred_err = max(
    abs(pull[m]["slow_comp"] - 0.09 ** m / pull[m]["tr"]) / (0.09 ** m / pull[m]["tr"])
    for m in range(6, 11)
)
slow_small = max(pull[m]["slow_col"] for m in range(8, 15))
slow_rates = [
    pull[m + 1]["slow_comp"] * pull[m + 1]["tr"] / (pull[m]["slow_comp"] * pull[m]["tr"])
    for m in range(4, 10)
]
ok5 = (
    coh_res < 1e-10
    and slow_small < 1e-6
    and slow_pred_err < 1e-3
    and max(abs(r - 0.09) for r in slow_rates) < 1e-3
)
report(
    "5 FORWARD-DECAY EXCLUSION (pullback-limit family kills the slow bundle)",
    ok5,
    f"pullback family coherent (residual {coh_res:.2e}); normalized slow-direction column norm "
    f"||rho_hat v_slow|| < {slow_small:.2e} for margins m in [8,14] (< 1e-6 as required); measured "
    f"slow mass matches the predicted rate s^2m = 0.09^m / tr to rel {slow_pred_err:.2e}; per-step decay "
    f"factors {[f'{r:.6f}' for r in slow_rates]} vs 0.09 exactly. Slow directions are excluded by the "
    f"INVERSE-LIMIT family at rate (s/r_top)^2m; arbitrary coherent families can still charge them "
    f"(check 1), so exclusion is a property of pullback limits, not of coherence alone.",
)

# =============================================================================
# CHECK 6: DOMINATED SPLITTING + CLOCK OSCILLATION
# =============================================================================
# (a) top-2 mass -> 1 geometrically
tails = {m: 1.0 - pull[m]["mass2"] for m in ms}
tail_ratios = [tails[m + 1] / tails[m] for m in range(4, 19)]
ok6a = tails[22] < 1e-6 and max(tail_ratios) < 0.8

# (b) top-2 right-singular subspace of A_{N,n} converges
dist_can = {m: subdist(pull[m]["top2"], can_top) for m in ms}
ok6b_exact = max(dist_can[m] for m in range(6, 23)) < 1e-7
cauchy = [subdist(pull[m]["top2"], pull[m + 1]["top2"]) for m in range(6, 22)]
ok6b_cauchy = max(cauchy) < 1e-7

# coupled chain: genuine (non-trivial) convergence of the singular subspace
dimsC, BsC, OsC, TsC, _, _, _ = build_chain(THETA, 1.0, 0.1, N_MAPS, D0)
A_c = np.eye(dimsC[N0], dtype=complex)
can_top_c = OsC[N0][:, 0:2]
dc, tailc = {}, {}
for N in range(N0 + 1, N_MAPS + 1):
    A_c = TsC[N - 1] @ A_c
    m = N - N0
    rho = herm(A_c.conj().T @ A_c)
    ev, U = np.linalg.eigh(rho)
    dc[m] = subdist(U[:, [-1, -2]], can_top_c)
    tailc[m] = 1.0 - (ev[-1] + ev[-2]) / np.trace(rho).real
# contraction ratios measured only where dc is far above the fp noise floor (~1e-13)
dc_ratios = [dc[m + 1] / dc[m] for m in range(4, 13)]
gm_ratio = float(np.exp(np.mean(np.log(dc_ratios))))
ok6b_coupled = (
    dc[22] < 1e-6
    and tailc[22] < 1e-6
    and 0.2 < gm_ratio < 0.85
    and max(dc[m] for m in range(18, 23)) < 1e-4
)

# (c) within-block ratio: oscillation, boundedness, cross-phase frequency 2*theta
xs = {m: pull[m]["ratio"] for m in ms}
pred_err = 0.0
for m in range(5, 23):
    F_pred = np.diag([mu1 ** m, mu2 ** m]).conj() @ G2 @ np.diag([mu1 ** m, mu2 ** m])
    evp = np.linalg.eigvalsh(herm(P2i.conj().T @ F_pred @ P2i))
    pred_err = max(pred_err, abs(xs[m] - evp[-1] / evp[-2]) / (evp[-1] / evp[-2]))
xs_win = [xs[m] for m in range(4, 23)]
x_lo, x_hi = min(xs_win), max(xs_win)
amp_last8 = max(xs[m] for m in range(15, 23)) - min(xs[m] for m in range(15, 23))
# cross term F[0,1]: constant modulus |G12|, phase step exactly -2*theta
modulus_err = max(abs(abs(pull[m]["F"][0, 1]) - abs(G2[0, 1])) for m in range(1, 23))
phase_err = max(
    abs(wrap_angle(np.angle(pull[m + 1]["F"][0, 1]) - np.angle(pull[m]["F"][0, 1]) + 2 * THETA))
    for m in range(1, 22)
)
# empirical periodogram of the observed ratio sequence
mm = np.arange(4, 23)
xd = np.array([xs[m] for m in mm]) - np.mean([xs[m] for m in mm])
omegas = np.arange(0.02, np.pi, 0.001)
power = np.abs(xd @ np.exp(-1j * np.outer(mm, omegas)))
om_star = float(omegas[np.argmax(power)])
ok6c = (
    pred_err < 1e-9
    and x_hi < 1e3
    and amp_last8 > 0.02
    and modulus_err < 1e-10
    and phase_err < 1e-9
    and abs(om_star - 2 * THETA) < 0.15
)

# unbalanced variant: r1=1 > r2=0.8 -> rank-1 collapse
dimsU, BsU, OsU, TsU, mu1u, mu2u, _ = build_chain(THETA, 0.8, 0.0, N_MAPS, D0)
A_u = np.eye(dimsU[N0], dtype=complex)
xu, mass1u = {}, {}
for N in range(N0 + 1, N_MAPS + 1):
    A_u = TsU[N - 1] @ A_u
    m = N - N0
    rho = herm(A_u.conj().T @ A_u)
    ev = np.linalg.eigvalsh(rho)
    xu[m] = ev[-1] / ev[-2]
    mass1u[m] = ev[-1] / np.trace(rho).real
slopes = [np.log(xu[m + 1]) - np.log(xu[m]) for m in range(14, 21)]
slope_mean = float(np.mean(slopes))
slope_pred = -2.0 * np.log(0.8)
ok6u = abs(slope_mean - slope_pred) < 0.02 and xu[22] > 1e3 and mass1u[22] > 0.995

ok6 = ok6a and ok6b_exact and ok6b_cauchy and ok6b_coupled and ok6c and ok6u
seq_str = ", ".join(f"{xs[m]:.3f}" for m in range(4, 15))
report(
    "6 DOMINATED SPLITTING + CLOCK OSCILLATION",
    ok6,
    f"(a) tail 1-mass2: {tails[5]:.2e} (m=5) -> {tails[22]:.2e} (m=22), per-step ratios all "
    f"< {max(tail_ratios):.3f} < 0.8: geometric. "
    f"(b) top-2 right-singular subspace: uncoupled dist-to-bundle < {max(dist_can[m] for m in range(6,23)):.1e}, "
    f"Cauchy increments < {max(cauchy):.1e}; coupled chain converges genuinely: dist {dc[6]:.2e} (m=6) -> "
    f"{dc[22]:.2e} (m=22), geometric-mean contraction {gm_ratio:.3f} per step (design rate 0.6). "
    f"(c) within-block ratio sequence m=4..14: [{seq_str}] -- bounded in [{x_lo:.3f},{x_hi:.3f}], "
    f"non-convergent (last-8 amplitude {amp_last8:.3f}), matches conjugate-pair prediction to rel "
    f"{pred_err:.2e}; cross term has CONSTANT modulus (err {modulus_err:.1e}) and phase step -2*theta "
    f"exactly (err {phase_err:.1e}): the (mu/conj mu)^m cross-phase; periodogram peak {om_star:.3f} vs "
    f"2*theta = {2*THETA:.3f}. UNBALANCED r2=0.8: log-ratio slope {slope_mean:.4f} vs predicted "
    f"2*ln(r1/r2) = {slope_pred:.4f}, ratio(m=22) = {xu[22]:.2e}, top-1 mass {mass1u[22]:.6f} -> rank-1 collapse.",
)

# =============================================================================
# CHECK 7: FAST-DIRECTION COUNTEREXAMPLE (above-rate exclusion, pointwise)
# =============================================================================
Tf = np.diag([2.0, 1.0]).astype(complex)  # T = T^dag, fast direction e_0 (rate 2 > sqrt(lambda)=1)
x2 = np.array([1.0, 1.0], complex) / np.sqrt(2)
x1 = Tf.conj().T @ x2  # backward construction: x_n = T^dag x_{n+1}
x0 = Tf.conj().T @ x1
fam7 = [np.outer(x, x.conj()) for x in (x0, x1, x2)]
res7 = max(rel(Tf.conj().T @ fam7[k + 1] @ Tf, fam7[k]) for k in range(2))
fast_overlap0 = abs(x0[0]) / np.linalg.norm(x0)
ranks7 = [rank_psd(r) for r in fam7]
mixed = all(min(abs(x[0]), abs(x[1])) > 1e-12 for x in (x0, x1, x2))
# semi-infinite forward extension: x_{n+1} = (T^dag)^{-1} x_n exists here; fast weight decays 2^{-n}
y = x0.copy()
fw_res = 0.0
overlaps = [abs(y[0]) / np.linalg.norm(y)]
for n in range(25):
    y_next = np.array([y[0] / 2.0, y[1]])
    fw_res = max(fw_res, rel(Tf.conj().T @ np.outer(y_next, y_next.conj()) @ Tf, np.outer(y, y.conj())))
    y = y_next
    overlaps.append(abs(y[0]) / np.linalg.norm(y))
decay_pred_err = abs(overlaps[25] / (overlaps[0] * 2.0 ** -25 * np.linalg.norm(x0) / abs(x0[1])) - 1.0)
# exact prediction: overlap_n = 4*2^{-n}/sqrt(16*4^{-n}+1)
ovl_pred = 4 * 2.0 ** -25 / np.sqrt(16 * 4.0 ** -25 + 1)
ovl_err = abs(overlaps[25] - ovl_pred) / ovl_pred
ok7 = res7 < 1e-12 and fast_overlap0 > 0.5 and mixed and ranks7 == [1, 1, 1] and fw_res < 1e-12 and ovl_err < 1e-10
report(
    "7 FAST-DIRECTION COUNTEREXAMPLE (pointwise above-rate exclusion FAILS)",
    ok7,
    f"chain 2->2->2, T_n = diag(2,1), lambda_n = 1: rank-1 coherent family rho_n = x_n x_n^dag with "
    f"x_n = T^dag x_(n+1) backward from mixed x_2 = (1,1)/sqrt2 EXISTS (recursion residual {res7:.2e}); "
    f"it charges the fast direction at every stage (overlap {fast_overlap0:.3f} at n=0). FINDING: the "
    f"stationary Lemma lem:support above-rate exclusion is FALSE pointwise in the non-stationary/finite-"
    f"chain setting -- its proof needed the backward iterate (T^dag)^(-1), which is unavailable. The "
    f"asymptotic form survives: on the semi-infinite forward extension the normalized fast component "
    f"decays as 2^(-n) (measured overlap at n=25 matches prediction to rel {ovl_err:.2e}, recursion "
    f"exact to {fw_res:.2e}); exclusion is an asymptotic statement about normalized families, not a "
    f"stage-wise support constraint.",
)

# =============================================================================
# CHECK 8: STATIONARY REDUCTION (T_n = T invertible 5x5, known peripheral pair)
# =============================================================================
while True:
    P5 = crand(5, 5)
    if np.linalg.cond(P5) < 20:
        break
mus5 = np.array([1.3 * np.exp(1j * 0.7), 1.3 * np.exp(-1j * 0.7), 0.9, 0.55 * np.exp(2.1j), 0.3])
S5 = P5 @ np.diag(mus5) @ np.linalg.inv(P5)  # S5 = T^dag with eigenvectors P5[:,j]
T5 = S5.conj().T
lam_top = 1.3 ** 2

# (8a) right inverse reduces to (T^dag)^{-1}: backward stationary iteration; kernel freedom collapses
ra_err = rel(right_inv(T5), np.linalg.inv(T5.conj().T))
Pperp5 = np.eye(5) - T5 @ np.linalg.inv(T5.conj().T @ T5) @ T5.conj().T
kernel_norm = np.linalg.norm(Pperp5, 2)

# (8b) exact rank-2 peripheral kernel; unitary polar V with eigenphases +-0.7
p1 = P5[:, 0] / np.linalg.norm(P5[:, 0])
p2 = P5[:, 1] / np.linalg.norm(P5[:, 1])
rho_st = np.outer(p1, p1.conj()) + np.outer(p2, p2.conj())
st_res = rel(T5.conj().T @ rho_st @ T5, lam_top * rho_st)
A5 = sqrt_psd(rho_st) @ T5 / np.sqrt(lam_top)
V5 = A5 @ pinv_sqrt_psd(rho_st)
U5 = range_basis(rho_st)
P5r = U5 @ U5.conj().T
iso5 = np.linalg.norm(V5.conj().T @ V5 - P5r, 2)
coiso5 = np.linalg.norm(V5 @ V5.conj().T - P5r, 2)  # unitary on ran rho: BOTH hold stationarily
W = U5.conj().T @ V5 @ U5
phases = np.sort(np.angle(np.linalg.eigvals(W)))
phase_err5 = max(abs(phases[0] + 0.7), abs(phases[1] - 0.7))

# (8c) pullback support -> peripheral eigenspace of T^dag; rate -> |mu|^2
Q_, _R = np.linalg.qr(np.column_stack([p1, p2]))
Pi = Q_[:, :2] @ Q_[:, :2].conj().T
rho_pb = np.eye(5, dtype=complex)
lam_seq, resid_seq, ratio_seq, p2prod = [], [], [], []
for m_ in range(80):
    new = herm(T5.conj().T @ rho_pb @ T5)
    lam_seq.append(np.trace(new).real / np.trace(rho_pb).real)
    rho_pb = new / np.trace(new).real
    resid_seq.append(np.linalg.norm(rho_pb - Pi @ rho_pb @ Pi) / np.linalg.norm(rho_pb))
    ev = np.linalg.eigvalsh(rho_pb)
    ratio_seq.append(ev[-1] / ev[-2])
    p2prod.append(ev[-1] * ev[-2])
support_final = resid_seq[-1]
# per-step lambda_m OSCILLATES around |mu|^2 forever (the rotating cross term mu1*conj(mu2)
# = |mu|^2 e^{2i theta} enters the trace): that is the clock, not an error.  The
# oscillation-free invariant is the DETERMINANT of the peripheral 2x2 block:
# det(D^{*m} G D^m) = |mu|^{4m} det G, so lambda_{m+1} * sqrt(p_{m+1}/p_m) -> |mu|^2, with a
# first-order geometric correction (|mu_3|/|mu_1|)^m = 0.6923^m from the non-orthogonal third
# eigendirection contaminating the peripheral block.
det_dev = [
    abs(lam_seq[m + 1] * np.sqrt(p2prod[m + 1] / p2prod[m]) - lam_top) / lam_top
    for m in range(len(lam_seq) - 1)
]
det_rate_dev = max(det_dev[70:78])
det_decay = float(np.exp(np.mean(np.log([det_dev[m + 1] / det_dev[m] for m in range(30, 50)]))))
lam_osc = (min(lam_seq[-15:]), max(lam_seq[-15:]))
lam_gm = float(np.exp(np.mean(np.log(lam_seq[10:]))))  # window geo-mean, O(1/m) biased
osc_amp = max(ratio_seq[-10:]) - min(ratio_seq[-10:])

# (8d) non-peripheral seeds: consistent, but Lambda-rate below the top
q3 = P5[:, 2] / np.linalg.norm(P5[:, 2])
np_res = rel(T5.conj().T @ np.outer(q3, q3.conj()) @ T5, 0.81 * np.outer(q3, q3.conj()))
Bg = crand(5, 2)
rho_g = Bg @ Bg.conj().T
R5 = right_inv(T5)
lam_eff = None
for n in range(40):
    new = R5 @ rho_g @ R5.conj().T
    lam_eff = np.trace(rho_g).real / np.trace(new).real
    rho_g = new / np.trace(new).real
lam_min = 0.3 ** 2

ok8 = (
    ra_err < 1e-10
    and kernel_norm < 1e-10
    and st_res < 1e-10
    and iso5 < 1e-10
    and coiso5 < 1e-10
    and phase_err5 < 1e-8
    and support_final < 1e-8
    and det_rate_dev < 1e-10
    and abs(det_decay - 0.9 * 1.3 / 1.69) < 0.02
    and abs(lam_gm - lam_top) / lam_top < 0.05
    and np_res < 1e-10
    and abs(lam_eff - lam_min) / lam_min < 1e-3
    and 0.81 < lam_top
    and lam_min < lam_top
)
report(
    "8 STATIONARY REDUCTION (T_n = T invertible, peripheral pair |mu| = 1.3)",
    ok8,
    f"(a) R = T (T^dag T)^(-1) = (T^dag)^(-1) to {ra_err:.2e}, and ker T^dag = 0 "
    f"(||P_perp|| = {kernel_norm:.1e}): the lift becomes the unique backward iteration, kernel freedom "
    f"(check 2) collapses -- non-uniqueness is genuinely non-stationary. "
    f"(b) rank-2 peripheral kernel solves T^dag rho T = 1.69 rho to {st_res:.2e}; polar V is UNITARY on "
    f"ran rho (V^dag V, V V^dag err {iso5:.1e}, {coiso5:.1e}) with eigenphases +-0.7 to {phase_err5:.2e} "
    f"= Lemma lem:polar + Theorem thm:charge(i). "
    f"(c) normalized pullbacks of I: support converges onto the peripheral eigenspace of T^dag "
    f"(residual {support_final:.2e} at m=80, Lemma lem:support recovered); per-step lambda_m "
    f"oscillates in [{lam_osc[0]:.3f},{lam_osc[1]:.3f}] around |mu|^2 = 1.69 forever (rotating "
    f"mu1 conj(mu2) cross term in the trace -- the clock, geo-mean {lam_gm:.4f}), while the "
    f"oscillation-free determinant rate lambda_(m+1) sqrt(p_(m+1)/p_m) -> 1.69 to "
    f"{det_rate_dev:.2e} at m in [70,78], converging geometrically at measured rate {det_decay:.4f} "
    f"vs predicted |mu_3||mu_1|/|mu_1|^2 = {0.9*1.3/1.69:.4f}; within-pair ratio oscillates "
    f"boundedly (last-10 amplitude {osc_amp:.3f}) "
    f"-- the stationary shadow of check 6: the inverse-limit family is coherent but NOT a fixed "
    f"point unless the cross term vanishes. "
    f"(d) non-peripheral eigenvector seed: exact coherent family at lambda = 0.81 < 1.69 (residual "
    f"{np_res:.2e}); generic-seed lift runs at measured rate {lam_eff:.6f} -> |mu_min|^2 = {lam_min} "
    f"(backward iteration selects the BOTTOM of the spectrum): lifting families are consistent but "
    f"below top rate; only pullback limits select the top.",
)

# ----------------------------------------------------------------------------- summary
n_pass = sum(1 for _, ok, _ in results if ok)
print("=" * 78)
print(f"{n_pass}/{len(results)} checks passed in {time.time() - t_start:.1f} s")
sys.exit(0 if n_pass == len(results) else 1)
