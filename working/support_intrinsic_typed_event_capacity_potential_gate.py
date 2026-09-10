"""Intrinsic typed-event capacity-potential gate.

Use only operational features already certified in the project: graph-cycle
creation, durable publication, conserved seam completion, and common-future
record interaction.  The gate asks whether those invariant features determine
a scalar geometry response or only a vector space of possible couplings.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_intrinsic_typed_event_capacity_potential_gate.json"
RESULT_PATH = HERE / "support_intrinsic_typed_event_capacity_potential_gate_result.md"
TOL = 2.0e-12

DELTA = 1.0 / 12.0
LOG3 = math.log2(3.0)
LOG9 = math.log2(9.0)


def load(name: str):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, (np.floating, np.integer, np.bool_)):
        return value.item()
    return value


def component_count(vertices, edges) -> int:
    vertices = tuple(vertices)
    adjacency = {vertex: set() for vertex in vertices}
    for first, second in edges:
        adjacency[first].add(second)
        adjacency[second].add(first)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            current = stack.pop()
            newly_seen = adjacency[current] & unseen
            unseen -= newly_seen
            stack.extend(newly_seen)
    return count


def beta_one(vertices, edges) -> int:
    return len(edges) - len(vertices) + component_count(vertices, edges)


def relabel_graph(vertices, edges, permutation):
    mapping = {old: new for old, new in zip(vertices, permutation)}
    return tuple(mapping[vertex] for vertex in vertices), {
        tuple(sorted((mapping[first], mapping[second]))) for first, second in edges
    }


def main() -> None:
    closure_source = load("support_rank_one_closure_publication_process_gate.json")
    seam_source = load("support_overlapping_geometry_junction_seam_composition_gate.json")
    three_source = load("support_three_observer_record_valuation_composition_gate.json")
    disjoint_source = load("support_disjoint_record_capacity_additivity_gate.json")

    # A one-parent append extends a tree.  A two-parent top closes the minimal
    # diamond.  These are unoriented Hasse-graph ranks and hence relabeling
    # invariants; F3^2 contributes two trits per new graph cycle.
    transport_parent_vertices = (0,)
    transport_parent_edges: set[tuple[int, int]] = set()
    transport_child_vertices = (0, 1)
    transport_child_edges = {(0, 1)}
    transport_cycle_jump = (
        beta_one(transport_child_vertices, transport_child_edges)
        - beta_one(transport_parent_vertices, transport_parent_edges)
    )

    closure_parent_vertices = (0, 1, 2)
    closure_parent_edges = {(0, 1), (0, 2)}
    closure_child_vertices = (0, 1, 2, 3)
    closure_child_edges = {(0, 1), (0, 2), (1, 3), (2, 3)}
    closure_cycle_jump = (
        beta_one(closure_child_vertices, closure_child_edges)
        - beta_one(closure_parent_vertices, closure_parent_edges)
    )

    transport_relabel_failures = 0
    for permutation in itertools.permutations(transport_child_vertices):
        vertices, edges = relabel_graph(
            transport_child_vertices, transport_child_edges, permutation
        )
        if beta_one(vertices, edges) != beta_one(
            transport_child_vertices, transport_child_edges
        ):
            transport_relabel_failures += 1

    closure_relabel_failures = 0
    for permutation in itertools.permutations(closure_child_vertices):
        vertices, edges = relabel_graph(
            closure_child_vertices, closure_child_edges, permutation
        )
        if beta_one(vertices, edges) != beta_one(
            closure_child_vertices, closure_child_edges
        ):
            closure_relabel_failures += 1

    pointer_atoms = closure_source["publication_channel"]["pointer_dimension"]
    holonomy_atoms = len(closure_source["gauge_and_covariance"]["holonomy_histogram"])
    deterministic_copy_joint_atoms = len({(value, value) for value in range(pointer_atoms)})
    physical_copy_capacity_increment = (
        math.log2(deterministic_copy_joint_atoms) - math.log2(holonomy_atoms)
    )
    public_access_capacity_increment = math.log2(pointer_atoms)

    seam_atoms = seam_source["full_decoration"]["seam_register_cardinality"]
    seam_ratios = {
        row["global_to_local_fiber_ratio"]
        for row in seam_source["scalar_F3_composition"]
    }
    seam_capacity_increment = math.log2(seam_atoms)

    # Vector-valued operational signature.  Coordinates are structural, not
    # response strengths, and an actual event may add several primitive rows.
    signature_columns = (
        "causal_append",
        "cycle_capacity_unit",
        "public_access_unit",
        "seam_capacity_unit",
        "common_future_read_arity",
    )
    primitive_signatures = {
        "transport": (1, 0, 0, 0, 0),
        "cycle_closure": (1, 1, 0, 0, 0),
        "publication": (0, 0, 1, 0, 1),
        "seam_join": (0, 0, 0, 1, 2),
        "common_future_join": (1, 0, 0, 0, 2),
    }
    signature_matrix = np.array(list(primitive_signatures.values()), dtype=float)
    signature_rank = int(np.linalg.matrix_rank(signature_matrix, tol=TOL))
    unique_signature_count = len(set(primitive_signatures.values()))
    closure_publication_composite = tuple(
        primitive_signatures["cycle_closure"][index]
        + primitive_signatures["publication"][index]
        for index in range(len(signature_columns))
    )

    # Scalar Hartley size alone gives the same log9 magnitude to three
    # operations with different causal/read/write meanings.
    scalar_capacity_rows = {
        "cycle_closure_hidden_fiber": closure_cycle_jump * LOG9,
        "publication_public_subalgebra": public_access_capacity_increment,
        "seam_relative_allocation": seam_capacity_increment,
        "transport_physical_cycle": transport_cycle_jump * LOG9,
    }

    kappa = three_source["three_context_deficit"]["kappa=3-log2(7)"]
    correlated_defect = -disjoint_source["capacity_comparison"][
        "correlated_support_Hartley_defect"
    ]
    full_product_defect = (
        disjoint_source["capacity_comparison"]["Hartley_15"]
        - disjoint_source["capacity_comparison"]["Hartley_3_plus_5"]
    )
    typed_interactions_bits = {
        "full_C3_tensor_C5_product": full_product_defect,
        "correlated_C3_C5_support": correlated_defect,
        "D67_three_way_fixed_cardinality_constraint": -kappa,
        "F3_squared_Mayer_Vietoris_seam_surplus": seam_capacity_increment,
    }
    conditional_geometry_interactions = {
        name: DELTA * value for name, value in typed_interactions_bits.items()
    }

    gamma_lower = -2.0 / 3.0
    gamma_upper = 1.0 / 3.0
    conditional_interactions_inside_D68 = all(
        gamma_lower - TOL <= value <= gamma_upper + TOL
        for value in conditional_geometry_interactions.values()
    )

    # The type algebra supplies independent invariant coordinates.  These
    # distinct positive covectors all define admissible witness responses, so
    # no coefficient is selected merely by having the signatures.
    coupling_covectors = {
        "cycle_only": (1.0 / 12.0, 0.0, 0.0),
        "public_only": (0.0, 1.0 / 12.0, 0.0),
        "seam_only": (0.0, 0.0, 1.0 / 12.0),
        "balanced": (1.0 / 18.0, 1.0 / 18.0, 1.0 / 18.0),
        "opposite_public": (1.0 / 12.0, -1.0 / 12.0, 1.0 / 24.0),
    }
    event_feature_units = {
        "transport": (0.0, 0.0, 0.0),
        "closure_without_publication": (1.0, 0.0, 0.0),
        "publication_of_existing_holonomy": (0.0, 1.0, 0.0),
        "closure_and_publication": (1.0, 1.0, 0.0),
        "seam_join": (0.0, 0.0, 1.0),
    }
    response_rows = []
    for law_name, covector in coupling_covectors.items():
        responses = {}
        for event_name, features in event_feature_units.items():
            shift = sum(weight * feature for weight, feature in zip(covector, features))
            responses[event_name] = 0.5 + shift
        response_rows.append({
            "law": law_name,
            "covector": covector,
            "responses": responses,
            "positive": all(0.0 <= value <= 1.0 for value in responses.values()),
        })
    response_vectors = {
        tuple(round(value, 12) for value in row["responses"].values())
        for row in response_rows
    }

    # Existing C51 and C35 mechanisms explicitly carry nonzero type features
    # while leaving their registered endpoint geometry probabilities unchanged.
    publication_prior_geometry_unchanged = closure_source[
        "cylinder_and_spectator"
    ]["geometry_marginal_unchanged"]
    seam_endpoint_residual = seam_source["endpoint_probability_audit"][
        "maximum_residual"
    ]

    tests = {
        "all_upstream_role_and_interaction_certificates_pass": (
            closure_source["all_tests_pass"]
            and seam_source["all_tests_pass"]
            and three_source["all_tests_pass"]
            and disjoint_source["all_tests_pass"]
        ),
        "one_parent_transport_has_zero_cycle_rank_jump": transport_cycle_jump == 0,
        "two_parent_diamond_closure_has_unit_cycle_rank_jump": (
            closure_cycle_jump == 1
            and closure_source["geometry"]["rank_jump"] == 1
        ),
        "graph_role_signatures_are_relabeling_invariant": (
            transport_relabel_failures == 0 and closure_relabel_failures == 0
        ),
        "F3_squared_cycle_closure_creates_nine_hidden_holonomy_values": (
            holonomy_atoms == 9
            and abs(scalar_capacity_rows["cycle_closure_hidden_fiber"] - LOG9) < TOL
        ),
        "publication_has_nine_public_outcomes_but_no_new_physical_copy_capacity": (
            pointer_atoms == 9
            and deterministic_copy_joint_atoms == 9
            and abs(physical_copy_capacity_increment) < TOL
            and abs(public_access_capacity_increment - LOG9) < TOL
        ),
        "every_geometry_pair_has_the_same_F3_squared_seam_factor_nine": (
            seam_ratios == {3}
            and seam_atoms == 9
            and abs(seam_capacity_increment - LOG9) < TOL
        ),
        "primitive_causal_read_write_signatures_are_distinct": (
            unique_signature_count == len(primitive_signatures)
        ),
        "typed_signature_matrix_has_five_independent_operational_directions": signature_rank == 5,
        "closure_copy_is_a_composite_signature_not_a_new_primitive_species": (
            closure_publication_composite == (1, 1, 1, 0, 1)
        ),
        "one_scalar_capacity_collapses_three_intrinsically_different_roles": (
            abs(scalar_capacity_rows["cycle_closure_hidden_fiber"] - LOG9) < TOL
            and abs(scalar_capacity_rows["publication_public_subalgebra"] - LOG9) < TOL
            and abs(scalar_capacity_rows["seam_relative_allocation"] - LOG9) < TOL
        ),
        "Hartley_Mobius_index_vanishes_on_the_full_product": abs(
            typed_interactions_bits["full_C3_tensor_C5_product"]
        ) < TOL,
        "correlated_support_has_exact_negative_log2_three_interaction": abs(
            typed_interactions_bits["correlated_C3_C5_support"] + LOG3
        ) < TOL,
        "fixed_cardinality_triple_has_exact_negative_kappa_interaction": abs(
            typed_interactions_bits["D67_three_way_fixed_cardinality_constraint"] + kappa
        ) < TOL,
        "conserved_Mayer_Vietoris_seam_has_exact_positive_log2_nine_surplus": abs(
            typed_interactions_bits["F3_squared_Mayer_Vietoris_seam_surplus"] - LOG9
        ) < TOL,
        "conditional_delta_times_Hartley_interactions_fit_the_D68_positive_window": conditional_interactions_inside_D68,
        "several_inequivalent_typed_coupling_covectors_are_positive": (
            all(row["positive"] for row in response_rows)
            and len(response_vectors) == len(response_rows)
        ),
        "existing_publication_and_seam_constructions_do_not_force_immediate_geometry_response": (
            publication_prior_geometry_unchanged and seam_endpoint_residual < TOL
        ),
        "incidence_and_record_algebras_determine_features_not_the_geometry_covector": (
            signature_rank == 5
            and len(response_vectors) == len(response_rows)
            and publication_prior_geometry_unchanged
        ),
    }

    verdict = (
        "QUALIFIED PASS WITH AN INTRINSIC TYPED-EVENT NORMAL FORM AND A "
        "COUPLING NONSELECTION THEOREM: TRANSPORT, CYCLE CREATION, PUBLICATION, "
        "SEAM COMPLETION, AND COMMON-FUTURE JOIN ARE DISTINGUISHED BY "
        "RELABELING-INVARIANT CAUSAL/READ/WRITE/HOMOLOGY SIGNATURES, AND A "
        "CLOSURE-COPY EVENT IS THEIR COMPOSITE RATHER THAN A NEW SPECIES. THE "
        "F3^2 ALGEBRA FIXES EXACT CAPACITY MAGNITUDES AND SIGNED MOBIUS "
        "INTERACTIONS: ZERO ON FULL PRODUCTS, -LOG2(3) FOR THE CORRELATED 3x5 "
        "SUPPORT, -(3-LOG2(7)) FOR THE FIXED-CARDINALITY TRIPLE, AND +LOG2(9) "
        "FOR THE MAYER-VIETORIS SEAM. BUT THE SAME LOG2(9) OCCURS AS HIDDEN "
        "CYCLE CAPACITY, PUBLIC ACCESS, AND SEAM CAPACITY, WHILE MULTIPLE "
        "INEQUIVALENT POSITIVE COUPLING COVECTORS SURVIVE. THE DECORATED CST "
        "THEREFORE DERIVES A VECTOR OF OPERATIONAL TYPE FEATURES, NOT THE "
        "SCALAR MAP FROM THOSE FEATURES TO GEOMETRY."
    )

    data = {
        "title": "Intrinsic typed-event capacity-potential gate",
        "verdict": verdict,
        "intrinsic_role_signatures": {
            "columns": signature_columns,
            "primitive_rows": primitive_signatures,
            "matrix_rank": signature_rank,
            "closure_publication_composite": closure_publication_composite,
            "interpretation": "roles are composable invariant features, not exclusive hand labels",
        },
        "capacity_ledger_bits": {
            "transport_cycle_jump": transport_cycle_jump,
            "closure_cycle_jump": closure_cycle_jump,
            "F3_squared_cycle_capacity": LOG9,
            "publication_pointer_atoms": pointer_atoms,
            "publication_physical_copy_capacity_increment": physical_copy_capacity_increment,
            "publication_public_access_increment": public_access_capacity_increment,
            "seam_atoms": seam_atoms,
            "seam_capacity_increment": seam_capacity_increment,
            "scalar_role_rows": scalar_capacity_rows,
        },
        "Hartley_Mobius_interactions_bits": typed_interactions_bits,
        "conditional_delta_interactions": {
            "delta": DELTA,
            "values": conditional_geometry_interactions,
            "all_inside_D68_gamma_window": conditional_interactions_inside_D68,
        },
        "coupling_nonselection": {
            "feature_coordinates": ("cycle", "public_access", "seam"),
            "event_feature_units": event_feature_units,
            "witness_laws": response_rows,
            "inequivalent_response_count": len(response_vectors),
            "existing_publication_geometry_unchanged": publication_prior_geometry_unchanged,
            "existing_seam_endpoint_probability_residual": seam_endpoint_residual,
        },
        "classification": {
            "D69": "derived_contract: invariant operational type signatures, their composite structure, exact capacity/Mobius ledger, scalar-capacity role degeneracy, and nonselection of the geometry coupling covector",
            "C69": "conditional_extension: after choosing C68 Hartley valuation and a universal delta coupling, set geometry interaction coefficients to delta times the signed supported-algebra/seam Mobius increments",
            "interpretation": "decorations can have different geometry-building meanings because they occupy distinct intrinsic type coordinates; the established algebra prices the coordinates but does not choose how geometry couples to them",
            "not_selected": [
                "whether cycle, publication, seam or interaction capacity sources geometry",
                "the coupling covector and equality or inequality of its components",
                "the universal delta assumption",
                "observer/publication eligibility and timing",
                "a nonlinear response, global normalization, metric or continuum law",
            ],
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
        "premortem": {
            "analytic_test_first": "CLEAN: graph ranks, atom ratios and Mobius increments are exact finite quantities",
            "observable": "CLEAN: type is the invariant causal/read/write/homology signature, not a semantic label",
            "smuggled_assumption": "CLEAN: Hartley-to-geometry coupling is C69 conditional and all covector freedom is displayed",
            "physical_vs_algorithmic": "CLEAN: graph ranks are exhausted under relabeling and source gates certify refoliation",
            "scale": "CLEAN: all capacities and delta-level response sizes are explicit",
            "simplest_alternative": "CLEAN: type classification without response determination is the accepted null result",
            "falsifier": "signature collision, incorrect rank/atom ratios, failed source covariance, or a unique covector derived from current contracts would refute D69",
        },
    }

    interaction_table = "\n".join(
        f"| {name} | {value:.12f} | {conditional_geometry_interactions[name]:.12f} |"
        for name, value in typed_interactions_bits.items()
    )
    response_table = "\n".join(
        "| {law} | {covector} | {responses} |".format(
            law=row["law"],
            covector=tuple(round(value, 6) for value in row["covector"]),
            responses=", ".join(
                f"{name}={value:.6f}" for name, value in row["responses"].items()
            ),
        )
        for row in response_rows
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )
    report = f"""# Intrinsic typed-event capacity-potential gate

## Verdict

**{verdict}**

## Events carry composable operational features

The intrinsic type signature uses only causal append status, cycle-rank
change, public-record writing, seam completion, and common-future read arity.
Transport, cycle closure, publication, seam join, and common-future join have
five distinct signatures. Their matrix has rank `{signature_rank}`. A
closure-copy operation is exactly the componentwise composite

```text
cycle closure + publication = {closure_publication_composite}.
```

This is a type system rather than a list of mutually exclusive particles: one
event may perform several operations.

## The capacity ledger is vector-valued

For `G=F3^2`, a unit graph-cycle jump creates nine hidden holonomy values,
worth `log2(9)={LOG9:.12f}` bits. Publishing that holonomy writes a nine-state
public pointer but adds zero physical state-space capacity, because the only
joint pairs are `(h,R)=(h,h)`. The conserved two-region seam also has nine
states and contributes `log2(9)` relative-allocation bits. A one-parent tree
transport has zero gauge-invariant cycle increment.

Thus scalar magnitude alone collapses three different meanings:

```text
hidden cycle capacity = public access capacity = seam capacity = log2(9),
```

while their causal/read/write signatures remain different.

## Exact signed interaction ledger

Once Hartley capacity is conditionally chosen, Möbius inversion gives:

| context | interaction bits | delta times interaction |
|---|---:|---:|
{interaction_table}

Full products have no interaction. Constraints that remove joint
possibilities give negative terms; a Mayer--Vietoris seam that supplies global
possibilities absent from the local tensor description gives a positive term.
At `delta=1/12`, every displayed value lies within the D68 positive synergy
window `[-2/3,1/3]`.

## Why the geometry law is not yet derived

The algebra supplies a feature vector. Geometry requires a covector mapping
cycle, public-access, seam, and interaction coordinates to an append
propensity. The following inequivalent positive witnesses all survive:

| law | coupling covector | event responses |
|---|---|---|
{response_table}

Moreover, the certified C51 publication process has a nonzero public type
feature while leaving prior geometry unchanged, and the C35 seam completion
has a nonzero seam feature while preserving endpoint probabilities. These are
explicit zero-coupling realizations, not evidence for a universal response.

## Classification

D69 derives the intrinsic vector-valued type normal form, its exact capacity
and signed interaction ledger, and the nonselection of a geometry covector.
C69 conditionally identifies geometry interaction with `delta` times the
Hartley/seam Möbius coefficient. The relative signs and ratios would then be
fixed by conserved structure, but adopting that coupling and its overall
scale remains new law data.

## Tests

| test | status |
|---|---:|
{test_table}

## Reproduction

```text
python working/support_intrinsic_typed_event_capacity_potential_gate.py
```
"""

    JSON_PATH.write_text(json.dumps(serializable(data), indent=2), encoding="utf-8")
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(f"tests={sum(tests.values())}/{len(tests)}")
    print(f"signature rank={signature_rank}; unique={unique_signature_count}")
    print(f"closure/publication/seam scalar capacity={LOG9:.12f} bits")
    print(f"typed response witnesses={len(response_vectors)}")
    if not all(tests.values()):
        raise SystemExit("intrinsic typed-event capacity-potential gate failed")


if __name__ == "__main__":
    main()
