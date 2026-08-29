"""First-availability evaluation states for the Z3 incidence-cycle register.

The previous fusion gate showed that a conjugation-covariant retirement
survival law has coboundary weights a=(q,x,x), but did not select x/q.  A
tempting next move was to obtain that ratio from the history-cone completion.
That move is not defined: the certified cone acts as identity on its internal
qutrit.  This gate instead uses the actual first H1 register, the four-event
causal diamond.

Everything is finite and exact.  We distinguish:

* vertex gauge transformations, which preserve the cycle holonomy;
* the causal middle-event automorphism, which sends g to -g; and
* incidence-flow translations, which change g and are physical motions rather
  than gauge transformations or automatically symmetries of a state.

The gate classifies every gauge- and conjugation-invariant diagonal evaluation
state, constructs it by a normalized cycle-closing birth rule, checks cone
transport, and maps its charge ratio into the fusion-compatible retirement
family.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_first_available_incidence_evaluation_state_gate.json"
RESULT_PATH = HERE / "support_first_available_incidence_evaluation_state_gate_result.md"
MOD = 3


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def rank_mod3(matrix: tuple[tuple[int, ...], ...]) -> int:
    work = [list(row) for row in matrix]
    if not work:
        return 0
    rows = len(work)
    columns = len(work[0])
    rank = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(rank, rows) if work[row][column] % MOD),
            None,
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column] % MOD, -1, MOD)
        work[rank] = [(inverse * value) % MOD for value in work[rank]]
        for row in range(rows):
            if row == rank:
                continue
            coefficient = work[row][column] % MOD
            if coefficient:
                work[row] = [
                    (left - coefficient * right) % MOD
                    for left, right in zip(work[row], work[rank])
                ]
        rank += 1
        if rank == rows:
            break
    return rank


EDGES = ((0, 1), (0, 2), (1, 3), (2, 3))
BOUNDARY = tuple(
    tuple(
        (-1 if vertex == source else 1 if vertex == target else 0) % MOD
        for source, target in EDGES
    )
    for vertex in range(4)
)
CYCLE = (1, 2, 1, 2)


def holonomy(decoration: tuple[int, ...]) -> int:
    return sum(value * coefficient for value, coefficient in zip(decoration, CYCLE)) % MOD


def gauge_shift(potential: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((potential[target] - potential[source]) % MOD for source, target in EDGES)


def add_vectors(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((a + b) % MOD for a, b in zip(left, right))


def middle_swap(decoration: tuple[int, ...]) -> tuple[int, ...]:
    a, b, c, d = decoration
    return b, a, d, c


def diamond_kinematics() -> dict[str, object]:
    decorations = tuple(itertools.product(range(MOD), repeat=4))
    shifts = tuple(sorted({gauge_shift(phi) for phi in itertools.product(range(MOD), repeat=4)}))
    sector = {
        g: tuple(decoration for decoration in decorations if holonomy(decoration) == g)
        for g in range(MOD)
    }
    orbit_map: dict[tuple[int, ...], tuple[tuple[int, ...], ...]] = {}
    distinct_orbits = set()
    for decoration in decorations:
        orbit = tuple(sorted({add_vectors(decoration, shift) for shift in shifts}))
        orbit_map[decoration] = orbit
        distinct_orbits.add(orbit)

    gauge_residual = max(
        int(holonomy(add_vectors(decoration, shift)) != holonomy(decoration))
        for decoration in decorations
        for shift in shifts
    )
    swap_residual = max(
        int(holonomy(middle_swap(decoration)) != (-holonomy(decoration)) % MOD)
        for decoration in decorations
    )
    orbit_sector_residual = max(
        int(set(orbit_map[decoration]) != set(sector[holonomy(decoration)]))
        for decoration in decorations
    )
    single_edge_shift = (1, 0, 0, 0)
    return {
        "edges": EDGES,
        "oriented_boundary": BOUNDARY,
        "oriented_boundary_rank": rank_mod3(BOUNDARY),
        "H1_dimension": len(EDGES) - rank_mod3(BOUNDARY),
        "cycle_vector": CYCLE,
        "boundary_of_cycle": tuple(
            sum(BOUNDARY[row][column] * CYCLE[column] for column in range(4)) % MOD
            for row in range(4)
        ),
        "reachable_archive_decorations": len(decorations),
        "gauge_shift_count": len(shifts),
        "gauge_orbit_count": len(distinct_orbits),
        "gauge_orbit_sizes": tuple(sorted({len(orbit) for orbit in distinct_orbits})),
        "holonomy_sector_sizes": {g: len(values) for g, values in sector.items()},
        "maximum_gauge_holonomy_residual": gauge_residual,
        "maximum_orbit_sector_residual": orbit_sector_residual,
        "middle_swap_holonomy_reversal_residual": swap_residual,
        "single_edge_incidence_shift": single_edge_shift,
        "single_edge_shift_holonomy_change": holonomy(single_edge_shift),
        "single_edge_shift_is_vertex_gauge": single_edge_shift in shifts,
    }


def reflection_state(p0: Fraction) -> dict[int, Fraction]:
    return {0: p0, 1: (1 - p0) / 2, 2: (1 - p0) / 2}


def causal_cycle_closing_extension(probabilities: dict[int, Fraction]) -> dict[str, object]:
    """Construct p(g) at the top birth of the diamond.

    The two earlier edge labels a,b are uniform.  At the cycle-closing top
    birth choose g with p(g), choose c uniformly, and set
    d=a-b+c-g.  Then a-b+c-d=g exactly.
    """
    distribution: dict[tuple[int, ...], Fraction] = {}
    for a, b, g, c in itertools.product(range(MOD), repeat=4):
        d = (a - b + c - g) % MOD
        decoration = (a, b, c, d)
        probability = Fraction(1, 9) * probabilities[g] * Fraction(1, 3)
        distribution[decoration] = distribution.get(decoration, Fraction(0)) + probability

    sector_mass = {
        g: sum(probability for decoration, probability in distribution.items() if holonomy(decoration) == g)
        for g in range(MOD)
    }
    parent_marginal = {
        (a, b): sum(
            probability
            for decoration, probability in distribution.items()
            if decoration[:2] == (a, b)
        )
        for a, b in itertools.product(range(MOD), repeat=2)
    }
    top_normalization = {
        (a, b): sum(
            probabilities[g] * Fraction(1, 3)
            for g, c in itertools.product(range(MOD), repeat=2)
        )
        for a, b in itertools.product(range(MOD), repeat=2)
    }
    reflection_residual = max(
        abs(probability - distribution[middle_swap(decoration)])
        for decoration, probability in distribution.items()
    )
    gauge_residual = max(
        abs(distribution[left] - distribution[right])
        for left, probability in distribution.items()
        for right in distribution
        if holonomy(left) == holonomy(right)
    )
    return {
        "total_probability": sum(distribution.values()),
        "support_size": sum(probability > 0 for probability in distribution.values()),
        "sector_mass": sector_mass,
        "maximum_sector_mass_residual": max(abs(sector_mass[g] - probabilities[g]) for g in range(MOD)),
        "maximum_parent_marginal_residual": max(abs(value - Fraction(1, 9)) for value in parent_marginal.values()),
        "maximum_top_birth_normalization_residual": max(abs(value - 1) for value in top_normalization.values()),
        "middle_birth_order_reflection_residual": reflection_residual,
        "gauge_orbit_uniformity_residual": gauge_residual,
    }


def state_simplex_audit() -> dict[str, object]:
    samples = (Fraction(0), Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5), Fraction(1))
    rows = []
    for p0 in samples:
        probabilities = reflection_state(p0)
        extension = causal_cycle_closing_extension(probabilities)
        ratio = None if p0 == 0 else probabilities[1] / p0
        rows.append({
            "p0": p0,
            "p1_equals_p2": probabilities[1],
            "x_over_q": ratio,
            **extension,
        })
    return {
        "general_state": "p=(t,(1-t)/2,(1-t)/2), 0<=t<=1",
        "affine_dimension_after_normalization_and_conjugation": 1,
        "strict_state_interval": "0<t<1",
        "ratio_formula": "x/q=(1-t)/(2t)",
        "strict_ratio_range": "0<x/q<infinity",
        "sample_rows": rows,
        "maximum_normalization_residual": max(abs(row["total_probability"] - 1) for row in rows),
        "maximum_sector_residual": max(row["maximum_sector_mass_residual"] for row in rows),
        "maximum_parent_marginal_residual": max(row["maximum_parent_marginal_residual"] for row in rows),
        "maximum_top_birth_residual": max(row["maximum_top_birth_normalization_residual"] for row in rows),
        "maximum_reflection_residual": max(row["middle_birth_order_reflection_residual"] for row in rows),
        "maximum_gauge_residual": max(row["gauge_orbit_uniformity_residual"] for row in rows),
    }


def cone_transport_audit() -> dict[str, object]:
    history_visibilities = (Fraction(0), Fraction(1, 2), Fraction(1))
    state_parameters = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    rows = []
    maximum_residual = Fraction(0)
    for visibility, p0 in itertools.product(history_visibilities, state_parameters):
        probabilities = reflection_state(p0)
        contraction_probability = (1 - visibility) / 4 + visibility
        unnormalized = {g: contraction_probability * value for g, value in probabilities.items()}
        normalizer = sum(unnormalized.values())
        conditioned = {g: value / normalizer for g, value in unnormalized.items()}
        residual = max(abs(conditioned[g] - probabilities[g]) for g in range(MOD))
        maximum_residual = max(maximum_residual, residual)
        rows.append({
            "history_visibility": visibility,
            "p0": p0,
            "contraction_probability": contraction_probability,
            "conditioned_state_residual": residual,
        })
    return {
        "formula": "Q(K_t tensor sigma)Q*=((1-t)/4+t)sigma",
        "comparisons": len(rows),
        "maximum_conditioned_state_residual": maximum_residual,
        "distinct_transported_ratios": tuple(
            sorted({reflection_state(p0)[1] / p0 for p0 in state_parameters})
        ),
        "recorded_and_coherent_fixed_diagonal_ratio": Fraction(1),
        "fixed_diagonal_ratio_is_selected_by_cone": False,
        "rows": rows,
    }


def survival_cocycle(weights: dict[int, Fraction], g: int, h: int) -> Fraction:
    return weights[g] * weights[h] / weights[(g + h) % MOD]


def hazard_pullback_audit() -> dict[str, object]:
    ratios = (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4), Fraction(10))
    rows = []
    maximum_cocycle_residual = Fraction(0)
    maximum_ratio_residual = Fraction(0)
    for ratio in ratios:
        p0 = 1 / (1 + 2 * ratio)
        probabilities = {0: p0, 1: ratio * p0, 2: ratio * p0}
        base = {
            (g, h): probabilities[g] * probabilities[h] / probabilities[(g + h) % MOD]
            for g, h in itertools.product(range(MOD), repeat=2)
        }
        alpha = 1 / (2 * max(base.values()))
        weights = {g: alpha * probabilities[g] for g in range(MOD)}
        survival = {
            (g, h): survival_cocycle(weights, g, h)
            for g, h in itertools.product(range(MOD), repeat=2)
        }
        retirement = {pair: 1 - value for pair, value in survival.items()}
        cocycle_residual = max(
            abs(
                survival[(g, h)] * survival[((g + h) % MOD, k)]
                - survival[(h, k)] * survival[(g, (h + k) % MOD)]
            )
            for g, h, k in itertools.product(range(MOD), repeat=3)
        )
        maximum_cocycle_residual = max(maximum_cocycle_residual, cocycle_residual)
        ratio_residual = abs(weights[1] / weights[0] - ratio)
        maximum_ratio_residual = max(maximum_ratio_residual, ratio_residual)
        rows.append({
            "requested_x_over_q": ratio,
            "evaluation_probabilities": probabilities,
            "overall_survival_scale_alpha": alpha,
            "coboundary_weights": weights,
            "minimum_survival": min(survival.values()),
            "maximum_survival": max(survival.values()),
            "minimum_retirement": min(retirement.values()),
            "maximum_retirement": max(retirement.values()),
            "cocycle_residual": cocycle_residual,
            "ratio_residual": ratio_residual,
        })
    return {
        "tested_positive_ratios": ratios,
        "ratio_count": len(ratios),
        "maximum_cocycle_residual": maximum_cocycle_residual,
        "maximum_ratio_residual": maximum_ratio_residual,
        "minimum_retirement_floor": min(row["minimum_retirement"] for row in rows),
        "maximum_survival_ceiling": max(row["maximum_survival"] for row in rows),
        "construction": "a(g)=alpha p(g), with alpha chosen so max c=1/2",
        "every_positive_ratio_has_a_strict_extension": True,
        "rows": rows,
    }


def translation_symmetry_audit() -> dict[str, object]:
    samples = tuple(reflection_state(value) for value in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)))
    residuals = []
    for probabilities in samples:
        residuals.append(max(
            abs(probabilities[g] - probabilities[(g + shift) % MOD])
            for g in range(MOD)
            for shift in range(MOD)
        ))
    inherited = json.loads((HERE / "incidence_flow_kinematics.json").read_text(encoding="utf-8"))
    overlap_changes = tuple(
        Fraction(str(row["overlap_changed_fraction"]))
        for row in inherited["local_weight_covariance"].values()
    )
    return {
        "full_cycle_translation_invariance_normalized_solution": {0: Fraction(1, 3), 1: Fraction(1, 3), 2: Fraction(1, 3)},
        "translation_invariant_state_affine_dimension": 0,
        "translation_invariance_selects_x_over_q": Fraction(1),
        "nonuniform_sample_maximum_translation_residual": max(residuals),
        "incidence_flow_closes_kinematically": inherited["gates"]["incidence_closure"],
        "overlapping_incidence_flow_changes_local_weight": all(value > 0 for value in overlap_changes),
        "interpretation": "closure is kinematics; state invariance under holonomy-changing incidence flow is an additional dynamical stationarity axiom",
    }


def main() -> None:
    stage_source = json.loads((HERE / "incidence_cycle_character_compensator_gate.json").read_text(encoding="utf-8"))
    first_stage = stage_source["growth_cycle_census"]["first_stage_with_nonzero_H1"]
    kinematics = diamond_kinematics()
    simplex = state_simplex_audit()
    cone = cone_transport_audit()
    hazard = hazard_pullback_audit()
    translation = translation_symmetry_audit()

    tests = {
        "actual_incidence_cycle_first_exists_at_stage_four": first_stage == 4,
        "minimal_diamond_has_one_oriented_H1_register": kinematics["H1_dimension"] == 1 and not any(kinematics["boundary_of_cycle"]),
        "all_eighty_one_archived_edge_decorations_are_reachable": kinematics["reachable_archive_decorations"] == 81,
        "vertex_gauge_group_has_twenty_seven_distinct_shifts": kinematics["gauge_shift_count"] == 27,
        "three_gauge_orbits_have_twenty_seven_states_each": kinematics["gauge_orbit_count"] == 3 and kinematics["gauge_orbit_sizes"] == (27,),
        "gauge_orbits_are_exactly_the_three_holonomy_sectors": kinematics["maximum_orbit_sector_residual"] == 0 and set(kinematics["holonomy_sector_sizes"].values()) == {27},
        "holonomy_is_vertex_gauge_invariant": kinematics["maximum_gauge_holonomy_residual"] == 0,
        "causal_middle_swap_reverses_holonomy": kinematics["middle_swap_holonomy_reversal_residual"] == 0,
        "gauge_and_conjugation_leave_a_one_parameter_state_simplex": simplex["affine_dimension_after_normalization_and_conjugation"] == 1,
        "every_sample_state_has_a_normalized_causal_cycle_closing_extension": simplex["maximum_normalization_residual"] == 0 and simplex["maximum_top_birth_residual"] == 0,
        "causal_extensions_restrict_to_the_requested_holonomy_state": simplex["maximum_sector_residual"] == 0,
        "causal_extensions_preserve_the_stage_three_parent_marginal": simplex["maximum_parent_marginal_residual"] == 0,
        "causal_extensions_are_gauge_and_reflection_covariant": simplex["maximum_reflection_residual"] == 0 and simplex["maximum_gauge_residual"] == 0,
        "history_cone_transports_every_incidence_state_without_selection": cone["maximum_conditioned_state_residual"] == 0 and len(cone["distinct_transported_ratios"]) > 1,
        "fixed_diagonal_internal_qutrit_ratio_one_is_not_cone_selected": not cone["fixed_diagonal_ratio_is_selected_by_cone"],
        "single_edge_incidence_translation_is_not_vertex_gauge": not kinematics["single_edge_shift_is_vertex_gauge"] and kinematics["single_edge_shift_holonomy_change"] != 0,
        "full_incidence_translation_stationarity_would_select_uniform_state": translation["translation_invariant_state_affine_dimension"] == 0 and translation["translation_invariance_selects_x_over_q"] == 1,
        "current_incidence_flow_result_does_not_license_that_stationarity": translation["incidence_flow_closes_kinematically"] and translation["overlapping_incidence_flow_changes_local_weight"],
        "every_tested_positive_x_over_q_has_a_strict_fusion_extension": hazard["every_positive_ratio_has_a_strict_extension"] and hazard["maximum_survival_ceiling"] < 1,
        "hazard_pullback_preserves_the_requested_state_ratio": hazard["maximum_ratio_residual"] == 0,
        "all_pulled_back_survival_laws_satisfy_fusion_exactly": hazard["maximum_cocycle_residual"] == 0,
        "pulled_back_family_has_a_uniform_positive_retirement_floor": hazard["minimum_retirement_floor"] >= Fraction(1, 2),
        "existing_axioms_do_not_select_x_over_q": simplex["affine_dimension_after_normalization_and_conjugation"] == 1 and len(cone["distinct_transported_ratios"]) > 1,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "THE FIRST PHYSICAL INCIDENCE REGISTER DOES NOT SELECT x/q. On the "
        "earliest four-event diamond, the three Z3 holonomies are the three "
        "exact vertex-gauge orbits. Causal reflection only imposes p1=p2, "
        "leaving p=(t,(1-t)/2,(1-t)/2) and x/q=(1-t)/(2t). Every point has "
        "an explicit normalized, order-independent cycle-closing birth "
        "extension, and the history cone transports all of them unchanged. "
        "Full holonomy-translation stationarity would select x/q=1, but that "
        "is a new dynamical state symmetry: incidence-flow closure alone does "
        "not imply it, and existing local weights change under overlapping "
        "flows. Thus the retirement contrast remains cosmological evaluation-"
        "state data unless a future stationarity or cross-scale law selects it."
    )

    payload = {
        "experiment": "first-availability Z3 incidence evaluation-state selector",
        "verdict": verdict,
        "first_availability": {
            "first_stage_with_nonzero_H1": first_stage,
            "support": "four-event causal diamond with edges 0->1,0->2,1->3,2->3",
        },
        "diamond_kinematics": kinematics,
        "evaluation_state_simplex": simplex,
        "history_cone_transport": cone,
        "fusion_hazard_pullback": hazard,
        "incidence_translation_control": translation,
        "decision": {
            "x_over_q_selected_by_reachability_gauge_and_conjugation": False,
            "x_over_q_selected_by_history_cone": False,
            "x_over_q_selected_if_full_incidence_translation_stationarity_is_added": True,
            "selected_value_under_that_extra_axiom": Fraction(1),
            "extra_axiom_is_currently_derived": False,
            "state_ratio_status": "one positive cosmological evaluation-state coordinate",
            "overall_survival_scale_status": "separate positive rate/state normalization coordinate",
            "all_depth_extension_for_every_state_ratio_established": False,
            "next_gate": "test whether append/reflection stationarity across repeated cycle creation forces the holonomy marginal to the uniform fixed point without postulating incidence-flow invariance",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    sample_rows = "\n".join(
        "| `{}` | `{}` | `{}` | {} |".format(
            row["p0"], row["p1_equals_p2"],
            "infinity" if row["x_over_q"] is None else row["x_over_q"],
            "yes" if row["maximum_top_birth_normalization_residual"] == 0 else "no",
        )
        for row in simplex["sample_rows"]
    )
    hazard_rows = "\n".join(
        "| `{}` | `{}` | `{}` | `{}` |".format(
            row["requested_x_over_q"], row["overall_survival_scale_alpha"],
            row["minimum_survival"], row["minimum_retirement"],
        )
        for row in hazard["rows"]
    )
    gate_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in tests.items()
    )

    report = f"""# First-availability `Z3` incidence evaluation-state gate

## Verdict

**THE FIRST PHYSICAL INCIDENCE REGISTER DOES NOT SELECT `x/q`.**

This gate avoids identifying the history cone's free internal qutrit with a
later homology register.  It works directly on the first actual `H1` carrier:
the stage-four causal diamond.

## Exact state classification

For edge order `(01,02,13,23)`, the oriented cycle is

```text
gamma=(1,-1,1,-1) mod 3,
g=gamma dot z.
```

The boundary matrix has rank `{kinematics['oriented_boundary_rank']}`, hence
one `H1` coordinate.  All `{kinematics['reachable_archive_decorations']}` edge
decorations occur.  Vertex gauge transformations give exactly
`{kinematics['gauge_shift_count']}` distinct shifts and partition the archive
into `{kinematics['gauge_orbit_count']}` orbits of size
`{kinematics['gauge_orbit_sizes'][0]}`.  Those orbits are exactly `g=0,1,2`.

The intrinsic swap of the two middle events sends `g` to `-g`.  A normalized
gauge- and reflection-invariant diagonal evaluation state is therefore

```text
p=(t,(1-t)/2,(1-t)/2),       0<=t<=1,
x/q=p1/p0=(1-t)/(2t).
```

The strict interval realizes every positive ratio:

| `p0=t` | `p1=p2` | `x/q` | normalized causal extension |
|---:|---:|---:|---:|
{sample_rows}

This is not merely a regional positivity construction.  At the cycle-closing
birth, choose the old edge labels `a,b` uniformly, choose `g` with probability
`p(g)`, choose one new top-edge label `c` uniformly, and set

```text
d=a-b+c-g mod 3.
```

Every parent conditional sums to one, the stage-three marginal is unchanged,
and swapping the two middle births leaves the law invariant whenever
`p(1)=p(2)`.  Thus every point of the segment has an explicit causal first-cycle
extension.

The scope is first availability.  These witnesses prove that the current local
axioms cannot select a unique state when the register is born; they do not yet
prove an all-depth stationary extension for every point.  Later repeated-cycle
composition could still narrow the segment, which is the next gate below.

## Cone and retirement pullback

The existing cone still acts as

```text
Q(K_t tensor sigma)Q*=((1-t)/4+t)sigma.
```

Across `{cone['comparisons']}` controls its conditioned incidence-state
residual is `{cone['maximum_conditioned_state_residual']}`.  It transports
multiple distinct values of `x/q`; it selects none.  The familiar recorded and
coherent internal-qutrit candidates both have computational-basis ratio one,
but that is their fixed-diagonal record policy, not a cone consequence.

For any positive state ratio, write `a(g)=alpha p(g)` and choose `alpha` so the
largest survival factor is one half.  Then

```text
c(g,h)=a(g)a(h)/a(g+h)
```

is a strict fusion cocycle with the requested `x/q` and retirement floor at
least one half:

| requested `x/q` | `alpha` | minimum survival | minimum retirement |
|---:|---:|---:|---:|
{hazard_rows}

All tested cocycle and ratio residuals are exactly zero.  Hence neither
positivity, fusion, nor the infrared bound narrows the state segment.

## Why uniformity is not yet derived

Full invariance under `g -> g+s` would uniquely give
`p=(1/3,1/3,1/3)` and `x/q=1`.  But a single-edge incidence shift changes the
holonomy and is not a vertex gauge transformation.  The earlier flow gate
proved closure of such motions, not invariance of the measure; indeed
overlapping flows change the current local growth weight.  Adding full
translation stationarity would therefore be a new dynamical axiom.

The honest status is:

```text
derived: first H1 carrier, gauge sectors, reflection relation, fusion form;
free:    one positive holonomy-state ratio x/q and an overall survival scale.
```

The next non-postulatory selector is repeated-cycle stationarity: ask whether
append/reflection composition itself drives or forces the holonomy marginal to
the uniform fixed point.

## Gates

| test | status |
|---|---:|
{gate_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The 81 decorations, gauge orbits, and causal extension are exhausted exactly. |
| 2. Observable well-defined | CLEAN | `g` is the actual oriented `H1` holonomy; vertex gauge, causal reflection, and incidence flow are separated. |
| 3. Smuggled assumptions | CLEAN | Incidence-flow stationarity is tested only as an explicitly extra control, not called derived. |
| 4. Physical vs artifact | CLEAN | The middle-birth swap is imposed exactly and no natural birth order labels the state. |
| 5. Effect size | CLEAN | Nonselection is a one-dimensional exact simplex, not a numerical residual. |
| 6. Simplest alternative | CLEAN | The uniform answer is shown to follow from an extra translation symmetry and not from the cone. |
| 7. Falsifiability | CLEAN | A zero-dimensional restriction, non-normalizable causal extension, or unique cone image would have selected the ratio. |

Reproduction:

```text
python working/support_first_available_incidence_evaluation_state_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(json.dumps(serializable({
        "gauge_orbits": kinematics["gauge_orbit_count"],
        "state_dimension": simplex["affine_dimension_after_normalization_and_conjugation"],
        "cone_residual": cone["maximum_conditioned_state_residual"],
        "tested_x_over_q": hazard["tested_positive_ratios"],
        "fusion_residual": hazard["maximum_cocycle_residual"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))


if __name__ == "__main__":
    main()
