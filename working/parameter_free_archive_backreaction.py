"""Can the forced Weyl cocycle backreact without a new positive coupling?

The k=1 archive cocycle canonically defines the order-27 Heisenberg central
extension.  This audit tests its associativity, Bell locality and probability
flow, while separately checking the operator identity that a phase or a
complete coherent-port refinement cannot change the marginal CP instrument.
"""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MOD = 3
TOL = 1e-10
GROUP = tuple(itertools.product(range(MOD), repeat=3))


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


bridge = load_module("backreaction_bridge", "archive_interchanger_bridge.py")
weyl = bridge.weyl
LABELS = weyl.LABELS


def max_abs(value):
    return float(np.max(np.abs(value)))


def sigma_exponent(left, right):
    """Exponent of sigma(left,right)=omega^(p_left f_right)."""
    full_left, partial_left = left[:2]
    full_right, _partial_right = right[:2]
    return (partial_left*full_right) % MOD


def multiply(left, right):
    return (
        (left[0]+right[0]) % MOD,
        (left[1]+right[1]) % MOD,
        (left[2]+right[2]+sigma_exponent(left, right)) % MOD,
    )


def inverse(value):
    return (
        (-value[0]) % MOD,
        (-value[1]) % MOD,
        (-value[2]+value[0]*value[1]) % MOD,
    )


INDEX = {value: index for index, value in enumerate(GROUP)}


def convolve(first, second):
    output = np.zeros(27)
    for left_index, left in enumerate(GROUP):
        for right_index, right in enumerate(GROUP):
            output[INDEX[multiply(left, right)]] += (
                first[left_index]*second[right_index]
            )
    return output


def marginal_weyl(probability):
    output = np.zeros(9)
    for index, (full, partial, _central) in enumerate(GROUP):
        output[LABELS.index((full, partial))] += probability[index]
    return output


def marginal_center(probability):
    output = np.zeros(3)
    for index, (_full, _partial, central) in enumerate(GROUP):
        output[central] += probability[index]
    return output


def total_variation(first, second):
    return float(np.sum(np.abs(first-second))/2.0)


def bracketings(values):
    a, b, c, d = values
    return (
        multiply(multiply(multiply(a, b), c), d),
        multiply(multiply(a, multiply(b, c)), d),
        multiply(multiply(a, b), multiply(c, d)),
        multiply(a, multiply(multiply(b, c), d)),
        multiply(a, multiply(b, multiply(c, d))),
    )


def operator_port_controls():
    rng = np.random.default_rng(20260818)
    phase_residual = 0.0
    effect_residual = 0.0
    channel_residual = 0.0
    for _ in range(32):
        left = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3))
        right = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3))
        first_label = LABELS[int(rng.integers(0, 9))]
        second_label = LABELS[int(rng.integers(0, 9))]
        phase = bridge.commutator_phase(first_label, second_label)
        phase_residual = max(
            phase_residual,
            abs(np.linalg.norm(phase*left)**2-np.linalg.norm(left)**2),
        )
        plus = (left+phase*right)/np.sqrt(2.0)
        minus = (left-phase*right)/np.sqrt(2.0)
        original_effect = left.conj().T @ left+right.conj().T @ right
        port_effect = plus.conj().T @ plus+minus.conj().T @ minus
        effect_residual = max(
            effect_residual, max_abs(original_effect-port_effect)
        )
        original_channel = (np.kron(left.conj(), left)
                            + np.kron(right.conj(), right))
        port_channel = (np.kron(plus.conj(), plus)
                        + np.kron(minus.conj(), minus))
        channel_residual = max(
            channel_residual, max_abs(original_channel-port_channel)
        )
    return phase_residual, effect_residual, channel_residual


def main():
    identity = (0, 0, 0)
    identity_residual = max(
        float(multiply(identity, value) != value
              or multiply(value, identity) != value)
        for value in GROUP
    )
    inverse_residual = max(
        float(multiply(value, inverse(value)) != identity
              or multiply(inverse(value), value) != identity)
        for value in GROUP
    )
    associator_residual = max(
        float(multiply(multiply(first, second), third)
              != multiply(first, multiply(second, third)))
        for first in GROUP for second in GROUP for third in GROUP
    )
    pentagon_residual = max(
        float(any(value != bracketings(leaves)[0]
                  for value in bracketings(leaves)[1:]))
        for leaves in itertools.product(
            tuple((label[0], label[1], 0) for label in LABELS), repeat=4
        )
    )
    central_commutator_residual = 0.0
    noncommuting_pairs = 0
    for left in GROUP:
        for right in GROUP:
            commutator = multiply(
                multiply(multiply(left, right), inverse(left)), inverse(right)
            )
            expected = (
                0, 0,
                (left[1]*right[0]-right[1]*left[0]) % MOD,
            )
            central_commutator_residual = max(
                central_commutator_residual,
                float(commutator != expected),
            )
            noncommuting_pairs += int(commutator != identity)

    phase_residual, port_effect, port_channel = operator_port_controls()

    point = weyl.retained.point_from_scale_lambda(0.7, 0.6)
    leaf_weyl = weyl.clean_probabilities(
        weyl.channel_weyl_analysis(
            weyl.retained.kraus_from_point(point)
        )["probabilities"]
    )
    leaf = np.zeros(27)
    for label, probability in zip(LABELS, leaf_weyl):
        leaf[INDEX[(label[0], label[1], 0)]] = probability

    uniform = np.ones(27)/27.0
    uniform_fixed_residual = max_abs(convolve(uniform, uniform)-uniform)
    rows = []
    state = leaf.copy()
    weyl_state = leaf_weyl.copy()
    worst_marginal_residual = 0.0
    for depth in range(10):
        events = 2**depth
        marginal = marginal_weyl(state)
        worst_marginal_residual = max(
            worst_marginal_residual, max_abs(marginal-weyl_state)
        )
        center = marginal_center(state)
        rows.append({
            "events": events,
            "total_variation_to_uniform_H27": total_variation(state, uniform),
            "center_distribution": center.tolist(),
            "nonzero_center_mass": float(center[1]+center[2]),
            "Weyl_marginal_residual": max_abs(marginal-weyl_state),
        })
        state = convolve(state, state)
        weyl_state = weyl.convolution(weyl_state, weyl_state)

    # Register-aware Bell control: a local transition tensors the identity on
    # an arbitrary spectator distribution, including correlated local input.
    transition = np.zeros((27, 27))
    for old_index, old in enumerate(GROUP):
        for new_index, new in enumerate(GROUP):
            transition[INDEX[multiply(old, new)], old_index] += leaf[new_index]
    rng = np.random.default_rng(314159)
    joint = rng.random((27, 5))
    joint /= np.sum(joint)
    spectator_before = np.sum(joint, axis=0)
    evolved = transition @ joint
    spectator_after = np.sum(evolved, axis=0)
    spectator_residual = max_abs(spectator_after-spectator_before)

    result = {
        "experiment": "parameter-free archive backreaction gate",
        "candidate": (
            "Heisenberg central extension (g,z)(h,w)="
            "(g+h,z+w+p_g f_h)"
        ),
        "algebra": {
            "order": 27,
            "identity_residual": identity_residual,
            "inverse_residual": inverse_residual,
            "associator_residual": associator_residual,
            "four_leaf_all_bracketings_residual": pentagon_residual,
            "central_commutator_residual": central_commutator_residual,
            "noncommuting_ordered_group_pairs": noncommuting_pairs,
        },
        "Born_and_complete_port_no_go": {
            "single_phase_probability_residual": phase_residual,
            "complete_port_effect_marginal_residual": port_effect,
            "complete_port_channel_marginal_residual": port_channel,
            "consequence": (
                "A unit phase and any complete coherent-port refinement leave "
                "the growth CP marginal invariant. Changing its weights "
                "requires postselection or an additional positive read."
            ),
        },
        "probability_flow": {
            "uniform_H27_fixed_residual": uniform_fixed_residual,
            "by_scale": rows,
            "worst_Weyl_marginal_residual": worst_marginal_residual,
            "interpretation": (
                "The central decoration mixes to the uniform finite-group "
                "state while the original Weyl/effect marginal is unchanged."
            ),
        },
        "Bell_spectator_residual": spectator_residual,
        "decision": {
            "parameter_free_associative_decoration_exists": True,
            "creates_interior_extended_fixed_point": True,
            "changes_original_tetrahedral_RG": False,
            "creates_nontrivial_critical_fixed_point": False,
            "genuine_weight_backreaction_without_new_positive_data": False,
        },
        "verdict": (
            "The forced cocycle canonically upgrades the archive record to the "
            "order-27 Heisenberg group and gives a Bell-local associative "
            "central growth decoration. Its interior uniform fixed point is "
            "ordinary finite-group mixing. Because phases and complete "
            "interference ports leave the CP marginal exactly unchanged, this "
            "parameter-free extension does not backreact on the tetrahedral "
            "growth weights. A genuine weight selector requires new positive "
            "physical data, such as a boundary state/metric or an explicitly "
            "retained local read; the cocycle alone cannot supply it."
        ),
    }
    maximum = max(
        identity_residual, inverse_residual, associator_residual,
        pentagon_residual, central_commutator_residual, phase_residual,
        port_effect, port_channel, uniform_fixed_residual,
        worst_marginal_residual, spectator_residual,
    )
    result["maximum_passing_residual"] = maximum
    result["pass"] = bool(
        maximum < TOL
        and rows[-1]["total_variation_to_uniform_H27"] < 1e-8
        and rows[-1]["nonzero_center_mass"] > 0.6
        and noncommuting_pairs > 0
    )

    output = HERE / "parameter_free_archive_backreaction.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("=== parameter-free archive backreaction gate ===")
    print("group identity/inverse/associate/pentagon : %.1e %.1e %.1e %.1e" %
          (identity_residual, inverse_residual, associator_residual,
           pentagon_residual))
    print("phase/effect/channel marginal             : %.3e %.3e %.3e" %
          (phase_residual, port_effect, port_channel))
    print("Weyl marginal / Bell spectator            : %.3e %.3e" %
          (worst_marginal_residual, spectator_residual))
    print("TV(H27) 1->%d                              : %.6e -> %.6e" %
          (rows[-1]["events"],
           rows[0]["total_variation_to_uniform_H27"],
           rows[-1]["total_variation_to_uniform_H27"]))
    print("center nonzero mass 1->%d                  : %.6e -> %.6e" %
          (rows[-1]["events"], rows[0]["nonzero_center_mass"],
           rows[-1]["nonzero_center_mass"]))
    print("nontrivial weight backreaction             : False")
    print("pass:", result["pass"])
    print("saved", output)
    if not result["pass"]:
        raise AssertionError("parameter-free archive backreaction audit failed")
    print("PARAMETER-FREE BACKREACTION NO-GO CERTIFIED")


if __name__ == "__main__":
    main()
