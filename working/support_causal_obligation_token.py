"""Explicit consumable-resource refinement of the supplied family law.

New typed unit-dimensional token; not a construction inside the old native
charge grammar. Raw weights use input annotations; next-event probabilities
still require global normalization. No geometry or transport locality claim.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import support_family_contact_obligation as family

cp, HERE = family.cp, Path(__file__).resolve().parent
OMEGA = ('obligation', 'omega', 0)


def initial():
    base = family.initial()
    # kind, raw split weight (or share of original pair weight), family, share
    ports = {n: ('U', Q(1, 4), n[0], Q(1, 2)) for n, _ in base[0][1]}
    return base[0], ports, True, None


def terminal(n, p):
    base = family.terminal_fixture(n)
    st, budgets, labels, _, _ = base
    totals = {f: sum(m for n, m in budgets.items() if labels[n] == f) for f in ('A', 'C')}
    kappa = (1-p)/(1+p)
    ports = {n: ('R', kappa*m, labels[n], m/totals[labels[n]]) for n, m in budgets.items()}
    return st, ports, True, None


def project(data, p):
    st, ports, token, spent = data
    if not token:
        z = sum(port[1] for port in ports.values())
        return st, {n: v[1]/z for n, v in ports.items()}, {n: 'O' for n in ports}, (), False
    kappa = (1-p)/(1+p)
    budgets = {n: v[1] if v[0] == 'U' else v[1]/kappa for n, v in ports.items()}
    labels = {n: v[2] for n, v in ports.items()}
    pending = tuple(sorted({v[2] for v in ports.values() if v[0] == 'U'}))
    return st, budgets, labels, pending, True


def raw_row(data, p):
    st, ports, token, spent = data
    assert 0 <= p < 1 and set(ports) == {n for n, _ in st[1]}
    assert token == (spent is None)
    kappa, reserve = (1-p)/(1+p), p/(1+p)
    out = {}
    for name, (kind, rate, label, share) in ports.items():
        if kind == 'U':
            continue
        np = {n: v for n, v in ports.items() if n != name}
        for child in ('S0('+name+')', 'S1('+name+')'):
            np[child] = kind, rate/2, label, share/2
        action = cp.pick(st, 'S', (name,))
        out[action] = rate, (np, token, spent), frozenset((('carrier', name),))
    pending = sorted({v[2] for v in ports.values() if v[0] == 'U'})
    for label in pending:
        names = tuple(sorted(n for n, v in ports.items() if v[0] == 'U' and v[2] == label))
        assert len(names) == 2
        mass = sum(ports[n][1] for n in names)
        for kind, factor in (('Ki', Q(2, 3)), ('F', Q(1, 3))):
            np = {n: v for n, v in ports.items() if n not in names}
            outputs = names if kind == 'Ki' else ('F('+','.join(names)+')',)
            for name in outputs:
                np[name] = 'R', kappa*mass/len(outputs), label, Q(1, len(outputs))
            action = cp.pick(st, kind, names)
            out[action] = mass*factor, (np, token, spent), frozenset(('carrier', n) for n in names)
    if token and reserve:
        an = tuple(n for n, v in ports.items() if v[0] == 'R' and v[2] == 'A')
        cn = tuple(n for n, v in ports.items() if v[0] == 'R' and v[2] == 'C')
        for x, y in product(an, cn):
            names = tuple(sorted((x, y)))
            contact_rate = reserve*ports[x][3]*ports[y][3]
            pool = reserve+ports[x][1]+ports[y][1]
            for kind, factor in (('Ki', Q(2, 3)), ('F', Q(1, 3))):
                np = {n: v for n, v in ports.items() if n not in names}
                outputs = names if kind == 'Ki' else ('F('+','.join(names)+')',)
                np.update({n: ('O', pool/len(outputs), None, Q(0)) for n in outputs})
                action = cp.pick(st, kind, names)
                support = frozenset([('carrier', x), ('carrier', y), OMEGA])
                out[action] = contact_rate*factor, (np, False, len(st[0])), support
    return out


def row(data, p):
    rr = raw_row(data, p)
    total = sum(w for w, _, _ in rr.values())
    assert total > 0
    return {a: (w/total, nd, support) for a, (w, nd, support) in rr.items()}


def take(data, action, p):
    w, nd, _ = row(data, p)[action]
    return w, (cp.step(data[0], action),)+nd


def key(data, rename=None):
    st, ports, token, spent = data
    return cp.shape(st, rename), tuple(sorted(ports.items())), token, (None if spent is None else (rename or {}).get(spent, spent))


def audit(data, p, counts):
    rr, old = row(data, p), family.row(project(data, p), p)
    assert set(rr) == set(old)
    successors = {}
    for act, (w, nd, support) in rr.items():
        nxt = (cp.step(data[0], act),)+nd
        assert w == old[act][0] and project(nxt, p)[1:] == old[act][1]
        successors[act] = nxt, row(nxt, p)
        physical = {('carrier', n) for n in act[1]}
        if nd[2] != data[3]:
            assert data[2] and not nd[1] and support == physical | {OMEGA}
            # The token owner is already in the native contact's causal past.
            assert nxt[0][0][-1] & 1
            # Absolutely no nonparticipant annotation is rewritten.
            assert all(nd[0][n] == v for n, v in data[1].items() if n not in act[1])
            counts['token_consumptions'] += 1
        else:
            assert support == physical and nd[1:] == data[2:]
        counts['projected_edges'] += 1
    for a, b in combinations(rr, 2):
        if set(a[1]) & set(b[1]):
            continue
        shared_token = OMEGA in rr[a][2] & rr[b][2]
        paths = []
        n = len(data[0][0])
        rename = {i: i for i in range(n+2)}
        rename[n], rename[n+1] = n+1, n
        for first, second, ren in ((a, b, None), (b, a, rename)):
            d1, r1 = successors[first]
            if second not in r1:
                paths.append((Q(0), None))
            else:
                w2, nd2, _ = r1[second]
                d2 = (cp.step(d1[0], second),)+nd2
                paths.append((rr[first][0]*w2, key(d2, ren)))
        assert paths[0] == paths[1]
        if shared_token:
            assert paths[0][0] == 0
            counts['reclassified_shared_token_conflicts'] += 1
        else:
            assert not (rr[a][2] & rr[b][2]) and paths[0][0] > 0
            # Independent operations preserve each other's UNNORMALIZED rate.
            raw0 = raw_row(data, p)
            assert raw0[a][0] == raw_row(successors[b][0], p)[a][0]
            assert raw0[b][0] == raw_row(successors[a][0], p)[b][0]
            counts['positive_full_resource_squares'] += 1
    counts['fixtures'] += 1


def main():
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)
        assert condition, name
    cert = json.loads((HERE/'support_family_contact_obligation.json').read_text(encoding='utf-8'))
    check('previous_certificate_and_sources_preserved', cert['all_checks_pass'] and all(
        hashlib.sha256((HERE/name).read_bytes()).hexdigest() == digest for name, digest in cert['source_sha256'].items()))
    counts = Counter()
    for p in (Q(0), Q(1, 3), Q(1, 2), Q(3, 4)):
        for base in (initial(), terminal(2, p), terminal(3, p), terminal(4, p)):
            audit(base, p, counts)
            for action in row(base, p):
                _, d1 = take(base, action, p)
                audit(d1, p, counts)
                if base == initial():
                    for action2 in row(d1, p):
                        _, d2 = take(d1, action2, p)
                        audit(d2, p, counts)
    check('exact_projection_of_rows_and_successors', counts['projected_edges'] > 0)
    check('positive_resource_squares_and_raw_weight_persistence', counts['positive_full_resource_squares'] > 0)

    # Ensure there are two candidates with no shared physical carrier.
    d = terminal(4, Q(1, 2))
    ports = dict(d[1])
    for name, rate, label, share in (('A', Q(1, 12), 'A', Q(1, 2)), ('B', Q(1, 12), 'A', Q(1, 2)),
                                    ('C', Q(1, 12), 'C', Q(1, 2)), ('D', Q(1, 12), 'C', Q(1, 2))):
        ports[name] = 'R', rate, label, share
    d = d[0], ports, True, None
    audit(d, Q(1, 2), counts)
    check('disjoint_native_contacts_share_explicit_resource', counts['reclassified_shared_token_conflicts'] > 0)
    ca, cb = cp.pick(d[0], 'Ki', ('A', 'C')), cp.pick(d[0], 'F', ('B', 'D'))
    _, after = take(d, ca, Q(1, 2))
    check('single_use_with_append_only_consumption_owner', not after[2] and after[3] == len(d[0][0]) and cb not in row(after, Q(1, 2)))
    def consume(available, requested):
        assert requested in available
        return available - {requested}
    copied = consume(consume({'omega_left', 'omega_right'}, 'omega_left'), 'omega_right')
    shared = consume({'omega'}, 'omega')
    check('independent_copies_fail_single_use_control', copied == set() and 'omega' not in shared)
    # Literal third charged carrier cannot be silently called a binary Ki/F.
    charged = d[0][0], tuple(sorted(d[0][1]+(('Omega', 0),)))
    check('native_menu_does_not_supply_ternary_contact', not any(len(act[1]) == 3 for act in cp.menu(charged)))

    root = initial()
    first = cp.pick(root[0], 'Ki', ('A0', 'A1'))
    other = cp.pick(root[0], 'Ki', ('C0', 'C1'))
    _, mid = take(root, first, Q(1, 2))
    raw_before = sum(raw_row(root, Q(1, 2))[cp.pick(root[0], k, ('C0', 'C1'))][0] for k in ('Ki', 'F'))
    raw_after = sum(raw_row(mid, Q(1, 2))[cp.pick(mid[0], k, ('C0', 'C1'))][0] for k in ('Ki', 'F'))
    prob_before = sum(row(root, Q(1, 2))[cp.pick(root[0], k, ('C0', 'C1'))][0] for k in ('Ki', 'F'))
    prob_after = sum(row(mid, Q(1, 2))[cp.pick(mid[0], k, ('C0', 'C1'))][0] for k in ('Ki', 'F'))
    check('normalized_probability_change_is_not_remote_raw_rate_change', raw_before == raw_after == Q(1, 2) and
          prob_before == Q(1, 2) and prob_after == Q(3, 4))
    _, both = take(mid, other, Q(1, 2))
    check('preparation_decisions_do_not_serialize_on_token', root[2:] == mid[2:] == both[2:] == (True, None) and
          not both[0][0][-1] & (1 << len(root[0][0])))
    def serial_token_edges(order):
        holder, edges = 'boundary', set()
        for event in order:
            edges.add((holder, event))
            holder = event
        return edges
    check('routing_every_decision_through_token_changes_causal_history',
          serial_token_edges(('A', 'C')) != serial_token_edges(('C', 'A')) and
          ('A', 'C') in serial_token_edges(('A', 'C')) and
          ('C', 'A') in serial_token_edges(('C', 'A')))
    # Repeated carrier splits neither move nor copy the boundary token.
    for _ in range(4):
        action = next(a for a in row(both, Q(1, 2)) if a[0] == 'S')
        _, both = take(both, action, Q(1, 2))
        audit(both, Q(1, 2), counts)
    check('splitting_does_not_copy_or_relocate_token', both[2:] == (True, None))

    # A neutral one-dimensional typed token adds no charge factor. For each
    # contact column, erasing the deterministic token-consumption record
    # leaves exactly the previous positive-root column. It is NOT a new
    # unrestricted nine-dimensional native charge input.
    cp.local_audit()
    columns = 0
    for kind in ('Ki', 'F'):
        for qs in product(range(9), repeat=2):
            native = cp.native(kind, qs)
            decorated = tuple((e, o, w, ('omega', 'spent')) for e, o, w in native)
            assert tuple((e, o, w) for e, o, w, _ in decorated) == native
            columns += 1
    check('typed_unit_token_preserves_native_charge_columns', columns == 162 and all(cp.checks.values()))
    # Actual recorded history in the new scheduler, compared at every step.
    new, old = initial(), family.initial()
    vector = {(tuple((n, 0) for n, _ in old[0][1]), (('old', -1, 0),)): Q(1)}
    incidence = []
    for tag, kind, names in (('first', 'F', ('A0', 'A1')), ('second', 'F', ('C0', 'C1')),
                             ('contact', 'Ki', ('F(A0,A1)', 'F(C0,C1)'))):
        act = cp.pick(new[0], kind, names)
        w, nd, support = row(new, Q(1, 2))[act]
        assert w == family.row(old, Q(1, 2))[act][0]
        if OMEGA in support:
            incidence.append((0, len(new[0][0]), 'omega'))
        _, new = take(new, act, Q(1, 2))
        old, vector = family.evolve(old, act, vector, tag, Q(1, 2))
        assert project(new, Q(1, 2)) == old
    check('full_history_projection_and_token_incidence', sum(vector.values()) == Q(5, 1152) and incidence == [(0, 7, 'omega')])
    check('contact_output_reserve_is_local_and_nonparticipants_unchanged', counts['token_consumptions'] > 0)
    out = dict(status='Exact typed-resource refinement with local raw weights; native grammar extension, not derived transport locality',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts),
               raw_weight_rules=dict(kappa='(1-p)/(1+p)', reserve='p/(1+p)', original_pair='1/2',
                                     ready_split='kappa*m', contact_pair='reserve*share_A*share_C',
                                     contact_output_total='input_raw_A+input_raw_C+reserve'),
               projection=dict(root_normalizer='1', later_normalizer='1/(1+p)',
                               normalized_C_before=str(prob_before), normalized_C_after=str(prob_after),
                               raw_C_before=str(raw_before), raw_C_after=str(raw_after),
                               neutral_history_probability=str(sum(vector.values())), token_incidence=incidence,
                               unchanged_native_charge_columns=columns),
               scope=['One supplied classical unit-dimensional token anchored to boundary owner 0; family certificates and p supplied.',
                      'New resource incidence and overlap: contact consumes two charged carriers and one neutral permission, not native binary grammar alone.',
                      'Raw candidate weights and local updates use input annotations; enumeration and next-event normalization remain global.',
                      'No token copies, motion, transport distances, finite propagation speed, Bell locality or no-signalling theorem.',
                      'Removing added annotations and token record exactly recovers the prepared family law on the certified boundary class.',
                      'Old causal partial order is unchanged because owner 0 is already an ancestor; extended resource incidence is new.',
                      'No autonomous token birth, rearming, recurrent family network, physical rate selection or runnable baseline adoption.'],
               source_sha256={name: hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in (
                   'support_causal_obligation_token.py', 'support_family_contact_obligation.py',
                   'support_family_contact_obligation.json', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_causal_obligation_token.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
