"""Diagnose and minimally relax the Z3 x Z3 unified-carrier scan.

The first grid scan fixed the magnitudes of four local event weights.  Here we
use exact S3 projectors to ask whether a complex standard-doublet block exists,
how close it gets to dominance, and whether allowing four independent real
event magnitudes is enough to make it dominant.  Face/cost factors remain
positive-definite, the transfer remains local, J-closed and S3-equivariant.
"""

import itertools
import json
from pathlib import Path

import numpy as np

import z3x3_unified_carrier as base


I = np.eye(81)
PTRIV = sum(base.SOPS) / 6
PSIGN = sum((1 if base.perm_order(p) in (1, 3) else -1) * op
            for p, op in zip(base.STAB, base.SOPS)) / 6
PSTD = I - PTRIV - PSIGN


def basis(projector):
    values, vectors = np.linalg.eigh((projector + projector.T) / 2)
    return vectors[:, values > 0.5]


Q = {"trivial": basis(PTRIV), "sign": basis(PSIGN), "standard": basis(PSTD)}


def build_weighted(kinds, bface, ccost, weights):
    face = np.array([(1.0 if g == 0 else bface) * base.PHASE[g]
                     for g in range(9)])
    cost = np.array([1.0 if g == 0 else ccost for g in range(9)])
    transfer = np.zeros((81, 81), complex)
    for a, b in base.SIG:
        for (c1, c2), kind_y, weight in zip(base.PATTERNS, kinds, weights):
            event_weight = weight * base.OMEGA ** kind_y
            for g in range(9):
                hol = base.gadd(base.gadd(base.gscale(c1, a),
                                          base.gscale(c2, b)), g)
                charge = base.gadd(b, g)
                transfer[base.IDXS[(b, g)], base.IDXS[(a, b)]] += (
                    event_weight * face[hol] * cost[charge])
    return transfer + base.J @ transfer.conj() @ base.J


def sector_eigenvalues(transfer, name):
    q = Q[name]
    return np.linalg.eigvals(q.conj().T @ transfer @ q)


def package(transfer):
    spectra = {name: sector_eigenvalues(transfer, name) for name in Q}
    radius = max(abs(z) for values in spectra.values() for z in values)
    std = spectra["standard"]
    complex_std = [z for z in std if abs(z.imag) > 1e-7 * max(radius, 1e-30)]
    if not complex_std:
        return None
    mu = max(complex_std, key=abs)
    ratio = abs(mu) / radius

    # In an S3 standard isotypic component every multiplicity-space
    # eigenvalue occurs twice.  Remove the mu doublet and its conjugate.
    scale = max(radius, 1e-30)
    selected = [z for z in std
                if min(abs(z - mu), abs(z - mu.conjugate())) < 2e-6 * scale]
    rest = [z for name, values in spectra.items() for z in values
            if name != "standard" or
            min(abs(z - mu), abs(z - mu.conjugate())) >= 2e-6 * scale]
    multiplicity_ok = len(selected) == 4
    margin = (abs(mu) - max(map(abs, rest))) / abs(mu) if rest else 1.0
    return dict(mu=mu, ratio=float(ratio), margin=float(margin),
                multiplicity_ok=multiplicity_ok)


def positive(value):
    values = np.array([1 if g == 0 else value for g in range(9)], complex)
    minimum, imaginary = base.fourier_min(values)
    return minimum >= -1e-10 and imaginary <= 1e-9


def main():
    dimensions = {name: q.shape[1] for name, q in Q.items()}
    assert sum(dimensions.values()) == 81
    rng = np.random.default_rng(260700096)
    kinds_list = list(itertools.product(range(3), repeat=4))

    # Reproduce the restricted scan but retain the best near miss.
    fixed_best = None
    for signs in ((1, 1, 1, 1), (1, 1, -1, 1)):
        for kinds in kinds_list:
            for bface in (-0.12, -0.05, 0.25, 0.65, 0.9):
                for ccost in (-0.12, -0.05, 0.25, 0.65, 0.9):
                    transfer = build_weighted(kinds, bface, ccost, signs)
                    result = package(transfer)
                    if result and (fixed_best is None or
                                   result["ratio"] > fixed_best["ratio"]):
                        fixed_best = dict(result, kinds=kinds, bface=bface,
                                          ccost=ccost, weights=signs)

    # Minimal relaxation: independent real magnitudes, normalized because an
    # overall scale is irrelevant.  Values b,c are sampled throughout their
    # exact positive-definite interval [-1/8,1].
    random_best = None
    hits = []
    for _ in range(12000):
        kinds = kinds_list[int(rng.integers(len(kinds_list)))]
        bface = float(rng.uniform(-0.125, 1.0))
        ccost = float(rng.uniform(-0.125, 1.0))
        weights = rng.normal(size=4)
        weights /= np.linalg.norm(weights)
        transfer = build_weighted(kinds, bface, ccost, weights)
        assert np.max(np.abs(transfer.conj() - base.J @ transfer @ base.J)) < 3e-11
        assert max(np.max(np.abs(transfer @ p - p @ transfer))
                   for p in base.SOPS) < 3e-11
        result = package(transfer)
        if not result:
            continue
        record = dict(result, kinds=kinds, bface=bface, ccost=ccost,
                      weights=weights.tolist())
        if random_best is None or result["ratio"] > random_best["ratio"]:
            random_best = record
        if result["multiplicity_ok"] and result["margin"] > 0.02:
            hits.append(record)

    hits.sort(key=lambda x: -x["margin"])
    best_hit = hits[0] if hits else None
    print("S3 isotypic dimensions:", dimensions)
    print("fixed-weight best doublet/radius ratio: %.6f, margin %.6f" %
          (fixed_best["ratio"], fixed_best["margin"]))
    print("independent-weight random samples: 12000")
    print("unified hits (>2%% gap):", len(hits))
    if best_hit:
        print("best hit: ratio %.6f, margin %.6f" %
              (best_hit["ratio"], best_hit["margin"]))
        print("  kinds=%s b=%.6f c=%.6f" %
              (best_hit["kinds"], best_hit["bface"], best_hit["ccost"]))
        print("  weights=%s mu=%s" % (best_hit["weights"], best_hit["mu"]))
    else:
        print("best relaxed ratio: %.6f, margin %.6f" %
              (random_best["ratio"], random_best["margin"]))

    def serial(record):
        if record is None:
            return None
        record = dict(record)
        record["mu"] = [record["mu"].real, record["mu"].imag]
        record["kinds"] = list(record["kinds"])
        return record

    output = dict(
        sector_dimensions={name: q.shape[1] for name, q in Q.items()},
        fixed_best=serial(fixed_best), random_samples=12000,
        random_best=serial(random_best), hit_count=len(hits),
        best_hit=serial(best_hit))
    path = Path(__file__).with_name("z3x3_unified_diagnostics.json")
    path.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    main()
