"""
dsg_rideout_sorkin.py -- verification artifact for Section 6 of "Decorated
Sequential Growth: Bell Causality with a Nontrivial Histories Hilbert Space"
(Sandoz 2026). [paper: Consistent QSG (Paper III), realization sections; canonical, self-checking]

Model (Sec. 6): Rideout-Sorkin element growth over down-sets P; the new
element's links to max(P) carry decorations phi in Z4 with factor
a(phi) = exp(-beta d(phi)/2) i^phi; every element x carries a charge cost
c(q_x) = exp(-gamma d(q_x)), q_x = sum of incident link decorations, retired
and recreated as links attach; kappa = 1.

CHECKS (all assertions; script fails loudly on any regression):
 A. Covariance: 41 decorated 3-causets, 16 multi-path classes, zero weight
    discrepancy; incremental ledger weight == closed-form W for all histories.
 B. Interface sigma = (causet, charges): on the 4-element diamond, charge-
    preserving decoration shifts (derived from the raw ledger via
    charges_from_links) leave all 33 continuation weights unchanged.
 C. Operators: M_e are rank-1 (computed, not asserted in prose), a chained
    pair has commutator norm 1 with the reversed product vanishing, and
    sum_e M_e equals a transfer operator computed INDEPENDENTLY from
    closed-form weight ratios.
 D. Literal RS Bell causality (RS Eqn. 17): exact for decorated Bell pairs
    with DISTINCT precursor charges (3-chain parent, phi1 != phi2, isolated
    spectator); a stage-dependent coupling violates at the percent level.
"""
import itertools
import numpy as np
from z4core import d4, face_amp, charge_cost

BETA, GAMMA = 1.1, 0.7
print(f"parameters: beta = {BETA}, gamma = {GAMMA}, group = Z4")

# semantic aliases onto the shared core (single definition of amplitude/cost)
def a_fac(p, beta=BETA): return face_amp(p, beta)
def c_fac(q, gamma=GAMMA): return charge_cost(q, gamma)

def ideals(n, rel):
    """all down-closed subsets of {0..n-1} under relation rel (set of (i,j), i<j causally)."""
    out = []
    for r in range(n + 1):
        for S in itertools.combinations(range(n), r):
            S = set(S)
            if all(not ((i, j) in rel and j in S and i not in S)
                   for i in range(n) for j in range(n)):
                out.append(frozenset(S))
    return sorted(set(out), key=lambda s: (len(s), sorted(s)))

def maxelts(S, rel):
    return [x for x in S if not any((x, y) in rel for y in S)]

def charges_from_links(n, links):
    """charges recomputed from the raw ledger (the link decorations)."""
    ch = [0] * n
    for (i, j), p in links.items():
        ch[i] = (ch[i] + p) % 4
        ch[j] = (ch[j] + p) % 4
    return tuple(ch)

def W_closed(n, links, gamma=GAMMA, beta=BETA):
    """closed-form covariant weight: prod_links a(phi) * prod_elements c(q_x)."""
    ch = charges_from_links(n, links)
    w = 1 + 0j
    for p in links.values(): w *= a_fac(p, beta)
    for q in ch: w *= c_fac(q, gamma)
    return w

def grow(n, rel, links, charges, P, phis, gamma=GAMMA, beta=BETA):
    """add element n over ideal P with link decorations phis; incremental ledger weight."""
    rel2 = set(rel)
    for x in P: rel2.add((x, n))
    M = maxelts(P, rel)
    links2 = dict(links); ch = list(charges) + [0]
    w = 1 + 0j
    for m in M:
        phi = phis[m]
        links2[(m, n)] = phi
        w *= a_fac(phi, beta)
        w *= c_fac((charges[m] + phi) % 4, gamma) / c_fac(charges[m], gamma)
        ch[m] = (ch[m] + phi) % 4
        ch[n] = (ch[n] + phi) % 4
    w *= c_fac(ch[n], gamma)
    return frozenset(rel2), links2, tuple(ch), w

def all_histories(N):
    hist = [(frozenset(), {}, (0,), c_fac(0) + 0j)]
    for n in range(1, N):
        new = []
        for rel, links, ch, W in hist:
            for P in ideals(n, rel):
                M = maxelts(P, rel)
                for combo in itertools.product(range(4), repeat=len(M)):
                    r2, l2, c2, w = grow(n, rel, links, ch, P, dict(zip(M, combo)))
                    new.append((r2, l2, c2, W * w))
        hist = new
    return hist

def canon(n, rel, links, ch):
    best = None
    for perm in itertools.permutations(range(n)):
        r = frozenset((perm[i], perm[j]) for (i, j) in rel)
        l = frozenset(((perm[i], perm[j]), p) for (i, j), p in links.items())
        c = tuple(ch[perm.index(k)] for k in range(n))
        key = (tuple(sorted(r)), tuple(sorted(l)), c)
        if best is None or key < best: best = key
    return best

def sig(n, rel, ch):
    best = None
    for perm in itertools.permutations(range(n)):
        r = frozenset((perm[i], perm[j]) for (i, j) in rel)
        c = tuple(ch[perm.index(k)] for k in range(n))
        key = (tuple(sorted(r)), c)
        if best is None or key < best: best = key
    return best

# ============================ CHECK A ============================
print("\n=== CHECK A: covariance + closed-form/ledger agreement (stage 3) ===")
from collections import defaultdict
H3 = all_histories(3)
ledger_vs_closed = max(abs(W - W_closed(3, links)) for _, links, _, W in H3)
groups = defaultdict(list)
for rel, links, ch, W in H3:
    assert ch == charges_from_links(3, links)          # bookkeeping == raw ledger
    groups[canon(3, rel, links, ch)].append(W)
multi = sum(1 for Ws in groups.values() if len(Ws) > 1)
bad = sum(1 for Ws in groups.values() if max(abs(w - Ws[0]) for w in Ws) > 1e-12)
print(f"  labelled decorated histories: {len(H3)}; canonical classes: {len(groups)}; multi-path: {multi}; violations: {bad}")
print(f"  max |W_ledger - W_closed| over all histories: {ledger_vs_closed:.2e}")
assert len(H3) == 61 and len(groups) == 41 and multi == 16 and bad == 0
assert ledger_vs_closed < 1e-12

# ============================ CHECK B ============================
print("\n=== CHECK B: interface on the 4-element diamond (charges from raw ledger) ===")
relD = frozenset({(0, 1), (0, 2), (1, 3), (2, 3), (0, 3)})
def diamond(a, b, c, e):
    links = {(0, 1): a, (0, 2): b, (1, 3): c, (2, 3): e}
    return links, charges_from_links(4, links)
a, b, c, e, delta = 1, 0, 2, 3, 1
links1, ch1 = diamond(a, b, c, e)
links2, ch2 = diamond((a + delta) % 4, (b - delta) % 4, (c - delta) % 4, (e + delta) % 4)
assert ch1 == ch2 and links1 != links2
# decoration-distinct as HISTORIES, not merely as dicts: canon already quotients by
# the diamond automorphisms (incl. the 1<->2 swap), so this rules out the two
# configurations being permutation-equivalent. Survives any change of a,b,c,e,delta.
assert canon(4, relD, links1, ch1) != canon(4, relD, links2, ch2)
# J-distinctness too: not related by global decoration negation phi -> -phi either.
neg1 = {k: (-p) % 4 for k, p in links1.items()}
neg2 = {k: (-p) % 4 for k, p in links2.items()}
assert canon(4, relD, links1, ch1) != canon(4, relD, neg2, charges_from_links(4, neg2))
assert canon(4, relD, neg1, charges_from_links(4, neg1)) != canon(4, relD, links2, ch2)
worst, ncont = 0.0, 0
for P in ideals(4, relD):
    M = maxelts(P, relD)
    for combo in itertools.product(range(4), repeat=len(M)):
        _, _, _, w1 = grow(4, relD, links1, ch1, P, dict(zip(M, combo)))
        _, _, _, w2 = grow(4, relD, links2, ch2, P, dict(zip(M, combo)))
        worst = max(worst, abs(w1 - w2)); ncont += 1
print(f"  charge-preserving shift delta={delta} around the cycle; continuations: {ncont}; max |w1-w2| = {worst:.2e}")
assert ncont == 33 and worst < 1e-12

# ============================ CHECK C ============================
print("\n=== CHECK C: singular non-commuting M_e; sum vs INDEPENDENT transfer ===")
H1 = [(frozenset(), {}, (0,), c_fac(0) + 0j)]
H2 = all_histories(2)
S1 = sorted({sig(1, r, c) for r, _, c, _ in H1})
S2 = sorted({sig(2, r, c) for r, _, c, _ in H2})
S3 = sorted({sig(3, r, c) for r, _, c, _ in H3})
print(f"  charge sectors |Sigma_1|,|Sigma_2|,|Sigma_3| = {len(S1)},{len(S2)},{len(S3)}")
assert (len(S1), len(S2), len(S3)) == (1, 5, 41)
i2 = {s: k for k, s in enumerate(S2)}; i3 = {s: k for k, s in enumerate(S3)}
reps2 = {}
for r, l, c, W in H2: reps2.setdefault(sig(2, r, c), (r, l, c))
Ms23, T_sum = [], np.zeros((len(S3), len(S2)), complex)
T_ind = np.zeros((len(S3), len(S2)), complex)
for s, (r, l, c) in reps2.items():
    for P in ideals(2, r):
        M = maxelts(P, r)
        for combo in itertools.product(range(4), repeat=len(M)):
            r3, l3, c3, w = grow(2, r, l, c, P, dict(zip(M, combo)))
            Me = np.zeros((len(S3), len(S2)), complex)
            Me[i3[sig(3, r3, c3)], i2[s]] = w
            assert np.linalg.matrix_rank(Me) == 1          # singular: computed, not asserted in prose
            Ms23.append(Me); T_sum += Me
            T_ind[i3[sig(3, r3, c3)], i2[s]] += W_closed(3, l3) / W_closed(2, l)   # independent path
sum_vs_indep = np.abs(T_sum - T_ind).max()
print(f"  ||sum_e M_e - T_independent||_max = {sum_vs_indep:.2e}   (closed-form ratios vs ledger increments)")
assert sum_vs_indep < 1e-12
# chained commutator: A = stage-1 chain creation with phi=0; B selected BY SECTOR
rel1, ch1g = frozenset(), (0,)
r2A, l2A, c2A, wA = grow(1, rel1, {}, ch1g, frozenset({0}), {0: 0})
rowA = i2[sig(2, r2A, c2A)]
Bm = next(M for M in Ms23 if np.nonzero(M)[1].size and np.nonzero(M)[1][0] == rowA)
d = len(S1) + len(S2) + len(S3)
A = np.zeros((d, d), complex); A[len(S1) + rowA, 0] = wA
B = np.zeros((d, d), complex)
rB, cB = np.nonzero(Bm); B[len(S1) + len(S2) + rB[0], len(S1) + cB[0]] = Bm[rB[0], cB[0]]
commnorm = np.abs(B @ A - A @ B).max()
print(f"  chained pair: ||[B,A]|| = {commnorm:.4f}, AB = {np.abs(A @ B).max():.1e}, BA = {np.abs(B @ A).max():.4f}")
assert abs(commnorm - 1.0) < 1e-12 and np.abs(A @ B).max() < 1e-12

# ============================ CHECK D ============================
print("\n=== CHECK D: literal RS Eqn. 17, DISTINCT precursor charges; control ===")
def trans_weight(n, rel, links, P, gamma=GAMMA):
    ch = charges_from_links(n, links)                    # charges from raw ledger
    M = maxelts(P, rel); tot = 0 + 0j
    for combo in itertools.product(range(4), repeat=len(M)):
        _, _, _, w = grow(n, rel, links, ch, P, dict(zip(M, combo)), gamma=gamma)
        tot += w
    return tot
worstD, worstC, cases = 0.0, 0.0, 0
# NB: precursor q=2 is gamma-transparent -- d(q+phi)+d(phi)=2 for ALL phi, so the
#     summed transition weight collapses to Sum_phi a(phi)=1-e^{-beta}, independent
#     of gamma, and the stage-dependent control is dead there (it is NOT the single
#     vertex's own cost that matters but the telescoping sum). Sample q in {0,1,3}.
for p1, p2 in itertools.permutations(range(4), 2):       # 3-chain decorations, phi1 != phi2
    rel4 = frozenset({(0, 1), (1, 2), (0, 2)})           # 3-chain + isolated spectator 3
    links4 = {(0, 1): p1, (1, 2): p2}
    rel3, links3 = rel4, links4                          # spectator removed: same data, n=3
    assert all(3 not in pr for pr in rel4) and all(3 not in pr for pr in links4)  # spectator 3 truly isolated
    for Pa, Pb in [(frozenset({0, 1, 2}), frozenset({0})), (frozenset({0, 1, 2}), frozenset())]:
        r4 = trans_weight(4, rel4, links4, Pa) / trans_weight(4, rel4, links4, Pb)
        r3 = trans_weight(3, rel3, links3, Pa) / trans_weight(3, rel3, links3, Pb)
        worstD = max(worstD, abs(r4 - r3)); cases += 1
        g4, g3 = GAMMA * (1 + 0.1 * 4), GAMMA * (1 + 0.1 * 3)     # stage-dependent control
        r4c = trans_weight(4, rel4, links4, Pa, gamma=g4) / trans_weight(4, rel4, links4, Pb, gamma=g4)
        r3c = trans_weight(3, rel3, links3, Pa, gamma=g3) / trans_weight(3, rel3, links3, Pb, gamma=g3)
        worstC = max(worstC, abs(r4c - r3c) / abs(r4c))
print(f"  {cases} Bell pairs (precursor maxima charges q2 = phi2 vs q0 = phi1, phi1 != phi2; spectator removed)")
print(f"  max |A_n/A'_n - A_m/A'_m| = {worstD:.2e}   (RS Eqn. 17, exact)")
print(f"  stage-dependent-coupling control: max relative violation = {worstC:.4f}")
assert worstD < 1e-12 and worstC > 0.005

print("\nALL CHECKS PASSED: A (61/41/16/0, ledger=closed-form), B (33, exact),")
print("C (sectors 1/5/41, rank-1, commutator 1, sum=independent T), D (Eqn. 17 exact, control fires).")
