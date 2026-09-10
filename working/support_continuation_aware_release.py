"""Complete coupled-release control, with an explicit fairness cost.

Prepared equal-budget two-pair boundary. A positive posterior mixture keeps
the unresolved decision available at every finite history but can starve it
forever. No adoption, seed law, or fair recurrent activation is claimed.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_joint_pending_contact as pending

HERE = Path(__file__).resolve().parent
birth, cp = pending.birth, pending.cp
ROOT = ('root',)


def H(a, b, p):
    return (a+b)*b/(a+b-a*p)


def initial():
    st = ((0, 1, 1, 1, 1), (('A0', 1), ('A1', 2), ('C0', 3), ('C1', 4)))
    return st, birth.canonical([(('A0', 'A1'), Q(1, 2)), (('C0', 'C1'), Q(1, 2))]), {ROOT: Q(1)}


def component_row(st, cs, component, p):
    mode = component[0]
    if mode == 'pending':
        return {act: (w, nc, {('pending', nm): Q(1)}) for act, (w, nc, nm) in
                pending.component_row(st, cs, component[1], p).items()}
    old = birth.row(st, cs)
    if mode == 'escape':
        frozen = component[1]
        active_mass = 1 - dict(cs)[frozen]
        return {act: (w/active_mass, nc, {component: Q(1)}) for act, (w, nc) in old.items()
                if not set(act[1]) & set(frozen)}
    if mode == 'root':
        out = {}
        u = H(Q(1, 4), Q(1, 2), p)
        for act, (w, nc) in old.items():
            kind, names, _ = act
            frozen = ('C0', 'C1') if names == ('A0', 'A1') else ('A0', 'A1')
            assert kind in ('Ki', 'F')
            waiting = names if kind == 'Ki' else ('F('+','.join(names)+')',)
            m = Q(1, 4) if kind == 'Ki' else Q(1, 2)
            lam = u/H(m, Q(1, 2), p)
            assert 0 < lam <= 1
            nxt = {('armed', name, frozen): lam/len(waiting) for name in waiting}
            if lam < 1:
                nxt[('escape', frozen)] = 1-lam
            out[act] = w, nc, nxt
        return out
    assert mode == 'armed'
    waiter, pair = component[1:]
    a, b = dict(cs)[(waiter,)], dict(cs)[pair]
    mass = a+b
    out = {}
    for act, (w, nc) in old.items():
        kind, names, _ = act
        nxt = {component: Q(1)}
        if names == (waiter,):
            assert kind == 'S'
            w = mass*a*(1-p)/(mass-a*p)
            nxt = {('pending', ()): Q(1)}
        elif names == pair:
            assert kind in ('Ki', 'F')
            w *= mass/(mass-a*p)
            partners = pair if kind == 'Ki' else ('F('+','.join(pair)+')',)
            nxt = {('pending', pending.canonical_matching(((waiter, partner),))): Q(1, len(partners))
                   for partner in partners}
        out[act] = w, nc, nxt
    return out


def row(st, cs, post, p):
    assert 0 <= p < 1 and sum(post.values()) == 1 and all(v > 0 for v in post.values())
    weights, fibers, contexts = defaultdict(Q), defaultdict(lambda: defaultdict(Q)), {}
    for component, prior in post.items():
        cr = component_row(st, cs, component, p)
        assert sum(w for w, _, _ in cr.values()) == 1
        for act, (w, nc, nxt) in cr.items():
            assert w > 0 and sum(nxt.values()) == 1
            assert act not in contexts or contexts[act] == nc
            contexts[act] = nc
            weights[act] += prior*w
            for key, val in nxt.items():
                fibers[act][key] += prior*w*val
    out = {act: (w, contexts[act], {key: v/w for key, v in fibers[act].items()}) for act, w in weights.items()}
    assert sum(w for w, _, _ in out.values()) == 1
    return out


def take(data, act, p):
    w, nc, np = row(*data, p)[act]
    return w, (cp.step(data[0], act), nc, np)


def audit(data, p, counts):
    st = data[0]
    rr = row(*data, p)
    for act, (w, nc, np) in rr.items():
        birth.validate(cp.step(st, act), nc)
        if act[0] == 'Ki':
            assert w == 2*rr[cp.pick(st, 'F', act[1])][0]
            counts['balanced_pairs'] += 1
        counts['positive_edges'] += 1
    for a, b in combinations(cp.menu(st), 2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        for x, y in ((a, b), (b, a)):
            if x not in rr:
                paths.append((Q(0), None))
                continue
            wx, dx = take(data, x, p)
            if y not in row(*dx, p):
                paths.append((Q(0), None))
                continue
            wy, dy = take(dx, y, p)
            paths.append((wx*wy, dy[1:]))
        assert paths[0] == paths[1], (a, b, paths)
        n = len(st[0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        assert cp.shape(cp.step(cp.step(st, a), b)) == cp.shape(cp.step(cp.step(st, b), a), rename)
        counts['positive_squares' if paths[0][0] else 'zero_squares'] += 1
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
            rec = tuple((tag, o, q) for o, q in zip(dict.fromkeys(owners), edges))
            dest = tuple(sorted(nl.items())), tuple(sorted(archive+rec))
            assert dest not in out
            out[dest] = weight*scalar*v2*cp.profile(kind, qs, kind in ('Ki', 'F'))
    return nxt, out


def direct_square(data, specs, p=Q(1, 2)):
    names = tuple(n for n, _ in data[0][1])
    a, b = (cp.pick(data[0], k, ns) for k, ns in specs)
    counts = Counter()
    for qs in product(range(9), repeat=len(names)):
        vec = {(tuple(zip(names, qs)), (('old', -1, 0),)): Q(1)}
        d1, v1 = evolve(data, a, vec, 'a', p)
        _, ab = evolve(d1, b, v1, 'b', p)
        d1, v1 = evolve(data, b, vec, 'b', p)
        _, ba = evolve(d1, a, v1, 'a', p)
        assert ab == ba and all(('old', -1, 0) in ar for _, ar in ab)
        counts['columns'] += 1
        counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    for cert in ('support_joint_descendant_activation_gate.json', 'support_one_shot_contact_birth.json'):
        prev = json.loads((HERE/cert).read_text(encoding='utf-8'))
        check(cert+'_and_sources_preserved', prev['all_checks_pass'] and all(
            hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_charge_and_positive_root_audit', all(cp.checks.values()))
    p = sp.symbols('p', positive=True)
    hf, hk = H(sp.Rational(1, 2), sp.Rational(1, 2), p), H(sp.Rational(1, 4), sp.Rational(1, 2), p)
    check('equalized_response_and_escape_weight_symbolic', sp.factor(1-hk/hf-p/(2*(3-p))) == 0)
    # Sum all A-only prefixes in the prescribed post-C continuation.
    # Ordinary A growth contributes a self-loop in this reduced calculation.
    b, a, m = sp.Rational(1, 2), sp.Rational(1, 2), sp.Rational(1, 4)
    Zempty = 1/b
    ZF = 1+a*(1-p)*Zempty
    r_after = sp.Rational(1, 2)/(1-p/2)
    Zone = (1+m*(1-p*r_after)*Zempty)/(1-m)
    ZK = 1+2*m*(1-p/2)*Zone
    check('all_prefix_completion_sums_equal_inverse_natural_activity', sp.factor(ZF-1/hf) == 0 and sp.factor(ZK-1/hk) == 0)
    check('fair_completion_requires_incompatible_common_response', sp.factor(ZK-ZF-p/3) == 0)
    check('contact_plus_escape_probability_identity', sp.factor(hk*p/sp.Rational(3, 4)-2*p/(3-p)) == 0 and
          sp.factor(hk*p+(1-hk/hf)-2*p/(3-p)) == 0)

    counts = Counter()
    for pp in (Q(0), Q(1, 3), Q(1, 2)):
        data = initial()
        audit(data, pp, counts)
        for act in row(*data, pp):
            _, d1 = take(data, act, pp)
            audit(d1, pp, counts)
            for act2 in row(*d1, pp):
                _, d2 = take(d1, act2, pp)
                audit(d2, pp, counts)
    check('complete_root_and_two_successor_layers_pass', counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    check('p_zero_source_recovers_ordinary_row', {act: (w, nc) for act, (w, nc, _) in row(*initial(), Q(0)).items()} == birth.row(*initial()[:2]))
    # All four original decisions join the same pending distribution.
    data = initial()
    joins = {}
    for ka, kc in product(('Ki', 'F'), repeat=2):
        aa, cc = cp.pick(data[0], ka, ('A0', 'A1')), cp.pick(data[0], kc, ('C0', 'C1'))
        ends = []
        for first, second in ((aa, cc), (cc, aa)):
            w1, d1 = take(data, first, Q(1, 2))
            w2, d2 = take(d1, second, Q(1, 2))
            ends.append((w1*w2, d2[1:]))
        assert ends[0] == ends[1]
        assert all(key[0] == 'pending' and len(key[1]) == 1 for key in ends[0][1][1])
        joins[ka+'/'+kc] = str(ends[0][0])
    check('four_decision_orders_join_identical_pending_future', len(joins) == 4)

    _, df = take(data, cp.pick(data[0], 'F', ('A0', 'A1')), Q(1, 2))
    waiter = 'F(A0,A1)'
    _, released = take(df, cp.pick(df[0], 'S', (waiter,)), Q(1, 2))
    check('release_retains_coupled_posterior', released[2] == {('pending', ()): Q(3, 4), ('escape', ('C0', 'C1')): Q(1, 4)})
    check('discarding_release_posterior_reintroduces_square_defect', Q(1, 5)*Q(1, 4) == Q(2, 5)*Q(1, 8) and Q(2, 5)*Q(1, 6) != Q(1, 20))
    survival = []
    current = released
    for n in range(7):
        rr = row(*current, Q(1, 2))
        c_activity = sum(w for act, (w, _, _) in rr.items() if act[1] == ('C0', 'C1'))
        expected = Q(3, 2*(3+2**n))
        assert c_activity == expected > 0
        audit(current, Q(1, 2), counts)
        survival.append(dict(A_only_events=n, C_activity=str(c_activity)))
        act = next(act for act in rr if not set(act[1]) & {'C0', 'C1'})
        _, current = take(current, act, Q(1, 2))
    check('finite_positive_rates_can_have_positive_infinite_starvation', len(survival) == 7)
    direct = {ka+'/'+kc: direct_square(data, ((ka, ('A0', 'A1')), (kc, ('C0', 'C1'))))
              for ka, kc in product(('Ki', 'F'), repeat=2)}
    for kc in ('Ki', 'F'):
        direct['release/'+kc] = direct_square(df, (('S', (waiter,)), (kc, ('C0', 'C1'))))
    check('full_positive_root_birth_and_coupled_release_columns', sum(v['columns'] for v in direct.values()) == 27702)
    first_F = [Q(1, 3)*cp.profile('F', qs, True) for qs in product(range(9), repeat=2)]
    check('uniform_starvation_bounds_for_control', min(first_F)/10 == Q(1, 60) and max(first_F)/10 == Q(17, 480))
    check('neutral_control_contact_and_starvation', Q(1, 6)/10 == Q(1, 60) and Q(2, 5)-Q(1, 60) == Q(23, 60))
    witness_data = initial()
    witness_vec = {(tuple((n, 0) for n, _ in witness_data[0][1]), (('old', -1, 0),)): Q(1)}
    for tag, kind, names in (('first', 'F', ('A0', 'A1')), ('second', 'F', ('C0', 'C1')),
                             ('contact', 'Ki', ('F(A0,A1)', 'F(C0,C1)'))):
        act = cp.pick(witness_data[0], kind, names)
        witness_data, witness_vec = evolve(witness_data, act, witness_vec, tag, Q(1, 2))
    check('actual_positive_two_decision_cross_contact_history', sum(witness_vec.values()) == Q(1, 288) and
          witness_data[2] == {('pending', ()): Q(1)} and
          all({'old', 'first', 'second', 'contact'} <= {tag for tag, _, _ in ar} for _, ar in witness_vec))
    out = dict(status='Complete coupled-release construction passes, but positive probability of permanent nonparticipation is unavoidable with the fixed terminal law',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), direct_columns=direct,
               diagnostic=dict(p='1/2', a='1/2', b='1/2', common_second_decision_activity='3/5',
                               after_first_Ki_completion_mixture='1', after_first_F_completion_mixture='9/10',
                               source_square_products=joins, release_posterior=dict(ordinary='3/4', escape='1/4'),
                               positive_finite_C_rates=survival, neutral_starvation='1/60', neutral_eventual_cross_contact='23/60',
                               neutral_F_F_Ki_history='1/288', discarded_posterior_square=['1/20', '1/15'],
                               starvation_range=['1/60', '17/480']),
               analytic=dict(completion_sum_rule='Pr(C eventually decides | first outcome tau)=u*Z_tau=u/H_tau',
                             Z_F='2-p', Z_K='2-2*p/3', common_u_max='3/[2*(3-p)]',
                             forced_starvation_after_F_min='p/[2*(3-p)]',
                             release_tail='After release: posterior ordinary=3/(3+2^n), C activity=3/[2*(3+2^n)] at p=1/2.'),
               scope=['Prepared equal-budget two-pair boundary and supplied p; no seed preparation or fair recurrence.',
                      'All charge maps, positive-root filters and old records retained; common-map positive mixtures, not coherent summation.',
                      'Escape components permanently freeze one undecided pair and rescale only the other family activity; the marginal law has positive finite-time decision coefficients.',
                      'The fairness bound assumes only the other family acts before the unresolved decision, unchanged balanced profiles, and the stated uniform one-edge post-decision pending laws.',
                      'All-length completion proof is by component laws and exact initial joins; finite fixture checks are regressions.',
                      'At most one generated pending cross-contact; no adoption as a physical or self-organizing universe.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_continuation_aware_release.py', 'support_joint_descendant_activation_gate.json',
                   'support_one_shot_contact_birth.json', 'support_joint_pending_contact.py',
                   'support_generative_context_fission.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_continuation_aware_release.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
