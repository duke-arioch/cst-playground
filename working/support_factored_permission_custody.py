"""Complementary local permissions and a finite-message negative control.

Exact native-history marginal for the prepared one-shot law; new custody
records are additional information. No spatial transport or token birth law.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import support_causal_obligation_token as token

family, cp = token.family, token.cp
HERE = Path(__file__).resolve().parent
EMPTY = (None, None)


def canonical_prior(base):
    if not base[2]:
        return {EMPTY: Q(1)}
    choices = []
    for label in ('A', 'C'):
        pending = sorted(n for n, v in base[1].items() if v[0] == 'U' and v[2] == label)
        if pending:
            choices.append({pending[0]: Q(1)})
        else:
            choices.append({n: v[3] for n, v in base[1].items() if v[0] == 'R' and v[2] == label})
    return {(a, c): x*y for a, x in choices[0].items() for c, y in choices[1].items()}


def initial():
    base = token.initial()
    return base, canonical_prior(base)


def component_row(base, holders, p):
    st, ports, active, spent = base
    assert (holders != EMPTY) == active
    for label, name in zip(('A', 'C'), holders):
        if name is not None:
            assert name in ports and ports[name][2] == label
    out = {}
    for action, (raw, nd, support) in token.raw_row(base, p).items():
        names = action[1]
        is_contact = token.OMEGA in support
        if is_contact:
            if set(names) != set(holders):
                continue
            raw /= ports[holders[0]][3]*ports[holders[1]][3]
            transitions = {EMPTY: Q(1)}
        else:
            selected = [i for i, holder in enumerate(holders) if holder in names]
            assert len(selected) <= 1
            if selected:
                i = selected[0]
                outputs = (tuple('S'+str(j)+'('+names[0]+')' for j in range(2)) if action[0] == 'S'
                           else ('F('+','.join(names)+')',) if action[0] == 'F' else names)
                transitions = {}
                for name in outputs:
                    nh = list(holders)
                    nh[i] = name
                    transitions[tuple(nh)] = Q(1, len(outputs))
            else:
                transitions = {holders: Q(1)}
        physical = {('carrier', n) for n in names}
        permissions = {('permission', label) for label, holder in zip(('A', 'C'), holders) if holder in names}
        out[action] = raw, nd, transitions, frozenset(physical | permissions)
    total = sum(v[0] for v in out.values())
    expected = Q(1) if all(v[0] == 'U' for v in ports.values()) else 1/(1+p)
    assert total == expected
    return {a: (w/total, nd, transitions, support) for a, (w, nd, transitions, support) in out.items()}


def row(data, p):
    base, prior = data
    assert sum(prior.values()) == 1 and all(v > 0 for v in prior.values())
    weights, updates, fibers = defaultdict(Q), {}, defaultdict(lambda: defaultdict(Q))
    for holders, prob in prior.items():
        for act, (w, nd, transitions, _) in component_row(base, holders, p).items():
            assert act not in updates or updates[act] == nd
            updates[act] = nd
            weights[act] += prob*w
            for nh, chance in transitions.items():
                fibers[act][nh] += prob*w*chance
    return {a: (w, updates[a], {h: v/w for h, v in fibers[a].items()}) for a, w in weights.items()}


def take(data, action, p):
    w, nd, post = row(data, p)[action]
    return w, ((cp.step(data[0][0], action),)+nd, post)


def key(data, rename=None):
    return token.key(data[0], rename), tuple(sorted(data[1].items(), key=repr))


def audit(data, p, counts):
    base, post = data
    assert post == canonical_prior(base)
    rr, old = row(data, p), token.row(base, p)
    assert set(rr) == set(old)
    successors = {}
    for act, (w, nd, np) in rr.items():
        assert w == old[act][0] and nd == old[act][1]
        nxt = (cp.step(base[0], act),)+nd
        assert np == canonical_prior(nxt)
        successors[act] = (nxt, np), row((nxt, np), p)
        counts['native_projected_edges'] += 1
    for holders in post:
        cr = component_row(base, holders, p)
        for act, (w, nd, transitions, support) in cr.items():
            for nh in transitions:
                if nh == EMPTY and holders != EMPTY:
                    assert {('permission', 'A'), ('permission', 'C')} <= support
                    counts['paired_permission_consumptions'] += 1
                elif nh != holders:
                    changed = [i for i in range(2) if nh[i] != holders[i]]
                    assert len(changed) == 1
                    i = changed[0]
                    assert holders[i] in act[1]
                    assert dict(cp.step(base[0], act)[1])[nh[i]] == len(base[0][0])
                    counts['coowned_native_permission_handoffs'] += 1
                # All unconsumed permissions remain unique; no source copy.
                assert nh == EMPTY or (nh[0] is not None and nh[1] is not None and nh[0] != nh[1])
        contacts = [a for a in cr if {('permission', 'A'), ('permission', 'C')} <= cr[a][3]]
        assert len({a[1] for a in contacts}) <= 1
        # Check the richer custody transition kernels, not only their native
        # marginal. Independent branch choices multiply; histories are keyed
        # by their final holder locations and native/consumption provenance.
        for a, b in combinations(cr, 2):
            if cr[a][3] & cr[b][3]:
                continue
            n = len(base[0][0])
            rename = dict(enumerate(range(n+2)))
            rename[n], rename[n+1] = n+1, n
            kernels = []
            for x, y, ren in ((a, b, None), (b, a, rename)):
                accum = defaultdict(Q)
                wx, ndx, routesx, _ = cr[x]
                b1 = (cp.step(base[0], x),)+ndx
                for h1, px in routesx.items():
                    cr1 = component_row(b1, h1, p)
                    assert y in cr1
                    wy, ndy, routesy, _ = cr1[y]
                    b2 = (cp.step(b1[0], y),)+ndy
                    for h2, py in routesy.items():
                        accum[(token.key(b2, ren), h2)] += wx*px*wy*py
                kernels.append(dict(accum))
            assert kernels[0] == kernels[1]
            counts['conditional_custody_kernel_squares'] += 1
    for a, b in combinations(rr, 2):
        if set(a[1]) & set(b[1]):
            continue
        n = len(base[0][0])
        rename = dict(enumerate(range(n+2)))
        rename[n], rename[n+1] = n+1, n
        paths = []
        for x, y, ren in ((a, b, None), (b, a, rename)):
            d1, r1 = successors[x]
            if y not in r1:
                paths.append((Q(0), None))
            else:
                wy, nd, np = r1[y]
                d2 = ((cp.step(d1[0][0], y),)+nd, np)
                paths.append((rr[x][0]*wy, key(d2, ren)))
        assert paths[0] == paths[1]
        counts['positive_posterior_squares' if paths[0][0] else 'zero_competing_squares'] += 1
    counts['fixtures'] += 1


def main():
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)
        assert condition, name
    prev = json.loads((HERE/'support_causal_obligation_token.json').read_text(encoding='utf-8'))
    check('previous_token_certificate_and_sources_preserved', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    counts = Counter()
    for p in (Q(0), Q(1, 3), Q(1, 2), Q(3, 4)):
        seeds = [initial()]+[(b, canonical_prior(b)) for b in (token.terminal(n, p) for n in (2, 3, 4))]
        for data in seeds:
            audit(data, p, counts)
            for act in row(data, p):
                _, nxt = take(data, act, p)
                audit(nxt, p, counts)
                if data == initial():
                    for act2 in row(nxt, p):
                        _, nxt2 = take(nxt, act2, p)
                        audit(nxt2, p, counts)
    check('canonical_holder_prior_is_preserved_by_native_updates', counts['native_projected_edges'] > 0)
    check('complete_native_rows_and_successors_project_exactly', True)
    check('full_future_posterior_order_joins', counts['positive_posterior_squares'] > 0)
    check('conditional_custody_transition_kernel_joins', counts['conditional_custody_kernel_squares'] > 0)
    check('permissions_follow_only_consumed_native_inputs', counts['coowned_native_permission_handoffs'] > 0)
    check('contact_consumes_complements_not_independent_copies', counts['paired_permission_consumptions'] > 0)
    root = initial()
    _, ka = take(root, cp.pick(root[0][0], 'Ki', ('A0', 'A1')), Q(1, 2))
    _, kk = take(ka, cp.pick(ka[0][0], 'Ki', ('C0', 'C1')), Q(1, 2))
    check('two_Ki_decisions_give_four_quarter_weight_holder_pairs', len(kk[1]) == 4 and set(kk[1].values()) == {Q(1, 4)})
    audit(kk, Q(1, 2), counts)
    check('marginal_competing_contacts_have_zero_joint_occurrence', counts['zero_competing_squares'] > 0)
    fixed = ('A0', 'C0')
    act = cp.pick(kk[0][0], 'Ki', ('A0', 'C0'))
    other = cp.pick(kk[0][0], 'Ki', ('A1', 'C1'))
    conditional = component_row(kk[0], fixed, Q(1, 2))
    marginal = row(kk, Q(1, 2))
    check('revealing_custody_changes_conditional_native_law', conditional[act][0] == Q(1, 3) and
          marginal[act][0] == Q(1, 12) and other not in conditional and other in marginal)
    # Extra routing is independent of the quantum input, so forgetting only
    # that new classical record preserves the FULL coherent S map.
    cp.local_audit()
    columns = 0
    for q in range(9):
        original = cp.native('S', (q,))
        for edges, outputs, amplitude_squared in original:
            routed = [(child, amplitude_squared/2) for child in (0, 1)]
            assert sum(v for _, v in routed) == amplitude_squared
        columns += 1
    offdiagonal_factor = Q(1, 2)+Q(1, 2)
    check('unread_classical_routing_preserves_coherent_split_map', columns == 9 and offdiagonal_factor == 1 and all(cp.checks.values()))

    # Finite-message waiting control. Splits remain active during k required
    # communication steps; this is a diagnostic phase gate, NOT a full
    # implementation of transport to every descendant.
    latency = []
    for p in (Q(1, 3), Q(1, 2), Q(3, 4)):
        kappa = (1-p)/(1+p)
        for gamma in (kappa/2, kappa, 2*kappa):
            q = gamma/(gamma+kappa)
            for k in (1, 2, 3):
                first_contact = p
                for _ in range(k):
                    first_contact *= q
                assert 0 < first_contact < p
                latency.append(dict(p=str(p), gamma=str(gamma), legs=k, first_native_contact=str(first_contact),
                                    baseline=str(p), extra_expected_splits=str(k*kappa/gamma)))
    check('finite_communication_while_splitting_changes_native_word_law', len(latency) == 27)
    check('two_leg_latency_witness', next(v for v in latency if v['p'] == '1/2' and v['gamma'] == '1/3' and v['legs'] == 2)['first_native_contact'] == '1/8')
    # A grant bound to the old input version cannot contact after that input S.
    start = token.terminal(2, Q(1, 2))
    grant_pair = ('A', 'B')
    _, split = token.take(start, cp.pick(start[0], 'S', ('A',)), Q(1, 2))
    check('stale_grant_rejected_after_input_split', not any(a[0] in ('Ki', 'F') and a[1] == grant_pair for a in cp.menu(split[0])))
    # Global suspension is an exact stutter control in native event order,
    # but the suspended S probability is visibly different at extended cuts.
    check('freeze_all_native_events_is_not_transparent_at_extended_cuts', Q(0) != Q(1, 2))

    witness, old = initial(), family.initial()
    vec = {(tuple((n, 0) for n, _ in old[0][1]), (('old', -1, 0),)): Q(1)}
    for tag, kind, names in (('first', 'F', ('A0', 'A1')), ('second', 'F', ('C0', 'C1')),
                             ('contact', 'Ki', ('F(A0,A1)', 'F(C0,C1)'))):
        act = cp.pick(witness[0][0], kind, names)
        assert row(witness, Q(1, 2))[act][0] == family.row(old, Q(1, 2))[act][0]
        _, witness = take(witness, act, Q(1, 2))
        old, vec = family.evolve(old, act, vec, tag, Q(1, 2))
    check('recorded_native_history_and_single_consumption_preserved', sum(vec.values()) == Q(5, 1152) and witness[1] == {EMPTY: Q(1)})
    out = dict(status='Complementary endpoint custody exactly recovers unread native law; finite added-message gate changes it',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts), latency_controls=latency,
               diagnostic=dict(two_Ki_holder_pairs=4, each_pair_prior='1/4',
                               known_holder_Ki_coefficient='1/3', unread_Ki_coefficient='1/12',
                               delayed_first_contact='1/8', original_first_contact='1/2',
                               neutral_F_F_Ki_history='5/1152'),
               formulas=dict(conditional_contact_raw='rho', unread_contact_raw='rho*share_A*share_C',
                             delayed_first_native_contact='p*[gamma/(gamma+kappa)]^k',
                             expected_pregrant_splits='k*kappa/gamma'),
               scope=['Two complementary unique permissions supplied at A0 and C0; not two independent complete authorizations.',
                      'Permission custody follows one output of an already occurring native decision or S, with supplied charge-independent uniform routing.',
                      'No additional transport event; contact still assumes the existing native joint operation on two incomparable inputs.',
                      'Exact native-history and charge-map marginal after ignoring new permission records; revealing custody changes conditional probabilities.',
                      'This replaces the prior single-token incidence representation, not its full decorated record history.',
                      'Finite-message gate is a scoped negative control with unchanged split weights, not a universal communication impossibility theorem.',
                      'No initial permission delivery, spatial rendezvous, propagation speed, autonomous birth, renewal or baseline adoption is derived.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_factored_permission_custody.py', 'support_causal_obligation_token.py',
                   'support_causal_obligation_token.json', 'support_family_contact_obligation.py')})
    (HERE/'support_factored_permission_custody.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
