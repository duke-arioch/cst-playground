"""Complete owner-relation interface for one transport-only side carrier.

Native continuation is certified on all 29 three-owner preorders. Attachment
is assessed with actual native cross entries, not a readiness predicate.
This is not an original-BASE C_r law.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

from support_joint_rejoin_interface import MatchedRejoin
from support_side_rejoin_transfer import OLD, LAM, DELTA, BETA
from support_joint_release_resolvent import mv, resolvent
from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE

HERE = Path(__file__).resolve().parent
PAIRS = ((0, 1), (0, 2), (1, 2))


def all_orders():
    out = []
    for bits in product((0, 1), repeat=6):
        q = [int(i == j) for i in range(3) for j in range(3)]
        for (i, j), value in zip(((i, j) for i in range(3) for j in range(3) if i != j), bits):
            q[3*i+j] = value
        if all(not (q[3*i+j] and q[3*j+k]) or q[3*i+k]
               for i in range(3) for j in range(3) for k in range(3)):
            out.append(tuple(q))
    assert len(out) == 29
    return tuple(sorted(out))


ORDERS = all_orders()
INDEX = {q: i for i, q in enumerate(ORDERS)}


def relation(q, i, j):
    a, b = q[3*i+j], q[3*j+i]
    return 0 if a and b else 1 if not (a or b) else 2 if b else 3


def signature(q):
    return tuple(relation(q, i, j) for i, j in PAIRS)


def advance(q, inputs):
    """Put the consumed carriers together at a fresh successor owner."""
    return tuple(1 if i in inputs and j in inputs else
                 0 if i in inputs else
                 int(any(q[3*i+k] for k in inputs)) if j in inputs else q[3*i+j]
                 for i in range(3) for j in range(3))


def extract(state, names):
    past, entries = state; live = dict(entries)
    return tuple(int(live[a] == live[b] or (past[live[b]] >> live[a] & 1))
                 for a in names for b in names)


def realize(q):
    groups = {tuple(j for j in range(3) if q[3*i+j] and q[3*j+i]) for i in range(3)}
    groups = sorted(groups, key=lambda g: (sum(q[3*i+g[0]] for i in range(3)), g))
    owner = {i: n for n, group in enumerate(groups) for i in group}
    past = tuple(sum(1 << m for m, g in enumerate(groups) if m != n and q[3*g[0]+group[0]])
                 for n, group in enumerate(groups))
    assert all(p < 1 << n for n, p in enumerate(past))
    state = (past+(0,), tuple(sorted([(name, owner[i]) for i, name in enumerate(('L', 'R', 'D'))]
                                   + [('B', len(past))])))
    assert extract(state, ('L', 'R', 'D')) == q
    return state


def successors(q):
    yield from (advance(q, (i,)) for i in range(3))
    if relation(q, 0, 1) in (0, 1):
        yield advance(q, (0, 1))


class ThreeLaw:
    def __init__(self, rate=Q(1, 8)):
        self.local = MatchedRejoin(rate)
        self.rate, self.kc = rate, self.local.kc
        self.after = self.local.after
        self.a = [[Q(0) for _ in ORDERS] for _ in ORDERS]
        self.source = [Q(0) for _ in ORDERS]
        for q, idx in INDEX.items():
            self.a[idx][idx] += BETA
            for i, weight in enumerate((2-DELTA, Q(1), DELTA-rate)):
                self.a[idx][INDEX[advance(q, (i,))]] += weight
            r = relation(q, 0, 1)
            if r in (0, 1):
                self.a[idx][INDEX[advance(q, (0, 1))]] += self.kc if r == 0 else Q(3, 2)
            if relation(q, 0, 2) == 1:
                self.source[idx] = rate*self.after[relation(advance(q, (0, 2)), 0, 1)]
        self.v = resolvent(self.a, LAM, self.source)
        assert all(x > 0 for x in self.v)
        assert [x+y for x, y in zip(mv(self.a, self.v), self.source)] == [LAM*x for x in self.v]
        # Independent strict weighted supersolution, including rows where
        # immediate fusion is forbidden and the exit source vanishes.
        self.w = resolvent(self.a, LAM, [Q(1)]*len(ORDERS))
        assert all(x > 0 for x in self.w)
        assert mv(self.a, self.w) == [LAM*x-1 for x in self.w]
        self.contraction = max(x/(LAM*y) for x, y in zip(mv(self.a, self.w), self.w))
        assert self.contraction < 1
        for q in ORDERS:
            if relation(q, 0, 2) == relation(q, 1, 2) == 1:
                assert self.v[INDEX[q]] == self.local.before[relation(q, 0, 1)]

    def h(self, state, data):
        left, right, side, core = data
        if side is not None:
            return self.v[INDEX[extract(state, (left, right, side))]]
        # Repeat right as dummy third entry; read only the first pair.
        return self.after[relation(extract(state, (left, right, right)), 0, 1)]

    def raw(self, state, data):
        left, right, side, core = data
        out = {}
        def add(kind, names, weight, nxt=data):
            action = pick(state, kind, tuple(sorted(names)))
            out[action] = (weight, nxt)
        add('T', (left,), 2-DELTA if side is not None else Q(2))
        add('T', (right,), Q(1))
        add('T', (core,), BETA)
        q = extract(state, (left, right, side if side is not None else right))
        r = relation(q, 0, 1)
        if r in (0, 1):
            add('Kc' if r == 0 else 'Ki', (left, right), self.kc if side is not None and r == 0 else Q(3, 2))
        if side is not None:
            add('T', (side,), DELTA-self.rate)
            if relation(q, 0, 2) == 1:
                merged = 'F('+','.join(sorted((left, side)))+')'
                add('F', (left, side), self.rate, (merged, right, None, core))
        return out

    def row(self, state, data):
        h = self.h(state, data)
        row = {a: (w*self.h(step(state, a), nd)/(LAM*h), nd)
               for a, (w, nd) in self.raw(state, data).items()}
        assert sum(p for p, _ in row.values()) == 1
        assert all(p > 0 for p, _ in row.values())
        return row


def native_audit(law):
    counts = Counter()
    representatives = [(realize(q), ('L', 'R', 'D', 'B')) for q in ORDERS]
    # Include all four post-fusion primary relations as well.
    for q in ORDERS:
        if relation(q, 0, 2) == relation(q, 1, 2) == 1:
            s = realize(q)
            representatives.append(((s[0], tuple(x for x in s[1] if x[0] != 'D')), ('L', 'R', None, 'B')))
    for state, data in representatives:
        row = law.row(state, data); counts['representative_rows'] += 1
        if data[2] is not None:
            q = extract(state, data[:3])
            for i, name in enumerate(data[:3]):
                a = pick(state, 'T', (name,))
                assert extract(step(state, a), data[:3]) == advance(q, (i,))
                counts['native_quotient_transport_checks'] += 1
            if relation(q, 0, 1) in (0, 1):
                a = pick(state, 'Kc' if relation(q, 0, 1) == 0 else 'Ki', tuple(sorted(data[:2])))
                assert extract(step(state, a), data[:3]) == advance(q, (0, 1))
                counts['native_quotient_sync_checks'] += 1
            if relation(q, 0, 2) == 1:
                a = pick(state, 'F', tuple(sorted((data[0], data[2]))))
                nd = row[a][1]
                assert relation(extract(step(state, a), (nd[0], nd[1], nd[1])), 0, 1) == relation(advance(q, (0, 2)), 0, 1)
                counts['native_quotient_fusion_checks'] += 1
        for x, y in combinations(menu(state), 2):
            if set(x[1]) & set(y[1]):
                continue
            probabilities, raw_products, metadata = [], [], []
            for a, b in ((x, y), (y, x)):
                if a not in row:
                    probabilities.append(Q(0)); raw_products.append(Q(0)); metadata.append(None)
                    continue
                pa, da = row[a]; sa = step(state, a)
                pb, db = law.row(sa, da).get(b, (Q(0), None))
                probabilities.append(pa*pb); metadata.append(db)
                raw_products.append(law.raw(state, data)[a][0]*law.raw(sa, da).get(b, (Q(0), None))[0])
            assert probabilities[0] == probabilities[1] and raw_products[0] == raw_products[1]
            if probabilities[0]:
                assert metadata[0] == metadata[1]
            n = len(state[0]); ren = dict(enumerate(range(n+2))); ren[n], ren[n+1] = n+1, n
            assert shape(step(step(state, x), y)) == shape(step(step(state, y), x), ren)
            counts['native_squares'] += 1; counts['zero_squares'] += probabilities[0] == 0
    return counts


def native_entries(law):
    """Close actual post-graft types, then cross the still-independent core A."""
    left, right, side = 'S0(S0(C))', 'S1(C)', 'S1(S0(C))'
    seeds = ((('S', ('C',)), ('S', ('S0(C)',))),
             (('S', ('C',)), ('T', (right,)), ('S', ('S0(C)',))))
    reps = {}; todo = deque()
    for word in seeds:
        s = BASE
        for kind, names in word:
            s = step(s, pick(s, kind, names))
        q = extract(s, (left, right, side))
        reps[q] = (s, word); todo.append(q)
    while todo:
        q = todo.popleft(); s, word = reps[q]
        actions = [pick(s, 'T', (name,)) for name in (left, right, side)]
        if relation(q, 0, 1) in (0, 1):
            actions.append(pick(s, 'Kc' if relation(q, 0, 1) == 0 else 'Ki', tuple(sorted((left, right)))))
        for a in actions:
            ns = step(s, a); nq = extract(ns, (left, right, side))
            assert nq in set(successors(q))
            if nq not in reps:
                reps[nq] = (ns, word+(a[:2],)); todo.append(nq)
    rows = []; post = set()
    for q, (s, word) in sorted(reps.items()):
        k = step(s, pick(s, 'Ki', ('A', 'B')))
        cross = pick(k, 'F', tuple(sorted(('A', left))))
        crossed = step(k, cross)
        new_left = 'F(A,'+left+')'
        nq = extract(crossed, (new_left, right, side))
        assert nq == advance(q, (0,))
        post.add(nq)
        value = law.v[INDEX[nq]]
        choices = law.row(crossed, (new_left, right, side, 'B'))
        side_transport = choices[pick(crossed, 'T', (side,))][0]
        side_fusion = sum((p for a, (p, _) in choices.items()
                           if a[0] == 'F' and side in a[1]), Q(0))
        old = law.local.before[(2, 1, 2, 1)[relation(q, 0, 1)]]
        rows.append({'pre_signature_LR_LD_RD': signature(q), 'post_signature': signature(nq),
                     'new_cross_pullback': str(value), 'old_cross_pullback': str(old),
                     'ratio_new_over_old': str(value/old), 'native_pre_cross_word': word,
                     'next_side_transport_probability': str(side_transport),
                     'next_side_fusion_probability': str(side_fusion)})
    frontier = list(post)
    while frontier:
        for nq in successors(frontier.pop()):
            if nq not in post:
                post.add(nq); frontier.append(nq)
    groups = {}
    for row in rows:
        groups.setdefault(row['pre_signature_LR_LD_RD'][0], []).append(row)
    collision = next((a, b) for group in groups.values() for a, b in combinations(group, 2)
                     if a['new_cross_pullback'] != b['new_cross_pullback'])
    return {'pre_cross_types': len(reps), 'post_cross_closed_types': len(post),
            'entries': rows, 'same_primary_relation_different_entry_witness': collision}


def compressed_interface(law, entries):
    by_signature = {signature(q): q for q in ORDERS}
    post = {by_signature[tuple(row['post_signature'])] for row in entries['entries']}
    todo = list(post)
    while todo:
        for nq in successors(todo.pop()):
            if nq not in post:
                post.add(nq); todo.append(nq)
    def key(q):
        assert relation(q, 0, 2) in (1, 2)
        return relation(q, 0, 1), relation(q, 0, 2) == 1
    transitions = {}
    for q in post:
        out = {'TL': key(advance(q, (0,))), 'TR': key(advance(q, (1,))),
               'TD': key(advance(q, (2,)))}
        r = relation(q, 0, 1)
        if r in (0, 1):
            out['Kc' if r == 0 else 'Ki'] = key(advance(q, (0, 1)))
        if key(q)[1]:
            out['F'] = ('exit', relation(advance(q, (0, 2)), 0, 1))
        assert key(q) not in transitions or transitions[key(q)] == out
        transitions[key(q)] = out
    assert len(post) == 11 and len(transitions) == 8
    # Label-preserving partition refinement. An F exit carries the primary
    # relation of its actual output; no geometries or archives are identified.
    partitions = {q: 0 for q in post}
    while True:
        descriptions = {}
        fresh = {}
        for q in sorted(post):
            d = []
            for action, target in sorted(transitions[key(q)].items()):
                if target[0] == 'exit':
                    d.append((action, target))
                else:
                    representative = next(n for n in post if key(n) == target)
                    d.append((action, ('block', partitions[representative])))
            desc = tuple(d)
            fresh[q] = descriptions.setdefault(desc, len(descriptions))
        if all((partitions[a] == partitions[b]) == (fresh[a] == fresh[b]) for a in post for b in post):
            partitions = fresh
            break
        partitions = fresh
    assert len(set(partitions.values())) == 8
    d = DELTA-law.rate
    active = law.local.before
    locked_matrix = [[x-d*Q(i == j) for j, x in enumerate(row)] for i, row in enumerate(law.local.a)]
    locked = resolvent(locked_matrix, LAM, [d*x for x in active])
    assert all(0 < x < y for x, y in zip(locked, active))
    for q in post:
        r, released = key(q)
        assert law.v[INDEX[q]] == (active if released else locked)[r]
    # A uniform algebraic supersolution for the eight-state block matrix:
    # W=(2*active,active). Its contraction is 1-3j/19 for all 0<j<1/4.
    matrix = [[Q(0)]*8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            matrix[i][j] = locked_matrix[i][j]
            matrix[4+i][4+j] = law.local.a[i][j]
        matrix[i][4+i] = d
    w = [2*x for x in active]+active
    contraction = max(x/(LAM*y) for x, y in zip(mv(matrix, w), w))
    assert contraction == 1-3*law.rate/19 < 1
    # The previous disjoint-readiness counterexample now has two positive,
    # equal-weight orderings, because fusion uses only its native input test.
    q = by_signature[(2, 1, 3)]
    s = realize(q); data = ('L', 'R', 'D', 'B')
    f, t = pick(s, 'F', ('D', 'L')), pick(s, 'T', ('R',))
    probs, raws = [], []
    for a, b in ((f, t), (t, f)):
        p, nd = law.row(s, data)[a]; ns = step(s, a)
        probs.append(p*law.row(ns, nd)[b][0])
        raws.append(law.raw(s, data)[a][0]*law.raw(ns, nd)[b][0])
    assert probs[0] == probs[1] > 0 and raws == [law.rate]*2
    return {'reachable_native_types': len(post), 'exact_compressed_states': len(transitions),
            'label_preserving_refinement_classes': len(set(partitions.values())),
            'active_potential_C_I_L_R': list(map(str, active)),
            'unreleased_potential_C_I_L_R': list(map(str, locked)),
            'eight_state_contraction': str(contraction),
            'old_readiness_square_repaired_probabilities': list(map(str, probs)),
            'old_readiness_square_repaired_raw_products': list(map(str, raws)),
            'transitions': {str(k): v for k, v in sorted(transitions.items())}}


def complete_graft_interface(law, entries):
    """Include grafts born after the core cross, not only before it."""
    by_signature = {signature(q): q for q in ORDERS}
    states = {by_signature[tuple(row['pre_signature_LR_LD_RD'])] for row in entries['entries']}
    assert len(states) == 15
    assert all(n in states for q in states for n in successors(q))
    def key(q):
        return relation(q, 0, 1), relation(q, 0, 2)
    transitions = {}
    for q in states:
        out = {a: key(advance(q, (i,))) for i, a in enumerate(('TL', 'TR', 'TD'))}
        r, ld = key(q)
        if r in (0, 1):
            out['Kc' if r == 0 else 'Ki'] = key(advance(q, (0, 1)))
        if ld == 1:
            out['F'] = ('exit', relation(advance(q, (0, 2)), 0, 1))
        assert key(q) not in transitions or transitions[key(q)] == out
        transitions[key(q)] = out
    assert len(transitions) == 12
    # Every pair-state can be an old graft source. Its actual native S has
    # just two output owner types, both included in this complete closure.
    split_outputs = set()
    for q in ORDERS:
        if relation(q, 0, 2) == relation(q, 1, 2) == 1:
            s = realize(q)
            s = (s[0], tuple(x for x in s[1] if x[0] != 'D'))
            ns = step(s, pick(s, 'S', ('L',)))
            nq = extract(ns, ('S0(L)', 'R', 'S1(L)'))
            assert nq in states
            split_outputs.add(signature(nq))
    assert split_outputs == {(1, 0, 1), (2, 0, 3)}
    # All twelve compressed states are distinguishable by their labeled
    # future menus, with the post-fusion pair relation retained at the exit.
    keys = sorted(transitions)
    part = {k: 0 for k in keys}
    while True:
        descriptors = {}; fresh = {}
        for k in keys:
            desc = tuple((a, t if t[0] == 'exit' else ('block', part[t]))
                         for a, t in sorted(transitions[k].items()))
            fresh[k] = descriptors.setdefault(desc, len(descriptors))
        if all((part[a] == part[b]) == (fresh[a] == fresh[b]) for a in keys for b in keys):
            part = fresh
            break
        part = fresh
    assert len(set(part.values())) == 12
    d = DELTA-law.rate
    weights = {'TL': 2-DELTA, 'TR': Q(1), 'TD': d, 'Kc': law.kc, 'Ki': Q(3, 2), 'F': law.rate}
    idx = {k: i for i, k in enumerate(keys)}
    matrix = [[Q(0)]*12 for _ in keys]; source = [Q(0)]*12
    for k, out in transitions.items():
        i = idx[k]; matrix[i][i] += BETA
        for a, t in out.items():
            if t[0] == 'exit':
                source[i] += weights[a]*law.after[t[1]]
            else:
                matrix[i][idx[t]] += weights[a]
    h = resolvent(matrix, LAM, source)
    assert all(x > 0 for x in h)
    assert all(h[idx[key(q)]] == law.v[INDEX[q]] for q in states)
    # Monotone release flags: 0=(neither), 3=(D only), 2=(L only),
    # 1=(both). The first two diagonal blocks are strictly row-subcritical.
    permitted = {0: {0, 3, 2}, 3: {3, 1}, 2: {2, 1}, 1: {1}}
    for k, out in transitions.items():
        assert all(t[0] == 'exit' or t[1] in permitted[k[1]] for t in out.values())
    bounds = {}
    for flag in (0, 3):
        members = [idx[k] for k in keys if k[1] == flag]
        bound = max(sum(matrix[i][j] for j in members) for i in members)
        assert bound < LAM
        bounds[str(flag)] = str(bound)
    assert bounds == {'0': str(1+BETA), '3': str(1+BETA+d)}
    # Real original-BASE entries with the core cross preceding the side graft.
    graft_entries = []
    for transport_R in (False, True):
        left, right = 'S0(C)', 'S1(C)'
        merged = 'F(A,'+left+')'
        word = (('S', ('C',)),)+((('T', (right,)),) if transport_R else ())
        word += (('Ki', ('A', 'B')), ('F', ('A', left)), ('S', (merged,)))
        old_mass, state, _, _ = OLD.run(word)
        assert old_mass > 0
        nl, nd = 'S0('+merged+')', 'S1('+merged+')'
        q = extract(state, (nl, right, nd))
        assert signature(q) in split_outputs
        law.row(state, (nl, right, nd, 'B'))
        old_h = OLD.h['X'][1+relation(q, 0, 1)]
        graft_entries.append({'word': word, 'signature': signature(q),
                              'new_graft_entry': str(law.v[INDEX[q]]), 'old_graft_entry': str(old_h)})
    return {'reachable_owner_types_from_either_graft_placement': len(states),
            'complete_compressed_states': len(keys), 'label_preserving_refinement_classes': len(set(part.values())),
            'states_by_release_flags': {str(flag): sum(k[1] == flag for k in keys) for flag in (0, 3, 2, 1)},
            'internal_row_bounds_neither_and_D_only': bounds,
            'potentials_by_primary_relation_and_LD_relation': {str(k): str(h[idx[k]]) for k in keys},
            'graft_after_cross_native_entries': graft_entries,
            'transitions': {str(k): v for k, v in sorted(transitions.items())}}


def main():
    law = ThreeLaw()
    counts = native_audit(law)
    entries = native_entries(law)
    compressed = compressed_interface(law, entries)
    complete = complete_graft_interface(law, entries)
    controls = []
    for rate in (Q(1, 100), Q(1, 16), Q(1, 5)):
        obj = ThreeLaw(rate)
        other_entries = native_entries(obj)
        compressed_interface(obj, other_entries)
        complete_graft_interface(obj, other_entries)
        controls.append({'rate': str(rate), 'min_potential': str(min(obj.v)), 'strict_contraction': str(obj.contraction)})
    result = {'status': 'complete positive three-owner continuation; old pair-only cross data fail',
              'counts': dict(counts), 'all_owner_preorders': len(ORDERS),
              'main_rate': str(law.rate), 'strict_contraction': str(law.contraction),
              'potentials_by_signature': {str(signature(q)): str(law.v[INDEX[q]]) for q in ORDERS},
              'rate_controls': controls, 'native_entries': entries,
              'compressed_post_cross_interface': compressed,
              'complete_graft_interface': complete,
              'checks': {'all_29_owner_preorders_closed': all(nq in INDEX for q in ORDERS for nq in successors(q)),
                         'strict_positive_resolvent_and_transience': min(law.v) > 0 and law.contraction < 1,
                         'native_quotient_realization_and_squares': counts['native_squares'] > 0,
                         'previous_four_state_component_recovered': True,
                         'actual_core_cross_agrees_with_abstract_entry': True,
                         'eleven_reachable_types_close_to_exact_eight_state_interface': compressed['exact_compressed_states'] == 8,
                         'both_graft_placements_included_in_twelve_state_interface': complete['complete_compressed_states'] == 12,
                         'old_disjoint_readiness_square_repaired': len(set(compressed['old_readiness_square_repaired_probabilities'])) == 1,
                         'unreleased_continuation_strictly_below_released': all(Q(a) < Q(b) for a, b in zip(compressed['unreleased_potential_C_I_L_R'], compressed['active_potential_C_I_L_R'])),
                         'pair_only_entry_quotient_rejected': bool(entries['same_primary_relation_different_entry_witness']),
                         'global_scalar_alignment_rejected': len({row['ratio_new_over_old'] for row in entries['entries']}) > 1},
              'scope': ['one side carrier with transport only, primary transport/synchronization, fusion whenever native legal',
                        'no readiness predicate involving disjoint R is used',
                        'post-cross continuation not a normalized original-BASE C_r extension',
                        'native entry words certify reachability, not a combined path-probability law',
                        '29-state positivity has four rational controls; reachable twelve-state all-rate proof uses monotone release blocks and the eight-state supersolution',
                        'no arbitrary side forest, unique physical dynamics, CP, geometry or QG claim']}
    result['all_checks_pass'] = all(result['checks'].values())
    files = ('support_three_carrier_rejoin.py', 'support_joint_rejoin_interface.py',
             'support_side_rejoin_transfer.py', 'support_live_spectator_branch.py',
             'support_asymmetric_boundary_matching.py', 'support_joint_release_resolvent.py',
             'support_split_occurrence_normalization_gate.py', 'support_pair_contact_sectors.py')
    result['source_sha256'] = {f: hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in files}
    assert result['all_checks_pass']
    (HERE/'support_three_carrier_rejoin.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
