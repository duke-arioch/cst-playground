"""
dsg_qbc_nogo.py -- verification artifact for the QBC no-go extension of
"Consistent quantum sequential growth" (Paper III, Section 4). [paper:
Consistent QSG (Paper III), no-go section; canonical, self-checking]

CLAIMS PINNED (theorems proved in the paper; full campaign scripts in
working/tobc_*.py and working/cpobc_*.py):
 Normal form: scalar-plus-rank-<=1 transition operators with the state
   action A|parent> = |child> are exactly the completion operators
   A = |child><u| + alpha(I - |parent><u|), <u|parent> = 1; per-parent
   operator MSR forces a shared u where the children vectors are linearly
   independent, and pins the sum of functionals over repeated child classes.
 TOBC (their Eq. 49) fails for this class at the single related Bell pair
   {(2-chain; {min}, 0), (point; {pt}, 0)} -- the first diamond.
 CPOBC (their Eq. 103, their orientation) fails at the two constrained
   stage <= 2 pairs: the chain2 pair survives ONLY with phi(anti2) = 0,
   and the anti2 pair needs phi(anti2) != 0.  Both pairs have gregarious
   partner (P' = 0), so the verdict is independent of how "strictly larger
   precursor" is read.
 Hypothesis certified on the decorated instance: the five 3-element cylinder
   class vectors are linearly independent (integer multiplicity rank 5, and
   stage-5 sector norms all positive at the canonical couplings).
 Everything here is horizon- and coupling-independent: MSR, GC, TOBC, CPOBC
   contain no adjoints, so the N-dependent metric never enters.

CHECKS:
 A. Instance gates: engine sector counts 1/5/41/493/8547 (stages 1..5),
    published stage-2 kernel ratio at N=3, omega > 0 for all 63 stage-5
    classes, exact integer rank 5 of the stage-3 -> stage-5 multiplicity
    matrix (mod two primes).
 B. TOBC first diamond: (i) parallel branch is exactly contradictory
    (Lam3 coordinate forces a = 0, then L3 coordinate forces phi(c2) = 0);
    (ii) non-parallel branch kills the stage-1 alphas (b = b' = 0 vs MSR);
    (iii) branch-free: raw ABSOLUTE operator residual over all 13 completion
    parameters is bounded away from zero (12 seeded starts).
 C. CPOBC: (i) POSITIVE CONTROL -- the exact first-pair solution
    (phi(anti2) = 0, b = 0, b' = 1) satisfies E1 to machine precision, so
    the machinery and their Eq.-136 orientation are live, not vacuous;
    (ii) E1+E2 jointly bounded away from zero (20 parameters, 12 starts);
    (iii) per-labelled operators (9 independent completions, MSR as
    residual) bounded away (6 starts); (iv) the all-independent-functionals
    case dies exactly: min_s ||anti3 - s*anti2vec||^2 = 5/6; (v) the
    mutually-parallel-pair case (u_s || u_g, both independent of the point's
    functional) dies exactly: kappa = 1 forced by the two normalizations
    while the l3 coordinate needs kappa = 0 -- pinned as min_nu
    ||l3 - nu*chain2vec||^2 = 2/3 at b = 0, with the anti3 coordinate
    killing b != 0.
"""
import numpy as np
from scipy.optimize import minimize
from z4core import Checks
from fastdp import Engine, canon_poset, ideals_and_maxelts

chk = Checks("dsg_qbc_nogo: operator QBC fails for singular rank-one dressing")
BETA, GAMMA = 1.1, 0.7
print(f"parameters: beta = {BETA}, gamma = {GAMMA}, group = Z4")

# ---------------------------------------------------------------- A: gates
def child_mask(mask, n, S):
    cm = 0
    for i in range(n):
        for j in range(n):
            if (mask >> (i * n + j)) & 1:
                cm |= 1 << (i * (n + 1) + j)
    s = S
    while s:
        x = (s & -s).bit_length() - 1
        cm |= 1 << (x * (n + 1) + n)
        s &= s - 1
    return cm

classes = {1: [0]}
kids = {}
for n in range(1, 5):
    nxt = set()
    for mask in classes[n]:
        lst = []
        for S, _M in ideals_and_maxelts(mask, n):
            cmask, _p, _a = canon_poset(child_mask(mask, n, S), n + 1)
            lst.append((S, cmask))
            nxt.add(cmask)
        kids[(n, mask)] = lst
    classes[n + 1] = sorted(nxt)
chk.is_true("poset class counts 1/2/5/16/63 (A000112)",
            [len(classes[k]) for k in range(1, 6)] == [1, 2, 5, 16, 63])

idx5 = {m: i for i, m in enumerate(classes[5])}
M5 = {}
for m in classes[5]:
    e = np.zeros(63, dtype=np.int64); e[idx5[m]] = 1
    M5[(5, m)] = e
for n in range(4, 0, -1):
    for m in classes[n]:
        v = np.zeros(63, dtype=np.int64)
        for S, cm in kids[(n, m)]:
            v += M5[(n + 1, cm)]
        M5[(n, m)] = v

def modp_rank(A, p):
    A = [np.array(r, dtype=np.int64) % p for r in A]
    piv, rank = {}, 0
    for r in A:
        r = r.copy()
        while True:
            nz = np.nonzero(r)[0]
            if len(nz) == 0:
                break
            c = int(nz[0])
            if c in piv:
                r = (r - r[c] * piv[c]) % p
            else:
                piv[c] = (r * pow(int(r[c]), p - 2, p)) % p
                rank += 1
                break
    return rank

M35 = [M5[(3, m)] for m in classes[3]]
for p in (1_000_003, 998_244_353):
    chk.near(f"stage-3 multiplicity matrix rank mod {p}", modp_rank(M35, p), 5, tol=0.5)

eng = Engine(beta=BETA, gamma=GAMMA)
layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
counts = [1]
for n in range(1, 5):
    layer = eng.step(layer, n)
    counts.append(Engine.layer_count(layer))
chk.is_true("engine sector counts 1/5/41/493/8547 (stages 1..5)",
            counts == [1, 5, 41, 493, 8547], str(counts))
omin = min(float(np.vdot(a, a).real) for (_c, a) in layer.values())
chk.greater("all 63 stage-5 class norms positive (min per-class ||V||^2)",
            omin, 1e-12)
rho, _c, _b = eng.kernel(3, base=2)
ev = np.linalg.eigvalsh(rho)[::-1]
chk.near("published stage-2 kernel ratio at N=3", ev[0] / ev[1], 1.6158, tol=5e-4)

# ------------------------------------------- stage-3 coordinate model
# basis order (chain3, V3, Lam3, L3, anti3); MSR expansions:
E = np.eye(5)
ch3, V3, Lam3, L3, an3 = E
v_c2 = ch3 + V3 + L3            # chain2 = chain3 + V3 + L3
v_a2 = Lam3 + 2 * L3 + an3      # anti2  = Lam3 + 2 L3 + anti3
v_p1 = v_c2 + v_a2              # point

def completion(child, parent, u, al):
    return np.outer(child, u) + al * (np.eye(5) - np.outer(parent, u))

# ---------------------------------------------------------------- B: TOBC
# (i) parallel branch: phi(a2) x - phi(c2) x' + a[phi(c2) a2 - phi(a2) c2] = 0
#     with phi(c2) = 1 (normalization).  Lam3 coord: a = 0; L3 coord: -1 = 0.
def tobc_par(z):
    a, phiA = z
    v = phiA * V3 - 1.0 * L3 + a * (1.0 * v_a2 - phiA * v_c2)
    return float(v @ v)
best = min(minimize(tobc_par, np.random.default_rng(s).standard_normal(2),
                    method="Nelder-Mead",
                    options=dict(maxiter=20000, fatol=1e-16)).fun
           for s in range(8))
chk.greater("TOBC parallel branch exactly contradictory (min residual)",
            best, 0.2)
# (ii) non-parallel branch: b'(x - a c2) = b(x' - a' c2), b + b' = 1
def tobc_li(z):
    a, ap, b = z
    v = (1 - b) * (V3 - a * v_c2) - b * (L3 - ap * v_c2)
    return float(v @ v)
best = min(minimize(tobc_li, np.random.default_rng(s).standard_normal(3),
                    method="Nelder-Mead",
                    options=dict(maxiter=20000, fatol=1e-16)).fun
           for s in range(8))
chk.greater("TOBC non-parallel branch kills MSR (min residual)", best, 0.05)
# (iii) branch-free raw operator minimization, ABSOLUTE residual
def tobc_raw(z):
    uq, up = z[0:5], z[5:10]
    dq, dp = uq @ v_p1, up @ v_c2
    if min(abs(dq), abs(dp)) < 1e-10:
        return 1e6
    uq, up = uq / dq, up / dp
    A2 = completion(V3, v_c2, up, z[11])
    A2p = completion(L3, v_c2, up, z[12])
    B1 = completion(v_c2, v_p1, uq, z[10])
    B1p = completion(v_a2, v_p1, uq, 1 - z[10])
    R = A2 @ B1p - A2p @ B1
    return float(np.sum(R * R))
vals = [minimize(tobc_raw, np.random.default_rng(s).standard_normal(13),
                 method="Nelder-Mead",
                 options=dict(maxiter=30000, xatol=1e-13, fatol=1e-15)).fun
        for s in range(12)]
chk.greater("TOBC raw operator residual bounded away (12 starts)",
            min(vals), 1e-3, detail=f"min {min(vals):.3e}")
chk.less("TOBC raw minimization sane (some start converges)", min(vals), 10.0)

# ---------------------------------------------------------------- C: CPOBC
# (i) positive control: the exact E1 variety is {phi(a2) = 0, b = 0, b' = 1,
#     cv = 0, phi(L3) = 0, u0 = w, cg free}: BOTH unprimed operators rank-1.
#     (An earlier reduced-form derivation gave cv free with phi(L3) = -cv;
#     the raw-operator algebra forces cv = 0 -- the cv*I term cannot cancel
#     against rank-2 remainders.  This control pins the corrected variety.)
w = np.zeros(5)
w[3] = 0.0                        # <w, L3> = 0
w[2], w[4] = 0.5, -1.0            # <w, a2> = w_Lam + 2 w_L + w_an ... solve:
w[4] = -w[2] - 2 * w[3]           # <w, a2> = 0
w[0] = 1.0 - w[1] - w[3]          # <w, c2> = w_ch + w_V + w_L = 1
assert abs(w @ v_c2 - 1) < 1e-12 and abs(w @ v_a2) < 1e-12 and abs(w @ L3) < 1e-12
u0 = w / (w @ v_p1)               # phi(p1) = phi(c2) = 1  =>  u0 = w
Bop = completion(v_c2, v_p1, u0, 0.0)
Bpop = completion(v_a2, v_p1, u0, 1.0)
Cvop = completion(V3, v_c2, w, 0.0)
Cgop = completion(L3, v_c2, w, 0.2)
E1res = Cvop @ Bpop - Bop @ Cgop
chk.zero("CPOBC POSITIVE CONTROL: exact E1 solution has zero residual",
         np.abs(E1res).max(), tol=1e-12)
chk.zero("positive control obeys MSR at the point", np.abs(Bop + Bpop - np.eye(5)).max(),
         tol=1e-12)
chk.greater("positive control is genuinely singular (rank-1 timid op)",
            1.5 - np.linalg.matrix_rank(Bop), 0.4)
# (ii) E1 + E2 jointly bounded away (shared-u class, 20 params)
def cpobc_raw(z):
    u0_, up_, ua_ = z[0:5], z[5:10], z[10:15]
    d0, dp_, da_ = u0_ @ v_p1, up_ @ v_c2, ua_ @ v_a2
    if min(abs(d0), abs(dp_), abs(da_)) < 1e-10:
        return 1e6
    u0_, up_, ua_ = u0_ / d0, up_ / dp_, ua_ / da_
    B_ = completion(v_c2, v_p1, u0_, z[15])
    Bp_ = completion(v_a2, v_p1, u0_, 1 - z[15])
    Cv_ = completion(V3, v_c2, up_, z[16])
    Cg_ = completion(L3, v_c2, up_, z[17])
    Ds_ = completion(L3, v_a2, ua_, z[18])
    Dg_ = completion(an3, v_a2, ua_, z[19])
    R1 = Cv_ @ Bp_ - B_ @ Cg_
    R2 = Ds_ @ Bp_ - B_ @ Dg_
    return float(np.sum(R1 * R1) + np.sum(R2 * R2))
vals = [minimize(cpobc_raw, np.random.default_rng(s).standard_normal(20),
                 method="Nelder-Mead",
                 options=dict(maxiter=30000, xatol=1e-13, fatol=1e-15)).fun
        for s in range(12)]
chk.greater("CPOBC E1+E2 residual bounded away (12 starts)", min(vals), 1e-3,
            detail=f"min {min(vals):.3e}")
# (iii) per-labelled: 9 independent completion ops, MSR as residual
OPSPEC = [(v_c2, v_p1), (v_a2, v_p1),
          (ch3, v_c2), (V3, v_c2), (L3, v_c2),
          (Lam3, v_a2), (L3, v_a2), (L3, v_a2), (an3, v_a2)]
def cpobc_perlab(z):
    ops = []
    for k, (chv, pav) in enumerate(OPSPEC):
        u = z[k * 5:(k + 1) * 5]
        d = u @ pav
        if abs(d) < 1e-10:
            return 1e6
        ops.append(completion(chv, pav, u / d, z[45 + k]))
    B_, Bp_, Ct_, Cv_, Cg_, Dt_, Dsa_, Dsb_, Dg_ = ops
    r = 0.0
    for R in (Cv_ @ Bp_ - B_ @ Cg_, Dsa_ @ Bp_ - B_ @ Dg_):
        r += np.sum(R * R)
    for S in (B_ + Bp_ - np.eye(5), Ct_ + Cv_ + Cg_ - np.eye(5),
              Dt_ + Dsa_ + Dsb_ + Dg_ - np.eye(5)):
        r += np.sum(S * S)
    return float(r)
vals = [minimize(cpobc_perlab, np.random.default_rng(s).standard_normal(54),
                 method="Nelder-Mead",
                 options=dict(maxiter=20000, xatol=1e-12, fatol=1e-14)).fun
        for s in range(6)]
chk.greater("CPOBC per-labelled residual bounded away (6 starts)", min(vals), 1e-2,
            detail=f"min {min(vals):.3e}")
# (iv) all-independent case dies exactly: min_s ||anti3 - s*anti2vec||^2 = 5/6
s_opt = (an3 @ v_a2) / (v_a2 @ v_a2)
chk.near("all-independent CPOBC case: exact obstruction value 5/6",
         float(np.sum((an3 - s_opt * v_a2) ** 2)), 5.0 / 6.0, tol=1e-12)
# (v) case u_s || u_g (mutually parallel, independent of u_q): the two
#     anti2 normalizations force kappa = 1, and at b = 0 the merged column
#     reads l3 = nu * chain2vec: exact obstruction min_nu = 2/3.
nu_opt = (L3 @ v_c2) / (v_c2 @ v_c2)
chk.near("parallel-pair CPOBC case: exact obstruction value 2/3",
         float(np.sum((L3 - nu_opt * v_c2) ** 2)), 2.0 / 3.0, tol=1e-12)

chk.finish()
