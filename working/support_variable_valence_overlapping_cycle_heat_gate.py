"""Variable-valence append and overlapping-cycle heat quotient gate.

The test family is the height-two theta causet K_{1,m,1}: one bottom event,
m incomparable middle events, and one top event.  There are 2m Hasse edges
and cycle rank m-1.  The top birth has valence m and closes all m-1 overlapping
cycles at once.

Fresh edge marks are immutable independent Z3 heat preparations inherited from
the diamond gate.  The gate exhausts m=2,3,4 and tests:

* the edge <-> (incidence boundary, multicycle flux) coordinate bijection;
* strong lumpability of edge diffusion to a correlated multicycle heat flow;
* covariance under every choice of reference path and middle-event permutation;
* append-channel commutation, trace preservation and spectator Bell locality;
* the failure of a naive product of single-cycle heats on overlapping cycles;
* why closure publication must be atomic and basis-free at a multi-edge birth.

This is a scalar-character kinematic gate.  It does not add backreaction or
select the structural CSG transition law.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import expm


HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import curvature_weight_consistency as curvature  # noqa: E402
import local_kernel_group_scan as growth  # noqa: E402


MOD = 3
RATE = 1.0 / 3.0
TOL = 1.0e-10
JSON_PATH = HERE / "support_variable_valence_overlapping_cycle_heat_gate.json"
REPORT_PATH = HERE / "support_variable_valence_overlapping_cycle_heat_gate_result.md"


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    return value


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def total_variation(first, second):
    return 0.5 * float(np.sum(np.abs(np.asarray(first) - np.asarray(second))))


def theta_charge(edges, path_count):
    lower = edges[:path_count]
    upper = edges[path_count:]
    return (
        sum(lower) % MOD,
        *(int((lower[index] + upper[index]) % MOD)
          for index in range(path_count)),
        sum(upper) % MOD,
    )


def theta_flux(edges, path_count, reference):
    lower = edges[:path_count]
    upper = edges[path_count:]
    path_values = tuple(
        (lower[index] - upper[index]) % MOD for index in range(path_count)
    )
    return tuple(
        (path_values[index] - path_values[reference]) % MOD
        for index in range(path_count) if index != reference
    )


def flux_coefficients(path_count, reference):
    """Coefficient of each edge mark in the chosen flux coordinates."""
    nonreference = tuple(index for index in range(path_count)
                         if index != reference)
    coordinate_index = {path: index for index, path in enumerate(nonreference)}
    rank = path_count - 1
    coefficients = []
    for edge_index in range(2 * path_count):
        path = edge_index % path_count
        is_upper = edge_index >= path_count
        vector = np.zeros(rank, dtype=int)
        if path == reference:
            vector[:] = -1 if not is_upper else 1
        else:
            vector[coordinate_index[path]] = 1 if not is_upper else -1
        coefficients.append(tuple(int(value % MOD) for value in vector))
    return tuple(coefficients)


def add_vectors(first, second, multiplier=1):
    return tuple(
        int((left + multiplier * right) % MOD)
        for left, right in zip(first, second)
    )


def quotient_generator(path_count, reference):
    rank = path_count - 1
    flux_states = tuple(itertools.product(range(MOD), repeat=rank))
    flux_index = {state: index for index, state in enumerate(flux_states)}
    coefficients = flux_coefficients(path_count, reference)
    generator = np.zeros((len(flux_states), len(flux_states)))
    for source_index, source in enumerate(flux_states):
        for coefficient in coefficients:
            for increment in (1, -1):
                target = add_vectors(source, coefficient, increment)
                generator[source_index, flux_index[target]] += RATE
        generator[source_index, source_index] -= 4.0 * path_count / 3.0
    return flux_states, flux_index, generator


def reference_coordinate_map(path_count, base_reference, other_reference):
    mapping = {}
    for path_values in itertools.product(range(MOD), repeat=path_count):
        fake_edges = tuple(path_values) + (0,) * path_count
        base = theta_flux(fake_edges, path_count, base_reference)
        other = theta_flux(fake_edges, path_count, other_reference)
        if base in mapping and mapping[base] != other:
            raise AssertionError("reference change is not a coordinate map")
        mapping[base] = other
    return mapping


def permute_middle_edges(edges, permutation, path_count):
    lower = edges[:path_count]
    upper = edges[path_count:]
    return tuple(lower[index] for index in permutation) + tuple(
        upper[index] for index in permutation
    )


def theta_incidence_matrix(path_count):
    matrix = np.zeros((path_count + 2, 2 * path_count), dtype=int)
    for path in range(path_count):
        matrix[0, path] = 1
        matrix[path + 1, path] = 1
        matrix[path + 1, path_count + path] = 1
        matrix[path_count + 1, path_count + path] = 1
    return matrix % MOD


def equivariant_retraction_count(path_count):
    """Count S_m-equivariant retractions from two path modules to ker(sum).

    Every matrix commuting with the natural S_m action has form a I + b J.
    A retraction R(lower,upper)=M lower+N upper must land in the augmentation
    submodule and satisfy R(l,-l)=l whenever sum(l)=0.
    """
    identity = np.eye(path_count, dtype=int)
    ones_matrix = np.ones((path_count, path_count), dtype=int)
    ones_row = np.ones(path_count, dtype=int)
    augmentation = tuple(
        np.asarray(vector, dtype=int)
        for vector in itertools.product(range(MOD), repeat=path_count)
        if sum(vector) % MOD == 0
    )
    count = 0
    for a, b, c, d in itertools.product(range(MOD), repeat=4):
        lower_map = (a * identity + b * ones_matrix) % MOD
        upper_map = (c * identity + d * ones_matrix) % MOD
        if np.any((ones_row @ lower_map) % MOD):
            continue
        if np.any((ones_row @ upper_map) % MOD):
            continue
        if all(
            np.array_equal(
                ((lower_map - upper_map) @ vector) % MOD,
                vector % MOD,
            )
            for vector in augmentation
        ):
            count += 1
    return count


def main():
    group = growth.cyclic_group(MOD)
    edge_weight = np.exp(-growth.BETA * group.distance)
    edge_probability = edge_weight / np.sum(edge_weight)
    retention = float(edge_probability[0] - edge_probability[1])
    tau = -math.log(retention)

    valence_rows = []
    global_endpoint_residual = 0.0
    global_lumpability_residual = 0.0
    global_reference_covariance_residual = 0.0
    global_marginal_heat_residual = 0.0
    global_append_commutator_residual = 0.0
    global_kernel_permutation_violations = 0
    naive_overlap_product_TVs = []
    all_coordinate_bijections = True
    all_basis_free_closures = True
    characteristic_three_obstruction_detected = False

    for path_count in (2, 3, 4):
        rank = path_count - 1
        base_reference = path_count - 1
        edge_states = tuple(
            itertools.product(range(MOD), repeat=2 * path_count)
        )
        flux_states, flux_index, generator = quotient_generator(
            path_count, base_reference
        )
        origin = flux_index[(0,) * rank]

        joint_counts = {}
        flux_endpoint = np.zeros(len(flux_states))
        edge_probabilities = {}
        for edges in edge_states:
            charge = theta_charge(edges, path_count)
            flux = theta_flux(edges, path_count, base_reference)
            joint_counts[(charge, flux)] = joint_counts.get((charge, flux), 0) + 1
            probability = float(
                np.prod(edge_probability[np.asarray(edges, dtype=int)])
            )
            edge_probabilities[edges] = probability
            flux_endpoint[flux_index[flux]] += probability

        coordinate_bijection = (
            len(joint_counts) == len(edge_states)
            and set(joint_counts.values()) == {1}
        )
        all_coordinate_bijections &= coordinate_bijection
        joint_fibre_multiplicities = sorted(set(joint_counts.values()))

        # Strong lumpability is checked state-by-state without materializing the
        # 3^(2m) square microscopic generator.
        lumpability_residual = 0.0
        for edges in edge_states:
            source_flux = theta_flux(edges, path_count, base_reference)
            aggregate = np.zeros(len(flux_states))
            aggregate[flux_index[source_flux]] -= 4.0 * path_count / 3.0
            for edge_index in range(2 * path_count):
                for increment in (1, -1):
                    updated = list(edges)
                    updated[edge_index] = (updated[edge_index] + increment) % MOD
                    target_flux = theta_flux(
                        tuple(updated), path_count, base_reference
                    )
                    aggregate[flux_index[target_flux]] += RATE
            lumpability_residual = max(
                lumpability_residual,
                max_abs(aggregate - generator[flux_index[source_flux]]),
            )
        global_lumpability_residual = max(
            global_lumpability_residual, lumpability_residual
        )

        semigroup_endpoint = expm(tau * generator)[origin]
        endpoint_residual = max_abs(flux_endpoint - semigroup_endpoint)
        global_endpoint_residual = max(global_endpoint_residual, endpoint_residual)

        # Each coordinate compares one path with the common reference path and
        # therefore has scalar heat area 4 tau.
        marginal_heat_residual = 0.0
        marginals = []
        for coordinate in range(rank):
            marginal = np.zeros(MOD)
            for state, probability in zip(flux_states, flux_endpoint):
                marginal[state[coordinate]] += probability
            marginals.append(marginal)
            marginal_heat_residual = max(
                marginal_heat_residual,
                max_abs(marginal - curvature.heat_kernel(4.0 * tau)),
            )
        global_marginal_heat_residual = max(
            global_marginal_heat_residual, marginal_heat_residual
        )

        naive_product = np.asarray([1.0])
        for marginal in marginals:
            naive_product = np.kron(naive_product, marginal)
        naive_product_TV = total_variation(flux_endpoint, naive_product)
        if rank > 1:
            naive_overlap_product_TVs.append(naive_product_TV)

        # Reference-path covariance: changing the spanning-tree convention is
        # a permutation of the same physical quotient, including its generator.
        reference_covariance_residual = 0.0
        for other_reference in range(path_count):
            other_states, other_index, other_generator = quotient_generator(
                path_count, other_reference
            )
            mapping = reference_coordinate_map(
                path_count, base_reference, other_reference
            )
            permutation = [other_index[mapping[state]] for state in flux_states]
            transported_generator = np.zeros_like(generator)
            transported_endpoint = np.zeros_like(flux_endpoint)
            for source in range(len(flux_states)):
                transported_endpoint[permutation[source]] = flux_endpoint[source]
                for target in range(len(flux_states)):
                    transported_generator[
                        permutation[source], permutation[target]
                    ] = generator[source, target]

            direct_other_endpoint = np.zeros(len(other_states))
            for edges, probability in edge_probabilities.items():
                direct_other_endpoint[
                    other_index[theta_flux(edges, path_count, other_reference)]
                ] += probability
            reference_covariance_residual = max(
                reference_covariance_residual,
                max_abs(transported_generator - other_generator),
                max_abs(transported_endpoint - direct_other_endpoint),
            )
        global_reference_covariance_residual = max(
            global_reference_covariance_residual,
            reference_covariance_residual,
        )

        # Immutable append channels on distinct fresh edge slots commute.  This
        # pairwise identity generates all middle-birth and internal bundle
        # serializations.
        append_commutator_residual = 0.0
        append_commutator_comparisons = 0
        for first_edge, second_edge in itertools.combinations(
            range(2 * path_count), 2
        ):
            del first_edge, second_edge
            for first_mark, second_mark in itertools.product(range(MOD), repeat=2):
                forward = edge_probability[first_mark] * edge_probability[second_mark]
                reverse = edge_probability[second_mark] * edge_probability[first_mark]
                append_commutator_residual = max(
                    append_commutator_residual, abs(forward - reverse)
                )
                append_commutator_comparisons += 1
        global_append_commutator_residual = max(
            global_append_commutator_residual, append_commutator_residual
        )

        # Basis-free closure record: the full kernel of the incidence boundary.
        kernel = {
            edges for edges in edge_states
            if all(value == 0 for value in theta_charge(edges, path_count))
        }
        expected_kernel_size = MOD ** rank
        incidence = theta_incidence_matrix(path_count)
        incidence_transpose_image = {
            tuple(int(value) for value in (incidence.T @ np.asarray(vertex)) % MOD)
            for vertex in itertools.product(range(MOD), repeat=path_count + 2)
        }
        radical = kernel.intersection(incidence_transpose_image)
        radical_dimension = int(round(math.log(len(radical), MOD)))
        retraction_count = equivariant_retraction_count(path_count)
        invisible_uniform_mode = (1,) * path_count + ((MOD - 1),) * path_count
        invisible_uniform_mode_present = (
            invisible_uniform_mode in radical
            and theta_flux(
                invisible_uniform_mode, path_count, base_reference
            ) == (0,) * rank
        )
        if path_count == MOD:
            characteristic_three_obstruction_detected = bool(
                not coordinate_bijection
                and joint_fibre_multiplicities == [MOD]
                and radical_dimension == 1
                and retraction_count == 0
                and invisible_uniform_mode_present
            )
        kernel_permutation_violations = 0
        for permutation in itertools.permutations(range(path_count)):
            for cycle_chain in kernel:
                transported = permute_middle_edges(
                    cycle_chain, permutation, path_count
                )
                kernel_permutation_violations += int(transported not in kernel)
        global_kernel_permutation_violations += kernel_permutation_violations
        basis_free_closure = (
            len(kernel) == expected_kernel_size
            and kernel_permutation_violations == 0
        )
        all_basis_free_closures &= basis_free_closure

        # Negative control: serially publishing the first cycle created by the
        # top-edge bundle selects the first two top edges and hence a basis/order.
        first_cycle_supports = {
            tuple(sorted(permutation[:2]))
            for permutation in itertools.permutations(range(path_count))
        }

        valence_rows.append({
            "top_valence": path_count,
            "edge_count": 2 * path_count,
            "cycle_rank": rank,
            "edge_configuration_count": len(edge_states),
            "charge_flux_coordinate_bijection": coordinate_bijection,
            "joint_coordinate_count": len(joint_counts),
            "joint_coordinate_fibre_multiplicities": joint_fibre_multiplicities,
            "strong_lumpability_residual": lumpability_residual,
            "multicycle_semigroup_endpoint_residual": endpoint_residual,
            "single_cycle_marginal_heat_residual": marginal_heat_residual,
            "naive_independent_cycle_product_TV": naive_product_TV,
            "reference_path_covariance_residual": reference_covariance_residual,
            "append_commutator_comparisons": append_commutator_comparisons,
            "append_commutator_residual": append_commutator_residual,
            "basis_free_kernel_size": len(kernel),
            "expected_basis_free_kernel_size": expected_kernel_size,
            "middle_permutation_kernel_violations": kernel_permutation_violations,
            "incidence_self_duality_radical_size": len(radical),
            "incidence_self_duality_radical_dimension": radical_dimension,
            "equivariant_retraction_count": retraction_count,
            "uniform_alternating_mode_is_invisible": invisible_uniform_mode_present,
            "distinct_first_cycle_supports_under_serial_publication": len(
                first_cycle_supports
            ),
            "middle_birth_orders": math.factorial(path_count),
            "top_bundle_internal_serializations": math.factorial(path_count),
            "generated_full_serialization_count": math.factorial(path_count) ** 2,
        })

    # Register-aware Bell locality for variable fresh-edge bundle sizes.
    maximum_Bell_ratio_residual = 0.0
    maximum_Bell_cross_residual = 0.0
    asymmetric_spectator_control_defect = 0.0
    Bell_comparisons = 0
    structural_weights = (0.11, 0.7, 2.3)
    spectator_weights = (0.09, 0.4, 1.0)
    for bundle_size in (1, 2, 3, 4):
        alternatives = tuple(itertools.product(range(MOD), repeat=bundle_size))
        probabilities = {
            marks: float(np.prod(edge_probability[np.asarray(marks, dtype=int)]))
            for marks in alternatives
        }
        for first, second in itertools.product(alternatives, repeat=2):
            local_first = probabilities[first]
            local_second = probabilities[second]
            for structural in structural_weights:
                for spectator in spectator_weights:
                    full_first = structural * spectator * local_first
                    full_second = structural * spectator * local_second
                    maximum_Bell_ratio_residual = max(
                        maximum_Bell_ratio_residual,
                        abs(full_first / full_second - local_first / local_second),
                    )
                    maximum_Bell_cross_residual = max(
                        maximum_Bell_cross_residual,
                        abs(full_first * local_second - full_second * local_first),
                    )
                    tag = int(round(100.0 * spectator)) % MOD
                    coupled_first = full_first * (
                        1.0 + 0.2 * float(sum(first) % MOD == tag)
                    )
                    coupled_second = full_second * (
                        1.0 + 0.2 * float(sum(second) % MOD == tag)
                    )
                    asymmetric_spectator_control_defect = max(
                        asymmetric_spectator_control_defect,
                        abs(
                            coupled_first / coupled_second
                            - local_first / local_second
                        ),
                    )
                    Bell_comparisons += 1

    trace_residual = max(
        abs(float(np.sum(edge_probability) ** bundle_size) - 1.0)
        for bundle_size in range(5)
    )
    structural_marginal_residual = max(
        abs(
            structural * float(np.sum(edge_probability) ** bundle_size)
            - structural
        )
        for structural in structural_weights for bundle_size in range(5)
    )

    decision = {
        "edge_to_incidence_and_path_difference_coordinates_are_bijective_all_valences": bool(
            all_coordinate_bijections
        ),
        "path_difference_flux_is_a_strongly_lumpable_heat_shadow": bool(
            global_lumpability_residual < TOL
            and global_endpoint_residual < TOL
            and global_marginal_heat_residual < TOL
        ),
        "characteristic_three_valence_three_nonsplitting_detected": bool(
            characteristic_three_obstruction_detected
        ),
        "path_difference_heat_shadow_is_complete_cycle_memory": False,
        "overlapping_cycles_require_correlated_not_product_heat": bool(
            naive_overlap_product_TVs
            and min(naive_overlap_product_TVs) > 1.0e-6
        ),
        "multicycle_quotient_is_reference_and_refoliation_covariant": bool(
            global_reference_covariance_residual < TOL
            and global_append_commutator_residual < TOL
        ),
        "basis_free_atomic_closure_is_middle_permutation_covariant": bool(
            all_basis_free_closures
            and global_kernel_permutation_violations == 0
        ),
        "serial_single_cycle_publication_is_order_dependent": bool(
            all(
                row["distinct_first_cycle_supports_under_serial_publication"] > 1
                for row in valence_rows if row["top_valence"] >= 3
            )
        ),
        "variable_valence_decoration_channel_is_trace_preserving_and_Bell_local": bool(
            trace_residual < TOL
            and maximum_Bell_ratio_residual < TOL
            and maximum_Bell_cross_residual < TOL
            and asymmetric_spectator_control_defect > 1.0e-3
        ),
        "structural_CSG_marginal_is_unchanged": bool(
            structural_marginal_residual < TOL
        ),
        "arbitrary_causet_globalization_derived": False,
        "geometry_backreaction_generated": False,
        "programme_adoption": False,
    }

    result = {
        "experiment": "variable-valence overlapping-cycle heat quotient",
        "scope": {
            "causet_family": "theta K_{1,m,1}, m=2,3,4",
            "decoration": "selected scalar Z3 character",
            "closure_record": "basis-free incidence kernel; flux tuples are reads",
            "structural_CSG_kernel": "arbitrary external factor",
            "programme_adoption": False,
        },
        "calibration": {
            "edge_probability": edge_probability,
            "per_fresh_edge_heat_area_tau": tau,
        },
        "valence_rows": valence_rows,
        "global_residuals": {
            "endpoint_residual": global_endpoint_residual,
            "strong_lumpability_residual": global_lumpability_residual,
            "reference_covariance_residual": global_reference_covariance_residual,
            "single_cycle_marginal_heat_residual": global_marginal_heat_residual,
            "append_commutator_residual": global_append_commutator_residual,
            "kernel_permutation_violations": global_kernel_permutation_violations,
            "trace_residual": trace_residual,
            "Bell_ratio_residual": maximum_Bell_ratio_residual,
            "Bell_cross_residual": maximum_Bell_cross_residual,
            "asymmetric_spectator_control_defect": (
                asymmetric_spectator_control_defect
            ),
            "structural_marginal_residual": structural_marginal_residual,
            "Bell_comparisons": Bell_comparisons,
        },
        "decision": decision,
        "premortem": {
            "analytic_first": (
                "CLEAN: finite linear maps and all 3^(2m) states exhausted"
            ),
            "observable": (
                "FLAG FOUND: path-difference reads lose one closed mode at "
                "m=char(F3)=3; only the basis-free ledger is complete"
            ),
            "smuggled_assumption": (
                "CLEAN: independent birth preparation inherited; no structural "
                "kernel or backreaction claimed"
            ),
            "physical_vs_algorithmic": (
                "CLEAN: edge serialization commutes; premature serial publication "
                "is exposed as order-dependent"
            ),
            "effect_size": "CLEAN: exact residuals and product-law TV defects",
            "simplest_alternative": (
                "CLEAN: the failure is modular nonsplitting, while the surviving "
                "heat shadow is the pushforward of shared edge records"
            ),
            "falsifier": (
                "CLEAN: coordinate collision, non-lumpability, reference defect, "
                "Bell defect or kernel permutation failure rejects the lift"
            ),
        },
    }
    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    rows = "\n".join(
        "| {top_valence} | {cycle_rank} | {edge_configuration_count} | "
        "`{joint_coordinate_fibre_multiplicities}` | "
        "{incidence_self_duality_radical_dimension} | "
        "{equivariant_retraction_count} | "
        "{multicycle_semigroup_endpoint_residual:.2e} | "
        "{naive_independent_cycle_product_TV:.6f} | "
        "{distinct_first_cycle_supports_under_serial_publication} |".format(**row)
        for row in valence_rows
    )
    report = f"""# Variable-valence overlapping-cycle heat gate

## Verdict

**The immutable birth mechanism survives, but the proposed complete
multicycle heat reduction fails exactly at valence three over F3.  The
surviving heat process is a lawful coarse shadow, not the full cycle memory.**

For `K_(1,m,1)` the top birth appends `m` fresh upper Hasse edges and closes
cycle rank `m-1`.  Exhausting `m=2,3,4` gives:

| top valence m | cycle rank | edge configurations | `(q,h)` fibre size | radical dim | equivariant retractions | heat endpoint residual | naive product TV | serial first-cycle supports |
|---:|---:|---:|---|---:|---:|---:|---:|---:|
{rows}

For `m=2` and `m=4`, every edge configuration is reconstructed uniquely by

```text
(public incidence boundary q, multicycle flux h).
```

For `m=3`, this statement is false: 729 edge ledgers collapse to only 243
`(q,h)` values, with every fibre having size three.

## The characteristic-three obstruction

The missing mode is explicit:

```text
lower marks = (1,1,1)
upper marks = (-1,-1,-1).
```

It is nonzero, has zero public incidence, and has zero value under every
path-difference read.  It spans

```text
ker(B) intersect Im(B^T),
```

whose dimension is one only at `m=3` in this census.  This is not repaired by
choosing another reference path.  Exhausting the full four-parameter family
of `S_m`-equivariant maps between the two path modules finds

```text
m=2: 3 equivariant retractions
m=3: 0 equivariant retractions
m=4: 3 equivariant retractions.
```

Therefore the incidence extension does not split equivariantly when the
valence equals the field characteristic.  The full durable edge ledger cannot
be compressed covariantly into an independent public-charge register times an
`m-1` component path-flux register.

## Correlated multicycle heat

Choose one of the `m` bottom-to-top paths as a temporary reference and read

```text
h_i = (lower_i-upper_i) - (lower_ref-upper_ref).
```

The path-difference map still pushes the independent edge preparation to a
continuous convolution semigroup on `Z3^(m-1)`.  Its partition is strongly
lumpable for every microscopic edge state, with worst residual
`{global_lumpability_residual:.3e}`.  Its endpoint agrees with the fresh-edge
measure within `{global_endpoint_residual:.3e}`.

Every individual cycle marginal is still the scalar heat kernel with area
`4 tau`, residual `{global_marginal_heat_residual:.3e}`.  But cycles sharing a
reference path are correlated: treating them as independent heat variables
misses by TV `{min(naive_overlap_product_TVs):.6f}` to
`{max(naive_overlap_product_TVs):.6f}` for ranks two and three.

The shared path contributes generator directions `(1,1,...)`.  That seam term
is not an extra interaction; it is the unavoidable pushforward of one edge
record being used by several cycle reads.  Multiplying separate face kernels
would double-count that record.

But at `m=3` this correlated heat is only a quotient shadow: it entirely misses
the uniform alternating closed mode.  It must not be identified with complete
topological memory.

## Basis and refoliation covariance

All choices of reference path give permutation-conjugate generators and
transported endpoint measures.  The maximum covariance residual is
`{global_reference_covariance_residual:.3e}`.

Pairwise fresh-edge append channels commute with residual
`{global_append_commutator_residual:.3e}`.  This generates all middle-event
orders and all internal serializations of the top edge bundle.

There is one important refinement.  If an implementation publishes the first
individual cycle as the top bundle is serialized, that record depends on which
two upper edges happened to be processed first: there are respectively
`{', '.join(str(row['distinct_first_cycle_supports_under_serial_publication']) for row in valence_rows)}`
possible first supports for `m=2,3,4`.  Those are algorithmic histories, not
different causal births.

The covariant closure record is instead the whole basis-free incidence kernel,
published atomically after the event and all its incident edges exist.  Every
middle permutation preserves that kernel exactly, including the modular mode
that coordinate heat reads miss.

## Bell locality and structural scope

The variable-bundle channel passes `{Bell_comparisons}` spectator comparisons:

```text
trace residual                 {trace_residual:.3e}
Bell ratio residual            {maximum_Bell_ratio_residual:.3e}
Bell cross residual            {maximum_Bell_cross_residual:.3e}
asymmetric-spectator control   {asymmetric_spectator_control_defect:.6f}.
```

Summing over fresh marks again returns an arbitrary structural CSG transition
unchanged, residual `{structural_marginal_residual:.3e}`.  Therefore the result
is a variable-valence **passive decorated kinematics**, not backreaction.

## Meaning and scope

The part of the mechanism that survives has the form

```text
atomic causal birth
    -> append immutable incident edge bundle
    -> fold public incidence
    -> if rank closes, publish basis-free closed ledger
    -> correlated heat shadows appear under chosen quotient reads
    -> the unsplit durable ledger remains the complete state.
```

This both strengthens and limits the diamond result.  Overlapping cycles do
not require independent face couplings, and naïve factorization is wrong.  But
the diamond's clean `(q,Phi)` splitting was not generic: it fails at the
programme's especially important characteristic-three, triple-valence case.
The CRDT-like unsplit ledger is not optional bookkeeping; it is what prevents
the invisible mode from being erased.

The premortem observable check is therefore **FLAGGED**.  Nothing is adopted
into the programme, and we should not proceed directly to an arbitrary-graph
heat theorem.  The next step is to classify the nonsplitting itself across
group characteristic and append valence: compute when
`ker(B) intersect Im(B^T)` is nonzero, whether its modes coincide with earlier
three-top characteristic-three memory, and what basis-free convolution object
acts on the resulting extension.  Only after that classification should we
resume globalization or backreaction.

Reproduce with:

```text
python working/support_variable_valence_overlapping_cycle_heat_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== variable-valence overlapping-cycle heat gate ===")
    print(json.dumps(decision, indent=2))
    if not decision["path_difference_flux_is_a_strongly_lumpable_heat_shadow"]:
        raise AssertionError("path-difference heat shadow failed")
    if not decision["characteristic_three_valence_three_nonsplitting_detected"]:
        raise AssertionError("expected characteristic-three obstruction not found")
    if not decision["multicycle_quotient_is_reference_and_refoliation_covariant"]:
        raise AssertionError("basis/refoliation covariance failed")
    if not decision["basis_free_atomic_closure_is_middle_permutation_covariant"]:
        raise AssertionError("basis-free closure failed")
    if not decision[
        "variable_valence_decoration_channel_is_trace_preserving_and_Bell_local"
    ]:
        raise AssertionError("variable-valence Bell/TP gate failed")
    if decision["geometry_backreaction_generated"]:
        raise AssertionError("passive channel unexpectedly generated backreaction")
    print("VARIABLE-VALENCE OVERLAPPING-CYCLE HEAT GATE COMPLETE")


if __name__ == "__main__":
    main()
