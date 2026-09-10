"""Trace the sixth-grade normalization obstruction to free fourth-grade data."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sympy as sy

import support_frontier_reserved_slack_gate as reserved
budget, alg, prev, graph = reserved.budget, reserved.alg, reserved.prev, reserved.graph
HERE = Path(__file__).resolve().parent


def main():
    data = budget.setup()
    if '--verify' in __import__('sys').argv:
        verify_saved(data)
        return
    if '--test-candidate' in __import__('sys').argv:
        path = HERE/'support_frontier_backward_compatibility_gate.json'
        saved = json.loads(path.read_text(encoding='utf-8'))
        if '--both' in __import__('sys').argv:
            second = json.loads((HERE/'support_frontier_backward_compatibility_pair_b.json').read_text(encoding='utf-8'))
            assert second['source_sha256'] == saved['source_sha256'] == hashlib.sha256(data['raw']).hexdigest()
            assert second['fourth_reduction']['reduced_affine_numerator'] == [['5400',[[16,1]]],['-12150',[[203,1]]]]
            saved.setdefault('single_condition_candidate',saved['candidate'])
            saved.setdefault('single_condition_test',saved['candidate_continuation_test'])
            saved['second_trace'] = second
            saved['candidate'] = candidate_boundary(data,targets=(41,203))
        saved['candidate_continuation_test'] = test_candidate(data,saved['candidate'])
        saved['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        path.write_text(json.dumps(saved,indent=2)+'\n',encoding='utf-8')
        return
    if '--reduce-saved' in __import__('sys').argv:
        saved = json.loads((HERE/'support_frontier_backward_compatibility_gate.json').read_text(encoding='utf-8'))
        symbols = {j: sy.Symbol('z'+str(j), positive=True) for j in saved['fourth_variable_indices']}
        expression = sy.sympify(saved['remainder']['-1'], locals={str(v):v for v in symbols.values()})
        saved['fourth_reduction'] = reduce_fourth(expression, symbols, data)
        saved['candidate'] = candidate_boundary(data)
        (HERE/'support_frontier_backward_compatibility_gate.json').write_text(json.dumps(saved,indent=2)+'\n',encoding='utf-8')
        return
    states, edges, levels = graph.build(data['base'], depth=6)
    assert levels[:6] == data['levels']
    n4 = len(data['parts4'])
    t5, i5, l5 = prev.ratio_graph(states, edges, levels, 5, data['size'])
    c5, s5, parts5, bad5 = alg.symbolic_scales(t5, l5, data['hm'])
    assert not bad5
    hm5 = {x: alg.mul(s5[i], (Q(1), ((n4+c5[i], 1),))) for i,x in enumerate(t5)}
    t6, i6, l6 = prev.ratio_graph(states, edges, levels, 6, data['size'])
    c6, s6, parts6, bad6 = alg.symbolic_scales(t6, l6, hm5)
    print('JOINT SYMBOLIC LOOPS', len(bad6), flush=True)
    assert not bad6
    source = HERE/'support_frontier_reserved_slack_gate.json'
    old = json.loads(source.read_bytes())['symbolic_origin_audit']
    second_pair = '--pair-b' in __import__('sys').argv
    if second_pair:
        old['parents'] = [311,12908]
    norms = []
    for pi in old['parents']:
        row = defaultdict(Q)
        for _, x in edges[t5[pi]]:
            c, exponent = alg.div(s6[i6[x]], hm5[t5[pi]])
            row[exponent] += c
        norms.append(row)
    diff = defaultdict(Q, norms[0])
    for exp,c in norms[1].items():
        diff[exp] -= c
    numerator, denominator = alg.clear_denominator(alg.clean(diff))
    # Clear only fifth-coordinate denominators, leaving fourth-coordinate
    # Laurent coefficients. That preserves the linear-in-y elimination.
    yden = tuple((j,v) for j,v in denominator if j >= n4)
    numerator = {alg.add_exp(exp,yden): c for exp,c in alg.clean(diff).items()}
    def split_y(poly):
        out = defaultdict(lambda: defaultdict(Q))
        for exp,c in poly.items():
            ye = tuple((j-n4,v) for j,v in exp if j >= n4)
            assert not ye or (len(ye) == 1 and ye[0][1] == 1), ye
            ze = tuple((j,v) for j,v in exp if j < n4)
            out[-1 if not ye else ye[0][0]][ze] += c
        return {j: alg.clean(p) for j,p in out.items()}
    n = split_y(numerator)
    if second_pair:
        zold = [data['h'][data['fourth'][part[0]]]/data['s4'][part[0]] for part in data['parts4']]
        numeric_rows = []
        for p in levels[4]:
            row = defaultdict(Q); row[-1] = -data['h'][p]
            for _,x in edges[p]:
                row[c5[i5[x]]] += alg.evaluate(s5[i5[x]],zold)
            numeric_rows.append(dict(row))
        nr,ne,np = alg.affine_reducers(numeric_rows)
        numeric_n = {(() if j == -1 else ((j,1),)): alg.polynomial_value(p,zold) for j,p in n.items()}
        reduced_n = alg.reduce_polynomial(numeric_n,nr)
        assert set(reduced_n)=={()}
        nd = defaultdict(Q,numeric_n)
        for exp,c in reduced_n.items():
            nd[exp] -= c
        old['earlier_row_combination_for_numerator_minus_constant'] = alg.linear_certificate(alg.clean(nd),nr,ne,np,numeric_rows)
    row_indices = [int(i) for i in old['earlier_row_combination_for_numerator_minus_constant']]
    rows = {}
    for pi in row_indices:
        row = defaultdict(Q)
        for _,x in edges[levels[4][pi]]:
            c,exp = hm5[x]; row[exp] += c
        c,exp = data['hm'][levels[4][pi]]; row[exp] -= c
        rows[pi] = split_y(alg.clean(row))
    variables = sorted({j for row in [n]+list(rows.values()) for p in row.values() for exp in p for j,v in exp})
    symbols = {j: sy.Symbol('z'+str(j), positive=True) for j in variables}
    def expression(p):
        return sy.Add(*(sy.Rational(c)*sy.Mul(*(symbols[j]**v for j,v in exp)) for exp,c in p.items()))
    rows = {pi: {j: expression(p) for j,p in row.items()} for pi,row in rows.items()}
    remainder = {j: expression(p) for j,p in n.items()}
    coeffs = {}
    # Prefer a y column unique to one unprocessed normalization row. Such
    # a column yields a one-row elimination without a symbolic matrix inverse.
    remaining = dict(rows)
    while remaining:
        candidates = [(j,pi) for pi,row in remaining.items() for j in row if j != -1
                      and sum(j in r for r in remaining.values()) == 1]
        assert candidates, 'Selected row proof needs a more general symbolic elimination.'
        j,pi = min(candidates)
        row = remaining.pop(pi)
        coefficient = sy.cancel(remainder.get(j,sy.S.Zero)/row[j])
        coeffs[pi] = coefficient
        for k,v in row.items():
            remainder[k] = sy.cancel(remainder.get(k,sy.S.Zero)-coefficient*v)
        remainder = {k:v for k,v in remainder.items() if v != 0}
    print('fourth variables in certificate', variables, flush=True)
    print('remaining y terms', len(remainder), flush=True)
    assert set(remainder) == {-1}, 'No fifth-coordinate term may remain in the earlier-state condition.'
    factored = {k: sy.factor(v) for k,v in remainder.items()}
    for k,v in factored.items():
        print('REMAINDER', k, v, flush=True)
    out = {'source_sha256': hashlib.sha256(data['raw']).hexdigest(), 'fourth_variable_indices': variables,
           'parents': old['parents'],
           'joint_symbolic_loop_residuals': len(bad6), 'y_denominator': yden,
           'row_multipliers': {str(i): str(sy.factor_terms(v)) for i,v in coeffs.items()},
           'remainder': {str(i): str(v) for i,v in factored.items()},
           'fourth_reduction': reduce_fourth(factored[-1], symbols, data)}
    if not second_pair:
        candidate = candidate_boundary(data)
        out['candidate'] = candidate
        out['candidate_continuation_test'] = test_candidate(data,candidate,(states,edges,levels))
    name = 'support_frontier_backward_compatibility_pair_b.json' if second_pair else 'support_frontier_backward_compatibility_gate.json'
    (HERE/name).write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')


def reduce_fourth(expression, symbols, data):
    num, den = sy.fraction(expression)
    assert all(c>0 for c in sy.Poly(den,*symbols.values()).coeffs())
    # The scalar prefactor and z_0 are nonzero on the positive family.
    linear = sy.expand(num/symbols[0])
    polynomial = sy.Poly(linear, *symbols.values())
    assert polynomial.total_degree() == 1
    indices = list(symbols)
    native = {tuple((indices[k],v) for k,v in enumerate(exp) if v): Q(c)
              for exp,c in polynomial.terms()}
    reduced = alg.reduce_polynomial(native, data['reducers'])
    difference = defaultdict(Q,native)
    for exp,c in reduced.items():
        difference[exp] -= c
    proof = alg.linear_certificate(alg.clean(difference), data['reducers'], data['echelon'], data['provenance'], data['earlier_rows'])
    print('EARLIER REDUCED CONDITION', reduced, flush=True)
    return {'unreduced_affine_numerator': [[str(c),exp] for exp,c in native.items()],
            'reduced_affine_numerator': [[str(c),exp] for exp,c in reduced.items()],
            'earlier_row_combination': proof,
            'positive_denominator': str(den), 'nonzero_factor_removed': 'z0'}


def verify_saved(data):
    """Replay saved row certificates and numeric continuation independently
    of symbolic elimination and candidate construction; no optimizer used.
    """
    path = HERE/'support_frontier_backward_compatibility_gate.json'
    saved = json.loads(path.read_text(encoding='utf-8'))
    assert saved['source_sha256'] == hashlib.sha256(data['raw']).hexdigest()
    def unpack(p):
        return {tuple(tuple(a) for a in exp): Q(c) for c,exp in p}
    for trace in (saved,saved['second_trace']):
        proof = trace['fourth_reduction']
        native,reduced=unpack(proof['unreduced_affine_numerator']),unpack(proof['reduced_affine_numerator'])
        reconstructed=defaultdict(Q,reduced)
        for i,c in proof['earlier_row_combination'].items():
            for j,v in data['earlier_rows'][int(i)].items():
                reconstructed[() if j==-1 else ((j,1),)]+=Q(c)*v
        assert alg.clean(reconstructed)==native
        symbols={j:sy.Symbol('z'+str(j),positive=True) for j in trace['fourth_variable_indices']}
        den=sy.sympify(proof['positive_denominator'],locals={str(v):v for v in symbols.values()})
        assert all(c>0 for c in sy.Poly(den,*symbols.values()).coeffs())
    constraints = [{16:Q(4),41:Q(-9)},{16:Q(4),203:Q(-9)}]
    rank = len(alg.affine_reducers(data['earlier_rows']+constraints)[0])
    assert rank == 240
    h=dict(data['h']); h.update(zip(data['fourth'],map(Q,saved['candidate']['fourth_H'])))
    z=[h[data['fourth'][part[0]]]/data['s4'][part[0]] for part in data['parts4']]
    assert min(z)>0 and all(sum(c*z[j] for j,c in row.items())==0 for row in constraints)
    assert all(h[x]==alg.evaluate(data['hm'][x],z) for x in data['fourth'])
    states,edges,levels=graph.build(data['base'],depth=6)
    h.update(zip(levels[5],map(Q,saved['candidate_continuation_test']['fifth_H'])))
    assert min(h.values())>0
    assert all(h[x]==data['h'][x] for level in levels[:4] for x in level)
    assert all(h[p]==sum(h[x] for _,x in edges[p]) for level in levels[:5] for p in level)
    for grade in (4,5):
        terminal,index,links=prev.ratio_graph(states,edges,levels,grade,data['size'])
        assert all(h[terminal[v]]*h[xa]==h[terminal[u]]*h[xb] for u,v,xa,xb in links)
    _,report=reserved.extend(states,edges,levels,6,data['size'],h)
    assert json.loads(json.dumps(report))==saved['candidate_continuation_test']['sixth']
    checks={'two_fourth_row_certificates_reconstructed':True,'denominators_strictly_positive':True,
            'two_necessary_conditions_independent':rank==240,'positive_fourth_family_dimension':1110-rank,
            'grades_zero_through_three_unchanged':True,'all_earlier_rows_and_ratio_generators_exact':True,
            'all_440_sixth_core_rows_compatible':not report['core_clashes'],
            'sixth_ratio_generators_consistent':report['ratio_conflicts']==0,
            'remaining_148_budget_failures_reproduced':report['nonpositive_budget_rows']==148,
            'sixth_stage_not_promoted_to_positive_model':report['status']=='budget_failure'}
    saved['verification']=checks
    saved['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    path.write_text(json.dumps(saved,indent=2)+'\n',encoding='utf-8')
    print('SAVED CERTIFICATE VERIFICATION',checks,flush=True)


def candidate_boundary(data, targets=(41,)):
    zold = [data['h'][data['fourth'][part[0]]]/data['s4'][part[0]] for part in data['parts4']]
    z = list(zold)
    for j in targets:
        z[j] = Q(4,9)*z[16]
    incidence = defaultdict(list)
    for pi,row in enumerate(data['earlier_rows']):
        for j in row:
            if j >= 0:
                incidence[j].append(pi)
    affected = sorted({pi for j in targets for pi in incidence[j]})
    for pi in affected:
        row = data['earlier_rows'][pi]
        freed = sum(row.get(j,Q(0))*(zold[j]-z[j]) for j in targets)
        private = [j for j in row if j >= 0 and j not in (16,)+targets and len(incidence[j]) == 1]
        assert private
        old_private_mass = sum(row[j]*zold[j] for j in private)
        for j in private:
            z[j] += freed*zold[j]/old_private_mass
    assert min(z) > 0 and all(9*z[j] == 4*z[16] for j in targets)
    assert all(sum(c*(Q(1) if j == -1 else z[j]) for j,c in row.items()) == 0 for row in data['earlier_rows'])
    source = HERE/'support_frontier_positive_budget_gate.json'
    saved = json.loads(source.read_bytes())['full_affine_admissibility_census']
    values = [alg.polynomial_value({tuple(tuple(t) for t in exp): Q(c) for c,exp in p['coefficients']}, z) for p in saved['inequalities']]
    h = dict(data['h']); h.update({x: alg.evaluate(data['hm'][x],z) for x in data['fourth']})
    result = {'z16': str(z[16]), 'z41_before': str(zold[41]), 'z41_after': str(z[41]),
              'adjusted_coordinates': {str(j): {'before':str(zold[j]),'after':str(z[j])} for j in targets},
              'affected_grade3_rows': affected, 'changed_fourth_components': sum(a!=b for a,b in zip(z,zold)),
              'minimum_fourth_H': str(min(h[x] for x in data['fourth'])),
              'fifth_budget_inequalities_nonpositive': sum(v<=0 for v in values),
              'minimum_fifth_budget_numerator': str(min(values)),
              'fourth_H': [str(h[x]) for x in data['fourth']]}
    print('CANDIDATE BOUNDARY', {k:v for k,v in result.items() if k!='fourth_H'}, flush=True)
    return result


def test_candidate(data, candidate, graph6=None):
    h = dict(data['h']); h.update(zip(data['fourth'],map(Q,candidate['fourth_H'])))
    assert min(h.values()) > 0
    states,edges,levels = (graph.build(data['base'],depth=6) if graph6 is None else graph6)
    assert levels[:6] == data['levels']
    h5, report5 = reserved.extend(states,edges,levels,5,data['size'],h)
    assert h5 is not None
    h.update(h5)
    h6, report6 = reserved.extend(states,edges,levels,6,data['size'],h)
    print('REBUILT FIFTH', report5['status'], 'NEXT SIXTH', {k:v for k,v in report6.items() if k not in ('core_clashes','witness')},flush=True)
    print('NEW CLASH SAMPLE', report6.get('core_clashes',[])[:2],flush=True)
    t6,i6,l6=prev.ratio_graph(states,edges,levels,6,data['size'])
    comp,scales,_,bad=prev.scales_for(t6,l6,h)
    assert not bad
    pair = [311,12578]
    assert len({comp[i6[x]] for pi in pair for _,x in edges[levels[5][pi]]})==1
    demands=[h[levels[5][pi]]/sum(scales[i6[x]] for _,x in edges[levels[5][pi]]) for pi in pair]
    assert demands[0] == demands[1]
    print('TARGET PAIR FIXED EXACTLY',str(demands[0]),flush=True)
    result={'fifth':report5,'sixth':report6,'target_pair_demands':list(map(str,demands)),
            'target_pair_fixed':True,'fifth_H':[str(h5[x]) for x in levels[5]]}
    if h6 is not None:
        result['sixth_H']=[str(h6[x]) for x in levels[6]]
    return result


if __name__ == '__main__':
    main()
