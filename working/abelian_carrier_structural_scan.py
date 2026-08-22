"""Exact small-abelian-group scan for a unified clock+qubit carrier.

A scalar complex clock phase selects a character chi.  Only automorphisms that
fix chi remain exact internal symmetries.  A symmetry-protected coherent
multiplet requires this stabilizer to be nonabelian (a faithful permutation
representation of a nonabelian group necessarily contains a higher-dimensional
irrep).  We enumerate every abelian group of order <= 12 and every character.
"""

import itertools
import json
import math
from pathlib import Path


GROUP_TYPES = {
    2: [(2,)],
    3: [(3,)],
    4: [(4,), (2, 2)],
    5: [(5,)],
    6: [(6,)],
    7: [(7,)],
    8: [(8,), (2, 4), (2, 2, 2)],
    9: [(9,), (3, 3)],
    10: [(10,)],
    11: [(11,)],
    12: [(12,), (2, 6)],
}


def elements(moduli):
    return list(itertools.product(*(range(n) for n in moduli)))


def add(x, y, moduli):
    return tuple((a + b) % n for a, b, n in zip(x, y, moduli))


def scale(k, x, moduli):
    out = tuple(0 for _ in moduli)
    for _ in range(k):
        out = add(out, x, moduli)
    return out


def automorphisms(moduli):
    E = elements(moduli)
    idx = {x: i for i, x in enumerate(E)}
    zero = tuple(0 for _ in moduli)
    candidates = []
    for n in moduli:
        candidates.append([x for x in E if scale(n, x, moduli) == zero])
    autos = []
    for images in itertools.product(*candidates):
        mapped = []
        for x in E:
            y = zero
            for coefficient, image in zip(x, images):
                y = add(y, scale(coefficient, image, moduli), moduli)
            mapped.append(idx[y])
        if len(set(mapped)) == len(E):
            autos.append(tuple(mapped))
    return E, sorted(set(autos))


def compose(p, q):
    """p after q."""
    return tuple(p[q[i]] for i in range(len(p)))


def nonabelian(perms):
    return any(compose(p, q) != compose(q, p)
               for i, p in enumerate(perms) for q in perms[i + 1:])


def character_order(k, moduli):
    orders = [n // math.gcd(int(a), n) for a, n in zip(k, moduli)]
    out = 1
    for n in orders:
        out = math.lcm(out, n)
    return out


def character_phase(k, x, moduli):
    # Exact phase represented by a rational number modulo one.
    L = math.lcm(*moduli)
    return sum(a * b * (L // n) for a, b, n in zip(k, x, moduli)) % L, L


def stabilizer(k, moduli, E, autos):
    phases = [character_phase(k, x, moduli)[0] for x in E]
    return [p for p in autos
            if all(phases[p[i]] == phases[i] for i in range(len(E)))]


def label(moduli):
    return " x ".join("Z%d" % n for n in moduli)


def main():
    rows = []
    print("Small abelian unified-carrier scan")
    for order, types in GROUP_TYPES.items():
        for moduli in types:
            E, aut = automorphisms(moduli)
            best = None
            for k in E[1:]:
                corder = character_order(k, moduli)
                if corder <= 2:
                    continue
                stab = stabilizer(k, moduli, E, aut)
                candidate = dict(character=k, character_order=corder,
                                 stabilizer_order=len(stab),
                                 stabilizer_nonabelian=nonabelian(stab))
                if best is None or (candidate["stabilizer_nonabelian"],
                                    candidate["stabilizer_order"]) > (
                                    best["stabilizer_nonabelian"],
                                    best["stabilizer_order"]):
                    best = candidate
            row = dict(group=label(moduli), moduli=moduli, order=order,
                       automorphism_order=len(aut),
                       automorphism_nonabelian=nonabelian(aut),
                       best_complex_character=best,
                       unified=bool(best and best["stabilizer_nonabelian"]))
            rows.append(row)
            if best:
                print("  %-14s |Aut|=%3d; chi order=%d; stabilizer=%3d %s" %
                      (label(moduli), len(aut), best["character_order"],
                       best["stabilizer_order"],
                       "NONABELIAN" if best["stabilizer_nonabelian"] else "abelian"))
            else:
                print("  %-14s |Aut|=%3d; no complex character" %
                      (label(moduli), len(aut)))

    unified = [r for r in rows if r["unified"]]
    min_order = min(r["order"] for r in unified) if unified else None
    minimal = [r for r in unified if r["order"] == min_order]
    print("\nminimal unified structural carriers:")
    for row in minimal:
        print("  %s, character %s, stabilizer order %d" %
              (row["group"], row["best_complex_character"]["character"],
               row["best_complex_character"]["stabilizer_order"]))

    out = Path(__file__).with_name("abelian_carrier_structural_scan.json")
    out.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print("saved %s" % out)


if __name__ == "__main__":
    main()
