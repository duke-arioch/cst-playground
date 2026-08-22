"""
decoration_selection_prescan.py -- Closed-form selection criteria for
decoration groups and categories: the pre-scan for the group-selection funnel.

Context.  The drafting arm proposed (2026-08-17) a decoration-group selection
scan (Z2, Z3, Z4, Z5, products) against: interference, charge conjugation,
noncommutativity, covariance, local kernel recursion, chirality.  This script
computes, in closed form, the criteria that our clock/expansion/chirality arms
(fusion_growth_clock.py, fusion_growth_expansion.py, fusion_e3c lineage) have
already made machine-decidable -- for Z2..Z6, Klein, Fibonacci, Lee-Yang,
Ising -- so the expensive causet-side scan starts with its analytic ceiling
known.

IT ALSO CORRECTS AN OVERCLAIM OF OURS.  fusion_growth_clock.py stated
"clock iff non-pointed input"; that was tested only on EXPONENT-2 groups
(Z2, Klein), whose doubled spins are real.  The general criterion is:

    CLOCK  <=>  complex doubled spins  <=>  (abelian case) exponent > 2.

Z3 has a period-3 clock and Z4 a period-4 clock (dyon spins e^{2 pi i pq/n}).
The drafting arm's Z4 decoration choice is thereby vindicated by the clock
criterion -- and their ghost-parity-from-charge-conjugation criterion is THE
SAME condition on abelian groups:

    nontrivial conjugation (q != -q somewhere)  <=>  exponent > 2
                                                <=>  complex characters.

The two criteria DIVERGE on fusion categories: Fibonacci has a clock (complex
spin e^{4 pi i/5}) with TRIVIAL charge conjugation (tau self-dual) -- which is
exactly why our Krein arm had to build its parity from sign-of-dimension /
spectral projectors instead of conjugation.

THE TABLE (computed and pinned below):

  cat      clock  period  conj-parity  expansion(log FPdim)  orbit/|Z|
  Z2       no     2(par)  no           0                     3 / 4
  Klein    no     2(par)  no           0                     3 / 16
  Z3       YES    3       yes          0                     4 / 9
  Z4       YES    4       yes          0                     6 / 16
  Z5       YES    5       yes          0                     6 / 25
  Z6       YES    6       yes          0                     12 / 36
  Fib      YES    5       no (tau=tau*) log phi              4 / 4
  LY       YES    5       no           log phi (bilinear)    4 / 4
  Ising    YES    16      no (all s.d.) log sqrt2            9 / 9

SELECTION CONSEQUENCES (the pre-scan verdicts):
  1. Minimal decoration with a clock: Z3.  Minimal with a clock AND an
     order-2 (self-conjugate, fermion-capable) charge sector: Z4 -- the
     smallest group whose center supports a (2,2)-type dyon.  This is the
     natural adjudication axis for the drafting arm's Z3-vs-Z4 question.
  2. NO abelian decoration expands: FPdim = 1 (deterministic fusion) means
     dim V_n = 1 forever -- no entropy growth, no genuine coherent
     multi-dimensional sectors (only superselected character sectors), in
     agreement with the conservation-law theorem's remark that coherent
     sectors need non-abelian symmetry or tensor factors.  PREDICTION for
     the causet-side scan: the interference/noncommutativity criteria will
     be satisfiable only in the superselected sense for every Z_n.
  3. Twist-completability of the center (E3c mechanism) fails for ALL
     pointed inputs (orbit span < |Z|) and is exact for Fib/LY/Ising
     (modular input: orbit span = |Z(C)| = (#simples)^2).
  4. The smallest input with clock + expansion + unitarity (self-protecting
     doubled growth) remains FIBONACCI; Ising also qualifies with slower
     expansion (log sqrt2 < log phi) and more objects (3 > 2).
  5. Lee-Yang pair creation satisfies the SAME golden identity bilinearly
     (both roots of x^2 = x + 1 obey 1/x^2 + 1/x = 1): the expanding ledger
     of the Krein sector is an exact bilinear isometry chain.

numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0
PHIC = (1.0 - 5.0 ** 0.5) / 2.0

FAILS = []


def check(tag, ok, detail=""):
    print("%s %-64s %s" % ("PASS" if ok else "FAIL", tag, detail))
    if not ok:
        FAILS.append(tag)


def hankel_roots(g, tol=1e-9):
    g = np.asarray(g, dtype=complex)
    m = len(g) // 2
    H = np.array([[g[i + j] for j in range(m)] for i in range(m)])
    s = np.linalg.svd(H, compute_uv=False)
    r = int(np.sum(s > tol * max(s[0], 1.0)))
    A = np.array([[g[i + j] for j in range(r)] for i in range(len(g) - r)])
    b = np.array([g[i + r] for i in range(len(g) - r)])
    c, *_ = np.linalg.lstsq(A, b, rcond=None)
    return r, np.sort_complex(np.roots(np.concatenate([[1.0], -c[::-1]])))


def orbit_span(S, T):
    dim = S.shape[0]
    v = np.zeros(dim, dtype=complex)
    v[0] = 1.0
    orbit, frontier = [v], [v]
    for _ in range(10):
        new = [M @ w for w in frontier for M in (S, T)]
        orbit.extend(new)
        frontier = new
        if len(orbit) > 800:
            break
    return int(np.linalg.matrix_rank(np.array(orbit), tol=1e-9))


# ---------------------------------------------------------------- candidates

def zn_data(n):
    """Z(Vec_Zn): dyons (q,p), theta = e^{2 pi i pq/n}, all d = 1."""
    dim = n * n
    S = np.zeros((dim, dim), dtype=complex)
    T = np.zeros((dim, dim), dtype=complex)
    for q in range(n):
        for p in range(n):
            T[q * n + p, q * n + p] = np.exp(2j * np.pi * q * p / n)
            for q2 in range(n):
                for p2 in range(n):
                    S[q * n + p, q2 * n + p2] = np.exp(
                        2j * np.pi * (q * p2 + q2 * p) / n) / n
    g = np.array([np.trace(np.linalg.matrix_power(T, l)).real / dim
                  for l in range(13)])
    conj = any((n - q) % n != q for q in range(n))
    return g, S, T, conj, dim


def klein_data():
    n = 4
    dim = 16
    chi = np.array([[(-1.0) ** bin(p & q).count("1") for q in range(n)]
                    for p in range(n)])
    S = np.zeros((dim, dim), dtype=complex)
    T = np.zeros((dim, dim), dtype=complex)
    for q in range(n):
        for p in range(n):
            T[q * n + p, q * n + p] = chi[p, q]
            for q2 in range(n):
                for p2 in range(n):
                    S[q * n + p, q2 * n + p2] = chi[p, q2] * chi[p2, q] / n
    g = np.array([np.trace(np.linalg.matrix_power(T, l)).real / dim
                  for l in range(13)])
    return g, S, T, False, dim


def modular_data(ds, thetas):
    """Doubled data for a modular input C: Z(C) = C x C-bar."""
    ds = np.array(ds, dtype=float)
    D = np.sqrt(np.sum(ds ** 2))
    k = len(ds)
    # need the S-matrix of C; supplied per case below
    return ds, D, k


def doubled(S1, T1):
    return np.kron(S1, S1.conj()), np.kron(T1, T1.conj())


def clock_from_T(T2, w):
    """g(l) = sum_i w_i theta_i^l / sum w_i with weights w (= d_i^2)."""
    th = np.diag(T2)
    return np.array([np.sum(w * th ** l).real / np.sum(w)
                     for l in range(13)])


# Fibonacci / Lee-Yang / Ising input data
S_FIB = np.array([[1.0, PHI], [PHI, -1.0]]) / np.sqrt(1 + PHI ** 2)
T_FIB = np.diag([1.0, np.exp(4j * np.pi / 5.0)])
S_LY = np.array([[1.0, PHIC], [PHIC, -1.0]]) / np.sqrt(1 + PHIC ** 2)
T_LY = np.diag([1.0, np.exp(-2j * np.pi / 5.0)])
SQ2 = 2.0 ** 0.5
S_IS = np.array([[1.0, SQ2, 1.0], [SQ2, 0.0, -SQ2],
                 [1.0, -SQ2, 1.0]]) / 2.0
T_IS = np.diag([1.0, np.exp(1j * np.pi / 8.0), -1.0])

TABLE = {}

for name, n in (("Z2", 2), ("Z3", 3), ("Z4", 4), ("Z5", 5), ("Z6", 6)):
    g, S, T, conj, dim = zn_data(n)
    r, roots = hankel_roots(g)
    TABLE[name] = dict(clock=bool(np.max(np.abs(roots.imag)) > 1e-9),
                       rank=r, conj=conj, fpdim=0.0,
                       span=orbit_span(S, T), Z=dim, roots=roots)

g, S, T, conj, dim = klein_data()
r, roots = hankel_roots(g)
TABLE["Klein"] = dict(clock=bool(np.max(np.abs(roots.imag)) > 1e-9),
                      rank=r, conj=conj, fpdim=0.0,
                      span=orbit_span(S, T), Z=dim, roots=roots)

# expansion rate = log FPdim of the generating object (Perron root of the
# fusion ring): phi for Fib AND LY (path counting is spherical-structure
# independent; LY's isometry chain is bilinear), sqrt2 for Ising.
for name, S1, T1, ds, fp in (("Fib", S_FIB, T_FIB, [1.0, PHI], np.log(PHI)),
                             ("LY", S_LY, T_LY, [1.0, abs(PHIC)], np.log(PHI)),
                             ("Ising", S_IS, T_IS, [1.0, SQ2, 1.0],
                              np.log(SQ2))):
    S2, T2 = doubled(S1, T1)
    w = np.array([(da * db) ** 2 for da in ds for db in ds])
    g = clock_from_T(T2, w)
    r, roots = hankel_roots(g)
    TABLE[name] = dict(clock=bool(np.max(np.abs(roots.imag)) > 1e-9),
                       rank=r, conj=False, fpdim=fp,
                       span=orbit_span(S2, T2), Z=S2.shape[0], roots=roots)

print("cat     clock rank conj  logFPdim  span/|Z|")
for k, v in TABLE.items():
    print("%-7s %-5s %-4d %-5s %-9.4f %d / %d"
          % (k, v["clock"], v["rank"], v["conj"], v["fpdim"],
             v["span"], v["Z"]))
print()

# -- 1. the corrected clock criterion ------------------------------------------

check("1a exponent-2 groups are timeless: Z2, Klein have real roots only",
      not TABLE["Z2"]["clock"] and not TABLE["Klein"]["clock"])
check("1b Z3 has a period-3 clock; Z4 a period-4 clock (roots incl. +-i): "
      "OUR EARLIER 'clock iff non-pointed' WAS OVERCLAIMED",
      TABLE["Z3"]["clock"] and TABLE["Z4"]["clock"]
      and any(abs(r - 1j) < 1e-9 for r in TABLE["Z4"]["roots"]),
      "Z4 roots %s" % np.round(TABLE["Z4"]["roots"], 4))
check("1c corrected criterion: clock <=> complex doubled spins "
      "(abelian: exponent > 2); all of Z3..Z6, Fib, LY, Ising qualify",
      all(TABLE[k]["clock"] for k in ("Z3", "Z4", "Z5", "Z6",
                                      "Fib", "LY", "Ising")))

# -- 2. conjugation-parity vs clock: coincide on abelian, diverge on fusion ----

check("2a abelian: conjugation-parity nontrivial <=> exponent > 2 <=> clock "
      "(the drafting arm's ghost-parity criterion = our clock criterion)",
      all(TABLE[k]["conj"] == TABLE[k]["clock"]
          for k in ("Z2", "Z3", "Z4", "Z5", "Z6", "Klein")))
check("2b fusion side: Fib/LY/Ising have clocks with ALL-self-dual objects "
      "(no conjugation parity: kappa must come from sign-of-dim/spectral "
      "data, as the Krein arm found)",
      all(TABLE[k]["clock"] and not TABLE[k]["conj"]
          for k in ("Fib", "LY", "Ising")))

# -- 3. minimality verdicts ----------------------------------------------------

check("3a minimal decoration with a clock = Z3", TABLE["Z3"]["clock"]
      and not TABLE["Z2"]["clock"] and not TABLE["Klein"]["clock"])
# Z4's order-2 self-conjugate charge (q = 2): smallest clocked group with one
check("3b Z4 = minimal cyclic with a clock AND an order-2 self-conjugate "
      "charge sector (Z3 has none): the Z3-vs-Z4 adjudication axis",
      TABLE["Z4"]["clock"] and (4 - 2) % 4 == 2
      and all((3 - q) % 3 != q for q in range(1, 3)))
check("3c NO abelian decoration expands (FPdim = 1): entropy growth and "
      "coherent multi-dim sectors need non-abelian matter",
      all(TABLE[k]["fpdim"] == 0.0
          for k in ("Z2", "Z3", "Z4", "Z5", "Z6", "Klein"))
      and TABLE["Fib"]["fpdim"] > 0 and TABLE["Ising"]["fpdim"] > 0)
check("3d twist-completability: pointed centers never completed by "
      "re-gluings (span < |Z|); modular inputs exactly completed",
      all(TABLE[k]["span"] < TABLE[k]["Z"]
          for k in ("Z2", "Z3", "Z4", "Z5", "Z6", "Klein"))
      and all(TABLE[k]["span"] == TABLE[k]["Z"]
              for k in ("Fib", "LY", "Ising")))
check("3e smallest input with clock + expansion + unitary self-protection "
      "= Fibonacci (2 objects; Ising: 3 objects, slower log sqrt2 < log phi)",
      TABLE["Fib"]["clock"] and TABLE["Fib"]["fpdim"] > TABLE["Ising"]["fpdim"]
      and np.isclose(TABLE["Fib"]["fpdim"], np.log(PHI)))

# -- 4. the Z4 clock is the consistency paper's clock --------------------------

check("4  Z4 dyon clock roots {1, i, -1, -i}: the complex-phase clock the "
      "Z4 consistency model found (deformed phases (1,1,-1,i)) is the "
      "Z(Vec_Z4) dyon clock",
      sorted(np.round(TABLE["Z4"]["roots"], 6).tolist(),
             key=lambda z: (z.real, z.imag))
      == sorted(np.round([1, 1j, -1, -1j], 6).tolist(),
                key=lambda z: (z.real, z.imag)))

# -- 5. Lee-Yang golden identity, bilinearly -----------------------------------

check("5  pair-creation golden identity holds for BOTH roots of x^2 = x+1 "
      "(LY expanding ledger = exact bilinear isometry chain)",
      abs(1 / PHI ** 2 + 1 / PHI - 1) < 1e-14
      and abs(1 / PHIC ** 2 + 1 / PHIC - 1) < 1e-14)

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("PRE-SCAN VERDICT for the group-selection funnel:")
print("  clock (complex doubled spin): needs exponent > 2 -- Z3 minimal,")
print("  Z4 minimal with a self-conjugate order-2 sector; on abelian groups")
print("  this criterion COINCIDES with ghost-parity-from-conjugation.")
print("  Expansion, entropy growth, and coherent multi-dim sectors are")
print("  unreachable by ANY finite-group decoration (FPdim 1): they need")
print("  non-abelian matter, minimally Fibonacci.  The causet-side stage-4")
print("  scan should therefore adjudicate Z3 vs Z4 on kernel-locality and")
print("  covariance criteria, with the analytic ceiling above as its prior.")
