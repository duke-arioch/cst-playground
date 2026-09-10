"""Native T preparation succeeds; single-descendant quantum inheritance fails.

Separate diagnostics and a finite preparation extension of the one-shot law.
No recurrent mark creation or change to the runnable baseline.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_one_shot_contact_birth as one

HERE = Path(__file__).resolve().parent
birth, cp = one.birth, one.cp


def fixture(a=Q(1, 3), b=Q(2, 3)):
    st = ((0, 1, 1), (('A', 1), ('C0', 2), ('C1', 2)))
    cs = [(('A',), a), (('C0', 'C1'), b)]
    if a + b < 1:
        st = (st[0] + (1,), st[1] + (('D', 3),))
        cs.append((('D',), 1 - a - b))
    return st, birth.canonical(cs), True, {(): Q(1)}


def row(st, cs, armed, post, p, theta=Q(1, 2)):
    if not armed or birth.old.phase(st, ('C0', 'C1')) == 'I':
        return one.row(st, cs, armed, post, p, theta)
    assert 0 <= p < 1 and post == {(): Q(1)}
    a, b = dict(cs)[('A',)], dict(cs)[('C0', 'C1')]
    assert all(birth.old.phase(st, ('A', c)) == 'I' for c in ('C0', 'C1'))
    phase = birth.old.phase(st, ('C0', 'C1'))
    r = {'C': 2, 'L': 1, 'R': 1}[phase]
    mass = a + b
    x = a / (1 + p / (1 - p) * (b / mass) ** (r + 1))
    y = mass - x
    out = {}
    for act, (w, nc) in birth.row(st, cs).items():
        na = True
        if act[1] == ('A',):
            assert act[0] == 'S'
            w, na = x, False
        elif set(act[1]) <= {'C0', 'C1'}:
            assert act[0] == 'T'
            w *= y / b
        out[act] = w, nc, na, {(): Q(1)}
    return out


def take(data, act, p, theta=Q(1, 2)):
    w, nc, na, np = row(*data, p, theta)[act]
    return w, (cp.step(data[0], act), nc, na, np)


def audit(data, p, theta, counts):
    st = data[0]
    rr = row(*data, p, theta)
    assert sum(w for w, *_ in rr.values()) == 1
    for act, (w, nc, na, np) in rr.items():
        assert w > 0
        birth.validate(cp.step(st, act), nc)
        assert sum(np.values()) == 1
        if act[0] == 'Ki':
            assert w == 2 * rr[cp.pick(st, 'F', act[1])][0]
            counts['balanced_pairs'] += 1
        counts['edges'] += 1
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
        n = len(st[0])
        rename = dict(enumerate(range(n + 2)))
        rename[n], rename[n + 1] = n + 1, n
        assert cp.shape(cp.step(cp.step(st, a), b)) == cp.shape(cp.step(cp.step(st, b), a), rename)
        counts['positive_squares' if paths[0][0] else 'zero_squares'] += 1
        counts['native_squares'] += 1
    counts['fixtures'] += 1


def evolve(data, act, vec, tag, p):
    scalar, nxt = take(data, act, p)
    kind, names, owners = act
    out = {}
    for (live0, archive), weight in vec.items():
        live = dict(live0)
        qs = tuple(live[n] for n in names)
        for edges, outputs, v2 in cp.native(kind, qs):
            nn = (tuple('S' + str(i) + '(' + names[0] + ')' for i in range(2)) if kind == 'S'
                  else ('F(' + ','.join(names) + ')',) if kind == 'F' else names)
            nl = {n: q for n, q in live.items() if n not in names}
            nl.update(zip(nn, outputs))
            ar = tuple(sorted(archive + tuple((tag, o, q) for o, q in zip(dict.fromkeys(owners), edges))))
            key = tuple(sorted(nl.items())), ar
            assert key not in out
            out[key] = weight * scalar * v2 * cp.profile(kind, qs, kind in ('Ki', 'F'))
    return nxt, out


def direct_square(data, specs):
    aa, bb = (cp.pick(data[0], k, ns) for k, ns in specs)
    names = tuple(n for n, _ in data[0][1])
    counts = Counter()
    for qs in product(range(9), repeat=len(names)):
        vec = {(tuple(zip(names, qs)), (('old', -1, 0),)): Q(1)}
        d1, v1 = evolve(data, aa, vec, 'a', Q(1, 2))
        _, ab = evolve(d1, bb, v1, 'b', Q(1, 2))
        d1, v1 = evolve(data, bb, vec, 'b', Q(1, 2))
        _, ba = evolve(d1, aa, v1, 'a', Q(1, 2))
        assert ab == ba and all(('old', -1, 0) in ar for _, ar in ab)
        counts['columns'] += 1
        counts['entries'] += len(ab)
    return dict(counts)


def main():
    checks = {}
    def check(name, value):
        checks[name] = bool(value)
        assert value, name

    prev = json.loads((HERE / 'support_one_shot_contact_birth.json').read_text(encoding='utf-8'))
    check('previous_certificate_and_direct_source_hashes', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE / f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_charge_and_positive_root_audit', all(cp.checks.values()))
    a, b, p, z = sp.symbols('a b p z', positive=True)
    mass = a + b
    xr = a / (1 + p / (1 - p) * z)
    xm = a / (1 + p / (1 - p) * z * mass / b)
    check('preparation_recursion_symbolic', sp.factor(xr * b - (mass - xr) * xm) == 0)
    check('preparation_r_zero_equals_one_shot', sp.factor(xr.subs(z, b / mass) - mass * a * (1 - p) / (mass - a * p)) == 0)
    counts = Counter()
    for aa, bb in ((Q(1, 3), Q(2, 3)), (Q(1, 2), Q(1, 2)), (Q(1, 5), Q(2, 5))):
        for pp in (Q(0), Q(1, 3), Q(1, 2)):
            for theta in (Q(0), Q(1, 2), Q(1)):
                data = fixture(aa, bb)
                # Exhaust the preparation phase diagram, not increasing time cutoffs.
                stages = [data]
                for c in ('C0', 'C1'):
                    _, d1 = take(data, cp.pick(data[0], 'T', (c,)), pp, theta)
                    stages.append(d1)
                    other = 'C1' if c == 'C0' else 'C0'
                    _, d2 = take(d1, cp.pick(d1[0], 'T', (other,)), pp, theta)
                    stages.append(d2)
                for stage in stages:
                    audit(stage, pp, theta, counts)
                    for act in row(*stage, pp, theta):
                        _, nxt = take(stage, act, pp, theta)
                        audit(nxt, pp, theta, counts)
    check('complete_preparation_phase_and_successor_squares', counts['positive_squares'] > 0 and counts['zero_squares'] > 0)
    data = fixture()
    direct = {'T_T': direct_square(data, (('T', ('C0',)), ('T', ('C1',)))),
              'S_T_at_coowned': direct_square(data, (('S', ('A',)), ('T', ('C0',))))}
    _, d1 = take(data, cp.pick(data[0], 'T', ('C0',)), Q(1, 2))
    direct['S_T_at_comparable'] = direct_square(d1, (('S', ('A',)), ('T', ('C1',))))
    check('preparation_positive_root_full_columns', sum(v['columns'] for v in direct.values()) == 2187)
    witness = []
    vec = {(tuple((n, 0) for n, _ in data[0][1]), (('old', -1, 0),)): Q(1)}
    for index, (kind, names) in enumerate((('T', ('C0',)), ('T', ('C1',)), ('Ki', ('C0', 'C1')), ('Ki', ('A', 'C0')))):
        act = cp.pick(data[0], kind, names)
        w = row(*data, Q(1, 2))[act][0]
        data, vec = evolve(data, act, vec, 'event' + str(index), Q(1, 2))
        witness.append(dict(kind=kind, inputs=names, scalar=str(w)))
    check('native_preparation_then_birth_then_contact', data[2:] == (False, {(): Q(1)}) and sum(vec.values()) > 0 and
          all(len({tag for tag, _, _ in ar}) == 5 for _, ar in vec))

    # Exact obstruction for handing the opportunity to only one Ki child.
    H = lambda aa, bb, pp: (aa + bb) * bb / (aa + bb - aa * pp)
    delta = sp.factor(H(a, b, p) - H(a / 2, b, p))
    check('fixed_strength_inheritance_gap_symbolic', sp.factor(delta - a * b**2 * p / ((a + b - a*p) * (a + 2*b - a*p))) == 0)
    k, f, u, v, c, g = sp.symbols('k f u v c g')
    # Source pair coefficients 2f,f; after disjoint C they are 2g,g.
    check('balanced_diamond_requires_equal_C_successor_coefficient',
          sp.expand((2*f*u-c*2*g) - 2*(f*v-c*g) - 2*f*(u-v)) == 0)
    st = ((0, 1, 1, 1, 1), (('A0', 1), ('A1', 2), ('C0', 3), ('C1', 4)))
    cs = birth.canonical([(('A0', 'A1'), Q(1, 2)), (('C0', 'C1'), Q(1, 2))])
    successor_C = {}
    for kind in ('Ki', 'F'):
        act = cp.pick(st, kind, ('A0', 'A1'))
        _, nc = birth.row(st, cs)[act]
        ns = cp.step(st, act)
        choices = ('A0', 'A1') if kind == 'Ki' else ('F(A0,A1)',)
        vals = []
        for chosen in choices:
            rename = lambda name: 'A' if name == chosen else name
            rs = ns[0], tuple(sorted((rename(n), o) for n, o in ns[1]))
            rc = birth.canonical([(tuple(rename(n) for n in group), budget) for group, budget in nc])
            vals.append(one.row(rs, rc, True, {(): Q(1)}, Q(1, 2))[cp.pick(rs, 'F', ('C0', 'C1'))][0])
        assert len(set(vals)) == 1
        successor_C[kind] = vals[0]
    check('actual_native_successors_exhibit_inheritance_obstruction', successor_C == {'Ki': Q(1, 5), 'F': Q(2, 9)})
    # Forcing both squares with the ordinary source produces these A weights
    # after F_C. Add a positive identity-effect S_C remainder to normalize.
    defects = [Q(2, 5)*cp.profile('Ki', qs, True) + Q(2, 9)*cp.profile('F', qs, True) + Q(17, 45) - 1
               for qs in product(range(9), repeat=2)]
    check('scalar_normalized_forced_repair_fails_operator_row', defects == [-cp.g[x]*cp.g[y]/90 for x, y in product(range(9), repeat=2)])
    p_child = p * (a + 2*b) / (a + b)
    check('one_generation_strength_adjustment_matches_C_rate_only', sp.factor(H(a/2, b, p_child)-H(a, b, p)) == 0)
    # A dimensionless activity loading must be unchanged by every halving.
    n = sp.symbols('n', integer=True, nonnegative=True)
    pn = p * (a + 2**n*b) / (a+b)
    check('iterated_required_strength_formula', sp.factor(H(a/2**n, b, pn)-H(a,b,p)) == 0)
    check('activity_excess_bounded_by_waiter_budget', sp.factor(a-(H(a,b,p)-b) - a*(a+b)*(1-p)/(a+b-a*p)) == 0)
    inheritance = []
    for j in range(3):
        aj, bj = Q(1, 2**(j+1)), Q(1, 2)
        pj = Q(1 + 2**j, 4)
        hj = H(aj, bj, pj)
        inheritance.append(dict(halvings=j, waiter_budget=str(aj), required_p=str(pj),
                                C_activity=str(hj), waiter_release=str(aj+bj-hj), admissible=0 <= pj < 1))
    check('second_halving_requires_negative_release_in_control', inheritance[-1]['required_p'] == '5/4' and inheritance[-1]['waiter_release'] == '-1/24')
    out = dict(status='Complete finite T preparation; one-selected-child hereditary activation excluded in the stated family',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), direct_columns=direct,
               preparation=dict(formula='x_r=a/[1+(p/(1-p))*(b/(a+b))**(r+1)], r=2,1,0',
                                witness=witness, neutral_history_probability=str(sum(vec.values()))),
               inheritance=dict(successor_C_F={k: str(v) for k,v in successor_C.items()},
                                fixed_p_gap='a*b^2*p/[(a+b-a*p)(a+2*b-a*p)]',
                                forced_operator_defect='-G_A/90', necessary_p_child='p*(a+2*b)/(a+b)',
                                halving_control=inheritance,
                                all_generation_argument='H(a,b)=H(a/2,b); 0<=H(a,b)-b<a. Iteration forces H=b and p=0.'),
               scope=['Finite preparation protocol and p are supplied; the last native T creates the earlier ready configuration.',
                      'No autonomous origin of the preparation instruction, seed law, rearming cycle, or geometry is proved.',
                      'Inheritance theorem assumes unchanged scalar native profiles, whole-context routing, one selected half-budget child, ordinary unselected child, and a budget-only one-shot continuation family at every generation.',
                      'A one-generation rate match is only necessary; it does not establish equal endpoint continuations.',
                      'Joint descendant activation, history-dependent mechanisms outside that family, other routing and other instruments are not excluded.',
                      'All-length T-preparation proof uses finite phase closure plus the prior complete law, not a time-depth extrapolation.'],
               source_sha256={f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in (
                   'support_activation_preparation_gate.py', 'support_one_shot_contact_birth.py',
                   'support_one_shot_contact_birth.json', 'support_joint_pending_contact.py',
                   'support_generative_context_fission.py', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_activation_preparation_gate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
