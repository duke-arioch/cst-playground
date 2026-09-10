"""Full seventh core compilation in H5 coordinates, no seventh endpoints."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json
import support_frontier_next_overlap_gate as gate
import support_frontier_load_transfer_gate as transfer

alg = gate.budget.alg
HERE = Path(__file__).resolve().parent


def normalized(poly):
    poly = alg.clean(poly)
    if not poly:
        return ()
    variables = {j for exp in poly for j,v in exp}
    shift = tuple((j,-min(dict(exp).get(j,0) for exp in poly)) for j in sorted(variables))
    shift = tuple((j,v) for j,v in shift if v)
    out = {alg.add_exp(exp,shift):c for exp,c in poly.items()}
    lead = out[min(out)]
    return tuple((exp,c/lead) for exp,c in sorted(out.items()))


def pack(row):
    return [[j,str(c)] for j,c in sorted(row.items()) if c]


def main():
    data = gate.budget.setup()
    states,edges,levels = gate.graph.build(data['base'],depth=6)
    source = HERE/'support_frontier_joint_earlier_gate.json'
    raw = source.read_bytes()
    saved = json.loads(raw)
    seedpath = HERE/'support_frontier_targeted_next_repair_gate.json'
    seedraw = seedpath.read_bytes()
    seed = json.loads(seedraw)
    assert seed['source_sha256'] == hashlib.sha256(raw).hexdigest()
    h = dict(data['h'])
    for n,field in [(4,'fourth_H'),(5,'fifth_H'),(6,'sixth_H')]:
        h.update(zip(levels[n],map(Q,saved['candidate_test'][field])))
    size = data['size']
    links = {n:gate.ratios.ratio_graph(states,edges,levels,n,size)[2] for n in range(2,7)}
    gate.cube.overlap.passport.verify(h,edges,levels,links,6)
    seedh = dict(h)
    seedh.update(zip(levels[5],map(Q,seed['repaired_fifth_H'])))
    gate.cube.overlap.passport.verify(seedh,edges,levels,links,5)
    children = {p:{a[:2]:x for a,x in row} for p,row in edges.items()}
    nodes = [x for x in levels[5] if len(states[x][0][1])>=2]
    ix = {x:i for i,x in enumerate(nodes)}
    pairs = set()
    triples = 0
    for x in levels[4]:
        actions = [a for a,y in edges[x]]
        independent = {(i,j) for i,j in combinations(range(len(actions)),2) if gate.prior.independent(actions[i],actions[j])}
        for ids in combinations(range(len(actions)),3):
            if not all(pair in independent for pair in combinations(ids,2)):
                continue
            triples += 1
            successors = [ix[children[x][actions[i][:2]]] for i in ids]
            pairs.update(tuple(sorted(pair)) for pair in combinations(successors,2))
    parts = gate.cube.overlap.components(len(nodes),pairs)
    c7 = {nodes[i]:j for j,part in enumerate(parts) for i in part}
    c5,s5,parts5,bad = gate.ratios.scales_for(levels[5],links[5],h)
    assert not bad
    hm = {x:(s5[i],((c5[i],1),)) for i,x in enumerate(levels[5])}
    c6,s6,parts6,bad = alg.symbolic_scales(levels[6],links[6],hm)
    assert not bad
    zseed = [seedh[levels[5][part[0]]]/s5[part[0]] for part in parts5]
    # Current scales checked both symbolically and at the targeted seed.
    cc,ss,_,bad = gate.ratios.scales_for(levels[6],links[6],seedh)
    assert not bad and cc == c6
    assert all(alg.evaluate(s,zseed)==v for s,v in zip(s6,ss))
    print('SYMBOLIC SIXTH SCALES EXACT',len(s6),flush=True)
    representatives = {}
    groups = defaultdict(lambda:defaultdict(int))
    conditions = {}
    records = []
    coefficients = {}
    for pi,p in enumerate(levels[6]):
        maxima = gate.graph.maxima(states[p][0],size)
        if len(maxima)<3:
            continue
        bases = [gate.deleted_key(p,(v,),states,size) for v in maxima]
        assert len({c7[x] for x in bases})==1
        future = c7[bases[0]]
        groups[future][c6[pi]] += 1
        d,vertices = gate.coeff(p,states,size,seedh)
        x,xa,xb,xab,xac = vertices
        first = alg.div(alg.mul((3*h[xa],()),s6[pi]),alg.mul(hm[xab],hm[xac]))
        second = alg.div(alg.mul((-h[x]/h[xb],()),s6[pi]),hm[xac])
        poly = defaultdict(Q)
        for coefficient,exp in (first,second):
            poly[exp] += coefficient
        poly = alg.clean(poly)
        assert alg.polynomial_value(poly,zseed)==d*ss[pi]
        coefficients[pi] = poly
        key = future,c6[pi]
        if key not in representatives:
            representatives[key] = pi
            records.append({'parent':pi,'future_component':future,'current_component':c6[pi],
                            'reference_parent':pi,'condition':None})
            continue
        reference = representatives[key]
        difference = defaultdict(Q,poly)
        for exp,c in coefficients[reference].items():
            difference[exp] -= c
        norm = normalized(difference)
        if norm and norm not in conditions:
            conditions[norm] = len(conditions)
        records.append({'parent':pi,'future_component':future,'current_component':c6[pi],
                        'reference_parent':reference,'condition':conditions.get(norm)})
    compiled = []
    degrees = Counter()
    for norm,index in conditions.items():
        degree = max(sum(power for j,power in exp) for exp,c in norm)
        degrees[degree] += 1
        assert all(power>=0 for exp,c in norm for j,power in exp)
        affine = None
        if degree<=1:
            affine = {-1 if not exp else exp[0][0]:c for exp,c in norm}
        compiled.append({'id':index,'total_degree':degree,
                         'polynomial':[[str(c),exp] for exp,c in norm],
                         'affine_row':pack(affine) if affine is not None else None,
                         'seed_residual':str(alg.polynomial_value(dict(norm),zseed))})
    group_summary = [{'future_component':c,'current_component_counts':dict(sorted(g.items())),
                      'core_rows':sum(g.values())} for c,g in sorted(groups.items())]
    one_per_group = all(len(g)==1 for g in groups.values())
    print('FULL CORE CENSUS',len(records),group_summary,'UNIQUE',len(compiled),'DEGREES',dict(degrees),flush=True)
    # Current H5 harmonic rows, exact in these same component coordinates.
    i5 = {x:i for i,x in enumerate(levels[5])}
    harmonic = []
    for p in levels[4]:
        row = defaultdict(Q,{-1:-h[p]})
        for a,x in edges[p]:
            row[c5[i5[x]]] += s5[i5[x]]
        assert sum((c*(Q(1) if j==-1 else zseed[j]) for j,c in row.items()),Q(0))==0
        harmonic.append(pack(row))
    # Existing sixth budgets are linear here: at most one forced component/row.
    layer = transfer.compile_layer(states,edges,levels,children,6,h,size)
    budgets = []
    for pi in layer['outside']:
        active = set(layer['forms'][pi]) & set(layer['loads'])
        assert len(active)<=1
        if not active:
            continue
        c = next(iter(active))
        ref = layer['representatives'][c]
        row = defaultdict(Q)
        for form,sign in [(layer['forms'][ref][c],1),(layer['forms'][pi][c],-1)]:
            for i,value in form.items():
                row[c5[i]] += sign*value*s5[i]
        row = alg.clean(row)
        margin = sum((value*zseed[j] for j,value in row.items()),Q(0))
        assert margin>0
        budgets.append({'parent':pi,'row':pack(row),'seed_margin':str(margin)})
    result = {'source_sha256':hashlib.sha256(raw).hexdigest(),'seed_sha256':hashlib.sha256(seedraw).hexdigest(),
              'overlap_graph':{'vertices':len(nodes),'edges':len(pairs),'triples':triples,'components':len(parts)},
              'full_seventh_core_census':{'rows':len(records),'groups':group_summary,
                 'one_current_coordinate_per_future_group':one_per_group,
                 'unique_nonzero_conditions':len(compiled),'degrees':dict(degrees),
                 'all_conditions_affine':all(r['affine_row'] is not None for r in compiled),
                 'targeted_seed_failed_unique_conditions':sum(Q(r['seed_residual'])!=0 for r in compiled)},
              'conditions':compiled,'core_records':records,'fifth_harmonic_rows':harmonic,
              'sixth_budget_rows':budgets,'fifth_component_seed':list(map(str,zseed)),
              'fifth_endpoint_components':c5,'fifth_endpoint_scales':list(map(str,s5)),
              'scope':{'complete_seventh_core_equality_compilation':one_per_group,
                       'seventh_budgets_not_compiled':True,'no_seventh_endpoints':True},
              'checks':{'all_source_equations_reverified':True,'symbolic_sixth_ratio_scales_all_exact':True,
                         'all_core_coefficient_formulas_match_at_seed':True,
                         'all_core_parents_examined':len(records)==sum(len(gate.graph.maxima(states[x][0],size))>=3 for x in levels[6]),
                         'all_current_budget_rows_positive_at_seed':True,
                         'sources_unchanged':raw==source.read_bytes() and seedraw==seedpath.read_bytes()},
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(result['checks'].values())
    (HERE/'support_frontier_joint_next_core_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('COMPILE COMPLETE',result['full_seventh_core_census'],flush=True)


if __name__=='__main__':
    main()
