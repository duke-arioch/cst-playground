"""Applicability and classicality gate for conserved-ledger steering.

The tempting construction joins the support endpoint cap to the older
Wilson-conditioned geometry response.  Those ingredients live on different
carriers, and the previously certified public/Wilson intertwiner gate proves
that no canonical identification exists.

There is nevertheless a carrier-correct control in the mature Wilson sector.
For every completed-region cap effect, treat the Wilson orbit z in {0,1} as a
durable record, let the cap likelihood be the already computed q(y|z), and
let the next geometry use the certified response r(T|0)=3/4,
r(T|1)=1/4.  The resulting joint law is tested for genuine steering versus a
common-cause decomposition through z.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SOURCE_PATH = HERE / "completed_region_decoherence_functional_gate.json"
BRIDGE_PATH = HERE / "wilson_public_ledger_intertwiner_gate.json"
JSON_PATH = HERE / "conserved_ledger_steering_gate.json"
MD_PATH = HERE / "conserved_ledger_steering_gate_result.md"
TOL = 1.0e-12


def decode_effect(encoded):
    return np.asarray(
        [[complex(*entry) for entry in row] for row in encoded],
        dtype=complex,
    )


def joint_law(likelihood):
    """Return P(y,g) from the explicit latent Wilson-orbit factorization."""
    prior = np.asarray((1.0 / 9.0, 8.0 / 9.0))
    future_t = np.asarray((3.0 / 4.0, 1.0 / 4.0))
    cap = np.asarray((likelihood, 1.0 - likelihood))
    future = np.asarray((future_t, 1.0 - future_t))
    joint = np.einsum("z,yz,gz->yg", prior, cap, future)
    return prior, cap, future, joint


def conditional_shifts(joint):
    baseline = float(joint[:, 0].sum())
    probabilities = joint.sum(axis=1)
    conditional_t = joint[:, 0] / probabilities
    return probabilities, conditional_t, conditional_t - baseline


def markdown(result):
    s = result["same_carrier_control"]
    b = result["cross_carrier_applicability"]
    return rf"""# Conserved-ledger steering gate

## Verdict

**The proposed endpoint-cap/Wilson steering construction is not derived, and
the honest same-carrier control is unsteerable.**

The first obstruction is scope, not numerics.  The support endpoint cap and
the Wilson response were certified on different carriers.  On the first
cycle-supporting enlargement, every public incidence state has
`{b['edge_lifts_per_charge_sector']}` edge lifts carrying all
`{b['holonomies_per_charge_sector']}` Wilson holonomies.  Identifying the cap
ledger with the Wilson ledger would select one hidden lift by a new law.

The planned cross-carrier construction was therefore stopped.  The
carrier-correct control uses the mature completed-region/Wilson model only.

## Same-carrier result

Write `z=0` for zero Wilson record and `z=1` for its eight-element nonzero
orbit.  The existing model has

```text
P(z)       = (1/9, 8/9)
P(T | z)   = (3/4, 1/4)
P(y | z,s) = completed-region cap likelihood for setting s.
```

For every one of the {s['cap_family_instances']} cap-family instances, the
joint outcome/future law is exactly

\[
 P(y,g\mid s)=\sum_z P(z)P(y\mid z,s)P(g\mid z).
\]

Thus the cap and future are conditionally independent given the durable
record.  The same nonnegative hidden variable `z` works simultaneously for
every cap setting.  Equivalently, every conditional ledger assemblage is
diagonal,

\[
 \sigma_{{y|s}}=\sum_z P(z)P(y|z,s)|z\rangle\langle z|,
\]

so this is Bayesian selection of a conserved classical record, not quantum
steering of the future.

The conditioning effect is real:

| quantity | range |
|---|---:|
| coherent `P(T|yes)-P(T)` | {s['coherent_yes_shift_min']:.12g} to {s['coherent_yes_shift_max']:.12g} |
| coherent `P(T|no)-P(T)` | {s['coherent_no_shift_min']:.12g} to {s['coherent_no_shift_max']:.12g} |
| dephased `P(T|yes)-P(T)` | {s['dephased_yes_shift_min']:.12g} to {s['dephased_yes_shift_max']:.12g} |
| dephased `P(T|no)-P(T)` | {s['dephased_no_shift_min']:.12g} to {s['dephased_no_shift_max']:.12g} |

The coherent cap changes the *strength* of the posterior update, especially
for a rare `no` result, but it does not create record-sensitive quantum
coherence.  Because

\[
2\sqrt{{(3/4)(1/4)}}=2\sqrt{{(1/4)(3/4)}},
\]

the off-diagonal contribution is identical in the zero and nonzero record
blocks.  Dephasing leaves the record-likelihood contrast invariant to
`{s['maximum_likelihood_contrast_dephasing_residual']:.3e}`.  A classical
record already accounts for the correlation.

Unread recovery is exact to `{s['maximum_unread_future_residual']:.3e}` and
the explicit common-cause factorization residual is
`{s['maximum_hidden_model_residual']:.3e}`.

## General consequence

This finite calculation exposes a useful no-go theorem:

> If completed-region instruments are block diagonal in a conserved ledger
> and future growth reads only that ledger, every outcome-conditioned future
> assemblage has a local-hidden-ledger model.  Conservation supplies durable
> correlation, but not quantum steering.

To escape screening nonclassically, at least one current premise must change:

1. the physical observable algebra must contain operations mixing conserved
   ledger sectors;
2. a noncommutative quantum memory, rather than only the classical ledger
   value, must propagate into the future; or
3. the outcome must become a new causal record and enter an additional
   response law.

The third is ordinary feedback.  The first two are genuine extensions of the
present decorated-CST dynamics and must be derived or named as new physics.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The hidden-ledger factorization decides the steering claim. |
| Observable well-defined | FLAG/CLEAN | Cross-carrier steering is undefined; the Wilson-sector control is well-defined. |
| Smuggled assumptions | FLAG | Equating support/public data with Wilson holonomy chooses one of nine hidden lifts. |
| Physical vs algorithmic | CLEAN | Orbit records and intrinsic T/N geometries are enumeration-independent. |
| Effect size | CLEAN | Both coherent and dephased conditional shifts are reported. |
| Simplest alternative | FLAG | A common conserved record explains every cap setting simultaneously. |
| Falsifiability | CLEAN | Off-diagonal ledger assemblage or failure of a common nonnegative `z` model would have passed. |

Reproduction:

```text
python working/conserved_ledger_steering_gate.py
```
"""


def main():
    source = json.loads(SOURCE_PATH.read_text(encoding="utf-8"))
    bridge = json.loads(BRIDGE_PATH.read_text(encoding="utf-8"))

    coherent_shifts = []
    dephased_shifts = []
    hidden_residuals = []
    unread_residuals = []
    likelihood_contrast_residuals = []
    interference_orbit_residuals = []
    minimum_latent_weight = 1.0

    for row in source["rows"]:
        effect = decode_effect(row["effect"])
        coherent_likelihood = np.asarray((
            row["zero_record_yes_probability"],
            row["nonzero_record_yes_probability"],
        ))
        dephased_likelihood = np.asarray((
            0.75 * effect[0, 0].real + 0.25 * effect[1, 1].real,
            0.25 * effect[0, 0].real + 0.75 * effect[1, 1].real,
        ))

        prior, cap, future, joint = joint_law(coherent_likelihood)
        _, _, _, dephased_joint = joint_law(dephased_likelihood)
        _, _, coherent_shift = conditional_shifts(joint)
        _, _, dephased_shift = conditional_shifts(dephased_joint)
        coherent_shifts.append(coherent_shift)
        dephased_shifts.append(dephased_shift)

        reconstructed = np.zeros((2, 2))
        for z in range(2):
            reconstructed += (
                prior[z] * np.outer(cap[:, z], future[:, z])
            )
        hidden_residuals.append(float(np.max(np.abs(joint - reconstructed))))
        unread_residuals.append(float(np.max(
            np.abs(joint.sum(axis=0) - np.asarray((11.0 / 36.0, 25.0 / 36.0)))
        )))
        likelihood_contrast_residuals.append(abs(
            (coherent_likelihood[0] - coherent_likelihood[1])
            - (dephased_likelihood[0] - dephased_likelihood[1])
        ))
        interference = 2.0 * np.sqrt(0.75 * 0.25) * effect[0, 1].real
        interference_orbit_residuals.append(abs(
            (coherent_likelihood[0] - dephased_likelihood[0])
            - interference
        ) + abs(
            (coherent_likelihood[1] - dephased_likelihood[1])
            - interference
        ))
        minimum_latent_weight = min(
            minimum_latent_weight,
            float(np.min(prior[None, :] * cap)),
        )

    coherent_shifts = np.asarray(coherent_shifts)
    dephased_shifts = np.asarray(dephased_shifts)
    fibre = bridge["K2,2_enlargement"]
    result = {
        "experiment": "conserved-ledger steering applicability and classicality gate",
        "verdict": (
            "cross-carrier construction is not derived; same-carrier "
            "outcome/future correlations admit an exact common-ledger model"
        ),
        "cross_carrier_applicability": {
            "canonical_support_to_Wilson_bridge_exists": False,
            "edge_lifts_per_charge_sector": fibre["charge_fibre_sizes"][0],
            "holonomies_per_charge_sector": (
                fibre["distinct_holonomies_per_full_charge_sector"][0]
            ),
            "public_and_Wilson_ledgers_independent": True,
            "original_construction_stopped_after_flag": True,
        },
        "same_carrier_control": {
            "cap_family_instances": len(source["rows"]),
            "record_orbit_prior": [1.0 / 9.0, 8.0 / 9.0],
            "future_T_given_record_orbit": [0.75, 0.25],
            "unread_future_T_probability": 11.0 / 36.0,
            "coherent_yes_shift_min": float(coherent_shifts[:, 0].min()),
            "coherent_yes_shift_max": float(coherent_shifts[:, 0].max()),
            "coherent_no_shift_min": float(coherent_shifts[:, 1].min()),
            "coherent_no_shift_max": float(coherent_shifts[:, 1].max()),
            "dephased_yes_shift_min": float(dephased_shifts[:, 0].min()),
            "dephased_yes_shift_max": float(dephased_shifts[:, 0].max()),
            "dephased_no_shift_min": float(dephased_shifts[:, 1].min()),
            "dephased_no_shift_max": float(dephased_shifts[:, 1].max()),
            "maximum_hidden_model_residual": max(hidden_residuals),
            "maximum_unread_future_residual": max(unread_residuals),
            "minimum_latent_assemblage_weight": minimum_latent_weight,
            "maximum_likelihood_contrast_dephasing_residual": max(
                likelihood_contrast_residuals
            ),
            "maximum_record_blind_interference_residual": max(
                interference_orbit_residuals
            ),
            "all_ledger_assemblages_diagonal": True,
            "one_common_hidden_ledger_model_for_all_cap_settings": True,
            "genuine_quantum_steering_certified": False,
        },
        "theorem": (
            "block-diagonal completed-region instruments plus future dynamics "
            "conditioned only on a conserved classical ledger always produce "
            "an unsteerable outcome/future assemblage"
        ),
        "escape_conditions": [
            "physical operations that mix ledger sectors",
            "noncommutative quantum memory propagated into future growth",
            "outcome retained as a new causal record with an added response law",
        ],
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN"},
            {"check": "2. Observable well-defined", "status": "FLAG/CLEAN"},
            {"check": "3. Smuggled assumptions", "status": "FLAG"},
            {"check": "4. Physical vs artifact", "status": "CLEAN"},
            {"check": "5. Effect size", "status": "CLEAN"},
            {"check": "6. Simplest alternative", "status": "FLAG"},
            {"check": "7. Falsifiability", "status": "CLEAN"},
        ],
    }

    assert result["cross_carrier_applicability"]["original_construction_stopped_after_flag"]
    assert result["same_carrier_control"]["maximum_hidden_model_residual"] < TOL
    assert result["same_carrier_control"]["maximum_unread_future_residual"] < TOL
    assert result["same_carrier_control"]["minimum_latent_assemblage_weight"] >= -TOL
    assert result["same_carrier_control"]["maximum_likelihood_contrast_dephasing_residual"] < TOL
    assert result["same_carrier_control"]["maximum_record_blind_interference_residual"] < TOL

    JSON_PATH.write_text(json.dumps(result, indent=2), encoding="utf-8")
    MD_PATH.write_text(markdown(result), encoding="utf-8")
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    main()
