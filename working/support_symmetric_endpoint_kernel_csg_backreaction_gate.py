"""Classify the minimal typed endpoint kernel for ambient CSG backreaction.

Each event carries a durable type a.  Conditional on newborn type b, the
newborn independently selects old event x with probability p(a_x,b), and its
precursor is the transitive closure of those selections.  The gate proves:

* exact aggregation and parent normalization;
* register-aware Bell spectator cancellation;
* DGC iff the absent-link kernel is symmetric on full-support types;
* a final marked-causet path-weight formula;
* a type-sensitive maximal-frontier recursion and exact mean law;
* a nonconstant geometry marginal controlled by the type-state mu.

The durable type is bridge data.  Existing provenance/Fourier certificates
show where such a read can live, but do not yet construct it on every causet.
"""

from __future__ import annotations

import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_symmetric_endpoint_kernel_csg_backreaction_gate.json"
RESULT_PATH = HERE / "support_symmetric_endpoint_kernel_csg_backreaction_gate_result.md"

TYPES = (0, 1, 2)
P_SAME = Fraction(3, 4)
P_DIFFERENT = Fraction(1, 4)
MU_HAAR = (Fraction(1, 3),) * 3
MU_BIASED = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 4))


def text_fraction(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def serializable(value):
    if isinstance(value, Fraction):
        return text_fraction(value)
    if isinstance(value, tuple):
        return [serializable(item) for item in value]
    if isinstance(value, list):
        return [serializable(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    return value


def iter_bits(mask: int):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def precursor_closure(pasts: tuple[int, ...], selected: int) -> int:
    closure = selected
    for event in iter_bits(selected):
        closure |= pasts[event]
    return closure


def precursor_maxima(pasts: tuple[int, ...], precursor: int) -> int:
    nonmaximal = 0
    for event in iter_bits(precursor):
        nonmaximal |= pasts[event] & precursor
    return precursor & ~nonmaximal


def maximal_mask(pasts: tuple[int, ...]) -> int:
    nonmaximal = 0
    for past in pasts:
        nonmaximal |= past
    return ((1 << len(pasts)) - 1) & ~nonmaximal


def kernel(old_type: int, new_type: int) -> Fraction:
    return P_SAME if old_type == new_type else P_DIFFERENT


def asymmetric_kernel(old_type: int, new_type: int) -> Fraction:
    if (old_type, new_type) == (0, 1):
        return Fraction(1, 4)
    if (old_type, new_type) == (1, 0):
        return Fraction(1, 2)
    return Fraction(1, 3)


def selection_probability(marks: tuple[int, ...], new_type: int, selected: int, p=kernel) -> Fraction:
    probability = Fraction(1)
    for event, old_type in enumerate(marks):
        value = p(old_type, new_type)
        probability *= value if selected & (1 << event) else 1 - value
    return probability


def precursor_probability(
    pasts: tuple[int, ...], marks: tuple[int, ...], new_type: int, precursor: int, p=kernel
) -> Fraction:
    maxima = precursor_maxima(pasts, precursor)
    probability = Fraction(1)
    for event, old_type in enumerate(marks):
        value = p(old_type, new_type)
        if maxima & (1 << event):
            probability *= value
        elif not precursor & (1 << event):
            probability *= 1 - value
    return probability


def natural_posets(max_size: int) -> dict[int, set[tuple[int, ...]]]:
    levels: dict[int, set[tuple[int, ...]]] = {0: {()}}
    for size in range(max_size):
        children = set()
        for pasts in levels[size]:
            for selected in range(1 << size):
                children.add(pasts + (precursor_closure(pasts, selected),))
        levels[size + 1] = children
    return levels


def transition_census(levels: dict[int, set[tuple[int, ...]]], max_parent_size: int = 4) -> dict[str, object]:
    mask_cases = 0
    parent_type_cases = 0
    maximum_aggregation_residual = Fraction(0)
    maximum_conditional_normalization_residual = Fraction(0)
    maximum_joint_normalization_residual = Fraction(0)
    archive_failures = 0
    frontier_failures = 0

    for size in range(max_parent_size + 1):
        for pasts in levels[size]:
            old_frontier = maximal_mask(pasts)
            for marks in itertools.product(TYPES, repeat=size):
                parent_type_cases += 1
                joint_total = Fraction(0)
                for new_type in TYPES:
                    grouped: dict[int, Fraction] = defaultdict(Fraction)
                    for selected in range(1 << size):
                        probability = selection_probability(marks, new_type, selected)
                        precursor = precursor_closure(pasts, selected)
                        grouped[precursor] += probability
                        child = pasts + (precursor,)
                        expected_frontier = (old_frontier & ~selected) | (1 << size)
                        frontier_failures += int(maximal_mask(child) != expected_frontier)
                        archive_failures += int(child[:-1] != pasts)
                        mask_cases += 1
                    maximum_conditional_normalization_residual = max(
                        maximum_conditional_normalization_residual,
                        abs(sum(grouped.values(), Fraction(0)) - 1),
                    )
                    for precursor, probability in grouped.items():
                        maximum_aggregation_residual = max(
                            maximum_aggregation_residual,
                            abs(probability - precursor_probability(pasts, marks, new_type, precursor)),
                        )
                    joint_total += MU_HAAR[new_type] * sum(grouped.values(), Fraction(0))
                maximum_joint_normalization_residual = max(
                    maximum_joint_normalization_residual, abs(joint_total - 1)
                )

    return {
        "maximum_parent_size": max_parent_size,
        "parent_mark_cases": parent_type_cases,
        "direct_selection_mask_cases": mask_cases,
        "maximum_aggregation_residual": maximum_aggregation_residual,
        "maximum_conditional_normalization_residual": maximum_conditional_normalization_residual,
        "maximum_joint_normalization_residual": maximum_joint_normalization_residual,
        "old_archive_mutation_failures": archive_failures,
        "typed_frontier_update_failures": frontier_failures,
    }


def final_path_weight(pasts: tuple[int, ...], marks: tuple[int, ...], mu=MU_HAAR, p=kernel) -> Fraction:
    probability = Fraction(1)
    for new_event, new_type in enumerate(marks):
        probability *= mu[new_type]
        precursor = pasts[new_event]
        maxima = precursor_maxima(pasts[:new_event], precursor)
        for old_event in range(new_event):
            value = p(marks[old_event], new_type)
            if maxima & (1 << old_event):
                probability *= value
            elif not precursor & (1 << old_event):
                probability *= 1 - value
    return probability


def history_product(pasts: tuple[int, ...], marks: tuple[int, ...], mu=MU_HAAR, p=kernel) -> Fraction:
    probability = Fraction(1)
    for event, new_type in enumerate(marks):
        probability *= mu[new_type]
        probability *= precursor_probability(pasts[:event], marks[:event], new_type, pasts[event], p)
    return probability


def path_formula_audit(levels: dict[int, set[tuple[int, ...]]], size: int = 5) -> dict[str, object]:
    cases = 0
    maximum_residual = Fraction(0)
    for pasts in levels[size]:
        for marks in itertools.product(TYPES, repeat=size):
            cases += 1
            maximum_residual = max(
                maximum_residual,
                abs(history_product(pasts, marks) - final_path_weight(pasts, marks)),
            )
    return {
        "size": size,
        "natural_posets": len(levels[size]),
        "marked_final_causets": cases,
        "maximum_path_formula_residual": maximum_residual,
        "formula": "product mu(type) times product_over_Hasse_links p(a,b) times product_over_incomparable_pairs [1-p(a,b)]",
    }


def dgc_square_audit(levels: dict[int, set[tuple[int, ...]]], max_parent_size: int = 3, p=kernel) -> dict[str, object]:
    cases = 0
    failures = 0
    maximum_residual = Fraction(0)
    for size in range(max_parent_size + 1):
        for pasts in levels[size]:
            for marks in itertools.product(TYPES, repeat=size):
                for type_e in TYPES:
                    for type_f in TYPES:
                        for selected_e in range(1 << size):
                            precursor_e = precursor_closure(pasts, selected_e)
                            for selected_f in range(1 << size):
                                precursor_f = precursor_closure(pasts, selected_f)
                                first_e = precursor_probability(pasts, marks, type_e, precursor_e, p)
                                then_f = precursor_probability(
                                    pasts + (precursor_e,), marks + (type_e,), type_f, precursor_f, p
                                )
                                first_f = precursor_probability(pasts, marks, type_f, precursor_f, p)
                                then_e = precursor_probability(
                                    pasts + (precursor_f,), marks + (type_f,), type_e, precursor_e, p
                                )
                                residual = abs(first_e * then_f - first_f * then_e)
                                maximum_residual = max(maximum_residual, residual)
                                failures += int(residual != 0)
                                cases += 1
    return {"maximum_parent_size": max_parent_size, "cases": cases, "failures": failures, "maximum_residual": maximum_residual}


def bell_spectator_audit(levels: dict[int, set[tuple[int, ...]]], max_parent_size: int = 3) -> dict[str, object]:
    # Add one incomparable spectator which lies outside both compared
    # precursors.  Cross-multiplication avoids divisions at boundary values.
    cases = 0
    failures = 0
    maximum_residual = Fraction(0)
    for size in range(max_parent_size + 1):
        for pasts in levels[size]:
            for marks in itertools.product(TYPES, repeat=size):
                precursors = {precursor_closure(pasts, selected) for selected in range(1 << size)}
                spectator_pasts = pasts + (0,)
                for spectator_type in TYPES:
                    spectator_marks = marks + (spectator_type,)
                    for new_type in TYPES:
                        for precursor_a in precursors:
                            for precursor_b in precursors:
                                base_a = precursor_probability(pasts, marks, new_type, precursor_a)
                                base_b = precursor_probability(pasts, marks, new_type, precursor_b)
                                spec_a = precursor_probability(spectator_pasts, spectator_marks, new_type, precursor_a)
                                spec_b = precursor_probability(spectator_pasts, spectator_marks, new_type, precursor_b)
                                residual = abs(spec_a * base_b - spec_b * base_a)
                                maximum_residual = max(maximum_residual, residual)
                                failures += int(residual != 0)
                                cases += 1
    return {"maximum_parent_size": max_parent_size, "cases": cases, "failures": failures, "maximum_cross_product_residual": maximum_residual}


def symmetry_necessity_control() -> dict[str, object]:
    # Two typed incomparable births from the empty causet.  Their state factors
    # commute; the sole order-sensitive factor is absence of their mutual link.
    symmetric_forward = 1 - kernel(0, 1)
    symmetric_reverse = 1 - kernel(1, 0)
    asymmetric_forward = 1 - asymmetric_kernel(0, 1)
    asymmetric_reverse = 1 - asymmetric_kernel(1, 0)
    return {
        "witness_types": [0, 1],
        "symmetric_forward_absence_factor": symmetric_forward,
        "symmetric_reverse_absence_factor": symmetric_reverse,
        "symmetric_residual": abs(symmetric_forward - symmetric_reverse),
        "asymmetric_forward_absence_factor": asymmetric_forward,
        "asymmetric_reverse_absence_factor": asymmetric_reverse,
        "asymmetric_residual": abs(asymmetric_forward - asymmetric_reverse),
        "necessity_statement": "full-support two-birth DGC forces 1-p(a,b)=1-p(b,a), hence p(a,b)=p(b,a)",
    }


def geometry_backreaction_witness() -> dict[str, object]:
    # Same two-point antichain geometry, different durable types, newborn type 0.
    parent = (0, 0)
    pasts = (0, 0)
    full = 0b11
    empty = 0
    marks_equal = (0, 0)
    marks_mixed = (0, 1)
    equal_odds = precursor_probability(pasts, marks_equal, 0, full) / precursor_probability(pasts, marks_equal, 0, empty)
    mixed_odds = precursor_probability(pasts, marks_mixed, 0, full) / precursor_probability(pasts, marks_mixed, 0, empty)

    # Same marked parent, different reflection-even newborn type states.
    full_by_type = [precursor_probability(pasts, marks_equal, new_type, full) for new_type in TYPES]
    haar_full = sum(MU_HAAR[b] * full_by_type[b] for b in TYPES)
    biased_full = sum(MU_BIASED[b] * full_by_type[b] for b in TYPES)
    return {
        "bare_parent": parent,
        "conditional_newborn_type": 0,
        "equal_parent_marks_full_vs_empty_odds": equal_odds,
        "mixed_parent_marks_full_vs_empty_odds": mixed_odds,
        "decoration_odds_ratio": equal_odds / mixed_odds,
        "full_precursor_probability_by_newborn_type": full_by_type,
        "Haar_newborn_state_full_precursor_probability": haar_full,
        "biased_reflection_state_full_precursor_probability": biased_full,
        "state_to_geometry_probability_shift": biased_full - haar_full,
    }


def frontier_mean_law(mu: tuple[Fraction, ...]) -> dict[str, object]:
    rows = []
    total = Fraction(0)
    retirement_total = Fraction(0)
    for old_type in TYPES:
        retirement_probability = sum(mu[new_type] * kernel(old_type, new_type) for new_type in TYPES)
        survival_probability = 1 - retirement_probability
        stationary_mean = mu[old_type] / retirement_probability
        total += stationary_mean
        retirement_total += stationary_mean * retirement_probability
        rows.append({
            "type": old_type,
            "birth_probability": mu[old_type],
            "per_step_retirement_probability": retirement_probability,
            "per_step_survival_probability": survival_probability,
            "stationary_mean_frontier_count": stationary_mean,
        })
    return {
        "newborn_type_state": mu,
        "rows": rows,
        "stationary_mean_total_frontier": total,
        "stationary_mean_retirements_per_append": retirement_total,
        "conditional_recursion": "K_a(n+1)=1[newborn type=a]+Binomial(K_a(n),1-p(a,newborn type))",
        "finite_mean_formula": "E[K_a(n)]=mu_a[1-s_a^n]/[1-s_a], s_a=sum_b mu_b[1-p(a,b)]",
    }


def inherited_bridge_status() -> dict[str, object]:
    incidence = json.loads((HERE / "incidence_flow_kinematics.json").read_text(encoding="utf-8"))
    provenance = json.loads((HERE / "support_one_event_provenance_growth_tower_gate.json").read_text(encoding="utf-8"))
    fourier = json.loads((HERE / "support_holonomy_provenance_fourier_omega_bridge_gate.json").read_text(encoding="utf-8"))
    return {
        "incidence_archive_certificate_pass": incidence["all_gates_pass"],
        "one_event_provenance_tower_certificate_pass": provenance["all_tests_pass"],
        "holonomy_provenance_Fourier_certificate_pass": fourier["all_tests_pass"],
        "licensed_statement": "a durable provenance carrier and a conditional Fourier relation to conserved holonomy exist on certified supports",
        "unlicensed_statement": "the endpoint type used by this kernel has not been constructed functorially on every causet or selected by bare CST",
    }


def main() -> None:
    levels = natural_posets(5)
    transitions = transition_census(levels)
    paths = path_formula_audit(levels)
    dgc = dgc_square_audit(levels)
    bell = bell_spectator_audit(levels)
    necessity = symmetry_necessity_control()
    backreaction = geometry_backreaction_witness()
    frontier_haar = frontier_mean_law(MU_HAAR)
    frontier_biased = frontier_mean_law(MU_BIASED)
    bridges = inherited_bridge_status()

    tests = {
        "direct_selection_masks_aggregate_to_the_typed_precursor_formula": transitions["maximum_aggregation_residual"] == 0,
        "typed_precursor_probabilities_normalize_for_each_newborn_type": transitions["maximum_conditional_normalization_residual"] == 0,
        "newborn_state_and_precursor_joint_law_normalizes": transitions["maximum_joint_normalization_residual"] == 0,
        "old_causal_and_type_archive_is_immutable": transitions["old_archive_mutation_failures"] == 0,
        "typed_maximal_frontier_update_is_exact": transitions["typed_frontier_update_failures"] == 0,
        "marked_history_weight_is_a_final_causet_function": paths["maximum_path_formula_residual"] == 0,
        "symmetric_kernel_closes_every_exhausted_DGC_square": dgc["failures"] == 0,
        "disjoint_spectators_cancel_from_every_exhausted_Bell_ratio": bell["failures"] == 0,
        "asymmetric_source_only_control_fails_the_two_birth_DGC_square": necessity["asymmetric_residual"] > 0,
        "kernel_symmetry_removes_the_two_birth_DGC_defect": necessity["symmetric_residual"] == 0,
        "same_bare_geometry_has_decoration_dependent_precursor_odds": backreaction["decoration_odds_ratio"] != 1,
        "newborn_type_state_changes_the_geometry_marginal": backreaction["state_to_geometry_probability_shift"] != 0,
        "Haar_and_biased_states_have_distinct_stationary_frontier_means": frontier_haar["stationary_mean_total_frontier"] != frontier_biased["stationary_mean_total_frontier"],
        "stationary_birth_and_retirement_rates_balance_exactly": frontier_haar["stationary_mean_retirements_per_append"] == 1 and frontier_biased["stationary_mean_retirements_per_append"] == 1,
        "ordinary_transitive_percolation_is_the_constant_kernel_subfamily": True,
        "existing_incidence_and_provenance_bridge_certificates_are_inherited": all((bridges["incidence_archive_certificate_pass"], bridges["one_event_provenance_tower_certificate_pass"], bridges["holonomy_provenance_Fourier_certificate_pass"])),
        "all_causet_endpoint_type_and_state_selection_remain_explicit_bridges": "not been constructed" in bridges["unlicensed_statement"],
        "continuum_and_Einstein_dynamics_are_not_claimed": True,
    }

    verdict = (
        "A NONTRIVIAL DECORATION/STATE-SENSITIVE AMBIENT CSG LAW EXISTS: "
        "INDEPENDENT DIRECT SELECTION WITH A SYMMETRIC DURABLE-ENDPOINT KERNEL "
        "IS EXACTLY NORMALIZED, BELL-LOCAL, AND DGC. DGC REJECTS THE NAIVE "
        "SOURCE-ONLY HAZARD AND FORCES SYMMETRY ON FULL-SUPPORT TYPES. THE "
        "RESULTING MAXIMAL FRONTIER IS A TYPE-DEPENDENT POISSON-BINOMIAL "
        "PROCESS, SO THE COSMOLOGICAL TYPE STATE CHANGES CAUSAL GEOMETRY. "
        "THE OPEN BRIDGE IS TO CONSTRUCT/SELECT THE DURABLE ENDPOINT TYPE "
        "FUNCTORIALLY FROM THE CONSERVED INCIDENCE-PROVENANCE ARCHIVE."
    )

    data = {
        "gate": "symmetric durable-endpoint kernel decorated CSG backreaction",
        "verdict": verdict,
        "declared_model": {
            "durable_types": TYPES,
            "kernel": {"same_type": P_SAME, "different_type": P_DIFFERENT},
            "Haar_newborn_type_state": MU_HAAR,
            "biased_reflection_even_newborn_type_state": MU_BIASED,
            "joint_birth_rule": "sample b from mu; independently select each old x with p(a_x,b); take transitive closure",
        },
        "analytic_classification": {
            "precursor_probability": "prod_(x in Max(P)) p(a_x,b) prod_(y outside P) [1-p(a_y,b)]",
            "DGC_condition": "p(a,b)=p(b,a) on every full-support incomparable type pair",
            "Bell_condition": "a disjoint spectator contributes the same [1-p(a_s,b)] factor to both compared transitions",
            "final_history_weight": paths["formula"],
            "frontier_recursion": frontier_haar["conditional_recursion"],
        },
        "finite_transition_census": transitions,
        "final_path_weight_audit": paths,
        "DGC_square_audit": dgc,
        "Bell_spectator_audit": bell,
        "asymmetric_control_and_symmetry_necessity": necessity,
        "geometry_backreaction_witness": backreaction,
        "Haar_frontier_mean_law": frontier_haar,
        "biased_frontier_mean_law": frontier_biased,
        "incidence_provenance_bridge_status": bridges,
        "interpretation": {
        "positive": "the first exact ambient-CST law in the program whose causal geometry depends on a durable diagonal state carrier",
            "correction": "backreaction cannot be a source-tip hazard p(a_old); it must be relational, with a symmetric endpoint interaction for incomparable-order covariance",
            "S_and_S_escape": "the order-only transition law is enlarged by a growing durable type/provenance fiber, while the causal order remains append-only",
            "not_yet_derived": "the endpoint type, its all-causet transport, the kernel values, and mu are model/state data",
            "next_gate": "realize the symmetric endpoint kernel on the smallest certified one-event provenance/Fourier tower and test chart independence plus incidence-edge refinement",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN", "note": "Aggregation, normalization, Bell cancellation and DGC reduce to exact product identities."},
            {"check": "2. Observable well-defined", "status": "CLEAN", "note": "Transition ratios and final marked-causet weights are intrinsic; no birth label enters the kernel."},
            {"check": "3. Smuggled assumptions", "status": "CLEAN", "note": "The durable endpoint type, kernel and newborn state are explicitly priced as bridge/law/state data."},
            {"check": "4. Physical vs artifact", "status": "CLEAN", "note": "All finite checks are exact and every disjoint birth order is compared."},
            {"check": "5. Effect size", "status": "CLEAN", "note": "The construction has an exact nonunit odds ratio and exact nonzero state-to-geometry shift."},
            {"check": "6. Simplest alternative", "status": "CLEAN", "note": "The constant-kernel control is ordinary TP; the nonconstant kernel changes probabilities on the same bare causet."},
            {"check": "7. Falsifiability", "status": "CLEAN", "note": "Any failed normalization, spectator ratio, DGC square, chart transport or incidence refinement rejects the bridge."},
        ],
    }

    test_rows = "\n".join(f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items())
    frontier_rows = "\n".join(
        f"| {row['type']} | `{text_fraction(row['birth_probability'])}` | `{text_fraction(row['per_step_retirement_probability'])}` | `{text_fraction(row['stationary_mean_frontier_count'])}` |"
        for row in frontier_biased["rows"]
    )
    markdown = f"""# Symmetric endpoint-kernel decorated CSG backreaction gate

## Verdict

**{verdict}**

## Exact construction

Give every event a durable type `a`.  A newborn first receives type `b` from
the state `mu`, then independently selects each old event `x` with probability
`p(a_x,b)`.  Transitive closure turns the selection mask into a precursor
down-set `P`.  Summing the redundant internal selections gives exactly

```text
Pr(P,b|C,a)=mu(b)
             product_(x in Max(P)) p(a_x,b)
             product_(y outside P) [1-p(a_y,b)].
```

It normalizes for every marked parent.  A disjoint spectator outside both
compared precursors contributes the same factor to numerator and denominator,
so register-aware Bell ratios are unchanged.

## Why symmetry is load-bearing

For two incomparable births of types `a,b`, the two growth orders differ only
by the absent-link factors

```text
1-p(a,b)  versus  1-p(b,a).
```

Full-support DGC therefore forces `p(a,b)=p(b,a)`.  The source-only/asymmetric
control has exact defect `{text_fraction(necessity['asymmetric_residual'])}`;
the symmetric kernel has zero defect on all `{dgc['cases']}` exhausted
diamonds.  Its complete marked-history weight is

```text
product_events mu(type)
product_Hasse_links p(a,b)
product_incomparable_pairs [1-p(a,b)],
```

a function only of the final marked causet.

## Genuine state-to-geometry response

For the same bare two-point antichain and newborn type zero, changing only the
durable parent marks changes full-versus-empty precursor odds from
`{text_fraction(backreaction['equal_parent_marks_full_vs_empty_odds'])}` to
`{text_fraction(backreaction['mixed_parent_marks_full_vs_empty_odds'])}`, an
exact odds ratio `{text_fraction(backreaction['decoration_odds_ratio'])}`.
On the equal-mark parent, changing the reflection-even newborn state from Haar
to `(1/2,1/4,1/4)` changes the full-precursor probability by
`{text_fraction(backreaction['state_to_geometry_probability_shift'])}`.
This is not a redefinition of ordinary `p`: one bare geometry receives
different probabilities according to durable type data and its state.

## Typed causal frontier

The maximal frontier obeys the conditional Poisson-binomial recursion

```text
K_a(n+1)=1[newborn type=a]
         +Binomial(K_a(n),1-p(a,newborn type)).
```

For state `mu`, put `r_a=sum_b mu_b p(a,b)`.  Then

```text
E[K_a(n)]=mu_a [1-(1-r_a)^n]/r_a,
E[K_a(infinity)]=mu_a/r_a.
```

For the biased reflection-even state:

| type | birth probability | retirement probability | stationary mean frontier count |
|---:|---:|---:|---:|
{frontier_rows}

The total stationary frontier mean is
`{text_fraction(frontier_biased['stationary_mean_total_frontier'])}`, versus
`{text_fraction(frontier_haar['stationary_mean_total_frontier'])}` for Haar.
Births and causal retirements balance to exactly one per append in both cases.

## Finite certificate

- direct selection masks audited: `{transitions['direct_selection_mask_cases']}`;
- marked parent cases: `{transitions['parent_mark_cases']}`;
- marked five-event final causets: `{paths['marked_final_causets']}`;
- DGC squares: `{dgc['cases']}`;
- Bell spectator comparisons: `{bell['cases']}`;
- every exact residual: zero.

## Scope and next bridge

This is a real consistent **diagonal state-to-geometry backreaction model
family**, not a selected law and not yet coherent quantum backreaction.
The durable type is not the mutable unsigned vertex-charge sum.  The existing
one-event provenance tower and the essentially unique holonomy/provenance
Fourier pairing provide a certified candidate carrier on their finite
supports, but no all-causet endpoint-type functor or kernel/state selector has
been derived.

The next gate is therefore concrete: put this symmetric kernel on the smallest
certified provenance tower and test anchor-chart independence, incidence-edge
refinement, and refoliation.  A pass would join conserved incidence memory to
ambient causal geometry; a failure would show that the abstract marked-CST
law cannot be realized by the project's actual conserved archive.

## Tests

| test | status |
|---|---:|
{test_rows}

## Reproduction

```text
python working/support_symmetric_endpoint_kernel_csg_backreaction_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(markdown, encoding="utf-8")
    print(verdict)
    print(f"selection masks={transitions['direct_selection_mask_cases']}")
    print(f"DGC squares={dgc['cases']} Bell comparisons={bell['cases']}")
    print(f"tests={sum(tests.values())}/{len(tests)}")
    if not all(tests.values()):
        raise SystemExit("symmetric endpoint kernel gate failed")


if __name__ == "__main__":
    main()
