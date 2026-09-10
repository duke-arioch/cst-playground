"""Standard-library-only semantic audit; imports no project implementation.

Independently reconstruct causal ancestor sets, live ownership, enabled
operations, and a canonical topological serialization, then check the saved
integer certificate. The analytic wide-normalizer implication is separate.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Archive:
    ancestors: tuple
    labels: tuple
    live: tuple

    def menu(self):
        result = set()
        for token, owner in self.live:
            for kind in ('T', 'S'):
                result.add((kind, (token,), (owner,)))
        for (a, u), (b, v) in combinations(self.live, 2):
            if u == v:
                result.add(('Kc', (a, b), (u, v)))
            elif u not in self.ancestors[v] and v not in self.ancestors[u]:
                result.add(('Ki', (a, b), (u, v)))
                result.add(('F', (a, b), (u, v)))
        return result

    def pick(self, kind, tokens):
        tokens = tuple(sorted(tokens))
        found = [a for a in self.menu() if a[:2] == (kind, tokens)]
        assert len(found) == 1
        return found[0]

    def append(self, a):
        assert a in self.menu(), ('disabled or stale action', a)
        kind, tokens, owners = a
        owner = len(self.ancestors)
        past = set(owners)
        for u in owners:
            past.update(self.ancestors[u])
        live = {t: u for t, u in self.live if t not in tokens}
        if kind == 'S':
            outputs = [f'S0({tokens[0]})', f'S1({tokens[0]})']
        elif kind == 'F':
            outputs = [f'F({tokens[0]},{tokens[1]})']
        else:
            outputs = list(tokens)
        assert not set(outputs) & live.keys()
        live.update({t: owner for t in outputs})
        return Archive(self.ancestors+(frozenset(past),),
                       self.labels+((kind, tokens),), tuple(sorted(live.items())))

    def canonical(self, boundary=4):
        # Unlike the production recursive ancestry signature, choose a
        # deterministic topological order and serialize full ancestor sets.
        order = list(range(boundary)); seen = set(order)
        remaining = set(range(boundary, len(self.ancestors)))
        while remaining:
            ready = [v for v in remaining if self.ancestors[v] <= seen]
            assert ready
            # Equal labels on incomparable ready events would require reuse
            # of the same still-live token. Do not break such a tie by label ID.
            assert len({self.labels[v] for v in ready}) == len(ready)
            v = min(ready, key=lambda v: self.labels[v])
            order.append(v); seen.add(v); remaining.remove(v)
        rename = {v: i for i, v in enumerate(order)}
        return (tuple((self.labels[v], tuple(sorted(rename[u] for u in self.ancestors[v])))
                      for v in order),
                tuple(sorted((t, rename[u]) for t, u in self.live)))


def unpack(a):
    return a[0], tuple(a[1]), tuple(a[2])


def main():
    source = HERE/'support_frontier_crossed_join_gate.json'
    raw = source.read_bytes(); cert = json.loads(raw)
    base = Archive((frozenset(),), (('initial', ('A',)),), (('A', 0),))
    base = base.append(base.pick('S', ['A']))
    arms = [t for t, _ in base.live]
    for t in arms:
        base = base.append(base.pick('T', [t]))
    assert len(base.ancestors) == 4
    states, grades = {}, {}
    for row in cert['parents']:
        state = base
        for mark in row['marks']:
            state = state.append(unpack(mark))
        assert len(state.live) == 4
        assert state.menu() == {unpack(a) for a in row['menu']}
        states[row['id']] = state
        grades[row['id']] = len(state.ancestors)-6
        assert grades[row['id']] == row['relative_grade']
    keys = {i: st.canonical() for i, st in states.items()}
    assert len(set(keys.values())) == len(states) == 21
    nodes = {row['id']: (row['parent'], unpack(row['action'])) for row in cert['action_nodes']}
    assert len(set(nodes.values())) == len(nodes) == 322
    assert set(nodes.values()) == {(p, a) for p, state in states.items() for a in state.menu()}
    # Rebuild all single-event links between these contexts from scratch.
    edges, destinations = [], defaultdict(list)
    key_to_parent = {v: k for k, v in keys.items()}
    for p, state in states.items():
        for a in state.menu():
            child_key = state.append(a).canonical()
            if child_key in key_to_parent:
                child = key_to_parent[child_key]
                edges.append((p, child, a))
                destinations[p, child].append(a)

    def licensed(i, j):
        p, b = nodes[i]; child, child_b = nodes[j]
        if b[:2] != child_b[:2]:
            return []
        valid = []
        for a in destinations[p, child]:
            if set(a[1]) & set(b[1]):
                continue
            actual_child = states[p].append(a)
            assert b in actual_child.menu()
            assert actual_child.append(b).canonical() == states[child].append(child_b).canonical()
            valid.append(a)
        return valid

    adjacency = {i: set() for i in nodes}
    owner_overlap = Counter()
    for i, j in cert['spectator_edges']:
        matches = licensed(i, j)
        assert len(matches) == 1
        _, b = nodes[i]
        owner_overlap[len(set(matches[0][2]) & set(b[2]))] += 1
        adjacency[i].add(j); adjacency[j].add(i)
    part_of, components = {}, []
    for start in nodes:
        if start in part_of:
            continue
        stack, reached = [start], {start}
        while stack:
            for j in adjacency[stack.pop()] - reached:
                reached.add(j); stack.append(j)
        label = min(reached)
        for j in reached:
            part_of[j] = label
        components.append(reached)
    assert all(part_of[row['id']] == row['class'] for row in cert['action_nodes'])
    weights = dict(cert['row_combination'])
    residual = defaultdict(int)
    for i, (p, a) in nodes.items():
        residual[part_of[i]] += weights.get(p, 0)
    residual = {i: c for i, c in residual.items() if c}
    assert residual == dict(cert['positive_zero_sum']['terms'])
    assert len(residual) == 52 and sum(residual.values()) == 56 and min(residual.values()) > 0
    balance = [sum(c*f(grades[p]) for p, c in weights.items())
               for f in (lambda n: 1, lambda n: n, lambda n: comb(n, 2))]
    assert balance == [0, 0, 0]

    # Independently check the owner-sharing diamonds and comparable zeros.
    for cap in cert['crossed_cap_identities']:
        p, xa, xb, top = [cap[k] for k in ('base', 'a', 'b', 'top')]
        aa, = destinations[p, xa]; bb, = destinations[p, xb]
        assert aa[0] == bb[0] == 'Ki'
        assert not set(aa[1]) & set(bb[1])
        assert set(aa[2]) == set(bb[2]) and len(set(aa[2])) == 2
        assert states[p].append(aa).append(bb).canonical() == keys[top]
        assert states[p].append(bb).append(aa).canonical() == keys[top]
        for middle in (xa, xb):
            for u in aa[1]:
                for v in bb[1]:
                    assert not any(a[1] == tuple(sorted((u, v))) for a in states[middle].menu())

    # Negative control: identical token names after a retaining move are NOT
    # the old versions, and cannot be identified as independent spectators.
    bad_control = None
    for p, child, a in sorted(edges):
        if a[0] != 'Kc':
            continue
        new_a = states[child].pick(a[0], a[1])
        i = next(i for i, node in nodes.items() if node == (p, a))
        j = next(i for i, node in nodes.items() if node == (child, new_a))
        assert a[2] != new_a[2]
        assert not licensed(i, j)
        bad_control = [i, j]
        break
    assert bad_control
    assert raw == source.read_bytes()
    result = {'verified': True, 'certificate_sha256': hashlib.sha256(raw).hexdigest(),
              'native_semantics': 'independent ancestor-set implementation',
              'canonicalization': 'independent topological serialization',
              'imports_project_code': False, 'uses_third_party_libraries': False,
              'parents': len(states), 'action_nodes': len(nodes),
              'reconstructed_native_edges': len(edges),
              'licensed_spectator_identifications': len(cert['spectator_edges']),
              'identifications_by_shared_owner_count': dict(sorted(owner_overlap.items())),
              'rate_classes': len(components), 'positive_rate_classes': len(residual),
              'positive_integer_coefficient_sum': sum(residual.values()),
              'polynomial_balance': balance,
              'four_owner_sharing_crossed_diamonds_verified': True,
              'stale_version_spectator_negative_control_rejected': bad_control,
              'wide_normalizer_derivation_remains_analytic_dependency': True,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/'support_frontier_crossed_join_standalone_audit.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
