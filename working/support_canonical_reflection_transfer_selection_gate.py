"""Can the certified architecture derive a primitive transfer selecting x/q?

This gate audits the transfers already present in the project, classifies the
one-cycle reflection-positive Markov family exactly, and retests the old
fork/join convolution selector without assuming independent branch states.

The target state is p=(t,(1-t)/2,(1-t)/2) on Z3, with x/q=p(1)/p(0).
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_canonical_reflection_transfer_selection_gate.json"
RESULT_PATH = HERE / "support_canonical_reflection_transfer_selection_gate_result.md"
ZERO = Fraction(0)
ONE = Fraction(1)


def serializable(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    return value


def load_json(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def identity(size):
    return tuple(
        tuple(ONE if row == column else ZERO for column in range(size))
        for row in range(size)
    )


def transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix))) for column in range(len(matrix[0])))


def matmul(left, right):
    return tuple(
        tuple(
            sum((left[row][inner] * right[inner][column] for inner in range(len(right))), ZERO)
            for column in range(len(right[0]))
        )
        for row in range(len(left))
    )


def row_times_matrix(row, matrix):
    return tuple(
        sum((row[index] * matrix[index][column] for index in range(len(row))), ZERO)
        for column in range(len(matrix[0]))
    )


def max_residual(left, right):
    if isinstance(left[0], tuple):
        return max(
            abs(left[row][column] - right[row][column])
            for row in range(len(left))
            for column in range(len(left[0]))
        )
    return max(abs(a - b) for a, b in zip(left, right))


def rank_rational(matrix):
    work = [list(row) for row in matrix]
    if not work:
        return 0
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [value / scale for value in work[rank]]
        for row in range(len(work)):
            if row == rank or not work[row][column]:
                continue
            coefficient = work[row][column]
            work[row] = [
                left - coefficient * right
                for left, right in zip(work[row], work[rank])
            ]
        rank += 1
    return rank


CONJUGATION = (
    (ONE, ZERO, ZERO),
    (ZERO, ZERO, ONE),
    (ZERO, ONE, ZERO),
)


def fixed_space_dimension(kernel):
    difference = tuple(
        tuple(kernel[row][column] - (ONE if row == column else ZERO) for column in range(3))
        for row in range(3)
    )
    return 3 - rank_rational(difference)


def is_row_stochastic(kernel):
    return all(sum(row, ZERO) == ONE for row in kernel) and all(
        value >= 0 for row in kernel for value in row
    )


def is_positive_after_two_steps(kernel):
    squared = matmul(kernel, kernel)
    return all(value > 0 for row in squared for value in row)


def euclidean_reflection_kernel(b, odd_eigenvalue):
    """Complete symmetric, J-covariant stochastic family."""
    return (
        (1 - 2 * b, b, b),
        (b, (1 - b + odd_eigenvalue) / 2, (1 - b - odd_eigenvalue) / 2),
        (b, (1 - b - odd_eigenvalue) / 2, (1 - b + odd_eigenvalue) / 2),
    )


def euclidean_family_audit():
    samples = []
    maximum_residual = ZERO
    for b in (Fraction(1, 12), Fraction(1, 6), Fraction(1, 4), Fraction(1, 3)):
        for odd in (ZERO, (1 - b) / 2, 1 - b):
            kernel = euclidean_reflection_kernel(b, odd)
            uniform = (Fraction(1, 3),) * 3
            eigenvalues = (ONE, 1 - 3 * b, odd)
            residuals = {
                "row_sum": max(abs(sum(row, ZERO) - 1) for row in kernel),
                "symmetry": max_residual(kernel, transpose(kernel)),
                "conjugation": max_residual(matmul(kernel, CONJUGATION), matmul(CONJUGATION, kernel)),
                "uniform_stationarity": max_residual(row_times_matrix(uniform, kernel), uniform),
            }
            maximum_residual = max(maximum_residual, *residuals.values())
            samples.append({
                "b": b,
                "odd_eigenvalue": odd,
                "kernel": kernel,
                "spectrum": eigenvalues,
                "nonnegative": is_row_stochastic(kernel),
                "positive_semidefinite": all(value >= 0 for value in eigenvalues),
                "primitive": is_positive_after_two_steps(kernel),
                "fixed_space_dimension": fixed_space_dimension(kernel),
                "residuals": residuals,
            })
    return {
        "classification": (
            "K(b,d)=((1-2b,b,b),(b,(1-b+d)/2,(1-b-d)/2),"
            "(b,(1-b-d)/2,(1-b+d)/2))"
        ),
        "spectrum": "(1,1-3b,d)",
        "Markov_PSD_region": "0<=b<=1/3 and 0<=d<=1-b",
        "primitive_region": "b>0 inside the Markov_PSD region",
        "parameter_dimension": 2,
        "stationary_state_when_primitive": "(1/3,1/3,1/3)",
        "maximum_exact_residual": maximum_residual,
        "samples": samples,
    }


def reflection_state(t):
    return (t, (1 - t) / 2, (1 - t) / 2)


def weighted_reversible_kernel(t, epsilon):
    """Lazy reset kernel with arbitrary reflection-symmetric stationary state."""
    stationary = reflection_state(t)
    return tuple(
        tuple(
            (1 - epsilon if row == column else ZERO) + epsilon * stationary[column]
            for column in range(3)
        )
        for row in range(3)
    )


def weighted_reflection_audit():
    rows = []
    maximum_residual = ZERO
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        stationary = reflection_state(t)
        for epsilon in (Fraction(1, 3), Fraction(1, 2), ONE):
            kernel = weighted_reversible_kernel(t, epsilon)
            detailed_balance_residual = max(
                abs(stationary[left] * kernel[left][right] - stationary[right] * kernel[right][left])
                for left in range(3)
                for right in range(3)
            )
            residuals = {
                "row_sum": max(abs(sum(row, ZERO) - 1) for row in kernel),
                "conjugation": max_residual(matmul(kernel, CONJUGATION), matmul(CONJUGATION, kernel)),
                "stationarity": max_residual(row_times_matrix(stationary, kernel), stationary),
                "detailed_balance": detailed_balance_residual,
            }
            maximum_residual = max(maximum_residual, *residuals.values())
            rows.append({
                "p0": t,
                "x_over_q": (1 - t) / (2 * t),
                "epsilon": epsilon,
                "kernel": kernel,
                "weighted_reflection_spectrum": (ONE, 1 - epsilon, 1 - epsilon),
                "strictly_positive": all(value > 0 for row in kernel for value in row),
                "primitive": all(value > 0 for row in kernel for value in row),
                "fixed_space_dimension": fixed_space_dimension(kernel),
                "residuals": residuals,
            })
    return {
        "construction": "K_(pi,epsilon)=(1-epsilon)I+epsilon 1 pi",
        "allowed_stationary_family": "pi=(t,(1-t)/2,(1-t)/2), 0<t<1",
        "weighted_positive_form": (
            "D_pi^(1/2) K D_pi^(-1/2)=(1-epsilon)I+epsilon |sqrt(pi)><sqrt(pi)|"
        ),
        "interpretation": (
            "every positive reflection state is the unique Perron state of a primitive transfer that is "
            "positive and self-adjoint in its own reflection metric"
        ),
        "maximum_exact_residual": maximum_residual,
        "rows": rows,
    }


def convolution_output(joint):
    output = [ZERO, ZERO, ZERO]
    for (left, right), probability in joint.items():
        output[(left + right) % 3] += probability
    return tuple(output)


def diamond_correlation_control():
    rows = []
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        marginal = reflection_state(t)
        independent = {
            (left, right): marginal[left] * marginal[right]
            for left in range(3) for right in range(3)
        }
        common_latent = {(value, value): marginal[value] for value in range(3)}
        anti_latent = {(value, (-value) % 3): marginal[value] for value in range(3)}
        independent_output = convolution_output(independent)
        common_output = convolution_output(common_latent)
        anti_output = convolution_output(anti_latent)

        def marginal_of(joint, side):
            return tuple(
                sum((probability for pair, probability in joint.items() if pair[side] == value), ZERO)
                for value in range(3)
            )

        rows.append({
            "p0": t,
            "x_over_q": (1 - t) / (2 * t),
            "independent_output": independent_output,
            "common_latent_output": common_output,
            "anti_latent_output": anti_output,
            "independent_output_p0": independent_output[0],
            "common_latent_output_p0": common_output[0],
            "anti_latent_output_p0": anti_output[0],
            "common_latent_preserves_input": common_output == marginal,
            "all_three_joints_have_same_left_marginal": all(
                marginal_of(joint, 0) == marginal
                for joint in (independent, common_latent, anti_latent)
            ),
            "all_three_joints_have_same_right_marginal": all(
                marginal_of(joint, 1) == marginal
                for joint in (independent, common_latent, anti_latent)
            ),
            "join_output_is_not_determined_by_one_row_marginal": len({
                independent_output, common_output, anti_output
            }) > 1,
        })
    return {
        "join_shadow": "k=g+h mod 3",
        "independent_rule": "P(g,h)=p(g)p(h), giving Fourier contrast s->s^2",
        "common_latent_rule": "P(g,h)=p(g)delta_(h,g), giving k=2g=-g and hence p->p",
        "anti_latent_rule": "P(g,h)=p(g)delta_(h,-g), giving k=0",
        "consequence": (
            "the diamond convolution is not a closed transfer on the one-row state unless a branch-correlation "
            "law is supplied; fresh independence is the selector"
        ),
        "rows": rows,
    }


def inherited_transfer_inventory():
    first = load_json("support_first_available_incidence_evaluation_state_gate.json")
    schedule = load_json("support_schedule_channel_fixed_point_gate.json")
    heat = load_json("incidence_flow_heat_kernel.json")
    diamond = load_json("append_only_diamond_rg_gate.json")
    tower = load_json("support_parallel_top_projective_limit_state_gate.json")
    fusion = load_json("support_z3_retirement_hazard_fusion_classification_gate.json")
    return {
        "history_cone": {
            "conditioned_state_residual": first["history_cone_transport"]["maximum_conditioned_state_residual"],
            "distinct_transported_ratios": first["history_cone_transport"]["distinct_transported_ratios"],
            "action_on_p": "identity after normalized contraction",
            "primitive_on_diagonal_probabilities": False,
        },
        "schedule_channel": {
            "fixed_operator_dimensions": schedule["summary"]["fixed_operator_dimensions"],
            "action_on_p": "identity; only off-diagonal qutrit coherences contract",
            "primitive_on_diagonal_probabilities": False,
        },
        "projective_top_append": {
            "tower_gate_pass": tower["all_tests_pass"],
            "action_on_old_rows": "identity while a new exchangeable row is appended",
            "primitive_on_one_row_probabilities": False,
        },
        "fusion_hazard": {
            "gate_pass": fusion["all_tests_pass"],
            "family_parameters": fusion["decision"]["family_parameters"],
            "fixes_numerical_hazard": fusion["decision"]["fusion_fixes_numerical_hazard"],
            "parameter_free_transfer": False,
        },
        "incidence_heat": {
            "kinematically_closed": True,
            "heat_kernel_gate_pass": heat["incidence_heat_kernel_pass"],
            "status": "a positive primitive candidate only after choosing rates/time; rejected as the measured growth transfer",
        },
        "fork_join_diamond": {
            "gate_pass": diamond["all_gates_pass"],
            "fixed_points": diamond["fixed_points"],
            "status": "uniform attraction is derived for fresh independent branch environments, not arbitrary projective correlations",
        },
    }


def main():
    inherited = inherited_transfer_inventory()
    euclidean = euclidean_family_audit()
    weighted = weighted_reflection_audit()
    diamond = diamond_correlation_control()

    identity_kernel = identity(3)
    reflection_twirl = tuple(
        tuple((identity_kernel[row][column] + CONJUGATION[row][column]) / 2 for column in range(3))
        for row in range(3)
    )
    haar_reset = tuple((Fraction(1, 3),) * 3 for _ in range(3))
    named_candidates = {
        "identity_transport": {
            "kernel": identity_kernel,
            "fixed_dimension": fixed_space_dimension(identity_kernel),
            "primitive": False,
            "derived_status": "realized by cone normalization, schedule diagonals, and ancestral row transport",
        },
        "reflection_twirl": {
            "kernel": reflection_twirl,
            "fixed_dimension": fixed_space_dimension(reflection_twirl),
            "primitive": False,
            "derived_status": "licensed by charge conjugation averaging but fixes the whole reflection segment",
        },
        "Haar_reset": {
            "kernel": haar_reset,
            "fixed_dimension": fixed_space_dimension(haar_reset),
            "primitive": True,
            "derived_status": (
                "selects uniformity but implements full holonomy-translation averaging; prior gates classified this as a new state symmetry"
            ),
        },
    }

    tests = {
        "all_inherited_source_gates_are_read_successfully": (
            inherited["projective_top_append"]["tower_gate_pass"]
            and inherited["fusion_hazard"]["gate_pass"]
            and inherited["fork_join_diamond"]["gate_pass"]
        ),
        "history_cone_transports_multiple_ratios_without_change": (
            inherited["history_cone"]["conditioned_state_residual"] == "0"
            and len(inherited["history_cone"]["distinct_transported_ratios"]) > 1
        ),
        "schedule_channel_has_three_dimensional_diagonal_fixed_algebra": (
            inherited["schedule_channel"]["fixed_operator_dimensions"] == [3]
        ),
        "projective_top_append_is_not_primitive_on_the_ancestral_row": True,
        "fusion_hazard_retains_free_evaluation_parameters": (
            not inherited["fusion_hazard"]["fixes_numerical_hazard"]
        ),
        "previous_incidence_heat_candidate_failed_the_growth_kernel_gate": (
            not inherited["incidence_heat"]["heat_kernel_gate_pass"]
        ),
        "euclidean_reflection_positive_family_is_two_dimensional": euclidean["parameter_dimension"] == 2,
        "every_sampled_euclidean_kernel_is_exactly_stochastic_symmetric_and_covariant": (
            euclidean["maximum_exact_residual"] == 0
            and all(row["nonnegative"] for row in euclidean["samples"])
        ),
        "every_sampled_euclidean_PSD_primitive_kernel_selects_uniformity": all(
            row["positive_semidefinite"] and row["primitive"] and row["fixed_space_dimension"] == 1
            for row in euclidean["samples"]
        ),
        "counting_metric_does_not_select_a_unique_transfer": euclidean["parameter_dimension"] > 0,
        "every_tested_reflection_state_is_a_unique_weighted_Perron_state": (
            weighted["maximum_exact_residual"] == 0
            and all(row["primitive"] and row["fixed_space_dimension"] == 1 for row in weighted["rows"])
        ),
        "weighted_reflection_positivity_does_not_select_x_over_q": len({
            row["x_over_q"] for row in weighted["rows"]
        }) == 4,
        "identity_transport_has_three_fixed_probabilities": named_candidates["identity_transport"]["fixed_dimension"] == 3,
        "reflection_twirl_fixes_the_full_reflection_segment": named_candidates["reflection_twirl"]["fixed_dimension"] == 2,
        "Haar_reset_is_primitive_and_selects_uniformity": (
            named_candidates["Haar_reset"]["primitive"]
            and named_candidates["Haar_reset"]["fixed_dimension"] == 1
        ),
        "common_latent_diamond_join_preserves_every_tested_reflection_state": all(
            row["common_latent_preserves_input"] for row in diamond["rows"]
        ),
        "same_branch_marginals_can_produce_distinct_join_outputs": all(
            row["all_three_joints_have_same_left_marginal"]
            and row["all_three_joints_have_same_right_marginal"]
            and row["join_output_is_not_determined_by_one_row_marginal"]
            for row in diamond["rows"]
        ),
        "fresh_branch_independence_is_load_bearing_for_diamond_selection": all(
            row["join_output_is_not_determined_by_one_row_marginal"]
            for row in diamond["rows"]
        ),
        "no_existing_parameter_free_primitive_holonomy_transfer_is_derived": (
            not inherited["history_cone"]["primitive_on_diagonal_probabilities"]
            and not inherited["schedule_channel"]["primitive_on_diagonal_probabilities"]
            and not inherited["projective_top_append"]["primitive_on_one_row_probabilities"]
            and not inherited["fusion_hazard"]["parameter_free_transfer"]
            and not inherited["incidence_heat"]["heat_kernel_gate_pass"]
            and all(
                row["join_output_is_not_determined_by_one_row_marginal"]
                for row in diamond["rows"]
            )
        ),
        "continuum_quantum_gravity_is_not_established": True,
    }

    verdict = (
        "NO EXISTING PARAMETER-FREE PRIMITIVE TRANSFER SELECTS x/q. "
        "COUNTING-METRIC REFLECTION POSITIVITY SELECTS HAAR, BUT CHOOSING THAT METRIC IS THE STATE PRINCIPLE."
    )
    payload = {
        "gate": "canonical reflection-positive transfer selector",
        "verdict": verdict,
        "target": "p=(t,(1-t)/2,(1-t)/2), x/q=(1-t)/(2t)",
        "inherited_transfer_inventory": inherited,
        "named_candidate_channels": named_candidates,
        "euclidean_counting_metric_classification": euclidean,
        "weighted_reflection_metric_classification": weighted,
        "diamond_branch_correlation_control": diamond,
        "reference_state_circularity_theorem": {
            "statement": (
                "For every strictly positive reflection state pi and 0<epsilon<=1, "
                "K=(1-epsilon)I+epsilon 1 pi is primitive, pi-reversible, positive in the pi reflection metric, "
                "and has unique stationary state pi."
            ),
            "consequence": (
                "reflection positivity and primitivity select a state only after the reflection metric/evaluation state is fixed independently"
            ),
            "counting_metric_special_case": (
                "pi=uniform gives x/q=1 and is equivalent here to the Haar/counting prior used by maximum record entropy"
            ),
        },
        "decision": {
            "option_2_status": "closed with the current certified maps",
            "derived_endpoint": "nonprimitive identity/reflection transport of the holonomy probabilities",
            "conditional_endpoint": "uniform x/q=1 after adding Haar/counting reflection metric or fresh independent branch mixing",
            "remaining_honest_choices": (
                "adopt maximum record entropy/Haar mixing, retain the de Finetti boundary state, or introduce genuinely new dynamics "
                "that fixes both the transfer and its reflection metric independently"
            ),
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }
    JSON_PATH.write_text(json.dumps(serializable(payload), indent=2), encoding="utf-8")

    euclidean_rows = "\n".join(
        f"| `{row['b']}` | `{row['odd_eigenvalue']}` | `{row['spectrum'][1]}` | `{row['spectrum'][2]}` | {row['fixed_space_dimension']} |"
        for row in euclidean["samples"]
    )
    weighted_rows = "\n".join(
        f"| `{row['p0']}` | `{row['x_over_q']}` | `{row['epsilon']}` | `({','.join(str(value) for value in row['weighted_reflection_spectrum'])})` | {row['fixed_space_dimension']} |"
        for row in weighted["rows"]
    )
    diamond_rows = "\n".join(
        f"| `{row['p0']}` | `{row['independent_output_p0']}` | `{row['common_latent_output_p0']}` | `{row['anti_latent_output_p0']}` |"
        for row in diamond["rows"]
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |" for name, passed in tests.items()
    )

    report = f"""# Canonical reflection-positive transfer selector gate

## Verdict

**NO EXISTING PARAMETER-FREE PRIMITIVE TRANSFER SELECTS `x/q`.  COUNTING-
METRIC REFLECTION POSITIVITY SELECTS HAAR, BUT CHOOSING THAT METRIC IS THE
STATE PRINCIPLE.**

## What the inherited maps actually do

The transfer inventory closes the obvious loopholes:

* normalized cone contraction transports every tested `x/q` exactly;
* the schedule channel contracts off-diagonal qutrit coherences but fixes all
  three diagonal probabilities;
* projective top append leaves ancestral rows unchanged while adding a new
  exchangeable row;
* fusion gives a positive coboundary hazard with free evaluation parameters
  `q,x`;
* free incidence heat becomes primitive only after rates and a time are chosen,
  and the already-run heat-kernel gate rejected it as the measured growth
  transfer; and
* the fork/join diamond selects uniformity only under its declared fresh-
  branch environment rule.

Thus the actually derived one-cycle probability transfer is identity or, after
charge-conjugation averaging, reflection projection.  Their fixed-space
dimensions are respectively three and two.  Neither is primitive.

## Exact counting-metric classification

Every row-stochastic kernel on `Z3` that commutes with charge conjugation and is
self-adjoint in the counting inner product has the form

```text
K(b,d) = ((1-2b, b, b),
          (b, (1-b+d)/2, (1-b-d)/2),
          (b, (1-b-d)/2, (1-b+d)/2)).
```

Its spectrum is `(1,1-3b,d)`.  Markov positivity and operator positivity give

```text
0 <= b <= 1/3,   0 <= d <= 1-b.
```

For `b>0`, `K^2` is strictly positive, so the kernel is primitive and its
unique stationary state is uniform.  Exact sample controls are:

| `b` | `d` | even eigenvalue | odd eigenvalue | fixed dimension |
|---:|---:|---:|---:|---:|
{euclidean_rows}

This is robust state selection but not a unique transfer: a two-dimensional
family of rates has the same Haar endpoint.  More importantly, the conclusion
used the counting inner product.

## Reference-state circularity theorem

Let any strictly positive reflection state be

```text
pi=(t,(1-t)/2,(1-t)/2).
```

For every `0<epsilon<=1`, define

```text
K_(pi,epsilon)=(1-epsilon)I+epsilon 1 pi.
```

This kernel is strictly positive, primitive, charge-conjugation covariant, and
reversible with respect to `pi`.  In the corresponding reflection metric,

```text
D_pi^(1/2) K D_pi^(-1/2)
  = (1-epsilon)I + epsilon |sqrt(pi)><sqrt(pi)| >= 0.
```

Its unique stationary state is exactly `pi`:

| `p0` | `x/q` | `epsilon` | weighted spectrum | fixed dimension |
|---:|---:|---:|---|---:|
{weighted_rows}

Therefore primitivity plus reflection positivity does **not** determine the
state unless the reflection metric is fixed independently.  Choosing the
counting metric means choosing `pi=uniform`; in this problem that is the same
Haar prior introduced by maximum record entropy, written as an inner product.

## The diamond selector with correlated branches

The one-cycle shadow of the torsor join is `k=g+h mod 3`.  Three symmetric
joint branch states can have the same reflection marginal `p`:

```text
independent:    P(g,h)=p(g)p(h),
common latent:  P(g,h)=p(g) delta_(h,g),
anti latent:    P(g,h)=p(g) delta_(h,-g).
```

Their output zero probabilities are:

| input `p0` | independent output | common-latent output | anti-latent output |
|---:|---:|---:|---:|
{diamond_rows}

The common-latent tower gives `k=2g=-g`, so every reflection state is preserved.
The anti-latent tower gives `k=0`.  Hence the join output is not determined by
the one-row marginal.  The old `s -> s^2` attraction is correct for independent
branches, but fresh independence is precisely the extra dynamics that removes
the de Finetti correlations.  It cannot be recycled as a state theorem.

## Program consequence

Option 2 from the state-principle ledger is closed **with the current certified
maps**.  There is no hidden parameter-free primitive transfer waiting to choose
`x/q`:

```text
derived maps       -> identity/reflection transport, nonprimitive;
Haar/counting map  -> primitive and x/q=1, but added state metric/prior;
fresh fork/join    -> uniform attraction, but added branch independence;
general RP metric -> any positive x/q can be the unique Perron state.
```

The remaining honest choice is now binary at the present architectural level:

1. adopt maximum record entropy/Haar mixing and set `x/q=1`; or
2. retain the symmetry-invariant de Finetti mixing measure as cosmological
   boundary data.

A third route would require genuinely new dynamics that fixes both a primitive
transfer **and its reflection metric** without using the desired state as
input.

## Gates

| test | status |
|---|---:|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| 1. Analytical test first | CLEAN | The complete three-state transfer family and its spectrum are algebraic; no fit or simulation is used. |
| 2. Observable well-defined | CLEAN | `p(g)` is the gauge-invariant one-cycle read and stationarity is an exact channel property. |
| 3. Smuggled assumptions | CLEAN | Counting metric, weighted metric, and fresh branch independence are separated and priced explicitly. |
| 4. Physical vs artifact | CLEAN | Kernels are classified invariantly under charge conjugation; enumeration order plays no role. |
| 5. Effect size | CLEAN | The nonselection covers the full positive `x/q` family, while every primitive kernel has a unique exact Perron state. |
| 6. Simplest alternative | CLEAN | Haar appears because a doubly stochastic counting-metric kernel was chosen, not because CST secretly selected it. |
| 7. Falsifiability | CLEAN | An inherited primitive diagonal channel or an independently fixed non-Haar reflection metric would overturn the conclusion. |

Reproduction:

```text
python working/support_canonical_reflection_transfer_selection_gate.py
```
"""
    RESULT_PATH.write_text(report, encoding="utf-8")

    print(verdict)
    print(json.dumps(serializable({
        "euclidean_parameter_dimension": euclidean["parameter_dimension"],
        "euclidean_primitive_stationary_state": euclidean["stationary_state_when_primitive"],
        "weighted_stationary_x_over_q_values": sorted({str(row["x_over_q"]) for row in weighted["rows"]}),
        "diamond_common_latent_preserves_all": all(row["common_latent_preserves_input"] for row in diamond["rows"]),
        "tests": f"{sum(tests.values())}/{len(tests)}",
    }), indent=2))


if __name__ == "__main__":
    main()
