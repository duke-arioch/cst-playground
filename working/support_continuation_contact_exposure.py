"""Exact finite ingredients for the analytic infinite-exposure obstruction.

No simulation, optimization, physical clock, or global-h existence claim.
Default writes this gate's JSON only; --verify compares it read-only.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial
from pathlib import Path
import hashlib
import json
import sys

import support_atomic_exchange_branching as old
import support_cross_unit_exchange_gate as contact
import support_global_continuation_probe as finite

HERE = Path(__file__).resolve().parent
OUT = HERE / 'support_continuation_contact_exposure.json'


def compute():
    checks = {}

    def check(name, condition):
        checks[name] = bool(condition)
        assert condition, name

    baseline = json.loads((HERE / 'support_atomic_exchange_branching.json').read_text())
    check('baseline_sources_unchanged', baseline['all_checks_pass'] and all(
        hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h
        for f, h in baseline['source_sha256'].items()))
    cert = json.loads(old.interval.CERT.read_text())
    verified = old.interval.verify(cert)
    check('old_exact_root_reverified', verified['all_checks_pass'])
    lift = old.Lift(old.law.system())
    candidate = contact.Candidate(lift, 'seed_only')
    st = ((0,), (('R', 0),))
    units = old.canonical([('seed', (('R',),), Q(1))])
    history = []
    lower = [Q(v, cert['center_denominator']) - Q(cert['radius'])
             for v in cert['center_numerators']]

    def grow_to_fork(seed_name):
        nonlocal st, units
        seed = next(u for u in units if old.names(u) == (seed_name,))
        mass = seed[2]
        indices = []
        action = old.cp.pick(st, 'S', (seed_name,))
        info = lift.row(st, units)[action]
        assert info[4] == 'prepare'
        units = info[2]
        st = old.cp.step(st, action)
        history.append(('S', (seed_name,)))
        current = next(u for u in units if 'S0(' + seed_name + ')' in old.names(u))
        word = old.find_word(old.project(st, old.names(current)), current[1],
                             lambda s, r, a: old.is_fork(r, a))
        for kind, names in word:
            action = old.cp.pick(st, kind, names)
            info = lift.row(st, units)[action]
            assert info[0] == mass and info[1] is not None
            indices.append(info[1])
            units = info[2]
            st = old.cp.step(st, action)
            history.append((kind, names))
        assert info[4] == 'fork'
        children = tuple(next(u for u in units if old.names(u) == (n,))
                         for n in action[1])
        assert all(u[0] == 'seed' and u[2] == mass / 2 for u in children)
        return children, indices, len(word) + 1

    children, root_indices, length = grow_to_fork('R')
    left, left_indices, left_length = grow_to_fork(old.names(children[0])[0])
    right, right_indices, right_length = grow_to_fork(old.names(children[1])[0])
    check('same_seed_to_fork_word_on_both_children',
          root_indices == left_indices == right_indices and
          length == left_length == right_length == 8)
    check('four_actual_grandchild_seeds', len(units) == 4 and
          all(u[0] == 'seed' and u[2] == Q(1, 4) for u in units))
    cross = candidate.cross(st, units)
    check('exactly_four_cousin_contacts', len(cross) == 4)
    owners = dict(st[1])
    sibling_pairs = [tuple(old.names(u)[0] for u in side) for side in (left, right)]
    for pair in sibling_pairs:
        assert owners[pair[0]] == owners[pair[1]]
        assert not any(set(a[1]) == set(pair) for a in cross)
    check('coowned_sibling_pairs_excluded', True)
    selected = (old.names(left[0])[0], old.names(right[0])[0])
    action = next(a for a in cross if set(a[1]) == set(selected))
    x, y = (owners[n] for n in selected)
    check('selected_cousin_owners_incomparable', x != y and
          not (st[0][x] >> y & 1) and not (st[0][y] >> x & 1))
    after_units = cross[action]
    check('contact_preserves_unit_masses',
          sorted(u[2] for u in after_units) == sorted(u[2] for u in units))
    selected_weight_per_kappa = Q(1, 16)
    check('contact_reference_mass_product',
          selected_weight_per_kappa == left[0][2] * right[0][2])

    alpha = Q(1)
    for i in root_indices:
        assert 0 < lower[i] < 1
        alpha *= lower[i]
    # e < 11/4: sum through k=3 plus geometric bound on the tail k>=4.
    e_upper = sum((Q(1, factorial(k)) for k in range(4)), Q(0)) + Q(5, 96)
    check('rational_exponential_bounds', e_upper < Q(11, 4) and
          e_upper < 4 and e_upper ** 2 < 8)
    # P(Gamma(L, rate m/2) <= 1/m) >= P(Poisson(1/2)=L).
    # e^(-1/2)>1/2; four grandchildren's no-preparation probability >e^-2>1/8.
    finish_lower = Q(1, 2 ** (length + 1) * factorial(length))
    delta = alpha ** 2 * finish_lower ** 2 / 8
    reward_per_mass_per_kappa = delta / 16
    check('strict_positive_scale_free_reward_constant',
          0 < reward_per_mass_per_kappa < delta < 1)
    generation_checks = []
    for generation in (0, 1, 2, 8, 32):
        number = 2 ** generation
        mass = Q(1, number)
        check('generation_mass_' + str(generation), number * mass == 1)
        generation_checks.append({'generation': generation,
                                  'total_mass': str(number * mass)})

    # Exact telescoping fixture: R_n=h_n-(P h)_n >=0 implies
    # sum P^j C h = h_0-P^N h. The theorem uses this at every N.
    r = Q(3, 4)
    for n in (1, 2, 9, 32):
        assert sum((r ** j * (1-r) for j in range(n)), Q(0)) == 1-r ** n
    check('telescoping_exact_control', True)
    # Divergent unweighted exposure does not imply no positive h.
    # Abstract two-labelled-edge tree: P weight1, C weightc at each node.
    c = Q(1, 3)
    for n in (0, 1, 8, 32):
        h = (1+c) ** (-n)
        assert h > 0 and h == (1+c) * (1+c) ** (-(n+1))
    check('positive_decaying_h_countercontrol', True)

    # Maximal-row envelope: r=1/(1+kappa/2), beta=kappa/(kappa+2).
    # Unit count K can increase by at most one at an event. These exact
    # examples check the algebra; harmonic-series divergence is analytic.
    envelope_controls = []
    for kappa in (Q(1, 10), Q(1), Q(3)):
        rmax = 1 / (1 + kappa / 2)
        beta = kappa / (kappa + 2)
        for count in (1, 2, 4):
            assert rmax * (1 + kappa / 2 * (1-Q(1, count))) == 1-beta/count
            product = Q(1)
            for j in range(32):
                factor = 1-beta/(count+j)
                assert 0 < factor < 1
                product *= factor
            envelope_controls.append({'kappa': str(kappa), 'initial_units': count,
                                      '32_step_bound': str(product)})
    check('maximal_envelope_product_identity', True)

    # Reuse the old depth-three graph, without an optimizer or a larger scan.
    # Profile-equal source rows have different linear forms even after all
    # retained target profile equalities are imposed.
    saved_finite = json.loads((HERE / 'support_global_continuation_probe.json').read_text())
    check('finite_probe_sources_unchanged', all(
        hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h
        for f, h in saved_finite['source_sha256'].items()))
    patch = json.loads((HERE / 'support_coupled_activity_gate.json').read_text())
    source_history = [(kind, tuple(ns)) for kind, ns in patch['patch']['source_history']]
    source_st, source_units = contact.replay(lift, source_history)
    rows, columns, counts = finite.build(lift, source_st, source_units)
    assert counts == saved_finite['counts']
    indexed_rows = dict(rows)
    witness = None
    for a, b in combinations(indexed_rows, 2):
        if columns[a] != columns[b]:
            continue
        ra, rb = indexed_rows[a], indexed_rows[b]
        da = {columns[dst] for dst, mass, wi in ra}
        db = {columns[dst] for dst, mass, wi in rb}
        targets = sorted(da-db)
        if not targets:
            continue
        target = targets[0]
        terms = [(mass, wi) for dst, mass, wi in ra if columns[dst] == target]
        value_lower = sum((mass * (1 if wi is None else lower[wi])
                           for mass, wi in terms), Q(0))
        assert value_lower > 0
        witness = {'source_ids': [a, b], 'source_profile_class': columns[a],
                   'target_profile_class': target,
                   'first_row_terms': [[str(mass), wi] for mass, wi in terms],
                   'second_row_coefficient': '0',
                   'coefficient_lower_bound': str(value_lower),
                   'interpretation': 'The indicator of the target class satisfies all retained profile equalities, but its A-images at these profile-equal sources differ. Thus A does not preserve that linear subspace.'}
        break
    check('profile_subspace_not_preserved_by_scalar_operator', witness is not None)

    sources = ('support_continuation_contact_exposure.py',
               'support_atomic_exchange_branching.py',
               'support_atomic_exchange_branching.json',
               'support_cross_unit_exchange_gate.py',
               'support_guarded_exchange_interval.json',
               'support_global_continuation_probe.py',
               'support_global_continuation_probe.json')
    return {
        'status': 'Finite exact ingredients pass; infinite-exposure argument is analytic in accompanying report',
        'all_checks_pass': all(checks.values()), 'checks': checks,
        'actual_history': history, 'seed_to_fork_selection_count': length,
        'seed_to_fork_root_indices': root_indices,
        'word_probability_lower_bound': str(alpha),
        'two_child_success_probability_lower_bound': str(delta),
        'reward_per_parent_mass_per_kappa_lower_bound': str(reward_per_mass_per_kappa),
        'readable_reward_constant': float(reward_per_mass_per_kappa),
        'selected_cousin_inputs': selected, 'generation_mass_checks': generation_checks,
        'analytic_claim': 'For every kappa>0, sum_n P^n c(root)=infinity. Any finite positive W-harmonic h has inf h(contact successor)=0 over baseline-reachable contact opportunities.',
        'not_claimed': ['No nonnegative or positive global h',
                        'No small change in local transition probabilities',
                        'Almost-sure exposure divergence',
                        'Deterministic-cutoff decay rate',
                        'A physical time or geometry'],
        'countercontrol': 'At each node of a two-labelled-edge tree, P edge weight1 and C edge weightc>0; h=(1+c)^(-depth) is strictly positive despite G_P c=infinity.',
        'maximal_envelope_controls': envelope_controls,
        'maximal_envelope_theorem': 'With r=1/(1+kappa/2), r^N Z_N(s) <= product_(j<N)(1-kappa/((kappa+2)*(K(s)+j))) -> 0. Consequently (P+C)^N r^grade -> 0 at every finite state.',
        'profile_noninvariance_witness': witness,
        'source_sha256': {f: hashlib.sha256((HERE / f).read_bytes()).hexdigest()
                          for f in sources}}


def main():
    result = compute()
    # JSON canonicalization normalizes tuples in the reproducible history.
    result = json.loads(json.dumps(result))
    if '--verify' in sys.argv:
        assert result == json.loads(OUT.read_text())
        mode = 'READ-ONLY EXACT INGREDIENT VERIFICATION PASS'
    else:
        OUT.write_text(json.dumps(result, indent=2) + '\n')
        mode = 'EXACT INGREDIENTS SAVED'
    print(json.dumps({'status': mode, 'checks': len(result['checks']),
                      'word_length': result['seed_to_fork_selection_count'],
                      'reward_constant': result['readable_reward_constant'],
                      'global_positive_h_exists': 'UNRESOLVED'}, indent=2))


if __name__ == '__main__':
    main()
