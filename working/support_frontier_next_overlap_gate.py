"""Necessary seventh core gate using only existing states through six."""
from collections import defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

import support_frontier_overlap_product_gate as product

cube = product.cube
budget, graph, prior, ratios = cube.budget, cube.graph, cube.prior, cube.ratios
HERE = Path(__file__).resolve().parent


def deleted_key(p, removed, states, size):
    """Delete selected maximal events, restoring their original input versions."""
    state, marks = states[p]
    sig = cube.signatures(state, marks, size)
    removed = set(removed)
    assert removed <= set(graph.maxima(state, size))
    live = {t: sig[u] for t, u in state[1] if u not in removed}
    for v in removed:
        kind, tokens, owners = marks[v-size]
        for t, u in zip(tokens, owners):
            assert t not in live and u not in removed
            live[t] = sig[u]
    key = (tuple(sorted(sig[v] for v in range(size, len(sig)) if v not in removed)), tuple(sorted(live.items())))
    assert key in states
    return key


def coeff(p, states, size, h):
    a, b, c = graph.maxima(states[p][0], size)[:3]
    x = deleted_key(p, (a,b,c), states, size)
    xa = deleted_key(p, (b,c), states, size)
    xb = deleted_key(p, (a,c), states, size)
    xab = deleted_key(p, (c,), states, size)
    xac = deleted_key(p, (b,), states, size)
    alpha = h[x]*h[xab]/(h[xa]*h[xb])
    return (3-alpha)*h[xa]/(h[xab]*h[xac]), (x, xa, xb, xab, xac)


def path(adj, start, finish):
    back = {start: None}
    todo = deque([start])
    while todo:
        u = todo.popleft()
        if u == finish:
            break
        for v, evidence in adj[u]:
            if v not in back:
                back[v] = (u, evidence)
                todo.append(v)
    assert finish in back
    steps = []
    v = finish
    while v != start:
        u, evidence = back[v]
        steps.append((u,v,evidence))
        v = u
    return list(reversed(steps))


def main():
    data = budget.setup()
    states, edges, levels = graph.build(data['base'], depth=6)
    size = data['size']
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    h = dict(data['h'])
    for grade, field in [(4,'fourth_H'),(5,'fifth_H'),(6,'sixth_H')]:
        h.update(zip(levels[grade], map(Q, saved['candidate_test'][field])))
    links = {n: ratios.ratio_graph(states, edges, levels, n, size)[2] for n in range(2,7)}
    cube.overlap.passport.verify(h, edges, levels, links, 6)
    children = {p: {a[:2]: y for a,y in row} for p,row in edges.items()}
    nodes = [p for p in levels[5] if len(states[p][0][1]) >= 2]
    ix = {p:i for i,p in enumerate(nodes)}
    adjacency = defaultdict(list)
    pairs = set()
    triples = 0
    for zi, z in enumerate(levels[4]):
        acts = [a for a,y in edges[z]]
        independent = {(i,j) for i,j in combinations(range(len(acts)),2) if prior.independent(acts[i],acts[j])}
        for ids in combinations(range(len(acts)),3):
            if not all(pair in independent for pair in combinations(ids,2)):
                continue
            triples += 1
            successors = [ix[children[z][acts[i][:2]]] for i in ids]
            for u,v in combinations(successors,2):
                edge = tuple(sorted((u,v)))
                if edge in pairs:
                    continue
                pairs.add(edge)
                evidence = (zi,ids)
                adjacency[u].append((v,evidence))
                adjacency[v].append((u,evidence))
    parts = cube.overlap.components(len(nodes), pairs)
    c7 = {nodes[i]:c for c, part in enumerate(parts) for i in part}
    print('EXISTING-STATE OVERLAP GRAPH', len(nodes), len(pairs), triples, len(parts), flush=True)
    t6 = levels[6]
    c6, s6, parts6, conflicts = ratios.scales_for(t6, links[6], h)
    assert not conflicts
    seen = {}
    examined = 0
    witness = None
    for pi, p in enumerate(t6):
        maxima = graph.maxima(states[p][0], size)
        if len(maxima) < 3:
            continue
        examined += 1
        bases = [deleted_key(p, (v,), states, size) for v in maxima]
        assert len({c7[x] for x in bases}) == 1
        future = c7[bases[0]]
        d, vertices = coeff(p, states, size, h)
        entry = {'parent':pi, 'future_component':future, 'prior_component':c6[pi],
                 'd':d, 'a':d*s6[pi], 'z':h[p]/s6[pi], 'base':bases[0], 'vertices':vertices}
        key = (future,c6[pi])
        if key in seen and seen[key]['a'] != entry['a']:
            witness = (seen[key], entry)
            break
        seen.setdefault(key, entry)
    assert witness is not None, 'No same-coordinate obstruction in this scan; report separately if this changes.'
    A,B = witness
    for row in witness:
        p = t6[row['parent']]
        d, alpha, k, direct = product.coefficient(p, graph.maxima(states[p][0],size)[:3], states, children, data['base'], size, h)
        assert d == row['d'] and direct == 3-row['a']*row['z'] > 0
    future_path = path(adjacency, ix[A['base']], ix[B['base']])
    # Independent current-ratio path: each link encodes H(v)/H(u)=H(xb)/H(xa).
    current_adj = defaultdict(list)
    for u,v,xa,xb in links[6]:
        current_adj[u].append((v,(xa,xb)))
        current_adj[v].append((u,(xb,xa)))
    current_path = path(current_adj, A['parent'], B['parent'])
    ratio = Q(1)
    powers = defaultdict(int)
    for u,v,(den,num) in current_path:
        ratio *= h[num]/h[den]
        powers[num] += 1
        powers[den] -= 1
    assert ratio == s6[B['parent']]/s6[A['parent']] == h[t6[B['parent']]]/h[t6[A['parent']]]
    assert A['a']*A['z'] != B['a']*B['z']
    location = {x:(g,i) for g,level in enumerate(levels) for i,x in enumerate(level)}
    packed = []
    for row in witness:
        p = t6[row['parent']]
        packed.append({'parent':row['parent'], 'future_component':row['future_component'],
                       'prior_component':row['prior_component'], 'd':str(row['d']), 'a':str(row['a']),
                       'z':str(row['z']), 'product':str(row['a']*row['z']),
                       'required_load':str(3-row['a']*row['z']),
                       'required_chi':str(1/(3-row['a']*row['z'])),
                       'older_vertices':[location[x] for x in row['vertices']], 'marks':states[p][1]})
    result = {'source_sha256':hashlib.sha256(raw).hexdigest(),
              'overlap_graph':{'existing_fifth_vertices':len(nodes),'cube_edges':len(pairs),
                               'independent_triples_at_grade_four':triples,'components':len(parts)},
              'scan':{'sixth_core_parents_examined':examined,'stopped_at_first_same_coordinate_conflict':True,
                      'not_a_complete_seventh_core_or_budget_census':True},
              'obstruction':packed,
              'future_equality_path':[{'from_fifth':location[nodes[u]][1], 'to_fifth':location[nodes[v]][1],
                                      'fourth_base':ev[0], 'three_action_indices':ev[1]} for u,v,ev in future_path],
              'current_ratio_path':[{'from_sixth':u,'to_sixth':v,'den_fifth':location[ev[0]][1],
                                    'num_fifth':location[ev[1]][1]} for u,v,ev in current_path],
              'current_ratio_monomial':[[location[x][1],exponent] for x,exponent in powers.items() if exponent],
              'checks':{'positive_sixth_prefix_reverified':True,'future_equality_path_uses_native_independent_triples':True,
                        'current_ratio_path_exact':True,'both_local_loads_checked_independently':True,
                        'same_positive_current_coordinate_unequal_coefficients':True,
                        'no_seventh_states_or_H_values_created':len(levels)==7,
                        'source_unchanged':raw==source.read_bytes()},
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(result['checks'].values())
    (HERE/'support_frontier_next_overlap_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('OBSTRUCTION',packed,flush=True)
    print('PATH LENGTHS',len(future_path),len(current_path),'EXAMINED',examined,flush=True)


if __name__ == '__main__':
    main()
