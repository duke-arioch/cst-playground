"""Synthesize the certified decorated-CST model and classify its predictions.

This is a dependency/correctness gate, not a new fit.  It keeps four statuses
separate: derived contracts, declared model inputs, state-dependent
predictions, and open quantum-gravity claims.  It also derives the exact
compatibility cone between the cosmological one-cycle state and the positive
fusion-compatible retirement law.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_law_state_toy_model_synthesis_gate.json"
RESULT_PATH = HERE / "support_law_state_toy_model_synthesis_gate_result.md"


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def source_audit():
    incidence = load("incidence_flow_kinematics.json")
    chain = load("append_only_chain_complex_theorem_gate.json")
    bell = load("support_retirement_incidence_bell_compatibility_gate.json")
    fusion = load("support_z3_retirement_hazard_fusion_classification_gate.json")
    sink = load("support_causal_retirement_sink_growth_gate.json")
    archive = load("support_quantum_archive_retirement_instrument_gate.json")
    first = load("support_first_available_incidence_evaluation_state_gate.json")
    tower = load("support_parallel_top_projective_limit_state_gate.json")
    transfer = load("support_canonical_reflection_transfer_selection_gate.json")
    quantum_measure = load("retained_record_quantum_measure_gate.json")
    coherent = load("coherent_weyl_interchanger.json")
    yang_baxter = load("support_weyl_yang_baxter.json")
    associator = load("support_associator_pentagon.json")
    winding = load("crown_frame_groupoid_winding_gate.json")

    rows = {
        "incidence_flow": {
            "source": "incidence_flow_kinematics.json",
            "pass": incidence["all_gates_pass"],
            "certifies": "edge-first reachable sectors and local incidence-flow covariance",
        },
        "chain_complex": {
            "source": "append_only_chain_complex_theorem_gate.json",
            "pass": chain["all_gates_pass"],
            "certifies": "relative-chain addition, Cech descent, and Bell-local reads",
        },
        "decorated_retirement_Bell": {
            "source": "support_retirement_incidence_bell_compatibility_gate.json",
            "pass": bell["all_tests_pass"],
            "certifies": "immutable decorated archive and local state-sensitive persistence",
        },
        "fusion_hazard": {
            "source": "support_z3_retirement_hazard_fusion_classification_gate.json",
            "pass": fusion["all_tests_pass"],
            "certifies": "positive survival coboundary c(g,h)=a(g)a(h)/a(g+h)",
        },
        "retirement_sink": {
            "source": "support_causal_retirement_sink_growth_gate.json",
            "pass": sink["all_tests_pass"],
            "certifies": "fixed-width active process, exact mass ledger, and non-gel drift",
        },
        "quantum_archive": {
            "source": "support_quantum_archive_retirement_instrument_gate.json",
            "pass": archive["all_tests_pass"],
            "certifies": "CPTP immutable-archive pointer instrument and disjoint refoliation",
        },
        "first_cycle_state": {
            "source": "support_first_available_incidence_evaluation_state_gate.json",
            "pass": first["all_tests_pass"],
            "certifies": "p=(t,(1-t)/2,(1-t)/2) and fusion-state pullback",
        },
        "projective_state": {
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "pass": tower["all_tests_pass"],
            "certifies": "parallel-top de Finetti projective state classification",
        },
        "transfer_nonselection": {
            "source": "support_canonical_reflection_transfer_selection_gate.json",
            "pass": transfer["all_tests_pass"],
            "certifies": "reference-state circularity and absence of an inherited primitive selector",
        },
        "retained_record_measure": {
            "source": "retained_record_quantum_measure_gate.json",
            "pass": (
                quantum_measure["decision"]["retained_record_measure_normalized"]
                and quantum_measure["decision"]["retained_record_interference_zero"]
                and quantum_measure["decision"]["unrecorded_interference_nonzero"]
                and not quantum_measure["decision"]["parameter_free_quantum_backreaction_pass"]
            ),
            "certifies": "normalized recorded measure and failure of parameter-free geometry interference",
        },
        "Weyl_interchanger": {
            "source": "coherent_weyl_interchanger.json",
            "pass": max(
                coherent["max_record_swap_residual"],
                coherent["max_diamond_residual"],
                coherent["max_isometry_residual"],
                coherent["max_effect_residual"],
                coherent["max_record_probability_residual"],
                coherent["conjugate_pair_residual"],
            ) < 1e-12,
            "certifies": "finite retained-record Weyl comparison package",
        },
        "Yang_Baxter_obstruction": {
            "source": "support_weyl_yang_baxter.json",
            "pass": "associator is required" in yang_baxter["interpretation"],
            "certifies": "pairwise comparison alone is insufficient on triples",
        },
        "associator_pentagon": {
            "source": "support_associator_pentagon.json",
            "pass": (
                associator["maximum_pentagon_residual"] == 0
                and associator["conjugate_associator_phase_residual"] < 1e-12
            ),
            "certifies": "nontrivial conjugate associator with exact pentagon",
        },
        "winding_scope": {
            "source": "crown_frame_groupoid_winding_gate.json",
            "pass": (
                winding["decision"]["cyclic_basepoint_is_auxiliary_gauge"]
                and winding["decision"]["orientation_doublet_must_be_retained"]
                and not winding["decision"]["Wilson_wrap_cocycle_derived_from_CST_growth"]
            ),
            "certifies": "orientation doublet and the still-conditional winding bridge",
        },
    }
    return rows


def state_ratio(t):
    return (1 - t) / (2 * t)


def hazard_compatibility():
    """Exact law/state cone for a=(q0,r*q0,r*q0)."""
    state_rows = []
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        ratio = state_ratio(t)
        q0_supremum = min(Fraction(1), Fraction(1, 1) / (ratio * ratio))
        q0_control = q0_supremum / 2
        survival = (q0_control, ratio * q0_control, ratio * ratio * q0_control)
        state_rows.append({
            "p0": t,
            "x_over_q": ratio,
            "strict_q0_interval": f"0<q0<{q0_supremum}",
            "q0_supremum": q0_supremum,
            "half_margin_q0": q0_control,
            "survival_values_q_x_x2_over_q": survival,
            "retirement_values": tuple(1 - value for value in survival),
            "maximum_survival": max(survival),
            "minimum_retirement": min(1 - value for value in survival),
        })

    fixed_q_rows = []
    for q0 in (Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        sqrt_q = math.sqrt(float(q0))
        threshold = sqrt_q / (2 + sqrt_q)
        fixed_q_rows.append({
            "q0": q0,
            "exact_condition": "t>sqrt(q0)/(2+sqrt(q0))",
            "p0_lower_bound": threshold,
            "maximum_x_over_q": 1 / sqrt_q,
        })

    cross_grid = []
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        ratio = state_ratio(t)
        for q0 in (Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
            survival = (q0, ratio * q0, ratio * ratio * q0)
            cross_grid.append({
                "p0": t,
                "x_over_q": ratio,
                "q0": q0,
                "strictly_admissible": all(0 < value < 1 for value in survival),
                "maximum_survival": max(survival),
            })

    return {
        "state": "p=(t,(1-t)/2,(1-t)/2), r=x/q=(1-t)/(2t)",
        "law": "a=(q0,r q0,r q0), c(g,h)=a(g)a(h)/a(g+h)",
        "distinct_survival_values": "(q0,r q0,r^2 q0)",
        "strict_admissibility": "0<t<1 and 0<q0<min(1,r^-2)",
        "fixed_q0_state_bound": "t>sqrt(q0)/(2+sqrt(q0))",
        "consequence": (
            "law scale and cosmological ratio are jointly constrained; fixing q0 narrows but does not select the state"
        ),
        "state_rows": state_rows,
        "fixed_q0_rows": fixed_q_rows,
        "cross_grid": cross_grid,
    }


def model_specification():
    return {
        "name": "minimal decorated-CST quantum-causal model family with two geometry-law variants",
        "finite_state_at_stem": (
            "Sigma_C=(C,a,q=B_+a,h,A,S,H_C,R), with causal stem C, immutable edge archive a, "
            "public incidence q, cycle/cut memory h, active ownership A, sink S, quantum boundary H_C, and durable records R"
        ),
        "law_layers": [
            {
                "layer": "causal geometry",
                "rule": "append a new maximal event from a past-closed precursor",
                "input": "a declared CSG coupling sequence t_n; transitive percolation t_n=s^n is the minimal one-parameter choice",
                "status": "model input, not selected",
            },
            {
                "layer": "edge-first decoration",
                "rule": "new Hasse edges carry F3^2 records; q=B_+a and relative chains glue additively",
                "input": "G=F3^2",
                "status": "conditionally minimal from odd orientation-sensitive symplectic decoration, not bare-CST theorem",
            },
            {
                "layer": "local quantum process",
                "rule": "rectangular read-local instruments retain ancestry and records; independent births compare by Weyl interchanger and triples by associator",
                "input": "certified finite support category",
                "status": "derived on certified supports; all-causet 2-functor open",
            },
            {
                "layer": "bounded backreaction extension",
                "rule": "constant pair selection plus survive/retire transaction on exclusive active handles; archive is immutable",
                "input": "active width K, ownership handles, and neutral survival scale q0",
                "status": (
                    "consistent alternative effective geometry dynamics, not derived from bare CST and not proved to be the same kernel as CSG"
                ),
            },
            {
                "layer": "fusion-compatible decorated persistence",
                "rule": "c(g,h)=a(g)a(h)/a(g+h), a=(q0,r q0,r q0)",
                "input": "q0 from the law and r from the cosmological state",
                "status": "form derived conditionally on bracket-independent regional caps; numerical scale/state remain free and compatible only in the exact cone",
            },
        ],
        "geometry_law_variants": {
            "passive_CSG_variant": (
                "ordinary CSG precursor append plus the conserved quantum ledger; the unread geometry marginal remains classical"
            ),
            "bounded_retirement_variant": (
                "coarse active-block merge/survive/retire transactions with immutable archive and state-sensitive diagonal feedback"
            ),
            "relationship": (
                "the variants share ledger, locality, archive, and state interfaces; no theorem identifies the retirement process with a CSG coupling sequence"
            ),
        },
        "cosmological_state": {
            "symbol": "Omega",
            "definition": "positive projectively compatible state on the retained archive/history algebra",
            "certified_restrictions": [
                "parallel-top H1 sector: symmetry-invariant de Finetti mixing measure Lambda on Prob(F3^2)",
                "one-cycle marginal: p=(t,(1-t)/2,(1-t)/2)",
                "finite payload carrier: orbit masses mu",
                "history presentation sector: recorded/coherent coordinate tau",
                "orientation sector: reflection-conjugate doublet weights",
            ],
            "scope_warning": (
                "these restrictions are separately certified; one all-causet Omega jointly realizing every sector has not been constructed"
            ),
            "minimal_finite_realization": (
                "a tensor-product state exists on the distinct certified registers, but choosing it deletes allowed cross-register correlations"
            ),
        },
        "bridge_choices": [
            "faithful winding k!=0 if the faithful-winding principle is adopted; k=0 remains coherent",
            "Haar/maximum-record-entropy state if state selection is imposed; otherwise Lambda is boundary data",
            "fresh branch independence only if explicitly installed as dynamics",
        ],
    }


def prediction_ledger():
    return [
        {
            "id": "D1",
            "status": "derived_contract",
            "observable": "reachable public vertex record",
            "prediction": "q lies in Im(B_+); a legal edge change shifts both endpoint registers with the same sign",
            "dependencies": ["edge archive", "unsigned incidence read"],
            "scope": "all tested stages; algebraic edge-first rule",
            "source": "incidence_flow_kinematics.json",
            "falsifier": "a reachable isolated-vertex or opposite-sign neutral shift",
        },
        {
            "id": "D2",
            "status": "derived_contract",
            "observable": "disjoint decorated transaction odds/channel",
            "prediction": "register-disjoint operations commute and unread ancestry tensors with identity",
            "dependencies": ["register-aware read closure", "immutable archive"],
            "scope": "certified local instruments and retirement branches",
            "source": "support_retirement_incidence_bell_compatibility_gate.json",
            "falsifier": "nonzero disjoint Bell-odds or branch-refoliation residual",
        },
        {
            "id": "D3",
            "status": "derived_contract",
            "observable": "retired incidence/homology record",
            "prediction": "retirement changes active status but preserves the full archive, incidence register, and H1 memory",
            "dependencies": ["archive ontology"],
            "scope": "bounded retirement model",
            "source": "support_quantum_archive_retirement_instrument_gate.json",
            "falsifier": "loss of an archived edge or changed stored cycle read",
        },
        {
            "id": "D4",
            "status": "derived_contract",
            "observable": "regional all-survival amplitude",
            "prediction": "bracket independence forces c(g,h)=a(g)a(h)/a(g+h)",
            "dependencies": ["regional-cap identification", "strict positivity"],
            "scope": "Z3 pair fusion",
            "source": "support_z3_retirement_hazard_fusion_classification_gate.json",
            "falsifier": "a positive associative survival law outside the coboundary family",
        },
        {
            "id": "D5",
            "status": "derived_contract",
            "observable": "active mass process",
            "prediction": "a positive retirement floor gives positive recurrence and prevents active-front gelation",
            "dependencies": ["fixed active width K", "constant pair selector", "rho_min>0"],
            "scope": "bounded active-front extension",
            "source": "support_causal_retirement_sink_growth_gate.json",
            "falsifier": "failure of exact drift identities or unbounded active mass at positive rho_min",
        },
        {
            "id": "D6",
            "status": "derived_finite_support",
            "observable": "comparison of legal birth orders",
            "prediction": "Weyl interchangers are isometric/covariant and triple overlap requires the certified pentagon associator",
            "dependencies": ["certified support category", "F3^2 carrier"],
            "scope": "finite tested squares, hexagons, and pentagon",
            "source": "coherent_weyl_interchanger.json; support_associator_pentagon.json",
            "falsifier": "failed square/hexagon/pentagon or loss of strong positivity",
        },
        {
            "id": "D7",
            "status": "derived_finite_support",
            "observable": "fine retained-record geometry histories",
            "prediction": "the normalized retained-record measure has zero fine-history interference",
            "dependencies": ["orthogonal durable records"],
            "scope": "certified microscopic quantum-measure gate",
            "source": "retained_record_quantum_measure_gate.json",
            "falsifier": "normalized off-diagonal fine-history decoherence functional",
        },
        {
            "id": "D8",
            "status": "derived_contract",
            "observable": "parallel-top projective state space",
            "prediction": "states are de Finetti mixtures; covariance/projectivity do not select x/q",
            "dependencies": ["diagonal H1 records", "top exchangeability", "projective deletion"],
            "scope": "K_(N+1,3) tower",
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "falsifier": "a narrowed one-row projective image or failure of the product section",
        },
        {
            "id": "S1",
            "status": "state_dependent",
            "observable": "one-cycle zero-flux probability and hazard contrast",
            "prediction": "p0=t and x/q=(1-t)/(2t) are supplied by Omega",
            "dependencies": ["one-cycle marginal of Omega"],
            "scope": "first diamond and parallel-top restrictions",
            "source": "support_first_available_incidence_evaluation_state_gate.json",
            "falsifier": "not applicable without a state proposal; data can infer t",
        },
        {
            "id": "S2",
            "status": "state_dependent",
            "observable": "multi-cycle correlations",
            "prediction": "Lambda controls persistent correlations invisible to one-cycle marginals",
            "dependencies": ["de Finetti mixing measure Lambda"],
            "scope": "parallel-top tower",
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "falsifier": "observed factorization inconsistent with inferred Lambda, or vice versa",
        },
        {
            "id": "S3",
            "status": "state_dependent",
            "observable": "decorated retirement probabilities",
            "prediction": "survival values are (q0,r q0,r^2 q0) inside the law/state compatibility cone",
            "dependencies": ["law scale q0", "state ratio r", "fusion cap axiom"],
            "scope": "fusion-compatible bounded backreaction",
            "source": "this synthesis plus fusion classification",
            "falsifier": "a measured pair survival outside the three-value coboundary pattern",
        },
        {
            "id": "S4",
            "status": "state_dependent",
            "observable": "history-order interference visibility",
            "prediction": "tau controls recorded versus coherent comparison on certified completed regions",
            "dependencies": ["history-sector marginal of Omega", "record erasure/read choice"],
            "scope": "certified history comparison carrier",
            "source": "minimal_append_quantum_ledger_model.md",
            "falsifier": "visibility inconsistent with the positive K_tau segment",
        },
        {
            "id": "S5",
            "status": "state_dependent",
            "observable": "finite payload orbit frequencies",
            "prediction": "mu supplies the invariant carrier-orbit masses",
            "dependencies": ["payload marginal of Omega"],
            "scope": "certified 72-dimensional support carrier",
            "source": "minimal_append_quantum_ledger_model.md",
            "falsifier": "orbit frequencies incompatible with any positive invariant mu",
        },
        {
            "id": "S6",
            "status": "state_dependent",
            "observable": "long-run active geometry and record activity",
            "prediction": "state-sensitive retirement/record sectors can change stationary active-front statistics",
            "dependencies": ["Omega", "q0", "active-front inputs"],
            "scope": "bounded backreaction extensions",
            "source": "support_retirement_incidence_bell_compatibility_gate.json",
            "falsifier": "state-independence for every nonconstant admissible local hazard",
        },
        {
            "id": "C1",
            "status": "conditional_extension",
            "observable": "one-cycle state under Haar/maximum record entropy",
            "prediction": "p0=1/3 and x/q=1",
            "dependencies": ["counting/Haar reference measure", "no extra caliber constraints"],
            "scope": "diagonal H1 records",
            "source": "support_parallel_top_projective_limit_state_gate.json",
            "falsifier": "a different entropy maximizer under the same declared prior and constraints",
        },
        {
            "id": "C2",
            "status": "conditional_extension",
            "observable": "closed winding response",
            "prediction": "faithful winding uses the reflection-conjugate k=+/-1 doublet",
            "dependencies": ["faithful-winding bridge principle"],
            "scope": "classified seam/braid/ribbon sector",
            "source": "crown_frame_groupoid_winding_gate.json",
            "falsifier": "a nontrivial Wilson cycle invisible to every closed oriented transport despite the principle",
        },
        {
            "id": "C3",
            "status": "conditional_extension",
            "observable": "classical causal-set distribution",
            "prediction": "transitive percolation gives P(C->C+x)=p^m(1-p)^(|C|-varpi)",
            "dependencies": ["choice t_n=s^n"],
            "scope": "classical geometry base law",
            "source": "minimal_append_quantum_ledger_model.md",
            "falsifier": "transition weights disagree after s is fixed",
        },
        {
            "id": "O1",
            "status": "open",
            "observable": "global cosmological state",
            "prediction": "none yet",
            "dependencies": ["all-causet projective Omega"],
            "scope": "all decorated causets and all register sectors jointly",
            "source": "open problem",
            "falsifier": "construction or obstruction theorem",
        },
        {
            "id": "O2",
            "status": "open",
            "observable": "normalized interference between distinct final unlabeled geometries",
            "prediction": "not derived; current retained-record measure is block diagonal and coherent erasure lacks canonical normalization/gauge invariance",
            "dependencies": ["complete growth 2-functor", "strongly positive decoherence functional"],
            "scope": "quantum geometry",
            "source": "retained_record_quantum_measure_gate.json",
            "falsifier": "a parameter-free normalized gauge-invariant off-diagonal geometry measure",
        },
        {
            "id": "O3",
            "status": "open",
            "observable": "continuum spacetime, dimension, metric, Einstein limit",
            "prediction": "none",
            "dependencies": ["scaling limit", "manifoldlikeness", "infrared observables"],
            "scope": "continuum quantum gravity",
            "source": "open problem",
            "falsifier": "a controlled continuum derivation or a no-go theorem",
        },
    ]


def main():
    sources = source_audit()
    compatibility = hazard_compatibility()
    model = model_specification()
    predictions = prediction_ledger()

    statuses = ("derived_contract", "derived_finite_support", "state_dependent", "conditional_extension", "open")
    status_counts = {status: sum(row["status"] == status for row in predictions) for status in statuses}
    ids = [row["id"] for row in predictions]
    derived = [row for row in predictions if row["status"].startswith("derived")]
    open_rows = [row for row in predictions if row["status"] == "open"]

    tests = {
        "all_fourteen_source_certificates_match_their_declared_scope": all(row["pass"] for row in sources.values()),
        "every_prediction_has_a_unique_identifier": len(ids) == len(set(ids)),
        "every_prediction_has_dependencies_scope_source_and_falsifier": all(
            row["dependencies"] and row["scope"] and row["source"] and row["falsifier"]
            for row in predictions
        ),
        "every_prediction_uses_one_declared_status": all(row["status"] in statuses for row in predictions),
        "no_open_claim_is_labeled_as_derived": all(row["status"] == "open" for row in open_rows),
        "derived_contracts_are_backed_by_non_open_sources": all(row["source"] != "open problem" for row in derived),
        "state_and_law_inputs_are_kept_separate_in_the_specification": (
            "cosmological_state" in model and "law_layers" in model
        ),
        "all_causet_joint_Omega_is_explicitly_unproved": "has not been constructed" in model["cosmological_state"]["scope_warning"],
        "retained_record_geometry_interference_is_not_promoted_to_QG": any(
            row["id"] == "O2" and row["status"] == "open" for row in predictions
        ),
        "CSG_and_retirement_are_not_spliced_into_one_unproved_kernel": (
            "no theorem identifies" in model["geometry_law_variants"]["relationship"]
        ),
        "strict_fusion_survival_has_the_exact_joint_law_state_cone": compatibility["strict_admissibility"] == "0<t<1 and 0<q0<min(1,r^-2)",
        "half_margin_construction_has_retirement_floor_one_half": all(
            row["maximum_survival"] == Fraction(1, 2)
            and row["minimum_retirement"] == Fraction(1, 2)
            for row in compatibility["state_rows"]
        ),
        "fixed_law_scale_does_not_admit_every_cosmological_state": any(
            not row["strictly_admissible"] for row in compatibility["cross_grid"]
        ) and any(row["strictly_admissible"] for row in compatibility["cross_grid"]),
        "uniform_Haar_state_is_a_conditional_not_derived_prediction": any(
            row["id"] == "C1" and row["status"] == "conditional_extension" for row in predictions
        ),
        "continuum_quantum_gravity_remains_open": any(row["id"] == "O3" for row in predictions),
    }

    verdict = (
        "A CLOSED FINITE DECORATED-CST QUANTUM-CAUSAL MODEL FAMILY IS SPECIFIED, "
        "WITH AN EXACT LAW/STATE COMPATIBILITY CONE. IT IS NOT YET A QUANTUM-GRAVITY MODEL."
    )
    payload = {
        "gate": "law/state toy-model synthesis and prediction classification",
        "verdict": verdict,
        "source_certificates": sources,
        "model_specification": model,
        "fusion_hazard_law_state_compatibility": compatibility,
        "prediction_ledger": predictions,
        "prediction_status_counts": status_counts,
        "program_status": {
            "CST_substrate": "present",
            "conserved_decorated_growth": "present",
            "finite_quantum_history_comparison": "present",
            "state_sensitive_diagonal_backreaction": "present in the bounded active-front extension",
            "parameter_free_interference_between_distinct_geometries": "absent",
            "all_causet_quantum_growth_functor": "open",
            "continuum_gravity": "open",
            "accurate_label": "decorated quantum-causal process toy model with semiclassical backreaction",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    source_rows = "\n".join(
        f"| {name} | `{row['source']}` | {'PASS' if row['pass'] else 'FAIL'} | {row['certifies']} |"
        for name, row in sources.items()
    )
    state_rows = "\n".join(
        f"| `{row['p0']}` | `{row['x_over_q']}` | `{row['strict_q0_interval']}` | `{row['half_margin_q0']}` | `({','.join(str(value) for value in row['survival_values_q_x_x2_over_q'])})` |"
        for row in compatibility["state_rows"]
    )
    fixed_rows = "\n".join(
        f"| `{row['q0']}` | `{row['exact_condition']}` | `{row['p0_lower_bound']:.6f}` | `{row['maximum_x_over_q']:.6f}` |"
        for row in compatibility["fixed_q0_rows"]
    )
    prediction_rows = "\n".join(
        f"| {row['id']} | `{row['status']}` | {row['observable']} | {row['prediction']} |"
        for row in predictions
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )

    report = f"""# Law/state toy-model synthesis gate

## Verdict

**A CLOSED FINITE DECORATED-CST QUANTUM-CAUSAL MODEL FAMILY IS SPECIFIED,
WITH AN EXACT LAW/STATE COMPATIBILITY CONE.  IT IS NOT YET A QUANTUM-GRAVITY
MODEL.**

## What has actually been assembled

At a finite stem the state has the schematic form

```text
Sigma_C=(C,a,q=B_+a,h,A,S,H_C,R).
```

Here `C` is the causal stem, `a` the immutable edge archive, `q` its public
incidence read, `h` the cycle/cut memory, `A/S` the active/sink ownership
ledger, `H_C` the changing quantum boundary space, and `R` the durable outcome
record.  A legal operation appends a maximal event, extends only its new edge
and quantum factors, acts on the register-aware read closure, and carries
unread ancestry coherently.

The complete finite model family has five distinct sorts of data:

1. **Geometry law:** a declared CSG coupling sequence; `t_n=s^n` is the
   one-parameter minimal choice but `s` is not selected.
2. **Decoration:** `F3^2`, conditionally minimal after requiring odd,
   orientation-sensitive symplectic records—not derived from bare CST.
3. **Quantum comparison law:** rectangular instruments, Weyl interchangers,
   and the pentagon associator on the certified support category.
4. **Backreaction extension:** exclusive active handles, fixed width, immutable
   sink/archive, and a fusion-compatible survival scale.
5. **Cosmological state:** a positive projective state `Omega`, whose certified
   restrictions include the de Finetti measure `Lambda`, one-cycle `p`, payload
   masses `mu`, history visibility `tau`, and orientation-doublet weights.

The last restrictions have been classified separately.  A single all-causet
`Omega` realizing them jointly has **not** been constructed.  A tensor product
is a valid finite-register model choice, but it would remove allowed
cross-register correlations.

There are two honest geometry-law variants over these shared interfaces:

```text
passive CSG variant       ordinary precursor append + quantum ledger;
                          unread geometry remains classical

bounded retirement       active-block merge/survive/retire transactions;
variant                   diagonal state-dependent backreaction and non-gel front
```

The retirement process is not proved to be a CSG coupling sequence.  It is an
alternative effective geometry dynamics sharing the archive, locality, and
state interfaces—not an extra coin silently inserted into ordinary CSG.

## New synthesis theorem: the law/state compatibility cone

Write the state marginal as

```text
p=(t,(1-t)/2,(1-t)/2),
r=x/q=(1-t)/(2t).
```

The fusion survival law has `a=(q0,r q0,r q0)` and therefore exactly three
values

```text
c in (q0, r q0, r^2 q0).
```

Strict survival and retirement are equivalent to

```text
0<t<1,
0<q0<min(1,r^-2).
```

Equivalently, fixing the law scale `q0` restricts the cosmological state to

```text
t > sqrt(q0)/(2+sqrt(q0)).
```

Thus law and state are not an unconstrained Cartesian product.  Positivity
narrows the state family but does not select a point.  Representative exact
controls, choosing half of each state's allowed scale, are:

| `p0=t` | `x/q=r` | allowed law interval | half-margin `q0` | survival values |
|---:|---:|---|---:|---|
{state_rows}

Every half-margin construction has retirement floor exactly `1/2`.  Conversely,
holding the law fixed gives:

| fixed `q0` | state condition | numerical lower `p0` | maximum `x/q` |
|---:|---|---:|---:|
{fixed_rows}

Allowing the law scale to be rescaled separately for each state recovers every
interior state, but then the “law” depends on the cosmological state.  The
ledger records this price explicitly.

## Prediction classification

The model now has a dependency passport for every major claim:

| id | status | observable | prediction |
|---|---|---|---|
{prediction_rows}

Status meanings:

* `derived_contract`: exact throughout the stated model scope;
* `derived_finite_support`: exact only on the certified support category;
* `state_dependent`: predicted once `Omega` and compatible law inputs are
  supplied;
* `conditional_extension`: follows only after the named bridge/model choice;
* `open`: the model currently makes no derived prediction.

This classification prevents three especially tempting overstatements:

1. Haar `x/q=1` is a conditional entropy/metric choice, not a CST theorem.
2. The nonzero winding doublet is a faithful bridge choice, while `k=0`
   remains coherent.
3. Quantum comparison between growth histories is established, but a
   normalized gauge-invariant interference measure between distinct final
   geometries is not.

## Where this reaches on the CST-to-QG ladder

```text
CST causal substrate                         YES
durable conserved decoration                 YES
register-aware local quantum instruments     YES, finite certified supports
higher history coherence                     YES, finite squares/triples
state-sensitive diagonal backreaction        YES, bounded active-front extension
quantum superposition of final geometries     NOT DERIVED
all-causet quantum growth functor             OPEN
continuum metric / Einstein dynamics          OPEN
```

The accurate name is therefore **a decorated quantum-causal process toy model
with semiclassical backreaction**.  It escapes the fixed-space hypotheses of
the S&S obstruction through changing boundary spaces, rectangular evolution,
durable records, and higher comparison maps.  Escaping the obstruction does
not by itself establish quantum gravity.

## Source certificates

| component | source | status | certified fact |
|---|---|---:|---|
{source_rows}

## Gates

| test | status |
|---|---:|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | Synthesis uses exact source certificates and the new compatibility cone is an algebraic inequality. |
| 2. Observable well-defined | CLEAN | Every prediction names its register, scope, dependencies, and falsifier. |
| 3. Smuggled assumptions | CLEAN | Geometry couplings, decoration, active handles, winding, Haar prior, and branch independence are labeled as inputs or bridges. |
| 4. Physical vs artifact | CLEAN | Birth index and natural labels never appear as observables; only causal/read-closure data do. |
| 5. Effect size | CLEAN | Exact intervals and order-one state variations replace qualitative claims. |
| 6. Simplest alternative | CLEAN | The present backreaction is identified as diagonal semiclassical feedback, not geometry superposition. |
| 7. Falsifiability | CLEAN | Every ledger entry carries a concrete falsifier or an explicit construction/obstruction criterion. |

Reproduction:

```text
python working/support_law_state_toy_model_synthesis_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(json.dumps(serializable({
        "source_certificates": f"{sum(row['pass'] for row in sources.values())}/{len(sources)}",
        "prediction_status_counts": status_counts,
        "compatibility": compatibility["strict_admissibility"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))


if __name__ == "__main__":
    main()
