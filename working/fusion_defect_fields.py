"""
fusion_defect_fields.py -- Defect fields on the growth light cone: exact
screening (hardened), free superposition, and the informationally flat
fixed point.

Narrowing-programme experiment 4 (after fusion_growth_lightcone.py, whose
engine and growth log this script LOADS AT RUNTIME -- deliberate exception
to the copy-everything convention; the two scripts form one experimental
unit on the same log).

Questions: (a) harden the exact-screening discovery (pointed control, second
burial site, two simultaneous fields); (b) first defect-field dynamics: do
buried defects interact / do their correlations define an emergent distance?

FINDINGS (all machine-verified, exact):
  1. THE FIXED POINT IS INFORMATIONALLY FLAT.  The connected correlator
     C(e,f) of the fixed-point measure vanishes EXACTLY (1e-12) for every
     pair of distinct edge classes -- zero correlation length -- except
     parallel classes (isotopic curves: 12/12', 23/23'), which are
     PERFECTLY correlated: C = p(1-p) with p = phi^2/D^2 uniform, and
     mu(labels differ) = 0.  Correlation = isotopy identity, never distance:
     the correlation metric of the exact fixed point is degenerate.
  2. SCREENING HARDENED.  Exact one-point screening of buried potentials
     holds at Vec_Z2 (pointed control) and at a second burial site
     ((1,5), consumed by the far flip) -- and the smearing weights are
     GOLDEN {0, 1/phi^2, 1/phi, 1} at Fibonacci vs DETERMINISTIC {0, 1}
     at Z2: smearing is a d > 1 quantum effect.  Second-site influence is a
     function of exactly that flip's five output edges (sharp cone).
  3. FREE SUPERPOSITION.  Two buried fields compose EXACTLY
     multiplicatively: v'(both) = (1 + eps1 f1)(1 + eps2 f2) v (resid
     ~1e-16); one-point screening persists with both fields on.
  4. NO INTERACTION.  Cov_mu(f1, f2) = 0 exactly, and cross-cone connected
     deviations vanish exactly: buried defect fields on disjoint cones are
     free AND uncorrelated -- even though the two cones contain a
     perfectly-correlated parallel pair (12 in one, 12' in the other), the
     smearing functions are built so that the channel closes.

VERDICT for the geometry fork: at the exact fixed point with buried
defects, space is informationally flat -- zero correlation length, free
non-interacting defects; ALL metric information resides in the causal-cone
combinatorics of the log.  Emergent distance therefore cannot come from
this level; it requires unburied (boundary) potentials, overlapping cones,
or departures from the fixed point held open over many events -- that is
the precise, machine-certified location of the remaining geometry problem.

numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import os
import itertools
import numpy as np

_here = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(_here, "fusion_growth_lightcone.py")).read()
exec(_src.split("EPS = 0.2")[0])          # engine + FibCat + log builders

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-64s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


class Z2Cat:
    name = "Vec_Z2"
    labels = (0, 1)
    d = (1.0, 1.0)
    D2 = 2.0

    @staticmethod
    def adm(a, b, c):
        return (a ^ b ^ c) == 0

    @classmethod
    def sixj(cls, e):
        if not (cls.adm(e[0], e[1], e[3]) and cls.adm(e[0], e[2], e[4])
                and cls.adm(e[1], e[2], e[5]) and cls.adm(e[3], e[4], e[5])):
            return 0.0
        return 1.0


def run(cat, sites):
    """Grow the 5-stage log with diagonal potentials applied at stage 2.
    Returns (complexes, unperturbed states, perturbed final state)."""
    cxs = [build(n) for n in range(6)]
    Ts, states = [], []
    zv = z_vector(cxs[0], cat)
    states.append(np.array([zv[s] for s in adm_labelings(cxs[0], cat)]))
    for t in range(5):
        T, _, _ = transfer_matrix(cxs[t], cxs[t + 1], cat)
        Ts.append(T)
        zv = z_vector(cxs[t + 1], cat)
        states.append(np.array([zv[s]
                                for s in adm_labelings(cxs[t + 1], cat)]))
    D = np.eye(len(states[2]))
    for (pa, pb), eps in sites:
        D = D @ potential(cxs[2], cat, root_by_pair(cxs[2], pa, pb), eps)
    return cxs, states, Ts[4] @ Ts[3] @ Ts[2] @ (D @ states[2])


def measure(cat, S, v):
    mw = np.array([np.prod([cat.d[l] for l in sig]) for sig in S])
    mu = mw * np.asarray(v) ** 2
    return mu / mu.sum()


def onept(S, mu, n):
    return np.array([sum(m for s, m in zip(S, mu) if s[i] == 1)
                     for i in range(n)])


def conn(S, mu, i, j):
    Ei = sum(m for s, m in zip(S, mu) if s[i] == 1)
    Ej = sum(m for s, m in zip(S, mu) if s[j] == 1)
    return sum(m for s, m in zip(S, mu) if s[i] == 1 and s[j] == 1) - Ei * Ej


# -- 1. the fixed point is informationally flat --------------------------------

cxs, states, _ = run(FIB, [])
S5 = adm_labelings(cxs[5], FIB)
b5 = boundary_interface(cxs[5])
n = len(b5)
v5 = states[5]
mu0 = measure(FIB, S5, v5)
E0 = onept(S5, mu0, n)
p = PHI ** 2 / FIB.D2
check("1a fixed-point one-point functions uniform: p = phi^2/D^2",
      np.max(np.abs(E0 - p)) < 1e-12, "p = %.9f" % p)

pairs_by_vp = {}
for i, r in enumerate(b5):
    pairs_by_vp.setdefault(tuple(sorted(r[1])), []).append(i)
parallel = [tuple(v) for v in pairs_by_vp.values() if len(v) == 2]
worst_far, worst_par, worst_neq = 0.0, np.inf, 0.0
par_set = {frozenset(t) for t in parallel}
for i in range(n):
    for j in range(i + 1, n):
        c = conn(S5, mu0, i, j)
        if frozenset((i, j)) in par_set:
            worst_par = min(worst_par, c)
            neq = sum(m for s, m in zip(S5, mu0) if s[i] != s[j])
            worst_neq = max(worst_neq, neq)
        else:
            worst_far = max(worst_far, abs(c))
check("1b ZERO CORRELATION LENGTH: connected C = 0 exactly for all "
      "distinct-class pairs", worst_far < 1e-12, "max %.1e" % worst_far)
check("1c parallel classes (isotopic curves: %d pairs) PERFECTLY "
      "correlated: C = p(1-p), mu(differ) = 0" % len(parallel),
      abs(worst_par - p * (1 - p)) < 1e-12 and worst_neq < 1e-12,
      "C = %.6f = %.6f" % (worst_par, p * (1 - p)))

# -- 2. screening hardened -----------------------------------------------------

cxsz, statesz, vpz = run(Z2Cat, [((0, 4), 0.2)])
S5z = adm_labelings(cxsz[5], Z2Cat)
muz0 = measure(Z2Cat, S5z, statesz[5])
muz1 = measure(Z2Cat, S5z, vpz)
nz = len(boundary_interface(cxsz[5]))
devz = np.max(np.abs(onept(S5z, muz1, nz) - onept(S5z, muz0, nz)))
fz = sorted(set(np.round([(vpz[i] / statesz[5][i] - 1) / 0.2
                          for i in range(len(vpz))
                          if abs(statesz[5][i]) > 1e-12], 9)))
check("2a Z2 control: exact one-point screening after burial",
      devz < 1e-12, "max dev %.1e" % devz)
check("2b Z2 smearing weights DETERMINISTIC {0, 1} (golden smearing is a "
      "d > 1 quantum effect)", fz == [0.0, 1.0], "f %s" % fz)

_, _, vp2 = run(FIB, [((1, 5), 0.2)])
mu2 = measure(FIB, S5, vp2)
dev2 = np.max(np.abs(onept(S5, mu2, n) - E0))
r2 = np.array([vp2[i] / v5[i] if abs(v5[i]) > 1e-12 else np.nan
               for i in range(len(v5))])
m2 = ~np.isnan(r2)
f2vals = sorted(set(np.round((r2[m2] - 1) / 0.2, 9)))
check("2c second site (1,5): exact screening, GOLDEN weights again",
      dev2 < 1e-12
      and max(abs(a - b) for a, b in
              zip(f2vals, sorted([0.0, PHI ** -2, PHI ** -1, 1.0]))) < 1e-9,
      "dev %.1e f %s" % (dev2, [round(x, 4) for x in f2vals]))

# cone of the far flip: {12(old), 13, 23'(tet 4), 25, 35}
cone4_roots = [
    min((r for r in b5 if tuple(sorted(r[1])) == (1, 2) and r[0] != 5),
        key=lambda r: r[0]),
    root_by_pair(cxs[5], 1, 3),
    root_by_pair(cxs[5], 2, 3, tet_index=4),
    root_by_pair(cxs[5], 2, 5),
    root_by_pair(cxs[5], 3, 5)]
cone4 = [b5.index(r) for r in cone4_roots]


def is_function_of(idxs, ratios, mask):
    m = {}
    for s, ri, ok in zip(S5, ratios, mask):
        if not ok:
            continue
        k = tuple(s[i] for i in idxs)
        if k in m and abs(m[k] - ri) > 1e-10:
            return False
        m[k] = ri
    return True


smaller = any(is_function_of(list(sub), r2, m2)
              for k in range(1, 5)
              for sub in itertools.combinations(cone4, k))
check("2d second-site influence = function of EXACTLY the far flip's five "
      "output edges (sharp cone)",
      is_function_of(cone4, r2, m2) and not smaller)

# -- 3. free superposition -----------------------------------------------------

_, _, vp1 = run(FIB, [((0, 4), 0.2)])
_, _, vp2b = run(FIB, [((1, 5), 0.15)])
_, _, vpB = run(FIB, [((0, 4), 0.2), ((1, 5), 0.15)])
mres = np.max(np.abs(vpB * v5 - vp1 * vp2b)) / np.max(np.abs(vpB * v5))
check("3a two buried fields compose EXACTLY multiplicatively "
      "(free-field superposition)", mres < 1e-12, "resid %.1e" % mres)
muB = measure(FIB, S5, vpB)
devB = np.max(np.abs(onept(S5, muB, n) - E0))
check("3b one-point screening persists with BOTH fields on",
      devB < 1e-12, "max dev %.1e" % devB)

# -- 4. no interaction ---------------------------------------------------------

f1 = np.array([(vp1[i] / v5[i] - 1) / 0.2 if abs(v5[i]) > 1e-12 else 0.0
               for i in range(len(v5))])
f2b = np.array([(vp2b[i] / v5[i] - 1) / 0.15 if abs(v5[i]) > 1e-12 else 0.0
                for i in range(len(v5))])
cov = float((mu0 * (f1 - mu0 @ f1) * (f2b - mu0 @ f2b)).sum())
check("4a Cov_mu(f1, f2) = 0 EXACTLY: buried defect fields are "
      "uncorrelated under the base measure", abs(cov) < 1e-12,
      "cov %.1e" % cov)
i01 = b5.index(root_by_pair(cxs[5], 0, 1))
i13 = b5.index(root_by_pair(cxs[5], 1, 3))
cross = abs(conn(S5, muB, i01, i13) - conn(S5, mu0, i01, i13))
check("4b cross-cone connected deviations vanish exactly (exemplar "
      "(01, 13)): NO INTERACTION between disjoint-cone defects",
      cross < 1e-12, "%.1e" % cross)

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("DEFECT-FIELD VERDICT: the exact fixed point is informationally FLAT")
print("  (zero correlation length; correlation = isotopy identity only),")
print("  buried potentials are exactly screened at Fibonacci AND Z2 (with")
print("  golden vs deterministic smearing -- smearing is quantum), and")
print("  buried defect fields superpose freely and do not interact.")
print("  Consequence for the geometry fork: emergent distance CANNOT come")
print("  from buried defects at the exact fixed point; it requires boundary")
print("  potentials, overlapping cones, or sustained departure from the")
print("  fixed point.  The geometry problem is now precisely located.")
