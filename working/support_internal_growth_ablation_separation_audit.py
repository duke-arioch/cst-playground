"""Exact separation audit for vanilla, decorated, conserved, and D41 growth.

This is an architecture audit, not a new model and not a programme promotion.
It checks which proposed ablations actually belong to one common family.

The key distinction is between:

1. a factorized marked/incidence channel, whose marks sum to one and hence do
   not change the unmarked geometry marginal; and
2. the D41 endpoint-type kernel, whose shared newborn type correlates parent
   selections and can therefore change unmarked geometry.

No identification between the D41 type and the incidence/provenance archive
is assumed.  Existing project documents are checked to ensure that this
bridge is still explicitly classified as conditional.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent


def d41_probabilities(base, mu, contrast):
    collision = sum(value * value for value in mu)
    same = base * (1 + contrast)
    different = base * (1 - contrast * collision / (1 - collision))
    return same, different


def d41_pair_mean(base, mu, contrast):
    collision = sum(value * value for value in mu)
    same, different = d41_probabilities(base, mu, contrast)
    return collision * same + (1 - collision) * different


def d41_shared_newborn_covariance(base, mu, contrast):
    """Covariance of two parent-selection indicators sharing a newborn type."""
    same, different = d41_probabilities(base, mu, contrast)
    conditional_rates = [
        mu_b * same + (1 - mu_b) * different for mu_b in mu
    ]
    joint = sum(
        weight * rate * rate for weight, rate in zip(mu, conditional_rates)
    )
    marginal = sum(
        weight * rate for weight, rate in zip(mu, conditional_rates)
    )
    return {
        "conditional_parent_selection_rates_by_newborn_type": conditional_rates,
        "single_parent_selection_probability": marginal,
        "two_parent_joint_selection_probability": joint,
        "covariance": joint - marginal * marginal,
    }


def factorized_mark_sum(kappa, edge_count):
    """Sum product_i kappa(phi_i) over all edge-mark assignments."""
    total = Fraction(0)
    for assignment in itertools.product(range(len(kappa)), repeat=edge_count):
        weight = Fraction(1)
        for mark in assignment:
            weight *= kappa[mark]
        total += weight
    return total


def exact_controls():
    base = Fraction(1, 100)
    biased_mu = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 4))
    contrast = Fraction(3, 2)
    same, different = d41_probabilities(base, biased_mu, contrast)
    witness = d41_shared_newborn_covariance(base, biased_mu, contrast)

    zero_contrast_checks = []
    pair_mean_checks = []
    for mu in (
        (Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)),
        biased_mu,
        (Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)),
    ):
        zero_same, zero_different = d41_probabilities(base, mu, Fraction(0))
        zero_contrast_checks.append(
            zero_same == base and zero_different == base
        )
        for candidate_contrast in (
            Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(3, 2)
        ):
            pair_mean_checks.append(
                d41_pair_mean(base, mu, candidate_contrast) == base
            )

    kappa = (Fraction(1, 3), Fraction(1, 6), Fraction(1, 2))
    factorization_checks = {
        str(edge_count): factorized_mark_sum(kappa, edge_count) == 1
        for edge_count in range(7)
    }

    checks = {
        "D41_zero_contrast_is_exactly_type_blind_TP": all(
            zero_contrast_checks
        ),
        "D41_pair_mean_is_base_probability": all(pair_mean_checks),
        "biased_D41_has_nonzero_shared_newborn_covariance": (
            witness["covariance"] > 0
        ),
        "factorized_mark_channel_marginalizes_to_one": all(
            factorization_checks.values()
        ),
        "strong_biased_control_is_probability_legal": (
            0 <= same <= 1 and 0 <= different <= 1
        ),
    }
    return {
        "checks": checks,
        "all_pass": all(checks.values()),
        "D41_control": {
            "base_probability": str(base),
            "mu": [str(value) for value in biased_mu],
            "contrast": str(contrast),
            "p_same": str(same),
            "p_different": str(different),
            "shared_newborn_witness": {
                key: (
                    [str(item) for item in value]
                    if isinstance(value, list)
                    else str(value)
                )
                for key, value in witness.items()
            },
        },
        "factorized_channel_control": {
            "kappa": [str(value) for value in kappa],
            "mark_sum_by_edge_count": {
                str(edge_count): str(factorized_mark_sum(kappa, edge_count))
                for edge_count in range(7)
            },
        },
    }


def document_scope_checks():
    theorem = (HERE / "typed_endpoint_geometry_scaling_classification_theorem.md").read_text(
        encoding="utf-8"
    )
    projective = (HERE / "projective_exchangeable_gluing_result.md").read_text(
        encoding="utf-8"
    )
    chain_bridge = (HERE / "chain_qutrit_encoding_feasibility_result.md").read_text(
        encoding="utf-8"
    )
    honest_model = (HERE / "minimal_honest_cst_qutrit_toy_model_result.md").read_text(
        encoding="utf-8"
    )
    heldout = json.loads(
        (HERE / "support_typed_endpoint_geometry_heldout_gate.json").read_text(
            encoding="utf-8"
        )
    )
    midpoint = json.loads(
        (HERE / "support_typed_endpoint_midpoint_crosscheck_gate.json").read_text(
            encoding="utf-8"
        )
    )
    checks = {
        "D41_incidence_identification_is_still_conditional": (
            "all-causet" in theorem
            and "endpoint type with the conserved incidence/provenance" in theorem
            and "archive remains conditional" in theorem
        ),
        "factorized_marked_channel_is_explicit": (
            "product_i kappa_theta(phi_i)" in projective
        ),
        "factorized_marked_channel_is_certified_incidence_conserving": (
            "incidence-conserving" in projective
        ),
        "D41_interval_abundance_signal_was_held_out": bool(heldout["pass"]),
        "D41_midpoint_cross_observable_failed": not bool(midpoint["pass"]),
        "prior_chain_to_qutrit_bridge_was_not_forced": (
            "qutrit archive and CST mark kernel were developed independently"
            in chain_bridge
            and "unitary incidence-translation bridge" in chain_bridge
            and "RULED OUT" in chain_bridge
        ),
        "minimal_honest_model_keeps_quantum_sector_passive": (
            "maximum qutrit-induced geometry shift" in honest_model
            and "quantum modification of next geometry law" in honest_model
            and "NO" in honest_model
        ),
    }
    return {"checks": checks, "all_pass": all(checks.values())}


def classification():
    return {
        "vanilla_to_labels_only": {
            "status": "exact_no_change_in_unmarked_geometry",
            "reason": (
                "At D41 contrast c=0, p_same=p_different=p0 for every type "
                "state mu; labels are statistically present but causally inert."
            ),
        },
        "vanilla_to_factorized_incidence_decorations": {
            "status": "exact_no_change_in_unmarked_geometry",
            "reason": (
                "The marked transition is geometry_weight times a normalized "
                "decoration product; summing all legal marks returns the same "
                "geometry weight. Incidence conservation constrains the marked "
                "sector but supplies no backreaction in this product model."
            ),
        },
        "vanilla_to_abstract_D41_endpoint_coupling": {
            "status": "genuine_unmarked_geometry_response",
            "reason": (
                "A shared newborn type makes different parent selections "
                "correlated after types are forgotten; the exact three-event "
                "witness has positive covariance even though every one-parent "
                "marginal remains p0. Existing finite gates find a real but "
                "non-manifoldlike geometry response."
            ),
        },
        "incidence_conservation_to_D41_backreaction": {
            "status": "unlicensed_bridge",
            "reason": (
                "No derived append-local, support-closed identification maps the "
                "conserved incidence/provenance archive to the primitive D41 "
                "endpoint type on all causets. Treating them as one ablation "
                "family would assume the result under investigation."
            ),
        },
    }


def premortem():
    return [
        {
            "check": "1. Analytical test first",
            "status": "CLEAN",
            "note": "The product marginal and D41 three-event covariance are evaluated exactly; no simulation is needed.",
        },
        {
            "check": "2. Observable well-defined",
            "status": "CLEAN",
            "note": "The observable is the unmarked causal-order transition law after summing every decoration.",
        },
        {
            "check": "3. Smuggled assumptions",
            "status": "CLEAN_AFTER_REDESIGN",
            "note": "The proposed incidence-to-D41 rung was removed and is classified as an unlicensed bridge.",
        },
        {
            "check": "4. Physical vs artifact",
            "status": "CLEAN",
            "note": "The separation is an exact probability identity, independent of sampler or seed.",
        },
        {
            "check": "5. Effect size",
            "status": "CLEAN",
            "note": "Factorized conservation has exactly zero unmarked effect; D41 has an exact nonzero covariance witness and separately recorded finite effect sizes.",
        },
        {
            "check": "6. Simplest alternative",
            "status": "CLEAN",
            "note": "The boring explanation is decisive: decorations that factorize are bookkeeping for geometry; only explicit coupling produces backreaction.",
        },
        {
            "check": "7. Falsifiability",
            "status": "CLEAN",
            "note": "A derived nonfactorizing incidence coupling or a canonical archive-to-type map would overturn the present separation classification.",
        },
    ]


def write_report(result):
    witness = result["exact_controls"]["D41_control"]["shared_newborn_witness"]
    lines = [
        "# Internal growth-ablation separation audit",
        "",
        "## Verdict",
        "",
        result["verdict"],
        "",
        "This is an architecture audit, not a new model, external import or",
        "programme promotion. It replaces the invalid four-rung simulation with",
        "the exact comparisons that our current constructions actually license.",
        "",
        "## Exact separation",
        "",
        "| comparison | status | conclusion |",
        "|---|---|---|",
    ]
    labels = {
        "vanilla_to_labels_only": "vanilla -> inert labels",
        "vanilla_to_factorized_incidence_decorations": "vanilla -> factorized incidence decorations",
        "vanilla_to_abstract_D41_endpoint_coupling": "vanilla -> abstract D41 coupling",
        "incidence_conservation_to_D41_backreaction": "incidence archive -> D41 type",
    }
    for key, row in result["classification"].items():
        lines.append(
            f"| {labels[key]} | `{row['status']}` | {row['reason']} |"
        )
    lines.extend(
        [
            "",
            "For the exact biased D41 witness `mu=(1/2,1/4,1/4)`, `c=3/2`,",
            "and `p0=1/100`, the same-type and different-type probabilities are",
            "`1/40` and `1/1000`. One parent is still selected with probability",
            "`p0`, but two selections sharing the newborn type have covariance",
            f"`{witness['covariance']}`. Thus D41's geometry response is already",
            "visible on the smallest nontrivial star and is not a simulation artifact.",
            "",
            "By contrast, the factorized marked channel satisfies",
            "",
            "```text",
            "sum_phi product_i kappa(phi_i) = 1",
            "```",
            "",
            "exactly for every tested star size `m=0,...,6` (and algebraically for",
            "all finite `m`). Its incidence data restrict legal decorated states",
            "but do not alter the unmarked geometry marginal.",
            "",
            "## What the programme currently establishes",
            "",
            "1. Incidence conservation supplies a legitimate decorated state",
            "   space and conserved flow structure that evades the undecorated",
            "   S&S assumptions.",
            "2. In the present factorized marked growth law, that conservation",
            "   structure does not backreact on causal geometry.",
            "3. D41 proves that a legal symmetric durable endpoint coupling can",
            "   backreact on unmarked geometry, but its endpoint type is primitive.",
            "4. The existing all-causet identification of that primitive type with",
            "   incidence/provenance data remains conditional. Consequently, we",
            "   have not shown that conservation causes the D41 geometry response.",
            "5. Existing finite tests show the D41 response is real but mixed:",
            "   held-out interval abundances improve while midpoint scaling fails.",
            "",
            "## Cross-check against earlier bridge work",
            "",
            "This separation is not an isolated reinterpretation. The previous",
            "charge-to-qutrit bridge gate found that the public `Z3 x Z3` ledgers",
            "match but their dynamics do not: all nine reachable charge states",
            "carry distinct mark laws, the tested qutrit POVM cannot reproduce",
            "them, and treating legal incidence translation as a unitary symmetry",
            "was explicitly ruled out. The minimal honest combined model therefore",
            "kept the qutrit sector passive and measured zero next-geometry shift.",
            "The present audit and those earlier failures point to the same",
            "architectural boundary: common alphabet and conservation are not a",
            "backreaction law.",
            "",
            "## Valid next question",
            "",
            "The next internal task is not another geometry fit. It is a bridge",
            "admissibility classification: determine whether any nonconstant",
            "endpoint type can be read canonically from the incidence/provenance",
            "archive while remaining append-local, durable, relabeling-covariant,",
            "support-closed, incidence-compatible and symmetric under endpoint",
            "exchange. Until such a map exists, incidence conservation and D41",
            "must remain separate branches of the programme.",
            "",
            "## Premortem",
            "",
            "| check | status | note |",
            "|---|---|---|",
        ]
    )
    for row in result["premortem"]:
        lines.append(
            f"| {row['check']} | `{row['status']}` | {row['note']} |"
        )
    lines.extend(
        [
            "",
            "## Reproduction",
            "",
            "```text",
            "python working/support_internal_growth_ablation_separation_audit.py",
            "```",
        ]
    )
    (HERE / "support_internal_growth_ablation_separation_audit_result.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def main():
    controls = exact_controls()
    documents = document_scope_checks()
    if not controls["all_pass"] or not documents["all_pass"]:
        raise AssertionError({"exact_controls": controls, "documents": documents})
    result = {
        "experiment": "internal growth-ablation architecture separation audit",
        "status": "diagnostic audit outside programme passport",
        "exact_controls": controls,
        "document_scope_checks": documents,
        "classification": classification(),
        "premortem": premortem(),
        "verdict": (
            "THE PROPOSED FOUR-RUNG ABLATION IS NOT CURRENTLY LICENSED. "
            "Factorized incidence-conserving decorations leave vanilla unmarked "
            "geometry exactly unchanged; abstract D41 endpoint coupling changes "
            "it through a nonzero shared-newborn covariance; the bridge identifying "
            "D41 type with the conserved incidence/provenance archive remains "
            "conditional and must not be assumed."
        ),
    }
    (HERE / "support_internal_growth_ablation_separation_audit.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    write_report(result)
    print("=== internal growth-ablation separation audit ===")
    print(result["verdict"])
    print(json.dumps(controls["checks"], indent=2))
    print(json.dumps(documents["checks"], indent=2))


if __name__ == "__main__":
    main()
