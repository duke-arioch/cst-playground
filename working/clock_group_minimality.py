"""Minimal cyclic carrier scan for the J-protected slab clock.

Generalizes the exact Z4 window-2 construction in qsgc_phase_scan.py to
Z2--Z5 using the primitive character of each cyclic group.  For every four
event-type phase assignment and a fixed coupling grid, it counts open points
whose spectral radius is a strictly dominant conjugate complex pair.

The same script checks positive-definiteness of the full local amplitude and
the one-coupling sewing residual.  This separates three requirements:
complex clock, cut positivity, and closure of the chosen local family.
"""

import itertools
import json
from pathlib import Path

import numpy as np

import local_kernel_group_scan as core


PATTERNS = ((1, 1), (1, -1), (-1, 1), (1, 1))


def build(group, kinds, beta, gamma):
    q = group.order
    states = list(itertools.product(range(q), repeat=2))
    idx = {s: i for i, s in enumerate(states)}
    jperm = [idx[(int(group.neg[a]), int(group.neg[b]))] for a, b in states]
    J = np.zeros((q * q, q * q))
    J[jperm, np.arange(q * q)] = 1.0
    af = np.exp(-0.5 * beta * group.distance) * group.phase
    cf = np.exp(-gamma * group.distance)
    T = np.zeros((q * q, q * q), complex)
    for a, b in states:
        for (c1, c2), kind in zip(PATTERNS, kinds):
            event_phase = group.phase[kind]
            for g in range(q):
                hol = (c1 * a + c2 * b + g) % q
                charge = (b + g) % q
                T[idx[(b, g)], idx[(a, b)]] += event_phase * af[hol] * cf[charge]
    return T + J @ T.conj() @ J, J


def leading_clock(T):
    ev = np.linalg.eigvals(T)
    order = np.argsort(-np.abs(ev))
    ev = ev[order]
    scale = max(abs(ev[0]), 1e-30)
    complex_top = abs(ev[0].imag) > 1e-9 * scale
    if not complex_top:
        complex_ev = [z for z in ev if abs(z.imag) > 1e-9 * max(abs(z), 1e-30)]
        margin = ((abs(complex_ev[0]) - abs(ev[0])) / abs(complex_ev[0])
                  if complex_ev else -1.0)
        return False, float(margin), ev[0]
    real_ev = [z for z in ev if abs(z.imag) <= 1e-9 * max(abs(z), 1e-30)]
    other = abs(real_ev[0]) if real_ev else 0.0
    margin = (abs(ev[0]) - other) / abs(ev[0])
    # J-real closure supplies the conjugate partner exactly; direct nonsymmetric
    # eigensolvers can lose pair accuracy near defective points, so the exact
    # matrix identity (checked by the caller) is the regression assertion.
    return margin > 0.02, float(margin), ev[0]


def amplitude_fourier_min(group):
    worst = np.inf
    for beta in np.geomspace(1e-3, 1e2, 500):
        a = np.exp(-0.5 * beta * group.distance) * group.phase
        ah = group.char.conj() @ a
        if np.max(np.abs(ah.imag)) > 1e-8:
            return -np.inf
        worst = min(worst, float(ah.real.min()))
    return worst


def main():
    rows = []
    print("Minimal cyclic clock scan")
    for q in (2, 3, 4, 5):
        group = core.cyclic_group(q)
        positive_min = amplitude_fourier_min(group)
        sew, _ = core.sewing_residual(group)
        total = clocks = 0
        best = None
        angles = []
        for kinds in itertools.product(range(q), repeat=4):
            for beta in (0.4, 0.8, 1.1):
                for gamma in (0.3, 0.7, 1.0):
                    T, J = build(group, kinds, beta, gamma)
                    assert np.max(np.abs(T.conj() - J @ T @ J)) < 1e-11
                    is_clock, margin, mu = leading_clock(T)
                    total += 1
                    if is_clock:
                        clocks += 1
                        angles.append(abs(np.angle(mu)))
                        candidate = (margin, kinds, beta, gamma, mu)
                        if best is None or candidate[0] > best[0]:
                            best = candidate
        row = dict(group=group.name, scan_points=total, clock_points=clocks,
                   clock_fraction=clocks / total,
                   amplitude_fourier_min=positive_min,
                   sewing_residual=sew,
                   angle_min=(min(angles) if angles else None),
                   angle_median=(float(np.median(angles)) if angles else None),
                   angle_max=(max(angles) if angles else None),
                   best=(None if best is None else dict(
                       margin=best[0], kinds=best[1], beta=best[2], gamma=best[3],
                       eigenvalue=[best[4].real, best[4].imag])))
        rows.append(row)
        print("  Z%d: positive min=% .3e, sewing=%.3e, clocks=%d/%d (%.1f%%)" %
              (q, positive_min, sew, clocks, total, 100 * clocks / total))
        if best:
            print("      best margin %.3f at kinds=%s, beta=%.1f gamma=%.1f; "
                  "angle %.3f" %
                  (best[0], best[1], best[2], best[3], abs(np.angle(best[4]))))

    out = Path(__file__).with_name("clock_group_minimality.json")
    out.write_text(json.dumps(rows, indent=2,
                              default=lambda x: x.item() if isinstance(x, np.generic)
                              else str(x)), encoding="utf-8")
    print("saved %s" % out)

    admissible = [r["group"] for r in rows
                  if r["clock_points"] > 0
                  and r["amplitude_fourier_min"] > -1e-9
                  and r["sewing_residual"] < 1e-6]
    print("  minimal admissible clock carriers:", admissible)


if __name__ == "__main__":
    main()
