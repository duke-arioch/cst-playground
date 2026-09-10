"""Nonshrinking permission-owned S activity; a bounded contact minorization.

Recovery topups remain present at every active cut, including ready cuts.
No new native map or access edge. Contact releases the ENTIRE reserve.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_custody_readiness_completion as custody

cp, HERE = custody.cp, Path(__file__).resolve().parent
initial, key, independent = custody.initial, custody.key, custody.independent


def menu(data, r, c, guarded=False):
    assert r > 0 and c > 0 and r+c < 1
    b = 1-r-c
    active = data[2] != custody.previous.EMPTY
    ready = custody.previous.ready(data[:6])
    out = {}
    for event, old in custody.menu(data, c).items():
        kind, names, _ = event[0][0]
        if active and kind == 'S':
            mass = data[1][names[0]]
            if names[0] in data[2]:
                out[event] = b*mass/2 + (0 if guarded and ready else r/4)
            else:
                out[event] = b*mass
        elif active and guarded and ready and kind in ('Ki', 'F'):
            out[event] = old*(c+r)/c
        else:
            out[event] = old
    return out


def step(data, event, r, c):
    # Other updates do not depend on this parameter. Contact must release
    # recovery AND rendezvous reserves to keep nonparticipant S weights fixed.
    return custody.step(data, event, r+c)


def pick(data, kind, names, child=None, r=Q(1, 4), c=Q(1, 4)):
    return next(e for e in menu(data, r, c) if e[0][0][:2] == (kind, names) and e[0][1] == child)


def recovery_probe(data, r, c, counts):
    if data[2] == custody.previous.EMPTY:
        return
    epsilon = c*(r/4)**2
    if custody.previous.ready(data[:6]):
        probability = c
        prepared, length = data, 1
    else:
        # If separated, cross A then keep C at its site. Otherwise both stay.
        route = 0 if custody.previous.colocated(data[:6]) else 1
        a = pick(data, 'S', (data[2][0],), route, r, c)
        da = step(data, a, r, c)
        b = pick(da, 'S', (da[2][1],), 0, r, c)
        prepared = step(da, b, r, c)
        assert custody.previous.ready(prepared[:6])
        probability = menu(data, r, c)[a]*menu(da, r, c)[b]*c
        length = 3
    assert probability >= epsilon
    for kind in ('Ki', 'F'):
        event = pick(prepared, kind, tuple(sorted(prepared[2])), r=r, c=c)
        done = step(prepared, event, r, c)
        assert done[2] == custody.previous.EMPTY
    counts['uniform_recovery_probes'] += 1
    counts['max_recovery_length'] = max(counts['max_recovery_length'], length)


def audit(data, r, c, counts):
    row = menu(data, r, c)
    assert sum(row.values()) == 1
    counts['rows'] += 1
    active = data[2] != custody.previous.EMPTY
    if active:
        # Total marked S activity never falls below r.
        marked = sum(w for e, w in row.items() if e[0][0][0] == 'S' and e[0][0][1][0] in data[2])
        assert marked == (1-r-c)*sum(data[1][n] for n in data[2])+r
    successors = {}
    for event in row:
        da = step(data, event, r, c)
        successors[event] = da, menu(da, r, c)
        counts['edges'] += 1
        if event[0][0][0] in ('Ki', 'F'):
            counts['contact_edges'] += 1
    for a, b in combinations(row, 2):
        if not independent(data, a, b):
            continue
        da, ra = successors[a]
        db, rb = successors[b]
        assert b in ra and a in rb
        assert row[a]*ra[b] == row[b]*rb[a]
        n = len(data[0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert key(step(da, b, r, c)) == key(step(db, a, r, c), rename)
        counts['independent_squares'] += 1
    recovery_probe(data, r, c, counts)


def main():
    checks, counts = {}, Counter()
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    old = json.loads((HERE/'support_custody_readiness_liveness.json').read_text(encoding='utf-8'))
    check('prior_liveness_certificate_and_sources_preserved', old['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in old['source_sha256'].items()))
    r = c = Q(1, 4)
    data = initial()
    cross = pick(data, 'S', ('C',), 1)
    arrived = step(data, cross, r, c)
    a = pick(arrived, 'S', ('A',), 0)
    b = pick(arrived, 'S', (arrived[2][1],), 0)
    da, db = step(arrived, a, r, c), step(arrived, b, r, c)
    check('recovery_topup_survives_readiness_change', custody.previous.ready(da[:6]) and
          not custody.previous.ready(db[:6]) and menu(da, r, c)[b] == menu(arrived, r, c)[b])
    check('independent_stays_have_equal_funded_weights', independent(arrived, a, b) and
          menu(arrived, r, c)[a]*menu(da, r, c)[b] == menu(arrived, r, c)[b]*menu(db, r, c)[a])
    guarded_forward = menu(arrived, r, c, True)[a]*menu(da, r, c, True)[b]
    guarded_reverse = menu(arrived, r, c, True)[b]*menu(db, r, c, True)[a]
    check('ready_only_topup_removal_is_normalized_but_noncommuting',
          sum(menu(da, r, c, True).values()) == 1 and guarded_forward == Q(1, 256) and guarded_reverse == Q(3, 256))
    contact = pick(da, 'Ki', tuple(sorted(da[2])))
    other = pick(da, 'S', ('B',))
    correct = step(da, contact, r, c)
    bad = custody.step(da, contact, c)
    wrong_forward = menu(da, r, c)[contact]*menu(bad, r, c)[other]
    reverse = menu(da, r, c)[other]*menu(step(da, other, r, c), r, c)[contact]
    check('full_reserve_release_preserves_nonparticipant_activity',
          independent(da, contact, other) and menu(correct, r, c)[other] == menu(da, r, c)[other])
    check('partial_release_negative_control_fails', wrong_forward == Q(1, 32) and reverse == Q(1, 48))
    check('permission_recovery_allowance_is_transferred_not_split',
          sum(menu(arrived, r, c)[e] - (1-r-c)*arrived[1][e[0][0][1][0]]/2
              for e in menu(arrived, r, c) if e[0][0][0] == 'S' and e[0][0][1][0] in arrived[2]) == r)
    print('Analytical witnesses pass; starting finite exact regression.', flush=True)
    parameters = ((Q(1, 4), Q(1, 4)), (Q(1, 2), Q(1, 4)), (Q(1, 8), Q(1, 2)))
    for r, c in parameters:
        frontier = [initial()]
        for depth in range(4):
            fresh = {}
            for state in frontier:
                audit(state, r, c, counts)
                if depth < 3:
                    for event in menu(state, r, c):
                        nxt = step(state, event, r, c)
                        fresh[key(nxt)] = nxt
            frontier = list(fresh.values())
    check('finite_normalization_support_weights_and_states_pass', counts['independent_squares'] > 0)
    check('uniform_three_event_contact_path_on_all_active_fixtures', counts['uniform_recovery_probes'] > 0 and counts['max_recovery_length'] == 3)
    cp.local_audit()
    check('native_quantum_maps_and_records_unchanged', all(cp.checks.values()))
    check('contact_bundle_is_scalar_for_all_charge_inputs', all(
        Q(2, 3)*cp.profile('Ki', qs, True)+Q(1, 3)*cp.profile('F', qs, True) == 1
        for qs in product(range(9), repeat=2)))
    bounds = {f'r={r},c={c}': dict(b=str(1-r-c), epsilon=str(c*(r/4)**2),
                                   mean_event_count_upper=str(3/(c*(r/4)**2))) for r, c in parameters}
    check('example_uniform_tail_and_mean_constants', bounds['r=1/4,c=1/4']['epsilon'] == '1/1024'
          and bounds['r=1/4,c=1/4']['mean_event_count_upper'] == '3072')
    out = dict(status='Obligation-funded recovery is normalized and has an analytical uniform finite-mean contact bound; finite order gate passes',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), bounds=bounds,
               negative_controls=dict(readiness_guarded_topup=[str(guarded_forward), str(guarded_reverse)],
                                      partial_reserve_release=[str(wrong_forward), str(reverse)]),
               scope=['New supplied r/2 recovery allowance on each unique permission, available at ALL active cuts; no new native operation.',
                      'Existing custody/site access records unchanged; native full causal order includes all reader-frontier edges.',
                      'Contact coefficient c; full r+c reserve released into postcontact carrier budgets.',
                      'Finite exact order regression through three successor levels at three parameter choices.',
                      'Analytical bound: P(T>3n) <= (1-c*r^2/16)^n and E[T] <= 48/(c*r^2), for native event count T.',
                      'No all-depth quantum covariance certificate, preparation graft, physical time, geometry, distributed implementation, or permission renewal.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_obligation_funded_recovery.py', 'support_custody_readiness_completion.py',
                   'support_custody_readiness_liveness.py', 'support_custody_readiness_liveness.json',
                   'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_obligation_funded_recovery.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
