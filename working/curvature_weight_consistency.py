"""Minimal consistent weight laws for Z3 diamond curvature.

Reflection-invariant local probabilities have the form p=(a,b,b).  Requiring a
scale-independent law to survive face subdivision makes p convolution-idempotent
and leaves only the flat delta law or the uniform law.  Allowing the scale to
run gives the unique continuous reflection-invariant convolution semigroup,
the Z3 heat kernel.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1e-12


def convolution(first, second):
    return np.asarray([
        sum(first[value] * second[(target - value) % MOD]
            for value in range(MOD))
        for target in range(MOD)
    ], dtype=float)


def heat_kernel(area, rate=1.0):
    mode = np.exp(-rate * area)
    return np.asarray(((1.0 + 2.0 * mode) / 3.0,
                       (1.0 - mode) / 3.0,
                       (1.0 - mode) / 3.0))


def cube_fluxes():
    """Six oriented faces with one filled-cell closure relation."""
    return tuple(
        flux for flux in itertools.product(range(MOD), repeat=6)
        if sum(flux[index] if index % 2 == 0 else -flux[index]
               for index in range(6)) % MOD == 0
    )


def main():
    # Exact analytic classification of p=(1-2b,b,b) with p*p=p.
    # The nontrivial component equation is b(1-3b)=0.
    fixed_points = (
        {"b": 0.0, "probabilities": (1.0, 0.0, 0.0), "name": "flat delta"},
        {"b": 1.0 / 3.0,
         "probabilities": (1.0 / 3.0,) * 3, "name": "uniform"},
    )
    fixed_residual = max(
        float(np.max(np.abs(
            convolution(np.asarray(row["probabilities"]),
                        np.asarray(row["probabilities"]))
            - np.asarray(row["probabilities"])
        )))
        for row in fixed_points
    )

    semigroup_residual = 0.0
    positivity_floor = 1.0
    for rate in (0.1, 0.5, 1.0, 2.0, 5.0):
        for first_area in (0.0, 0.1, 0.4, 1.0, 2.0):
            for second_area in (0.0, 0.2, 0.7, 1.5):
                composed = convolution(
                    heat_kernel(first_area, rate),
                    heat_kernel(second_area, rate),
                )
                target = heat_kernel(first_area + second_area, rate)
                semigroup_residual = max(
                    semigroup_residual,
                    float(np.max(np.abs(composed - target))),
                )
                positivity_floor = min(positivity_floor, float(np.min(target)))

    # Filled-cube measure.  This is a local action on the 243 Bianchi-coherent
    # sectors, not a claim that neighboring cubes factor independently.
    coherent = cube_fluxes()
    cube_rows = []
    order_residual = 0.0
    spectator_ratio_residual = 0.0
    for area in (0.1, 0.5, 1.0, 2.0):
        probabilities = heat_kernel(area)
        weights = np.asarray([
            np.prod([probabilities[value] for value in flux])
            for flux in coherent
        ])
        partition = float(np.sum(weights))
        normalized = weights / partition
        entropy = float(-np.sum(normalized * np.log(normalized + 1e-300)))
        curved_probability = float(sum(
            probability for flux, probability in zip(coherent, normalized)
            if any(value != 0 for value in flux)
        ))

        # All 6! face-completion orders have the same unnormalized product.
        probe = coherent[137]
        reference = float(np.prod([probabilities[value] for value in probe]))
        for permutation in itertools.permutations(range(6)):
            ordered = 1.0
            for index in permutation:
                ordered *= probabilities[probe[index]]
            order_residual = max(order_residual, abs(ordered - reference))

        # Bell ratio control: multiply two alternative local face weights by
        # every coherent spectator weight.  The spectator cancels exactly.
        local_ratio = probabilities[1] / probabilities[0]
        for spectator_weight in weights:
            compared = ((probabilities[1] * spectator_weight)
                        / (probabilities[0] * spectator_weight))
            spectator_ratio_residual = max(
                spectator_ratio_residual, abs(compared - local_ratio)
            )

        cube_rows.append({
            "area": area,
            "partition_function": partition,
            "curved_probability": curved_probability,
            "entropy_nats": entropy,
            "single_face_weights": probabilities.tolist(),
        })

    result = {
        "experiment": "Z3 curvature-weight consistency",
        "reflection_invariant_fixed_law_classification": {
            "polynomial": "b(1-3b)=0",
            "solutions": fixed_points,
            "convolution_idempotency_residual": fixed_residual,
            "verdict": (
                "No nontrivial curved scale-independent fixed law exists."
            ),
        },
        "running_law": {
            "family": (
                "p_t(0)=(1+2 exp(-kappa t))/3; "
                "p_t(+-1)=(1-exp(-kappa t))/3"
            ),
            "interpretation": "unique continuous reflection-invariant Z3 convolution semigroup up to rate kappa",
            "semigroup_residual": semigroup_residual,
            "sampled_positivity_floor": positivity_floor,
        },
        "filled_cube": {
            "coherent_flux_sectors": len(coherent),
            "face_order_residual": order_residual,
            "disjoint_spectator_Bell_ratio_residual": spectator_ratio_residual,
            "rows": cube_rows,
        },
        "lambda_relation": (
            "No relation to the interface sharpness lambda follows. Kappa/area "
            "controls curvature weights; lambda controls the read-local quantum "
            "effect. A later coupled consistency square would be required to tie "
            "them together."
        ),
        "scope": (
            "This proves local convolution/subdivision consistency and "
            "unnormalized face-order independence. It is not yet a normalized "
            "all-causet sequential-growth measure or a propagation theorem."
        ),
        "verdict": (
            "Subdivision consistency selects the Z3 heat-kernel form, not a "
            "numerical coupling. A fixed nontrivial curved law is impossible; "
            "curvature requires a running area/scale parameter."
        ),
    }
    output = HERE / "curvature_weight_consistency.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== Z3 curvature-weight consistency ===")
    print("fixed idempotent laws              :", [row["name"] for row in fixed_points])
    print("fixed-law residual                 : %.3e" % fixed_residual)
    print("heat-kernel semigroup residual     : %.3e" % semigroup_residual)
    print("filled-cube coherent sectors       :", len(coherent))
    print("face-order residual                : %.3e" % order_residual)
    print("spectator Bell-ratio residual      : %.3e" % spectator_ratio_residual)
    print("curved probability area .1 -> 2    : %.6f -> %.6f" % (
        cube_rows[0]["curved_probability"],
        cube_rows[-1]["curved_probability"],
    ))
    if max(fixed_residual, semigroup_residual, order_residual,
           spectator_ratio_residual) > TOL or len(coherent) != 243:
        raise AssertionError("curvature weight consistency failed")
    print("saved", output)
    print("CURVATURE HEAT-KERNEL FAMILY PASSES")


if __name__ == "__main__":
    main()
