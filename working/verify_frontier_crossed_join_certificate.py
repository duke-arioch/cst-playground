"""Separate checker for the saved crossed-join positive-zero certificate.

Does not import or run its generator. Replays native parents, checks each
spectator identification, then uses graph components rather than union-find.
The native menu and archive key remain shared upstream dependencies.
"""
from collections import Counter, defaultdict
from pathlib import Path
from math import comb
import hashlib
import json

import support_three_front_extension_gate as native

prior = native.prior
HERE = Path(__file__).resolve().parent


def action(row):
    return row[0], tuple(row[1]), tuple(row[2])


def main():
    source = HERE/'support_frontier_crossed_join_gate.json'
    raw = source.read_bytes(); cert = json.loads(raw)
    st = prior.step(prior.ONE, prior.pick(prior.ONE, 'S', ['A']))
    left, right = [t for t, _ in st[1]]
    st = prior.step(st, prior.pick(st, 'T', [left]))
    base = prior.step(st, prior.pick(st, 'T', [right]))
    size = len(base[0])
    states, keys, marks, grades = {}, {}, {}, {}
    for row in cert['parents']:
        i = row['id']; tags = tuple(action(a) for a in row['marks'])
        st = base
        for a in tags:
            assert a in prior.menu(st)
            st = prior.step(st, a)
        assert len(st[1]) == 4
        assert tuple(action(a) for a in row['menu']) == prior.menu(st)
        assert len(tags)-2 == row['relative_grade']
        states[i], marks[i], grades[i] = st, tags, len(tags)-2
        keys[i] = native.key(st, tags, size)
    assert len(set(keys.values())) == len(keys) == 21
    nodes = {row['id']: (row['parent'], action(row['action'])) for row in cert['action_nodes']}
    assert len(nodes) == sum(len(prior.menu(st)) for st in states.values())
    assert len(set(nodes.values())) == len(nodes)
    assert set(nodes.values()) == {(p, a) for p, st in states.items() for a in prior.menu(st)}

    adjacency = {i: set() for i in nodes}
    for i, j in cert['spectator_edges']:
        p, b = nodes[i]; child, new_b = nodes[j]
        assert b[:2] == new_b[:2]
        candidates = []
        for a in prior.menu(states[p]):
            if not prior.independent(a, b):
                continue
            after = prior.step(states[p], a)
            if native.key(after, marks[p]+(a,), size) == keys[child]:
                # The before version survives the actual append unchanged.
                assert b in prior.menu(after)
                # Appending it also reaches the same full marked endpoint
                # as appending the corresponding version in the stored rep.
                y1 = native.key(prior.step(after, b), marks[p]+(a, b), size)
                y2 = native.key(prior.step(states[child], new_b), marks[child]+(new_b,), size)
                assert y1 == y2
                candidates.append(a)
        assert candidates, (i, j)
        adjacency[i].add(j); adjacency[j].add(i)
    component, parts = {}, []
    for i in nodes:
        if i in component:
            continue
        todo, seen = [i], {i}
        while todo:
            for j in adjacency[todo.pop()]-seen:
                seen.add(j); todo.append(j)
        label = min(seen)
        for j in seen:
            component[j] = label
        parts.append(seen)
    assert all(component[row['id']] == row['class'] for row in cert['action_nodes'])

    weights = dict(cert['row_combination'])
    residual = Counter()
    for i, (p, a) in nodes.items():
        residual[component[i]] += weights.get(p, 0)
    residual = {i: v for i, v in residual.items() if v}
    expected = dict(cert['positive_zero_sum']['terms'])
    assert residual == expected
    assert len(residual) == 52 and sum(residual.values()) == 56
    assert all(v > 0 for v in residual.values())
    balance = [sum(c*f(grades[p]) for p, c in weights.items())
               for f in (lambda n: 1, lambda n: n, lambda n: comb(n, 2))]
    assert balance == [0, 0, 0]
    assert raw == source.read_bytes()
    result = {'certificate_sha256': hashlib.sha256(raw).hexdigest(),
              'verified': True, 'native_parent_replays': len(states),
              'complete_action_nodes': len(nodes),
              'licensed_spectator_edges': len(cert['spectator_edges']),
              'rate_components_recomputed_by_graph_search': len(parts),
              'positive_zero_terms': len(residual),
              'total_positive_integer_coefficient': sum(residual.values()),
              'polynomial_balance': balance,
              'generator_not_imported': True,
              'shared_native_semantics_not_independently_reimplemented': True,
              'wide_normalizer_theorem_is_a_separate_analytic_dependency': True,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/'support_frontier_crossed_join_verification.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
