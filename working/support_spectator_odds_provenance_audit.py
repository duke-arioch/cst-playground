"""Exact semantic controls, not a native occurrence law or new physics.

Reconstruct the fixed-total-charge uniform split and its retained transport
records. Diagnostic local filters are supplied, not programme operations.
No optimizer, random scan, or upstream generator is used.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
G = list(product(range(3), repeat=2))
NEG = [G.index(tuple((-x) % 3 for x in a)) for a in G]
checks = {}


def check(name, value):
    checks[name] = bool(value)
    if not value:
        raise AssertionError(name)


def reduced(vector, kept):
    out = {}
    for x, ax in vector.items():
        for y, ay in vector.items():
            if all(x[i] == y[i] for i in range(len(x)) if i not in kept):
                key = (tuple(x[i] for i in kept), tuple(y[i] for i in kept))
                out[key] = out.get(key, Q(0)) + ax * ay
    return {k: v for k, v in out.items() if v}


def purity(rho):
    return sum(v * rho.get((y, x), 0) for (x, y), v in rho.items())


def marginal_a(rho):
    out = {}
    for ((a, b), (c, d)), v in rho.items():
        if b == d:
            out[a, c] = out.get((a, c), Q(0)) + v
    return {k: v for k, v in out.items() if v}


def k(r, b):
    # Full-support binary diagonal filter: amplitudes 4/5 and 3/5 swap.
    return Q(4 if ((r == 0) == (b == 0)) else 3, 5)


def branch(rho, r):
    return {(x, y): v * k(r, x[1]) * k(r, y[1])
            for (x, y), v in rho.items()}


def main():
    split = {(a, NEG[a]): Q(1, 3) for a in range(9)}
    coherent = reduced(split, (0, 1))
    # Two native T maps copy each live character into a new retained edge.
    transported = {(a, b, a, b): amp for (a, b), amp in split.items()}
    live = reduced(transported, (0, 1))
    check('split_has_fixed_total_zero', all(
        all((x+y) % 3 == 0 for x, y in zip(G[a], G[b])) for a, b in split))
    check('transport_preserves_norm', sum(v*v for v in transported.values()) == 1)
    check('pure_split_purity_one', purity(coherent) == 1)
    check('ignored_transport_records_dephase_live_pair',
          live == {(x, x): Q(1, 9) for x in split} and purity(live) == Q(1, 9))
    check('transport_retains_joint_charge_statistics',
          all(coherent[x, x] == live[x, x] for x in split))

    # All 81^2 matrix units: complete local filter leaves the A marginal.
    basis_checks = 0
    for a, b, c, d in product(range(9), repeat=4):
        unit = {((a, b), (c, d)): Q(1)}
        unread = {key: sum(branch(unit, r)[key] for r in (0, 1)) for key in unit}
        assert marginal_a(unread) == marginal_a(unit)
        # Every A charge projector commutes with each B Kraus operator.
        for z, r in product(range(9), range(2)):
            assert Q(a == z) * k(r, b) == k(r, b) * Q(a == z)
        basis_checks += 1
    check('complete_local_filter_all_matrix_units', basis_checks == 6561)
    check('filter_completeness', all(sum(k(r, b)**2 for r in (0, 1)) == 1 for b in range(9)))
    rows = []
    for name, rho in [('coherent_split', coherent), ('dephased_live_after_T_T', live)]:
        marginal = marginal_a(rho)
        after = []
        for r in (0, 1):
            joint = branch(rho, r)
            mass = sum(v for (x, y), v in joint.items() if x == y)
            pa = [sum(v for (x, y), v in joint.items() if x == y and x[0] == a) / mass
                  for a in range(9)]
            assert all(p > 0 for p in pa) and sum(pa) == 1
            after.append((mass, pa))
        check(name + '_unread_marginal', all(
            sum(mass*pa[a] for mass, pa in after) == marginal[a, a] for a in range(9)))
        check(name + '_conditional_odds_change',
              after[0][1][0]/after[0][1][1] == Q(16, 9)
              and after[1][1][0]/after[1][1][1] == Q(9, 16))
        rows.append({'state': name, 'prior_A0': '1/9', 'prior_A0_A1_odds': '1',
                     'outcomes': [{'mass': str(m), 'A0': str(p[0]),
                                   'A1': str(p[1]), 'A0_A1_odds': str(p[0]/p[1])}
                                  for m, p in after]})
    check('decoherence_does_not_remove_conditional_odds_effect',
          rows[0]['outcomes'] == rows[1]['outcomes'])

    # Independent reproduction of the earlier classical boundary-mixture control.
    q0, q1 = Q(1, 4), Q(3, 4)
    before = (q0+q1)/2
    after_s = (q0*q0+q1*q1)/(q0+q1)
    after_t = (q0*(1-q0)+q1*(1-q1))/(2-q0-q1)
    check('earlier_classical_mixture_reproduced',
          (before, after_s, after_t) == (Q(1, 2), Q(5, 8), Q(3, 8)))
    check('classical_unread_marginal', before*after_s+(1-before)*after_t == before)
    # Attempting state-dependent probabilities with an unchanged conditional
    # identity channel violates linearity already on two orthogonal inputs.
    p0, p1 = Q(16, 25), Q(9, 25)
    linear_output = (p0/2, p1/2)
    undisturbed_claim = ((p0+p1)/4, (p0+p1)/4)
    check('state_dependent_undisturbed_branch_rejected',
          tuple(a-b for a, b in zip(linear_output, undisturbed_claim)) == (Q(7, 100), Q(-7, 100)))
    sources = ['connected_spectator_extension_audit.md', 'charged_provenance_composition.md',
               'full_archive_isolated_spectator_theorem.md', 'native_instrument_scheduler_audit.md',
               'support_split_composition_gate.py', 'frontier_crossed_join_referee_audit.md']
    result = {'status': 'provenance and conditioning diagnostic; no occurrence law adopted',
              'checks': checks, 'all_checks_pass': all(checks.values()),
              'matrix_unit_checks': basis_checks, 'charge_controls': rows,
              'classical_control': {'prior': str(before), 'after_S': str(after_s), 'after_T': str(after_t)},
              'source_sha256': {s: hashlib.sha256((HERE/s).read_bytes()).hexdigest() for s in sources},
              'limits': ['Uniform split and binary read filter are diagnostic choices, not selected laws.',
                         'Read outcomes are not native T/S/K/F occurrence alternatives.',
                         'No full archive access, native all-depth selector, or QG claim certified.']}
    (HERE/'support_spectator_odds_provenance_audit.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
