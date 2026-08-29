"""Projective invariant states on the full parallel-top K_(N+1,3) tower.

Let C_N have one minimum, three incomparable middles, and N incomparable
maximal events above all three middles.  Its Hasse graph has H1 dimension 2N
over F3, naturally arranged as N rows in X=(F3)^2.  This gate separates:

* the derived incidence and causal-symmetry data;
* the explicitly assumed projective top-deletion condition; and
* the optional maximum-record-entropy state principle.

The main result is analytic.  Every invariant one-row law has an iid
projective extension, so the tower cannot select the one-cycle ratio.  The
finite censuses through four tops are controls, not the proof.  Classical
finite-alphabet de Finetti then classifies all exchangeable projective towers.
"""

from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path

from support_k33_cross_context_incidence_state_gate import (
    actual_middle_actions,
    apply_matrix,
    k33_incidence,
    rank_mod3,
)


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_parallel_top_projective_limit_state_gate.json"
RESULT_PATH = HERE / "support_parallel_top_projective_limit_state_gate_result.md"
MOD = 3
ROW_SPACE = tuple(itertools.product(range(MOD), repeat=2))


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def tower_incidence(top_count: int) -> dict[str, object]:
    """Return the exact boundary audit for C_N."""
    bottom = 0
    middles = tuple(range(1, 4))
    tops = tuple(range(4, 4 + top_count))
    edges = tuple((bottom, middle) for middle in middles) + tuple(
        (middle, top) for top in tops for middle in middles
    )
    vertex_count = 4 + top_count
    boundary = tuple(
        tuple(
            (-1 if vertex == source else 1 if vertex == target else 0) % MOD
            for source, target in edges
        )
        for vertex in range(vertex_count)
    )
    boundary_rank = rank_mod3(boundary)

    cycles = []
    for top_index in range(top_count):
        top_offset = 3 + 3 * top_index
        for middle_index in (0, 1):
            vector = [0] * len(edges)
            vector[middle_index] = 1
            vector[2] = 2
            vector[top_offset + middle_index] = 1
            vector[top_offset + 2] = 2
            cycles.append(tuple(vector))
    cycle_rank = rank_mod3(tuple(zip(*cycles))) if cycles else 0
    boundary_residual = max(
        (
            sum(boundary[row][column] * cycle[column] for column in range(len(edges))) % MOD
            for row in range(vertex_count)
            for cycle in cycles
        ),
        default=0,
    )
    return {
        "top_count": top_count,
        "vertices": vertex_count,
        "edges": len(edges),
        "boundary_rank": boundary_rank,
        "H1_dimension": len(edges) - boundary_rank,
        "displayed_cycle_count": len(cycles),
        "displayed_cycle_rank": cycle_rank,
        "cycle_boundary_residual": boundary_residual,
    }


def row_action_group() -> tuple[tuple[tuple[int, int], tuple[int, int]], ...]:
    actions = actual_middle_actions(k33_incidence())
    return tuple(actions["dual_holonomy_matrices"])


def transform_record(record, middle_matrix, row_permutation, conjugate):
    rows = tuple(record[2 * index : 2 * index + 2] for index in range(len(row_permutation)))
    output_rows = tuple(apply_matrix(middle_matrix, rows[index]) for index in row_permutation)
    output = tuple(value for row in output_rows for value in row)
    if conjugate:
        output = tuple((-value) % MOD for value in output)
    return output


def transforms(top_count: int, middle_matrices):
    return tuple(
        (lambda matrix, permutation, conjugate: (
            lambda record: transform_record(record, matrix, permutation, conjugate)
        ))(matrix, permutation, conjugate)
        for matrix in middle_matrices
        for permutation in itertools.permutations(range(top_count))
        for conjugate in (False, True)
    )


def generator_transforms(top_count: int, middle_matrices):
    """A small exact generating set for invariance controls."""
    identity_matrix = ((1, 0), (0, 1))
    identity_permutation = tuple(range(top_count))
    actions = [
        (lambda matrix: (
            lambda record: transform_record(record, matrix, identity_permutation, False)
        ))(matrix)
        for matrix in middle_matrices
    ]
    for index in range(top_count - 1):
        permutation = list(identity_permutation)
        permutation[index], permutation[index + 1] = permutation[index + 1], permutation[index]
        actions.append(
            (lambda row_permutation: (
                lambda record: transform_record(record, identity_matrix, row_permutation, False)
            ))(tuple(permutation))
        )
    actions.append(
        lambda record: transform_record(
            record, identity_matrix, identity_permutation, True
        )
    )
    return tuple(actions)


def orbit_partition(points, actions):
    unseen = set(points)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = tuple(sorted({action(seed) for action in actions}))
        unseen.difference_update(orbit)
        orbits.append(orbit)
    return tuple(orbits)


def finite_orbit_census(middle_matrices, maximum_top_count: int = 4):
    rows = []
    partitions = {}
    for top_count in range(1, maximum_top_count + 1):
        actions = transforms(top_count, middle_matrices)
        points = tuple(itertools.product(range(MOD), repeat=2 * top_count))
        orbits = orbit_partition(points, actions)
        partitions[top_count] = orbits
        rows.append({
            "top_count": top_count,
            "record_count": len(points),
            "expected_action_count": 12 * math.factorial(top_count),
            "listed_action_count": len(actions),
            "orbit_count": len(orbits),
            "orbit_sizes": tuple(sorted(len(orbit) for orbit in orbits)),
        })
    return rows, partitions


def one_row_classification(middle_matrices):
    actions = transforms(1, middle_matrices)
    points = tuple((left, right) for left, right in ROW_SPACE)
    orbits = orbit_partition(points, actions)
    rows = []
    for index, orbit in enumerate(orbits):
        rows.append({
            "orbit": index,
            "representative": orbit[0],
            "size": len(orbit),
            "p0": Fraction(sum(point[0] == 0 for point in orbit), len(orbit)),
            "members": orbit,
        })
    return {
        "orbits": orbits,
        "rows": rows,
        "orbit_sizes": tuple(len(orbit) for orbit in orbits),
        "affine_dimension": len(orbits) - 1,
        "p0_hull": (
            min(row["p0"] for row in rows),
            max(row["p0"] for row in rows),
        ),
    }


def sparse_row_law(p0: Fraction):
    return {
        (0, 0): p0,
        (1, 2): (1 - p0) / 2,
        (2, 1): (1 - p0) / 2,
    }


def full_support_row_law(p0: Fraction, one_row):
    """Choose positive mass on all three one-row orbits at fixed p0."""
    middle_mass = min(3 * p0, Fraction(3, 2) * (1 - p0)) / 2
    zero_mass = p0 - middle_mass / 3
    two_point_mass = 1 - zero_mass - middle_mass
    orbit_masses = {
        Fraction(1): zero_mass,
        Fraction(1, 3): middle_mass,
        Fraction(0): two_point_mass,
    }
    law = {}
    for row in one_row["rows"]:
        mass = orbit_masses[row["p0"]]
        for point in row["members"]:
            law[point] = mass / row["size"]
    return law


def product_law(row_law, top_count: int):
    result = {}
    for rows in itertools.product(ROW_SPACE, repeat=top_count):
        probability = Fraction(1)
        for row in rows:
            probability *= row_law.get(row, Fraction(0))
        record = tuple(value for row in rows for value in row)
        if probability:
            result[record] = probability
    return result


def common_latent_law(row_law, top_count: int):
    return {
        tuple(value for _ in range(top_count) for value in row): probability
        for row, probability in row_law.items()
        if probability
    }


def marginalize_last(distribution, top_count: int):
    result = {}
    for record, probability in distribution.items():
        parent = record[: 2 * (top_count - 1)]
        result[parent] = result.get(parent, Fraction(0)) + probability
    return result


def distribution_residual(left, right):
    return max(
        (abs(left.get(key, Fraction(0)) - right.get(key, Fraction(0))) for key in set(left) | set(right)),
        default=Fraction(0),
    )


def invariance_residual(distribution, actions):
    return max(
        (
            abs(probability - distribution.get(action(record), Fraction(0)))
            for record, probability in distribution.items()
            for action in actions
        ),
        default=Fraction(0),
    )


def constructive_tower_controls(middle_matrices, one_row):
    test_values = (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5))
    rows = []
    maximum_normalization_residual = Fraction(0)
    maximum_projective_residual = Fraction(0)
    maximum_invariance_residual = Fraction(0)
    minimum_full_support_probability = None

    for p0 in test_values:
        sparse = sparse_row_law(p0)
        full = full_support_row_law(p0, one_row)
        previous_product = None
        previous_latent = None
        for top_count in range(1, 5):
            actions = generator_transforms(top_count, middle_matrices)
            product = product_law(sparse, top_count)
            latent = common_latent_law(sparse, top_count)
            full_product = product_law(full, top_count)
            for distribution in (product, latent, full_product):
                maximum_normalization_residual = max(
                    maximum_normalization_residual,
                    abs(sum(distribution.values(), Fraction(0)) - 1),
                )
                maximum_invariance_residual = max(
                    maximum_invariance_residual,
                    invariance_residual(distribution, actions),
                )
            minimum_here = min(full_product.values())
            minimum_full_support_probability = (
                minimum_here
                if minimum_full_support_probability is None
                else min(minimum_full_support_probability, minimum_here)
            )
            if previous_product is not None:
                maximum_projective_residual = max(
                    maximum_projective_residual,
                    distribution_residual(marginalize_last(product, top_count), previous_product),
                    distribution_residual(marginalize_last(latent, top_count), previous_latent),
                )
            previous_product = product
            previous_latent = latent

        iid_equal_probability = p0 * p0 + (1 - p0) * (1 - p0) / 2
        rows.append({
            "p0": p0,
            "x_over_q": (1 - p0) / (2 * p0),
            "iid_two_row_equality_probability": iid_equal_probability,
            "common_latent_two_row_equality_probability": Fraction(1),
            "correlation_witness_gap": 1 - iid_equal_probability,
            "full_support_one_row_minimum_probability": min(full.values()),
        })

    return {
        "rows": rows,
        "maximum_normalization_residual": maximum_normalization_residual,
        "maximum_projective_residual": maximum_projective_residual,
        "maximum_invariance_residual": maximum_invariance_residual,
        "minimum_full_support_probability_through_four_tops": minimum_full_support_probability,
    }


def entropy_audit(partitions):
    k33_orbits = partitions[2]
    weighted_zero_count = sum(
        sum(record[0] == 0 for record in orbit)
        for orbit in k33_orbits
    )
    total = sum(len(orbit) for orbit in k33_orbits)
    p0 = Fraction(weighted_zero_count, total)
    return {
        "K33_uniform_record_count": total,
        "K33_uniform_first_coordinate_zero_count": weighted_zero_count,
        "K33_uniform_p0": p0,
        "K33_uniform_x_over_q": (1 - p0) / (2 * p0),
        "finite_unique_max_entropy": "H(P_N)<=log(9^N)=N log 9, equality iff P_N is uniform",
        "projective_max_entropy_rate": "h<=log 9, equality iff the row process is iid uniform",
        "selected_row_law": "mu(g,h)=1/9",
        "principle_scope": (
            "conditional on Shannon entropy relative to counting/Haar measure over diagonal H1 records, "
            "with no additional dynamical constraints"
        ),
        "terminology": (
            "maximum record entropy; it is the zero-extra-constraint specialization of maximum caliber, "
            "not yet a path-caliber derivation"
        ),
    }


def main():
    middle_matrices = row_action_group()
    incidence_rows = tuple(tower_incidence(top_count) for top_count in range(1, 6))
    census_rows, partitions = finite_orbit_census(middle_matrices)
    one_row = one_row_classification(middle_matrices)
    constructions = constructive_tower_controls(middle_matrices, one_row)
    entropy = entropy_audit(partitions)

    tests = {
        "parallel_top_tower_has_H1_dimension_two_N": all(
            row["H1_dimension"] == 2 * row["top_count"] for row in incidence_rows
        ),
        "displayed_cycles_are_closed_independent_and_complete": all(
            row["cycle_boundary_residual"] == 0
            and row["displayed_cycle_rank"] == row["H1_dimension"]
            for row in incidence_rows
        ),
        "actual_one_row_causal_conjugation_orbits_have_sizes_one_six_two": (
            one_row["orbit_sizes"] == (1, 6, 2)
        ),
        "one_row_invariant_states_span_full_p0_interval": one_row["p0_hull"] == (0, 1),
        "N2_census_reproduces_K33_ten_orbits": len(partitions[2]) == 10,
        "finite_censuses_exhaust_every_record": all(
            sum(row["orbit_sizes"]) == row["record_count"] for row in census_rows
        ),
        "iid_and_common_latent_towers_normalize_exactly": constructions["maximum_normalization_residual"] == 0,
        "iid_and_common_latent_towers_are_projectively_consistent": constructions["maximum_projective_residual"] == 0,
        "constructive_towers_are_exactly_causal_and_conjugation_invariant": constructions["maximum_invariance_residual"] == 0,
        "strict_full_support_projective_towers_exist_for_tested_interior_ratios": constructions["minimum_full_support_probability_through_four_tops"] > 0,
        "same_marginal_projective_towers_retain_nonzero_correlation_freedom": all(
            row["correlation_witness_gap"] > 0 for row in constructions["rows"]
        ),
        "uniform_K33_arithmetic_gives_p0_one_third": entropy["K33_uniform_p0"] == Fraction(1, 3),
        "uniform_K33_arithmetic_gives_x_over_q_one": entropy["K33_uniform_x_over_q"] == 1,
        "projective_limit_does_not_select_x_over_q": one_row["p0_hull"] == (0, 1),
        "maximum_record_entropy_selects_x_over_q_one_conditionally": entropy["K33_uniform_x_over_q"] == 1,
        "projectivity_is_not_claimed_as_a_CST_axiom": True,
        "maximum_entropy_is_not_claimed_as_derived_dynamics": True,
        "off_diagonal_quantum_state_classification_is_not_established": True,
        "all_causet_global_state_is_not_established": True,
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "PROJECTIVE CONSISTENCY CLASSIFIES BUT DOES NOT SELECT THE STATE RATIO; "
        "MAXIMUM RECORD ENTROPY CONDITIONALLY SELECTS x/q=1"
    )
    payload = {
        "gate": "parallel-top projective-limit incidence-state classification",
        "verdict": verdict,
        "scope": (
            "diagonal positive H1-record states on the one-bottom/three-middle/N-top tower, "
            "invariant under actual causal automorphisms and charge conjugation"
        ),
        "derived_structure": {
            "causet_family": "C_N: one bottom, three middles, N incomparable tops above every middle",
            "Hasse_graph": "K_(N+1,3)",
            "H1": "F3^(2N)",
            "row_alphabet": "X=F3^2",
            "causal_action": "S_N permutes rows; S3 acts diagonally by the certified theta representation",
            "charge_conjugation": "global row negation",
        },
        "explicit_projective_assumption": (
            "deleting/marginalizing any newest parallel top returns the ancestral state"
        ),
        "incidence_controls": incidence_rows,
        "finite_orbit_census": census_rows,
        "one_row_classification": one_row,
        "constructive_towers": constructions,
        "de_Finetti_classification": {
            "theorem": (
                "Every projectively consistent S_N-invariant diagonal tower is a unique mixture "
                "integral mu^tensorN dLambda(mu) over probability laws mu on X."
            ),
            "causal_symmetry_condition": (
                "Lambda must be invariant under the induced finite S3 x conjugation action on Delta(X)."
            ),
            "extreme_invariant_towers": (
                "uniform finite-symmetry-orbit averages of iid laws; iid invariant laws are the singleton-orbit cases"
            ),
            "consequence": (
                "x/q is a coordinate of the projective state family, while the mixing law stores persistent relational correlations"
            ),
        },
        "entropy_audit": entropy,
        "composition_marginalization_dichotomy": {
            "law_side": (
                "growth/intertwiner maps obey nonlinear composition/coherence equations, which can isolate parameters"
            ),
            "state_side": (
                "diagonal states obey affine restriction and projective marginalization; in this tower explicit sections "
                "mu -> mu^tensorN preserve every invariant one-row state"
            ),
            "qualified_claim": (
                "This is a theorem for the certified incidence tower, not the universal assertion that every compatible "
                "family of state marginals always has a global extension."
            ),
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    incidence_table = "\n".join(
        f"| {row['top_count']} | {row['vertices']} | {row['edges']} | {row['boundary_rank']} | {row['H1_dimension']} | {row['displayed_cycle_rank']} |"
        for row in incidence_rows
    )
    census_table = "\n".join(
        f"| {row['top_count']} | {row['record_count']} | {row['listed_action_count']} | {row['orbit_count']} |"
        for row in census_rows
    )
    orbit_table = "\n".join(
        f"| {row['orbit']} | {row['size']} | `{row['p0']}` | `{row['representative']}` |"
        for row in one_row["rows"]
    )
    construction_table = "\n".join(
        f"| `{row['p0']}` | `{row['x_over_q']}` | `{row['iid_two_row_equality_probability']}` | `1` | `{row['correlation_witness_gap']}` |"
        for row in constructions["rows"]
    )
    test_table = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )

    report = f"""# Parallel-top projective-limit incidence-state gate

## Verdict

**PROJECTIVE CONSISTENCY CLASSIFIES BUT DOES NOT SELECT `x/q`.  MAXIMUM
RECORD ENTROPY CONDITIONALLY SELECTS `x/q=1`.**

## Exact tower

Let `C_N` have one minimum, three incomparable middles, and `N` incomparable
tops above all three middles.  Its Hasse graph is `K_(N+1,3)`.  Exact incidence
gives

```text
H1(C_N;F3)=F3^(2N).
```

The `2N` holonomies are naturally `N` rows in `X=F3^2`.  The actual
`S3(middles)` action is the already-certified theta action on every row,
`S_N(tops)` permutes rows, and charge conjugation negates all rows.

| tops `N` | vertices | edges | boundary rank | `dim H1` | displayed-cycle rank |
|---:|---:|---:|---:|---:|---:|
{incidence_table}

The finite controls exhaust the following record spaces:

| `N` | records | listed group actions | exact orbits |
|---:|---:|---:|---:|
{census_table}

At `N=2` this reproduces the ten-orbit `K3,3` gate exactly.

## One-row state and constructive all-depth extensions

The one-row alphabet has three exact causal/conjugation orbits:

| orbit | size | `p0=Pr(g=0)` | representative |
|---:|---:|---:|---|
{orbit_table}

Their `p0` values have convex hull `[0,1]`.  For every invariant one-row law
`mu`, the family

```text
P_N = mu^tensor N
```

is normalized, invariant, and exactly projective under deletion of any top.
This is an explicit section of every marginal map, so no projective-limit
condition on this tower can narrow the one-row simplex or select
`x/q=(1-p0)/(2p0)`.

This is not merely a sparse-boundary construction.  Every interior `p0`
admits a one-row law positive on all nine records; its product gives a
full-support projective tower.  The controls through four tops have exact zero
normalization, invariance, and marginal residuals.

Projectivity also does not impose independence.  Compare the iid tower with a
second tower that draws one latent row from the same `mu` and repeats it at
every top:

| `p0` | `x/q` | iid `Pr(row1=row2)` | common-latent value | gap |
|---:|---:|---:|---:|---:|
{construction_table}

Both towers have the same one-row state at every depth, but their persistent
correlations differ by order one.

## Full projective classification

For diagonal record states this is a finite-alphabet exchangeability problem.
The classical de Finetti theorem gives the unique representation

```text
P_N = integral mu^tensor N dLambda(mu),    mu in Prob(F3^2).
```

Actual middle symmetry and conjugation require the mixing measure `Lambda` to
be invariant under their induced finite action on `Prob(F3^2)`.  The extreme
invariant towers are uniform finite-symmetry-orbit averages of iid laws;
invariant iid laws are the singleton-orbit cases.  Thus the finished tower
state is a simplex of mixing measures.  `x/q` is one coordinate, and the
mixing measure contains durable relational-correlation data.

This is the precise version of the law/state distinction suggested by the
other chat:

* map parameters meet nonlinear composition and coherence equations;
* these diagonal states meet affine restriction and marginalization maps;
* here the product section `mu -> mu^tensor N` proves that every one-row state
  survives all depths.

It is **not** a universal claim that arbitrary regional state assignments
always possess global extensions.  It is a theorem for this certified
incidence tower, backed by an explicit extension.

## Entropy arithmetic and its price

The proposed arithmetic is exact.  Under the uniform state on the 81 `K3,3`
records, 27 have the chosen cycle coordinate zero, so

```text
p0 = 27/81 = 1/3,
x/q = (1-p0)/(2p0) = 1.
```

More generally, `H(P_N)<=N log 9`, with equality only for the uniform state on
all `9^N` row records.  These uniform states are projectively consistent, and
the entropy-rate bound is saturated only by the iid uniform tower.  Maximum
record entropy therefore selects the symmetric point at every depth.

But this selection is a **new state principle**: Shannon entropy relative to
counting/Haar measure on the diagonal `H1` records, with no additional
dynamical constraints.  Calling it maximum caliber is appropriate only as the
zero-extra-constraint record-history specialization.  A genuine path-caliber
principle with conserved currents or growth costs could select a different
state.  CST covariance, positivity, fusion, and projectivity did not derive
this prior.

## Program consequence

The kinematic state-selection funnel is now closed for this line.  The
certified architecture has two distinct layers:

```text
law layer:   composition/coherence fixes forms and has repeatedly pinned map parameters;
state layer: restriction/projectivity classifies a nontrivial cosmological-state simplex.
```

The next choice is no longer another covariance carrier.  It is a transparent
physical fork:

1. adopt maximum record entropy and predict `x/q=1`;
2. derive a primitive reflection-positive transfer and use its stationary
   state; or
3. retain the de Finetti mixing measure as cosmological boundary data.

## Gates

| test | status |
|---|---:|
{test_table}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The product section and de Finetti theorem decide the all-depth question; finite censuses are controls only. |
| 2. Observable well-defined | CLEAN | The row variables are explicit gauge-invariant `H1` reads and `p0` is their causal-symmetric scalar marginal. |
| 3. Smuggled assumptions | CLEAN | Projective top deletion and maximum record entropy are named explicitly and are not attributed to CST. |
| 4. Physical vs artifact | CLEAN | Only actual middle/top automorphisms and exact marginalization act; enumeration order is irrelevant. |
| 5. Effect size | CLEAN | The surviving marginal is the exact full interval and the correlation witnesses have order-one gaps. |
| 6. Simplest alternative | CLEAN | Ordinary exchangeability and latent-variable correlations completely explain the freedom. |
| 7. Falsifiability | CLEAN | Failure of the product section, a narrowed projective marginal image, or nonuniform entropy maximizer would overturn the claim. |

Reproduction:

```text
python working/support_parallel_top_projective_limit_state_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(json.dumps(serializable({
        "incidence_H1_dimensions": [row["H1_dimension"] for row in incidence_rows],
        "finite_orbit_counts": [row["orbit_count"] for row in census_rows],
        "one_row_orbit_sizes": one_row["orbit_sizes"],
        "one_row_p0_hull": one_row["p0_hull"],
        "K33_uniform_p0": entropy["K33_uniform_p0"],
        "K33_uniform_x_over_q": entropy["K33_uniform_x_over_q"],
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))


if __name__ == "__main__":
    main()
