"""Does the stage-7 reader-current law persist as the signed-Z6 sector of f?

The exact polynomial reader-current formula fails as an exact stage-8 lift.
The H2 stationary-alphabet census independently found that only sign(f) and
|f| mod 6 are needed by the quadratic response.  This gate compares those
sectors on every intrinsic read class, separating exact, sign, parity, ternary,
and signed-Z6 persistence.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import json
import pickle
from pathlib import Path

import stage7_intrinsic_formula_search as intrinsic


HERE = Path(__file__).resolve().parent
PROBLEM_CACHE = HERE / "stage8_quadratic_problem_cache.pkl"
LIFT_CACHE = HERE / "stage8_exact_affine_line_lift_cache.pkl"
OUTPUT = HERE / "stage8_f_reader_current_z6_gate.json"


def sign(value):
    return (value > 0) - (value < 0)


def signed_residue(value, modulus):
    residue = abs(value) % modulus
    return sign(value), (
        int(residue) if getattr(residue, "denominator", 1) == 1
        else str(residue)
    )


def main():
    with PROBLEM_CACHE.open("rb") as handle:
        problem = pickle.load(handle)
    with LIFT_CACHE.open("rb") as handle:
        exact = pickle.load(handle)["full_base"]

    mismatch_examples = defaultdict(list)
    mismatch_counts = Counter()
    agreement_counts = Counter()
    class_counts_by_stage = Counter()
    mismatch_by_stage = defaultdict(Counter)
    exact_pair_histogram = Counter()
    active_union_count = 0

    for key, exact_value in exact.items():
        row = intrinsic.descriptor(key, problem["ledger"])
        formula_value = intrinsic.compact_incidence_formula(row)
        stage = problem["ledger"]["class_minimum_stage"][key]
        class_counts_by_stage[stage] += 1
        if exact_value or formula_value:
            active_union_count += 1
        exact_pair_histogram[(str(formula_value), str(exact_value))] += 1
        tests = {
            "exact": formula_value == exact_value,
            "sign": sign(formula_value) == sign(exact_value),
            "parity": formula_value % 2 == exact_value % 2,
            "mod3": formula_value % 3 == exact_value % 3,
            "mod6": formula_value % 6 == exact_value % 6,
            "signed_mod3": signed_residue(formula_value, 3)
            == signed_residue(exact_value, 3),
            "signed_mod6": signed_residue(formula_value, 6)
            == signed_residue(exact_value, 6),
            "zero_nonzero": bool(formula_value) == bool(exact_value),
        }
        for name, agrees in tests.items():
            agreement_counts[name] += int(agrees)
            if agrees:
                continue
            mismatch_counts[name] += 1
            mismatch_by_stage[stage][name] += 1
            if len(mismatch_examples[name]) < 12:
                mismatch_examples[name].append({
                    "minimum_stage": stage,
                    "formula_f": str(formula_value),
                    "exact_f": str(exact_value),
                    "signed_formula_mod6": signed_residue(formula_value, 6),
                    "signed_exact_mod6": signed_residue(exact_value, 6),
                    "both_readable": row["both_readable"],
                    "full_support": row["full_support"],
                    "reader_count": row["joint_reader_count"],
                    "reader_sink_count": row["reader_sink_count"],
                    "reader_hasse_in": row["reader_hasse_in"],
                    "reader_hasse_out": row["reader_hasse_out"],
                    "reader_boundary": row["reader_boundary"],
                    "nonreader_boundary": row["nonreader_boundary"],
                })

    total = len(exact)
    output = {
        "experiment": "stage-7 reader-current persistence in finite f sectors",
        "intrinsic_class_count": total,
        "active_union_class_count": active_union_count,
        "class_counts_by_minimum_stage": dict(class_counts_by_stage),
        "agreement_counts": dict(agreement_counts),
        "mismatch_counts": dict(mismatch_counts),
        "mismatch_counts_by_minimum_stage": {
            str(stage): dict(counts)
            for stage, counts in sorted(mismatch_by_stage.items())
        },
        "mismatch_examples": dict(mismatch_examples),
        "most_common_formula_exact_pairs": tuple(
            {
                "formula_f": pair[0],
                "exact_f": pair[1],
                "class_count": count,
            }
            for pair, count in exact_pair_histogram.most_common(30)
        ),
        "decision": {
            "exact_formula_persists": mismatch_counts["exact"] == 0,
            "sign_persists": mismatch_counts["sign"] == 0,
            "parity_persists": mismatch_counts["parity"] == 0,
            "ternary_sector_persists": mismatch_counts["mod3"] == 0,
            "signed_z6_sector_persists": mismatch_counts["signed_mod6"] == 0,
            "reader_current_generates_stationary_f_code": (
                mismatch_counts["signed_mod6"] == 0
            ),
        },
        "premortem": {
            "analytical_test_first": "direct classwise formula evaluation",
            "observable_well_defined": "intrinsic read-class current sector",
            "smuggled_assumption": "no fitted correction terms",
            "algorithm_artifact": "minimum stage used only for diagnostics",
            "effect_size": "exact mismatch counts",
            "simplest_alternative": "separate sign/parity/mod3 controls",
            "falsifier": "one signed-Z6 mismatch",
        },
    }
    OUTPUT.write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
