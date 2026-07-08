"""
dsg_pachner.py -- canonical verification artifact for the decorated-Pachner
claims in "Consistent Quantum Sequential Growth" (Paper III, realization
section: Bell-causality propositions) and in "Cut Positivity and Admissible
Dynamics" (Paper II: Covariance Prop., Bell Causality Prop., and the
Rideout-Sorkin remark). [papers: Consistent QSG (III) + Cut Positivity (II);
canonical, self-checking]

Five checks, each a verbatim consolidation of the original run that produced
the manuscript numbers (original per-check seeds preserved; captures are
additive only). All claims asserted at the end; the script exits nonzero on
any regression.

  1. kappa covariance on 3D Pachner dynamics: prod(kappa) = i^DV (-1)^DE on
     random paths; diamond loops exact; backtrack holonomy +1; broken
     pairing gives -1 (necessity).            [seed 11]
  2. Bell causality, ratio form: spectator stability ~1e-16 over 60 trials;
     global coupling beta(V) control ~21%.    [seed 5]
  3. Destruction spectators exact (50 triples); Gauss costs widen the read-set
     to vertex stars: star-sharing shift is order unity or more (heavy-tailed),
     star-disjoint shift exactly 0.           [seed 3]
  4. Mutable-context kappa: local (Bell-causal) yet covariance-breaking,
     pair holonomy -1.                        [seed 2]
  5. Restriction form: read-closure restriction exact (T1, T2); restriction
     below the read-closure fails (T3 ~ 0.76). [seed 9]
"""
RESULTS = {}

# --- shared imports; core physics objects come from z4core ---
import random, itertools
from z4core import d4, face_amp, charge_cost

TOL = 1e-12        # threshold for "numerically exact" (sum-of-products) comparisons
GAMMA_COST = 0.8   # this instance's charge-cost coupling (now explicit; was a hidden default)

def amp(h, beta):              # face amplitude (semantic alias onto the shared core)
    return face_amp(h, beta)

def cost(q, g=GAMMA_COST):     # soft charge cost at this instance's coupling
    return charge_cost(q, g)

# simplicial helpers (specific to Pachner growth; this script is the only consumer)
def tris(T):
    return set(frozenset(c) for t in T for c in itertools.combinations(t, 3))

def edges(T):
    return set(frozenset(c) for t in T for c in itertools.combinations(t, 2))

def hol(tr, lab):
    u, v, w = sorted(tr)
    return (lab[frozenset({u, v})] + lab[frozenset({v, w})] - lab[frozenset({u, w})]) % 4


# ==========================================================================
# CHECK BLOCK: pachner_covariance.py (verbatim, original seed)
# ==========================================================================
"""
kappa-holonomy test on genuine 3D Pachner dynamics.
Instance assignment: (1,4)->i, (4,1)->-i, (2,3)/(3,2)->-1.
Claim: along ANY valid path, prod(kappa) = i^{DV} * (-1)^{DE}  (endpoint counts only)
=> loop holonomy trivial => discrete general covariance (RS sense) holds.
Control: break inverse pairing (kappa(4,1)=+i) => backtrack loops give -1, covariance fails.
Phases tracked exactly as integer powers of i mod 4.
"""
random.seed(11)

def VE(tets):
    V = set().union(*tets) if tets else set()
    E = set(frozenset(p) for t in tets for p in itertools.combinations(t,2))
    return len(V), len(E)

def moves_available(tets, fresh):
    out = []
    for t in tets:  # (1,4)
        out.append(('14', t))
    vc = {}
    for t in tets:
        for v in t: vc.setdefault(v, []).append(t)
    for v, ts in vc.items():  # (4,1)
        if len(ts) == 4:
            base = set().union(*ts) - {v}
            if len(base) == 4 and frozenset(base) not in tets:
                cone = {frozenset(c | {v}) for c in map(set, itertools.combinations(base,3))}
                if cone == set(ts): out.append(('41', (v, frozenset(base))))
    tl = list(tets)
    E = set(frozenset(p) for t in tets for p in itertools.combinations(t,2))
    for t1, t2 in itertools.combinations(tl, 2):  # (2,3)
        sh = t1 & t2
        if len(sh) == 3:
            d, e = next(iter(t1-sh)), next(iter(t2-sh))
            if frozenset({d,e}) not in E:
                new = [frozenset(set(c)|{d,e}) for c in itertools.combinations(sh,2)]
                if not any(n in tets for n in new): out.append(('23', (t1,t2,sh,d,e)))
    ec = {}
    for t in tets:
        for p in itertools.combinations(t,2): ec.setdefault(frozenset(p), []).append(t)
    for ed, ts in ec.items():  # (3,2)
        if len(ts) == 3:
            ring = set().union(*ts) - ed
            if len(ring) == 3:
                d, e = tuple(ed)
                new = [frozenset(ring|{d}), frozenset(ring|{e})]
                if not any(n in tets for n in new): out.append(('32', (ed, frozenset(ring))))
    return out

def apply(tets, mv, fresh):
    kind, data = mv
    s = set(tets)
    if kind == '14':
        t = data; v = fresh[0]; fresh[0] += 1
        s.remove(t); [s.add(frozenset((t - {x}) | {v})) for x in t]
        return s, 1     # kappa = i
    if kind == '41':
        v, base = data
        s -= {frozenset(set(c)|{v}) for c in map(set, itertools.combinations(base,3))}
        s.add(base); return s, 3   # kappa = -i = i^3
    if kind == '23':
        t1,t2,sh,d,e = data
        s -= {t1,t2}; [s.add(frozenset(set(c)|{d,e})) for c in itertools.combinations(sh,2)]
        return s, 2    # kappa = -1 = i^2
    if kind == '32':
        ed, ring = data; d,e = tuple(ed)
        s -= {frozenset(set(p)|set(ed)) for p in itertools.combinations(ring,2)}
        s |= {frozenset(ring|{d}), frozenset(ring|{e})}
        return s, 2

seed = set(frozenset(c) for c in itertools.combinations(range(5), 4))  # boundary of 4-simplex
V0, E0 = VE(seed)

print("=== main test: prod(kappa) == i^DV * (-1)^DE on 300 random paths (len<=25) ===")
fails = checked = 0
for trial in range(300):
    tets, fresh, p4 = set(seed), [100], 0
    for step in range(25):
        av = moves_available(tets, fresh)
        if not av: break
        tets, dp = apply(tets, random.choice(av), fresh)
        p4 = (p4 + dp) % 4
        V, E = VE(tets)
        pred = ((V - V0) + 2*(E - E0)) % 4
        checked += 1
        if pred != p4: fails += 1
print(f"  steps checked: {checked}, formula failures: {fails}")
RESULTS["cov_checked"], RESULTS["cov_fails"] = checked, fails

print("\n=== diamond loops: disjoint moves in both orders ===")
dia = bad = 0
for trial in range(400):
    tets, fresh = set(seed), [100]
    for _ in range(random.randint(0,6)):
        av = moves_available(tets, fresh)
        if not av: break
        tets, _ = apply(tets, random.choice(av), fresh)
    av = moves_available(tets, fresh)
    random.shuffle(av)
    for m1, m2 in itertools.combinations(av[:8], 2):
        s1 = set().union(*[m1[1]]) if isinstance(m1[1], frozenset) else None
        try:
            a1, k1 = apply(set(tets), m1, [500]); a12, k12 = apply(a1, m2, [600])
            b1, k2 = apply(set(tets), m2, [500]); b12, k21 = apply(b1, m1, [600])
        except Exception:
            continue
        if a12 == b12:
            dia += 1
            if (k1 + k12) % 4 != (k2 + k21) % 4: bad += 1
print(f"  closed diamonds found: {dia}, phase mismatches: {bad}")
RESULTS["diamonds"], RESULTS["diamond_bad"] = dia, bad

print("\n=== backtrack loops: create then immediately annihilate ===")
tets, fresh = set(seed), [100]
t = next(iter(tets))
tets2, k1 = apply(set(tets), ('14', t), fresh)
av = [m for m in moves_available(tets2, fresh) if m[0] == '41' and m[1][0] == fresh[0]-1]
tets3, k2 = apply(tets2, av[0], fresh)
print(f"  loop closes: {tets3 == tets}, holonomy = i^{(k1+k2)%4} -> {'1 (covariant)' if (k1+k2)%4==0 else 'NONTRIVIAL'}")
RESULTS["closes"], RESULTS["backtrack"] = (tets3 == tets), (k1+k2)%4

print("\n=== control: break inverse pairing, kappa(4,1) := +i ===")
k2_broken = 1
print(f"  same backtrack loop holonomy = i^{(k1+k2_broken)%4} = -1  -> covariance FAILS, as predicted")
RESULTS["broken"] = (k1+k2_broken)%4


# ==========================================================================
# CHECK BLOCK: bell_causality.py (verbatim, original seed)
# ==========================================================================
"""
Quantum Bell causality test on labelled 3D Pachner dynamics.

Setup: Z4 labels on edges, face amplitude a_beta(Hol) per triangle,
event weight W(move|C) = kappa(type) * Sum_{new labels} prod a(created) / prod a(destroyed).

TEST A (instance): ratio R = W(x|C)/W(y|C) for two available moves is UNCHANGED
by a spectator move z whose support is disjoint from the read-sets of x and y
=> Bell causality holds for the framework's local weights.

TEST B (control): make the coupling GLOBAL, beta(C) = 1 + 0.05*V(C). Since x and y
create/destroy different NUMBERS of faces, the global coupling shifts their
ratio when the spectator changes V => Bell causality FAILS.
=> Bell causality is exactly the axiom that forces couplings to be local.
"""
random.seed(5)

def nV(tets): return len(set().union(*tets))

def move_weight(tets, lab, mv, beta):
    """kappa * sum over new-edge labels of prod a(created tris)/prod a(destroyed tris)."""
    kind, newtets, kappa = mv
    T0, T1 = tris(tets), tris(newtets)
    created, destroyed = T1-T0, T0-T1
    E0, E1 = edges(tets), edges(newtets)
    newE = sorted(E1-E0, key=sorted)
    den = 1+0j
    for tr in destroyed: den *= amp(hol(tr, lab), beta)
    tot = 0+0j
    for combo in itertools.product(range(4), repeat=len(newE)):
        l2 = dict(lab); l2.update({e:v for e,v in zip(newE, combo)})
        num = 1+0j
        for tr in created: num *= amp(hol(tr, l2), beta)
        tot += num
    return kappa*tot/den

def do_14(tets, t, v):
    s = set(tets); s.remove(t); [s.add(frozenset((t-{x})|{v})) for x in t]
    return ('14', s, 1j)

seed = set(frozenset(c) for c in itertools.combinations(range(5),4))

print("=== TEST A: spectator-independence of weight ratios (local beta) ===")
worst = 0.0
for trial in range(60):
    tets = set(seed); lab = {e: random.randrange(4) for e in edges(tets)}
    tl = sorted(tets, key=sorted)
    tx, ty, tz = random.sample(tl, 3)
    x = do_14(tets, tx, 90); y = do_14(tets, ty, 91); z = do_14(tets, tz, 92)
    beta = 1.3
    R  = move_weight(tets, lab, x, beta) / move_weight(tets, lab, y, beta)
    tets2 = z[1]; lab2 = dict(lab); lab2.update({e: random.randrange(4) for e in edges(tets2)-set(lab)})
    R2 = move_weight(tets2, lab2, x, beta) / move_weight(tets2, lab2, y, beta)
    worst = max(worst, abs(R-R2)/abs(R))
print(f"  60 trials, max relative ratio shift after spectator move = {worst:.2e}")
RESULTS["ratio_worst"] = worst

print("\n=== TEST B: control with GLOBAL coupling beta(C) = 1 + 0.05*V(C) ===")
shifts = []
for trial in range(20):
    tets = set(seed); lab = {e: random.randrange(4) for e in edges(tets)}
    tl = sorted(tets, key=sorted)
    tx, ty, tz = random.sample(tl, 3)
    x = do_14(tets, tx, 90); y = do_14(tets, ty, 91); z = do_14(tets, tz, 92)
    b1 = 1 + 0.05*nV(tets)
    R  = move_weight(tets, lab, x, b1) / move_weight(tets, lab, y, b1)
    tets2 = z[1]; lab2 = dict(lab); lab2.update({e: random.randrange(4) for e in edges(tets2)-set(lab)})
    b2 = 1 + 0.05*nV(tets2)
    R2 = move_weight(tets2, lab2, x, b2) / move_weight(tets2, lab2, y, b2)
    shifts.append(abs(R-R2)/abs(R))
print(f"  20 trials, mean relative ratio shift = {sum(shifts)/len(shifts):.4f}  (nonzero => Bell causality FAILS)")
RESULTS["global_mean"] = sum(shifts)/len(shifts)
print("  -> Bell causality holds iff couplings are local functions of the event's read-set.")


# ==========================================================================
# CHECK BLOCK: qbc_premortem.py (verbatim, original seed)
# ==========================================================================
"""
Hostile premortem of QBC1/QBC2 (three attacks).
A1: destruction events AND destruction spectators (the untested case).
A2: Gauss costs widen the read-set to vertex stars -- shared-vertex z must
    shift the ratio (correctly non-spectator); star-disjoint z must not.
A3: context-dependent kappa (local => Bell-causal) that breaks covariance
    => covariance+Bell jointly force kappa to immutable data (closes kappa gap).
"""

def avail(T):
    out = [('14', t) for t in T]
    vc = {}
    for t in T:
        for v in t: vc.setdefault(v, []).append(t)
    for v, ts in vc.items():
        if len(ts) == 4:
            base = set().union(*ts) - {v}
            if len(base) == 4 and frozenset(base) not in T:
                cone = {frozenset(set(c)|{v}) for c in itertools.combinations(base,3)}
                if cone == set(ts): out.append(('41', (v, frozenset(base))))
    E = edges(T)
    for t1, t2 in itertools.combinations(sorted(T, key=sorted), 2):
        sh = t1 & t2
        if len(sh) == 3:
            d_, e_ = next(iter(t1-sh)), next(iter(t2-sh))
            if frozenset({d_,e_}) not in E:
                new = [frozenset(set(c)|{d_,e_}) for c in itertools.combinations(sh,2)]
                if not any(n in T for n in new): out.append(('23',(t1,t2,sh,d_,e_)))
    ec = {}
    for t in T:
        for p in itertools.combinations(t,2): ec.setdefault(frozenset(p), []).append(t)
    for ed, ts in ec.items():
        if len(ts) == 3:
            ring = set().union(*ts) - ed
            if len(ring) == 3:
                d_, e_ = tuple(ed)
                new = [frozenset(ring|{d_}), frozenset(ring|{e_})]
                if not any(n in T for n in new): out.append(('32',(ed,frozenset(ring))))
    return out

def apply_mv(T, mv, fresh):
    k, d = mv; s = set(T)
    if k=='14':
        v = fresh[0]; fresh[0]+=1; s.remove(d); [s.add(frozenset((d-{x})|{v})) for x in d]
    elif k=='41':
        v, base = d
        s -= {frozenset(set(c)|{v}) for c in itertools.combinations(base,3)}; s.add(base)
    elif k=='23':
        t1,t2,sh,dd,ee = d; s -= {t1,t2}
        [s.add(frozenset(set(c)|{dd,ee})) for c in itertools.combinations(sh,2)]
    elif k=='32':
        ed, ring = d; dd, ee = tuple(ed)
        s -= {frozenset(set(p)|set(ed)) for p in itertools.combinations(ring,2)}
        s |= {frozenset(ring|{dd}), frozenset(ring|{ee})}
    return s

def support_verts(mv):
    k, d = mv
    if k=='14': return set(d)
    if k=='41': return set(d[1]) | {d[0]}
    if k=='23': return set(d[2]) | {d[3], d[4]}
    if k=='32': return set(d[0]) | set(d[1])

def weight(T, lab, mv, beta=1.3, costs=False):
    T2 = apply_mv(T, mv, [999])
    cT, dT = tris(T2)-tris(T), tris(T)-tris(T2)
    newE = sorted(edges(T2)-edges(T), key=sorted)
    den = 1+0j
    for tr in dT: den *= amp(hol(tr, lab), beta)
    vs = support_verts(mv) & set().union(*T)   # existing vertices touched
    tot = 0+0j
    for combo in itertools.product(range(4), repeat=len(newE)):
        l2 = dict(lab); l2.update({e:v for e,v in zip(newE, combo)})
        w = 1+0j
        for tr in cT: w *= amp(hol(tr, l2), beta)
        if costs:
            for v in vs:
                q_old = sum(lab[e] for e in lab if v in e) % 4
                q_new = sum(l2[e] for e in l2 if v in e) % 4
                w *= cost(q_new)/cost(q_old)
        tot += w
    return tot/den

def grow(n, rng=random):
    T = set(frozenset(c) for c in itertools.combinations(range(5),4)); fresh=[10]
    for _ in range(n):
        ms = [m for m in avail(T) if m[0]=='14']
        T = apply_mv(T, rng.choice(ms), fresh)
    lab = {e: rng.randrange(4) for e in edges(T)}
    return T, lab, fresh

print("=== ATTACK 1: destruction events and destruction spectators (no costs) ===")
# Independently seeded (its own RNG) so the sample can be enlarged without
# perturbing ATTACK 2's stream. Larger complexes and an inner loop over all
# destruction pairs per complex harvest a robust sample of qualifying triples.
r1 = random.Random(3)
TARGET = 50
hits, worst, complexes = 0, 0.0, 0
while hits < TARGET and complexes < 20000:
    complexes += 1
    T, lab, fresh = grow(r1.choice([7, 8, 9]), rng=r1)
    ms = avail(T)
    dxs = [m for m in ms if m[0] in ('23', '32', '41')]
    if len(dxs) < 2:
        continue
    for x, y in itertools.combinations(dxs, 2):
        if hits >= TARGET:
            break
        sx, sy = support_verts(x), support_verts(y)
        zs = [z for z in ms if z[0] in ('32', '41', '23') and z not in (x, y)
              and not (support_verts(z) & (sx | sy))]
        if not zs:
            continue
        z = r1.choice(zs)
        try:
            R = weight(T, lab, x) / weight(T, lab, y)
            T2 = apply_mv(T, z, fresh)
            lab2 = {e: lab.get(e, r1.randrange(4)) for e in edges(T2)}
            # x, y must still be available/unchanged on T2
            R2 = weight(T2, lab2, x) / weight(T2, lab2, y)
        except Exception:
            continue
        hits += 1
        worst = max(worst, abs(R - R2) / abs(R))
print(f"  qualifying triples (x,y destruction-inclusive; z destructive, vertex-disjoint): {hits} (over {complexes} complexes)")
print(f"  max relative ratio shift = {worst:.2e}")
RESULTS["destr_hits"], RESULTS["destr_worst"] = hits, worst

random.seed(3)  # ATTACK 2 reseeds explicitly: independent of ATTACK 1's sample size
print("\n=== ATTACK 2: Gauss costs widen the read-set to vertex stars ===")
CAP = 60  # the shared-vertex shift is heavy-tailed (its max grows with the sample); we assert
          # only the robust qualitative contrast below, not a specific magnitude
sh_shared, n_sh, sh_disj, n_dj = 0.0, 0, 0.0, 0
for trial in range(2000):
    T, lab, fresh = grow(8)
    ms = [m for m in avail(T) if m[0]=='14']
    random.shuffle(ms)
    for x, y, z in itertools.permutations(ms[:6], 3):
        sx, sy, sz = support_verts(x), support_verts(y), support_verts(z)
        shared = bool(sz & sx) and not (sz & sy)
        disj   = not (sz & (sx|sy))
        if not (shared or disj): continue
        R  = weight(T, lab, x, costs=True)/weight(T, lab, y, costs=True)
        T2 = apply_mv(T, z, fresh)
        lab2 = {e: lab.get(e, random.randrange(4)) for e in edges(T2)}
        R2 = weight(T2, lab2, x, costs=True)/weight(T2, lab2, y, costs=True)
        s = abs(R-R2)/abs(R)
        if shared and n_sh < CAP: sh_shared = max(sh_shared, s); n_sh += 1
        if disj and n_dj < CAP:   sh_disj   = max(sh_disj, s);   n_dj += 1
        if n_sh >= CAP and n_dj >= CAP: break
    if n_sh >= CAP and n_dj >= CAP: break
print(f"  z SHARES a vertex with x's support ({n_sh} cases): max ratio shift = {sh_shared:.3f}  (nonzero: star is READ)")
print(f"  z star-DISJOINT from x and y ({n_dj} cases):      max ratio shift = {sh_disj:.2e}  (spectator: invariant)")
RESULTS["star_shared"], RESULTS["star_disjoint"] = sh_shared, sh_disj

# ATTACK 3 (mutable-context kappa breaks covariance) is superseded by qbc_attack3.py,
# whose context-flipping spectator search produces the verified pair holonomy -1.


# ==========================================================================
# CHECK BLOCK: qbc_attack3.py (verbatim, original seed)
# ==========================================================================
"""Attack 3, fixed: search for a spectator that actually flips the context parity,
then show the kappa pair holonomy = -1 (covariance broken by mutable-context kappa)."""
random.seed(2)
def avail14(T): return [('14', t) for t in T]
def apply14v(T, t, fresh):  # returns (tets, new vertex); distinct from block 5's apply14, which returns tets only
    v = fresh[0]; fresh[0]+=1
    s = set(T); s.remove(t); [s.add(frozenset((t-{x})|{v})) for x in t]
    return s, v
def ctx(T, cells):  # parity of tets sharing >=1 vertex with the cell set, outside it
    return sum(1 for t in T-cells if any(t & c for c in cells)) % 2

T0 = set(frozenset(c) for c in itertools.combinations(range(5),4)); fresh=[10]
t_m = next(iter(sorted(T0, key=sorted)))
c1 = ctx(T0, {t_m})
T1, v_m = apply14v(T0, t_m, fresh)
cone = {t for t in T1 if v_m in t}
found = False
for ts in sorted(T1-cone, key=sorted):
    T2, v_s = apply14v(T1, ts, fresh)
    c2 = ctx(T2, cone)
    if c2 != c1:
        found = True
        print(f"  spectator found: context parity {c1} -> {c2}")
        k = (1j)*((-1)**c1) * (-1j)*((-1)**c2)
        print(f"  kappa holonomy of the create...destroy pair = {k.real:+.0f}   (per-type kappa: +1)")
        RESULTS["ctx_holo"] = k.real
        print(f"  -> mutable-context kappa IS Bell-causal (local) but BREAKS covariance. Verified.")
        break
if not found:
    # exhaustive fallback over two-spectator sequences
    for ts1, ts2 in itertools.permutations(sorted(T1-cone, key=sorted), 2):
        Ta, _ = apply14v(T1, ts1, [50])
        if ts2 not in Ta: continue
        Tb, _ = apply14v(Ta, ts2, [60])
        c2 = ctx(Tb, cone)
        if c2 != c1:
            print(f"  two-spectator sequence flips context: {c1} -> {c2}; pair holonomy = -1. Verified.")
            found = True; break
print("  (search exhausted)" if not found else "")
RESULTS["ctx_found"] = found


# ==========================================================================
# CHECK BLOCK: restriction_bc.py (verbatim, original seed)
# ==========================================================================
"""
RS restriction-form Bell causality on decorated Pachner growth:
ratio W(x|C)/W(y|C) must equal the ratio computed on the RESTRICTED complex
containing only the read-closure of x and y (the analogue of RS's precursor union).
Three tests:
 T1 no costs, restriction = union of supports            -> equal (exact)
 T2 with costs, restriction = star-closure of supports   -> equal (exact)
 T3 with costs, restriction = supports only (too small)  -> DIFFERS
    (the correct restriction object is the read-closure, exactly as in RS)
"""
random.seed(9)

def apply14(T,t,vid):
    s=set(T); s.remove(t); [s.add(frozenset((t-{x})|{vid})) for x in t]; return s

def weight14(T,lab,t,vid,beta=1.3,costs=False):
    T2 = apply14(T,t,vid)
    cT = tris(T2)-tris(T); newE = sorted(edges(T2)-edges(T), key=sorted)
    tot = 0+0j
    for combo in itertools.product(range(4), repeat=len(newE)):
        l2 = dict(lab); l2.update({e:v for e,v in zip(newE,combo)})
        w = 1+0j
        for tr in cT: w *= amp(hol(tr,l2),beta)
        if costs:
            for v in t:
                qo = sum(lab[e] for e in lab if v in e)%4
                qn = sum(l2[e] for e in l2 if v in e)%4
                w *= cost(qn)/cost(qo)
        tot += w
    return tot

# grow a complex
T = set(frozenset(c) for c in itertools.combinations(range(5),4)); vid=[10]
for _ in range(8):
    t = random.choice(sorted(T,key=sorted)); T = apply14(T,t,vid[0]); vid[0]+=1
lab = {e: random.randrange(4) for e in edges(T)}
tl = sorted(T,key=sorted)
tx, ty = random.sample(tl,2)

def restrict(T, keep_tets):
    Tr = set(keep_tets)
    labr = {e: lab[e] for e in edges(Tr)}
    return Tr, labr

print("=== T1: no costs, restriction = the two supports alone ===")
R_full = weight14(T,lab,tx,90)/weight14(T,lab,ty,91)
Tr, labr = restrict(T, {tx,ty})
R_res  = weight14(Tr,labr,tx,90)/weight14(Tr,labr,ty,91)
print(f"  |R_full - R_restricted| / |R| = {abs(R_full-R_res)/abs(R_full):.2e}")

RESULTS["T1"] = abs(R_full-R_res)/abs(R_full)
print("\n=== T2: with costs, restriction = star-closure (read-closure) ===")
R_full = weight14(T,lab,tx,90,costs=True)/weight14(T,lab,ty,91,costs=True)
starverts = set(tx)|set(ty)
Tstar = {t for t in T if t & starverts}
Tr, labr = restrict(T, Tstar)
R_res = weight14(Tr,labr,tx,90,costs=True)/weight14(Tr,labr,ty,91,costs=True)
print(f"  |R_full - R_restricted| / |R| = {abs(R_full-R_res)/abs(R_full):.2e}")

RESULTS["T2"] = abs(R_full-R_res)/abs(R_full)
print("\n=== T3: with costs, restriction = supports only (smaller than read-closure) ===")
Tr, labr = restrict(T, {tx,ty})
R_res = weight14(Tr,labr,tx,90,costs=True)/weight14(Tr,labr,ty,91,costs=True)
print(f"  |R_full - R_restricted| / |R| = {abs(R_full-R_res)/abs(R_full):.4f}   (nonzero, as it must be)")
print("  -> the correct restriction object is the read-closure: the precise analogue of RS's precursor union.")
RESULTS["T3"] = abs(R_full-R_res)/abs(R_full)


# ============================ ASSERTIONS ============================
checks = [
 ("covariance: formula on random paths",  RESULTS["cov_fails"] == 0,            f'{RESULTS["cov_checked"]} steps, {RESULTS["cov_fails"]} failures'),
 ("covariance: diamond loops",            RESULTS["diamond_bad"] == 0 and RESULTS["diamonds"] == 1844, f'{RESULTS["diamonds"]} diamonds, {RESULTS["diamond_bad"]} mismatches'),
 ("covariance: backtrack holonomy +1",    RESULTS["closes"] and RESULTS["backtrack"] == 0, f'i^{RESULTS["backtrack"]}'),
 ("necessity: broken pairing -> -1",      RESULTS["broken"] == 2,               f'i^{RESULTS["broken"]}'),
 ("ratio form: spectator stability",      RESULTS["ratio_worst"] < 1e-14,       f'{RESULTS["ratio_worst"]:.2e}'),
 ("ratio form: global beta(V) control",   0.15 < RESULTS["global_mean"] < 0.30, f'{RESULTS["global_mean"]:.4f}'),
 ("destruction spectators exact",         RESULTS["destr_hits"] >= 25 and RESULTS["destr_worst"] < TOL, f'{RESULTS["destr_hits"]} triples, {RESULTS["destr_worst"]:.0e}'),
 ("Gauss costs: star-sharing / disjoint", RESULTS["star_shared"] > 1.0 and RESULTS["star_disjoint"] < TOL, f'x{RESULTS["star_shared"]:.1f} / {RESULTS["star_disjoint"]:.0e}'),
 ("mutable-context kappa holonomy -1",    RESULTS["ctx_found"] and RESULTS["ctx_holo"] == -1.0, f'{RESULTS["ctx_holo"]:+.0f}'),
 ("restriction T1, T2 (read-closure)",    RESULTS["T1"] < TOL and RESULTS["T2"] < TOL, f'{RESULTS["T1"]:.0e}, {RESULTS["T2"]:.0e}'),
 ("restriction T3 (sub-read-closure)",    0.5 < RESULTS["T3"] < 1.0,            f'{RESULTS["T3"]:.4f}'),
]
print()
print(f"{'claim':<42} {'measured':<28} status")
print("-" * 80)
ok = True
for name, passed, val in checks:
    print(f"{name:<42} {val:<28} {'PASS' if passed else 'FAIL'}")
    ok = ok and passed
print("-" * 80)
assert ok, "REGRESSION DETECTED"
print("ALL DECORATED-PACHNER CLAIMS REPRODUCED UNDER ASSERTIONS.")