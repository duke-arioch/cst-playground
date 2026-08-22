"""Search for a unified clock+qubit sector on G = Z3 x Z3.

Choose the complex character chi(x,y)=omega^y.  Its exact automorphism
stabilizer is S3.  Local face/cost factors are constant on nonzero group
elements (hence stabilizer invariant and positive-definite for b,c>=-1/8),
while the character supplies the clock phase.  The window-2 slab transfer is
J-closed exactly.  We scan local event phases and two invariant sign patterns
for a dominant peripheral block

    conjugate clock pair x S3-standard doublet,

i.e. eigenvalues mu,mu,conj(mu),conj(mu) separated from the rest.
"""

import itertools
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abelian_carrier_structural_scan as structural


MOD = (3, 3)
E, AUT = structural.automorphisms(MOD)
IDXG = {g: i for i, g in enumerate(E)}
CHARACTER = (0, 1)
STAB = structural.stabilizer(CHARACTER, MOD, E, AUT)
OMEGA = np.exp(2j * np.pi / 3)
PATTERNS = ((1, 1), (1, 0), (0, 1), (1, 1))
SIG = list(itertools.product(range(9), repeat=2))
IDXS = {s: i for i, s in enumerate(SIG)}


def gadd(a, b):
    x, y = E[a]
    u, v = E[b]
    return IDXG[((x + u) % 3, (y + v) % 3)]


def gscale(c, a):
    x, y = E[a]
    return IDXG[((c * x) % 3, (c * y) % 3)]


NEG = [IDXG[((-x) % 3, (-y) % 3)] for x, y in E]
PHASE = np.array([OMEGA ** y for x, y in E])


def state_perm(group_perm):
    P = np.zeros((81, 81))
    for a, b in SIG:
        P[IDXS[(group_perm[a], group_perm[b])], IDXS[(a, b)]] = 1.0
    return P


SOPS = [state_perm(p) for p in STAB]
JPERM = [IDXS[(NEG[a], NEG[b])] for a, b in SIG]
J = np.zeros((81, 81))
J[JPERM, np.arange(81)] = 1.0


def perm_order(p):
    cur = tuple(range(len(p)))
    for n in range(1, 13):
        cur = structural.compose(p, cur)
        if cur == tuple(range(len(p))):
            return n
    raise AssertionError("permutation order")


CLASSES = {o: [i for i, p in enumerate(STAB) if perm_order(p) == o]
           for o in (1, 2, 3)}


def build(kinds, bface, ccost, signs):
    face = np.array([(1.0 if g == 0 else bface) * PHASE[g] for g in range(9)])
    cost = np.array([1.0 if g == 0 else ccost for g in range(9)])
    T = np.zeros((81, 81), complex)
    for a, b in SIG:
        for (c1, c2), kind_y, sign in zip(PATTERNS, kinds, signs):
            event_phase = OMEGA ** kind_y
            for g in range(9):
                hol = gadd(gadd(gscale(c1, a), gscale(c2, b)), g)
                q = gadd(b, g)
                T[IDXS[(b, g)], IDXS[(a, b)]] += sign * event_phase * face[hol] * cost[q]
    return T + J @ T.conj() @ J


def fourier_min(values):
    chars = np.empty((9, 9), complex)
    for k, (kx, ky) in enumerate(E):
        for g, (x, y) in enumerate(E):
            chars[k, g] = OMEGA ** (kx * x + ky * y)
    dual = chars.conj() @ values
    return float(dual.real.min()), float(np.abs(dual.imag).max())


def unified_package(T):
    ev, V = np.linalg.eig(T)
    order = np.argsort(-np.abs(ev))
    ev, V = ev[order], V[:, order]
    scale = max(abs(ev[0]), 1e-30)
    mu = ev[0]
    if abs(mu.imag) < 1e-8 * scale:
        return None
    same = [i for i, z in enumerate(ev) if abs(z - mu) < 2e-6 * scale]
    conj = [i for i, z in enumerate(ev) if abs(z - mu.conjugate()) < 2e-6 * scale]
    if len(same) != 2 or len(conj) != 2:
        return None
    top = sorted(set(same + conj))
    if len(top) != 4:
        return None
    rest = [i for i in range(len(ev)) if i not in top]
    margin = (abs(mu) - max(abs(ev[i]) for i in rest)) / abs(mu)
    if margin <= 0.02:
        return None

    W = V[:, same]
    Wp = np.linalg.pinv(W)
    chars = {}
    for cls, inds in CLASSES.items():
        chars[cls] = float(np.mean([np.trace(Wp @ SOPS[i] @ W).real for i in inds]))
    if max(abs(chars[1] - 2), abs(chars[2]), abs(chars[3] + 1)) > 2e-4:
        return None
    return dict(mu=mu, margin=float(margin), characters=chars, eigenvalues=ev,
                same=same, conjugate=conj)


def main():
    assert len(STAB) == 6 and structural.nonabelian(STAB)
    print("Z3 x Z3 unified carrier; character stabilizer = S3 (order 6)")
    signs_list = ((1, 1, 1, 1), (1, 1, -1, 1))
    values = (-0.12, -0.05, 0.25, 0.65, 0.9)
    found = []
    checked = 0
    for signs in signs_list:
        for kinds in itertools.product(range(3), repeat=4):
            for bface in values:
                face = np.array([(1 if g == 0 else bface) * PHASE[g] for g in range(9)])
                fmin, fim = fourier_min(face)
                if fmin < -1e-10 or fim > 1e-9:
                    continue
                for ccost in values:
                    cost = np.array([1 if g == 0 else ccost for g in range(9)], complex)
                    cmin, cim = fourier_min(cost)
                    if cmin < -1e-10 or cim > 1e-9:
                        continue
                    T = build(kinds, bface, ccost, signs)
                    assert np.max(np.abs(T.conj() - J @ T @ J)) < 2e-11
                    assert max(np.max(np.abs(T @ P - P @ T)) for P in SOPS) < 2e-11
                    checked += 1
                    pkg = unified_package(T)
                    if pkg:
                        found.append(dict(kinds=kinds, bface=bface, ccost=ccost,
                                          signs=signs, margin=pkg["margin"],
                                          mu=[pkg["mu"].real, pkg["mu"].imag],
                                          characters=pkg["characters"]))

    found.sort(key=lambda r: -r["margin"])
    print("  admissible local transfers checked:", checked)
    print("  dominant clock x qubit points:", len(found))
    if found:
        best = found[0]
        print("  best: margin %.3f, kinds=%s, b=%.2f c=%.2f, signs=%s" %
              (best["margin"], best["kinds"], best["bface"],
               best["ccost"], best["signs"]))
        print("        mu=%s, S3 characters=%s" % (best["mu"], best["characters"]))

        # Verify the fixed-point algebra: M2 in each clock branch, no cross-clock dyads.
        T = build(tuple(best["kinds"]), best["bface"], best["ccost"],
                  tuple(best["signs"]))
        evL, L = np.linalg.eig(T.conj().T)
        mu = complex(*best["mu"])
        a = [i for i, z in enumerate(evL) if abs(z - mu.conjugate()) < 2e-6 * abs(mu)]
        b = [i for i, z in enumerate(evL) if abs(z - mu) < 2e-6 * abs(mu)]
        lam = abs(mu) ** 2
        residuals_same, residuals_cross = [], []
        for inds in (a, b):
            for i in inds:
                for j in inds:
                    rho = np.outer(L[:, i], L[:, j].conj())
                    residuals_same.append(np.max(np.abs(T.conj().T @ rho @ T - lam * rho)) /
                                          np.max(np.abs(rho)))
        for i in a:
            for j in b:
                rho = np.outer(L[:, i], L[:, j].conj())
                residuals_cross.append(np.max(np.abs(T.conj().T @ rho @ T - lam * rho)) /
                                       np.max(np.abs(rho)))
        print("  fixed algebra: same-clock M2 residual %.2e; cross-clock residual %.2e" %
              (max(residuals_same), min(residuals_cross)))

    out = Path(__file__).with_name("z3x3_unified_carrier.json")
    out.write_text(json.dumps(dict(checked=checked, found=found[:100]), indent=2,
                              default=lambda x: x.item() if isinstance(x, np.generic)
                              else str(x)), encoding="utf-8")
    print("saved %s" % out)
    if not found:
        raise SystemExit("No unified local carrier found")


if __name__ == "__main__":
    main()
