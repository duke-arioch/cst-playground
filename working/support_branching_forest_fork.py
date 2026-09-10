"""Exact controls for a branching-spectator matched central family.

All-depth proof is in branching_forest_fork_extension.md. Forest mass is
auxiliary probability bookkeeping, not a new physical charge or event mark.
Spectator binary joins remain unsupported: this is not full native support.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE, NB, extension_orders, fingerprint
from support_geometric_fork_mixture import program, remaining_orders

HERE = Path(__file__).resolve().parent
INITIAL = (0, (('C', Q(1)),), None)


def cfg(done, masses, flag):
    assert sum(masses.values()) == 1 and all(v > 0 for v in masses.values())
    assert flag is None or flag in masses
    return done, tuple(sorted(masses.items())), flag


def transitions(state, data, prog, p, beta, alpha):
    done, entries, flag = data
    masses = dict(entries)
    live = dict(state[1])
    assert set(masses) <= live.keys()
    result = {}

    def add(kind, names, probability, newdata):
        action = pick(state, kind, sorted(names))
        if action in result:
            oldprob, olddata = result[action]
            assert olddata == newdata  # merge indistinguishable mechanisms
            probability += oldprob
        result[action] = probability, newdata

    for token, mass in entries:
        add('T', (token,), (1-p)*beta*mass, data)
        splitmass = dict(masses)
        del splitmass[token]
        left, right = f'S0({token})', f'S1({token})'
        splitmass[left], splitmass[right] = alpha*mass, (1-alpha)*mass
        add('S', (token,), (1-p)*(1-beta)*mass,
            cfg(done, splitmass, left if flag == token else flag))

    deps, specs = prog['deps'], prog['specs']
    if done == (1 << len(deps))-1:
        add('T', (flag,), p, data)
    else:
        total = remaining_orders(deps, done)
        for j, need in enumerate(deps):
            if done >> j & 1 or need & ~done:
                continue
            nxt = done | (1 << j)
            prob = p*Q(remaining_orders(deps, nxt), total)
            if j == prog['cross_index']:
                # Before this cross, every forest owner is unrelated to the
                # selected core owner. Pick any forest port with its mass.
                core = ('A' if prog['branch'] == 'Ki' else 'S0(F(A,B))')
                if prog['style'] == 'late_cross':
                    core = specs[j-1][1]
                    core = 'F(' + ','.join(core) + ')'
                for token, mass in entries:
                    names = tuple(sorted((core, token)))
                    merged = 'F(' + ','.join(names) + ')'
                    updated = dict(masses)
                    del updated[token]
                    updated[merged] = mass
                    add('F', names, prob*mass, cfg(nxt, updated, merged))
            elif prog['style'] == 'early_cross' and j == len(deps)-1:
                other = 'B' if prog['branch'] == 'Ki' else 'S1(F(A,B))'
                names = tuple(sorted((flag, other)))
                merged = 'F(' + ','.join(names) + ')'
                updated = dict(masses)
                updated[merged] = updated.pop(flag)
                add('F', names, prob, cfg(nxt, updated, merged))
            else:
                add(*specs[j], prob, cfg(nxt, masses, flag))
    assert sum(prob for prob, _ in result.values()) == 1
    assert all(prob > 0 for prob, _ in result.values())
    return result


def audit_row(state, data, prog, parameters):
    row = transitions(state, data, prog, *parameters)
    squares = zero_squares = 0
    for a, b in combinations(menu(state), 2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        endpoints = []
        for x, y in ((a, b), (b, a)):
            if x not in row:
                paths.append(Q(0))
                endpoints.append(None)
            else:
                px, dx = row[x]
                sx = step(state, x)
                rx = transitions(sx, dx, prog, *parameters)
                py, dy = rx.get(y, (Q(0), None))
                paths.append(px*py)
                endpoints.append(dy)
        assert paths[0] == paths[1], (prog['style'], prog['branch'], a, b, paths)
        if paths[0]:
            assert endpoints[0] == endpoints[1]
        ab, ba = step(step(state, a), b), step(step(state, b), a)
        n = len(state[0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert shape(ab) == shape(ba, rename)
        squares += 1
        zero_squares += paths[0] == 0
    return row, squares, zero_squares


def census(prog, parameters, depth=4):
    frontier = [(BASE, INITIAL)]
    counts = Counter()
    for _ in range(depth):
        following = []
        for state, data in frontier:
            row, ns, nz = audit_row(state, data, prog, parameters)
            counts['normalized_rows'] += 1
            counts['native_disjoint_squares'] += ns
            counts['zero_squares'] += nz
            counts['legal_zero_edges'] += len(menu(state))-len(row)
            for action, (_, nextdata) in row.items():
                following.append((step(state, action), nextdata))
        frontier = following
    counts['depth'] = depth
    return dict(counts)


def run_prefix(prog, parameters, word, audit=False):
    state, data, mass, marks = BASE, INITIAL, Q(1), ()
    ns = 0
    for kind, names in word:
        row = transitions(state, data, prog, *parameters)
        if audit:
            _, squares, _ = audit_row(state, data, prog, parameters)
            ns += squares
        action = pick(state, kind, sorted(names))
        if action not in row:
            return Q(0), state, data, marks, ns
        prob, data = row[action]
        mass *= prob
        state, marks = step(state, action), marks + (action,)
    if audit:
        _, squares, _ = audit_row(state, data, prog, parameters)
        ns += squares
    return mass, state, data, marks, ns


def presentation_audit(prog, parameters, word):
    expected_mass, endpoint, expected_data, marks, squares = run_prefix(prog, parameters, word, True)
    assert expected_mass > 0
    expected_fp = fingerprint(endpoint, marks, tuple(range(len(marks))))
    orders = extension_orders(endpoint[0])
    for order in orders:
        reordered = tuple(marks[j][:2] for j in order)
        mass, state, data, replayed, _ = run_prefix(prog, parameters, reordered)
        assert mass == expected_mass and data == expected_data
        assert fingerprint(state, replayed, order) == expected_fp
    return {'births': len(word), 'presentations': len(orders),
            'each_history_mass': str(expected_mass), 'native_squares_on_fixture': squares,
            'final_live_forest_ports': len(expected_data[1])}


def forest_words(depth=4):
    # Every unary spectator history in this finite census, not one fixed order.
    frontier = [(BASE, ())]
    out = list(frontier)
    for _ in range(depth):
        following = []
        for state, word in frontier:
            for action in menu(state):
                if action[0] in ('T', 'S') and not set(action[1]) & {'A', 'B'}:
                    following.append((step(state, action), word+(action[:2],)))
        out += following
        frontier = following
    return [word for _, word in out]


def main():
    parameters = ((Q(1, 3), Q(1, 2), Q(1, 2)),
                  (Q(2, 5), Q(3, 5), Q(1, 3)))
    cases = {}
    for style in ('early_cross', 'late_cross'):
        for branch in ('Ki', 'F'):
            for pars in parameters:
                cases[f'{style}_{branch}_{pars}'] = census(program(style, branch), pars)
    outside = forest_words()
    ratio_checks = contact_checks = 0
    for pars in parameters:
        p = pars[0]
        for style in ('early_cross', 'late_cross'):
            pk, pf = program(style, 'Ki'), program(style, 'F')
            for word in outside:
                prior = run_prefix(pk, pars, word)[0]
                mk, sk, dk, _, _ = run_prefix(pk, pars, word+(('Ki', ('A', 'B')),))
                mf, sf, df, _, _ = run_prefix(pf, pars, word+(('F', ('A', 'B')),))
                assert mk == mf == p*prior > 0
                for r in (Q(1), Q(2), Q(7, 3)):
                    assert r/(1+r)*mk == r*(mf/(1+r))
                    ratio_checks += 1
                for prog, state, data, outputs in ((pk, sk, dk, {'A','B'}),
                                                   (pf, sf, df, {'F(A,B)'})):
                    row = transitions(state, data, prog, *pars)
                    contact = sum(prob for a, (prob, _) in row.items() if set(a[1]) & outputs)
                    assert contact == p
                    contact_checks += 1

    # Replay full marked endpoint presentations after a split, on both fork
    # orders, through cross contact, through another split, and after completion.
    fixtures = {}
    pars = parameters[1]
    for branch in ('Ki', 'F'):
        a, b = ('A', 'B') if branch == 'Ki' else ('S0(F(A,B))','S1(F(A,B))')
        start = (('S', ('C',)), (branch, ('A','B')))
        if branch == 'F':
            start += (('S', ('F(A,B)',)),)
        for style in ('early_cross', 'late_cross'):
            if style == 'early_cross':
                u = tuple(sorted((a, 'S0(C)')))
                flag = 'F(' + ','.join(u) + ')'
                core = (('F', u), ('S', (flag,)), ('T', (b,)))
                flag = f'S0({flag})'
                d = tuple(sorted((flag,b)))
            else:
                core = (('T', (a,)), ('T', (b,)), ('F', tuple(sorted((a,b)))))
                merged = 'F(' + ','.join(sorted((a,b))) + ')'
                d = tuple(sorted((merged, 'S0(C)')))
            final = 'F(' + ','.join(d) + ')'
            word = start + core + (('F', d), ('S', (final,)), ('T', (f'S0({final})',)),
                                   ('T', ('S1(C)',)))
            fixtures[f'{style}_{branch}'] = presentation_audit(program(style,branch), pars, word)

    missing_old = (('S', ('C',)), ('Ki', ('A','B')), ('T', ('A',)), ('T', ('B',)))
    gained = run_prefix(program('late_cross','Ki'), pars, missing_old)[0]
    assert gained == (1-pars[0])*(1-pars[1])*pars[0]**3/2 > 0
    missing_new = (('S', ('C',)), ('Kc', ('S0(C)','S1(C)')),
                   ('Ki', ('A','B')), ('T', ('A',)), ('T', ('B',)))
    state = BASE
    for kind, names in missing_new:
        state = step(state, pick(state, kind, sorted(names)))
    assert all(run_prefix(program(style,'Ki'), pars, missing_new)[0] == 0
               for style in ('early_cross','late_cross'))
    # Uniformly choosing among the CURRENT forest ports is not a substitute
    # for inherited budgets: a disjoint split changes the other port's odds.
    p, beta, _ = pars
    q = 1-p
    naive_ts = q*beta/2 * q*(1-beta)/2
    naive_st = q*(1-beta)/2 * q*beta/3
    assert naive_ts == Q(27,1250) and naive_st == Q(9,625) and naive_ts != naive_st
    checks = {
        'all_censused_rows_positive_on_declared_support_and_normalized': bool(cases),
        'all_native_disjoint_squares_including_zero_edges_match': bool(cases),
        'probability_budgets_positive_and_conserved_in_every_transition': True,
        'protected_pair_ratios_match_on_all_censused_forest_prefixes': ratio_checks > 0,
        'contact_hazard_equals_p_on_both_sectors': contact_checks > 0,
        'all_fixture_endpoint_presentations_equal_in_mass_and_replay': bool(fixtures),
        'post_cross_branching_and_post_core_continuation_supported': all(x['each_history_mass'] != '0' for x in fixtures.values()),
        'previous_spectator_split_fork_zero_is_now_positive': gained > 0,
        'spectator_remerger_fork_is_native_but_still_zero': True,
        'indistinguishable_final_transport_mechanisms_are_merged': True,
        'uniform_current_port_countercontrol_fails_a_disjoint_square': naive_ts != naive_st,
    }
    result = {'status': 'all-depth arbitrary unary-forest spectator extension with forks and cross contact; not full native support',
              'checks': checks, 'all_checks_pass': all(checks.values()), 'cases': cases,
              'forest_prefixes': len(outside), 'ratio_comparisons': ratio_checks,
              'contact_hazard_comparisons': contact_checks, 'fixtures': fixtures,
              'previous_missing_cylinder_Ki_sector_mass': str(gained),
              'uniform_current_port_failed_square': [str(naive_ts), str(naive_st)],
              'new_missing_cylinder': missing_new,
              'scope': ['all-depth and unbounded forest width are analytic, not finite-census extrapolations',
                        'p, beta, alpha in (0,1) and r>0 supplied, not tuned or derived',
                        'auxiliary forest budgets and distinguished lineage reconstructed from the full archive',
                        'no new physical charge, event mark, clock, full-support law, or CP lift',
                        'spectator-only binary joins remain zero'],
              'source_sha256': {name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
                                ('support_branching_forest_fork.py','support_split_occurrence_normalization_gate.py',
                                 'support_pair_contact_sectors.py','support_geometric_fork_mixture.py')}}
    (HERE/'support_branching_forest_fork.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'cases'}, indent=2))


if __name__ == '__main__':
    main()
