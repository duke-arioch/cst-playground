"""
science.py -- deep-horizon physics runs for the Klein FLAVOR instance.

(a) check-H originary at N=7, N=8: after the N=7 retake (-0.222), does the
    trivial lead deepen monotonically or does the margin recover?
(b) check-F full-process at N=6, N=7 (and N=8 if feasible): same question for
    the un-intervened process.

Per stage reports: sector count, isotypic assignment of top modes, standard-
doublet degeneracy split, relative margin (doublet - trivial), top-2 mass.
"""
import sys, time
import numpy as np
sys.path.insert(0, r"C:\Users\matth\AppData\Local\Temp\claude\C--Users-matth-workspaces-aio-cst-playground\e60b324d-3506-43da-819c-5fba83fb4d19\scratchpad")
sys.path.insert(0, r"C:\Users\matth\workspaces\aio\cst-playground")
from klein_engine import klein_config, analyze_kernel

CFG = sys.argv[1] if len(sys.argv) > 1 else "H"
NS = [int(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else [7]

eng = klein_config(CFG)
print(f"# config {CFG}  originary={eng.originary}")
print(f"{'N':>3} {'sectors':>10} {'dim':>4} {'top_assign':>10} {'doublet':>9} "
      f"{'triv_top':>9} {'split':>9} {'margin':>9} {'top2_mass':>9} {'time_s':>8}")
for N in NS:
    ts = time.time()
    rho, cnt, basis = eng.kernel(N, base=2)
    a = analyze_kernel(rho, basis)
    dt = time.time() - ts
    top_assign = a['assign'][0]
    lead = "DOUBLET" if a['lam_doublet'] > a['lam_triv'] else "trivial"
    print(f"{N:>3} {cnt:>10} {a['dim']:>4} {top_assign:>10} {a['lam_doublet']:>9.5f} "
          f"{a['lam_triv']:>9.5f} {a['doublet_split']:>9.1e} {a['margin']:>+9.4f} "
          f"{a['top2_mass']:>9.5f} {dt:>8.1f}")
    print(f"      eigs={np.round(a['evals'],5)}  assign={a['assign']}  LEAD={lead}")
    sys.stdout.flush()
