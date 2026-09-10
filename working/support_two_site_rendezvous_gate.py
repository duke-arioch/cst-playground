"""Two supplied encounter sites: normalization, order and liveness separated.

Both candidate laws below are diagnostics, not accepted covariant dynamics.
Physical maps remain native; positions and permission routing are supplied.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import support_factored_permission_custody as custody

token, cp = custody.token, custody.cp
HERE = Path(__file__).resolve().parent


def initial(p=Q(1, 2), sites=(0, 0, 1, 1)):
    base = token.terminal(4, p)
    rate = (1-p)/(1+p)/4
    ports = {name: ('R', rate, 'A' if name in 'AB' else 'C', Q(1, 2)) for name in 'ABCD'}
    base = base[0], ports, True, None
    return base, ('A', 'C'), dict(zip('ABCD', sites))


def colocated(data):
    _, holders, sites = data
    return holders != custody.EMPTY and sites[holders[0]] == sites[holders[1]]


def row(data, p, mode='renormalize', move=True):
    base, holders, sites = data
    cr = custody.component_row(base, holders, p)
    allowed = {}
    for act, (w, nd, routes, support) in cr.items():
        contact = {('permission', 'A'), ('permission', 'C')} <= support
        if contact and not colocated(data):
            continue
        ns = {n: pos for n, pos in sites.items() if n not in act[1]}
        if act[0] == 'S':
            name = act[1][0]
            ns['S0('+name+')'] = sites[name]
            ns['S1('+name+')'] = 1-sites[name] if move else sites[name]
        else:
            assert contact
            outputs = act[1] if act[0] == 'Ki' else ('F('+','.join(act[1])+')',)
            ns.update({n: sites[act[1][0]] for n in outputs})
        allowed[act] = w, nd, routes, ns
    if mode == 'balanced_wait' and base[2] and not colocated(data) and p:
        for holder in holders:
            act = cp.pick(base[0], 'T', (holder,))
            allowed[act] = p/2, base[1:], {holders: Q(1)}, dict(sites)
    total = sum(v[0] for v in allowed.values())
    assert total > 0
    if mode == 'balanced_wait':
        assert total == 1
    return {a: (w/total, nd, routes, ns) for a, (w, nd, routes, ns) in allowed.items()}


def take(data, action, p, mode='renormalize', move=True):
    w, nd, routes, sites = row(data, p, mode, move)[action]
    base = (cp.step(data[0][0], action),)+nd
    return [(w*chance, (base, holder, sites)) for holder, chance in routes.items()]


def key(data, rename=None):
    return token.key(data[0], rename), data[1], tuple(sorted(data[2].items()))


def kernel(data, word, p, mode='renormalize', move=True, rename=None):
    frontier = [(Q(1), data)]
    for action in word:
        nxt = []
        for mass, current in frontier:
            if action in row(current, p, mode, move):
                nxt.extend((mass*w, after) for w, after in take(current, action, p, mode, move))
        frontier = nxt
    out = defaultdict(Q)
    for mass, end in frontier:
        out[key(end, rename)] += mass
    return dict(out)


def compare(data, specs, p, mode='renormalize', move=True):
    a, b = (cp.pick(data[0][0], k, names) for k, names in specs)
    n = len(data[0][0][0])
    rename = dict(enumerate(range(n+2)))
    rename[n], rename[n+1] = n+1, n
    return kernel(data, (a, b), p, mode, move), kernel(data, (b, a), p, mode, move, rename)


def branch_total(dist, holders):
    return sum(v for k, v in dist.items() if k[1] == holders)


def apply_S(st, action, vector, tag):
    # Unweighted coherent native columns, with old and new records retained.
    name, owner = action[1][0], action[2][0]
    out = {}
    for (live0, archive), mass in vector.items():
        live = dict(live0)
        for edges, outputs, v2 in cp.native('S', (live[name],)):
            nl = {n: q for n, q in live.items() if n != name}
            nl.update(zip(('S0('+name+')', 'S1('+name+')'), outputs))
            dest = tuple(sorted(nl.items())), tuple(sorted(archive+((tag, owner, edges[0]),)))
            assert dest not in out
            out[dest] = mass*v2
    return cp.step(st, action), out


def main():
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)
        assert condition, name
    prev = json.loads((HERE/'support_factored_permission_custody.json').read_text(encoding='utf-8'))
    check('prior_custody_certificate_and_sources_preserved', prev['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest() == h for f, h in prev['source_sha256'].items()))
    cp.local_audit()
    check('native_quantum_charge_and_record_audit', all(cp.checks.values()))
    counts = Counter()
    for p in (Q(0), Q(1, 3), Q(1, 2), Q(3, 4)):
        for poses in product((0, 1), repeat=4):
            data = initial(p, poses)
            for mode in ('renormalize', 'balanced_wait'):
                rr = row(data, p, mode)
                assert sum(v[0] for v in rr.values()) == 1
                for act, (w, nd, routes, ns) in rr.items():
                    assert act in cp.menu(data[0][0]) and w > 0
                    if act[0] in ('Ki', 'F'):
                        assert colocated(data) and set(act[1]) == set(data[1])
                    for chance, nxt in take(data, act, p, mode):
                        assert chance > 0 and sum(v[0] for v in row(nxt, p, mode).values()) == 1
                        assert set(nxt[2]) == set(nxt[0][1])
                        assert nxt[1] == custody.EMPTY or len(set(nxt[1])) == 2
                        counts['successor_rows'] += 1
                    counts['positive_source_actions'] += 1
                counts['source_rows'] += 1
                ab, ba = compare(data, (('S', ('A',)), ('S', ('B',))), p, mode)
                counts[mode+'_holder_remote_square_failures' if ab != ba else mode+'_holder_remote_square_passes'] += 1
    check('both_candidates_normalized_with_valid_native_support', counts['source_rows'] == 128)
    check('encounter_gate_never_admits_remote_contact', True)
    check('permission_safety_preserved_in_candidate_updates', True)
    data, p = initial(), Q(1, 2)
    ab, ba = compare(data, (('S', ('A',)), ('S', ('B',))), p)
    moved = ('S1(A)', 'C')
    check('renormalization_fails_disjoint_split_square', branch_total(ab, moved) == Q(1, 64) and branch_total(ba, moved) == Q(1, 32))
    check('renormalization_defect_survives_unread_new_routing', sum(ab.values()) == Q(3, 64) and sum(ba.values()) == Q(1, 16))
    # The native charge maps of these disjoint splits agree; the occurrence
    # defect multiplies nonzero physical maps, not an inaccessible zero sector.
    a, b = cp.pick(data[0][0], 'S', ('A',)), cp.pick(data[0][0], 'S', ('B',))
    columns, entries = 0, 0
    for qa, qb in product(range(9), repeat=2):
        vec = {((('A', qa), ('B', qb), ('C', 0), ('D', 0)), (('old', -1, 0),)): Q(1)}
        s1, v1 = apply_S(data[0][0], a, vec, 'a')
        _, forward = apply_S(s1, b, v1, 'b')
        s1, v1 = apply_S(data[0][0], b, vec, 'b')
        _, reverse = apply_S(s1, a, v1, 'a')
        assert forward == reverse and sum(forward.values()) == 1
        assert all(Q(1, 64)*w != Q(1, 32)*w and ('old', -1, 0) in ar for (_, ar), w in forward.items())
        columns += 1
        entries += len(forward)
    check('order_defect_on_nonzero_recorded_native_maps', columns == 81 and entries == 6561)
    # Filling the missing p by two guarded native T events repairs row sums,
    # but an arriving permission disables the other site's waiting event.
    tw, wt = compare(data, (('T', ('A',)), ('S', ('C',))), p, 'balanced_wait')
    arrived = ('A', 'S1(C)')
    check('balanced_local_wait_has_zero_positive_support_defect', branch_total(tw, arrived) == Q(1, 64) and branch_total(wt, arrived) == 0)
    check('balanced_wait_repairs_remote_split_denominators_only', counts['balanced_wait_holder_remote_square_failures'] == 0)
    # Static site inheritance is an order-compatible control, but cannot
    # deliver an initially separated pair. All its reachable sites remain so.
    st_ab, st_ba = compare(data, (('S', ('A',)), ('S', ('B',))), p, move=False)
    check('static_inheritance_control_restores_tested_square', st_ab == st_ba)
    current = data
    for _ in range(5):
        assert not colocated(current)
        assert not any(a[0] in ('Ki', 'F') for a in row(current, p, move=False))
        act = cp.pick(current[0][0], 'S', (current[1][0],))
        current = take(current, act, p, move=False)[0][1]
    check('static_sites_cannot_rendezvous_from_separation', not colocated(current))
    # Analytic liveness factors for the rejected renormalized process:
    # positive holder rate persists until consumed; each trial relocates to
    # either site with probability 1/2, then immediate contact has probability p.
    check('two_site_trial_uniform_success_bound', all(Q(1, 2)*pp > 0 and 0 < 1-pp/2 < 1 for pp in (Q(1, 3), Q(1, 2), Q(3, 4))))
    trial_tail = [str((1-Q(1, 2)/2)**n) for n in (1, 2, 4, 8)]
    out = dict(status='Encounter restriction preserves safety but both mobile candidate laws fail event-order consistency; no adoption',
               all_checks_pass=all(checks.values()), checks=checks, counts=dict(counts),
               witnesses=dict(p='1/2', separated_sites={'A': 0, 'B': 0, 'C': 1, 'D': 1},
                              moving_split_branch=['1/64', '1/32'], routing_marginal_split_orders=['3/64', '1/16'],
                              guarded_wait_arrival_branch=['1/64', '0'],
                              nonzero_native_columns=columns, nonzero_native_entries=entries,
                              liveness_trial_tail_upper_bounds=trial_tail),
               analytic=dict(raw_total='kappa+rho*g, where g=1 iff permission holders share a site',
                             failed_split_square='r_x*r_y*pi/[Z(s)*Z(s_x)] versus r_x*r_y*pi/[Z(s)*Z(s_y)]',
                             balanced_missing_activity='separated: rho/2 native T per holder; colocated: rho contact',
                             rejected_law_liveness='Pr(no contact after N completed trials) <= (1-p/2)^N',
                             static_separated_contact_probability='0'),
               scope=['Supplied two-site labels; S0 stays and S1 crosses; uniform permission routing; unchanged native charge maps.',
                      'Tests start at a ready terminal boundary, not a repaired earlier preparation law.',
                      'Naive restriction is a normalized safe and almost-surely completing stochastic process but fails native disjoint-order identities.',
                      'Guarded T replacement balances the row but introduces a shared absence-condition conflict not represented by the old input support.',
                      'Static site inheritance avoids the tested dynamic denominator defect but separated holders never meet.',
                      'Liveness bound counts trials with finite almost-sure waiting, not global event count; no finite-mean claim.',
                      'No derived geometry, finite-speed propagation, reusable semaphore, site-occupancy mechanism or baseline adoption.'],
               source_sha256={f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in (
                   'support_two_site_rendezvous_gate.py', 'support_factored_permission_custody.py',
                   'support_factored_permission_custody.json', 'support_side_rejoin_cp_assembly.py')})
    (HERE/'support_two_site_rendezvous_gate.json').write_text(json.dumps(out, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
