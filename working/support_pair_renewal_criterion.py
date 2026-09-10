"""General pair-profile compatibility and finite-interface recurrence controls.

No support or growth law is installed. Abstract coefficient-graph controls
are distinguished from the native counterexample and current-law audit.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_side_rejoin_cp_assembly as cp
import support_joint_release_resolvent as old

HERE = Path(__file__).resolve().parent
checks = {}


def check(name, condition):
    checks[name] = bool(condition)
    assert condition, name


def coefficient_components(nodes, edges, pins=()):
    """Solve Z_v = ratio Z_u. Z_K=H_K; Z_F=-H_F.

    Each surviving component admits one arbitrary centered operator M;
    finite components permit a sufficiently small common nonzero scale.
    This is a coefficient-constraint solver, not a scalar law generator.
    """
    adj = {n: [] for n in nodes}
    for u, v, ratio in edges:
        ratio = Q(ratio)
        assert ratio > 0
        adj[u].append((v, ratio)); adj[v].append((u, 1/ratio))
    assigned = {}; result = []
    for root in nodes:
        if root in assigned:
            continue
        assigned[root] = Q(1); todo = [root]; component = []
        defects = []
        while todo:
            u = todo.pop(); component.append(u)
            for v, ratio in adj[u]:
                expected = assigned[u]*ratio
                if v not in assigned:
                    assigned[v] = expected; todo.append(v)
                elif assigned[v] != expected:
                    defects.append((u, v, assigned[v], expected))
        pinned = sorted(set(component) & set(pins))
        result.append({'nodes': sorted(component), 'nonzero_allowed': not defects and not pinned,
                       'pinned': pinned, 'cycle_defects': [list(map(str, d)) for d in defects],
                       'relative_weights': {n: str(assigned[n]) for n in sorted(component)}})
    return result


def abstract_coefficient_controls():
    nodes = ['K0', 'K1', 'F0', 'F1']
    edges = [('K0', 'F0', 2), ('K0', 'F1', 3), ('K1', 'F0', 4), ('K1', 'F1', 6)]
    flat = coefficient_components(nodes, edges)
    check('flat_ratio_cycle_has_nonzero_profile', flat[0]['nonzero_allowed'])
    bad = coefficient_components(nodes, edges[:-1]+[('K1', 'F1', 7)])
    check('nonunit_ratio_cycle_forces_entire_component_zero', not bad[0]['nonzero_allowed'] and bool(bad[0]['cycle_defects']))
    pinned = coefficient_components(nodes, edges, ['F1'])
    check('one_sided_pin_propagates_through_component', not pinned[0]['nonzero_allowed'] and pinned[0]['pinned'] == ['F1'])
    separate = coefficient_components(nodes+['K2','F2'], edges+[('K2','F2',2)], ['F1'])
    check('unrelated_component_survives_a_pin', [r['nonzero_allowed'] for r in separate] == [False, True])
    same_rule = coefficient_components(['K0','F0','K1','F1'],
        [('K0','F0',2), ('K1','F1',3), ('K0','K1',1), ('F0','F1',1)])
    check('same_rule_on_fresh_pairs_requires_same_ratio', not same_rule[0]['nonzero_allowed'])
    # Every finite chain has a positive small-amplitude solution, but weights
    # grow as 2^n. The infinite obstruction is proved in the report, not by
    # pretending this finite control reaches infinity.
    nodes = [k+str(n) for n in range(12) for k in ('K','F')]
    edges = [('K'+str(n),'F'+str(n),2) for n in range(12)]
    edges += [('F'+str(n),'K'+str(n+1),1) for n in range(11)]
    chain = coefficient_components(nodes, edges)[0]
    check('finite_flat_chain_can_hide_unbounded_relative_scales', chain['nonzero_allowed']
          and Q(chain['relative_weights']['K11']) == 2**11)
    return {'flat': flat, 'nonflat': bad, 'pinned': pinned,
            'same_rule_mismatch': same_rule, 'finite_chain_max_weight': max(map(Q, chain['relative_weights'].values())).__str__(),
            'scope': 'abstract normal-form coefficient systems; not claimed native scalar growth realizations'}


def native_ratio_counterexample():
    state, data = old.BASE, old.INITIAL
    sc = old.pick(state, 'S', ('C',)); row = old.row(state, data)
    xx, dx = old.step(state, sc), row[sc][1]; after = old.row(xx, dx)
    ki, fusion = [old.pick(state, k, ('A','B')) for k in ('Ki','F')]
    ratios = [row[ki][0]/row[fusion][0], after[ki][0]/after[fusion][0]]
    squares = {}
    for a in (ki, fusion):
        xa, da = old.step(state, a), row[a][1]
        forward = row[a][0]*old.row(xa, da)[sc][0]
        reverse = row[sc][0]*after[a][0]
        assert forward == reverse > 0
        squares[a[0]] = str(forward)
    graph = coefficient_components(['K','F'], [('K','F',r) for r in ratios])
    check('native_both_supported_is_not_enough', ratios[0] != ratios[1] and not graph[0]['nonzero_allowed'])
    check('native_counterexample_has_positive_scalar_squares', len(squares) == 2)
    return {'before_S_C_ratio': str(ratios[0]), 'after_S_C_ratio': str(ratios[1]),
            'positive_native_square_masses': squares, 'coefficient_graph': graph,
            'scope': 'existing unmatched central scalar law, not the repaired side-rejoin law'}


def overlapping_row_control():
    # Three actual incomparable live owners; all three competing pairs are
    # allowed by the native menu. This is a row control, not an all-depth law.
    state = ((0,0,0), (('A',0),('B',1),('C',2)))
    actions = cp.menu(state)
    w = {a: Q(1,12) if a[0] in ('T','S') else Q(1,9) if a[0]=='Ki' else Q(1,18) for a in actions}
    assert len(actions) == 12 and sum(w.values()) == 1
    for qs in product(range(9), repeat=3):
        live = dict(zip(('A','B','C'), qs)); effects = {}
        for a, s in w.items():
            q = tuple(live[n] for n in a[1])
            effects[a] = s*cp.profile(a[0],q,a[0] in ('Ki','F'))
        assert sum(effects.values()) == 1 and min(effects.values()) > 0
    a, b = cp.pick(state,'Ki',('A','B')), cp.pick(state,'Ki',('B','C'))
    check('overlapping_competitors_normalize_all_729_inputs', bool(set(a[1]) & set(b[1])))
    check('overlap_is_not_a_licensed_disjoint_square', b not in cp.menu(cp.step(state,a)))
    return {'native_candidates':len(actions), 'full_input_rows':729,
            'simultaneously_balanced_pair_profiles':3,
            'scope':'one full-input native row only; no new central law asserted'}


def components(adj):
    """Tarjan SCCs, including every vertex in a finite support graph."""
    index = {}; low = {}; stack = []; onstack = set(); out = []
    def visit(v):
        index[v] = low[v] = len(index); stack.append(v); onstack.add(v)
        for w in adj[v]:
            if w not in index:
                visit(w); low[v] = min(low[v],low[w])
            elif w in onstack:
                low[v] = min(low[v],index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w=stack.pop(); onstack.remove(w); comp.append(w)
                if w==v: break
            out.append(set(comp))
    for v in adj:
        if v not in index: visit(v)
    return out


def recurrent_audit(adj, active):
    closed = [c for c in components(adj) if all(w in c for v in c for w in adj[v])]
    return [{'size':len(c), 'active_internal_edges':sum(u in c and v in c for u,v in active),
             'vertices':sorted(c)} for c in closed]


def actual_support_audit():
    law = cp.scalar.Law(); root=(cp.scalar.BASE,cp.scalar.INITIAL)
    ids={cp.scalar.interface_key(*root):0}; todo=deque([root]); adj={}; active=[]; phases={}; counts=Counter()
    while todo:
        state,data=todo.popleft(); u=ids[cp.scalar.interface_key(state,data)]; phases[u]=data[0]
        row=law.row(state,data); adj[u]=[]
        for a,(p,nd) in row.items():
            ns=cp.step(state,a); key=cp.scalar.interface_key(ns,nd)
            if key not in ids:
                ids[key]=len(ids); todo.append((ns,nd))
            v=ids[key]; adj[u].append(v); counts['positive_action_edges']+=1
            if cp.protected(a): active.append((u,v))
    closed=recurrent_audit(adj,active)
    check('same_369_native_interface_vertices', len(ids)==369)
    check('all_closed_support_classes_lack_active_pair_choices', bool(closed) and all(c['active_internal_edges']==0 for c in closed))
    check('active_edges_leave_undecided_sector_permanently', all(phases[u]=='D' and phases[v]!='D' for u,v in active)
          and all(phases[v]!='D' for u in adj if phases[u]!='D' for v in adj[u]))
    for c in closed:
        c['phases']=sorted({phases[v] for v in c['vertices']}); del c['vertices']
    return {'vertices':len(ids), **dict(counts), 'active_action_edges':len(active), 'closed_classes':closed,
            'scope':'exact interface of existing law; no new quotient assumed for arbitrary laws'}


def recurrence_controls():
    live={0:[0,1],1:[0]}; active=[(0,1)]
    good=recurrent_audit(live,active)
    dead={0:[0,1],1:[1]}; bad=recurrent_audit(dead,[(0,1)])
    check('finite_closed_class_with_active_edge_passes_graph_test', all(x['active_internal_edges']>0 for x in good))
    check('one_active_exit_does_not_give_recurrence', any(x['active_internal_edges']==0 for x in bad))
    # Abstract countable-chain countercontrol. Infinite availability, summable
    # opportunity probabilities: total expectation <= 1/2, not recurrence.
    partial=sum((Q(1,2**(n+2)) for n in range(30)),Q(0))
    check('infinite_opportunities_can_have_summable_hazards', partial==Q(1,2)*(1-Q(1,2**30)))
    return {'finite_good':good,'finite_bad':bad,'countable_hazard_sum':'1/2',
            'scope':'abstract recurrence controls, not native process constructions'}


def main():
    cert=json.loads((HERE/'support_side_rejoin_cp_assembly.json').read_text())
    check('previous_CP_certificate_passes',cert['all_checks_pass'])
    check('previous_certificate_source_hashes_match', all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items()))
    coefficient=abstract_coefficient_controls()
    native=native_ratio_counterexample()
    overlap=overlapping_row_control()
    support=actual_support_audit()
    recurrence=recurrence_controls()
    sources=['support_pair_renewal_criterion.py','support_side_rejoin_cp_assembly.json',
             'support_side_rejoin_cp_assembly.py','support_joint_release_resolvent.py',
             'joint_instrument_normal_form.md','native_boundary_composition_theorem.md']
    result={'status':'conditional compatibility classification and finite-interface recurrence criterion; no renewed native law constructed',
            'all_checks_pass':all(checks.values()),'checks':checks,
            'coefficient_controls':coefficient,'native_ratio_counterexample':native,
            'overlapping_pair_row':overlap,'current_support':support,'recurrence_controls':recurrence,
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
            'limits':['pure centered pair-selection sector on full local input domain',
                      'fixed compatible native Kraus representatives supply sufficiency, not uniqueness',
                      'infinite profile graph needs bounded relative weights as well as no pins or cycle defects',
                      'finite recurrence theorem requires faithful finite interface and uniform strictly positive effects',
                      'fresh-pair rule identification is extra law data, not forced by spectator covariance',
                      'repeated opportunities do not prove new information or phase-sensitive geometry',
                      'no new support, parameters, state, observer rule or QG claim adopted']}
    assert result['all_checks_pass']
    (HERE/'support_pair_renewal_criterion.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
