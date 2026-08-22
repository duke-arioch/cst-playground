"""Finite-size transport under incidence-derived event mixtures.

Imports the explicit append-only sphere benchmark and the verified Fibonacci
tube-network instrument.  The equal-hazard 2->2 incidence fraction is used as
the central recoupling mixture; equally local and covariant flip-slow/fast laws
are mandatory sensitivity controls.

Time is measured in sweeps tau=t/N, because homogeneous covariance selects one
edge from N with probability 1/N per event.  The exact averaged update obeys
E_N = I + L_N/N, where L_N=sum_e(C_e-I), giving the natural local Poisson-jump
master equation in sweep time.  No physical seconds-per-sweep are asserted.
"""

from __future__ import annotations

import contextlib
import io
import runpy
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    incidence = runpy.run_path(str(HERE / "fusion_growth_incidence_rates.py"))
    network = runpy.run_path(str(HERE / "fusion_tube_causal_network.py"))

STATIC_KRAUS = network["STATIC_KRAUS"]
ADVANCE_KRAUS = network["KRAUS"]
plus = network["plus"]
zero = network["zero"]
one = network["one"]
embed_operator = network["embed_operator"]
partial_density = network["partial_density"]
product_vector = network["product_vector"]
summaries = incidence["summaries"]


def trace_norm_distance(difference):
    hermitian = (difference + difference.conj().T) / 2.0
    return 0.5 * float(np.sum(np.abs(np.linalg.eigvalsh(hermitian))))


def max_abs(value):
    return float(np.max(np.abs(value)))


MIXTURES = {
    name: float(summaries[name]["selected"][1])
    for name in ("flip-slow", "equal", "flip-fast")
}


class RingEvolution:
    def __init__(self, number, recoupling):
        self.number = number
        self.recoupling = recoupling
        self.static = []
        self.advance = []
        self.geometry_effect = []
        local_effect = STATIC_KRAUS[1].conj().T @ STATIC_KRAUS[1]
        for edge in range(number):
            sites = (edge, (edge + 1) % number)
            self.static.append([
                embed_operator(k, sites, number) for k in STATIC_KRAUS
            ])
            self.advance.append([
                embed_operator(k, sites, number) for k in ADVANCE_KRAUS
            ])
            self.geometry_effect.append(embed_operator(local_effect, sites, number))

    @staticmethod
    def apply_kraus(difference, kraus):
        return sum(k @ difference @ k.conj().T for k in kraus)

    def edge(self, difference, edge):
        return (
            (1.0 - self.recoupling)
            * self.apply_kraus(difference, self.static[edge])
            + self.recoupling
            * self.apply_kraus(difference, self.advance[edge])
        )

    def update(self, difference):
        return sum(self.edge(difference, edge) for edge in range(self.number)) \
            / self.number

    def generator(self, difference):
        return sum(
            self.edge(difference, edge) - difference
            for edge in range(self.number)
        )

    def local_profile(self, difference):
        return np.array([
            trace_norm_distance(partial_density(difference, (site,), self.number))
            for site in range(self.number)
        ])

    def activity_contrast(self, difference):
        return abs(float(np.mean([
            np.trace(effect @ difference).real for effect in self.geometry_effect
        ])))


def initial_difference(number):
    first = product_vector([zero] + [plus] * (number - 1))
    second = product_vector([one] + [plus] * (number - 1))
    return np.outer(first, first.conj()) - np.outer(second, second.conj())


def moments(profile):
    number = len(profile)
    distances = np.array([min(site, number - site) for site in range(number)])
    mass = float(np.sum(profile))
    radius2 = float(np.dot(distances ** 2, profile) / mass) if mass else 0.0
    return mass, radius2


print("=== incidence-derived recoupling mixtures ===")
for name, value in MIXTURES.items():
    print("%-9s r_F                             : %.6f" % (name, value))
if not (MIXTURES["flip-slow"] < MIXTURES["equal"] < MIXTURES["flip-fast"]):
    raise AssertionError("incidence sensitivity controls are not ordered")


print("\n=== exact sweep-time generator identity ===")
trial_evolution = RingEvolution(4, MIXTURES["equal"])
rng = np.random.default_rng(260325504)
trial = rng.normal(size=(16, 16)) + 1j * rng.normal(size=(16, 16))
trial = (trial + trial.conj().T) / 2.0
euler_residual = max_abs(
    trial_evolution.update(trial)
    - (trial + trial_evolution.generator(trial) / 4.0)
)
trace_generator_residual = abs(np.trace(trial_evolution.generator(trial)))
print("E_N - (I + L_N/N) residual           : %.3e" % euler_residual)
print("generator trace residual             : %.3e" % trace_generator_residual)
if max(euler_residual, trace_generator_residual) > 1e-10:
    raise AssertionError("averaged network lacks the local sweep-time generator")


print("\n=== finite-size sweep scaling ===")
SIZES = (4, 5, 6)
SWEEPS = (1, 2, 4)
results = {}
for name, recoupling in MIXTURES.items():
    for number in SIZES:
        evolution = RingEvolution(number, recoupling)
        difference = initial_difference(number)
        checkpoints = {sweep * number for sweep in SWEEPS}
        data = {}
        causal_residual = 0.0
        for event in range(max(checkpoints) + 1):
            profile = evolution.local_profile(difference)
            if event <= 2:
                for site, value in enumerate(profile):
                    if min(site, number - site) > event:
                        causal_residual = max(causal_residual, value)
            if event in checkpoints:
                mass, radius2 = moments(profile)
                data[event // number] = {
                    "global": trace_norm_distance(difference),
                    "mass": mass,
                    "radius2": radius2,
                    "activity": evolution.activity_contrast(difference),
                    "opposite": profile[number // 2],
                }
            difference = evolution.update(difference)
        results[(name, number)] = data
        print("%-9s N=%d cone=%.1e" % (name, number, causal_residual), end="")
        for sweep in SWEEPS:
            item = data[sweep]
            print(" | tau=%d D=%.4f R2=%.4f A=%.4f" %
                  (sweep, item["global"], item["radius2"], item["activity"]),
                  end="")
        print()
        if causal_residual > 1e-10:
            raise AssertionError("finite-size mixture violated the causal cone")


print("\n=== rate sensitivity and size trend ===")
for name in MIXTURES:
    radius_values = [results[(name, number)][2]["radius2"] for number in SIZES]
    distance_values = [results[(name, number)][2]["global"] for number in SIZES]
    print("%-9s tau=2 R2 N=4/5/6             : %s" %
          (name, " ".join("%.6f" % value for value in radius_values)))
    print("%-9s tau=2 D  N=4/5/6             : %s" %
          ("", " ".join("%.6f" % value for value in distance_values)))

slow_radius = results[("flip-slow", 6)][2]["radius2"]
equal_radius = results[("equal", 6)][2]["radius2"]
fast_radius = results[("flip-fast", 6)][2]["radius2"]
sensitivity = max(slow_radius, equal_radius, fast_radius) - min(
    slow_radius, equal_radius, fast_radius
)
print("N=6 tau=2 transport sensitivity      : %.6f" % sensitivity)
if sensitivity < 1e-4:
    raise AssertionError("unselected incidence hazards do not affect transport")


print("\nVERDICT")
print("Uniform edge choice gives the exact local sweep-time generator")
print("L_N=sum_e(C_e-I).  All incidence mixtures remain causal, but their")
print("finite-size transport and decoherence differ measurably.  Consequently")
print("there is not yet a parameter-free hydrodynamic prediction: actual incidence")
print("counts supply a benchmark r_F, while a further dynamical principle must")
print("select the per-closure hazard ratios before a continuum coefficient is")
print("physical.  The tables above are the finite-size baseline for that test.")
print("ALL CHECKS PASSED")
