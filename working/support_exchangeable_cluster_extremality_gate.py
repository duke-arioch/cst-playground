"""Cluster/extremality gate for the exchangeable three-label CST state.

The four-top gate left the infinite exchangeable equality state in the
triangle conv{U3,U2,U1}.  This script asks whether the already-certified
append/cap maps imply cluster decomposition, and whether clustering selects a
point of that triangle.  All central calculations are exact Fractions.

The important control is that (x,z) are only one-block moments.  A single
extremal de Finetti orbit and a nontrivial mixture of orbit phases can have the
same (x,z), while separated four- and six-point equality reads distinguish
them.
"""

from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
JSON_PATH = HERE / "support_exchangeable_cluster_extremality_gate.json"
MD_PATH = HERE / "support_exchangeable_cluster_extremality_gate_result.md"


def q2(point):
    return sum(value * value for value in point)


def q3(point):
    return sum(value * value * value for value in point)


def expectation(measure, observable):
    return sum(weight * observable(point) for weight, point in measure)


def connected_correlations(measure):
    """Separated equality correlations in an exchangeable de Finetti state.

    E12 is 1[X1=X2] and T123 is 1[X1=X2=X3].  Conditional independence at
    fixed p gives the connected correlations as variances/covariance of q2
    and q3 under the de Finetti measure.
    """
    mean2 = expectation(measure, q2)
    mean3 = expectation(measure, q3)
    second22 = expectation(measure, lambda point: q2(point) ** 2)
    second33 = expectation(measure, lambda point: q3(point) ** 2)
    second23 = expectation(measure, lambda point: q2(point) * q3(point))
    return {
        "x": mean2,
        "z": mean3,
        "E_E12_E34": second22,
        "E_T123_T456": second33,
        "E_E12_T345": second23,
        "connected_E12_E34": second22 - mean2 ** 2,
        "connected_T123_T456": second33 - mean3 ** 2,
        "connected_E12_T345": second23 - mean2 * mean3,
    }


def unique_permutations(point):
    return tuple(sorted(set(itertools.permutations(point))))


def invariant_orbit_measure(point):
    orbit = unique_permutations(point)
    weight = Fraction(1, len(orbit))
    return tuple((weight, member) for member in orbit)


def label_sensitive_covariance(invariant_measure, label=0):
    """Cov(1[X1=label],1[X2=label]); a gauge-sensitive control only."""
    mean = expectation(invariant_measure, lambda point: point[label])
    second = expectation(invariant_measure, lambda point: point[label] ** 2)
    return mean, second - mean ** 2


def fraction_record(value):
    return {"exact": str(value), "float": float(value)}


def correlations_record(values):
    return {name: fraction_record(value) for name, value in values.items()}


def discriminant_from_moments(x, z):
    # p_i are the roots of t^3 - t^2 + e2 t - e3.
    e2 = (1 - x) / 2
    e3 = (2 * z - 3 * x + 1) / 6
    discriminant = (
        e2 ** 2 - 4 * e2 ** 3 - 4 * e3
        - 27 * e3 ** 2 + 18 * e2 * e3
    )
    return e2, e3, discriminant


def main():
    with (HERE / "support_AFG_collective_evaluation_state_gate.json").open() as handle:
        collective = json.load(handle)
    with (HERE / "support_completed_carrier_commutant_gate.json").open() as handle:
        completed = json.load(handle)

    q_residual = collective["resolved_append_audit"]["Q_raw_coisometry_residual"]
    factor_residual = completed["reachability"][
        "Kt_sector_internal_factorization_residual"
    ]
    conditioned_residual = completed["reachability"][
        "maximum_conditioned_internal_state_residual"
    ]
    assert q_residual < 1e-12
    assert factor_residual < 1e-12
    assert conditioned_residual < 1e-12
    assert not completed["reachability"][
        "existing_cap_populates_internal_coherence"
    ]

    u3 = (Fraction(1, 3),) * 3
    u2 = (Fraction(1, 2), Fraction(1, 2), Fraction(0))
    u1 = (Fraction(1), Fraction(0), Fraction(0))
    phases = {"U3": u3, "U2": u2, "U1": u1}

    # Same-(x,z) discriminator.
    point = (Fraction(3, 5), Fraction(3, 10), Fraction(1, 10))
    extremal = ((Fraction(1), point),)
    mixture_weights = {
        "U3": Fraction(243, 500),
        "U2": Fraction(54, 125),
        "U1": Fraction(41, 500),
    }
    mixture = tuple((mixture_weights[name], phases[name]) for name in phases)
    extremal_corr = connected_correlations(extremal)
    mixture_corr = connected_correlations(mixture)
    assert extremal_corr["x"] == mixture_corr["x"] == Fraction(23, 50)
    assert extremal_corr["z"] == mixture_corr["z"] == Fraction(61, 250)
    assert extremal_corr["connected_E12_E34"] == 0
    assert extremal_corr["connected_T123_T456"] == 0
    assert mixture_corr["connected_E12_E34"] == Fraction(81, 2500)
    assert mixture_corr["connected_T123_T456"] == Fraction(6933, 125000)
    assert mixture_corr["connected_E12_T345"] == Fraction(522, 12500)

    # Symmetrizing one fixed frequency vector over its S3 orbit is an extreme
    # invariant measure.  Equality reads are orbit invariants and cluster;
    # the raw label indicator retains the symmetry-breaking order parameter.
    orbit = invariant_orbit_measure(point)
    label_mean, label_covariance = label_sensitive_covariance(orbit)
    assert label_mean == Fraction(1, 3)
    assert label_covariance == Fraction(19, 450)
    assert label_covariance == extremal_corr["x"] / 3 - Fraction(1, 9)

    phase_records = {}
    for name, phase in phases.items():
        phase_orbit = invariant_orbit_measure(phase)
        raw_mean, raw_covariance = label_sensitive_covariance(phase_orbit)
        invariant_corr = connected_correlations(((Fraction(1), phase),))
        phase_records[name] = {
            "representative_p": [str(value) for value in phase],
            "x": fraction_record(q2(phase)),
            "z": fraction_record(q3(phase)),
            "gauge_invariant_equality_clustering": (
                invariant_corr["connected_E12_E34"] == 0
                and invariant_corr["connected_T123_T456"] == 0
            ),
            "raw_label_mean": fraction_record(raw_mean),
            "raw_label_connected_correlation": fraction_record(raw_covariance),
            "raw_label_clustering": raw_covariance == 0,
        }
    assert phase_records["U2"]["gauge_invariant_equality_clustering"]
    assert not phase_records["U2"]["raw_label_clustering"]
    assert phase_records["U3"]["raw_label_clustering"]

    # The extremal invariant phase space is still two-dimensional.  The
    # Jacobian of (p1,p2)->(q2,q3), with p3=1-p1-p2, is
    # 6(p1-p3)(p2-p3)(p2-p1), nonzero for a generic three-distinct point.
    p1, p2, p3 = point
    jacobian = 6 * (p1 - p3) * (p2 - p3) * (p2 - p1)
    e2, e3, discriminant = discriminant_from_moments(q2(point), q3(point))
    direct_discriminant = (
        (p1 - p2) ** 2 * (p1 - p3) ** 2 * (p2 - p3) ** 2
    )
    assert jacobian == Fraction(-9, 50)
    assert discriminant == direct_discriminant == Fraction(9, 10000)

    result = {
        "experiment": "exchangeable cluster decomposition and extremality gate",
        "verdict": (
            "existing append/cap architecture preserves rather than selects the "
            "de Finetti state; gauge-invariant tail clustering removes mixtures but "
            "leaves a two-dimensional continuum of extremal orbit phases and "
            "does not exclude U2"
        ),
        "premortem": [
            {"check": "1. Analytical test first", "status": "CLEAN",
             "note": "de Finetti factorization gives the correlators exactly"},
            {"check": "2. Observable well-defined", "status": "CLEAN",
             "note": "equality reads are physical; label occupancy is only a gauge-sensitive control"},
            {"check": "3. Smuggled assumptions", "status": "CLEAN",
             "note": "clustering and unbroken symmetry are tested separately, not installed"},
            {"check": "4. Physical vs artifact", "status": "CLEAN",
             "note": "no sampling or update-order algorithm enters"},
            {"check": "5. Effect size", "status": "CLEAN",
             "note": "all connected correlators are exact rational numbers"},
            {"check": "6. Simplest alternative", "status": "CLEAN",
             "note": "ordinary de Finetti mixing is the explicit null model"},
            {"check": "7. Falsifiability", "status": "CLEAN",
             "note": "any nonzero separated equality correlator rejects extremality"},
        ],
        "observables": {
            "E12": "1[X1=X2]",
            "T123": "1[X1=X2=X3]",
            "x": "E_mu[sum_a p_a^2]",
            "z": "E_mu[sum_a p_a^3]",
            "connected_E12_E34": "Var_mu(sum_a p_a^2)",
            "connected_T123_T456": "Var_mu(sum_a p_a^3)",
            "connected_E12_T345": "Cov_mu(sum_a p_a^2,sum_a p_a^3)",
            "separation_scope": (
                "disjoint exchangeable top blocks sharing a causal base; this "
                "is tail triviality, not a derived large-spacetime-distance limit"
            ),
        },
        "same_xz_discriminator": {
            "representative_extremal_p": [str(value) for value in point],
            "mixture_weights_U3_U2_U1": {
                name: fraction_record(weight)
                for name, weight in mixture_weights.items()
            },
            "extremal_correlations": correlations_record(extremal_corr),
            "mixture_correlations": correlations_record(mixture_corr),
            "same_x_and_z": True,
            "separated_correlations_distinguish_them": True,
        },
        "extremal_phase_space": {
            "classification": (
                "extreme S3-invariant de Finetti measures are uniform measures "
                "on one S3 orbit of a frequency vector p"
            ),
            "orbit_space": "Delta_2 / S3",
            "moment_map": "p -> (sum p_a^2, sum p_a^3)",
            "generic_jacobian_formula": "6(p1-p3)(p2-p3)(p2-p1)",
            "test_point_jacobian": fraction_record(jacobian),
            "test_point_e2": fraction_record(e2),
            "test_point_e3": fraction_record(e3),
            "test_point_cubic_discriminant": fraction_record(discriminant),
            "local_dimension": 2,
            "moment_image_is_convex_triangle": False,
            "cubic_for_recovery": "t^3-t^2+((1-x)/2)t-(2z-3x+1)/6",
        },
        "distinguished_phases": phase_records,
        "gauge_sensitive_control": {
            "formula_for_S3_orbit_phase": "Cov(1[X1=a],1[X2=a])=(3x-1)/9",
            "test_point_label_mean": fraction_record(label_mean),
            "test_point_connected_correlation": fraction_record(label_covariance),
            "interpretation": (
                "demanding raw-label clustering selects U3, but this treats the "
                "decoration label as observable or forbids spontaneous label "
                "symmetry breaking; it is not a gauge-invariant CST consequence"
            ),
        },
        "inherited_append_cap_audit": {
            "Q_raw_coisometry_residual": q_residual,
            "Kt_sector_internal_factorization_residual": factor_residual,
            "maximum_conditioned_internal_state_residual": conditioned_residual,
            "existing_cap_populates_internal_coherence": False,
            "consequence": (
                "the certified append/cap operations accept and transport any "
                "internal de Finetti state, including mixtures and U2"
            ),
        },
        "decision": {
            "cluster_decomposition_already_implied": False,
            "extremality_already_implied": False,
            "geometric_large_distance_cluster_test_available": False,
            "gauge_invariant_clustering_excludes_mixtures": True,
            "gauge_invariant_clustering_excludes_U2": False,
            "raw_label_clustering_selects_U3": True,
            "raw_label_clustering_is_currently_physical": False,
            "diagonal_equality_state_freedom_after_physical_clustering_dimension": 2,
            "coherent_collective_state_sector_tested_here": False,
            "new_state_selection_axiom_installed": False,
        },
    }

    JSON_PATH.write_text(json.dumps(result, indent=2) + "\n")

    md = fr"""# Exchangeable cluster/extremality gate

## Verdict

**The existing append/cap architecture does not imply exchangeable tail
clustering or extremality.**  If gauge-invariant disjoint-block clustering is
imposed as a state condition, it removes de Finetti mixtures but leaves the full
two-dimensional continuum of extremal orbit phases
`Delta_2 / S3`.  In particular, the latent-pair phase `U2` passes.

The only tested condition that selects `U3` is clustering of a *raw label
occupancy*.  That read is not gauge invariant in the current CST
interpretation.  Using it would amount to making the decoration frame
physical, or separately forbidding spontaneous label-symmetry breaking.

## Why `(x,z)` is insufficient

For a de Finetti frequency vector `p`, define

\[
 q_2(p)=\sum_a p_a^2,\qquad q_3(p)=\sum_a p_a^3.
\]

Then `x=E_mu[q2]` and `z=E_mu[q3]`.  For disjoint blocks,

\[
 \langle E_{{12}}E_{{34}}\rangle_c=\operatorname{{Var}}_\mu(q_2),\quad
 \langle T_{{123}}T_{{456}}\rangle_c=\operatorname{{Var}}_\mu(q_3),\quad
 \langle E_{{12}}T_{{345}}\rangle_c=\operatorname{{Cov}}_\mu(q_2,q_3).
\]

The extremal orbit phase represented by
`p=(3/5,3/10,1/10)` and the mixture

\[
 {{243\over500}}U_3+{{54\over125}}U_2+{{41\over500}}U_1
\]

have exactly the same
`(x,z)=(23/50,61/250)`.  The extremal phase has all three connected
correlators zero.  The mixture instead has

\[
 \operatorname{{Var}}(q_2)={mixture_corr['connected_E12_E34']},\quad
 \operatorname{{Var}}(q_3)={mixture_corr['connected_T123_T456']},\quad
 \operatorname{{Cov}}(q_2,q_3)={mixture_corr['connected_E12_T345']}.
\]

Thus a clustering gate genuinely needs separated four- and six-top reads;
no point in the `(x,z)` triangle is intrinsically "mixed" or "extremal."

Here "separated" means disjoint blocks in the exchangeable top index.  The
tops still share a causal base and the construction has no distance parameter
to send to infinity.  This is therefore an exact tail-triviality/ergodicity
test, not yet a macroscopic spacetime cluster-decomposition theorem.

## What physical clustering classifies

An extreme `S3`-invariant exchangeable state is the uniform measure on the
permutation orbit of one vector `p`.  Equality observables depend only on the
orbit, so each such phase clusters.  The orbit space `Delta_2/S3` is still
two-dimensional.  Indeed the Jacobian of the moment map is

\[
 {{\partial(q_2,q_3)\over\partial(p_1,p_2)}}
 =6(p_1-p_3)(p_2-p_3)(p_2-p_1),
\]

which is `{jacobian}` at the test point.  So extremality changes the convex
geometry from the moment triangle to its nonconvex moment image, but does not
reduce the number of continuous state coordinates.

The three previously distinguished phases all pass equality clustering:

| phase | `(x,z)` | equality clustering | raw-label covariance |
|---|---:|---:|---:|
| `U3` | `(1/3,1/9)` | pass | `0` |
| `U2` | `(1/2,1/4)` | pass | `1/18` |
| `U1` | `(1,1)` | pass | `2/9` |

For a symmetrized orbit phase,

\[
 \langle 1[X_1=a]1[X_2=a]\rangle_c={{3x-1\over9}}.
\]

It vanishes only at `U3`.  This is the ordinary order parameter for an
unbroken label-symmetric pure phase, not a relational equality observable.
It cannot be used as a CST selection rule unless the label frame is promoted
from gauge/reference data to physical data.

## Does append/cap force clustering?

No.  The inherited machine audits give:

* `Q_raw` coisometry residual `{q_residual:.3e}`;
* `K_t = K_sector tensor I_internal` residual `{factor_residual:.3e}`;
* conditioned cap preservation residual `{conditioned_residual:.3e}`;
* existing caps create no internal coherence.

These maps accept and transport the internal state.  They preserve both an
extremal orbit phase and an arbitrary de Finetti mixture, including its
long-range connected correlations.  Therefore cluster decomposition is not
hidden in the current append or cap construction.

## Decision

1. Do **not** claim that exchangeability, append consistency, or caps select
   the uniform state.
2. `U2` remains a physically admissible tail-clustered phase under the current
   gauge-invariant observable algebra.
3. Treat physical cluster decomposition, if adopted, as a cosmological
   state-sector condition.  It removes classical mixtures but selects no
   particular extremal phase.
4. Keep the stronger "unbroken `S3` pure phase" branch separate.  It selects
   `U3`, but it is new state input unless a retained relational label frame
   becomes observable.

No new axiom or response kernel was installed.

Scope: this gate classifies the exchangeable diagonal equality sector.  It
does not reduce the larger coherent state space of the collective
`4 C + 3 M3` algebra; a quantum de Finetti analysis of that sector would be a
separate problem.
"""
    MD_PATH.write_text(md)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
