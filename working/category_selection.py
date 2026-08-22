"""
category_selection.py -- The selection theorem: Fibonacci is the minimal
decoration category for a universe with lawful probabilities, a clock, and
a history.

Narrowing-programme experiment 5 (the selection fork; sequel to
decoration_selection_prescan.py, which it extends with the twisted-Z2
(semion) candidate and assembles into a theorem).

THE THREE CRITERIA (each machine-grounded by an earlier arm):
  SOUND:  probabilistic soundness.  Doubled growth is self-protecting for
          unitary/pseudo-unitary input (TV = |RT|^2, fusion_krein_leeyang_
          chiral.py); for d < 0 input the chiral kernel is FORCED indefinite
          with no conserved ghost parity (fusion_krein_chiral_braid.py).
          Machine flag: all quantum dimensions positive.
  CLOCK:  an arrow-capable phase clock exists iff the doubled spins are
          complex (fusion_growth_clock.py + prescan correction).
  EXPAND: Hilbert-space growth under matter creation, entropy rate
          log FPdim > 0; abelian fusion is deterministic and never expands
          (fusion_growth_expansion.py).

THE CANDIDATES AT RANK 2 (complete by the classification of rank-2 fusion
categories -- LITERATURE INPUT, Ostrik 2003, not machine-verified: the only
fusion rules are Z2 and Fibonacci, categorified as Vec_Z2 / twisted Vec_Z2
(realized modularly by the semion U(1)_2) and Fib / Lee-Yang):

    cat        SOUND  CLOCK  EXPAND
    Vec_Z2     yes    NO     no
    semion     yes    yes    NO
    Lee-Yang   NO     yes    yes
    Fibonacci  yes    yes    yes      <- unique

THE THEOREM (premises machine-checked below, classification premise cited):
  (i)   No pointed category of any rank passes EXPAND (FPdim = 1).
  (ii)  At rank 2, Fibonacci is the UNIQUE category passing all three.
  (iii) Higher-rank passers exist (Ising: rank 3, slower entropy rate
        log sqrt2 < log phi) but none with fewer than 3 simples.
  =>    Fibonacci is the minimal decoration category for a growth universe
        that is probabilistically lawful, keeps time, and accumulates a
        history.  Abelian decorations (the drafting arm's Z3/Z4 scan) can
        supply charge lattices, clocks, and ghost parities -- but never
        expansion: matter must be non-abelian, and the smallest non-abelian
        matter is Fibonacci.

numpy only.  Exit code 0 iff all checks pass.
"""
import sys
import numpy as np

PHI = (1.0 + 5.0 ** 0.5) / 2.0
PHIC = (1.0 - 5.0 ** 0.5) / 2.0
SQ2 = 2.0 ** 0.5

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
    return r, np.roots(np.concatenate([[1.0], -c[::-1]]))


def clock_flag(spins, weights):
    """Complex doubled spins?  g(l) from Z(C) = C x C-bar."""
    g = []
    for l in range(13):
        tot = sum(wa * wb * (ta * np.conj(tb)) ** l
                  for ta, wa in zip(spins, weights)
                  for tb, wb in zip(spins, weights))
        g.append(tot / sum(weights) ** 2)
    g = np.array(g)
    assert np.max(np.abs(g.imag)) < 1e-12
    _, roots = hankel_roots(g.real)
    return bool(np.max(np.abs(roots.imag)) > 1e-9)


# candidate data: (name, rank, quantum dims, spins theta_a, FPdim of generator)
CANDS = {
    "Vec_Z2":  (2, [1.0, 1.0], [1.0, 1.0], 1.0),
    "semion":  (2, [1.0, 1.0], [1.0, 1j], 1.0),
    "Lee-Yang": (2, [1.0, PHIC], [1.0, np.exp(-2j * np.pi / 5)], PHI),
    "Fibonacci": (2, [1.0, PHI], [1.0, np.exp(4j * np.pi / 5)], PHI),
    "Vec_Z3":  (3, [1.0] * 3, [1.0] * 3, 1.0),      # spins of the DOUBLE
    "Vec_Z4":  (4, [1.0] * 4, [1.0] * 4, 1.0),      # handled via chi below
    "Ising":   (3, [1.0, SQ2, 1.0],
                [1.0, np.exp(1j * np.pi / 8), -1.0], SQ2),
}

TABLE = {}
for name, (rank, ds, ths, fp) in CANDS.items():
    if name in ("Vec_Z3", "Vec_Z4"):
        nn = int(name[-1])
        # doubled dyon spins e^{2 pi i pq / n}, weight 1
        spins = [np.exp(2j * np.pi * p * q / nn)
                 for p in range(nn) for q in range(nn)]
        g = np.array([np.mean([t ** l for t in spins]) for l in range(13)])
        _, roots = hankel_roots(g.real)
        clk = bool(np.max(np.abs(roots.imag)) > 1e-9)
    else:
        clk = clock_flag(ths, [d ** 2 for d in ds])
    TABLE[name] = dict(rank=rank,
                       sound=bool(min(ds) > 0),
                       clock=clk,
                       expand=bool(fp > 1.0))

print("cat        rank  SOUND  CLOCK  EXPAND")
for k, v in TABLE.items():
    print("%-10s %-5d %-6s %-6s %-6s"
          % (k, v["rank"], v["sound"], v["clock"], v["expand"]))
print()

# -- 1. the semion row (new candidate vs the prescan) --------------------------

check("1a semion (twisted Z2): CLOCK yes (doubled spins {1, i, -i, 1}, "
      "period 4) -- twisting buys a clock",
      TABLE["semion"]["clock"] and TABLE["semion"]["sound"])
check("1b ...but EXPAND no: twisting cannot buy expansion (FPdim = 1)",
      not TABLE["semion"]["expand"])

# -- 2. the rank-2 exhaustion --------------------------------------------------

rank2 = {k: v for k, v in TABLE.items() if v["rank"] == 2}
passers = [k for k, v in rank2.items()
           if v["sound"] and v["clock"] and v["expand"]]
check("2a rank-2 candidates: Vec_Z2 fails CLOCK; semion fails EXPAND; "
      "Lee-Yang fails SOUND (d < 0: forced Krein kernel, no conserved "
      "parity -- the chiral no-go)",
      not rank2["Vec_Z2"]["clock"] and not rank2["semion"]["expand"]
      and not rank2["Lee-Yang"]["sound"])
check("2b FIBONACCI IS THE UNIQUE RANK-2 CATEGORY PASSING "
      "SOUND + CLOCK + EXPAND", passers == ["Fibonacci"],
      "passers %s" % passers)

# -- 3. no pointed category expands; higher-rank passers are not minimal -------

check("3a no pointed candidate of any rank passes EXPAND "
      "(abelian fusion is deterministic)",
      all(not TABLE[k]["expand"]
          for k in ("Vec_Z2", "semion", "Vec_Z3", "Vec_Z4")))
check("3b Ising passes all three at rank 3 -- a passer, but not minimal, "
      "with slower entropy rate log sqrt2 < log phi",
      TABLE["Ising"]["sound"] and TABLE["Ising"]["clock"]
      and TABLE["Ising"]["expand"] and TABLE["Ising"]["rank"] > 2
      and np.log(SQ2) < np.log(PHI))
check("3c abelian clocked candidates (Z3, Z4) confirm: clocks without "
      "history", TABLE["Vec_Z3"]["clock"] and TABLE["Vec_Z4"]["clock"]
      and not TABLE["Vec_Z3"]["expand"] and not TABLE["Vec_Z4"]["expand"])

# -- 4. the theorem ------------------------------------------------------------

check("4  THEOREM (modulo the rank-2 classification, literature input): "
      "Fibonacci is the minimal decoration category for a lawful, "
      "clocked, expanding growth universe",
      passers == ["Fibonacci"]
      and all(not TABLE[k]["expand"] for k in ("Vec_Z2", "semion",
                                               "Vec_Z3", "Vec_Z4")))

# ---------------------------------------------------------------- summary

print()
if FAILS:
    print("%d CHECK(S) FAILED: %s" % (len(FAILS), FAILS))
    sys.exit(1)
print("ALL CHECKS PASSED")
print()
print("SELECTION VERDICT: SOUND excludes Lee-Yang (chiral no-go), CLOCK")
print("  excludes untwisted Z2/Klein, EXPAND excludes every abelian")
print("  decoration -- twisted or not.  At rank 2 exactly one category")
print("  survives: FIBONACCI.  Abelian groups (the causet-side Z3/Z4 scan)")
print("  supply charge lattices, clocks, and conjugation parities, but")
print("  never a history: matter must be non-abelian, and the smallest")
print("  non-abelian matter is Fibonacci -- with golden entropy rate,")
print("  period-5 clock, self-protecting doubled probabilities, and the")
print("  full center reachable by growth.  'Why this matter?' now has a")
print("  toy-level answer: it is the minimum that lets a universe keep")
print("  probabilities, keep time, and keep records.")
