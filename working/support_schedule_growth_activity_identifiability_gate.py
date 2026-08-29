"""Can public CST growth determine long-run schedule-read activity?

The local complementarity theorem gives a conditional rate in terms of

    A_N = sum_n D_record,n^2.

This gate checks whether A_N is already a random variable of the present
decorated CSG history.  It is not.  The current construction supplies a CSG
transition law and normalized bridge instruments on manually declared
completed supports, but no rule assigning a bridge support, carrier state, or
publication event to every birth.

The non-identifiability is made constructive.  Two normalized quantum
extensions are attached to exactly the same public CSG transition law:

* an invariant bridge-dark completion, preserved by every schedule branch;
* a fresh coherent-support completion with a uniform information floor.

Their public causet marginals are identical, while the first has A_N=0 and
the second has A_N >= (2/9)N per effective read.  Thus an almost-sure
einselection claim requires an augmented growth law, not a larger simulation
of the undecorated CSG process.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import support_append_only_coloring_bell_gate as bell  # noqa: E402
import support_bounded_incidence_colored_effect_net_gate as colored  # noqa: E402
import support_coherent_schedule_pointer_gate as pointer  # noqa: E402
import support_quantum_exchangeable_phase_gate as quantum  # noqa: E402
import support_schedule_worst_case_contraction_gate as worst  # noqa: E402
import support_two_top_noncommutative_feedback_gate as two  # noqa: E402


TOL = 1.0e-9
JSON_PATH = HERE / "support_schedule_growth_activity_identifiability_gate.json"
RESULT_PATH = HERE / "support_schedule_growth_activity_identifiability_gate_result.md"


def max_abs(value):
    array = np.asarray(value)
    return float(np.max(np.abs(array))) if array.size else 0.0


def serializable(value):
    if isinstance(value, dict):
        return {str(key): serializable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [serializable(item) for item in value]
    if isinstance(value, np.ndarray):
        return serializable(value.tolist())
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, complex):
        return [float(value.real), float(value.imag)]
    return value


def csg_raw_subset_distribution(stage, s, u2, u3):
    """One exact positive CSG raw-subset transition distribution.

    A subset B of the existing events has weight t_|B|.  Taking its down-set
    gives the usual CSG precursor law; retaining B here avoids conflating
    distinct raw subsets while preserving exact normalization.
    """
    couplings = []
    for k in range(stage + 1):
        log_t = (
            k * math.log(s)
            - u2 * k * (k - 1) / 2.0
            - u3 * k * (k - 1) * (k - 2) / 6.0
        )
        couplings.append(math.exp(log_t))
    weights = np.asarray([
        couplings[subset.bit_count()] for subset in range(1 << stage)
    ])
    return weights / np.sum(weights)


def record_distribution(state, effects):
    return np.asarray([
        float(np.real(np.trace(state @ effects[outcome])))
        for outcome in effects
    ])


def lueders_channel(state, effects):
    return sum(
        root @ state @ root
        for root in (pointer.positive_sqrt(effect) for effect in effects.values())
    )


def invariant_dark_state(observables):
    dimension = observables[0].shape[0]
    sites = round(math.log(dimension, 3))
    invariant, projector_residual = worst.invariant_basis(sites)
    kernel_form = sum(observable.conj().T @ observable for observable in observables)
    compressed = invariant.conj().T @ kernel_form @ invariant
    values, vectors = np.linalg.eigh((compressed + compressed.conj().T) / 2.0)
    witness = invariant @ vectors[:, 0]
    witness /= np.linalg.norm(witness)
    return (
        np.outer(witness, witness.conj()),
        witness,
        float(values[0]),
        projector_residual,
    )


def completion_audit(context, observables, colors, csg_distribution):
    branches = {
        label: bell.branch_effects(observables, colors, 3, label)
        for label in range(3)
    }
    identity = np.eye(observables[0].shape[0], dtype=complex)
    normalization_residual = max(
        max_abs(sum(effects.values()) - identity)
        for effects in branches.values()
    )

    dark_state, dark_vector, dark_kernel_value, projector_residual = (
        invariant_dark_state(observables)
    )
    coherent_vector = np.ones(observables[0].shape[0], dtype=complex)
    coherent_vector /= np.linalg.norm(coherent_vector)
    active_state = np.outer(coherent_vector, coherent_vector.conj())

    state_rows = []
    distributions = {}
    for state_name, state in (
        ("invariant_bridge_dark", dark_state),
        ("fresh_coherent_support", active_state),
    ):
        by_schedule = {
            label: record_distribution(state, effects)
            for label, effects in branches.items()
        }
        distributions[state_name] = by_schedule
        pair_rows = []
        for left, right in itertools.combinations(range(3), 2):
            distance = 0.5 * np.sum(np.abs(
                by_schedule[left] - by_schedule[right]
            ))
            pair_rows.append({
                "schedule_pair": (left, right),
                "record_distinguishability_D": float(distance),
                "activity_D_squared": float(distance * distance),
            })

        marginal_residual = 0.0
        for record_probability in by_schedule.values():
            joint = np.outer(csg_distribution, record_probability)
            marginal_residual = max(
                marginal_residual,
                max_abs(np.sum(joint, axis=1) - csg_distribution),
            )

        state_rows.append({
            "state": state_name,
            "pair_rows": pair_rows,
            "minimum_D": min(row["record_distinguishability_D"] for row in pair_rows),
            "maximum_D": max(row["record_distinguishability_D"] for row in pair_rows),
            "maximum_CSG_marginal_residual": marginal_residual,
        })

    dark_instrument_residual = max(
        pointer.trace_distance(dark_state, lueders_channel(dark_state, effects))
        for effects in branches.values()
    )
    dark_bridge_norm = max(
        float(np.linalg.norm(observable @ dark_vector))
        for observable in observables
    )
    dark_row, active_row = state_rows
    return {
        "context": context,
        "sites": round(math.log(observables[0].shape[0], 3)),
        "instrument_normalization_residual": normalization_residual,
        "invariant_projector_residual": projector_residual,
        "dark_kernel_minimum": dark_kernel_value,
        "dark_bridge_norm": dark_bridge_norm,
        "dark_Lueders_invariance_trace_distance": dark_instrument_residual,
        "completions": state_rows,
        "dark_maximum_D": dark_row["maximum_D"],
        "active_minimum_D": active_row["minimum_D"],
        "active_minimum_D_squared": active_row["minimum_D"] ** 2,
    }


def markdown(payload):
    summary = payload["summary"]
    inventory_rows = "\n".join(
        f"| {row['ingredient']} | {row['status']} | {row['evidence']} |"
        for row in payload["interface_inventory"]
    )
    context_rows = "\n".join(
        "| {context} | {dark_maximum_D:.3e} | {active_minimum_D:.9f} | "
        "{active_minimum_D_squared:.9f} | {dark_Lueders_invariance_trace_distance:.3e} |".format(**row)
        for row in payload["context_rows"]
    )
    activity_rows = "\n".join(
        f"| {row['effective_reads']} | {row['dark_A_N']:.6f} | "
        f"{row['active_A_N_lower_bound']:.6f} | "
        f"{row['active_visibility_upper_bound']:.3e} |"
        for row in payload["activity_comparison"]
    )
    test_rows = "\n".join(
        f"| {name} | {'PASS' if passed else 'FAIL'} |"
        for name, passed in payload["tests"].items()
    )
    return f"""# Schedule activity under genuine CST growth: identifiability gate

## Verdict

**DYNAMICAL IDENTIFIABILITY FAIL / CONSTRUCTIVE TWO-COMPLETION PASS.**

The present public CST law does not determine

```text
A_N = sum_n D_record,n^2.
```

This is not a failure of the complementarity theorem.  It is a precise gap
between the theorem and the growth model: the existing CSG process evolves a
causet (and, in decorated variants, its ledger), while the colored bridge
code acts on a manually declared completed path or star with a separately
chosen 81-dimensional quantum state.  No frozen rule currently says which
birth closes such a read, which support is used, or how its carrier state is
prepared and transported.

## Constructive non-identifiability

Two normalized extensions were attached to the **same** exact positive CSG
raw-subset transition distribution at stage
`{payload['public_CSG_control']['stage']}`.  Summing every quantum record
returns that CSG distribution with maximum residual
`{summary['maximum_public_CSG_marginal_residual']:.3e}` in both extensions.

| support | dark max D | active min D | active min D^2 | dark state-update distance |
|---|---:|---:|---:|---:|
{context_rows}

The dark completion uses an `S3`-invariant vector in the joint kernel of all
bridge observables.  Every colored Lüders branch preserves it, so it is a
genuine dynamically closed completion rather than a state reinserted after
each read.  It has `D=0` and `A_N=0` forever.

The active comparison attaches a fresh coherent four-qutrit support at each
effective closure.  Every schedule pair then has

```text
D >= sqrt(2)/3,
D^2 >= 2/9.
```

Therefore the already-proved complementarity bound gives

```text
|V_N| <= exp(-A_N/2) <= exp(-N/9).
```

| effective reads N | dark A_N | active A_N lower bound | active |V_N| upper bound |
|---:|---:|---:|---:|
{activity_rows}

The two extensions agree on every public causet probability and disagree on
the asymptotic pointer fate.  Consequently no larger simulation of the
present CSG marginal can decide whether bridge activity recurs almost surely.

## Missing interface, exactly

| ingredient | status | evidence |
|---|---|---|
{inventory_rows}

The first three ingredients establish a consistent local instrument family.
The last three have frozen abstract or instrument-specific predecessors, but
their colored-bridge instantiation and composition theorem are still missing.
In particular, a birth index must not be used as a surrogate clock and a fresh
coherent state must not be silently installed as if it were derived.

## What this changes

The honest conditional theorem remains:

```text
if A_N diverges along a history, schedule coherence vanishes along that history.
```

What we cannot yet say is that `A_N` diverges almost surely under CST, because
`A_N` is not measurable from the current public decorated-causet history.
The minimal next construction is therefore an augmented append kernel on

```text
(causet, incidence ledger, permanent support colors,
 schedule register, active completed-read carriers),
```

with two load-bearing definitions: an intrinsic reconvergence/read-closure
predicate and a covariant CP carrier-transport map.  Only after those are
specified does an ergodicity or recurrence census have a well-defined target.

## Gates

| test | status |
|---|---|
{test_rows}

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Normalization implies the public CSG marginal is unchanged for any conditional instrument. |
| Observable well-defined | FLAG CAUGHT | `D_record,n` is not a function of the current causet/ledger history. |
| Smuggled assumptions | CAUGHT | Repeated fixed-support use or fresh coherent preparation would add dynamics. |
| Physical vs algorithmic | CLEAN | Effective read count is used only in the comparison completions, never identified with birth label. |
| Simplest alternative | CLEAN | A dark invariant completion and an active fresh-support completion already prove underdetermination. |
| Falsifiability | CLEAN | A derived read-closure predicate plus carrier CP map would make the activity process testable. |

Reproduction:

```text
python working/support_schedule_growth_activity_identifiability_gate.py
```
"""


def main():
    bridge = two.bridge_data()["bridge"]
    contexts = {
        "path_010": (colored.path_observables(bridge, 3), (0, 1, 0)),
        "star_012": (colored.star_observables(bridge, 3), (0, 1, 2)),
    }
    csg_distribution = csg_raw_subset_distribution(
        stage=5, s=0.37, u2=0.21, u3=0.08
    )
    context_rows = [
        completion_audit(name, observables, colors, csg_distribution)
        for name, (observables, colors) in contexts.items()
    ]

    active_floor = min(row["active_minimum_D"] for row in context_rows)
    active_floor_squared = active_floor * active_floor
    activity_comparison = []
    for uses in (1, 2, 4, 8, 16, 32, 64, 128):
        activity = uses * active_floor_squared
        activity_comparison.append({
            "effective_reads": uses,
            "dark_A_N": 0.0,
            "active_A_N_lower_bound": activity,
            "active_visibility_upper_bound": math.exp(-activity / 2.0),
        })

    maximum_public_residual = max(
        completion["maximum_CSG_marginal_residual"]
        for row in context_rows for completion in row["completions"]
    )
    maximum_dark_d = max(row["dark_maximum_D"] for row in context_rows)
    maximum_dark_bridge_norm = max(row["dark_bridge_norm"] for row in context_rows)
    maximum_dark_update = max(
        row["dark_Lueders_invariance_trace_distance"] for row in context_rows
    )
    maximum_normalization = max(
        row["instrument_normalization_residual"] for row in context_rows
    )

    interface_inventory = [
        {
            "ingredient": "positive normalized CSG birth kernel",
            "status": "present",
            "evidence": "exact raw-subset CSG law and existing growth generators",
        },
        {
            "ingredient": "append-only support colors and durable schedule register",
            "status": "conditional/present",
            "evidence": "colored effect net plus register-aware Bell gate",
        },
        {
            "ingredient": "normalized bridge instruments on completed supports",
            "status": "present",
            "evidence": "path/star branch instruments and complementarity theorem",
        },
        {
            "ingredient": "intrinsic map from arbitrary births to bridge supports",
            "status": "abstract predecessor present; colored instantiation absent",
            "evidence": "marked-core/cut-boundary contract is frozen, but current colored path/star supports are declared test contexts",
        },
        {
            "ingredient": "intrinsic reconvergence/read-closure predicate",
            "status": "topological predecessor present; general colored trigger absent",
            "evidence": "common-future and cap censuses locate legal completed boundaries but do not select every bridge publication",
        },
        {
            "ingredient": "covariant carrier preparation and CP update across growth",
            "status": "transport templates present; colored assembly absent",
            "evidence": "retained-record Stinespring and cone-Q transport exist, but do not prepare/select the colored bridge state",
        },
    ]

    tests = {
        "public_CSG_transition_is_normalized": abs(float(np.sum(csg_distribution)) - 1.0) < TOL,
        "every_conditional_schedule_instrument_is_normalized": maximum_normalization < TOL,
        "both_quantum_completions_recover_exactly_the_same_public_CSG_marginal": maximum_public_residual < TOL,
        "label_invariant_dark_completion_is_in_the_joint_bridge_kernel": maximum_dark_bridge_norm < TOL,
        "dark_completion_is_preserved_by_every_schedule_Lueders_branch": maximum_dark_update < TOL,
        "dark_completion_has_zero_record_activity": maximum_dark_d < TOL,
        "coherent_support_completion_has_uniform_sqrt2_over_3_activity_floor": abs(active_floor - math.sqrt(2.0) / 3.0) < 1.0e-8,
        "active_completion_has_linear_cumulative_activity": abs(active_floor_squared - 2.0 / 9.0) < 1.0e-8,
        "same_public_CSG_law_admits_opposite_asymptotic_pointer_fates": maximum_dark_d < TOL and active_floor > 0.4,
    }

    payload = {
        "experiment": "identifiability of cumulative schedule-read activity under public CST growth",
        "verdict": (
            "DYNAMICAL IDENTIFIABILITY FAIL / CONSTRUCTIVE TWO-COMPLETION PASS. "
            "The current public decorated CSG history does not determine the "
            "bridge support, read-closure event, or quantum carrier state needed "
            "to define D_record,n. An invariant bridge-dark completion and a "
            "fresh coherent-support completion have exactly the same public CSG "
            "marginal but respectively A_N=0 and A_N>=(2/9)N. Therefore the "
            "almost-sure recurrence question is underdetermined until an "
            "augmented append/read kernel is supplied."
        ),
        "public_CSG_control": {
            "stage": 5,
            "raw_subset_count": len(csg_distribution),
            "coupling_parameters": {"s": 0.37, "u2": 0.21, "u3": 0.08},
            "normalization_residual": abs(float(np.sum(csg_distribution)) - 1.0),
            "minimum_probability": float(np.min(csg_distribution)),
            "maximum_probability": float(np.max(csg_distribution)),
        },
        "conditional_theorem": {
            "activity": "A_N=sum_n D_record,n^2",
            "visibility_bound": "|V_N|<=product_n sqrt(1-D_n^2)<=exp(-A_N/2)",
            "scope": "valid after an effective read sequence and its input states are defined",
        },
        "interface_inventory": interface_inventory,
        "context_rows": context_rows,
        "activity_comparison": activity_comparison,
        "summary": {
            "maximum_instrument_normalization_residual": maximum_normalization,
            "maximum_public_CSG_marginal_residual": maximum_public_residual,
            "maximum_dark_bridge_norm": maximum_dark_bridge_norm,
            "maximum_dark_record_D": maximum_dark_d,
            "maximum_dark_update_trace_distance": maximum_dark_update,
            "active_uniform_D_floor": active_floor,
            "active_uniform_D_squared_floor": active_floor_squared,
        },
        "decision": {
            "A_N_is_defined_by_current_public_decorated_CST_history": False,
            "public_CSG_monte_carlo_can_decide_einselection_without_new_dynamics": False,
            "conditional_activity_theorem_survives": True,
            "required_next_object": (
                "augmented append kernel with intrinsic completed-read closure "
                "and covariant CP carrier transport"
            ),
        },
        "premortem": {
            "observable_definition_flag": "caught before Monte Carlo",
            "forbidden_shortcut": "identify effective reads with birth indices or reset a fixed support silently",
            "comparison_status": "fresh coherent support is an explicit completion, not a derived CST prediction",
        },
        "tests": tests,
        "all_tests_pass": all(tests.values()),
    }

    JSON_PATH.write_text(
        json.dumps(serializable(payload), indent=2) + "\n", encoding="utf-8"
    )
    RESULT_PATH.write_text(markdown(payload), encoding="utf-8")
    print(payload["verdict"])
    print(json.dumps(payload["summary"], indent=2))
    print(f"tests: {sum(tests.values())}/{len(tests)}")
    if not payload["all_tests_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
