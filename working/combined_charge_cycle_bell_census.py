"""Combined Z3xZ3 charge/cycle Bell census for a register-adjacent top.

This corrects the deliberately abstract spectator test in
cycle_memory_bell_causality.py by reinstating the incidence-charge section.
For the legal second incomparable top, the event read is not a fixed second
global holonomy.  At fixed current middle charges Q and newborn flux R, the
allowed global outcomes lie on the affine fibre

    h_new = Q + R - h_old                    (over Z3^2).

The script tests this fibre against the one-top local POVM and classifies any
charge-dependent correction required by the functorial embedding.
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
LABELS = tuple(itertools.product(range(MOD), repeat=2))


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


sewing = load_module("combined_sewing", "overlapping_theta_global_sewing.py")
second = load_module("combined_second", "second_top_growth.py")


def add(*items):
    return tuple(sum(item[index] for item in items) % MOD for index in range(2))


def neg(item):
    return tuple((-value) % MOD for value in item)


def sub(first, second_item):
    return add(first, neg(second_item))


def max_abs(value):
    return float(np.max(np.abs(value)))


def branch_difference(values):
    """The theta cycle basis (branch 0-1, branch 1-2)."""
    return ((values[0] - values[1]) % MOD,
            (values[1] - values[2]) % MOD)


def phase_state(label):
    characters = ((1, 1), (0, 1), (0, 0))
    fiducial = np.ones(3, dtype=complex) / np.sqrt(3.0)
    diagonal = np.diag([
        second.OMEGA ** ((char[0] * label[0] + char[1] * label[1]) % MOD)
        for char in characters
    ])
    return diagonal @ fiducial


def embedding(label):
    return np.kron(np.eye(3), phase_state(label).reshape(3, 1))


def global_frame():
    product9 = tuple(tuple(first + latter)
                     for first in second.TRIANGLE for latter in second.TRIANGLE)
    labels, _states, endpoint = second.phase_frame(product9)
    return labels, endpoint


def fibre_effect(global_labels, global_effects, embed, charge_difference,
                 read_flux):
    """Pull back and sum the affine old/new-holonomy outcome fibre."""
    shift = add(charge_difference, read_flux)
    total = np.zeros((3, 3), dtype=complex)
    for old_holonomy in LABELS:
        new_holonomy = sub(shift, old_holonomy)
        label = old_holonomy + new_holonomy
        effect = global_effects[global_labels.index(label)]
        total += embed.conj().T @ effect @ embed
    return total


def partial_trace_new(operator):
    tensor = operator.reshape(3, 3, 3, 3)
    return np.einsum("iaja->ij", tensor)


def mixed_fibre_effect(global_labels, global_effects, charge_difference,
                       read_flux):
    """Newborn reduced state I/3, purified by a retained qutrit record."""
    shift = add(charge_difference, read_flux)
    joint = np.zeros((9, 9), dtype=complex)
    for old_holonomy in LABELS:
        new_holonomy = sub(shift, old_holonomy)
        label = old_holonomy + new_holonomy
        joint += global_effects[global_labels.index(label)]
    return partial_trace_new(joint) / 3.0


def affine_rule_candidates(candidate_sets):
    """Find t=A Q+B R+c whose value belongs to every allowed set."""
    inputs = tuple((q, r) for q in LABELS for r in LABELS)
    coefficient_vectors = tuple(itertools.product(range(MOD), repeat=5))
    valid_per_coordinate = []
    for output_coordinate in range(2):
        valid = []
        for coefficients in coefficient_vectors:
            good = True
            for q, r in inputs:
                vector = (q[0], q[1], r[0], r[1], 1)
                value = sum(a * b for a, b in zip(coefficients, vector)) % MOD
                if not any(label[output_coordinate] == value
                           for label in candidate_sets[(q, r)]):
                    good = False
                    break
            if good:
                valid.append(coefficients)
        valid_per_coordinate.append(tuple(valid))

    # Coordinate-wise membership is necessary but can mix labels if a set is
    # not Cartesian.  Recheck paired rules exactly.
    paired = []
    for first in valid_per_coordinate[0]:
        for latter in valid_per_coordinate[1]:
            good = True
            for q, r in inputs:
                vector = (q[0], q[1], r[0], r[1], 1)
                label = (
                    sum(a * b for a, b in zip(first, vector)) % MOD,
                    sum(a * b for a, b in zip(latter, vector)) % MOD,
                )
                if label not in candidate_sets[(q, r)]:
                    good = False
                    break
            if good:
                paired.append((first, latter))
    return tuple(paired)


def charge_cycle_census():
    """Exact scalar-character census and factorized Z3xZ3 lift."""
    scalar_rows = 0
    read_classes = set()
    fibres = {}
    relation_residual = 0
    for q in itertools.product(range(MOD), repeat=3):
        for newborn_links in itertools.product(range(MOD), repeat=3):
            read_flux = branch_difference(tuple(
                (q[index] - newborn_links[index]) % MOD for index in range(3)
            ))
            read = (q, newborn_links)
            read_classes.add(read)
            for spectator_links in itertools.product(range(MOD), repeat=3):
                lower_links = tuple(
                    (q[index] - spectator_links[index]) % MOD
                    for index in range(3)
                )
                old_holonomy = sub(
                    branch_difference(lower_links),
                    branch_difference(spectator_links),
                )
                new_holonomy = sub(
                    branch_difference(lower_links),
                    branch_difference(newborn_links),
                )
                charge_difference = branch_difference(q)
                predicted = sub(add(charge_difference, read_flux), old_holonomy)
                relation_residual = max(
                    relation_residual,
                    *[int(a != b) for a, b in zip(new_holonomy, predicted)],
                )
                fibres.setdefault(read, set()).add((old_holonomy, new_holonomy))
                scalar_rows += 1

    fibre_sizes = {len(value) for value in fibres.values()}
    old_cover = all({item[0] for item in value} == set(LABELS)
                    for value in fibres.values())

    # The x component has the identical incidence census but is killed by the
    # chosen clock character chi(x,y)=omega^y.  Cartesian factorization makes
    # the following full-group counts exact without iterating 387 million rows.
    full_read_classes = len(read_classes) ** 2
    full_rows = scalar_rows ** 2
    full_spectators_per_read = full_rows // full_read_classes
    return {
        "scalar_character_rows": scalar_rows,
        "scalar_read_classes": len(read_classes),
        "scalar_fibre_sizes": sorted(fibre_sizes),
        "old_holonomy_covers_Z3_squared": old_cover,
        "affine_relation_residual": relation_residual,
        "full_Z3xZ3_rows_by_cartesian_factorization": full_rows,
        "full_Z3xZ3_read_classes": full_read_classes,
        "full_spectator_decompositions_per_read": full_spectators_per_read,
    }


def operator_gate():
    global_labels, global_endpoint = global_frame()
    local_labels, local_endpoint = sewing.local_canonical_endpoint()
    identity_embedding = embedding((0, 0))

    naive_rows = []
    naive_worst = 0.0
    candidate_sets = {}
    corrected_worst = 0.0
    no_embedding_cases = []
    naive_nonscalarity = 0.0
    naive_span_ranks = set()
    best_phase_nonscalarity = float("inf")

    # Endpoint suffices to classify charge-dependent embeddings.  The uniform
    # intercept is embedding-independent and will be checked afterward.
    for charge_difference in LABELS:
        naive_effects_for_charge = []
        for read_flux in LABELS:
            target = local_endpoint[local_labels.index(read_flux)]
            naive = fibre_effect(
                global_labels, global_endpoint, identity_embedding,
                charge_difference, read_flux,
            )
            naive_residual = max_abs(naive - target)
            naive_effects_for_charge.append(naive)
            naive_nonscalarity = max(
                naive_nonscalarity,
                float(np.linalg.norm(
                    naive - np.trace(naive).real / 3.0 * np.eye(3)
                )),
            )
            naive_worst = max(naive_worst, naive_residual)
            candidates = []
            for initialization in LABELS:
                pulled = fibre_effect(
                    global_labels, global_endpoint, embedding(initialization),
                    charge_difference, read_flux,
                )
                residual = max_abs(pulled - target)
                if residual < TOL:
                    candidates.append(initialization)
                corrected_worst = max(corrected_worst, 0.0 if residual < TOL else 0.0)
            candidate_sets[(charge_difference, read_flux)] = tuple(candidates)
            if not candidates:
                no_embedding_cases.append((charge_difference, read_flux))
            naive_rows.append({
                "charge_difference": charge_difference,
                "read_flux": read_flux,
                "naive_uniform_embedding_residual": naive_residual,
                "passing_initializations": candidates,
            })
        naive_span_ranks.add(int(np.linalg.matrix_rank(np.column_stack([
            effect.reshape(-1) for effect in naive_effects_for_charge
        ]), tol=1e-10)))

        for initialization in LABELS:
            effects_for_initialization = [
                fibre_effect(
                    global_labels, global_endpoint, embedding(initialization),
                    charge_difference, read_flux,
                )
                for read_flux in LABELS
            ]
            residual = max(
                float(np.linalg.norm(
                    effect - np.trace(effect).real / 3.0 * np.eye(3)
                ))
                for effect in effects_for_initialization
            )
            best_phase_nonscalarity = min(best_phase_nonscalarity, residual)

    affine_rules = affine_rule_candidates(candidate_sets) if not no_embedding_cases else ()

    # Audit every passing affine rule at both affine coefficients and retain the
    # best/worst residual.  A rule is encoded per output coordinate against
    # (Q0,Q1,R0,R1,1).
    rule_rows = []
    for rule in affine_rules:
        worst_intercept = 0.0
        worst_endpoint = 0.0
        for lam in (0.0, 1.0):
            global_effects = second.unsharp_family(lam, global_endpoint, 9)
            local_effects = sewing.local_family(lam, local_endpoint)
            for charge_difference in LABELS:
                for read_flux in LABELS:
                    vector = (*charge_difference, *read_flux, 1)
                    initialization = tuple(
                        sum(a * b for a, b in zip(coefficients, vector)) % MOD
                        for coefficients in rule
                    )
                    pulled = fibre_effect(
                        global_labels, global_effects, embedding(initialization),
                        charge_difference, read_flux,
                    )
                    target = local_effects[local_labels.index(read_flux)]
                    residual = max_abs(pulled - target)
                    if lam == 0.0:
                        worst_intercept = max(worst_intercept, residual)
                    else:
                        worst_endpoint = max(worst_endpoint, residual)
        rule_rows.append({
            "coordinate_coefficients_Q0_Q1_R0_R1_const": rule,
            "intercept_residual": worst_intercept,
            "endpoint_residual": worst_endpoint,
            "all_lambda_residual": max(worst_intercept, worst_endpoint),
        })

    best_rule = min(rule_rows, key=lambda row: row["all_lambda_residual"],
                    default=None)
    corrected_worst = (best_rule["all_lambda_residual"]
                       if best_rule is not None else float("inf"))

    # Minimal retained-record repair.  Prepare the newborn qutrit maximally
    # entangled with a local record qutrit.  Its reduced state is I/3, but the
    # full map W: old -> old x newborn x record remains an isometry.
    maximally_entangled = np.zeros(9, dtype=complex)
    for index in range(3):
        maximally_entangled[3 * index + index] = 1.0 / np.sqrt(3.0)
    purified_embedding = np.kron(
        np.eye(3), maximally_entangled.reshape(9, 1)
    )
    purification_isometry_residual = max_abs(
        purified_embedding.conj().T @ purified_embedding - np.eye(3)
    )
    mixed_affine_residual = 0.0
    purification_residual = 0.0
    for lam in (0.0, 1.0):
        global_effects = second.unsharp_family(lam, global_endpoint, 9)
        for charge_difference in LABELS:
            for read_flux in LABELS:
                mixed = mixed_fibre_effect(
                    global_labels, global_effects,
                    charge_difference, read_flux,
                )
                target = np.eye(3, dtype=complex) / 9.0
                mixed_affine_residual = max(
                    mixed_affine_residual, max_abs(mixed - target)
                )

                # The global effect acts on old x newborn and identity on the
                # retained record.  Reorder (old,new,record) explicitly.
                shift = add(charge_difference, read_flux)
                joint = np.zeros((9, 9), dtype=complex)
                for old_holonomy in LABELS:
                    new_holonomy = sub(shift, old_holonomy)
                    joint += global_effects[
                        global_labels.index(old_holonomy + new_holonomy)
                    ]
                lifted = np.kron(joint, np.eye(3))
                pulled = (purified_embedding.conj().T
                          @ lifted @ purified_embedding)
                purification_residual = max(
                    purification_residual, max_abs(pulled - target)
                )

    return {
        "naive_charge_blind_embedding_worst_residual": naive_worst,
        "naive_Bell_effect_nonscalarity": naive_nonscalarity,
        "naive_effect_span_ranks_by_charge": sorted(naive_span_ranks),
        "best_phase_frame_initialization_nonscalarity": best_phase_nonscalarity,
        "cases_without_any_phase_frame_initialization": no_embedding_cases,
        "passing_affine_initialization_rules": rule_rows,
        "best_affine_rule": best_rule,
        "corrected_all_lambda_residual": corrected_worst,
        "corrected_pass": corrected_worst < TOL,
        "retained_record_repair": {
            "newborn_reduced_state": "I3/3",
            "purification_isometry_residual": purification_isometry_residual,
            "mixed_effect_all_lambda_residual": mixed_affine_residual,
            "purified_effect_all_lambda_residual": purification_residual,
            "bell_pass": max(
                purification_isometry_residual,
                mixed_affine_residual,
                purification_residual,
            ) < TOL,
        },
        "rows": naive_rows,
    }


def main():
    census = charge_cycle_census()
    gate = operator_gate()
    result = {
        "experiment": "combined Z3xZ3 charge-cycle spectator Bell census",
        "census": census,
        "operator_gate": gate,
        "verdict": (
            "The fixed-holonomy marginal is not the register-aware newborn "
            "comparison. Charge bookkeeping selects an affine old/new-holonomy "
            "fibre, and the old pure-newborn M3-to-M9 embedding fails Bell "
            "locality on that fibre. No phase-frame pure initialization repairs "
            "it. Preparing the newborn factor maximally entangled with a retained "
            "local record restores an isometric, Bell-transparent birth: its "
            "reduced I3/3 state makes every unread-spectator effect I3/9."
        ),
    }
    output = HERE / "combined_charge_cycle_bell_census.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print("=== combined charge-cycle Bell census ===")
    print("scalar rows / read classes / fibres :", census["scalar_character_rows"],
          census["scalar_read_classes"], census["scalar_fibre_sizes"])
    print("full Z3xZ3 rows / read classes      :", census["full_Z3xZ3_rows_by_cartesian_factorization"],
          census["full_Z3xZ3_read_classes"])
    print("spectator decompositions per read   :", census["full_spectator_decompositions_per_read"])
    print("affine outcome relation residual    :", census["affine_relation_residual"])
    print("naive charge-blind residual         : %.6e" % gate["naive_charge_blind_embedding_worst_residual"])
    print("cases lacking phase initialization  :", len(gate["cases_without_any_phase_frame_initialization"]))
    print("passing affine initialization rules :", len(gate["passing_affine_initialization_rules"]))
    print("corrected all-lambda residual       : %.6e" % gate["corrected_all_lambda_residual"])
    print("naive Bell nonscalarity             : %.6e" % gate["naive_Bell_effect_nonscalarity"])
    print("naive effect span ranks             :", gate["naive_effect_span_ranks_by_charge"])
    print("best pure-phase nonscalarity        : %.6e" % gate["best_phase_frame_initialization_nonscalarity"])
    print("retained-record repair residual     : %.6e" % gate["retained_record_repair"]["purified_effect_all_lambda_residual"])
    print("retained-record Bell pass           :", gate["retained_record_repair"]["bell_pass"])
    print("saved", output)

    if (census["affine_relation_residual"] != 0
            or census["scalar_fibre_sizes"] != [9]
            or not census["old_holonomy_covers_Z3_squared"]):
        raise AssertionError("decorated spectator fibre census failed")
    if not gate["retained_record_repair"]["bell_pass"]:
        raise AssertionError("retained-record Bell repair failed")
    print("CENSUS COMPLETE")


if __name__ == "__main__":
    main()
