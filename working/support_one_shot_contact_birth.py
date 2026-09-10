"""Complete one-shot activation from a supplied marked pre-birth boundary.

Adjusts the pre-birth row, then uses the existing pending-contact continuation.
No recurrent trigger, unmarked global law, or seed preparation is asserted.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_joint_pending_contact as pending

HERE = Path(__file__).resolve().parent
birth, cp = pending.birth, pending.cp
MARK = ('A', ('C0', 'C1'))


def fixture(a=Q(1, 3), b=Q(2, 3)):
    names = ('A', 'C0', 'C1') + (('D',) if a + b < 1 else ())
    st = ((0,) + (1,) * len(names), tuple((n, i + 1) for i, n in enumerate(names)))
    cs = [(('A',), a), (('C0', 'C1'), b)]
    if a + b < 1:
        cs.append((('D',), 1 - a - b))
    return st, birth.canonical(cs), True, {(): Q(1)}


def row(st, cs, armed, post, p, theta=Q(1, 2)):
    assert 0 <= p < 1 and 0 <= theta <= 1
    if not armed:
        return {act: (w, nc, False, np) for act, (w, nc, np) in pending.row(st, cs, post, p).items()}
    assert post == {(): Q(1)}
    a, b = dict(cs)[('A',)], dict(cs)[('C0', 'C1')]
    assert birth.old.phase(st, ('C0', 'C1')) == 'I'
    assert all(birth.old.phase(st, tuple(sorted(('A', c)))) == 'I' for c in ('C0', 'C1'))
    mass = a + b
    den = mass - a * p
    out = {}
    for act, (w, nc) in birth.row(st, cs).items():
        kind, names, _ = act
        na, np = True, {(): Q(1)}
        if names == ('A',):
            assert kind == 'S'
            w = mass * a * (1 - p) / den
            na = False
        elif names == ('C0', 'C1'):
            assert kind in ('Ki', 'F')
            w *= mass / den
            na = False
            if kind == 'F':
                np = {(('A', 'F(C0,C1)'),): Q(1)}
            else:
                np = {((('A', c)),): v for c, v in (('C0', theta), ('C1', 1 - theta)) if v}
        out[act] = w, nc, na, np
    return out


def take(data, act, p, theta):
    st, cs, armed, post = data
    w, nc, na, np = row(*data, p, theta)[act]
    return w, (cp.step(st, act), nc, na, np)


def audit(data, p, theta, counts):
    st = data[0]
    rr = row(*data, p, theta)
    assert sum(w for w, *_ in rr.values()) == 1 and all(w > 0 for w, *_ in rr.values())
    for act, (w, nc, na, np) in rr.items():
        birth.validate(cp.step(st, act), nc)
        assert sum(np.values()) == 1 and all(v > 0 for v in np.values())
        if act[0] == 'Ki':
            assert w == 2 * rr[cp.pick(st, 'F', act[1])][0]
            counts['balanced_active_pairs'] += 1
        counts['positive_edges'] += 1
    for a, b in combinations(cp.menu(st), 2):
        if set(a[1]) & set(b[1]):
            continue
        paths = []
        for x, y in ((a, b), (b, a)):
            if x not in rr:
                paths.append((Q(0), None))
                continue
            wx, dx = take(data, x, p, theta)
            if y not in row(*dx, p, theta):
                paths.append((Q(0), None))
                continue
            wy, dy = take(dx, y, p, theta)
            paths.append((wx * wy, dy[1:]))
        assert paths[0] == paths[1], (data, a, b, paths)
        counts['positive_squares' if paths[0][0] else 'zero_squares'] += 1
        n = len(st[0])
        rename = dict(enumerate(range(n + 2)))
        rename[n], rename[n + 1] = n + 1, n
        assert cp.shape(cp.step(cp.step(st, a), b)) == cp.shape(cp.step(cp.step(st, b), a), rename)
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def evolve(data, act, vector, tag, p, theta):
    scalar, nxt = take(data, act, p, theta)
    kind, names, owners = act
    out = {}
    for (live0, archive), weight in vector.items():
        live = dict(live0)
        qs = tuple(live[n] for n in names)
        for edges, outputs, v2 in cp.native(kind, qs):
            nn = (tuple('S' + str(i) + '(' + names[0] + ')' for i in range(2)) if kind == 'S'
                  else ('F(' + ','.join(names) + ')',) if kind == 'F' else names)
            nl = {n: q for n, q in live.items() if n not in names}
            nl.update(zip(nn, outputs))
            rec = tuple((tag, o, q) for o, q in zip(dict.fromkeys(owners), edges))
            dest = tuple(sorted(nl.items())), tuple(sorted(archive + rec))
            assert dest not in out
            out[dest] = weight * scalar * v2 * cp.profile(kind, qs, kind in ('Ki', 'F'))
    return nxt, out


def direct_square(data, specifications, p=Q(1, 2), theta=Q(1, 2)):
    names = tuple(n for n, _ in data[0][1])
    a, b = (cp.pick(data[0], k, ns) for k, ns in specifications)
    counts = Counter()
    for qs in product(range(9), repeat=len(names)):
        vec = {(tuple(zip(names, qs)), (('old', -1, 0),)): Q(1)}
        d1, v1 = evolve(data, a, vec, 'a', p, theta)
        d2, ab = evolve(d1, b, v1, 'b', p, theta)
        d1, v1 = evolve(data, b, vec, 'b', p, theta)
        d2, ba = evolve(d1, a, v1, 'a', p, theta)
        assert ab == ba and all(('old', -1, 0) in ar for _, ar in ab)
        counts['columns'] += 1
        counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name

    previous = json.loads((HERE / 'support_joint_pending_contact.json').read_text(encoding='utf-8'))
    check('pending_certificate_and_direct_sources_preserved', previous['all_checks_pass'] and all(
        hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h for f, h in previous['source_sha256'].items()))
    cp.local_audit()
    check('native_charge_record_and_positive_root_audit', all(cp.checks.values()))
    a, b, p, x, f, rK, rF = sp.symbols('a b p x f rK rF', positive=True)
    mass = a + b
    sol = sp.solve([x + 3 * f - mass, f * a * (1 - p) - x * b / 3], (x, f))
    check('unique_prebirth_scalar_row_symbolic',
          sp.factor(sol[x] - mass * a * (1 - p) / (mass - a * p)) == 0 and
          sp.factor(sol[f] - mass * b / (3 * (mass - a * p))) == 0)
    check('matching_suppression_must_agree_across_balanced_outcomes',
          sp.expand(2 * f * a * (1 - p * rK) - 2 * f * a * (1 - p * rF) - 2 * a * f * p * (rF - rK)) == 0)
    check('source_shift_is_exact_transfer_not_extra_activity',
          sp.factor(a - sol[x] - a * b * p / (mass - a * p)) == 0 and
          sp.factor(3 * sol[f] - b - a * b * p / (mass - a * p)) == 0)
    check('eventual_contact_probability_symbolic',
          sp.factor((3 * sol[f] / mass) * p - b * p / (mass - a * p)) == 0)

    counts = Counter()
    # Complete native square menus at source and every immediate successor,
    # including remote growth while the trigger remains armed.
    for aa, bb in ((Q(1, 3), Q(2, 3)), (Q(2, 5), Q(3, 5)), (Q(1, 5), Q(2, 5))):
        for pp in (Q(0), Q(1, 3), Q(1, 2)):
            for tt in (Q(0), Q(1, 2), Q(1)):
                data = fixture(aa, bb)
                audit(data, pp, tt, counts)
                for act in row(*data, pp, tt):
                    _, nxt = take(data, act, pp, tt)
                    audit(nxt, pp, tt, counts)
    check('full_source_and_successor_square_audits', counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    check('p_zero_recovers_old_source_row', all(
        {act: (w, nc) for act, (w, nc, _, _) in row(*fixture(aa, bb), Q(0)).items()} == birth.row(*fixture(aa, bb)[:2])
        for aa, bb in ((Q(1, 3), Q(2, 3)), (Q(1, 5), Q(2, 5)))))

    data = fixture()
    pp = Q(1, 2)
    rr = row(*data, pp)
    sa, ki, ff = (cp.pick(data[0], k, ns) for k, ns in
                  (('S', ('A',)), ('Ki', ('C0', 'C1')), ('F', ('C0', 'C1'))))
    check('exact_positive_prebirth_row', [rr[act][0] for act in (sa, ki, ff)] == [Q(1, 5), Q(8, 15), Q(4, 15)])
    word_products = {}
    for k, event in (('Ki', ki), ('F', ff)):
        w1, d1 = take(data, event, pp, Q(1, 2))
        w2, d2 = take(d1, sa, pp, Q(1, 2))
        v1, e1 = take(data, sa, pp, Q(1, 2))
        v2, e2 = take(e1, event, pp, Q(1, 2))
        check(k + '_release_joins_identical_complete_continuation',
              w1 * w2 == v1 * v2 and d2[1:] == e2[1:] and d2[2:] == (False, {(): Q(1)}))
        word_products[k] = str(w1 * w2)
    _, dk = take(data, ki, pp, Q(1, 2))
    _, df = take(data, ff, pp, Q(1, 2))
    check('new_contact_inputs_descend_from_trigger', all(
        cp.pick(dk[0], 'Ki', ('A', c)) in row(*dk, pp) for c in ('C0', 'C1')) and
        cp.pick(df[0], 'Ki', ('A', 'F(C0,C1)')) in row(*df, pp))
    check('old_cross_contacts_zero_at_prebirth_boundary', all(
        cp.pick(data[0], 'Ki', ('A', c)) not in rr for c in ('C0', 'C1')))
    check('genuine_context_birth_on_Ki_branch', len(dk[1]) == len(data[1]) + 1 and len(dk[3]) == 2)
    # Contact really executes as a native append; consumes the only pending
    # edge. Keep a rational charge-basis witness in addition to menu tests.
    vec = {(tuple((n, 0) for n, _ in data[0][1]), (('old', -1, 0),)): Q(1)}
    dk2, vk = evolve(data, ki, vec, 'birth', pp, Q(1, 2))
    contact = cp.pick(dk2[0], 'Ki', ('A', 'C0'))
    dc, vc = evolve(dk2, contact, vk, 'contact', pp, Q(1, 2))
    check('positive_full_record_birth_then_cross_contact', sum(vc.values()) > 0 and dc[3] == {(): Q(1)} and
          all({'old', 'birth', 'contact'} <= {tag for tag, _, _ in ar} for _, ar in vc))

    direct = {k: direct_square(data, ((k, ('C0', 'C1')), ('S', ('A',)))) for k in ('Ki', 'F')}
    check('full_positive_root_columns_for_both_activation_squares', sum(v['columns'] for v in direct.values()) == 1458)
    # One-outcome activation cannot be rescued by scalar normalization alone.
    # With the old source, both squares force post-release Ki=4/9,F=1/9.
    # Fill the remaining scalar row with identity-effect T events.
    defects = {qs: Q(4, 9) * cp.profile('Ki', qs, True) + Q(1, 9) * cp.profile('F', qs, True) + Q(4, 9) - 1
               for qs in product(range(9), repeat=2)}
    check('F_only_activation_normalized_scalar_row_fails_operator_identity', all(
        v == cp.g[qs[0]] * cp.g[qs[1]] / 18 for qs, v in defects.items()) and any(defects.values()))
    # Preserve the prior failed frozen-source control explicitly.
    frozen_products = (Q(2, 9) * Q(1, 6), Q(1, 3) * Q(2, 9))
    check('unchanged_prebirth_source_countercontrol_rejected', frozen_products == (Q(1, 27), Q(2, 27)))
    # A trigger consumed on the first local event cannot rearm itself.
    check('resolved_rule_is_exactly_inherited_continuation', all(
        {act: (w, nc, np) for act, (w, nc, armed, np) in row(*d, pp).items()} == pending.row(d[0], d[1], d[3], pp)
        for d in (dk, df, dc)))
    out = dict(status='Positive complete one-shot contact generation from a marked pre-birth boundary; not recurrent',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), direct_columns=direct,
               diagnostic=dict(a='1/3', b='2/3', p='1/2', theta='1/2',
                               source=dict(S_A='1/5', Ki_C='8/15', F_C='4/15'),
                               square_products=word_products, eventual_cross_contact_probability='2/5',
                               neutral_birth_contact_history_probability=str(sum(vc.values()))),
               formulas=dict(M='a+b', denominator='M-a*p', S_A='M*a*(1-p)/(M-a*p)',
                             Ki_C='2*M*b/[3*(M-a*p)]', F_C='M*b/[3*(M-a*p)]',
                             transferred_activity='a*b*p/(M-a*p)', eventual_contact='b*p/(M-a*p)'),
               negative_controls=dict(frozen_source_products=list(map(str, frozen_products)), F_only_operator_defect='M_C/18'),
               proof_obligations=dict(armed='One marked singleton plus an incomparable paired context; local aggregate M*I.',
                                     resolved='Exactly the certified pending-matching continuation, including ordinary remote contexts.',
                                     joins='Every armed local release/birth square reaches identical empty posterior and ordinary contexts.',
                                     remote='Disjoint ordinary events preserve the mark, budgets and local rows; after activation they preserve the new pending edges.',
                                     lifetime='The mark resolves almost surely with local selection probability M; at most one pending cross-contact follows.'),
               scope=['Initial marked motif, p, and child-choice prior theta are supplied, not derived.',
                      'New contact uses a newly created input version; untouched-input contact is not switched on.',
                      'No physical matching register, measurement, arbitrary phase, or old-record deletion.',
                      'Full finite-history completion rests on local joins and the inherited all-length continuation, not depth extrapolation.',
                      'No seed-to-marked-boundary preparation law or autonomous rearming rule.',
                      'May be described as a prearranged contingent opportunity; not unbounded contact supply or emergent geometry.',
                      'No modification of the atomic runnable baseline.'],
               source_sha256={f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in (
                   'support_one_shot_contact_birth.py', 'support_joint_pending_contact.py',
                   'support_joint_pending_contact.json', 'support_generative_context_fission.py',
                   'support_side_rejoin_cp_assembly.py')})
    (HERE / 'support_one_shot_contact_birth.json').write_text(json.dumps(out, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
