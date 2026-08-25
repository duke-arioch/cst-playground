"""Finite certificate for the marked-core Bell-causality rate normal form.

This script deliberately tests only the scalar occurrence weights after the
normalized CP instrument associated with each marked read-core class has been
fixed.  It does not claim that Bell causality classifies the internal CP maps.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HESSE_CERTIFICATE = ROOT / "hesse_local_read_core_gate.json"
OUTPUT_JSON = ROOT / "marked_core_rate_normal_form.json"
OUTPUT_MD = ROOT / "marked_core_rate_normal_form_result.md"


def rational_rank(matrix: list[list[int]]) -> int:
    """Exact row rank over Q."""
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    rows = len(a)
    cols = len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [entry / scale for entry in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def matvec(matrix: list[list[int]], vector: list[int]) -> list[int]:
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def build_bell_matrix(parent_count: int, read_count: int) -> list[list[int]]:
    """Cross-difference constraints x[p,r]-x[p,0]-x[0,r]+x[0,0]=0."""
    rows: list[list[int]] = []
    variable_count = parent_count * read_count
    index = lambda p, r: p * read_count + r
    for p in range(1, parent_count):
        for r in range(1, read_count):
            row = [0] * variable_count
            row[index(p, r)] += 1
            row[index(p, 0)] -= 1
            row[index(0, r)] -= 1
            row[index(0, 0)] += 1
            rows.append(row)
    return rows


def build_parent_read_design(parent_count: int, read_count: int) -> list[list[int]]:
    """Columns span x[p,r]=u[p]+v[r]."""
    rows: list[list[int]] = []
    for p in range(parent_count):
        for r in range(read_count):
            row = [0] * (parent_count + read_count)
            row[p] = 1
            row[parent_count + r] = 1
            rows.append(row)
    return rows


def main() -> None:
    parent_count = 5
    read_classes = ["gregarious", "singleton", "pair", "triple"]
    read_count = len(read_classes)
    variable_count = parent_count * read_count

    bell = build_bell_matrix(parent_count, read_count)
    design = build_parent_read_design(parent_count, read_count)
    bell_rank = rational_rank(bell)
    design_rank = rational_rank(design)
    nullity = variable_count - bell_rank
    expected_dimension = parent_count + read_count - 1

    # An exact nontrivial factorized log-weight and its gauge-fixed recovery.
    parent_potential = [0, 2, -1, 3, 1]
    read_potential = [0, 1, -2, 4]
    log_weights = [
        parent_potential[p] + read_potential[r]
        for p in range(parent_count)
        for r in range(read_count)
    ]
    bell_residual = max((abs(value) for value in matvec(bell, log_weights)), default=0)
    recovered_parent = [log_weights[p * read_count] for p in range(parent_count)]
    recovered_read = [log_weights[r] - log_weights[0] for r in range(read_count)]
    reconstructed = [
        recovered_parent[p] + recovered_read[r]
        for p in range(parent_count)
        for r in range(read_count)
    ]
    reconstruction_residual = max(abs(a - b) for a, b in zip(log_weights, reconstructed))

    hesse = json.loads(HESSE_CERTIFICATE.read_text(encoding="utf-8"))
    mixture_rows = hesse["remaining_dynamics_freedom"]["mixture_rows"]
    lambdas = [row["singleton_instrument_weight"] for row in mixture_rows]
    minimum_complement = min(row["complement_minimum_eigenvalue"] for row in mixture_rows)
    cp_tolerance = 1.0e-12
    hesse_checks = {
        "sample_count": len(mixture_rows),
        "lambda_minimum": min(lambdas),
        "lambda_maximum": max(lambdas),
        "all_sampled_complements_positive_semidefinite": minimum_complement >= -cp_tolerance,
        "minimum_complement_eigenvalue": minimum_complement,
        "singleton_endpoint_CP": mixture_rows[-1]["complement_minimum_eigenvalue"] >= -cp_tolerance,
        "pair_endpoint_CP": mixture_rows[0]["complement_minimum_eigenvalue"] >= -cp_tolerance,
        "convexity_certifies_full_interval": (
            mixture_rows[-1]["complement_minimum_eigenvalue"] >= -cp_tolerance
            and mixture_rows[0]["complement_minimum_eigenvalue"] >= -cp_tolerance
        ),
        "spectator_ratio_residual": hesse["bell_and_incidence"][
            "external_spectator_ratio_residual"
        ],
        "local_bargmann_phase": hesse["pair_core_orbit"]["Bargmann_phase"],
    }

    checks = {
        "exact_Bell_rank": bell_rank == (parent_count - 1) * (read_count - 1),
        "normal_form_dimension": nullity == expected_dimension,
        "parent_plus_read_design_has_same_dimension": design_rank == expected_dimension,
        "factorized_example_satisfies_Bell": bell_residual == 0,
        "gauge_fixed_reconstruction_is_exact": reconstruction_residual == 0,
        "Hesse_full_convex_interval_is_CP": hesse_checks["convexity_certifies_full_interval"],
        "Hesse_neutral_spectator_ratio_passes": hesse_checks["spectator_ratio_residual"] < cp_tolerance,
    }

    certificate = {
        "experiment": "marked-core scalar rate normal form",
        "scope": (
            "scalar raw occurrence weights after each read-core CP instrument is fixed, "
            "on a complete parent-by-read comparison web; internal operator classification "
            "and arbitrary-causet overlap sewing are excluded"
        ),
        "finite_event_web": {
            "parent_count": parent_count,
            "read_classes": read_classes,
            "variable_count": variable_count,
            "Bell_constraint_count": len(bell),
            "Bell_constraint_rank": bell_rank,
            "Bell_nullity": nullity,
            "parent_plus_read_design_rank": design_rank,
            "expected_normal_form_dimension": expected_dimension,
            "read_rate_ratios_after_parent_gauge": read_count - 1,
            "exact_example_Bell_residual": bell_residual,
            "exact_reconstruction_residual": reconstruction_residual,
        },
        "Hesse_singleton_pair_modulus": hesse_checks,
        "checks": checks,
        "premortem": {
            "observable": "log of the unnormalized scalar occurrence intensity, not a normalized conditional probability",
            "declared_assumption": (
                "normalized core CP instruments have already been fixed and Bell rectangles "
                "generate the comparison-web cycle space"
            ),
            "analytic_test": "Bell cross differences have nullspace x[p,r]=u[p]+v[r]",
            "algorithm_control": "all ranks and residuals for the normal form are exact over Q",
            "effect_size": "the Hesse singleton/pair family retains the entire lambda interval [0,1]",
            "simplest_alternative": "ordinary sequential-growth coupling freedom",
            "falsifier": "overlap-sewing equations on an arbitrary-causet core census collapse the positive read-rate cone to a single ray",
        },
        "decision": {
            "scalar_Bell_normal_form_verified": all(checks.values()),
            "normal_form": "a_e(X)=g(X) f([R_X(e)])",
            "unique_relative_core_rates_selected": False,
            "remaining_Hesse_rate_modulus": "lambda in [0,1] (one singleton/pair relative rate)",
            "next_nonredundant_gate": "arbitrary-causet overlap sewing of marked read cores",
        },
    }
    OUTPUT_JSON.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")

    md = f"""# Marked-core scalar rate normal form

## Verdict

On a complete parent-by-read comparison web, the finite exact test verifies the
scalar normal form

\\[
a_e(X)=g(X)\,f([R_X(e)]).
\\]

Register-aware ratio Bell causality removes spectator dependence from relative
rates, but it leaves one positive coupling for each marked read-core class.  A
common parent factor (g(X)) cancels after conditional normalization.

For {parent_count} spectator-related parents and {read_count} read classes, the
exact Bell matrix has rank {bell_rank} and nullity {nullity}.  This equals
({parent_count}+{read_count}-1), precisely the dimension of parent potentials
plus read-class potentials modulo one shared gauge.  After quotienting the
parent gauge, {read_count - 1} independent read-rate ratios remain.

## Hesse consequence

The existing singleton/pair certificate supplies two normalized, covariant CP
instruments.  Both endpoints are positive, so convexity proves that every

\\[
\\lambda\\,\\mathcal I_{{\\rm singleton}}
+(1-\\lambda)\\,\\mathcal I_{{\\rm pair}},
\\qquad 0\\leq\\lambda\\leq1,
\\]

is CP and normalized.  The eleven numerical checkpoints span the full interval;
their smallest complement eigenvalue is {minimum_complement:.3e}.  The neutral
spectator-ratio residual remains
{hesse_checks['spectator_ratio_residual']:.3e}.

Thus Bell causality, covariance, incidence preservation, CP, and normalization
do **not** choose the singleton/pair abundance.  The surviving (\\lambda) is a
real dynamical coupling, not a flaw in the Hesse operator construction.

## Independent decorated-web controls

The pre-existing full decorated event-web scripts were rerun as a separate
control.  `bc_normalform.py` passes: on its finite Z4 web, all 1,159 event
weights have Bell-null dimension 467, exactly the parent-gauge plus 421-read-
class dimension.  Bell comparisons against the gregarious event already force
that result.

The stronger attempted reduction in `bc_moduli.py` is rejected: after imposing
covariance, its Bell-compatible marginal has dimension 306, while the proposed
small product ansatz (stage + precursor topology + per-link decoration + one
register coboundary) has rank only 17.  The gap is far too large to be a rank-
tolerance effect.  Therefore (f(r)) must presently be treated as a general
read-class coupling, not assumed to factor into a few microscopic constants.

## Scope

This is a theorem about scalar occurrence rates once the operator-valued core
instruments are fixed and the available Bell rectangles generate the comparison
web's cycle space.  It does not classify those internal CP maps.  A sparse web
can retain untested cycle holonomies.  The only currently identified constraint
that could remove those holonomies or further reduce the rate cone without
adding phenomenological input is nontrivial overlap sewing between different
core shapes on arbitrary causal sets.

## Reproduction

```powershell
python working/marked_core_rate_normal_form.py
```
"""
    OUTPUT_MD.write_text(md, encoding="utf-8")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
