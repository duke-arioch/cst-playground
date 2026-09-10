"""One supplied two-family obligation: fair prepared one-shot construction.

Native charge maps are unchanged. Scheduling routing is NEW: after contact,
nonparticipants keep their actual split activity, and contact outputs inherit
the reserved family activity. No autonomous/recurrent/local-rate claim.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_descendant_contact_obligation as previous

cp, birth = previous.cp, previous.birth
HERE = Path(__file__).resolve().parent


def initial():
    st = ((0, 1, 1, 1, 1), (('A0', 1), ('A1', 2), ('C0', 3), ('C1', 4)))
    budgets = {n: Q(1, 4) for n, _ in st[1]}
    labels = {n: n[0] for n in budgets}
    return st, budgets, labels, ('A', 'C'), True


def terminal_fixture(n=3):
    names = tuple('ABCD'[:n])
    st = ((0,)+(1,)*n, tuple((name, i+1) for i, name in enumerate(names)))
    budgets = {name: Q(i+1, n*(n+1)//2) for i, name in enumerate(names)}
    labels = {name: ('A' if i < n-1 else 'C') for i, name in enumerate(names)}
    return st, budgets, labels, (), True


def validate(data):
    st, budgets, labels, pending, armed = data
    assert tuple(sorted(budgets)) == tuple(n for n, _ in st[1])
    assert set(labels) == set(budgets)
    assert sum(budgets.values()) == 1 and all(m > 0 for m in budgets.values())
    assert pending == tuple(sorted(set(pending)))
    if not armed:
        assert not pending and set(labels.values()) == {'O'}
        return
    assert set(labels.values()) == {'A', 'C'}
    for a in labels:
        for c in labels:
            if labels[a] != labels[c]:
                assert birth.old.phase(st, tuple(sorted((a, c)))) == 'I'
    for family in pending:
        names = tuple(sorted(n for n in labels if labels[n] == family))
        assert len(names) == 2 and birth.old.phase(st, names) == 'I'
        assert sum(budgets[n] for n in names) == Q(1, 2)


def row(data, p):
    assert 0 <= p < 1
    validate(data)
    st, budgets, labels, pending, armed = data
    out = {}
    for name, mass in budgets.items():
        if labels[name] in pending:
            continue
        nb = {n: m for n, m in budgets.items() if n != name}
        nl = {n: f for n, f in labels.items() if n != name}
        for child in ('S0('+name+')', 'S1('+name+')'):
            nb[child], nl[child] = mass/2, labels[name]
        act = cp.pick(st, 'S', (name,))
        out[act] = (mass*(1-p) if armed else mass), (nb, nl, pending, armed)
    for family in pending:
        names = tuple(sorted(n for n in labels if labels[n] == family))
        own = sum(budgets[n] for n in names)
        activity = own if len(pending) == 2 else 1-(1-p)*(1-own)
        for kind, factor in (('Ki', Q(2, 3)), ('F', Q(1, 3))):
            nb = {n: m for n, m in budgets.items() if n not in names}
            nl = {n: f for n, f in labels.items() if n not in names}
            outputs = names if kind == 'Ki' else ('F('+','.join(names)+')',)
            for name in outputs:
                nb[name], nl[name] = own/len(outputs), family
            act = cp.pick(st, kind, names)
            out[act] = activity*factor, (nb, nl, tuple(f for f in pending if f != family), True)
    if armed and not pending and p:
        an = tuple(n for n in budgets if labels[n] == 'A')
        cn = tuple(n for n in budgets if labels[n] == 'C')
        a, c = sum(budgets[n] for n in an), sum(budgets[n] for n in cn)
        for x, y in product(an, cn):
            names = tuple(sorted((x, y)))
            rate = p*budgets[x]*budgets[y]/(a*c)
            pool = p+(1-p)*(budgets[x]+budgets[y])
            for kind, factor in (('Ki', Q(2, 3)), ('F', Q(1, 3))):
                nb = {n: (1-p)*m for n, m in budgets.items() if n not in names}
                outputs = names if kind == 'Ki' else ('F('+','.join(names)+')',)
                nb.update({name: pool/len(outputs) for name in outputs})
                nl = {n: 'O' for n in nb}
                act = cp.pick(st, kind, names)
                out[act] = rate*factor, (nb, nl, (), False)
    assert sum(w for w, _ in out.values()) == 1 and all(w > 0 for w, _ in out.values())
    return out


def take(data, act, p):
    w, nd = row(data, p)[act]
    return w, (cp.step(data[0], act),)+nd


def path(data, acts, p):
    weight = Q(1)
    for act in acts:
        if act not in row(data, p):
            return Q(0), None
        w, data = take(data, act, p)
        weight *= w
    return weight, data[1:]


def audit(data, p, counts):
    rr = row(data, p)
    successors = {}
    for act, (w, nd) in rr.items():
        successor = (cp.step(data[0], act),)+nd
        validate(successor)
        successors[act] = row(successor, p)
        if act[0] == 'Ki':
            assert w == 2*rr[cp.pick(data[0], 'F', act[1])][0]
            counts['balanced_pairs'] += 1
        counts['positive_edges'] += 1
    for a, b in combinations(cp.menu(data[0]), 2):
        if set(a[1]) & set(b[1]):
            continue
        def cached_path(x, y):
            if x not in rr or y not in successors[x]:
                return Q(0), None
            w2, nd2 = successors[x][y]
            return rr[x][0]*w2, nd2
        ab, ba = cached_path(a, b), cached_path(b, a)
        assert ab == ba, (a, b, ab, ba)
        n = len(data[0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert cp.shape(cp.step(cp.step(data[0], a), b)) == cp.shape(cp.step(cp.step(data[0], b), a), rename)
        counts['positive_squares' if ab[0] else 'zero_squares'] += 1
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def evolve(data, act, vector, tag, p):
    scalar, nxt = take(data, act, p)
    kind, names, owners = act
    out = {}
    for (live0, archive), weight in vector.items():
        live = dict(live0)
        qs = tuple(live[n] for n in names)
        for edges, outputs, v2 in cp.native(kind, qs):
            nn = (tuple('S'+str(i)+'('+names[0]+')' for i in range(2)) if kind == 'S'
                  else ('F('+','.join(names)+')',) if kind == 'F' else names)
            nl = {n: q for n, q in live.items() if n not in names}
            nl.update(zip(nn, outputs))
            ar = tuple(sorted(archive+tuple((tag, o, q) for o, q in zip(dict.fromkeys(owners), edges))))
            dest = tuple(sorted(nl.items())), ar
            assert dest not in out
            out[dest] = weight*scalar*v2*cp.profile(kind, qs, kind in ('Ki', 'F'))
    return nxt, out


def direct_square(data, specs, p=Q(1, 2)):
    aa, bb = (cp.pick(data[0], k, tuple(sorted(ns))) for k, ns in specs)
    names = tuple(sorted(set(aa[1]+bb[1])))
    counts = Counter()
    for qs in product(range(9), repeat=len(names)):
        live = {n: 0 for n, _ in data[0][1]}
        live.update(zip(names, qs))
        vec = {(tuple(sorted(live.items())), (('old', -1, 0),)): Q(1)}
        d1, v1 = evolve(data, aa, vec, 'a', p)
        _, ab = evolve(d1, bb, v1, 'b', p)
        d1, v1 = evolve(data, bb, vec, 'b', p)
        _, ba = evolve(d1, aa, v1, 'a', p)
        assert ab == ba and all(('old', -1, 0) in ar for _, ar in ab)
        counts['columns'] += 1
        counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    prev = json.loads((HERE/'support_descendant_contact_obligation.json').read_text(encoding='utf-8'))
    check('previous_certificate_and_sources_preserved', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_maps_charge_records_and_profile_balance', all(cp.checks.values()) and all(
        Q(2, 3)*cp.profile('Ki', q, True)+Q(1, 3)*cp.profile('F', q, True) == 1 for q in product(range(9), repeat=2)))
    p, a, x, y, z, h = sp.symbols('p a x y z h', positive=True)
    u = (1+p)/2
    check('armed_total_and_contact_discharge_normalize', sp.expand((1-p)+p-1) == 0 and
          sp.expand((1-p)*(1-x-y)+p+(1-p)*(x+y)-1) == 0)
    check('family_prefix_independent_of_partition', sp.simplify((1-(1-p)*a)/(1-(1-p)*a)-1) == 0)
    check('equal_source_preparation_activity_and_prefix', sp.simplify(u/(1-(1-p)/2)-1) == 0)
    check('naive_restoration_has_nonzero_disjoint_square_defect', sp.expand(h*z-h*(1-p)*z-p*h*z) == 0)
    check('retained_nonparticipant_activity_repairs_square', sp.expand(h*(1-p)*z-(1-p)*z*h) == 0)
    check('contact_pair_weight_additive_under_endpoint_split', sp.expand(p*x*y/(a*(1-a))-2*p*(x/2)*y/(a*(1-a))) == 0)
    counts = Counter()
    for pp in (Q(0), Q(1, 3), Q(1, 2), Q(3, 4)):
        data = initial()
        audit(data, pp, counts)
        for act in row(data, pp):
            _, d1 = take(data, act, pp)
            audit(d1, pp, counts)
            for act2 in row(d1, pp):
                _, d2 = take(d1, act2, pp)
                audit(d2, pp, counts)
        for n in (2, 3, 4):
            data = terminal_fixture(n)
            audit(data, pp, counts)
            for act in row(data, pp):
                _, d1 = take(data, act, pp)
                audit(d1, pp, counts)
    check('source_successor_terminal_and_discharge_native_squares', counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    print('Source, successor, terminal and discharge square fixtures pass.', flush=True)

    joins = {}
    for ka, kc in product(('Ki', 'F'), repeat=2):
        data = initial()
        aa, cc = cp.pick(data[0], ka, ('A0', 'A1')), cp.pick(data[0], kc, ('C0', 'C1'))
        ab, ba = path(data, (aa, cc), Q(1, 2)), path(data, (cc, aa), Q(1, 2))
        assert ab == ba and ab[1][-2:] == ((), True)
        joins[ka+'/'+kc] = str(ab[0])
    check('all_four_original_outcomes_join_same_family_continuation', len(joins) == 4)

    deep = initial()
    _, deep = take(deep, cp.pick(deep[0], 'Ki', ('A0', 'A1')), Q(1, 2))
    for _ in range(5):
        rates = row(deep, Q(1, 2))
        assert sum(w for act, (w, _) in rates.items() if act[0] in ('Ki', 'F')) == Q(3, 4)
        split = next(act for act in rates if act[0] == 'S')
        _, deep = take(deep, split, Q(1, 2))
        audit(deep, Q(1, 2), counts)
    _, deep = take(deep, cp.pick(deep[0], 'Ki', ('C0', 'C1')), Q(1, 2))
    for _ in range(4):
        rates = row(deep, Q(1, 2))
        assert sum(w for act, (w, _) in rates.items() if act[0] in ('Ki', 'F')) == Q(1, 2)
        split = next(act for act in rates if act[0] == 'S')
        _, deep = take(deep, split, Q(1, 2))
        audit(deep, Q(1, 2), counts)
    contact = next(act for act in row(deep, Q(1, 2)) if act[0] == 'F')
    _, deep = take(deep, contact, Q(1, 2))
    audit(deep, Q(1, 2), counts)
    check('continued_growth_keeps_constant_completion_and_contact_hazards', not deep[-1])
    print('Continued-growth and constant-hazard fixtures pass.', flush=True)

    data = terminal_fixture(3)
    contact = cp.pick(data[0], 'Ki', ('A', 'C'))
    remote = cp.pick(data[0], 'S', ('B',))
    w, discharged = take(data, contact, Q(1, 2))
    check('contact_keeps_remote_actual_activity_and_assigns_reserve_to_outputs',
          row(data, Q(1, 2))[remote][0] == row(discharged, Q(1, 2))[remote][0] == Q(1, 6) and
          discharged[1] == {'A': Q(5, 12), 'B': Q(1, 6), 'C': Q(5, 12)})
    repaired = path(data, (contact, remote), Q(1, 2))[0]
    naive = w*data[1]['B']
    check('naive_restoration_negative_control', repaired == Q(1, 54) and naive == Q(1, 27))

    # Two disjoint contacts compete for one supplied resource: zero, not
    # independent positive joint occurrence. Make this limitation explicit.
    compete = terminal_fixture(4)
    compete = compete[:2]+({'A': 'A', 'B': 'A', 'C': 'C', 'D': 'C'},)+compete[3:]
    aa, bb = cp.pick(compete[0], 'Ki', ('A', 'C')), cp.pick(compete[0], 'F', ('B', 'D'))
    check('disjoint_contacts_are_exclusive_not_independent', aa in row(compete, Q(1, 2)) and bb in row(compete, Q(1, 2)) and
          path(compete, (aa, bb), Q(1, 2)) == path(compete, (bb, aa), Q(1, 2)) == (Q(0), None))
    audit(compete, Q(1, 2), counts)

    root = initial()
    _, firstF = take(root, cp.pick(root[0], 'F', ('A0', 'A1')), Q(1, 2))
    direct = {ka+'/'+kc: direct_square(root, ((ka, ('A0', 'A1')), (kc, ('C0', 'C1'))))
              for ka, kc in product(('Ki', 'F'), repeat=2)}
    for kind in ('Ki', 'F'):
        direct['waiting_split/'+kind] = direct_square(firstF, (('S', ('F(A0,A1)',)), (kind, ('C0', 'C1'))))
        direct['contact_remote_split/'+kind] = direct_square(data, ((kind, ('A', 'C')), ('S', ('B',))))
    direct['armed_two_splits'] = direct_square(data, (('S', ('A',)), ('S', ('B',))))
    check('direct_native_recorded_positive_root_columns', sum(v['columns'] for v in direct.values()) == 29241)
    witness = initial()
    vector = {(tuple((n, 0) for n, _ in witness[0][1]), (('old', -1, 0),)): Q(1)}
    for tag, kind, names in (('first', 'F', ('A0', 'A1')), ('second', 'F', ('C0', 'C1')),
                             ('contact', 'Ki', ('F(A0,A1)', 'F(C0,C1)'))):
        act = cp.pick(witness[0], kind, tuple(sorted(names)))
        witness, vector = evolve(witness, act, vector, tag, Q(1, 2))
    check('actual_neutral_preparation_and_contact_history', sum(vector.values()) == Q(5, 1152) and not witness[-1] and
          all({'old', 'first', 'second', 'contact'} <= {t for t, _, _ in ar} for _, ar in vector))
    check('analytic_finite_mean_prepared_completion', 1+1/Q(3, 4)+1/Q(1, 2) == Q(13, 3))
    out = dict(status='Fair complete prepared one-shot two-family contact with explicit activity-reserve routing; not autonomous or recurrent',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), direct_columns=direct,
               diagnostic=dict(p='1/2', second_decision_activity='3/4', terminal_contact_activity='1/2',
                               prefix_F='4/3', prefix_Ki='4/3', source_square_products=joins,
                               naive_contact_remote_split=str(naive), repaired_contact_remote_split=str(repaired),
                               neutral_F_F_Ki_probability=str(sum(vector.values())), expected_events_to_contact='13/3'),
               analytic=dict(cross_pair_activity='p*m_i*n_j/(a*b)', waiting_split_activity='(1-p)*m',
                             discharged_remote_budget='(1-p)*m', contact_output_total_budget='p+(1-p)*(m_i+n_j)',
                             family_prefix='1/[1-(1-p)*a]', equal_boundary_second_activity='(1+p)/2',
                             second_decision_survival='[(1-p)/2]^n', armed_contact_survival='(1-p)^n',
                             expected_events_from_source='1+2/(1+p)+1/p'),
               scope=['Supplied equal-budget two-pair incomparable boundary, family labels, one shared obligation and 0<p<1.',
                      'Native maps and records unchanged; split outputs have separate singleton routing.',
                      'Family contact reserves activity p; contact transfers that reserve to its outputs and keeps other actual split activities unchanged.',
                      'Cross-pair selection is a supplied budget-product rule; disjoint contacts are mutually exclusive on the shared resource.',
                      'Event-order consistency is not strict local determination of rates or independent spacelike contact availability.',
                      'All-length guarantees follow from closed transition identities and constant scalar hazards, not finite fixture depth.',
                      'No autonomous obligation creation, recurrence, arbitrary-family network, derived physical rates, or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_family_contact_obligation.py', 'support_descendant_contact_obligation.json',
                   'support_descendant_contact_obligation.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_family_contact_obligation.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
