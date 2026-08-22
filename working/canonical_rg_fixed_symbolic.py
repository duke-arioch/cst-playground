"""Symbolic reduction of the canonical tetrahedral RG fixed-point equations."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def main():
    A, B, C, D = sp.symbols("A B C D", nonnegative=True, real=True)
    p_out = 2*(3*A**4 + 6*A**2*B**2 + 10*C**4 - 2*C**3*D
               + 6*C**2*D**2 + 2*C*D**3 + 2*D**4) / 3
    q_out = (6*A**4 + 3*B**4 + 4*C**4 + 4*C**3*D
             + 12*C**2*D**2 - 4*C*D**3 + 2*D**4) / 3
    r_out = 4*(10*A**2*C**2 - A**2*C*D + 3*A**2*D**2
               - A*B*C**2 + A*B*D**2 + 3*B**2*C**2
               + B**2*C*D + 2*B**2*D**2 + 3*C**4
               + 6*C**2*D**2) / 3
    s_out = 2*(4*A**2*C**2 + 2*A**2*C*D + 6*A**2*D**2
               + 2*A*B*C**2 - 2*A*B*D**2 + 6*B**2*C**2
               - 2*B**2*C*D + 2*B**2*D**2 + 6*C**4
               + 3*D**4) / 3

    P = 2*A**2 + B**2
    Q = 4*C**2 + 2*D**2
    curvature_identity = sp.factor(
        p_out + q_out - (P**2 + Q**2 / 2)
    )
    total_identity = sp.factor(
        p_out + q_out + r_out + s_out - (P + Q)**2
    )
    fixed_curvature_polynomial = sp.factor(
        P**2 + (1-P)**2 / 2 - P
    )

    # Flat edge: C=D=0 and q=B^2=1-p.  The coordinate q obeys this map.
    q = sp.symbols("q", real=True)
    flat_q_map = sp.factor(q**2 + (1-q)**2 / 2)
    flat_fixed = sp.factor(flat_q_map - q)

    # Uniform-curvature slice P=1/3.  Ratios t=B/A and u=D/C
    # parameterize its two positive ellipses, including the uniform point t=u=1.
    t, u = sp.symbols("t u", nonnegative=True, real=True)
    substitutions = {
        A: 1 / sp.sqrt(3*(2+t**2)),
        B: t / sp.sqrt(3*(2+t**2)),
        C: 1 / sp.sqrt(3*(2+u**2)),
        D: u / sp.sqrt(3*(2+u**2)),
    }
    fixed_p = sp.factor((p_out - 2*A**2).subs(substitutions))
    fixed_r = sp.factor((r_out - 4*C**2).subs(substitutions))
    numerator_p = sp.factor(sp.together(fixed_p).as_numer_denom()[0])
    numerator_r = sp.factor(sp.together(fixed_r).as_numer_denom()[0])
    resultant = sp.factor(sp.resultant(numerator_p, numerator_r, u))
    groebner = sp.groebner((numerator_p, numerator_r), u, t, order="lex")
    groebner_factors = [sp.factor(item) for item in groebner.polys]

    result = {
        "experiment": "symbolic canonical RG fixed-point reduction",
        "curvature_marginal_identity": str(curvature_identity),
        "total_mass_identity": str(total_identity),
        "fixed_curvature_polynomial": str(fixed_curvature_polynomial),
        "flat_edge_q_map": str(flat_q_map),
        "flat_edge_fixed_polynomial": str(flat_fixed),
        "uniform_curvature_ratio_equation_p": str(numerator_p),
        "uniform_curvature_ratio_equation_r": str(numerator_r),
        "uniform_curvature_resultant_in_t": str(resultant),
        "uniform_curvature_groebner_basis": [str(item)
                                             for item in groebner_factors],
    }
    output = HERE / "canonical_rg_fixed_symbolic.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== symbolic fixed-point reduction ===")
    print("curvature marginal defect:", curvature_identity)
    print("total mass defect         :", total_identity)
    print("fixed curvature polynomial:", fixed_curvature_polynomial)
    print("flat fixed polynomial     :", flat_fixed)
    print("uniform-slice p equation  :", numerator_p)
    print("uniform-slice r equation  :", numerator_r)
    print("resultant                  :", resultant)
    print("Groebner basis:")
    for item in groebner_factors:
        print(" ", item)
    print("saved", output)

    if curvature_identity != 0 or total_identity != 0:
        raise AssertionError("marginal closure identity failed")
    if sp.factor(numerator_p.subs({t: 1, u: 1})) != 0:
        raise AssertionError("uniform point failed p equation")
    if sp.factor(numerator_r.subs({t: 1, u: 1})) != 0:
        raise AssertionError("uniform point failed r equation")
    print("SYMBOLIC FIXED-POINT REDUCTION COMPLETE")


if __name__ == "__main__":
    main()
