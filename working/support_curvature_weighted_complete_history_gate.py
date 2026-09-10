"""Complete-history compatibility of the diamond face action and quantum kernel.

This gate deliberately keeps apart the two ledgers that the public/Wilson
intertwiner census proved independent:

    g = sum of four Z3^2 edge marks       (public incidence interface),
    h = e01-e02-e13+e23                  (cycle holonomy).

The previously classified decorated-diamond decoherence kernel depends on g,
whereas the restored heat-kernel face action depends on one selected character
of h.  We realize both on all 9^4 edge assignments and ask two questions.

1. Does the canonical independent lift give a normalized, strongly positive,
   subdivision-covariant complete-history decoherence functional without any
   eventwise normalization?
2. If the independent lift is replaced by the recent factorized local-history
   weights (product-extended to Z3^2), does the old parameter-free O6 overlap
   remain normalized, or is a new joint law required?

The second construction is a diagnostic control, not a promoted Z3^2 growth
law: product extension of the scalar local kernel is an explicit assumption.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import curvature_weight_consistency as curvature  # noqa: E402
import decorated_diamond_decoherence_kernel as diamond  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402
import support_missing_bulk_diamond_action_reconciliation_gate as action  # noqa: E402


TOL = 1.0e-10
AREAS = (0.1, 0.5, 1.0, 2.0)
JSON_PATH = HERE / "support_curvature_weighted_complete_history_gate.json"
REPORT_PATH = HERE / "support_curvature_weighted_complete_history_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def vector_add(values):
    return tuple(sum(value[axis] for value in values) % 3 for axis in range(2))


def vector_holonomy(values):
    signs = (1, -1, -1, 1)
    return tuple(
        sum(sign * value[axis] for sign, value in zip(signs, values)) % 3
        for axis in range(2)
    )


def mutual_information(joint):
    joint = np.asarray(joint, dtype=float)
    left = np.sum(joint, axis=1)
    right = np.sum(joint, axis=0)
    answer = 0.0
    for row in range(joint.shape[0]):
        for column in range(joint.shape[1]):
            probability = joint[row, column]
            if probability > 0:
                answer += probability * np.log(
                    probability / (left[row] * right[column])
                )
    return float(answer)


def feasible_orbit_vertices(expectations):
    """Vertices of {w>=0: sum w=1, dot(w,expectations)=0}."""
    expectations = np.asarray(expectations, dtype=float)
    vertices = []
    for index, value in enumerate(expectations):
        if abs(value) <= TOL:
            vertex = np.zeros(len(expectations))
            vertex[index] = 1.0
            vertices.append(vertex)
    for first in range(len(expectations)):
        for second in range(first + 1, len(expectations)):
            a = expectations[first]
            b = expectations[second]
            if a * b >= -TOL or abs(a - b) <= TOL:
                continue
            weight_first = -b / (a - b)
            weight_second = a / (a - b)
            if weight_first >= -TOL and weight_second >= -TOL:
                vertex = np.zeros(len(expectations))
                vertex[first] = weight_first
                vertex[second] = weight_second
                vertices.append(vertex)
    unique = []
    for candidate in vertices:
        if not any(np.max(np.abs(candidate - prior)) <= TOL for prior in unique):
            unique.append(candidate)
    return unique


def main():
    retained = diamond.load("curved_history_retained", "retained_information_rg.py")
    labels = tuple(retained.closure.LABELS)
    label_index = {label: index for index, label in enumerate(labels)}
    orbits, _actions = diamond.dual_character_orbits(retained, labels)
    orbit_functions = [diamond.orbit_function(orbit, labels) for orbit in orbits]
    six_orbit_index = [len(orbit) for orbit in orbits].index(6)
    overlap = np.real_if_close(orbit_functions[six_orbit_index]).astype(float)

    scalar_group = growth.cyclic_group(3)
    scalar_edges = tuple(itertools.product(range(3), repeat=4))
    scalar_weights = np.asarray([
        abs(action.history_amplitudes(scalar_group, edges)[0]) ** 2
        for edges in scalar_edges
    ])

    # All 9^4 vector-valued edge assignments, represented as independent x/y
    # scalar configurations.  The public and cycle ledgers form a surjective
    # linear map with constant fibres.
    public_indices = []
    holonomy_indices = []
    selected_fluxes = []
    raw_product_weights = []
    reflected_indices = []
    edge_rows = []
    for x_index, x_edges in enumerate(scalar_edges):
        for y_index, y_edges in enumerate(scalar_edges):
            edges = tuple(zip(x_edges, y_edges))
            public = vector_add(edges)
            holonomy = vector_holonomy(edges)
            public_indices.append(label_index[public])
            holonomy_indices.append(label_index[holonomy])
            selected_fluxes.append(holonomy[1])
            raw_product_weights.append(
                scalar_weights[x_index] * scalar_weights[y_index]
            )
            reflected = (edges[1], edges[0], edges[3], edges[2])
            edge_rows.append(edges)
            reflected_indices.append(reflected)

    public_indices = np.asarray(public_indices, dtype=int)
    holonomy_indices = np.asarray(holonomy_indices, dtype=int)
    selected_fluxes = np.asarray(selected_fluxes, dtype=int)
    raw_product_weights = np.asarray(raw_product_weights, dtype=float)
    edge_index = {edges: index for index, edges in enumerate(edge_rows)}
    reflected_indices = np.asarray(
        [edge_index[edges] for edges in reflected_indices], dtype=int
    )

    pair_counts = np.zeros((len(labels), len(labels)), dtype=int)
    for public, holonomy in zip(public_indices, holonomy_indices):
        pair_counts[public, holonomy] += 1

    # The canonical lift is uniform inside every (g,h) fibre.  It is not a new
    # selection theorem; it is the least-structured existence construction.
    compatible_rows = []
    for scale in diamond.SCALES:
        for lam in diamond.LAMBDAS:
            public_probability = diamond.probabilities(retained, scale, lam)
            old_expectation = float(np.dot(public_probability, overlap))
            for area in AREAS:
                heat = curvature.heat_kernel(area)
                holonomy_probability = np.asarray([
                    heat[label[1]] / 3.0 for label in labels
                ])
                probability = np.asarray([
                    public_probability[public] * holonomy_probability[holonomy]
                    / pair_counts[public, holonomy]
                    for public, holonomy in zip(public_indices, holonomy_indices)
                ])

                joint = np.zeros((len(labels), len(labels)))
                for index, value in enumerate(probability):
                    joint[public_indices[index], holonomy_indices[index]] += value
                public_marginal = np.sum(joint, axis=1)
                holonomy_marginal = np.sum(joint, axis=0)

                total_measure = float(np.sum(
                    probability * (1.0 + overlap[public_indices])
                ))
                smallest_block_eigenvalue = float(np.min(
                    probability * (1.0 - np.abs(overlap[public_indices])) / 2.0
                ))
                reflected_probability_residual = float(np.max(np.abs(
                    probability - probability[reflected_indices]
                )))
                compatible_rows.append({
                    "scale": scale,
                    "lambda": lam,
                    "area": area,
                    "diagonal_probability_sum": float(np.sum(probability)),
                    "quantum_total_measure": total_measure,
                    "normalization_residual": abs(total_measure - 1.0),
                    "old_overlap_expectation": old_expectation,
                    "minimum_history_block_eigenvalue": smallest_block_eigenvalue,
                    "public_marginal_residual": float(np.max(np.abs(
                        public_marginal - public_probability
                    ))),
                    "holonomy_marginal_residual": float(np.max(np.abs(
                        holonomy_marginal - holonomy_probability
                    ))),
                    "joint_factorization_residual": float(np.max(np.abs(
                        joint - np.outer(public_probability, holonomy_probability)
                    ))),
                    "public_holonomy_mutual_information_nats": mutual_information(joint),
                    "reflection_residual": reflected_probability_residual,
                    "curved_cycle_quantum_measure": float(np.sum(
                        probability[selected_fluxes != 0]
                        * (1.0 + overlap[public_indices[selected_fluxes != 0]])
                    )),
                    "curved_cycle_heat_probability": float(heat[1] + heat[2]),
                })

    # Functional subdivision is checked on the compressed (g,h) blocks.  The
    # public kernel is a spectator to convolution of the holonomy heat kernel.
    subdivision_residual = 0.0
    for first_area in AREAS:
        for second_area in AREAS:
            first = np.asarray([
                curvature.heat_kernel(first_area)[label[1]] / 3.0
                for label in labels
            ])
            second = np.asarray([
                curvature.heat_kernel(second_area)[label[1]] / 3.0
                for label in labels
            ])
            composed = np.zeros(len(labels))
            for h1_index, h1 in enumerate(labels):
                for h2_index, h2 in enumerate(labels):
                    total = ((h1[0] + h2[0]) % 3, (h1[1] + h2[1]) % 3)
                    composed[label_index[total]] += first[h1_index] * second[h2_index]
            target_heat = curvature.heat_kernel(first_area + second_area)
            target = np.asarray([target_heat[label[1]] / 3.0 for label in labels])
            subdivision_residual = max(
                subdivision_residual, float(np.max(np.abs(composed - target)))
            )

    # Hard control: replace the uniform lift by the direct-product extension of
    # the actual scalar local-history weights.  This tests compatibility; it is
    # not claimed as a derived Z3^2 kernel.
    dynamical_rows = []
    for area in AREAS:
        heat = curvature.heat_kernel(area)
        probability = raw_product_weights * heat[selected_fluxes]
        probability = probability / np.sum(probability)
        joint = np.zeros((len(labels), len(labels)))
        for index, value in enumerate(probability):
            joint[public_indices[index], holonomy_indices[index]] += value
        public_marginal = np.sum(joint, axis=1)
        holonomy_marginal = np.sum(joint, axis=0)
        expectations = np.asarray([
            float(np.dot(public_marginal, np.real_if_close(function).real))
            for function in orbit_functions
        ])
        vertices = feasible_orbit_vertices(expectations)
        character_expectations = np.asarray([
            sum(
                public_marginal[g_index] * diamond.character(ell, g)
                for g_index, g in enumerate(labels)
            )
            for ell in labels
        ])
        full_pd_vertices = feasible_orbit_vertices(character_expectations.real)
        old_defect = float(np.dot(public_marginal, overlap))
        dynamical_rows.append({
            "area": area,
            "old_O6_overlap_expectation": old_defect,
            "old_O6_quantum_total_measure": 1.0 + old_defect,
            "old_O6_normalization_residual": abs(old_defect),
            "minimum_old_O6_block_eigenvalue": float(np.min(
                probability * (1.0 - np.abs(overlap[public_indices])) / 2.0
            )),
            "public_marginal": public_marginal,
            "selected_holonomy_marginal": np.asarray([
                np.sum(probability[selected_fluxes == flux]) for flux in range(3)
            ]),
            "joint_factorization_residual": float(np.max(np.abs(
                joint - np.outer(public_marginal, holonomy_marginal)
            ))),
            "public_holonomy_mutual_information_nats": mutual_information(joint),
            "orbit_expectations": expectations,
            "normalized_positive_definite_orbit_mixture_vertices": vertices,
            "orbit_mixture_vertex_count": len(vertices),
            "all_character_expectations": character_expectations,
            "maximum_character_expectation_imaginary_part": float(
                np.max(np.abs(character_expectations.imag))
            ),
            "minimum_character_expectation_real_part": float(
                np.min(character_expectations.real)
            ),
            "normalized_positive_definite_full_mixture_vertices": full_pd_vertices,
            "full_PD_mixture_vertex_count": len(full_pd_vertices),
        })

    maximum_compatible_residual = max(
        max(
            row["normalization_residual"],
            row["public_marginal_residual"],
            row["holonomy_marginal_residual"],
            row["joint_factorization_residual"],
            row["reflection_residual"],
            abs(row["curved_cycle_quantum_measure"]
                - row["curved_cycle_heat_probability"]),
            max(0.0, -row["minimum_history_block_eigenvalue"]),
        )
        for row in compatible_rows
    )
    minimum_control_defect = min(
        row["old_O6_normalization_residual"] for row in dynamical_rows
    )

    decision = {
        "canonical_complete_history_functional_exists": (
            maximum_compatible_residual < TOL
            and subdivision_residual < TOL
        ),
        "canonical_functional_is_nonfactorizing": any(
            row["joint_factorization_residual"] > TOL
            for row in compatible_rows
        ),
        "restored_face_action_changes_cycle_statistics": any(
            abs(row["curved_cycle_heat_probability"] - 2.0 / 3.0) > 1.0e-3
            for row in compatible_rows
        ),
        "restored_face_action_changes_old_public_quantum_sector": False,
        "old_O6_kernel_survives_factorized_weight_control": (
            minimum_control_defect < TOL
        ),
        "factorized_weight_control_has_normalized_PD_repair": all(
            row["full_PD_mixture_vertex_count"] > 0 for row in dynamical_rows
        ),
        "programme_adoption": False,
        "maximum_compatible_gate_residual": maximum_compatible_residual,
        "subdivision_residual": subdivision_residual,
        "minimum_factorized_control_normalization_defect": minimum_control_defect,
    }

    result = {
        "experiment": "curvature-weighted complete-history decoherence gate",
        "history_space": (
            "two natural orders x all 9^4 Z3^2 edge assignments; public "
            "incidence g and independent cycle holonomy h retained"
        ),
        "kernel": (
            "D_e[o,o']=P(e)/2 [[1,z_O6(g(e))],[z_O6(g(e))*,1]]; "
            "P(e)=p(g) q_t(h)/|fibre(g,h)| in the canonical lift"
        ),
        "normalization_level": (
            "one complete-history distribution; no per-event or per-interface "
            "renormalization"
        ),
        "edge_assignment_count": len(edge_rows),
        "public_holonomy_pair_counts": pair_counts,
        "selected_overlap_orbit_index": six_orbit_index,
        "selected_overlap": overlap,
        "compatible_rows": compatible_rows,
        "subdivision_residual": subdivision_residual,
        "factorized_history_weight_control": {
            "status": (
                "diagnostic only: direct-product extension of the scalar "
                "local history weight is not a derived programme law"
            ),
            "rows": dynamical_rows,
        },
        "decision": decision,
        "premortem": {
            "analytic_first": (
                "strong positivity is blockwise and subdivision is finite-group "
                "convolution; enumeration audits the ledger map and marginals"
            ),
            "observable": "public interface g and supported cycle holonomy h",
            "new_assumptions": (
                "canonical uniform fibres prove existence only; the factorized "
                "Z3^2 control is explicitly not adopted"
            ),
            "simplest_alternative": (
                "a tensor product of passive quantum interface physics and a "
                "classical curvature action"
            ),
            "falsifier": (
                "loss of positivity, total normalization, reflection, public "
                "marginal, or heat-kernel subdivision covariance"
            ),
        },
    }

    JSON_PATH.write_text(
        json.dumps(serializable(result), indent=2), encoding="utf-8"
    )

    control_lines = "\n".join(
        "| {area:.1f} | {defect:.6g} | {mi:.6g} | {minimum:.6g} | {vertices} |".format(
            area=row["area"],
            defect=row["old_O6_normalization_residual"],
            mi=row["public_holonomy_mutual_information_nats"],
            minimum=row["minimum_character_expectation_real_part"],
            vertices=row["full_PD_mixture_vertex_count"],
        )
        for row in dynamical_rows
    )
    sample = compatible_rows[2]
    report = f"""# Curvature-weighted complete-history decoherence gate

## Verdict

**Compatibility passes, coupling does not appear.**  The restored diamond face
action and the parameter-free decorated-diamond quantum kernel coexist in one
normalized, strongly positive complete-history functional on all
`{len(edge_rows)}` vector-decorated diamonds.  No eventwise normalization is
used, and heat-kernel subdivision commutes with the functional to residual
`{subdivision_residual:.3e}`.

The pass is deliberately narrower than quantum gravity.  In the canonical
construction the public incidence ledger `g` and the cycle ledger `h` factor
exactly.  The face action changes the cycle-flux distribution but leaves the
old public-interface interference sector unchanged.  This is a consistent
product of a curvature law and a passive quantum sector, not backreaction.

## Construction

For every assignment of four `Z3 x Z3` Hasse-edge marks, retain

```text
g = e01+e02+e13+e23,
h = e01-e02-e13+e23.
```

Every `(g,h)` pair has exactly `{int(pair_counts.min())}` edge lifts.  With the
old interface probability `p(g)`, the `O6` overlap `z(g)`, and the restored
heat law `q_t(h)`, the two-order history block is

```text
D_e = P(e)/2 [[1,z(g)],[z(g)*,1]],
P(e) = p(g) q_t(h) / {int(pair_counts.min())}.
```

The heat law is uniform in the unused holonomy coordinate and acts on the
previously selected cycle character.  This is one normalization at the
complete-history level.  It is not a row-normalized birth rule.

Across all six old finite-scale kernels and four face areas:

| Audit | Worst value |
|---|---:|
| normalization / marginal / reflection / positivity residual | `{maximum_compatible_residual:.3e}` |
| subdivision residual | `{subdivision_residual:.3e}` |
| public-cycle mutual information | `{max(row['public_holonomy_mutual_information_nats'] for row in compatible_rows):.3e}` nats |
| sample curved probability at `t={sample['area']}` | `{sample['curved_cycle_heat_probability']:.6f}` |

Thus the action is present and nontrivial, but it commutes with the old
quantum sector.

## Hard control: use the recent factorized history weights

The easy pass might have been an artifact of choosing independent fibres.  As
a stress test, the scalar complete-history weights were therefore extended as
a direct product to `Z3 x Z3`, multiplied by the same face factor, and globally
normalized.  This extension is a diagnostic assumption, not a new programme
law.

| area | old `O6` normalization defect | `I(g:h)` nats | smallest Fourier expectation | full-PD repair vertices |
|---:|---:|---:|---:|---:|
{control_lines}

The old `O6` kernel therefore {'survives' if decision['old_O6_kernel_survives_factorized_weight_control'] else 'does not survive'} this harder diagonal unchanged.  Positivity itself is not the issue: every
two-by-two block remains positive.  The obstruction is total quantum-measure
normalization, because the new public marginal need not have zero expectation
of `z_O6`.  In fact all nine character expectations are real and strictly
positive in this control, so **no normalized positive-definite overlap on the
public group exists with that diagonal**, even before imposing the orbit
symmetry.

## What this adds to the programme

The missing face action can be restored consistently at complete-history
level.  But merely placing the two certified ingredients side by side yields

```text
cycle heat action  tensor  passive public-interface quantum kernel.
```

That is useful closure, not the sought quantum-gravity mechanism.  A genuine
next gate must classify **joint** positive overlaps or instruments depending on
`(g,h)` and require normalization for the whole heat semigroup, reflection,
subdivision, and spectator covariance.  It must first ask whether those
constraints force any nonfactorizing solution; fitting a coupling before that
classification would simply replace the missing dynamics by a choice.

## Assumption audit

- The heat-kernel form and `O6` overlap are inherited; neither coupling scale
  nor face area is selected here.
- Uniform `(g,h)` fibres establish existence, not uniqueness or dynamics.
- The direct-product local-weight control is not accepted into the programme.
- No continuum, metric, Einstein dynamics, or quantum backreaction is claimed.

Reproduce with:

```text
python working/support_curvature_weighted_complete_history_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== curvature-weighted complete-history gate ===")
    print(json.dumps(decision, indent=2))
    if not decision["canonical_complete_history_functional_exists"]:
        raise AssertionError("canonical complete-history construction failed")
    if decision["canonical_functional_is_nonfactorizing"]:
        raise AssertionError("canonical construction unexpectedly coupled ledgers")
    print("CURVATURE-WEIGHTED COMPLETE-HISTORY GATE COMPLETE")


if __name__ == "__main__":
    main()
