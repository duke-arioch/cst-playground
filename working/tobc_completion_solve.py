"""
tobc_completion_solve.py -- THE TOBC COMPLETION SOLVE (scratchpad campaign script).

Adjudication target (notes_ss_axioms_adjudication.md): do singular completion
operators  A^j = |c^j_{n+1}><u_c| + alpha_j (I - |c_n><u_c|)  exist satisfying
S-S's axioms as written -- Eq.31 (state construction), Eq.33 (operator MSR),
vector-level GC, and TOBC Eq.49  A_n A'_m = A'_n A_m  over their Bell pairs --
on the decorated-instance histories Hilbert space?

Analytic reductions (derived by hand, verified numerically at the end):
  R1 (global direction): unless u_{c_n} || u_{c_m} for a Bell-related parent
     pair, the rank-1 column of A_nA'_m - A'_nA_m forces the earlier pair's
     alphas to vanish; MSR then fails.  So u_c = w / phi(c), phi(c) = <w|c>.
  R2 (path collapse): completion path operators are
     (prod alpha) I + (|end> - prod alpha |start>) <w| / phi(start).
     Operator-level GC (diamonds, their Eq.54 usage) <=> alpha path products
     path-independent <=> alpha = g(child)/g(parent) for a second measure g
     with MSR sum rule.
  R3 (identity component of TOBC): alpha cross ratios satisfy classical BC.
  R4 (g = phi ansatz): TOBC <=> the LINEAR system, per related Bell pair
     ((p;x,x') at n) x ((q;y,y') at m), n > m:
        phi(y') x + phi(x) y' - phi(y) x' - phi(x') y = 0   in H.        (*)
     Expanded in the stage-5 class basis the coefficients are INTEGER
     multiplicities: the verdict is coupling- and horizon-independent
     (MSR/GC/TOBC contain no adjoints, so the N-dependent metric never enters,
     provided the stage-5 class vectors are linearly independent -- certified
     from the engine).

Gates: A000112 class counts; naturally-labelled causet counts vs brute force
(n<=4); engine sector counts 5/41/493/8547 and published kernel ratios;
omega > 0 and stage-5 Gram rank 63 at horizons N=5,6.

Bell combinatorics (S-S Sec.2, agent-verified quotes): precursor = Past(new),
spectators = rest; Bell pair = two transitions from one parent; related pairs
obtained by adding/removing COMMON spectators; family = closure, labelled by
the iso class of (B; P, P') with B = P u P'.  TOBC for all n > m in a family.
"""
import sys, itertools, time
from collections import defaultdict

REPO = r"C:\Users\matth\workspaces\aio\cst-playground"
sys.path.insert(0, REPO)
import numpy as np
from fastdp import Engine, canon_poset, ideals_and_maxelts  # repo lib (pinned path)

t0 = time.time()
GATES = []
def gate(name, ok, detail=""):
    GATES.append((name, bool(ok), detail))
    print(("  PASS " if ok else "  FAIL ") + name + ("" if not detail else f"  [{detail}]"))

# ---------------------------------------------------------------- stage classes
NMAX = 6                       # classes through 6 elements (for horizon-6 rank)
PSTAGE = 4                     # parents at stages 1..4; children through stage 5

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
kids = {}                      # (n, mask) -> list of (S, child canonical mask)
for n in range(1, NMAX):
    nxt = set()
    for mask in classes[n]:
        lst = []
        for S, _M in ideals_and_maxelts(mask, n):
            cm = child_mask(mask, n, S)
            cmask, _p, _a = canon_poset(cm, n + 1)
            lst.append((S, cmask))
            nxt.add(cmask)
        kids[(n, mask)] = lst
    classes[n + 1] = sorted(nxt)

counts = [len(classes[n]) for n in range(1, NMAX + 1)]
gate("A000112 class counts 1,2,5,16,63,318", counts == [1, 2, 5, 16, 63, 318], str(counts))

# L(C) = number of naturally labelled representatives (tree recursion)
L = {(1, 0): 1}
for n in range(1, NMAX):
    acc = defaultdict(int)
    for mask in classes[n]:
        for S, cmask in kids[(n, mask)]:
            acc[cmask] += L[(n, mask)]
    for cmask in classes[n + 1]:
        L[(n + 1, cmask)] = acc[cmask]

def brute_natural_count(n):
    """count natural (order-preserving-labelled) posets on {0..n-1} by brute force."""
    pairs = [(i, j) for i in range(n) for j in range(n) if i < j]  # natural: only i<j allowed
    cnt = 0
    for bits in range(1 << len(pairs)):
        rel = set(p for k, p in enumerate(pairs) if (bits >> k) & 1)
        ok = True
        for (a, b) in rel:
            for (c, d) in rel:
                if b == c and (a, d) not in rel:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            cnt += 1
    return cnt

for n in (3, 4):
    tot = sum(L[(n, m)] for m in classes[n])
    bf = brute_natural_count(n)
    gate(f"naturally-labelled count at n={n} matches brute force", tot == bf, f"{tot} vs {bf}")

# cumulative integer coordinates over stage-5 classes:  v(C) = sum_D v(child(D))
idx5 = {m: i for i, m in enumerate(classes[5])}
D5 = len(classes[5])
M5 = {}
for m in classes[5]:
    e = np.zeros(D5, dtype=np.int64); e[idx5[m]] = 1
    M5[(5, m)] = e
for n in range(4, 0, -1):
    for m in classes[n]:
        v = np.zeros(D5, dtype=np.int64)
        for S, cm in kids[(n, m)]:
            v += M5[(n + 1, cm)]
        M5[(n, m)] = v
gate("M5 of the point = stage-5 labelled counts L", all(M5[(1, 0)][idx5[m]] == L[(5, m)] for m in classes[5]))

# ---------------------------------------------------------------- engine gates
eng = Engine(beta=1.1, gamma=0.7)
layer = {0: (np.zeros((1, 1), np.uint8), np.ones((1, 1), complex))}
layers = {1: layer}
for n in range(1, 6):
    layers[n + 1] = eng.step(layers[n], n)
scount = [Engine.layer_count(layers[n]) for n in range(2, 7)]
gate("engine sector counts 5/41/493/8547/203675", scount == [5, 41, 493, 8547, 203675], str(scount))
EXPECT_R = {3: 1.6158, 4: 1.6402}
for N in (3, 4):
    rho, _c, _b = eng.kernel(N, base=2)
    ev = np.linalg.eigvalsh(rho)[::-1]
    gate(f"published stage-2 kernel ratio at N={N}", abs(ev[0] / ev[1] - EXPECT_R[N]) < 5e-4,
         f"{ev[0]/ev[1]:.4f}")

def class_norms(stage):
    """omega(C) = ||V(C)||^2 / L(C)^2 per class at `stage` (arrival amplitudes)."""
    out = {}
    for mask, (ch, amp) in layers[stage].items():
        out[mask] = float(np.vdot(amp, amp).real) / (L[(stage, mask)] ** 2)
    return out

om5 = class_norms(5)
om6 = class_norms(6)
gate("omega > 0 for all 63 stage-5 classes (horizon 5)", all(om5[m] > 1e-12 for m in classes[5]),
     f"min={min(om5.values()):.3e}")
gate("omega > 0 for all 318 stage-6 classes (horizon 6)", all(om6[m] > 1e-14 for m in classes[6]),
     f"min={min(om6.values()):.3e}")

# stage-5 Gram at horizon 6:  G5 = M56 diag(om6) M56^T ; need rank 63
idx6 = {m: i for i, m in enumerate(classes[6])}
M56 = np.zeros((D5, len(classes[6])), dtype=np.int64)
for m in classes[5]:
    for S, cm in kids[(5, m)]:
        M56[idx5[m], idx6[cm]] += 1
W6 = np.array([om6[m] for m in classes[6]])
G5 = (M56 * W6) @ M56.T
evG = np.linalg.eigvalsh(G5)
gate("stage-5 class vectors LI at horizon 6 (rank 63)", evG[0] > 1e-10 * evG[-1],
     f"min/max eig = {evG[0]:.3e}/{evG[-1]:.3e}")

# ---------------------------------------------------------------- transitions
def aut_orbit_of_ideal(mask, n, S):
    _c, _p, auts = canon_poset(mask, n)
    orb = set()
    for a in auts:
        T = 0
        s = S
        while s:
            x = (s & -s).bit_length() - 1
            T |= 1 << a[x]
            s &= s - 1
        orb.add(T)
    return frozenset(orb)

# per parent: orbits of ideals = kinematic transitions (one operator each)
trans = {}          # (n, mask) -> list of dict(rep=S, mult, child, orbit)
tindex = {}         # (n, mask, orbit-frozenset) -> transition id (global)
TLIST = []          # global transition table
for n in range(1, PSTAGE + 1):
    for mask in classes[n]:
        seen = {}
        lst = []
        for S, cm in kids[(n, mask)]:
            orb = aut_orbit_of_ideal(mask, n, S)
            if orb in seen:
                continue
            seen[orb] = True
            tid = len(TLIST)
            rec = dict(tid=tid, stage=n, parent=mask, rep=min(orb), mult=len(orb),
                       child=cm, orbit=orb)
            TLIST.append(rec)
            lst.append(rec)
            tindex[(n, mask, orb)] = tid
        trans[(n, mask)] = lst
print(f"  transitions (kinematic, stages 1..{PSTAGE}): {len(TLIST)}")

def orbit_lookup(n, mask, S):
    return tindex[(n, mask, aut_orbit_of_ideal(mask, n, S))]

# ---------------------------------------------------------------- Bell families
def induced_marked_canon(mask, n, B, S1, S2):
    """canonical form of (poset restricted to B; S1, S2) -- family key."""
    els = [i for i in range(n) if (B >> i) & 1]
    k = len(els)
    pos = {e: i for i, e in enumerate(els)}
    rel = [(pos[i], pos[j]) for i in range(n) for j in range(n)
           if (mask >> (i * n + j)) & 1 and (B >> i) & 1 and (B >> j) & 1]
    s1 = [pos[i] for i in range(n) if (S1 >> i) & 1]
    s2 = [pos[i] for i in range(n) if (S2 >> i) & 1]
    best = None
    for p in itertools.permutations(range(k)):
        pm = 0
        for (i, j) in rel:
            pm |= 1 << (p[i] * k + p[j])
        m1 = sum(1 << p[i] for i in s1)
        m2 = sum(1 << p[i] for i in s2)
        cand = (k, pm, m1, m2)
        if best is None or cand < best:
            best = cand
    return best

# members: Aut(parent)-orbits of ORDERED pairs of distinct ideals
members = []        # dict(stage, parent, S1, S2, t1, t2, key)
for n in range(1, PSTAGE + 1):
    for mask in classes[n]:
        _c, _p, auts = canon_poset(mask, n)
        ideals = [S for S, _cm in kids[(n, mask)]]
        seen_pairs = set()
        for S1, S2 in itertools.permutations(ideals, 2):
            # canonical representative of the ordered pair under Aut(parent)
            reps = []
            for a in auts:
                T1 = sum(1 << a[x] for x in range(n) if (S1 >> x) & 1)
                T2 = sum(1 << a[x] for x in range(n) if (S2 >> x) & 1)
                reps.append((T1, T2))
            cp = min(reps)
            if cp in seen_pairs:
                continue
            seen_pairs.add(cp)
            B = S1 | S2
            key = induced_marked_canon(mask, n, B, S1, S2)
            members.append(dict(stage=n, parent=mask, S1=S1, S2=S2,
                                t1=orbit_lookup(n, mask, S1), t2=orbit_lookup(n, mask, S2),
                                key=key))
families = defaultdict(list)
for mem in members:
    families[mem["key"]].append(mem)
npairs = sum(1 for f in families.values()
             for a in f for b in f if a["stage"] > b["stage"])
print(f"  Bell-pair members: {len(members)}; families: {len(families)}; "
      f"cross-stage constraint pairs (closure): {npairs}")

# direct-removal relation (minimal S-S reading): b obtainable from a by removing
# common spectators (one shot).  a at stage n, b at stage m<n, same family key.
def direct_related(a, b):
    n, m = a["stage"], b["stage"]
    mask = a["parent"]; B = a["S1"] | a["S2"]
    rest = [i for i in range(n) if not ((B >> i) & 1)]
    if n - m > len(rest):
        return False
    for R in itertools.combinations(rest, n - m):
        keep = [i for i in range(n) if i not in R]
        pos = {e: i for i, e in enumerate(keep)}
        sm = 0
        for i in keep:
            for j in keep:
                if (mask >> (i * n + j)) & 1:
                    sm |= 1 << (pos[i] * m + pos[j])
        s1 = sum(1 << pos[i] for i in keep if (a["S1"] >> i) & 1)
        s2 = sum(1 << pos[i] for i in keep if (a["S2"] >> i) & 1)
        cmask, perm, _au = canon_poset(sm, m)
        if cmask != b["parent"]:
            continue
        t1 = sum(1 << perm[i] for i in range(m) if (s1 >> i) & 1)
        t2 = sum(1 << perm[i] for i in range(m) if (s2 >> i) & 1)
        # does (cmask; t1,t2) match (b.parent; b.S1,b.S2) under Aut(b.parent)?
        _c2, _p2, auts_b = canon_poset(b["parent"], m)
        for ab in auts_b:
            u1 = sum(1 << ab[x] for x in range(m) if (b["S1"] >> x) & 1)
            u2 = sum(1 << ab[x] for x in range(m) if (b["S2"] >> x) & 1)
            if (u1, u2) == (t1, t2):
                return True
    return False

# ---------------------------------------------------------------- the (*) system
def child_of(mem, which):
    t = TLIST[mem["t1"] if which == 1 else mem["t2"]]
    return (t["stage"] + 1, t["child"])

def vrow(nm):
    return M5[nm].astype(np.float64)

def build_system(direct_only):
    KTK = np.zeros((D5, D5))
    rows = 0
    eqs = []
    for f in families.values():
        for a in f:
            for b in f:
                if a["stage"] <= b["stage"]:
                    continue
                if direct_only and not direct_related(a, b):
                    continue
                x, xp = vrow(child_of(a, 1)), vrow(child_of(a, 2))
                y, yp = vrow(child_of(b, 1)), vrow(child_of(b, 2))
                R = (np.outer(x, yp) + np.outer(yp, x)
                     - np.outer(xp, y) - np.outer(y, xp))
                KTK += R @ R
                rows += D5
                eqs.append((a, b))
    return KTK, rows, eqs

for tag, donly in (("closure", False), ("direct-removal only", True)):
    KTK, rows, eqs = build_system(donly)
    ev, U = np.linalg.eigh(KTK)
    scale = max(ev[-1], 1.0)
    kdim = int(np.sum(ev < 1e-12 * scale))
    print(f"\n== (*) linear system [{tag}]: {len(eqs)} equations, kernel dim = {kdim} "
          f"(eigen gap {ev[kdim-1]/scale if kdim>0 else 0:.2e} .. {ev[kdim]/scale:.2e})")
    if kdim > 0:
        ker = U[:, :kdim]
        # is phi(c) != 0 achievable on all parents simultaneously? (need each
        # parent functional not identically zero on the kernel)
        bad = []
        for n in range(1, PSTAGE + 1):
            for m in classes[n]:
                fn = vrow((n, m)) @ ker
                if np.linalg.norm(fn) < 1e-10:
                    bad.append((n, m))
        print(f"   parents with phi==0 forced on kernel: {len(bad)} {bad[:6]}")
        np.save(rf"{REPO}\working\tobc_kernel_{'direct' if donly else 'closure'}.npy", ker)

# ------------------------------------------------- exact rank of (*) mod primes
def modp_rank(rows_iter, ncols, p):
    """Gaussian elimination mod p over streamed integer rows."""
    basis = {}  # pivot col -> row (numpy int64 mod p)
    rank = 0
    for row in rows_iter:
        r = row % p
        while True:
            nz = np.nonzero(r)[0]
            if len(nz) == 0:
                break
            c = nz[0]
            if c in basis:
                r = (r - (r[c] * basis[c][1]) % p) % p
            else:
                inv = pow(int(r[c]), p - 2, p)
                basis[c] = (c, (r * inv) % p)
                rank += 1
                break
        if rank == ncols:
            break
    return rank

def star_rows(eqs):
    for (a, b) in eqs:
        x, xp = M5[child_of(a, 1)], M5[child_of(a, 2)]
        y, yp = M5[child_of(b, 1)], M5[child_of(b, 2)]
        R = (np.outer(x, yp) + np.outer(yp, x)
             - np.outer(xp, y) - np.outer(y, xp))
        for r in R:
            yield r

_KTK, _rows, EQS = build_system(False)
for p in (1_000_003, 2_147_483_647):
    rk = modp_rank(star_rows(EQS), D5, p)
    gate(f"(*) closure system EXACT rank mod {p} = 63 (kernel 0)", rk == 63, f"rank={rk}")
_KTKd, _rowsd, EQSd = build_system(True)
rkd = modp_rank(star_rows(EQSd), D5, 1_000_003)
gate("(*) direct-removal system EXACT rank mod 1000003 = 63", rkd == 63, f"rank={rkd}")

# --------------------------------------- operator-level validation of reduction
# Build explicit 63x63 completion operators for a random phi (ratio ansatz) and
# check that TOBC residuals match the (*) residuals exactly:
#   A_nB'_m - A'_nB_m = [(phi(x)phi(y')-phi(x')phi(y)) I + STAR w^T] /(phi(p)phi(q))
rng = np.random.default_rng(7)
f_test = rng.standard_normal(D5)
def phi_of(nm, f):
    return float(M5[nm] @ f)

def completion_op(tid, f):
    t = TLIST[tid]
    p = M5[(t["stage"], t["parent"])].astype(float)
    x = M5[(t["stage"] + 1, t["child"])].astype(float)
    php = phi_of((t["stage"], t["parent"]), f)
    a = phi_of((t["stage"] + 1, t["child"]), f) / php
    u = f / php
    return np.outer(x, u) + a * (np.eye(D5) - np.outer(p, u)), a

maxdev, maxres = 0.0, 0.0
for (a_m, b_m) in EQS[::97] + EQS[:3]:
    An, _ = completion_op(a_m["t1"], f_test); Apn, _ = completion_op(a_m["t2"], f_test)
    Bm, _ = completion_op(b_m["t1"], f_test); Bpm, _ = completion_op(b_m["t2"], f_test)
    lhs = An @ Bpm - Apn @ Bm
    x, xp = M5[child_of(a_m, 1)].astype(float), M5[child_of(a_m, 2)].astype(float)
    y, yp = M5[child_of(b_m, 1)].astype(float), M5[child_of(b_m, 2)].astype(float)
    p_v = M5[(a_m["stage"], a_m["parent"])].astype(float)
    q_v = M5[(b_m["stage"], b_m["parent"])].astype(float)
    php, phq = float(p_v @ f_test), float(q_v @ f_test)
    # derived closed form:
    # AB' - A'B = (ab'-a'b) I + (phi(y')(x-ap) + a phi(p) y' - phi(y)(x'-a'p)
    #             - a' phi(p) y - (ab'-a'b) phi(p) q) w^T /(phi(p)phi(q))
    a_c = (x @ f_test) / php; ap_c = (xp @ f_test) / php
    b_c = (y @ f_test) / phq; bp_c = (yp @ f_test) / phq
    M = ((yp @ f_test) * (x - a_c * p_v) + a_c * php * yp
         - (y @ f_test) * (xp - ap_c * p_v) - ap_c * php * y
         - (a_c * bp_c - ap_c * b_c) * php * q_v)
    pred_full = (a_c * bp_c - ap_c * b_c) * np.eye(D5) + np.outer(M, f_test) / (php * phq)
    maxdev = max(maxdev, np.abs(lhs - pred_full).max() / max(1.0, np.abs(lhs).max()))
    maxres = max(maxres, np.abs(lhs).max())
gate("operator products match derived closed form (reduction valid)", maxdev < 1e-9,
     f"max rel dev {maxdev:.2e}")

# MSR + state-action sanity for the completion operators
ok_msr, ok_act = True, True
for n in range(1, PSTAGE + 1):
    for mask in classes[n]:
        Ssum = np.zeros((D5, D5))
        pv = M5[(n, mask)].astype(float)
        for t in trans[(n, mask)]:
            A, _a = completion_op(t["tid"], f_test)
            Ssum += t["mult"] * A
            xv = M5[(n + 1, t["child"])].astype(float)
            if np.abs(A @ pv - xv).max() > 1e-8 * max(1, np.abs(xv).max()):
                ok_act = False
        if np.abs(Ssum - np.eye(D5)).max() > 1e-8:
            ok_msr = False
gate("per-parent operator MSR  sum mult*A = I  (all 24 parents)", ok_msr)
gate("state action A|parent> = |child>  (all 131 transitions)", ok_act)

# ------------------------------------------------------- free-alpha bilinear arm
# unknowns: f (63) and alpha per transition (131), global-direction branch.
# (C2'): per pair:  phi(y')x - phi(y)x' + a_x[phi(p)y' - phi(y')p]
#                                       - a_x'[phi(p)y - phi(y)p] = 0
# Given f this is linear in alpha (2 columns per pair); MSR sum mult*alpha = 1
# is enforced EXACTLY via KKT.  All inner products reduce to the integer Gram
# of the class coordinate vectors, so each evaluation is O(#pairs).
NT = len(TLIST)
CL = []                                  # class-id table for all (stage,class)
clid = {}
for n in range(1, 6):
    for m in classes[n]:
        clid[(n, m)] = len(CL)
        CL.append((n, m))
VMAT = np.array([M5[nm] for nm in CL], dtype=np.float64)     # (87+, 63)
GRM = VMAT @ VMAT.T                                          # coordinate Gram

def pair_ids(a_m, b_m):
    return (clid[child_of(a_m, 1)], clid[child_of(a_m, 2)],
            clid[child_of(b_m, 1)], clid[child_of(b_m, 2)],
            clid[(a_m["stage"], a_m["parent"])], a_m["t1"], a_m["t2"])

MSR_A = []
for n in range(1, PSTAGE + 1):
    for mask in classes[n]:
        r = np.zeros(NT)
        for t in trans[(n, mask)]:
            r[t["tid"]] = t["mult"]
        MSR_A.append(r)
MSR_A = np.array(MSR_A)
NPAR = len(MSR_A)

def make_freealpha(eqs):
    P = np.array([pair_ids(a, b) for (a, b) in eqs], dtype=np.int64)
    ix, ixp, iy, iyp, ip, t1, t2 = P.T
    def inner(f):
        ph = VMAT @ f
        fy, fyp, fp = ph[iy], ph[iyp], ph[ip]
        g = lambda i, j: GRM[i, j]
        c11 = fp**2 * g(iyp, iyp) - 2 * fp * fyp * g(iyp, ip) + fyp**2 * g(ip, ip)
        c22 = fp**2 * g(iy, iy) - 2 * fp * fy * g(iy, ip) + fy**2 * g(ip, ip)
        c12 = -(fp**2 * g(iyp, iy) - fp * fy * g(iyp, ip)
                - fyp * fp * g(iy, ip) + fyp * fy * g(ip, ip))
        c1b = -(fp * fyp * g(iyp, ix) - fp * fy * g(iyp, ixp)
                - fyp**2 * g(ip, ix) + fyp * fy * g(ip, ixp))
        c2b = (fp * fyp * g(iy, ix) - fp * fy * g(iy, ixp)
               - fy * fyp * g(ip, ix) + fy**2 * g(ip, ixp))
        btb = fyp**2 * g(ix, ix) - 2 * fyp * fy * g(ix, ixp) + fy**2 * g(ixp, ixp)
        AtA = np.zeros((NT, NT))
        Atb = np.zeros(NT)
        np.add.at(AtA, (t1, t1), c11)
        np.add.at(AtA, (t2, t2), c22)
        np.add.at(AtA, (t1, t2), c12)
        np.add.at(AtA, (t2, t1), c12)
        np.add.at(Atb, t1, c1b)
        np.add.at(Atb, t2, c2b)
        # KKT with exact MSR equality constraints
        K = np.zeros((NT + NPAR, NT + NPAR))
        K[:NT, :NT] = AtA + 1e-10 * np.eye(NT)
        K[:NT, NT:] = MSR_A.T
        K[NT:, :NT] = MSR_A
        rhs = np.concatenate([Atb, np.ones(NPAR)])
        try:
            sol = np.linalg.solve(K, rhs)
        except np.linalg.LinAlgError:
            sol = np.linalg.lstsq(K, rhs, rcond=None)[0]
        al = sol[:NT]
        rc2 = float(al @ AtA @ al - 2 * al @ Atb + btb.sum())
        return al, max(rc2, 0.0), float(btb.sum())
    return inner

from scipy.optimize import minimize
for tag, eqs in (("closure", EQS), ("direct-removal", EQSd)):
    inner = make_freealpha(eqs)
    def objective(f):
        nf = f / np.linalg.norm(f)
        _al, rc2, btb = inner(nf)
        return rc2 / max(btb, 1e-300)
    print(f"\n== free-alpha bilinear arm [{tag}]: outer minimize over phi (relative residual)")
    best = None
    for seed in range(8):
        rng2 = np.random.default_rng(seed)
        f0 = (np.array([float(L[(5, m)]) for m in classes[5]]) if seed == 0
              else rng2.standard_normal(D5))
        r = minimize(objective, f0, method="Nelder-Mead" if seed % 2 else "Powell",
                     options=dict(maxiter=4000, xatol=1e-12, fatol=1e-14)
                     if seed % 2 else dict(maxiter=30, ftol=1e-14))
        val = float(r.fun)
        print(f"   start {seed}: relative residual = {val:.6e}")
        if best is None or val < best[0]:
            best = (val, r.x / np.linalg.norm(r.x))
    print(f"   BEST relative residual [{tag}]: {best[0]:.6e}")
    np.save(rf"{REPO}\working\tobc_freealpha_best_f_{tag.replace('-','_')}.npy", best[1])

print(f"\n(total {time.time()-t0:.1f} s)")
print("gates:", all(ok for _n, ok, _d in GATES))
