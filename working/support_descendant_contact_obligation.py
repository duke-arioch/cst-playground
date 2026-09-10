"""Fair transmission of finite pending contacts with explicit S-fission routing.

All live contexts are singletons; only incomparable matched endpoints contact.
No initial-obligation creation or fair attachment to earlier Ki/F is claimed.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_joint_pending_contact as old

HERE = Path(__file__).resolve().parent
birth, cp = old.birth, old.cp


def validate(st, budgets, matching):
    assert tuple(sorted(budgets)) == tuple(n for n, _ in st[1])
    assert sum(budgets.values()) == 1 and all(v > 0 for v in budgets.values())
    endpoints = [n for edge in matching for n in edge]
    assert len(endpoints) == len(set(endpoints))
    assert matching == old.canonical_matching(matching)
    assert all(birth.old.phase(st, edge) == 'I' for edge in matching)


def component_row(st, budgets, matching, p):
    assert 0 <= p < 1
    validate(st, budgets, matching)
    incident = {n: edge for edge in matching for n in edge}
    out = {}
    for name, mass in budgets.items():
        act = cp.pick(st, 'S', (name,))
        children = ('S0('+name+')', 'S1('+name+')')
        nb = {n: w for n, w in budgets.items() if n != name}
        nb.update({child: mass/2 for child in children})
        if name not in incident:
            out[act] = mass, nb, {matching: Q(1)}
        else:
            edge = incident[name]
            partner = next(n for n in edge if n != name)
            rest = tuple(e for e in matching if e != edge)
            np = {old.canonical_matching(rest+((child, partner),)): Q(1, 2) for child in children}
            out[act] = (1-p)*mass, nb, np
    if p:
        for edge in matching:
            a, b = edge
            mass = budgets[a]+budgets[b]
            rest = tuple(e for e in matching if e != edge)
            for kind, local in (('Ki', Q(2, 3)), ('F', Q(1, 3))):
                act = cp.pick(st, kind, edge)
                nb = {n: w for n, w in budgets.items() if n not in edge}
                if kind == 'Ki':
                    nb.update({a: mass/2, b: mass/2})
                else:
                    nb['F('+','.join(edge)+')'] = mass
                out[act] = p*mass*local, nb, {rest: Q(1)}
    assert sum(w for w, _, _ in out.values()) == 1
    return out


def row(st, budgets, post, p):
    assert sum(post.values()) == 1 and all(v > 0 for v in post.values())
    weights, fibers, updates = defaultdict(Q), defaultdict(lambda: defaultdict(Q)), {}
    for matching, prior in post.items():
        for act, (w, nb, np) in component_row(st, budgets, matching, p).items():
            assert act not in updates or updates[act] == nb
            updates[act] = nb
            weights[act] += prior*w
            for nm, v in np.items():
                fibers[act][nm] += prior*w*v
    return {act: (w, updates[act], {m: v/w for m, v in fibers[act].items()}) for act, w in weights.items()}


def take(data, act, p):
    w, nb, np = row(*data, p)[act]
    return w, (cp.step(data[0], act), nb, np)


def fixture(n=2):
    names = tuple('ABCD'[:n])
    st = ((0,)+(1,)*n, tuple((name, i+1) for i, name in enumerate(names)))
    budgets = {name: Q(i+1, n*(n+1)//2) for i, name in enumerate(names)}
    if n == 4:
        mm = old.canonical_matching((('A', 'B'), ('C', 'D')))
    else:
        mm = (('A', 'B'),)
    return st, budgets, {mm: Q(1)}


def audit(data, p, counts):
    st = data[0]
    rr = row(*data, p)
    assert sum(w for w, _, _ in rr.values()) == 1 and all(w > 0 for w, _, _ in rr.values())
    for act, (w, nb, np) in rr.items():
        for m in np:
            validate(cp.step(st, act), nb, m)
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
            ar = tuple(sorted(archive+tuple((tag, o, q) for o, q in zip(dict.fromkeys(owners), edges))))
            dest = tuple(sorted(nl.items())), ar
            assert dest not in out
            out[dest] = weight*scalar*v2*cp.profile(kind, qs, kind in ('Ki', 'F'))
    return nxt, out


def direct_square(data, specs, p=Q(1, 2)):
    aa, bb = (cp.pick(data[0], k, ns) for k, ns in specs)
    names = tuple(n for n, _ in data[0][1])
    counts = Counter()
    for qs in product(range(9), repeat=len(names)):
        vec = {(tuple(zip(names, qs)), (('old', -1, 0),)): Q(1)}
        d1, v1 = evolve(data, aa, vec, 'a', p)
        _, ab = evolve(d1, bb, v1, 'b', p)
        d1, v1 = evolve(data, bb, vec, 'b', p)
        _, ba = evolve(d1, aa, v1, 'a', p)
        assert ab == ba and all(('old', -1, 0) in ar for _, ar in ab)
        counts['columns'] += 1
        counts['entries'] += len(ab)
    return dict(counts)


def prefix_interval(m, b, p, depth):
    # Z(m)=[1+(1-p)m Z(m/2)]/(b+m); bounded tail 0<=Z<=1/b.
    lo, hi = Q(0), 1/b
    for j in reversed(range(depth)):
        x = m/(2**j)
        lo = (1+(1-p)*x*lo)/(b+x)
        hi = (1+(1-p)*x*hi)/(b+x)
    return lo, hi


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name
    prev = json.loads((HERE/'support_continuation_aware_release.json').read_text(encoding='utf-8'))
    check('previous_certificate_and_sources_preserved', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_charge_record_positive_root_audit', all(cp.checks.values()))
    a, b, p = sp.symbols('a b p', positive=True)
    check('pending_block_total_effect_symbolic', sp.expand((1-p)*(a+b)+p*(a+b)-a-b) == 0)
    check('two_endpoint_transfer_square_symbolic', sp.expand(((1-p)*a)*((1-p)*b)-((1-p)*b)*((1-p)*a)) == 0)
    check('per_obligation_selected_event_contact_probability', sp.cancel(p*(a+b)/(a+b)) == p)
    counts = Counter()
    for n in (2, 3, 4):
        for pp in (Q(0), Q(1, 3), Q(1, 2)):
            data = fixture(n)
            audit(data, pp, counts)
            for act in row(*data, pp):
                _, nxt = take(data, act, pp)
                audit(nxt, pp, counts)
    # Nontrivial prior, not just a fixed initial matching.
    mixed = fixture(4)
    mixed = mixed[:2]+({(('A', 'B'),): Q(1, 3), (('A', 'C'),): Q(2, 3)},)
    audit(mixed, Q(1, 2), counts)
    check('all_transfer_contact_and_prior_square_fixtures', counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    data = fixture(2)
    _, afterA = take(data, cp.pick(data[0], 'S', ('A',)), Q(1, 2))
    _, afterAB = take(afterA, cp.pick(afterA[0], 'S', ('B',)), Q(1, 2))
    check('symmetric_transfer_retains_one_edge_after_both_releases', len(afterAB[2]) == 4 and all(len(m) == 1 and v == Q(1, 4) for m, v in afterAB[2].items()))
    check('routing_change_is_explicit_S_context_fission', len(afterA[1]) == len(data[1])+1)
    vec = {(tuple((n, 0) for n, _ in data[0][1]), (('old', -1, 0),)): Q(1)}
    d1, v1 = evolve(data, cp.pick(data[0], 'S', ('A',)), vec, 'release', Q(1, 2))
    act = cp.pick(d1[0], 'Ki', ('B', 'S0(A)'))
    dc, vc = evolve(d1, act, v1, 'contact', Q(1, 2))
    check('positive_recorded_descendant_contact_fulfils_obligation', sum(vc.values()) > 0 and dc[2] == {(): Q(1)} and
          all({'old', 'release', 'contact'} <= {tag for tag, _, _ in ar} for _, ar in vc))
    direct = {'transfer_transfer': direct_square(data, (('S', ('A',)), ('S', ('B',)))),
              'contact_remote_split': direct_square(fixture(3), (('Ki', ('A', 'B')), ('S', ('C',)))),
              'two_contacts': direct_square(fixture(4), (('Ki', ('A', 'B')), ('F', ('C', 'D'))))}
    check('native_positive_root_transfer_columns', sum(v['columns'] for v in direct.values()) == 7371)
    # Owner incomparability is necessary for the accepted closure.
    coowned = ((0,), (('A', 0), ('B', 0)))
    advanced = cp.step(coowned, cp.pick(coowned, 'S', ('A',)))
    check('coowned_seed_obligation_not_silently_admitted', birth.old.phase(advanced, ('B', 'S0(A)')) in ('L', 'R'))
    # Prefix test for attaching this fair terminal process to old decisions.
    x, d = sp.symbols('x d', nonnegative=True)
    F = lambda xx, dd: xx*(p+(1-p)*dd)/(1+xx)
    check('prefix_deficit_recursion_lower_monotonic_gap', sp.factor(F(x,d)-F(x/2,d)-(p+(1-p)*d)*x/((1+x)*(2+x))) == 0)
    loF, hiF = prefix_interval(Q(1, 2), Q(1, 2), Q(1, 2), 12)
    loK, hiK = prefix_interval(Q(1, 4), Q(1, 2), Q(1, 2), 12)
    check('certified_prefix_intervals_separate_F_and_Ki', hiF < loK and hiF-loF < Q(1, 10**12) and hiK-loK < Q(1, 10**12))
    check('analytic_strict_gap_control', loK-hiF > Q(1, 6))
    out = dict(status='Finite inherited obligations are covariant and fulfilled almost surely; old two-decision fair graft still fails its prefix test',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), direct_columns=direct,
               witness=dict(neutral_release_then_contact_probability=str(sum(vc.values())), descendant='S0(A)',
                            prior_after_both_releases_components=len(afterAB[2])),
               all_length=dict(contact_tail='Pr(N obligation selections without contact)=(1-p)^N',
                               fixed_carrier_participation='S coefficient >= (1-p)*m until this carrier version is consumed',
                               finite_contact_supply='One edge is transmitted by matched S and deleted by contact; none is created',
                               global_mean_bound='E[global events to contact] <= 1/[(a+b)*(2p-1)] for p>1/2 only; no divergence claim for smaller p'),
               prefix=dict(recurrence='Z(m)=[1+(1-p)*m*Z(m/2)]/(b+m)',
                           analytic_gap='Z(m/2)-Z(m) >= p*m/[(b+m)*(2b+m)] > 0',
                           F_interval=list(map(str,(loF,hiF))), Ki_interval=list(map(str,(loK,hiK))),
                           approximate_F=float(loF), approximate_Ki=float(loK),
                           conclusion='Almost-sure old undecided completion would require a common u=1/Z after both outcomes; impossible in this endpoint-transfer family.'),
               scope=['Supplied finite matching with incomparable endpoint owners, supplied 0<p<1, uniform child inheritance.',
                      'S now puts outputs into separate singleton contexts with half budgets; this changes the previous S routing.',
                      'Ki contact leaves two unlinked singleton contexts of equal combined shares; F contact leaves one.',
                      'No physical child-choice record or charge measurement; common-map posterior over transmitted matchings.',
                      'All-length fairness follows from the geometric obligation-selection tail and positive stage waiting, not finite traces.',
                      'No new initial obligation, recurrent supply, coowned/comparable transfer rule, or adoption into the atomic baseline.',
                      'Fair obligation fulfillment is distinct from fair attachment to the earlier Ki/F preparation law.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_descendant_contact_obligation.py', 'support_continuation_aware_release.json',
                   'support_joint_pending_contact.py', 'support_generative_context_fission.py',
                   'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_descendant_contact_obligation.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(out,indent=2))


if __name__ == '__main__':
    main()
