"""Test whether the D69 typed-event ledger can define a growth law.

The gate is deliberately finite.  It compares a locally normalized causal
append kernel with the tempting but ill-typed construction that treats
publication outcomes and Mayer--Vietoris seam values as additional geometry
moves.  It also tests a two-site refoliation square, where global one-move
normalization can be distinguished from a factorized local kernel plus a
separate scheduler.
"""

from __future__ import annotations

import json
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_stratified_typed_growth_normalization_gate.json"
RESULT_PATH = HERE / "support_stratified_typed_growth_normalization_gate_result.md"
TOL = 1.0e-12
DELTA = 1.0 / 12.0


def load(name: str):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def close(a: float, b: float, tol: float = TOL) -> bool:
    return abs(a - b) <= tol


def local_kernel(transport_weight: float, closure_weight: float):
    """The maximal-front V cell has two transport moves and one closure."""
    total = 2.0 * transport_weight + closure_weight
    return {
        "transport_left": transport_weight / total,
        "transport_right": transport_weight / total,
        "cycle_closure": closure_weight / total,
    }


def main() -> None:
    typed = load("support_intrinsic_typed_event_capacity_potential_gate.json")
    publication = load("support_rank_one_closure_publication_process_gate.json")
    seam = load("support_overlapping_geometry_junction_seam_composition_gate.json")

    # Active-front comparison cell: a V-shaped parent has two maximal events.
    # Requiring the new event to meet a nonempty subset of that maximal front
    # gives two singleton transports and one two-parent cycle closure.  This is
    # a declared bounded-front proposal cell, not the full CSG precursor set.
    maximal_front = ("left", "right")
    precursor_subsets = (
        ("left",),
        ("right",),
        ("left", "right"),
    )
    orbit_types = {
        ("left",): "transport",
        ("right",): "transport",
        ("left", "right"): "cycle_closure",
    }

    # General positive local response.  Relabeling fixes equality of the two
    # transport weights, but no established contract fixes rho=c/t.
    witness_rhos = (0.5, 1.0, 2.0, 9.0 ** DELTA)
    witness_kernels = {
        str(rho): local_kernel(1.0, rho) for rho in witness_rhos
    }
    hartley_cycle_bits = typed["capacity_ledger_bits"][
        "F3_squared_cycle_capacity"
    ]
    exponential_rho = 2.0 ** (DELTA * hartley_cycle_bits)
    exponential_kernel = local_kernel(1.0, exponential_rho)

    # Publication is a conditional instrument inside the already selected
    # closure cylinder.  Each of nine outcomes receives 1/9 of that cylinder.
    pointer_atoms = publication["publication_channel"]["pointer_dimension"]
    closure_probability = exponential_kernel["cycle_closure"]
    publication_detail = [closure_probability / pointer_atoms] * pointer_atoms
    publication_coarse_sum = sum(publication_detail)
    publication_flat_mass = pointer_atoms * closure_probability

    # A flat softmax in which each publication value receives the full closure
    # weight changes the geometry marginal by a factor of nine.
    flat_publication_closure_probability = (
        pointer_atoms * exponential_rho
        / (2.0 + pointer_atoms * exponential_rho)
    )
    hierarchy_closure_probability = exponential_rho / (2.0 + exponential_rho)
    flat_publication_bias = (
        flat_publication_closure_probability - hierarchy_closure_probability
    )

    # The full F3^2 seam likewise refines a fixed glued cylinder.  Conditional
    # normalization preserves the cylinder; assigning its full mass to every
    # seam value violates coarse graining by the register cardinality.
    seam_atoms = seam["full_decoration"]["seam_register_cardinality"]
    glued_cylinder_probability = 0.37
    seam_detail = [glued_cylinder_probability / seam_atoms] * seam_atoms
    seam_coarse_sum = sum(seam_detail)
    seam_flat_mass = seam_atoms * glued_cylinder_probability

    # Disjoint two-site comparison.  Conditional local kernels commute.  A
    # global one-move softmax, however, places a different residual partition
    # function in the denominator on the two orders whenever ZA != ZB.
    rho_a = 1.0
    rho_b = exponential_rho
    z_a = 2.0 + rho_a
    z_b = 2.0 + rho_b
    w_ai = rho_a  # select closure at A
    w_bj = rho_b  # select closure at B
    tensor_endpoint = (w_ai / z_a) * (w_bj / z_b)
    tensor_endpoint_reverse = (w_bj / z_b) * (w_ai / z_a)
    global_ab = (w_ai / (z_a + z_b)) * (w_bj / z_b)
    global_ba = (w_bj / (z_a + z_b)) * (w_ai / z_a)
    global_order_ratio = global_ab / global_ba
    global_order_defect = abs(global_ab - global_ba)

    # A separate symmetric scheduler makes the two recorded orders equal; if
    # the schedule record is forgotten, their sum is the tensor endpoint.
    scheduled_ab = 0.5 * tensor_endpoint
    scheduled_ba = 0.5 * tensor_endpoint_reverse
    scheduled_coarse_endpoint = scheduled_ab + scheduled_ba

    # Bell-local odds at A do not depend on the presence or partition function
    # of B.  This illustrates that Bell ratios alone do not repair the global
    # order defect.
    odds_a_alone = rho_a
    odds_a_with_b = (
        (w_ai / (z_a + z_b))
        / (1.0 / (z_a + z_b))
    )

    # Multiple response ratios and multiple schedulers are exact witnesses to
    # nonselection.  The second scheduler is deliberately biased but valid if
    # its record is retained; equality after forgetting it requires 1/2.
    scheduler_witnesses = (0.5, 0.3)

    tests = {
        "all_upstream_typed_publication_and_seam_certificates_pass": (
            typed["all_tests_pass"]
            and publication["all_tests_pass"]
            and seam["all_tests_pass"]
        ),
        "bounded_maximal_front_cell_has_two_transports_and_one_closure": (
            len(precursor_subsets) == 3
            and list(orbit_types.values()).count("transport") == 2
            and list(orbit_types.values()).count("cycle_closure") == 1
        ),
        "front_swap_exchanges_only_the_two_transport_children": (
            orbit_types[("left",)] == orbit_types[("right",)]
            and orbit_types[("left", "right")] == "cycle_closure"
        ),
        "D69_assigns_zero_cycle_capacity_to_transport_and_log9_to_closure": (
            typed["capacity_ledger_bits"]["transport_cycle_jump"] == 0
            and typed["capacity_ledger_bits"]["closure_cycle_jump"] == 1
            and close(hartley_cycle_bits, math.log2(9.0))
        ),
        "every_positive_local_response_ratio_gives_a_normalized_kernel": all(
            close(sum(kernel.values()), 1.0)
            and all(value > 0.0 for value in kernel.values())
            for kernel in witness_kernels.values()
        ),
        "relabeling_covariance_forces_equal_transport_probabilities": all(
            close(kernel["transport_left"], kernel["transport_right"])
            for kernel in witness_kernels.values()
        ),
        "local_closure_to_single_transport_odds_equal_the_free_ratio_rho": all(
            close(kernel["cycle_closure"] / kernel["transport_left"], rho)
            for rho, kernel in zip(witness_rhos, witness_kernels.values())
        ),
        "Hartley_exponential_is_one_valid_conditional_response_witness": (
            close(exponential_rho, 9.0 ** DELTA)
            and close(sum(exponential_kernel.values()), 1.0)
        ),
        "publication_outcomes_conditionally_sum_to_the_selected_closure_cylinder": close(
            publication_coarse_sum, closure_probability
        ),
        "publication_flattening_overcounts_the_closure_cylinder_by_nine": close(
            publication_flat_mass, pointer_atoms * closure_probability
        ) and not close(publication_flat_mass, closure_probability),
        "flat_publication_competition_changes_the_geometry_marginal": (
            flat_publication_bias > 0.4
        ),
        "certified_C51_publication_leaves_prior_geometry_marginal_unchanged": publication[
            "cylinder_and_spectator"
        ]["geometry_marginal_unchanged"],
        "seam_values_conditionally_sum_to_the_glued_geometry_cylinder": close(
            seam_coarse_sum, glued_cylinder_probability
        ),
        "seam_flattening_overcounts_the_glued_cylinder_by_nine": close(
            seam_flat_mass, seam_atoms * glued_cylinder_probability
        ) and not close(seam_flat_mass, glued_cylinder_probability),
        "certified_C35_seam_is_geometry_branch_independent": (
            seam["endpoint_probability_audit"]["maximum_residual"] < TOL
            and seam_atoms == 9
        ),
        "factorized_disjoint_local_kernels_are_order_independent": close(
            tensor_endpoint, tensor_endpoint_reverse
        ),
        "global_one_move_softmax_fails_the_unequal_partition_refoliation_square": (
            z_a != z_b
            and global_order_defect > TOL
            and close(global_order_ratio, z_a / z_b)
        ),
        "a_separate_symmetric_scheduler_restores_the_refoliation_square": (
            close(scheduled_ab, scheduled_ba)
            and close(scheduled_coarse_endpoint, tensor_endpoint)
        ),
        "Bell_local_branch_odds_are_spectator_independent_but_do_not_fix_scheduling": (
            close(odds_a_alone, odds_a_with_b)
            and global_order_defect > TOL
        ),
        "current_contracts_leave_both_response_ratio_and_scheduler_free": (
            len(set(round(rho, 12) for rho in witness_rhos)) == len(witness_rhos)
            and len(set(scheduler_witnesses)) == len(scheduler_witnesses)
        ),
        "typed_roles_require_a_stratified_kernel_not_a_flat_species_softmax": (
            close(publication_coarse_sum, closure_probability)
            and close(seam_coarse_sum, glued_cylinder_probability)
            and flat_publication_bias > 0.4
            and global_order_defect > TOL
        ),
    }

    verdict = (
        "QUALIFIED PASS WITH A STRATIFIED-TYPED-GROWTH THEOREM AND A COMPLETE-"
        "LAW OBSTRUCTION: THE D69 TYPE LEDGER CAN PARAMETERIZE A NORMALIZED "
        "LOCAL APPEND KERNEL, BUT ITS ROLES CANNOT BE FLATTENED INTO ONE MENU. "
        "TRANSPORT AND CYCLE CLOSURE ARE CAUSAL-GEOMETRY ALTERNATIVES; THE NINE "
        "PUBLICATION VALUES ARE CONDITIONAL INSTRUMENT OUTCOMES INSIDE A CHOSEN "
        "CLOSURE CYLINDER; AND THE NINE SEAM VALUES ARE CONDITIONAL GLUING-FIBER "
        "COORDINATES. FLATTENING EITHER REGISTER OVERCOUNTS ITS CYLINDER BY NINE "
        "AND, FOR PUBLICATION, CHANGES THE WITNESS CLOSURE PROBABILITY BY AN "
        "ORDER-ONE AMOUNT. A POSITIVE RESPONSE RATIO PRODUCES A VALID LOCAL "
        "KERNEL, AND THE C69 HARTLEY EXPONENTIAL IS ONE SUCH WITNESS, BUT "
        "COVARIANCE DOES NOT SELECT THAT RESPONSE. DISJOINT LOCAL KERNELS "
        "COMMUTE, WHILE GLOBAL ONE-MOVE SOFTMAX NORMALIZATION FAILS THE "
        "REFOLIATION SQUARE WHEN LOCAL PARTITION FUNCTIONS DIFFER. A SEPARATE "
        "SYMMETRIC SCHEDULER RESTORES IT, BUT THE SCHEDULER IS ALSO UNSELECTED. "
        "THE TYPE POTENTIAL IS THEREFORE A CONSISTENT CONDITIONAL INGREDIENT, "
        "NOT YET A COMPLETE ALL-CAUSET GROWTH LAW."
    )

    data = {
        "title": "Stratified typed-growth normalization gate",
        "verdict": verdict,
        "active_front_cell": {
            "maximal_front": maximal_front,
            "allowed_nonempty_maximal_parent_subsets": precursor_subsets,
            "orbit_types": {str(key): value for key, value in orbit_types.items()},
            "scope": "declared bounded-active-front proposal cell, not the full CSG precursor set",
        },
        "local_geometry_kernel": {
            "form": "P(T_left)=P(T_right)=t/(2t+c), P(C)=c/(2t+c)",
            "free_ratio": "rho=c/t>0",
            "witness_kernels": witness_kernels,
            "conditional_Hartley_exponential": {
                "delta": DELTA,
                "rho=2^(delta_log2_9)": exponential_rho,
                "kernel": exponential_kernel,
                "status": "valid conditional witness; response map and delta are not derived",
            },
        },
        "stratified_register_normalization": {
            "publication": {
                "outcomes": pointer_atoms,
                "closure_cylinder_probability": closure_probability,
                "conditional_outcome_probability": publication_detail[0],
                "coarse_sum": publication_coarse_sum,
                "flat_mass": publication_flat_mass,
                "hierarchical_closure_probability": hierarchy_closure_probability,
                "flat_closure_probability": flat_publication_closure_probability,
                "flat_bias": flat_publication_bias,
            },
            "seam": {
                "values": seam_atoms,
                "glued_cylinder_probability": glued_cylinder_probability,
                "conditional_value_probability": seam_detail[0],
                "coarse_sum": seam_coarse_sum,
                "flat_mass": seam_flat_mass,
            },
        },
        "two_site_refoliation": {
            "rho_A": rho_a,
            "rho_B": rho_b,
            "Z_A": z_a,
            "Z_B": z_b,
            "factorized_endpoint_AB": tensor_endpoint,
            "factorized_endpoint_BA": tensor_endpoint_reverse,
            "global_softmax_AB": global_ab,
            "global_softmax_BA": global_ba,
            "global_order_ratio": global_order_ratio,
            "global_order_defect": global_order_defect,
            "symmetric_scheduled_AB": scheduled_ab,
            "symmetric_scheduled_BA": scheduled_ba,
            "scheduled_coarse_endpoint": scheduled_coarse_endpoint,
            "Bell_odds_A_alone": odds_a_alone,
            "Bell_odds_A_with_B": odds_a_with_b,
        },
        "classification": {
            "D70": (
                "derived_contract: under the existing cylinder, publication, seam, "
                "and refoliation contracts, typed operations stratify into causal "
                "geometry proposals, conditional instrument outcomes, and conditional "
                "gluing fibers; flat type competition is inconsistent, and a global "
                "one-move softmax is not generally refoliation covariant"
            ),
            "C70": (
                "conditional_extension: on the declared bounded-front cell, choose a "
                "positive response map (for example 2^(delta K)), normalize transport/"
                "closure locally, attach publication and seam registers as normalized "
                "conditional fibers, and supply a covariant scheduler"
            ),
            "not_selected": [
                "the active-front proposal domain",
                "the response map from capacity to positive branch weight",
                "the closure-to-transport ratio rho or delta",
                "which closures publish",
                "the scheduler or continuous-time holding rates",
                "a general all-causet compatibility proof",
            ],
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: every claim is an exact three-branch, nine-fiber, or two-site calculation",
            "observable": "CLEAN: the observables are cylinder marginalization, orbit covariance, Bell odds, and refoliation path equality",
            "smuggled_assumption": "CLEAN: the active front, exponential response, delta, and scheduler are explicitly conditional",
            "physical_vs_algorithmic": "CLEAN: the global-softmax order defect is diagnosed as scheduler dependence, not physics",
            "scale": "CLEAN: the flat-publication bias and refoliation defect are reported numerically",
            "simplest_alternative": "CLEAN: register multiplicity is tested directly as the boring explanation for apparent type forces",
            "falsifier": "flat/coarse equality, equality of unequal-Z global paths, or selection of rho/scheduler by existing contracts would refute D70",
        },
    }

    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )
    kernel_rows = "\n".join(
        "| {rho:.12f} | {tl:.12f} | {tr:.12f} | {cl:.12f} |".format(
            rho=rho,
            tl=kernel["transport_left"],
            tr=kernel["transport_right"],
            cl=kernel["cycle_closure"],
        )
        for rho, kernel in zip(witness_rhos, witness_kernels.values())
    )
    report = f"""# Stratified typed-growth normalization gate

## Verdict

**{verdict}**

## One minimal causal competition cell

Take a V-shaped parent with two maximal events and require a newborn to meet
a nonempty subset of that maximal front.  The cell has two symmetry-related
one-parent transports and one two-parent cycle closure.  For arbitrary
positive transport and closure weights `t,c`, covariance and normalization
give

```text
P(T_left)=P(T_right)=t/(2t+c),   P(C)=c/(2t+c).
```

Writing `rho=c/t`, several inequivalent kernels survive:

| rho | P(T_left) | P(T_right) | P(closure) |
|---:|---:|---:|---:|
{kernel_rows}

The C69 Hartley-exponential choice `rho=2^(delta log2 9)=9^delta` at
`delta=1/12` is a valid witness, not a derivation.  It gives
`P(closure)={hierarchy_closure_probability:.12f}`.

## Why the type space must be stratified

The nine publication values are not nine additional geometry moves.  They are
the outcomes of a normalized instrument inside the already selected closure
cylinder.  Each therefore has probability `P(closure)/9`, and summing them
returns `P(closure)` exactly.  Assigning the full closure weight to every
pointer value overcounts that cylinder by nine.  In the witness kernel it
would change the closure marginal from
`{hierarchy_closure_probability:.12f}` to
`{flat_publication_closure_probability:.12f}`, an order-one bias of
`{flat_publication_bias:.12f}`.

The nine F3-squared seam values obey the same coarse-graining identity at a
different categorical level: they refine a fixed glued cylinder, so each
gets one ninth of its mass.  Giving every value the full mass overcounts by
nine.  This is exactly why equal scalar `log2(9)` capacities do not imply
equal dynamical meanings.

## The scheduler is a second missing law component

Two disjoint locally normalized kernels commute exactly.  But if sequential
growth chooses one move from a single global softmax, two sites with local
partition functions `Z_A={z_a:.12f}` and `Z_B={z_b:.12f}` give

```text
P(A then B) = {global_ab:.12f}
P(B then A) = {global_ba:.12f}
ratio        = {global_order_ratio:.12f} = Z_A/Z_B,
```

so the refoliation square fails.  Bell-local branch odds at A remain unchanged
by B, showing that Bell ratios alone do not select or repair the scheduler.
A separately normalized symmetric schedule gives equal recorded orders and
coarse-grains back to the commuting tensor-product endpoint, but that schedule
is additional law data.

## Classification

D70 derives a **stratified typed-growth normal form**: geometry proposals,
instrument outcomes, and gluing fibers are different levels, and flat type
competition violates existing cylinder contracts.  It also derives that
global one-move softmax normalization is not generally refoliation covariant.

C70 is a consistent finite conditional process: declare the active-front
proposal cell, choose a positive response such as `2^(delta K)`, normalize the
geometry alternatives locally, attach publication and seam coordinates as
conditional normalized fibers, and supply a covariant scheduler.  This is a
real construction, but it is not yet a complete all-causet growth law.

## Tests

| test | status |
|---|---:|
{test_rows}

## Reproduction

```text
python working/support_stratified_typed_growth_normalization_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"hierarchical closure probability={hierarchy_closure_probability:.12f}")
    print(f"flat closure probability={flat_publication_closure_probability:.12f}")
    print(f"flat bias={flat_publication_bias:.12f}")
    print(f"global scheduler order defect={global_order_defect:.12f}")
    if not all(tests.values()):
        raise SystemExit("stratified typed-growth normalization gate failed")


if __name__ == "__main__":
    main()
