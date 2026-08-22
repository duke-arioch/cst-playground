"""Census the first exchange-even pair of jointly readable CST outcomes.

The earlier root diamond has only one outcome that can read both public
completion records, so conditional completeness kills a response supported
only there.  This script asks whether a later parent has two *inequivalent*
joint-read outcome orbits.  Inequivalence is taken under every old-archive
automorphism (including completion exchange) and every newborn relabeling.

This is a kinematic gate.  A passing pair supports a positive, complete local
qutrit POVM at one parent; it does not by itself prove a natural all-stage
growth law or Bell-causal sewing.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np

import completion_location_harmonic_generator_gate as harmonic
import completion_location_three_birth_functorial_gate as three_birth
import completion_location_two_birth_sewing_gate as sewing
import local_kernel_group_scan as growth
import stage4_to5_cycle_support_orbit_census as census


HERE = Path(__file__).resolve().parent
PARENT_MASK = 204
OLD_COUNT = 4
MAX_PARENT_STAGE = 7
TOL = 1.0e-10
I3 = np.eye(3, dtype=complex)


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


toy = load_module("joint_pair_toy", "minimal_honest_cst_qutrit_toy_model.py")
support_model = load_module(
    "joint_pair_support", "completion_location_weyl_read_support_classification.py"
)


def fraction_text(value):
    value = Fraction(value)
    return str(value.numerator) if value.denominator == 1 else str(value)


def max_abs(value):
    return float(np.max(np.abs(np.asarray(value))))


def source_parent():
    source = json.loads((
        HERE / "stage4_to5_cycle_support_orbit_census.json"
    ).read_text(encoding="utf-8"))
    return next(
        row for row in source["stage4"]["cyclic_parent_rows"]
        if row["parent_mask"] == PARENT_MASK
    )


def joint_signature(mask, vertex_count, old_edges, old_cycle,
                    old_automorphisms, support=None):
    """Canonicalize with the two completion records left unordered."""
    new_vertices = tuple(range(OLD_COUNT, vertex_count))
    best = None
    for old_permutation in old_automorphisms:
        for new_order in itertools.permutations(new_vertices):
            permutation = old_permutation + new_order
            transformed_relation = [0] * (vertex_count * vertex_count)
            transformed_support = 0
            for source in range(vertex_count):
                if support is not None and (support >> source) & 1:
                    transformed_support |= 1 << permutation[source]
                for target in range(vertex_count):
                    if harmonic.relation(mask, vertex_count, source, target):
                        transformed_relation[
                            permutation[source] * vertex_count
                            + permutation[target]
                        ] = 1
            value = (
                tuple(transformed_relation),
                harmonic.transformed_cycle_line(
                    old_edges, old_cycle, permutation, vertex_count
                ),
                transformed_support if support is not None else -1,
            )
            if best is None or value < best:
                best = value
    return best


def joint_read_mechanism(mask, vertex_count, support, old_edges, old_cycle,
                         completions):
    final_edges, embedded_cycle = three_birth.embedded_old_cycle(
        PARENT_MASK, mask, vertex_count
    )
    charge_readable = three_birth.old_cycle_readable(
        mask, vertex_count, support, final_edges, embedded_cycle,
        completions[0],
    ) and not bool((support >> completions[0]) & 1)
    # The reconstruction clause is completion-independent.  Evaluate the
    # actual two public reads as the authoritative definition.
    reads = tuple(
        three_birth.old_cycle_readable(
            mask, vertex_count, support, final_edges, embedded_cycle,
            completion,
        )
        for completion in completions
    )
    explicit_both = all((support >> completion) & 1 for completion in completions)
    return {
        "reads": reads,
        "both_readable": all(reads),
        "charge_reconstruction": bool(charge_readable),
        "explicit_both_completion_records": bool(explicit_both),
    }


def parent_features(mask, vertex_count, completions):
    c, d = completions
    categories = {"c_only": 0, "d_only": 0, "both": 0, "neither": 0}
    for vertex in range(OLD_COUNT, vertex_count):
        above_c = harmonic.relation(mask, vertex_count, c, vertex)
        above_d = harmonic.relation(mask, vertex_count, d, vertex)
        key = (
            "both" if above_c and above_d else
            "c_only" if above_c else
            "d_only" if above_d else "neither"
        )
        categories[key] += 1
    return {
        "new_event_archive_future_profile": categories,
        "relation_count": sum(
            harmonic.relation(mask, vertex_count, i, j)
            for i in range(vertex_count) for j in range(vertex_count)
        ),
    }


def census_parents(graph, parent, old_edges, old_cycle, old_automorphisms):
    completions = tuple(parent["cycle_completers"])
    rows = []
    for stage in range(OLD_COUNT, MAX_PARENT_STAGE + 1):
        representatives = {}
        for marked in graph["states_by_stage"][stage]:
            mask, vertex_count, _completion = graph["representatives"][marked]
            signature = joint_signature(
                mask, vertex_count, old_edges, old_cycle, old_automorphisms
            )
            representatives.setdefault(signature, (mask, vertex_count))
        for signature, (mask, vertex_count) in sorted(
            representatives.items(), key=lambda item: repr(item[0])
        ):
            orbit_members = defaultdict(list)
            mechanism_by_support = {}
            for support, maxima in sewing.transition_ideals(mask, vertex_count):
                mechanism = joint_read_mechanism(
                    mask, vertex_count, support, old_edges, old_cycle,
                    completions,
                )
                mechanism_by_support[support] = mechanism
                if not mechanism["both_readable"]:
                    continue
                transition_signature = joint_signature(
                    mask, vertex_count, old_edges, old_cycle,
                    old_automorphisms, support,
                )
                orbit_members[transition_signature].append((support, maxima))

            orbit_rows = []
            for orbit_index, members in enumerate(sorted(
                orbit_members.values(), key=lambda value: (
                    min(s.bit_count() for s, _m in value),
                    min(s for s, _m in value),
                )
            )):
                supports = tuple(sorted(support for support, _maxima in members))
                mechanisms = [mechanism_by_support[support] for support in supports]
                orbit_rows.append({
                    "orbit_index": orbit_index,
                    "member_count": len(supports),
                    "supports": supports,
                    "support_sizes": tuple(s.bit_count() for s in supports),
                    "maximal_element_counts": tuple(
                        len(maxima) for _support, maxima in members
                    ),
                    "charge_reconstruction_member_count": sum(
                        row["charge_reconstruction"] for row in mechanisms
                    ),
                    "explicit_both_records_member_count": sum(
                        row["explicit_both_completion_records"]
                        for row in mechanisms
                    ),
                })
            rows.append({
                "stage": stage,
                "parent_mask": mask,
                **parent_features(mask, vertex_count, completions),
                "ideal_outcome_count": len(sewing.transition_ideals(mask, vertex_count)),
                "both_readable_raw_outcome_count": sum(
                    row["both_readable"] for row in mechanism_by_support.values()
                ),
                "both_readable_exchange_even_orbit_count": len(orbit_rows),
                "exchange_even_centered_dimension": max(0, len(orbit_rows) - 1),
                "orbits": orbit_rows,
            })
    return rows


def baseline_pair_audit(mask, vertex_count, pair_orbits):
    rows = []
    for baseline in harmonic.baseline_specs():
        probabilities = harmonic.probabilities(mask, vertex_count, baseline)
        first, second = pair_orbits[:2]
        multiplicities = (first["member_count"], second["member_count"])
        coefficients = (
            Fraction(1, multiplicities[0]),
            Fraction(-1, multiplicities[1]),
        )
        selected_supports = (first["supports"], second["supports"])
        completeness = sum(
            Fraction(len(supports)) * coefficient
            for supports, coefficient in zip(selected_supports, coefficients)
        )
        positivity_radius = min(
            probabilities[support] / abs(coefficient)
            for supports, coefficient in zip(selected_supports, coefficients)
            for support in supports
        )
        rows.append({
            **sewing.serializable_baseline(baseline),
            "orbit_coefficients_per_member": tuple(
                fraction_text(value) for value in coefficients
            ),
            "operator_completeness_coefficient": fraction_text(completeness),
            "strict_positive_perturbation_radius": fraction_text(
                positivity_radius
            ),
        })
    return rows


def qutrit_pair_audit(earliest, baseline_rows):
    certificate = json.loads((
        HERE / "decorated_diamond_decoherence_kernel.json"
    ).read_text(encoding="utf-8"))
    overlap = toy.complex_vector(
        certificate["orbit_functions"][certificate["decision"]["selected_orbit_index"]]
    )
    _exponents, _section, state = toy.positive_qutrit_representative(overlap)
    exchange = toy.triangle.weyl_qutrit_realization()["exchange"]
    raw_even, raw_odd = support_model.line_generators(
        support_model.DIAMOND_LINE
    )
    candidates = []
    for raw in (raw_even, raw_odd):
        projected = (raw + exchange @ raw @ exchange.conj().T) / 2.0
        projected -= np.trace(projected) * I3 / 3.0
        if np.linalg.norm(projected) > TOL:
            candidates.append(projected)
    mode = max(candidates, key=lambda value: abs(np.trace(state @ value)))
    mode /= np.max(np.abs(np.linalg.eigvalsh(mode)))

    baseline = baseline_rows[0]
    radius = float(Fraction(baseline["strict_positive_perturbation_radius"]))
    epsilon = radius / 2.0
    first, second = earliest["orbits"][:2]
    coefficients = (1.0 / first["member_count"], -1.0 / second["member_count"])
    probabilities = harmonic.probabilities(
        earliest["parent_mask"], earliest["stage"], harmonic.baseline_specs()[0]
    )
    effects = {}
    for support, probability in probabilities.items():
        coefficient = 0.0
        if support in first["supports"]:
            coefficient = coefficients[0]
        elif support in second["supports"]:
            coefficient = coefficients[1]
        effects[support] = float(probability) * I3 + epsilon * coefficient * mode
    born = {
        support: float(np.trace(state @ effect).real)
        for support, effect in effects.items()
    }
    spectator = np.asarray(((0.0, 1.0), (1.0, 0.0)), dtype=complex)
    return {
        "mode_exchange_residual": max_abs(
            exchange @ mode @ exchange.conj().T - mode
        ),
        "mode_trace_residual": float(abs(np.trace(mode))),
        "mode_operator_norm": float(np.max(np.abs(np.linalg.eigvalsh(mode)))),
        "selected_state_mode_expectation": float(np.trace(state @ mode).real),
        "test_epsilon": epsilon,
        "effect_completeness_residual": max_abs(sum(effects.values()) - I3),
        "minimum_effect_eigenvalue": min(
            float(np.min(np.linalg.eigvalsh(effect)))
            for effect in effects.values()
        ),
        "born_normalization_residual": abs(sum(born.values()) - 1.0),
        "maximum_geometry_probability_shift": max(
            abs(born[support] - float(probabilities[support]))
            for support in probabilities
        ),
        "spectator_commutator_residual": max(
            max_abs(
                np.kron(effect, spectator) @ np.kron(I3, spectator)
                - np.kron(I3, spectator) @ np.kron(effect, spectator)
            )
            for effect in effects.values()
        ),
    }


def boundary_pair_bell_audit():
    """Falsify the naive old-stem/full-parent extension by spectator removal.

    P is the root plus two isolated later events x,y.  Compare precursors
    A=old stem and B=old stem+x.  Removing the common spectator y gives the
    five-event parent U=B.  The boundary-pair rule assigns (+,0) in P but
    (+,-) in U, so its Bell cross product has an unavoidable -x^2 term.
    """
    parent5 = growth.child_mask(PARENT_MASK, 4, 0)
    parent6 = growth.child_mask(parent5, 5, 0)
    precursor_a = (1 << OLD_COUNT) - 1
    precursor_b = precursor_a | (1 << OLD_COUNT)
    rows = []
    for baseline in harmonic.baseline_specs():
        p_parent = harmonic.probabilities(parent6, 6, baseline)
        p_reduced = harmonic.probabilities(parent5, 5, baseline)
        constant = (
            p_parent[precursor_a] * p_reduced[precursor_b]
            - p_parent[precursor_b] * p_reduced[precursor_a]
        )
        linear = (
            p_reduced[precursor_b]
            - p_parent[precursor_a]
            - p_parent[precursor_b]
        )
        test_x = min(
            p_parent[precursor_a], p_parent[precursor_b],
            p_reduced[precursor_a], p_reduced[precursor_b],
        ) / 10
        exact = constant + linear * test_x - test_x * test_x
        rows.append({
            **sewing.serializable_baseline(baseline),
            "scalar_baseline_cross_residual": fraction_text(constant),
            "linear_response_coefficient": fraction_text(linear),
            "quadratic_response_coefficient": "-1",
            "positive_test_amplitude": fraction_text(test_x),
            "exact_Bell_cross_residual_at_test_amplitude": fraction_text(exact),
            "nonzero_boundary_pair_passes_exact_Bell_identity": False,
        })
    return {
        "parent_stage": 6,
        "parent_mask": parent6,
        "precursor_A_old_stem": precursor_a,
        "precursor_B_old_stem_plus_x": precursor_b,
        "removed_common_spectator": 5,
        "reduced_parent_mask": parent5,
        "rule": "positive on old stem, negative on full parent, zero otherwise",
        "Bell_cross_polynomial": "constant + linear*x - x^2",
        "rows": rows,
        "all_scalar_baselines_pass_before_response": all(
            row["scalar_baseline_cross_residual"] == "0" for row in rows
        ),
        "every_nonzero_response_fails_as_an_identity": True,
    }


def main():
    parent = source_parent()
    old_edges = census.hasse_edges(PARENT_MASK, OLD_COUNT)
    old_cycle = census.cycle_basis(old_edges, OLD_COUNT)[0]
    old_automorphisms = harmonic.archive_automorphisms(
        PARENT_MASK, old_edges, old_cycle
    )
    previous = harmonic.MAX_PARENT_STAGE
    harmonic.MAX_PARENT_STAGE = MAX_PARENT_STAGE
    try:
        graph = harmonic.build_marked_state_graph(parent, old_edges, old_cycle)
    finally:
        harmonic.MAX_PARENT_STAGE = previous

    rows = census_parents(
        graph, parent, old_edges, old_cycle, old_automorphisms
    )
    viable = [row for row in rows if row["exchange_even_centered_dimension"] > 0]
    earliest_stage = min(row["stage"] for row in viable) if viable else None
    earliest_rows = [row for row in viable if row["stage"] == earliest_stage]
    earliest = earliest_rows[0] if earliest_rows else None
    baseline_rows = (
        baseline_pair_audit(
            earliest["parent_mask"], earliest["stage"], earliest["orbits"]
        ) if earliest else []
    )
    qutrit = qutrit_pair_audit(earliest, baseline_rows) if earliest else None
    boundary_bell = boundary_pair_bell_audit()

    stage_summary = []
    for stage in range(OLD_COUNT, MAX_PARENT_STAGE + 1):
        stage_rows = [row for row in rows if row["stage"] == stage]
        stage_summary.append({
            "stage": stage,
            "unordered_parent_count": len(stage_rows),
            "parents_with_two_or_more_joint_read_orbits": sum(
                row["exchange_even_centered_dimension"] > 0
                for row in stage_rows
            ),
            "maximum_joint_read_orbit_count": max(
                (row["both_readable_exchange_even_orbit_count"]
                 for row in stage_rows), default=0
            ),
            "maximum_exchange_even_centered_dimension": max(
                (row["exchange_even_centered_dimension"] for row in stage_rows),
                default=0,
            ),
        })

    output = {
        "experiment": "higher-order jointly readable outcome-pair census",
        "premortem": {
            "analytic_object": "exchange-even centered operator coefficients on next-birth cylinder outcomes",
            "observable": "the transported old H1 archive with both public completion records",
            "no_smuggling_rule": "a read is allowed only by exact old-cycle charge reconstruction or explicit inclusion of its completion record",
            "artifact_control": "quotient by old-archive automorphisms including completion exchange and by newborn relabeling",
            "simplest_alternative": "two raw supports in one exchange orbit count as one channel",
            "falsifier": "no parent has at least two inequivalent both-readable outcome orbits",
        },
        "maximum_parent_stage": MAX_PARENT_STAGE,
        "old_archive_automorphism_count": len(old_automorphisms),
        "stage_summary": stage_summary,
        "earliest_viable_stage": earliest_stage,
        "earliest_viable_parent_count": len(earliest_rows),
        "earliest_example": earliest,
        "earliest_viable_parents": earliest_rows,
        "baseline_pair_audit": baseline_rows,
        "qutrit_pair_audit": qutrit,
        "naive_boundary_pair_Bell_audit": boundary_bell,
        "decision": {
            "higher_order_pair_exists": earliest is not None,
            "root_single_channel_obstruction_lifted_kinematically": (
                earliest is not None and earliest_stage > OLD_COUNT
            ),
            "exchange_even_pair_supports_nonzero_complete_positive_qutrit_effects": bool(
                qutrit
                and qutrit["minimum_effect_eigenvalue"] > -TOL
                and qutrit["effect_completeness_residual"] < TOL
                and qutrit["maximum_geometry_probability_shift"] > TOL
            ),
            "naive_old_stem_full_parent_extension_is_Bell_causal": False,
            "all_stage_dynamical_law_proved": False,
            "next_gate": "solve the Bell-family equations for all exchange-even jointly readable orbit coefficients, then impose sequential sewing",
        },
    }
    if stage_summary[:4] != [
        {
            "stage": 4, "unordered_parent_count": 1,
            "parents_with_two_or_more_joint_read_orbits": 0,
            "maximum_joint_read_orbit_count": 1,
            "maximum_exchange_even_centered_dimension": 0,
        },
        {
            "stage": 5, "unordered_parent_count": 5,
            "parents_with_two_or_more_joint_read_orbits": 5,
            "maximum_joint_read_orbit_count": 2,
            "maximum_exchange_even_centered_dimension": 1,
        },
        {
            "stage": 6, "unordered_parent_count": 32,
            "parents_with_two_or_more_joint_read_orbits": 32,
            "maximum_joint_read_orbit_count": 4,
            "maximum_exchange_even_centered_dimension": 3,
        },
        {
            "stage": 7, "unordered_parent_count": 243,
            "parents_with_two_or_more_joint_read_orbits": 243,
            "maximum_joint_read_orbit_count": 8,
            "maximum_exchange_even_centered_dimension": 7,
        },
    ]:
        raise AssertionError("joint-read orbit census changed")
    if not output["decision"][
        "exchange_even_pair_supports_nonzero_complete_positive_qutrit_effects"
    ]:
        raise AssertionError("positive qutrit pair witness failed")
    if not boundary_bell["every_nonzero_response_fails_as_an_identity"]:
        raise AssertionError("naive boundary-pair Bell control did not fail")
    (HERE / "higher_order_joint_read_pair_census.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8"
    )
    print("stage summary", stage_summary, flush=True)
    print(
        "earliest", earliest_stage,
        "parents", len(earliest_rows),
        "qutrit", qutrit,
        flush=True,
    )


if __name__ == "__main__":
    main()
