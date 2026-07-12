import sys, time
import numpy as np
sys.path.insert(0, r"C:\Users\matth\workspaces\aio\cst-playground")
sys.path.insert(0, r"C:\Users\matth\AppData\Local\Temp\claude\C--Users-matth-workspaces-aio-cst-playground\e60b324d-3506-43da-819c-5fba83fb4d19\scratchpad")
from klein_engine import klein_config, analyze_kernel

cfg, N = sys.argv[1], int(sys.argv[2])
eng = klein_config(cfg)
ts = time.time()
rho, cnt, basis = eng.kernel_stream(N)
a = analyze_kernel(rho, basis)
dt = time.time() - ts
lead = "DOUBLET" if a['lam_doublet'] > a['lam_triv'] else "trivial"
print(f"# config {cfg} originary={eng.originary} STREAMED")
print(f"N={N} sectors={cnt} dim={a['dim']} top_assign={a['assign'][0]} "
      f"doublet={a['lam_doublet']:.5f} triv_top={a['lam_triv']:.5f} "
      f"split={a['doublet_split']:.1e} margin={a['margin']:+.5f} "
      f"top2_mass={a['top2_mass']:.5f} time_s={dt:.1f}")
print(f"eigs={np.round(a['evals'],5)} assign={a['assign']} LEAD={lead}")
