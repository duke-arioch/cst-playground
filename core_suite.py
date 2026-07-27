#!/usr/bin/env python3
"""
core_suite.py -- run exactly the verification scripts backing the core paper
(public/qsg_core.pdf, "On-state quantum sequential growth: interface models
and Bell-causal laws").

Claim map (see the paper's Section 6 table):
  dsg_qbc_nogo.py        Lemma 2.1, Theorem 2.2 (scalar-plus-rank-one no-go)
  dsg_rideout_sorkin.py  Proposition 3.2, model items (i)-(iii)
  dsg_bc_normalform.py   Theorem 4.2, Corollary 4.3, Proposition 4.5, item (iv)
  dsg_bc_moduli.py       Lemma 4.6, Theorem 4.7, Corollary 4.8, Remark 4.9
  indep_moduli_check.py  independent from-scratch reimplementation of the
                         class-space decision behind Theorem 4.7

Usage:  python core_suite.py     (expect 5/5; numpy required, scipy only for
                                  dsg_qbc_nogo's minimization pins)
"""
import subprocess
import sys
import time
import os

SCRIPTS = [
    "dsg_qbc_nogo.py",
    "dsg_rideout_sorkin.py",
    "dsg_bc_normalform.py",
    "dsg_bc_moduli.py",
    os.path.join("working", "indep_moduli_check.py"),
]


def main():
    results = []
    print("===== core paper verification suite =====")
    for s in SCRIPTS:
        t0 = time.perf_counter()
        r = subprocess.run([sys.executable, s], capture_output=True, text=True)
        dt = time.perf_counter() - t0
        ok = (r.returncode == 0)
        results.append((s, ok))
        print(f"  [{'PASS' if ok else 'FAIL'}] {s:<34} ({dt:5.1f}s)")
        if not ok:
            sys.stderr.write(f"\n--- {s} output (tail) ---\n")
            sys.stderr.write((r.stdout or "")[-2000:])
            sys.stderr.write((r.stderr or "")[-2000:])
    npass = sum(1 for _, ok in results if ok)
    print(f"\n{npass}/{len(results)} scripts passed.")
    sys.exit(0 if npass == len(results) else 1)


if __name__ == "__main__":
    main()
