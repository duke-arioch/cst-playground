#!/usr/bin/env python3
"""
run_all.py -- run the entire Z4 causet / ledger verification suite.

Every script now imports its core physics objects from z4core.py and asserts its
numbers (exiting nonzero on regression), so a clean run here is a full regression
check across all four papers. Scripts are grouped by the paper they support.

Usage:  python run_all.py
Exit:   0 if every script passes; 1 otherwise (offending output echoed to stderr).
"""
import subprocess
import sys
import time

SUITE = [
    ("Paper I: Ledger Processes", [
        "ledger_telescoping.py",
        "ledger_growth_positivity.py",
    ]),
    ("Paper II: Cut Positivity and Admissible Dynamics (Z4)", [
        "cutpos_amplitude_positivity.py",
        "cutpos_sewing_psd.py",
        "cutpos_admissibility.py",
        "cutpos_gibbs_closure.py",
        "cutpos_orientation.py",
        "cutpos_metric.py",
        "cutpos_generator_dependence.py",
    ]),
    ("Paper III: realization and growth axioms", [
        "dsg_rideout_sorkin.py",
        "dsg_pachner.py",
        "dsg_qbc_nogo.py",
        "dsg_bc_normalform.py",
        "dsg_bc_moduli.py",
    ]),
    ("Paper III: consistency theory (fixed-point equation)", [
        "qsgc_flow_fixed_points.py",
        "qsgc_truncation.py",
        "qsgc_phase_scan.py",
    ]),
    ("Paper IV: Flavor (conserved structure)", [
        "qsgc_flavor_qubit.py",
        "qsgc_pachner_flavor.py",
    ]),
    ("Non-stationary consistency (the growing-interface theory)", [
        "nonstationary_checks.py",
    ]),
    ("Research notes", [
        "geomfp_checks.py",
    ]),
    ("Tutorial (the five-step recipe)", [
        "template_instance.py",
    ]),
    ("Library (fast sector DP + decorated causets)", [
        "fastdp.py",
        "decorated_causets.py",
    ]),
]


def main():
    results = []
    for paper, scripts in SUITE:
        print(f"\n===== {paper} =====")
        for s in scripts:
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
    print(f"\n{'=' * 52}")
    print(f"{npass}/{len(results)} scripts passed.")
    sys.exit(0 if npass == len(results) else 1)


if __name__ == "__main__":
    main()
