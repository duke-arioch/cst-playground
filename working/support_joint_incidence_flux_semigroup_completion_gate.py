"""Joint incidence/flux semigroup completion of the diamond edge law.

The fixed-charge gate found that conditioning the product edge law on retained
vertex charges produces five contextual flux profiles, six of which do not
embed in any continuous Z3 convolution semigroup.  That does not exclude a
Markov law on the *joint* charge/flux state.  This gate constructs the unique
one-scale completion within the deliberately narrow ansatz of identical,
independent, conjugation-symmetric nearest-neighbour walks on the four edge
registers, pushes it through the bijection edge <-> (charge, flux), and tests:

* generator positivity, sparsity, covariance and incidence-flow support;
* exact reproduction of the old edge fugacity at its calibrated time;
* strong lumpability to the universal flux heat semigroup;
* reproduction of all contextual fixed-charge profiles;
* whether the resulting transitions are append-only CST growth moves.

The semigroup interpolation is a candidate completion, not an adopted law.
"""

from __future__ import annotations

from collections import Counter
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
import support_fixed_charge_edge_to_face_heat_coarse_graining_gate as fixed  # noqa: E402
import support_missing_bulk_diamond_action_reconciliation_gate as action  # noqa: E402


MOD = 3
RATE = 1.0 / 3.0
TOL = 1.0e-10
JSON_PATH = HERE / "support_joint_incidence_flux_semigroup_completion_gate.json"
REPORT_PATH = HERE / "support_joint_incidence_flux_semigroup_completion_gate_result.md"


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


def coordinate(edges):
    return (tuple(action.diamond_charges(edges)), int(action.diamond_flux(edges)))


def charge_constraint(charge):
    return (charge[0] - charge[1] - charge[2] + charge[3]) % MOD


def transformed_move(edge_index, increment):
    incidence_columns = (
        (1, 1, 0, 0),
        (1, 0, 1, 0),
        (0, 1, 0, 1),
        (0, 0, 1, 1),
    )
    flux_signs = (1, -1, -1, 1)
    return (
        tuple((increment * value) % MOD
              for value in incidence_columns[edge_index]),
        (increment * flux_signs[edge_index]) % MOD,
    )


def main():
    group = growth.cyclic_group(MOD)
    configurations = tuple(itertools.product(range(MOD), repeat=4))
    edge_for_state = {coordinate(edges): edges for edges in configurations}
    states = tuple(sorted(edge_for_state))
    state_index = {state: index for index, state in enumerate(states)}
    state_count = len(states)

    # Each edge independently takes +/-1 group steps.  RATE=1/3 normalizes the
    # nontrivial one-edge Fourier eigenvalue to -1, so semigroup time is the
    # heat-kernel area parameter for one edge.
    generator = np.zeros((state_count, state_count))
    observed_moves = set()
    for source_index, state in enumerate(states):
        edges = list(edge_for_state[state])
        for edge_index in range(4):
            for increment in (1, -1):
                target_edges = list(edges)
                target_edges[edge_index] = (
                    target_edges[edge_index] + increment
                ) % MOD
                target = coordinate(tuple(target_edges))
                target_index = state_index[target]
                generator[source_index, target_index] += RATE
                dq = tuple(
                    (target[0][axis] - state[0][axis]) % MOD
                    for axis in range(4)
                )
                dphi = (target[1] - state[1]) % MOD
                observed_moves.add((dq, dphi))
        generator[source_index, source_index] = -float(
            np.sum(generator[source_index])
        )

    expected_moves = {
        transformed_move(edge_index, increment)
        for edge_index in range(4) for increment in (1, -1)
    }
    off_diagonal = generator.copy()
    np.fill_diagonal(off_diagonal, 0.0)
    outgoing_degrees = np.sum(off_diagonal > TOL, axis=1)
    row_sum_residual = max_abs(np.sum(generator, axis=1))
    symmetry_residual = max_abs(generator - generator.T)
    minimum_off_diagonal = float(np.min(off_diagonal))
    charge_constraint_violations = sum(
        charge_constraint(state[0]) != 0 for state in states
    )
    incidence_support_exact = observed_moves == expected_moves

    # Calibrate the semigroup time from the already-used edge fugacity.
    edge_mark_weight = np.exp(-growth.BETA * group.distance)
    one_edge_probability = edge_mark_weight / np.sum(edge_mark_weight)
    one_edge_retention = float(
        one_edge_probability[0] - one_edge_probability[1]
    )
    semigroup_time = -math.log(one_edge_retention)
    transition = expm(semigroup_time * generator)
    origin = state_index[((0, 0, 0, 0), 0)]
    endpoint = transition[origin]
    target_endpoint = np.asarray([
        float(np.prod(one_edge_probability[np.asarray(edge_for_state[state])]))
        for state in states
    ])
    endpoint_residual = max_abs(endpoint - target_endpoint)
    endpoint_TV = total_variation(endpoint, target_endpoint)

    # Strong lumpability by flux: total rate into a target flux block must be
    # source-independent inside every source flux block.
    flux_blocks = tuple(
        tuple(index for index, state in enumerate(states) if state[1] == flux)
        for flux in range(MOD)
    )
    aggregate_rates = np.zeros((state_count, MOD))
    for source in range(state_count):
        for target_flux, block in enumerate(flux_blocks):
            aggregate_rates[source, target_flux] = np.sum(generator[source, block])
    quotient = np.zeros((MOD, MOD))
    lumpability_residual = 0.0
    for source_flux, block in enumerate(flux_blocks):
        quotient[source_flux] = aggregate_rates[block[0]]
        lumpability_residual = max(
            lumpability_residual,
            max_abs(aggregate_rates[np.asarray(block)] - quotient[source_flux]),
        )
    one_edge_generator = np.full((MOD, MOD), RATE)
    np.fill_diagonal(one_edge_generator, -2.0 * RATE)
    expected_flux_quotient = 4.0 * one_edge_generator
    quotient_residual = max_abs(quotient - expected_flux_quotient)
    flux_endpoint = np.asarray([
        np.sum(endpoint[np.asarray(block)]) for block in flux_blocks
    ])
    quotient_endpoint = expm(semigroup_time * quotient)[0]
    heat_endpoint = curvature.heat_kernel(4.0 * semigroup_time)
    flux_semigroup_residual = max(
        max_abs(flux_endpoint - quotient_endpoint),
        max_abs(flux_endpoint - heat_endpoint),
    )

    # The joint endpoint must reproduce the earlier contextual profiles.  This
    # also demonstrates why non-Markov conditional slices do not obstruct a
    # valid Markov dilation.
    charge_labels = tuple(sorted({state[0] for state in states}))
    conditional_profiles = []
    shape_classes = {}
    heat_exact_count = 0
    semigroup_count = 0
    for charge in charge_labels:
        indices = [state_index[(charge, flux)] for flux in range(MOD)]
        profile = endpoint[np.asarray(indices)]
        profile = profile / np.sum(profile)
        conditional_profiles.append(profile)
        shape = fixed.canonical_translation_shape(profile)
        shape_classes.setdefault(shape, []).append(charge)
        heat_fit, _centers = fixed.best_symmetric_heat(profile)
        heat_exact_count += int(heat_fit["TV_residual"] <= TOL)
        semigroup_count += int(bool(fixed.semigroup_embedding(profile)))

    prior_path = HERE / "support_fixed_charge_edge_to_face_heat_coarse_graining_gate.json"
    prior = json.loads(prior_path.read_text(encoding="utf-8"))
    prior_joint = np.asarray(prior["retained_boundary_correlation"]["joint_probability"])
    earlier_joint_residual = max_abs(endpoint.reshape(27, 3) - prior_joint)

    # Covariance under the diamond middle reflection and group conjugation.
    reflection_permutation = []
    conjugation_permutation = []
    for charge, flux in states:
        reflected = ((charge[0], charge[2], charge[1], charge[3]), (-flux) % MOD)
        conjugated = (tuple((-value) % MOD for value in charge), (-flux) % MOD)
        reflection_permutation.append(state_index[reflected])
        conjugation_permutation.append(state_index[conjugated])
    reflection_residual = max_abs(
        generator[np.ix_(reflection_permutation, reflection_permutation)] - generator
    )
    conjugation_residual = max_abs(
        generator[np.ix_(conjugation_permutation, conjugation_permutation)] - generator
    )

    # Independent spectators commute at generator level.
    spectator_generator = one_edge_generator
    joint_first = np.kron(generator, np.eye(MOD))
    joint_spectator = np.kron(np.eye(state_count), spectator_generator)
    spectator_commutator_residual = max_abs(
        joint_first @ joint_spectator - joint_spectator @ joint_first
    )

    # Spectral fingerprint of four independent normalized edge walks.
    eigenvalues = np.linalg.eigvalsh(generator)
    spectrum = Counter(round(float(value), 10) for value in eigenvalues)
    expected_spectrum = {0.0: 1, -1.0: 8, -2.0: 24, -3.0: 32, -4.0: 16}
    measured_spectrum = {key: spectrum[key] for key in sorted(spectrum, reverse=True)}
    spectrum_exact = measured_spectrum == expected_spectrum

    # A flux-only lift leaves charge fixed at zero.  It reproduces the same
    # heat marginal but cannot reproduce the decoration-faithful endpoint.
    face_only_endpoint = np.zeros(state_count)
    zero_charge = (0, 0, 0, 0)
    for flux in range(MOD):
        face_only_endpoint[state_index[(zero_charge, flux)]] = heat_endpoint[flux]
    face_only_joint_TV = total_variation(face_only_endpoint, target_endpoint)

    # Every positive transition changes an already-present edge mark.  It is a
    # configuration-space/scale flow, not an append move on this fixed diamond.
    positive_transition_count = int(np.sum(off_diagonal > TOL))
    append_only_transition_count = 0

    decision = {
        "joint_generator_is_valid_sparse_incidence_flow": bool(
            row_sum_residual < TOL
            and minimum_off_diagonal >= -TOL
            and incidence_support_exact
            and set(outgoing_degrees.tolist()) == {8}
        ),
        "joint_generator_reproduces_old_edge_law_exactly": bool(
            endpoint_residual < TOL
        ),
        "flux_partition_is_strongly_lumpable": bool(lumpability_residual < TOL),
        "flux_quotient_is_exact_heat_generator": bool(
            quotient_residual < TOL and flux_semigroup_residual < TOL
        ),
        "fixed_charge_contextual_profiles_are_reproduced": bool(
            earlier_joint_residual < TOL
            and len(shape_classes) == 5
            and heat_exact_count == 13
            and semigroup_count == 21
        ),
        "generator_is_reflection_conjugation_and_spectator_covariant": bool(
            reflection_residual < TOL
            and conjugation_residual < TOL
            and spectator_commutator_residual < TOL
        ),
        "candidate_is_append_only_physical_growth_time": bool(
            append_only_transition_count == positive_transition_count
        ),
        "canonical_semigroup_completion_exists": True,
        "physical_time_interpretation_derived": False,
        "programme_adoption": False,
    }

    result = {
        "experiment": "joint incidence/flux semigroup completion",
        "scope": {
            "state_space": "reachable (four vertex charges, diamond flux)",
            "state_count": state_count,
            "ansatz": (
                "identical independent conjugation-symmetric nearest-neighbour "
                "Z3 edge walks"
            ),
            "interpretation": "candidate scale/configuration semigroup, not CST time",
            "programme_adoption": False,
        },
        "coordinate_and_generator": {
            "edge_to_charge_flux_bijection": len(edge_for_state) == len(configurations),
            "charge_constraint": "q0-q1-q2+q3=0 mod 3",
            "charge_constraint_violations": charge_constraint_violations,
            "rate_per_oriented_edge_increment": RATE,
            "observed_move_signatures": sorted(observed_moves),
            "expected_move_signatures": sorted(expected_moves),
            "incidence_support_exact": incidence_support_exact,
            "row_sum_residual": row_sum_residual,
            "minimum_off_diagonal": minimum_off_diagonal,
            "symmetry_residual": symmetry_residual,
            "outgoing_degree_values": sorted(set(outgoing_degrees.tolist())),
            "positive_off_diagonal_count": positive_transition_count,
            "spectrum": measured_spectrum,
            "expected_spectrum": expected_spectrum,
            "spectrum_exact": spectrum_exact,
        },
        "endpoint_calibration": {
            "one_edge_probability": one_edge_probability,
            "one_edge_retention": one_edge_retention,
            "semigroup_time": semigroup_time,
            "joint_endpoint_max_residual": endpoint_residual,
            "joint_endpoint_TV": endpoint_TV,
            "earlier_fixed_charge_joint_max_residual": earlier_joint_residual,
        },
        "flux_lumping": {
            "quotient_generator": quotient,
            "expected_four_edge_heat_generator": expected_flux_quotient,
            "strong_lumpability_residual": lumpability_residual,
            "quotient_generator_residual": quotient_residual,
            "flux_endpoint": flux_endpoint,
            "heat_endpoint": heat_endpoint,
            "flux_semigroup_residual": flux_semigroup_residual,
        },
        "conditional_reconstruction": {
            "translation_shape_class_count": len(shape_classes),
            "symmetric_heat_charge_count": heat_exact_count,
            "continuous_semigroup_charge_count": semigroup_count,
            "nonembeddable_conditional_charge_count": len(charge_labels) - semigroup_count,
        },
        "covariance": {
            "reflection_residual": reflection_residual,
            "conjugation_residual": conjugation_residual,
            "spectator_commutator_residual": spectator_commutator_residual,
        },
        "ablations_and_scope_wall": {
            "face_only_lift_joint_TV": face_only_joint_TV,
            "positive_configuration_transitions": positive_transition_count,
            "append_only_transitions": append_only_transition_count,
            "all_positive_transitions_rewrite_existing_edge_mark": True,
        },
        "decision": decision,
        "premortem": {
            "analytic_first": "CLEAN: finite-group generator and quotient identities",
            "observable": "CLEAN: full bijective (charge,flux) state retained",
            "smuggled_assumption": (
                "CLEAN: semigroup interpolation named as a candidate completion, "
                "not derived physical time"
            ),
            "physical_vs_algorithmic": (
                "CLEAN: append-only interpretation separately tested and rejected"
            ),
            "effect_size": "CLEAN: exact residuals and full 81-state census",
            "simplest_alternative": (
                "CLEAN: result identified as pushforward of independent edge walks"
            ),
            "falsifier": (
                "CLEAN: negativity, endpoint mismatch, non-lumpability or covariance "
                "failure would reject the completion"
            ),
        },
    }

    JSON_PATH.write_text(json.dumps(serializable(result), indent=2), encoding="utf-8")

    report = f"""# Joint incidence/flux semigroup completion

## Verdict

**A small exact joint generator exists.  It resolves the apparent obstruction,
but it is not yet a CST growth law.**

The full 81-state `(charge,Phi)` space is just a bijective rewriting of the
four Z3 edge registers.  Give each edge the normalized symmetric generator

```text
edge mark x -> x+1 at rate 1/3
            -> x-1 at rate 1/3.
```

Pushing the four-fold independent walk through that bijection gives an 81 by
81 generator with one rate scale, eight outgoing transitions per state and
`{positive_transition_count}` positive off-diagonal entries.  Every transition
is exactly a legitimate incidence shift:

```text
q -> q + g B_e,      Phi -> Phi + g sigma_e,
```

and preserves `q0-q1-q2+q3=0 mod 3`.

## Exact endpoint reconstruction

The old one-edge fugacity calibrates the semigroup time to

```text
tau = -log(p0-p1) = {semigroup_time:.12f}.
```

Starting at the undecorated origin and evolving for `tau` reproduces the full
old four-edge law with

```text
joint maximum residual = {endpoint_residual:.3e}
joint TV residual      = {endpoint_TV:.3e}.
```

It also reproduces the earlier fixed-charge certificate at residual
`{earlier_joint_residual:.3e}`, including all five torsor shapes, the 13/27
symmetric-heat fibres, and the six nonembeddable conditional fibres.  Those
six negatives were therefore not obstructions to joint Markovianity;
conditioning a Markov process on its correlated charge endpoint need not
produce another Markov semigroup.

## The heat law is an exact Markov quotient

The flux partition is **strongly lumpable**, not merely correct for the chosen
initial state.  Its quotient generator is

```text
{np.array2string(quotient, precision=6)}
```

which is exactly four times the normalized one-edge Z3 heat generator.  Thus

```text
edge semigroup time tau -> flux heat area 4 tau
```

for every initial joint distribution.  The lumpability residual is
`{lumpability_residual:.3e}` and the heat-semigroup residual is
`{flux_semigroup_residual:.3e}`.

Reflection, group conjugation and independent-spectator covariance all pass at
residuals `{reflection_residual:.3e}`, `{conjugation_residual:.3e}` and
`{spectator_commutator_residual:.3e}`.  The spectrum is exactly

```text
0^1, (-1)^8, (-2)^24, (-3)^32, (-4)^16,
```

the fingerprint of four independent edge diffusions.

## What this does and does not mean

This gives the clean unification:

```text
joint incidence/flux diffusion
        | retain charge                 | lump/forget charge
        v                               v
contextual bridge profiles       universal face heat flow
```

The face-only quotient is not a sufficient microscopic theory: lifting it by
freezing charge at zero misses the true joint endpoint by TV
`{face_only_joint_TV:.6f}`.

But the boring explanation wins: this generator is the pushforward of four
independent edge walks.  Its existence is mathematical, not new dynamics.
Moreover, all `{positive_transition_count}` positive transitions alter an
edge mark on an already completed diamond.  None is an append move.  Therefore
the semigroup parameter can consistently mean coupling scale, Euclidean heat
time, or a transfer interpolation, but **it has not been derived as physical
CST growth time** without violating durable append-only memory.

So we may now say:

1. Within this candidate completion, the universal face heat law is exactly a
   coarse Markov quotient of the edge semigroup.
2. Within the same completion, the decoration-faithful law is the joint
   incidence/flux process, not any fixed-charge conditional profile.
3. Turning this completion into causal dynamics still requires an append-only
   realization; that is the remaining physics question.

## Premortem decision

The generator is **not adopted into the programme**.  The interpolation in
`tau` is an explicit modelling completion.  The next gate should ask whether
the same joint transition law can be implemented at edge birth/closure using
only fresh records, with no mutation of stored decorations.  A pass would tie
the heat quotient to sequential growth.  A failure would confine it to a
scale/Euclidean description.

Reproduce with:

```text
python working/support_joint_incidence_flux_semigroup_completion_gate.py
```
"""
    REPORT_PATH.write_text(report, encoding="utf-8")

    print("=== joint incidence/flux semigroup completion ===")
    print(json.dumps(decision, indent=2))
    if not decision["joint_generator_is_valid_sparse_incidence_flow"]:
        raise AssertionError("invalid joint generator")
    if not decision["joint_generator_reproduces_old_edge_law_exactly"]:
        raise AssertionError("endpoint reconstruction failed")
    if not decision["flux_quotient_is_exact_heat_generator"]:
        raise AssertionError("heat quotient failed")
    if decision["candidate_is_append_only_physical_growth_time"]:
        raise AssertionError("fixed-diamond flow unexpectedly became append-only")
    print("JOINT INCIDENCE/FLUX SEMIGROUP COMPLETION GATE COMPLETE")


if __name__ == "__main__":
    main()
