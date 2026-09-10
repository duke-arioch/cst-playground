"""Joint-normalization trilemma for the decorated CST event transfer.

The preceding curvature gate found that the raw event amplitude is flat while
the separately row-normalized conditional mark law is not.  This gate asks
whether a canonical stochastic normalization preserves that flatness and also
retains charge-to-geometry backreaction.

The existing positive event weight factorizes as

    U(C -> C'; phi_e)
      = product_e r(phi_e) * V(C')/V(C),

where r(phi)=|af(phi)|^2 and V(C)=product_v cf(q_v)^2.  Therefore h=1/V is a
Doob/Perron gauge.  The gate verifies on every event through parent stage 3
that it removes all charge context.  Normalizing r to kappa=r/sum(r) then
gives a normalized DGC marked transitive-percolation control, but its unmarked
geometry marginal is exactly vanilla TP.

For contrast, retaining the unnormalized edge fugacity sum(r) and applying
only ordinary parent-row normalization produces geometry-dependent partition
sums.  A three-event 2+1 causet gives the minimal DGC obstruction.

This is a classification gate, not adoption of TP, a Doob state, or a new
geometry/archive coupling.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import joint_geometry_charge_cp as joint
import local_kernel_group_scan as growth


TOLERANCE = 1.0e-10
TP_P = 0.25
JSON_OUTPUT = HERE / "support_joint_doob_normalization_backreaction_trilemma_gate.json"
REPORT_OUTPUT = HERE / "support_joint_doob_normalization_backreaction_trilemma_gate_result.md"


def state_potential(charges, potential):
    return float(np.prod(potential[np.asarray(charges, dtype=int)]))


def raw_child_charges(group, charges, maxima, decorations):
    child = list(int(value) for value in charges) + [0]
    newborn = 0
    for maximum, decoration in zip(maxima, decorations):
        child[maximum] = int(group.add[child[maximum], decoration])
        newborn = int(group.add[newborn, decoration])
    child[-1] = newborn
    return tuple(child)


def geometry_weight(n, ideal, maxima):
    return (TP_P ** len(maxima)) * ((1.0 - TP_P) ** (n - ideal.bit_count()))


def one_edge_perron_gate(group, reduced_edge_weight, potential):
    order = group.order
    transfer = np.zeros((order, order), dtype=float)
    raw = np.zeros((order, order), dtype=float)
    for q in range(order):
        for phi in range(order):
            value = abs(
                growth.event_weight(group, (q, q), (1,), (phi,))
            ) ** 2
            raw[q, phi] = value
            transfer[q, int(group.add[q, phi])] = value

    eigenvalues, eigenvectors = np.linalg.eig(transfer)
    perron_index = int(np.argmax(eigenvalues.real))
    perron_value = float(eigenvalues[perron_index].real)
    numerical_vector = np.abs(eigenvectors[:, perron_index].real)
    numerical_vector /= numerical_vector[0]

    analytic_vector = 1.0 / potential
    analytic_vector /= analytic_vector[0]
    expected_value = float(np.sum(reduced_edge_weight))
    eigen_residual = float(
        np.max(np.abs(transfer @ analytic_vector - expected_value * analytic_vector))
    )
    vector_residual = float(np.max(np.abs(numerical_vector - analytic_vector)))

    doob = np.zeros_like(raw)
    for q in range(order):
        for phi in range(order):
            q_phi = int(group.add[q, phi])
            doob[q, phi] = (
                raw[q, phi]
                * analytic_vector[q_phi]
                / (expected_value * analytic_vector[q])
            )
    kappa = reduced_edge_weight / expected_value
    doob_context_residual = float(np.max(np.abs(doob - kappa[None, :])))
    row_sum_residual = float(np.max(np.abs(np.sum(doob, axis=1) - 1.0)))
    context_tv_diameter = max(
        0.5 * float(np.sum(np.abs(doob[left] - doob[right])))
        for left in range(order)
        for right in range(left)
    )

    sorted_moduli = sorted((abs(value) for value in eigenvalues), reverse=True)
    return {
        "transfer_is_strictly_positive": bool(np.min(transfer) > 0),
        "perron_eigenvalue_numeric": perron_value,
        "perron_eigenvalue_expected_sum_r": expected_value,
        "perron_value_residual": abs(perron_value - expected_value),
        "positive_harmonic_vector_numeric_normalized": numerical_vector.tolist(),
        "positive_harmonic_vector_expected_1_over_H": analytic_vector.tolist(),
        "harmonic_eigen_residual": eigen_residual,
        "harmonic_vector_residual": vector_residual,
        "perron_modulus_gap": float(sorted_moduli[0] - sorted_moduli[1]),
        "doob_mark_rows": doob.tolist(),
        "context_free_kappa": kappa.tolist(),
        "doob_to_kappa_residual": doob_context_residual,
        "doob_row_sum_residual": row_sum_residual,
        "doob_context_TV_diameter": context_tv_diameter,
        "unique_positive_perron_ray": bool(
            np.min(transfer) > 0
            and eigen_residual <= TOLERANCE
            and vector_residual <= TOLERANCE
        ),
    }


def finite_event_census(group, edge_weight, potential, kappa):
    states, _, source_event_counts = growth.build_growth(group, 4)
    factorization_residual = 0.0
    doob_residual = 0.0
    factorized_row_residual = 0.0
    geometry_marginal_residual = 0.0
    events_tested = 0
    parents_tested = 0
    ideals_tested = 0

    for n in (1, 2, 3):
        for mask, charges in states[n]:
            parents_tested += 1
            parent_potential = state_potential(charges, potential)
            factorized_row_sum = 0.0
            for ideal, maxima in growth.ideals_and_maxelts(mask, n):
                ideals_tested += 1
                geom = geometry_weight(n, ideal, maxima)
                ideal_mark_sum = 0.0
                for decorations in itertools.product(
                    range(group.order), repeat=len(maxima)
                ):
                    events_tested += 1
                    child = raw_child_charges(
                        group, charges, maxima, decorations
                    )
                    child_potential = state_potential(child, potential)
                    raw = abs(
                        growth.event_weight(
                            group, charges, maxima, decorations
                        )
                    ) ** 2
                    edge_product = float(np.prod([
                        edge_weight[decoration] for decoration in decorations
                    ]))
                    expected = edge_product * child_potential / parent_potential
                    factorization_residual = max(
                        factorization_residual, abs(raw - expected)
                    )
                    transformed = raw * parent_potential / child_potential
                    doob_residual = max(
                        doob_residual, abs(transformed - edge_product)
                    )

                    mark_probability = float(np.prod([
                        kappa[decoration] for decoration in decorations
                    ]))
                    ideal_mark_sum += mark_probability
                    factorized_row_sum += geom * mark_probability

                geometry_marginal_residual = max(
                    geometry_marginal_residual,
                    abs(geom * ideal_mark_sum - geom),
                )
            factorized_row_residual = max(
                factorized_row_residual, abs(factorized_row_sum - 1.0)
            )

    return {
        "parent_stages": [1, 2, 3],
        "states_by_stage": {str(n): len(states[n]) for n in states},
        "source_event_counts_by_parent_stage": {
            str(n): int(count) for n, count in source_event_counts.items()
        },
        "parents_tested": parents_tested,
        "precursor_ideals_tested": ideals_tested,
        "decorated_events_tested": events_tested,
        "raw_event_potential_factorization_residual": factorization_residual,
        "doob_cancellation_to_edge_product_residual": doob_residual,
        "factorized_joint_row_sum_residual": factorized_row_residual,
        "unmarked_geometry_marginal_to_vanilla_TP_residual": (
            geometry_marginal_residual
        ),
        "all_checks_pass": bool(
            factorization_residual <= TOLERANCE
            and doob_residual <= TOLERANCE
            and factorized_row_residual <= TOLERANCE
            and geometry_marginal_residual <= TOLERANCE
        ),
    }


def strict_raw_geometry_partitions(group, edge_sum):
    states, _, _ = growth.build_growth(group, 4)
    by_stage = {}
    representatives = {}
    for n in (1, 2, 3):
        by_mask = {}
        for mask, _ in states[n]:
            if mask in by_mask:
                continue
            partition = 0.0
            for ideal, maxima in growth.ideals_and_maxelts(mask, n):
                partition += geometry_weight(n, ideal, maxima) * (
                    edge_sum ** len(maxima)
                )
            by_mask[mask] = partition
        values = list(by_mask.values())
        by_stage[str(n)] = {
            "unlabeled_geometry_representatives": len(values),
            "minimum_partition": min(values),
            "maximum_partition": max(values),
            "maximum_over_minimum": max(values) / min(values),
            "distinct_partitions_tolerance_1e_10": len({
                round(value, 10) for value in values
            }),
        }
        representatives[n] = by_mask

    # At two elements the masks are the antichain (0) and the chain (one bit).
    antichain_partition = representatives[2][0]
    chain_partition = next(
        value for mask, value in representatives[2].items() if mask != 0
    )
    return {
        "partition_ranges_by_parent_stage": by_stage,
        "minimal_2_plus_1_DGC_witness": {
            "final_geometry": (
                "three-event disjoint union of a two-chain and one isolated event"
            ),
            "intermediate_geometries": ["two-antichain", "two-chain"],
            "two_antichain_outgoing_partition": antichain_partition,
            "two_chain_outgoing_partition": chain_partition,
            "normalized_path_ratio": antichain_partition / chain_partition,
            "absolute_log_path_ratio": abs(
                math.log(antichain_partition / chain_partition)
            ),
            "DGC_pass": bool(
                abs(antichain_partition - chain_partition) <= TOLERANCE
            ),
        },
        "stage_only_normalizer_exists_through_stage_3": all(
            row["maximum_over_minimum"] - 1.0 <= TOLERANCE
            for row in by_stage.values()
        ),
    }


def main():
    group = joint.GROUP
    # event_weight uses af=exp(-beta*d/2)*phase and cf=exp(-gamma*d).
    edge_weight = np.exp(-growth.BETA * group.distance.astype(float))
    charge_potential = np.exp(-2.0 * growth.GAMMA * group.distance.astype(float))
    # If only the evolving predecessor register is retained, the newborn
    # potential H(phi) has been traced out of the state and belongs to the
    # reduced edge weight.  On the full archive it remains in V(child) and is
    # instead cancelled by the full-state h=1/V gauge.
    reduced_edge_weight = edge_weight * charge_potential
    edge_sum = float(np.sum(edge_weight))
    kappa = edge_weight / edge_sum

    perron = one_edge_perron_gate(
        group, reduced_edge_weight, charge_potential
    )
    census = finite_event_census(group, edge_weight, charge_potential, kappa)
    strict = strict_raw_geometry_partitions(group, edge_sum)

    intrinsic_normalization_pass = bool(
        perron["unique_positive_perron_ray"] and census["all_checks_pass"]
    )
    retains_context = perron["doob_context_TV_diameter"] > TOLERANCE
    geometry_backreaction = (
        census["unmarked_geometry_marginal_to_vanilla_TP_residual"]
        > TOLERANCE
    )

    result = {
        "experiment": "joint Doob-normalization/backreaction trilemma gate",
        "scope": {
            "group": group.name,
            "geometry_control": (
                "single-type symmetric D41 member, i.e. transitive "
                f"percolation with p={TP_P}"
            ),
            "mark_transfer": "existing positive |event_weight|^2",
            "archive_read": "full current vertex-charge context",
            "programme_adoption": False,
            "numerical_tolerance": TOLERANCE,
        },
        "analytic_factorization": {
            "edge_weight_r": edge_weight.tolist(),
            "edge_weight_sum_S": edge_sum,
            "reduced_one_register_edge_weight_rho_equals_r_times_H": (
                reduced_edge_weight.tolist()
            ),
            "reduced_one_register_edge_sum": float(np.sum(reduced_edge_weight)),
            "charge_potential_H": charge_potential.tolist(),
            "state_potential": "V(C)=product_v H(q_v)",
            "identity": (
                "|event_weight|^2 = [product_Hasse_birth_edges r(phi)] "
                "V(child)/V(parent)"
            ),
            "doob_gauge": "h(C)=1/V(C)",
            "read_boundary_note": (
                "The reduced active-register Perron problem assigns the "
                "discarded newborn H(phi) to rho(phi)=r(phi)H(phi).  The full "
                "archive retains it in V(child), so full h=1/V cancellation "
                "leaves r(phi).  Both laws are q-independent, but the chosen "
                "read boundary fixes which context-free law results."
            ),
        },
        "one_edge_perron_certificate": perron,
        "full_finite_event_census": census,
        "factorized_completion_history_measure": {
            "formula": (
                "Pr(final decorated causet)=p^(number of Hasse links) "
                "(1-p)^(number of incomparable pairs) product_edges kappa(phi_e)"
            ),
            "depends_only_on_final_decorated_causet": True,
            "DGC_analytic": True,
            "unmarked_marginal": "ordinary transitive percolation",
        },
        "strict_raw_parent_row_normalization": strict,
        "trilemma": {
            "naive_contextual_row_normalization": (
                "retains charge response but fails DGC, as certified by the "
                "preceding curvature gate"
            ),
            "intrinsic_positive_doob_normalization": (
                "is unique after specifying the reduced one-register read and "
                "restores flatness, but maps every charge context to the same kappa"
            ),
            "factorized_joint_stochastic_completion": (
                "combining kappa on each newborn Hasse edge with symmetric TP "
                "is normalized and DGC, but its unmarked geometry is exactly TP"
            ),
            "remaining_live_branch": (
                "contextual covariant backreaction requires a nonfactorizing "
                "geometry-archive h/state or a new joint law"
            ),
        },
        "premortem": {
            "analytical_test_first": (
                "CLEAN: potential factorization and Perron vector are derived "
                "before the finite census"
            ),
            "observable_well_defined": (
                "CLEAN: row stochasticity, DGC path ratios, and the unmarked "
                "geometry marginal are explicit"
            ),
            "smuggled_assumptions": (
                "CLEAN: TP p and local Doob normalization are declared controls, "
                "not derived programme dynamics"
            ),
            "algorithm_artifact": "CLEAN: deterministic exhaustive census; no sampling or fit",
            "effect_size": (
                "CLEAN: exact-zero residuals and the minimal order-one path "
                "ratio are reported"
            ),
            "simplest_alternative": (
                "CLEAN: the pure-potential/gauge explanation is tested directly"
            ),
            "falsifiability": (
                "CLEAN: a nonconstant Doob row, a nonzero geometry marginal "
                "shift, or equal strict partitions would overturn the classification"
            ),
        },
        "decision": {
            "positive_doob_normalization_exists_after_read_boundary_fixed": (
                intrinsic_normalization_pass
            ),
            "normalization_is_unique_before_read_boundary_choice": False,
            "intrinsic_normalization_retains_charge_context": retains_context,
            "intrinsic_factorized_completion_backreacts_on_geometry": geometry_backreaction,
            "strict_parent_row_normalization_preserves_DGC": strict[
                "minimal_2_plus_1_DGC_witness"
            ]["DGC_pass"],
            "existing_factorized_data_select_contextual_covariant_backreaction": False,
            "programme_status_changed": False,
        },
        "interpretation": (
            "The existing incidence weight carries charge dependence as a "
            "multiplicative state potential.  The unique intrinsic positive "
            "Doob gauge on a specified reduced read removes that potential and "
            "leaves context-free edge marks; the full-archive gauge does the "
            "same with a boundary-dependent mark distribution.  "
            "With symmetric TP this is a valid normalized covariant joint law, "
            "but decorations are causally inert after marginalization.  Keeping "
            "the contextual normalized law breaks DGC, while normalizing the "
            "strict raw joint rows also breaks DGC because their partitions "
            "depend on intermediate geometry.  Thus the present factorized "
            "ingredients do not derive backreaction; the only live route is a "
            "nonfactorizing geometry-archive evaluation state or joint law."
        ),
    }

    JSON_OUTPUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    witness = strict["minimal_2_plus_1_DGC_witness"]
    stage_two = strict["partition_ranges_by_parent_stage"]["2"]
    report = f"""# Joint Doob-normalization/backreaction trilemma gate

## Verdict

**A normalized covariant completion exists after a read boundary is fixed, but
it gauges away the charge context and returns the causally inert decorated
model.**  Retaining contextual mark probabilities breaks DGC; strict row
normalization of the raw joint transfer also breaks DGC.  Contextual covariant
backreaction is therefore not supplied by the present factorized ingredients.

No construction in this gate is admitted into the programme.

## Analytic result

For the existing event weight, define

```text
r(phi)=|af(phi)|^2,
H(q)=cf(q)^2,
V(C)=product_v H(q_v).
```

Then every append event satisfies

```text
|W(C -> C'; phi_e)|^2
  = [product_e r(phi_e)] V(C')/V(C).
```

Thus the charge dependence is a multiplicative potential.  The positive
Doob gauge `h(C)=1/V(C)` cancels it.  In the reduced one-active-register
sector, the newborn potential has left the retained state, so the reduced edge
weight is `rho(phi)=r(phi)H(phi)`.  Its raw transfer matrix is strictly
positive, and Perron-Frobenius makes the positive harmonic ray unique after
that read boundary is fixed.  Its eigenvalue is

```text
S_reduced=sum_phi rho(phi)={float(np.sum(reduced_edge_weight)):.12g}.
```

After stochastic normalization,

```text
P_Doob,reduced(phi|q)=rho(phi)/S_reduced,
```

independent of `q`.  On the full retained archive, `h=1/V` instead leaves
`r(phi)` and its link normalization `r(phi)/sum(r)`.  These two context-free
laws differ because they retain different boundaries; neither retains charge
backreaction.  The measured reduced context TV diameter is
{perron['doob_context_TV_diameter']:.3e} and the analytic/numerical Perron-vector
residual is {perron['harmonic_vector_residual']:.3e}.

## Full finite event census

Every one of {census['decorated_events_tested']:,} decorated append events
through parent stage 3 satisfies the potential factorization.  Residuals are:

| check | maximum residual |
|---|---:|
| raw event = edge product times potential ratio | {census['raw_event_potential_factorization_residual']:.3e} |
| Doob cancellation leaves edge product | {census['doob_cancellation_to_edge_product_residual']:.3e} |
| factorized joint rows normalize | {census['factorized_joint_row_sum_residual']:.3e} |
| unmarked geometry marginal equals vanilla TP | {census['unmarked_geometry_marginal_to_vanilla_TP_residual']:.3e} |

The normalized covariant construction therefore exists, but it is exactly the
already-classified inert-decoration control: conservation survives in the
marked state space and does not change unmarked geometry.

Its complete history probability is

```text
p^(number of Hasse links)
(1-p)^(number of incomparable pairs)
product_Hasse_edges kappa(phi_e),
```

which depends only on the final decorated causet and therefore satisfies DGC
analytically.  Summing all edge marks removes the last product and returns
ordinary transitive percolation exactly.

## Why strict row normalization does not rescue backreaction

If the raw edge fugacity `S` is retained and only one outgoing partition is
used per parent, the partition depends on parent geometry.  Already at two
events,

```text
Z(two-antichain) = {witness['two_antichain_outgoing_partition']:.12g}
Z(two-chain)     = {witness['two_chain_outgoing_partition']:.12g}.
```

The two natural birth orders of the same three-event `2-chain + isolated`
causet pass through these different intermediates, producing normalized path
ratio {witness['normalized_path_ratio']:.12g} and absolute log discrepancy
{witness['absolute_log_path_ratio']:.12g}.  Hence ordinary parent-row
normalization fails DGC.  At stage 2 the outgoing partitions span a ratio
{stage_two['maximum_over_minimum']:.12g}; by stage 3 the span is
{strict['partition_ranges_by_parent_stage']['3']['maximum_over_minimum']:.12g}.

## The resulting trilemma

1. **Naively normalized contextual marks:** charge-sensitive, but fail DGC.
2. **Positive Doob normalization after fixing a read boundary:** normalized
   and covariant, but charge-blind after gauge cancellation; the full-archive
   factorized completion has vanilla-TP unmarked geometry.
3. **Contextual covariant backreaction:** still possible only through a
   nonfactorizing geometry-archive evaluation state or a genuinely new joint
   transition law.

This does not say that all contextual backreaction is impossible.  It says
that the existing `cf(child)/cf(parent)` incidence potential cannot supply it:
as a stochastic law it is either curvature-producing or gauge-removable.

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Potential identity and Perron vector derived first. |
| Observable well-defined | CLEAN | Stochasticity, DGC ratio and geometry marginal are explicit. |
| Smuggled assumptions | CLEAN | TP and Doob completion remain controls only. |
| Algorithm artifact | CLEAN | Exhaustive deterministic finite census. |
| Effect size | CLEAN | Exact-zero controls plus finite path-ratio obstruction. |
| Simplest alternative | CLEAN | Pure-potential explanation tested directly. |
| Falsifiability | CLEAN | Nonconstant Doob rows or a geometry shift would overturn it. |
"""
    REPORT_OUTPUT.write_text(report, encoding="utf-8")

    print(json.dumps({
        "events_tested": census["decorated_events_tested"],
        "factorization_residual": census["raw_event_potential_factorization_residual"],
        "doob_context_TV_diameter": perron["doob_context_TV_diameter"],
        "geometry_marginal_residual": census[
            "unmarked_geometry_marginal_to_vanilla_TP_residual"
        ],
        "strict_row_normalized_DGC_pass": witness["DGC_pass"],
        "minimal_path_ratio": witness["normalized_path_ratio"],
        "decision": result["decision"],
    }, indent=2))


if __name__ == "__main__":
    main()
