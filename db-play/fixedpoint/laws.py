"""Growth laws as ancestor-bitset generators, and random thinning.

The generators are imported read-only from the repo's own gate scripts in ../../working
so that the laws here are exactly the laws the programme has already studied.
Every law returns a tuple of past bitsets indexed in birth (time) order.
"""
import importlib.util
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WORKING = os.path.join(os.path.dirname(ROOT), "working")
sys.path.insert(0, ROOT)

from geometries import causet_from_pasts  # noqa: E402


def _load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(WORKING, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


TP = _load("transitive_percolation_continuum_gate")
CSG = _load("general_positive_csg_search")


def flat_ordering_fraction(d):
    return TP.myrheim_ordering_fraction(d)


def sprinkle(n, d, rng):
    return TP.generate_minkowski_interval(n, d, rng)


def tp(n, p, rng):
    return TP.generate_transitive_percolation(n, p, rng)


def csg(n, s, u2, u3, rng):
    cdfs = CSG.build_subset_cdfs(n, s, u2, u3)
    return CSG.generate_csg(n, cdfs, rng)[0]


def ordering_fraction(anc):
    return TP.ordering_fraction(anc)


def tune(generator, n, target, lo, hi, seed, steps=9, trials=5, log=False):
    """Bisect a one-parameter law so its mean ordering fraction at size n hits target.
    generator(n, x, rng) -> ancestors. Monotone increasing in x assumed."""
    for step in range(steps):
        mid = math.sqrt(lo * hi) if log else (lo + hi) / 2
        vals = [ordering_fraction(generator(n, mid, np.random.default_rng(seed + 7919 * step + 104729 * t)))
                for t in range(trials)]
        if float(np.mean(vals)) < target:
            lo = mid
        else:
            hi = mid
    return math.sqrt(lo * hi) if log else (lo + hi) / 2


def thin(anc, keep):
    """Induced suborder on the sorted index list `keep`."""
    pos = {v: i for i, v in enumerate(keep)}
    out = []
    for v in keep:
        past = anc[v]
        m = 0
        for w in keep:
            if w >= v:
                break
            if past >> w & 1:
                m |= 1 << pos[w]
        out.append(m)
    return tuple(out)


def random_thin(anc, m, rng):
    keep = sorted(int(i) for i in rng.choice(len(anc), m, replace=False))
    return thin(anc, keep)


def to_causet(anc):
    n = len(anc)
    return causet_from_pasts(list(anc), np.arange(n, dtype=float), [str(i) for i in range(n)])
