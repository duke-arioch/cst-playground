"""
validate.py -- validation gates for klein_engine against qsgc_flavor_qubit.

Gate 0: independent brute-force sector counts (N<=4) vs the fast engine.
Gate 1: check-C covariant Klein-RS -- commutator, exact doublet degeneracy,
        doublet eigenvalues 0.18086/0.14954/0.1072/0.05822 (N=3..6), counts.
Gate 2: check-F birth-flux+pairwise -- doublet top at N=5 (~4% margin),
        trivial retakes at N=6.
Gate 3: check-H originary -- margins +0.096/+0.136/+0.159 (N=4..6), counts
        26/228/2671/41312, then the offline N=7 (margin -0.222, 840296 sectors).
"""
import sys, time
import numpy as np
sys.path.insert(0, r"C:\Users\matth\AppData\Local\Temp\claude\C--Users-matth-workspaces-aio-cst-playground\e60b324d-3506-43da-819c-5fba83fb4d19\scratchpad")
sys.path.insert(0, r"C:\Users\matth\workspaces\aio\cst-playground")
from klein_engine import klein_config, analyze_kernel
import brute

PASS = "PASS"; FAIL = "FAIL"
results = []
def check(name, ok, detail=""):
    results.append((name, ok, detail));
    print(f"  [{PASS if ok else FAIL}] {name}: {detail}")
    return ok

t0 = time.time()

# ------------------------------------------------------------------ Gate 0
print("\n=== GATE 0: independent brute-force sector counts (N<=4) ===")
bc_non = brute.brute_counts(4, originary=False)     # stages 2,3,4
bc_ori = brute.brute_counts(4, originary=True)
eng_C = klein_config("C"); eng_H = klein_config("H")
ec_non = eng_C.grow_counts(4)                        # stages 2,3,4
ec_ori = eng_H.grow_counts(4)
print(f"  brute  non-originary {bc_non}  vs engine {ec_non}")
print(f"  brute  originary     {bc_ori}  vs engine {ec_ori}")
check("engine counts == brute (non-originary, N<=4)", ec_non == bc_non, f"{ec_non}=={bc_non}")
check("engine counts == brute (originary, N<=4)", ec_ori == bc_ori, f"{ec_ori}=={bc_ori}")
check("non-originary counts match suite 5/41/495", bc_non == [5, 41, 495], str(bc_non))
check("originary counts match suite 4/26/228", bc_ori == [4, 26, 228], str(bc_ori))

# ------------------------------------------------------------------ Gate 1
print("\n=== GATE 1: check-C covariant Klein-RS ===")
REF_DOUBLET = {3: 0.18086, 4: 0.14954, 5: 0.1072, 6: 0.05822}
REF_COUNT   = {3: 41, 4: 495, 5: 8037, 6: 173263}
for N in (3, 4, 5, 6):
    ts = time.time()
    rho, cnt, basis = eng_C.kernel(N, base=2)
    a = analyze_kernel(rho, basis)
    dt = time.time() - ts
    print(f"  N={N}: sectors={cnt} dim={a['dim']} doublet={a['lam_doublet']:.5f} "
          f"split={a['doublet_split']:.1e} [S3,rho]={a['comm']:.1e} ({dt:.1f}s)")
    check(f"N={N} commutes with S3 (<1e-12)", a['comm'] < 1e-12, f"{a['comm']:.1e}")
    check(f"N={N} doublet exactly degenerate (<1e-12)", a['doublet_split'] < 1e-12, f"{a['doublet_split']:.1e}")
    check(f"N={N} doublet eval == {REF_DOUBLET[N]}", abs(a['lam_doublet'] - REF_DOUBLET[N]) < 5e-5,
          f"{a['lam_doublet']:.5f} vs {REF_DOUBLET[N]}")
    check(f"N={N} sector count == {REF_COUNT[N]}", cnt == REF_COUNT[N], f"{cnt}")

# ------------------------------------------------------------------ Gate 2
print("\n=== GATE 2: check-F birth-flux + pairwise reads ===")
eng_F = klein_config("F")
for N in (5, 6):
    ts = time.time()
    rho, cnt, basis = eng_F.kernel(N, base=2)
    a = analyze_kernel(rho, basis)
    dt = time.time() - ts
    ev = np.round(a['evals'], 4)
    print(f"  N={N}: sectors={cnt} eigs={ev} doublet={a['lam_doublet']:.4f} "
          f"triv_top={a['lam_triv']:.4f} margin={a['margin']:+.4f} "
          f"split={a['doublet_split']:.1e} ({dt:.1f}s)")
    if N == 5:
        check("F N=5 doublet is TOP (margin>0)", a['margin'] > 0.02, f"{a['margin']:+.4f}")
        check("F N=5 doublet degenerate", a['doublet_split'] < 1e-10, f"{a['doublet_split']:.1e}")
        check("F N=5 margin ~ +0.041", abs(a['margin'] - 0.0412) < 3e-3, f"{a['margin']:+.4f}")
    if N == 6:
        check("F N=6 trivial retakes (margin<0)", a['margin'] < 0, f"{a['margin']:+.4f}")

# ------------------------------------------------------------------ Gate 3
print("\n=== GATE 3: check-H originary ===")
REF_MARGIN_H = {4: 0.0961, 5: 0.1357, 6: 0.1591}
REF_COUNT_H  = {3: 26, 4: 228, 5: 2671, 6: 41312}
for N in (4, 5, 6):
    ts = time.time()
    rho, cnt, basis = eng_H.kernel(N, base=2)
    a = analyze_kernel(rho, basis)
    dt = time.time() - ts
    print(f"  N={N}: sectors={cnt} margin={a['margin']:+.4f} doublet={a['lam_doublet']:.5f} "
          f"triv_top={a['lam_triv']:.5f} split={a['doublet_split']:.1e} [S3,rho]={a['comm']:.1e} ({dt:.1f}s)")
    check(f"H N={N} count == {REF_COUNT_H[N]}", cnt == REF_COUNT_H[N], f"{cnt}")
    check(f"H N={N} margin ~ +{REF_MARGIN_H[N]:.4f}", abs(a['margin'] - REF_MARGIN_H[N]) < 1e-3,
          f"{a['margin']:+.4f}")
    check(f"H N={N} doublet leads & degenerate", a['margin'] > 0 and a['doublet_split'] < 1e-10,
          f"split={a['doublet_split']:.1e}")

print("\n=== GATE 3b: offline N=7 originary (margin -0.222, 840296 sectors) ===")
ts = time.time()
rho, cnt, basis = eng_H.kernel(7, base=2)
a = analyze_kernel(rho, basis)
dt = time.time() - ts
print(f"  N=7: sectors={cnt} margin={a['margin']:+.4f} doublet={a['lam_doublet']:.5f} "
      f"triv_top={a['lam_triv']:.5f} top-doublet={a['lam_doublet']>a['lam_triv']} ({dt:.1f}s)")
check("H N=7 sector count == 840296", cnt == 840296, f"{cnt}")
check("H N=7 margin ~ -0.222 (trivial retakes)", abs(a['margin'] - (-0.222)) < 3e-3, f"{a['margin']:+.4f}")

# ------------------------------------------------------------------ summary
npass = sum(1 for _, ok, _ in results if ok)
print(f"\n{'='*60}\n{npass}/{len(results)} checks passed   (total {time.time()-t0:.1f}s)")
if npass != len(results):
    print("GATE FAILURES:")
    for name, ok, detail in results:
        if not ok:
            print(f"  FAIL {name}: {detail}")
    sys.exit(1)
print("ALL GATES PASSED")
