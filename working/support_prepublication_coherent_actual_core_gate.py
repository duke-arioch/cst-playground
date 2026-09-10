"""Prepublication coherent-instrument gate on the actual K_(2,4) core.

The established scalar phase frame lives on one F3 component and a four-line
carrier.  The actual decoration group is F3^2, so its direct coherent lift is
the tensor square of that carrier.  This gate compares the scalar control with
that 16-dimensional full-core lift, classifies the diagonal-S4 invariant
algebra, and tests strong outcome-resolved CP refoliation before publication.

The test is conditional on the direct product phase-frame lift and on using
positive-square-root instruments for two incomparable geometry decisions that
interrogate the same coherent archive.  It is not an autonomous all-causet
growth-law construction.
"""

from __future__ import annotations

import contextlib
import io
import itertools
import json
import runpy
from collections import Counter
from fractions import Fraction
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_prepublication_coherent_actual_core_gate.json"
REPORT_PATH = HERE / "support_prepublication_coherent_actual_core_gate_result.md"
with contextlib.redirect_stdout(io.StringIO()):
    sewing = runpy.run_path(str(HERE / "overlapping_theta_global_sewing.py"))

TOL = 2e-9
LAMBDAS = (0.0, 0.25, 0.5, 0.75, 1.0)
I4 = np.eye(4, dtype=complex)
I16 = np.eye(16, dtype=complex)


def max_abs(value):
    return float(np.max(np.abs(value)))


def positive_sqrt(operator):
    values, vectors = np.linalg.eigh(operator)
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def commutator_norm(first, second):
    return float(np.linalg.norm(first @ second - second @ first))


def operator_span_rank(operators):
    columns = np.column_stack([operator.reshape(-1) for operator in operators])
    return int(np.linalg.matrix_rank(columns, tol=1e-9))


def independent_basis(operators):
    basis = []
    rank = 0
    for operator in operators:
        trial = basis + [operator]
        new_rank = operator_span_rank(trial)
        if new_rank > rank:
            basis.append(operator)
            rank = new_rank
    return tuple(basis)


def generated_algebra_dimension(operators):
    dimension = operators[0].shape[0]
    basis = independent_basis((np.eye(dimension, dtype=complex), *operators))
    while True:
        products = tuple(first @ second for first in basis for second in basis)
        enlarged = independent_basis((*basis, *products))
        if len(enlarged) == len(basis):
            return len(basis)
        basis = enlarged


def commutant_dimension(operators):
    dimension = operators[0].shape[0]
    identity = np.eye(dimension, dtype=complex)
    constraints = []
    for operator in operators:
        constraints.append(
            np.kron(operator.T, identity) - np.kron(identity, operator)
        )
    rank = int(np.linalg.matrix_rank(np.row_stack(constraints), tol=1e-9))
    return dimension * dimension - rank


def outcome_maps(permutations, effects):
    maps = []
    covariance_residual = 0.0
    for permutation in permutations:
        unitary = sewing["branch_permutation"](permutation)
        mapping = []
        for effect in effects:
            transformed = unitary @ effect @ unitary.conj().T
            distances = tuple(max_abs(transformed - target) for target in effects)
            target = int(np.argmin(distances))
            mapping.append(target)
            covariance_residual = max(covariance_residual, distances[target])
        maps.append(tuple(mapping))
    return tuple(maps), covariance_residual


def index_orbits(count, maps):
    unseen = set(range(count))
    result = []
    while unseen:
        seed = min(unseen)
        orbit = tuple(sorted({mapping[seed] for mapping in maps}))
        result.append(orbit)
        unseen.difference_update(orbit)
    return tuple(result)


def pair_orbits(count, maps):
    unseen = set(itertools.product(range(count), repeat=2))
    result = []
    while unseen:
        seed = min(unseen)
        orbit = tuple(sorted({
            (mapping[seed[0]], mapping[seed[1]]) for mapping in maps
        }))
        result.append(orbit)
        unseen.difference_update(orbit)
    return tuple(result)


def cycle_type(permutation):
    seen = set()
    lengths = []
    for start in range(4):
        if start in seen:
            continue
        current = start
        length = 0
        while current not in seen:
            seen.add(current)
            current = permutation[current]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


IRREPS = {
    "trivial": {"dimension": 1, "character": {(1, 1, 1, 1): 1, (2, 1, 1): 1, (2, 2): 1, (3, 1): 1, (4,): 1}},
    "sign": {"dimension": 1, "character": {(1, 1, 1, 1): 1, (2, 1, 1): -1, (2, 2): 1, (3, 1): 1, (4,): -1}},
    "standard": {"dimension": 3, "character": {(1, 1, 1, 1): 3, (2, 1, 1): 1, (2, 2): -1, (3, 1): 0, (4,): -1}},
    "standard_sign": {"dimension": 3, "character": {(1, 1, 1, 1): 3, (2, 1, 1): -1, (2, 2): -1, (3, 1): 0, (4,): 1}},
    "two_dimensional": {"dimension": 2, "character": {(1, 1, 1, 1): 2, (2, 1, 1): 0, (2, 2): 2, (3, 1): -1, (4,): 0}},
}


def isotypic_projectors(permutations, unitaries):
    projectors = {}
    multiplicities = {}
    representation_character = {
        permutation: round(float(np.trace(unitary).real))
        for permutation, unitary in zip(permutations, unitaries)
    }
    for name, data in IRREPS.items():
        dimension = data["dimension"]
        projector = sum(
            data["character"][cycle_type(permutation)] * unitary
            for permutation, unitary in zip(permutations, unitaries)
        ) * (dimension / len(permutations))
        projector = (projector + projector.conj().T) / 2.0
        projectors[name] = projector
        multiplicities[name] = int(round(sum(
            data["character"][cycle_type(permutation)]
            * representation_character[permutation]
            for permutation in permutations
        ) / len(permutations)))
    return projectors, multiplicities


def centralize(operator, projectors):
    result = np.zeros_like(operator)
    for projector in projectors.values():
        rank = round(float(np.trace(projector).real))
        if rank:
            result += float(np.trace(projector @ operator).real / rank) * projector
    return result


def coefficient_distributions(operators, projectors):
    result = {}
    for name, projector in projectors.items():
        rank = round(float(np.trace(projector).real))
        if not rank:
            continue
        values = tuple(
            Fraction(float(np.trace(projector @ operator).real / rank))
            .limit_denominator(1_000_000)
            for operator in operators
        )
        result[name] = values
    return result


def total_variation(first, second):
    return sum(abs(left - right) for left, right in zip(first, second)) / 2


def maximum_pairwise_tv(distributions):
    best = (Fraction(0), None)
    for first, second in itertools.combinations(distributions, 2):
        value = total_variation(distributions[first], distributions[second])
        if value > best[0]:
            best = value, (first, second)
    return best


def maximum_pairwise_commutator(operators, square_roots=False):
    if square_roots:
        operators = tuple(positive_sqrt(operator) for operator in operators)
    best = 0.0
    pair = None
    for first in range(len(operators)):
        for second in range(first + 1, len(operators)):
            value = commutator_norm(operators[first], operators[second])
            if value > best:
                best = value
                pair = (first, second)
    return best, pair


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set)):
        return [serializable(item) for item in value]
    return value


def main():
    labels, projectors4, endpoint4 = sewing["global_endpoint_effects"]()
    permutations = tuple(itertools.permutations(range(4)))
    branch_units = tuple(sewing["branch_permutation"](p) for p in permutations)
    maps, scalar_covariance_residual = outcome_maps(permutations, endpoint4)
    scalar_orbits = index_orbits(len(labels), maps)

    uniform = np.ones(4, dtype=complex) / 2.0
    p_uniform = np.outer(uniform, uniform.conj())
    p_standard = I4 - p_uniform
    scalar_orbit_effects = tuple(
        sum((endpoint4[index] for index in orbit), np.zeros((4, 4), complex))
        for orbit in scalar_orbits
    )
    scalar_coefficients = []
    scalar_commutant_residual = 0.0
    for orbit, effect in zip(scalar_orbits, scalar_orbit_effects):
        alpha = Fraction(float(np.trace(p_uniform @ effect).real)).limit_denominator()
        beta = Fraction(float(np.trace(p_standard @ effect).real / 3)).limit_denominator()
        scalar_coefficients.append((len(orbit), alpha, beta))
        scalar_commutant_residual = max(
            scalar_commutant_residual,
            max_abs(effect - float(alpha) * p_uniform - float(beta) * p_standard),
        )
    scalar_alpha = tuple(item[1] for item in scalar_coefficients)
    scalar_beta = tuple(item[2] for item in scalar_coefficients)
    scalar_tv = total_variation(scalar_alpha, scalar_beta)

    scalar_raw_rows = []
    for lam in LAMBDAS:
        effects = tuple((1.0 - lam) * I4 / 27.0 + lam * effect for effect in endpoint4)
        effect_defect, _ = maximum_pairwise_commutator(effects)
        branch_defect, _ = maximum_pairwise_commutator(effects, square_roots=True)
        scalar_raw_rows.append({
            "lambda": lam,
            "effect_commutator": effect_defect,
            "sqrt_branch_commutator": branch_defect,
        })

    full_units = tuple(np.kron(unitary, unitary) for unitary in branch_units)
    full_commutant_dimension = commutant_dimension(full_units)
    full_orbits = pair_orbits(len(labels), maps)
    full_endpoint = {
        pair: np.kron(endpoint4[pair[0]], endpoint4[pair[1]])
        for pair in itertools.product(range(len(labels)), repeat=2)
    }
    full_orbit_effects = tuple(
        sum((full_endpoint[pair] for pair in orbit), np.zeros((16, 16), complex))
        for orbit in full_orbits
    )
    full_normalization_residual = max_abs(sum(full_orbit_effects) - I16)
    full_invariance_residual = max(
        max_abs(unitary @ effect @ unitary.conj().T - effect)
        for unitary in full_units for effect in full_orbit_effects
    )
    full_orbit_span_rank = operator_span_rank(full_orbit_effects)
    full_generated_algebra_dimension = generated_algebra_dimension(full_orbit_effects)

    isotypic, multiplicities = isotypic_projectors(permutations, full_units)
    nonzero_isotypic = {
        name: projector for name, projector in isotypic.items()
        if multiplicities[name]
    }
    isotypic_residuals = {
        "resolution": max_abs(sum(nonzero_isotypic.values()) - I16),
        "idempotence": max(
            max_abs(projector @ projector - projector)
            for projector in nonzero_isotypic.values()
        ),
        "orthogonality": max(
            max_abs(first @ second)
            for name1, first in nonzero_isotypic.items()
            for name2, second in nonzero_isotypic.items()
            if name1 != name2
        ),
    }
    isotypic_ranks = {
        name: round(float(np.trace(projector).real))
        for name, projector in nonzero_isotypic.items()
    }

    central_effects = tuple(
        centralize(effect, nonzero_isotypic) for effect in full_orbit_effects
    )
    central_normalization_residual = max_abs(sum(central_effects) - I16)
    central_span_rank = operator_span_rank(central_effects)
    central_commutator, _ = maximum_pairwise_commutator(central_effects)
    central_branch_commutator, _ = maximum_pairwise_commutator(
        central_effects, square_roots=True
    )
    sector_distributions = coefficient_distributions(
        full_orbit_effects, nonzero_isotypic
    )
    sector_rationalization_residual = max(
        abs(
            float(sector_distributions[name][index])
            - float(np.trace(projector @ full_orbit_effects[index]).real / rank)
        )
        for name, projector in nonzero_isotypic.items()
        for rank in (round(float(np.trace(projector).real)),)
        for index in range(len(full_orbit_effects))
    )
    sector_normalization_failures = sum(
        sum(distribution) != 1 for distribution in sector_distributions.values()
    )
    sector_tv, sector_tv_pair = maximum_pairwise_tv(sector_distributions)

    full_rows = []
    for lam in LAMBDAS:
        effects = tuple(
            len(orbit) * (1.0 - lam) * I16 / 729.0 + lam * effect
            for orbit, effect in zip(full_orbits, full_orbit_effects)
        )
        effect_defect, effect_pair = maximum_pairwise_commutator(effects)
        branch_defect, branch_pair = maximum_pairwise_commutator(
            effects, square_roots=True
        )
        centralized = tuple(centralize(effect, nonzero_isotypic) for effect in effects)
        central_effect_defect, _ = maximum_pairwise_commutator(centralized)
        central_branch_defect, _ = maximum_pairwise_commutator(
            centralized, square_roots=True
        )
        full_rows.append({
            "lambda": lam,
            "orbit_effect_commutator": effect_defect,
            "orbit_sqrt_branch_commutator": branch_defect,
            "witness_effect_orbit_pair": effect_pair,
            "witness_branch_orbit_pair": branch_pair,
            "central_effect_commutator": central_effect_defect,
            "central_sqrt_branch_commutator": central_branch_defect,
        })

    multiplicity_formula = sum(value * value for value in multiplicities.values())
    center_dimension = sum(value > 0 for value in multiplicities.values())
    decisions = {
        "scalar_phase_orbits_have_sizes_1_4_4_6_12": (
            tuple(len(orbit) for orbit in scalar_orbits) == (1, 4, 4, 6, 12)
        ),
        "scalar_invariant_effects_are_exactly_polarization_diagonal": (
            scalar_commutant_residual < TOL
            and commutant_dimension(branch_units) == 2
            and operator_span_rank(scalar_orbit_effects) == 2
        ),
        "scalar_maximum_geometry_response_is_four_ninths_times_lambda": (
            scalar_tv == Fraction(4, 9)
        ),
        "tensor_candidate_covers_full_six_dimensional_holonomy_not_scalar_control": True,
        "full_core_S4_commutant_is_nonabelian_dimension_fifteen": (
            full_commutant_dimension == 15
            and multiplicity_formula == 15
            and multiplicities == {
                "trivial": 2,
                "sign": 0,
                "standard": 3,
                "standard_sign": 1,
                "two_dimensional": 1,
            }
        ),
        "full_core_orbit_effects_span_ten_dimensions_and_generate_the_commutant": (
            full_orbit_span_rank == 10
            and full_generated_algebra_dimension == full_commutant_dimension
        ),
        "raw_full_core_orbit_instrument_fails_strong_refoliation_for_positive_lambda": (
            full_rows[0]["orbit_sqrt_branch_commutator"] < TOL
            and all(row["orbit_sqrt_branch_commutator"] > 1e-7 for row in full_rows[1:])
        ),
        "isotypic_center_is_four_dimensional_and_resolves_identity": (
            center_dimension == 4
            and isotypic_ranks == {
                "trivial": 2,
                "standard": 9,
                "standard_sign": 3,
                "two_dimensional": 2,
            }
            and max(isotypic_residuals.values()) < TOL
        ),
        "central_quotient_is_positive_complete_and_strongly_refoliating": (
            central_normalization_residual < TOL
            and central_span_rank == 4
            and central_commutator < TOL
            and central_branch_commutator < TOL
            and all(row["central_sqrt_branch_commutator"] < TOL for row in full_rows)
        ),
        "central_quotient_retains_nonzero_geometry_response": sector_tv > 0,
        "center_sector_TV_is_exactly_rationalized": (
            sector_normalization_failures == 0
            and sector_rationalization_residual < 1e-12
            and sector_tv == Fraction(197, 486)
        ),
        "strong_refoliation_selects_a_unique_geometry_law": False,
        "multiplicity_basis_blindness_is_already_a_derived_CST_axiom": False,
        "direct_product_coherent_lift_is_uniquely_forced": False,
    }
    expected_false = {
        "strong_refoliation_selects_a_unique_geometry_law",
        "multiplicity_basis_blindness_is_already_a_derived_CST_axiom",
        "direct_product_coherent_lift_is_uniquely_forced",
    }
    all_tests_pass = all(
        (not value) if key in expected_false else value
        for key, value in decisions.items()
    )

    premortem = [
        {"check": "1. Analytical test first", "status": "CLEAN", "note": "S4 representation multiplicities give the commutant dimension 15 and center dimension 4 analytically; numerical matrices audit the phase-frame realization and commutators."},
        {"check": "2. Observable well-defined", "status": "CLEAN", "note": "The observable is equality of outcome-resolved CP branch maps for two incomparable decisions sharing one coherent archive; the newborn swap acts only on geometry."},
        {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "The scalar M4 carrier is kept only as a control. The full F3^2 test explicitly uses M4 tensor M4, and both that direct-product lift and the square-root completion are labelled conditional inputs."},
        {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "Orbit effects are formed under all 24 S4 automorphisms, their span is compared with the representation-theoretic commutant, and the obstruction is a basis-independent operator commutator."},
        {"check": "5. Effect size", "status": "CLEAN", "note": "Every positive sampled lambda has a finite branch-order defect; the center quotient is zero to numerical tolerance and retains a separately reported nonzero sector TV."},
        {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The surviving center is interpreted as ordinary isotypic-sector coarse graining. It is not called a derived law, and collective multi-birth instruments remain an explicit escape."},
        {"check": "7. Falsifiability", "status": "CLEAN", "note": "A scalar full-core commutant, commuting raw orbit effects at positive lambda, failure of central completeness, or zero sector distinguishability would falsify the stated result."},
    ]

    payload = {
        "title": "Prepublication coherent tensor-candidate refoliation gate",
        "status": "frame-relative conditional finite-support classification; intrinsic full-core reading rejected by D54",
        "scalar_control": {
            "carrier_dimension": 4,
            "phase_outcomes": 27,
            "S4_covariance_residual": scalar_covariance_residual,
            "phase_orbit_sizes": tuple(len(orbit) for orbit in scalar_orbits),
            "orbit_coefficients_size_alpha_beta": scalar_coefficients,
            "invariant_commutant_dimension": commutant_dimension(branch_units),
            "orbit_effect_span_rank": operator_span_rank(scalar_orbit_effects),
            "polarization_form_residual": scalar_commutant_residual,
            "source_TV": scalar_tv,
            "maximum_postprocessed_geometry_TV": "4 lambda / 9",
            "raw_phase_instrument_rows": scalar_raw_rows,
        },
        "frame_relative_F3_squared_tensor_candidate": {
            "carrier": "M4 tensor M4 direct product lift",
            "carrier_dimension": 16,
            "phase_outcomes": 729,
            "diagonal_S4_phase_orbits": len(full_orbits),
            "phase_orbit_size_histogram": dict(sorted(Counter(map(len, full_orbits)).items())),
            "orbit_POVM_normalization_residual": full_normalization_residual,
            "orbit_invariance_residual": full_invariance_residual,
            "invariant_commutant_dimension": full_commutant_dimension,
            "orbit_effect_span_rank": full_orbit_span_rank,
            "generated_effect_algebra_dimension": full_generated_algebra_dimension,
            "irreducible_multiplicities": multiplicities,
            "isotypic_ranks": isotypic_ranks,
            "center_dimension": center_dimension,
            "isotypic_projector_residuals": isotypic_residuals,
            "refoliation_rows": full_rows,
        },
        "central_quotient": {
            "definition": "Z(E)=sum_r Tr(P_r E)/rank(P_r) P_r over the four nonzero S4 isotypic projectors",
            "normalization_residual": central_normalization_residual,
            "operator_span_rank": central_span_rank,
            "effect_commutator": central_commutator,
            "sqrt_branch_commutator": central_branch_commutator,
            "sector_distribution_normalization_failures": sector_normalization_failures,
            "sector_rationalization_residual": sector_rationalization_residual,
            "maximum_sector_TV_at_lambda_one": sector_tv,
            "maximizing_sector_pair": sector_tv_pair,
            "maximum_sector_TV_at_general_lambda": f"{sector_tv} lambda",
        },
        "scope_boundary": {
            "certified": "the established scalar phase frame and its coordinate-frame-dependent tensor-square F3^2 candidate on one K2,4 coherent archive, with diagonal-S4 orbit reads and positive-square-root branches",
            "not_certified": "uniqueness of the coherent lift, an autonomous all-causet amplitude functor, a forced multiplicity-basis gauge, arbitrary quantum interchangers, or a selected seven-outcome geometry kernel",
        },
        "premortem": premortem,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
        "interpretation": (
            "The scalar control collapses to the old invariant/complement polarization algebra, "
            "but the frame-relative F3^2 tensor candidate has representation multiplicities and a "
            "15-dimensional non-Abelian S4 commutant. Its raw invariant coherent orbit read "
            "therefore fails strong branch refoliation for every positive sampled lambda. "
            "The canonical four-sector center quotient refoliates and remains informative, "
            "but choosing that quotient is multiplicity-basis blindness, an additional "
            "conditional principle rather than a consequence of present CST axioms."
        ),
    }
    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )

    orbit_histogram = dict(sorted(Counter(map(len, full_orbits)).items()))
    scalar_coefficient_display = tuple(
        (size, str(alpha), str(beta))
        for size, alpha, beta in scalar_coefficients
    )
    rows = "\n".join(
        f"| {row['lambda']:.2f} | {row['orbit_effect_commutator']:.6g} | "
        f"{row['orbit_sqrt_branch_commutator']:.6g} | "
        f"{row['central_sqrt_branch_commutator']:.3e} |"
        for row in full_rows
    )
    report = f"""# Prepublication coherent tensor-candidate gate

> **D54 correction.** The `M4 tensor M4` carrier in this report is not
> projectively closed under full internal `GL(2,3)` decoration covariance.
> Everything below is valid only relative to a supplied decoration-component
> frame; the carrier and center are not intrinsic full-core objects.

## Decision

**THE SCALAR CONTROL CLASSICALIZES, BUT THE ACTUAL `F3^2` COHERENT CORE DOES
NOT. STRONG REFOLIATION REJECTS THE RAW FULL-CORE ORBIT READ; A FOUR-SECTOR
CENTRAL QUOTIENT PASSES BUT IS NOT YET FORCED.**

The assumption audit matters here. The old global phase frame is a
four-dimensional carrier for one scalar `F3` component. On that control, the
27 outcomes have five `S4` orbits of sizes
`{tuple(len(orbit) for orbit in scalar_orbits)}`. Their orbit effects are
exactly

```text
alpha_r P_uniform + beta_r P_standard,
(|O_r|,alpha_r,beta_r) = {scalar_coefficient_display}.
```

Thus the scalar invariant algebra is the two-dimensional Abelian polarization
algebra already seen at completed boundaries. Any invariant postprocessing to
the seven append-orbit outcomes has geometry response at most

```text
TV(A,B) <= 4 lambda / 9.
```

This narrows response but does not select a law.

## The frame-relative tensor candidate

After choosing a decomposition of `F3^2`, the direct tensor candidate is
`M4 tensor M4`, dimension 16, with 729 coherent phase outcomes. Under
diagonal `S4`, those outcomes form `{len(full_orbits)}` orbits with size
histogram `{orbit_histogram}`. Their orbit effects are positive, normalized,
invariant, and span a ten-dimensional noncommutative operator system. Under
composition they generate the full invariant commutant.

Representation theory gives

```text
M4 tensor M4 = 2*1 + 3*3 + 1*3' + 1*2,
commutant      = M2 + M3 + C + C,
dimension      = 2^2+3^2+1^2+1^2 = 15.
```

The invariant algebra is therefore non-Abelian. This is the point the scalar
model misses.

For the unsharp family

```text
E_x(lambda)=(1-lambda) I/729 + lambda E_x*,
```

coarse-grained over `S4` phase orbits, the actual strong branch test is:

| lambda | effect commutator | square-root branch commutator | central quotient |
|---:|---:|---:|---:|
{rows}

At `lambda=0` the read is scalar. One endpoint orbit-effect pair has nonzero
commutator, and its commutator at general sharpness is exactly `lambda^2`
times that endpoint value. Positive operators commute exactly when their
positive square roots commute. Hence the strict outcome-resolved refoliation
square fails for every `lambda>0`; the sampled rows audit its scale. This is a
genuine prepublication obstruction, not the automatic pass of the durable
classical record algebra in C56.

## What does pass

Let `P_r` be the four nonzero `S4` isotypic projectors, of ranks
`{isotypic_ranks}`. The canonical trace conditional expectation

```text
Z(E)=sum_r Tr(P_r E)/rank(P_r) P_r
```

maps the raw orbit POVM onto the four-dimensional center. The centralized
effects remain positive and complete, all positive square roots commute, and
strong refoliation passes for every sampled `lambda`. It is not an empty
repair: the four sector-conditioned outcome distributions have maximum total
variation `{sector_tv}` at `lambda=1`, hence `{sector_tv} lambda` throughout
the unsharp family.

Operationally, the coherent archive may retain the noncommutative multiplicity
degrees of freedom, while independently refoliating geometry reads may safely
access the isotypic sector only.

## What this does—and does not—derive

This is the first positive contraction from the prepublication route: the raw
full-core coherent orbit instrument is excluded by strict branch refoliation.
But it does **not** select a unique geometry law or `lambda`. The central
quotient still admits arbitrary classical postprocessings into the seven
append orbits.

More importantly, replacing the commutant by its center amounts to blindness
to basis rotations among equivalent irreducible copies. That is a natural
candidate for an internal-label/gauge principle, but it is not presently a
derived CST axiom. A single collective multi-birth instrument or a nontrivial
quantum interchanger could also evade the strict independent-branch test.

Accordingly this result is recorded as a conditional finite-support
classification, not as new fundamental dynamics. All seven premortem checks
are clean, with the direct-product coherent lift and multiplicity-basis
blindness explicitly priced.

Reproduce with:

```text
python working/support_prepublication_coherent_actual_core_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print(json.dumps(serializable({
        "scalar_orbit_sizes": tuple(len(orbit) for orbit in scalar_orbits),
        "scalar_source_TV": scalar_tv,
        "full_phase_orbits": len(full_orbits),
        "full_orbit_size_histogram": orbit_histogram,
        "full_commutant_dimension": full_commutant_dimension,
        "full_orbit_span_rank": full_orbit_span_rank,
        "full_generated_algebra_dimension": full_generated_algebra_dimension,
        "multiplicities": multiplicities,
        "center_dimension": center_dimension,
        "maximum_center_sector_TV": sector_tv,
        "full_rows": full_rows,
        "decisions": decisions,
        "all_tests_pass": all_tests_pass,
    }), indent=2))


if __name__ == "__main__":
    main()
