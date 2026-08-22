"""Does the eta-trine backreaction descend through Fibonacci theta gluing?

No CST boundary metric/density is invented here.  Instead the script tests the
well-defined prerequisite for any metric-adjoint law:

* the two local trine POVMs are restricted to the theta-selected M3 corner;
* their outcome weights are tested under all six theta basis changes;
* the product Lueder channel is tested for leakage into the central complement;
* the natural Hilbert-Schmidt adjoint/fixed-density identities are audited to
  see whether they actually constrain eta.

At eta=1 the restricted product effects are also compared with a qutrit SIC.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    back = runpy.run_path(str(HERE / "cst_fibonacci_backreaction_instrument.py"))
    glue = runpy.run_path(str(HERE / "fibonacci_fr_theta_gluing.py"))

I2 = np.eye(2, dtype=complex)
I4 = np.eye(4, dtype=complex)
OMEGA = np.exp(2j * np.pi / 3.0)
TOL = 3e-10


def max_abs(value):
    return float(np.max(np.abs(value)))


def super_from_action(action):
    columns = []
    for row in range(4):
        for col in range(4):
            unit = np.zeros((4, 4), dtype=complex)
            unit[row, col] = 1.0
            columns.append(action(unit).reshape(-1))
    return np.column_stack(columns)


def embed_corner(operator, allowed=(0, 1, 3), forbidden=2):
    result = np.zeros((4, 4), dtype=complex)
    result[np.ix_(allowed, allowed)] = operator
    result[forbidden, forbidden] = 1.0
    return result


def restrict_corner(operator, allowed=(0, 1, 3)):
    return operator[np.ix_(allowed, allowed)]


def project_to_center(operator, p, q):
    return (np.trace(p @ operator) / 3.0) * p + np.trace(q @ operator) * q


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return ((vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T)


def outcome_set_covariance(effects, intertwiners):
    worst = 0.0
    bijective = True
    for unitary in intertwiners:
        mapping = []
        for effect in effects:
            transformed = unitary @ effect @ unitary.conj().T
            distances = [max_abs(transformed - target) for target in effects]
            mapping.append(int(np.argmin(distances)))
            worst = max(worst, min(distances))
        # Degenerate eta=0 effects are all equal, so lack of a unique matching
        # is not a covariance failure.  Record bijectivity only when distinct.
        distinct = max(
            max_abs(effects[i] - effects[j])
            for i in range(len(effects)) for j in range(i)
        ) if len(effects) > 1 else 0.0
        if distinct > 1e-9 and len(set(mapping)) != len(effects):
            bijective = False
    return worst, bijective


def theta_intertwiners(characters):
    theta = glue["theta"]
    permutations = tuple(itertools.permutations(range(3)))
    homology = tuple(theta["induced_h1_matrix"](p) for p in permutations)
    dual = tuple(theta["inverse_transpose_2x2"](m) for m in homology)
    operators = []
    residual = 0.0
    for matrix in dual:
        unitary, _shift, value = theta["find_intertwiner"](characters, matrix)
        if unitary is None:
            raise AssertionError("missing theta intertwiner")
        operators.append(unitary)
        residual = max(residual, value)
    return tuple(operators), residual


def product_data(eta, p, q, pinching_super, intertwiners3, intertwiners4):
    local_effects = back["trine_effects"](eta)
    local_kraus = back["right_kraus_at_sharpness"](eta)
    product_effects = tuple(np.kron(first, second)
                            for first in local_effects for second in local_effects)
    product_kraus = tuple(np.kron(first, second)
                          for first in local_kraus for second in local_kraus)

    def channel(operator):
        return sum(k @ operator @ k.conj().T for k in product_kraus)

    channel_super = super_from_action(channel)
    coarse_super = pinching_super @ channel_super @ pinching_super
    range_leakage = float(np.linalg.norm(
        (np.eye(16) - pinching_super) @ channel_super @ pinching_super
    ))
    quotient_dependence = float(np.linalg.norm(
        pinching_super @ channel_super @ (np.eye(16) - pinching_super)
    ))
    hs_self_adjoint = float(np.linalg.norm(coarse_super - coarse_super.conj().T))
    identity_vector = I4.reshape(-1)
    tp_metric_adjoint = float(np.linalg.norm(
        coarse_super.conj().T @ identity_vector - identity_vector
    ))
    unital_fixed_density = float(np.linalg.norm(
        coarse_super @ identity_vector - identity_vector
    ))

    q_image = channel(q)
    p_state = p / 3.0
    p_to_q = float(np.trace(q @ channel(p_state)).real)
    q_to_p = float(np.trace(p @ q_image).real)
    center_residual = float(np.linalg.norm(
        q_image - project_to_center(q_image, p, q)
    ))

    restricted_effects = tuple(restrict_corner(p @ effect @ p)
                               for effect in product_effects)
    effect_completeness = max_abs(sum(restricted_effects) - np.eye(3))
    effect_covariance, effect_bijection = outcome_set_covariance(
        restricted_effects, intertwiners3
    )

    channel_covariance = 0.0
    for unitary in intertwiners4:
        adjoint_super = super_from_action(
            lambda operator, u=unitary: u @ operator @ u.conj().T
        )
        channel_covariance = max(
            channel_covariance,
            float(np.linalg.norm(
                coarse_super @ adjoint_super - adjoint_super @ coarse_super
            )),
        )

    return {
        "eta": float(eta),
        "range_leakage": range_leakage,
        "quotient_dependence": quotient_dependence,
        "center_residual": center_residual,
        "p_to_q": p_to_q,
        "q_to_p": q_to_p,
        "hs_self_adjoint_residual": hs_self_adjoint,
        "tp_metric_adjoint_residual": tp_metric_adjoint,
        "unital_fixed_density_residual": unital_fixed_density,
        "effect_completeness": effect_completeness,
        "effect_covariance": effect_covariance,
        "effect_bijection": effect_bijection,
        "coarse_channel_covariance": channel_covariance,
        "restricted_effects": restricted_effects,
    }


def sic_diagnostics(effects):
    traces = np.array([np.trace(effect).real for effect in effects])
    projectors = tuple(effect / trace for effect, trace in zip(effects, traces))
    ranks = tuple(int(np.linalg.matrix_rank(projector, tol=1e-10))
                  for projector in projectors)
    overlaps = [
        float(np.trace(projectors[i] @ projectors[j]).real)
        for i in range(9) for j in range(i + 1, 9)
    ]
    span_rank = int(np.linalg.matrix_rank(
        np.column_stack([effect.reshape(-1) for effect in effects]), tol=1e-10
    ))
    overlap_counts = {}
    for value in overlaps:
        key = "%.12f" % value
        overlap_counts[key] = overlap_counts.get(key, 0) + 1
    return {
        "trace_residual": float(np.max(np.abs(traces - 1.0 / 3.0))),
        "ranks": ranks,
        "span_rank": span_rank,
        "sic_overlap_residual": max(abs(value - 0.25) for value in overlaps),
        "min_overlap": min(overlaps),
        "max_overlap": max(overlaps),
        "overlap_counts": overlap_counts,
    }


def main():
    print("=== theta corner and intertwiners ===")
    r_su = glue["phase_stripped_r"]()
    values = (r_su[0, 0], r_su[1, 1])
    plus = glue["spectral_projector"](r_su, values[0], values[1])
    minus = glue["spectral_projector"](r_su, values[1], values[0])
    q = np.kron(minus, plus)
    p = I4 - q

    def pinching(operator):
        return p @ operator @ p + q @ operator @ q

    pinching_super = super_from_action(pinching)
    chars = ((1, 1), (1, 2), (2, 2))
    intertwiners3, theta_residual = theta_intertwiners(chars)
    intertwiners4 = tuple(embed_corner(u) for u in intertwiners3)
    print("support / complement ranks          : %d / %d" %
          (np.linalg.matrix_rank(p), np.linalg.matrix_rank(q)))
    print("theta intertwiner residual          : %.3e" % theta_residual)

    print("\n=== eta-family descent scan ===")
    sample_etas = (0.0, 0.25, 0.5, 0.75, 1.0)
    rows = [product_data(eta, p, q, pinching_super,
                         intertwiners3, intertwiners4)
            for eta in sample_etas]
    print(" eta   leakage   center     P->Q      effects-cov  channel-cov  metric-adj")
    for row in rows:
        print(" %.2f  %.3e  %.3e  %.3e  %.3e    %.3e    %.3e" % (
            row["eta"], row["range_leakage"], row["center_residual"],
            row["p_to_q"], row["effect_covariance"],
            row["coarse_channel_covariance"],
            row["tp_metric_adjoint_residual"],
        ))

    dense_etas = np.linspace(0.0, 1.0, 101)
    dense = [product_data(eta, p, q, pinching_super,
                          intertwiners3, intertwiners4)
             for eta in dense_etas]
    descent_pass = [row for row in dense
                    if row["range_leakage"] < TOL
                    and row["center_residual"] < TOL
                    and row["coarse_channel_covariance"] < TOL]
    weight_covariance_pass = [row for row in dense
                              if row["effect_covariance"] < TOL
                              and row["effect_bijection"]]
    natural_metric_pass = [row for row in dense
                           if row["tp_metric_adjoint_residual"] < TOL
                           and row["unital_fixed_density_residual"] < TOL]
    print("full dynamical descent points       : %d / 101" % len(descent_pass))
    print("nondegenerate weight-covariant points: %d / 101" %
          len(weight_covariance_pass))
    print("natural metric-adjoint pass points  : %d / 101" %
          len(natural_metric_pass))
    print("descent eta values                  : %s" %
          [round(row["eta"], 3) for row in descent_pass])
    print("weight-covariant eta values         : %s" %
          [round(row["eta"], 3) for row in weight_covariance_pass])

    print("\n=== extremal product-trine qutrit geometry ===")
    extremal = rows[-1]
    sic = sic_diagnostics(extremal["restricted_effects"])
    print("effect trace / SIC overlap residual : %.3e / %.3e" %
          (sic["trace_residual"], sic["sic_overlap_residual"]))
    print("restricted effect ranks             : %s" % (sic["ranks"],))
    print("effect-span rank                    : %d / 9" % sic["span_rank"])
    print("pair overlap min/max                 : %.6f / %.6f" %
          (sic["min_overlap"], sic["max_overlap"]))
    print("pair-overlap counts                 : %s" %
          sic["overlap_counts"])
    # Numerical signed zero can render as +0 instead of -0.
    zero_count = sum(count for key, count in sic["overlap_counts"].items()
                     if abs(float(key)) < 1e-10)
    third_count = sum(count for key, count in sic["overlap_counts"].items()
                      if abs(float(key) - 1.0 / 3.0) < 1e-10)
    if sic["trace_residual"] > TOL or sic["span_rank"] != 7:
        raise AssertionError("extremal product trines lack the three-MUB frame")
    if sic["ranks"] != (1,) * 9:
        raise AssertionError("restricted extremal effects are not rank one")
    if zero_count != 9 or third_count != 27:
        raise AssertionError("extremal frame is not three mutually unbiased bases")
    if sic["sic_overlap_residual"] < 0.1:
        raise AssertionError("three-MUB frame unexpectedly became the Hesse SIC")

    print("\n=== interpretation gates ===")
    # The natural metric identities pass for every eta and therefore have rank
    # zero as selectors.  The actual local Lueder dynamics descends only at the
    # trivial point; the extremal *weights* nevertheless become a covariant
    # three-MUB qutrit POVM.
    if len(natural_metric_pass) != 101:
        raise AssertionError("natural metric-adjoint identity unexpectedly selects eta")
    if len(descent_pass) != 1 or abs(descent_pass[0]["eta"]) > 1e-12:
        raise AssertionError("local product Lueder dynamics has an unexpected descent set")
    if not weight_covariance_pass or abs(weight_covariance_pass[-1]["eta"] - 1.0) > 1e-12:
        raise AssertionError("extremal product weights lack theta covariance")

    serializable_rows = []
    for row in rows:
        serializable_rows.append({key: value for key, value in row.items()
                                  if key != "restricted_effects"})
    result = {
        "experiment": "eta-trine descent through Fibonacci theta gluing",
        "sample_rows": serializable_rows,
        "scan": {
            "points": len(dense),
            "dynamical_descent_etas": [row["eta"] for row in descent_pass],
            "weight_covariant_etas": [row["eta"]
                                       for row in weight_covariance_pass],
            "natural_metric_adjoint_pass_count": len(natural_metric_pass),
        },
        "extremal_sic": sic,
        "verdict": (
            "The natural Hilbert-Schmidt metric-adjoint and invariant-density "
            "identities pass for every eta, so they cannot select the coupling. "
            "The product local Lueder dynamics descends through M3+C only at "
            "eta=0; nonzero eta leaks between the qutrit and central channel. "
            "Intermediate eta also breaks theta covariance.  However, at eta=1 "
            "the nine product-trine outcome effects restricted to M3 are exactly "
            "three mutually unbiased qutrit bases and are theta covariant.  They "
            "span only seven operator directions and are not the Hesse SIC. "
            "Thus the extremal growth weights survive but "
            "their local post-measurement dynamics must be replaced by a "
            "collective qutrit instrument.  Fixing its sharpness needs an "
            "independently derived nontrivial CST boundary metric/density."
        ),
    }
    output = HERE / "eta_gluing_descent.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("\nVERDICT")
    print("The natural metric-adjoint identity is rank-zero: all eta pass.  Local")
    print("product Lueder dynamics descends only at eta=0.  Yet at eta=1 its nine")
    print("outcome weights restrict exactly to three mutually unbiased qutrit bases,")
    print("not the Hesse SIC.  The extremal weights have a gluing explanation, while")
    print("viable post-measurement dynamics must be collective on M3 rather than a")
    print("product of cycle qubits.")
    print("saved", output)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
