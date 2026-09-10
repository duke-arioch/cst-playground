"""Sixth-grade positivity over the fifth-grade freedom of a fixed repaired H4."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sys
from functools import lru_cache
from collections import Counter

import support_frontier_reserved_slack_gate as reserved
budget, alg, prev, graph = reserved.budget, reserved.alg, reserved.prev, reserved.graph
HERE=Path(__file__).resolve().parent


def setup():
    data=budget.setup()
    source=HERE/'support_frontier_backward_compatibility_gate.json'
    raw=source.read_bytes(); saved=json.loads(raw)
    assert saved['source_sha256']==hashlib.sha256(data['raw']).hexdigest()
    h=dict(data['h']); h.update(zip(data['fourth'],map(Q,saved['candidate']['fourth_H'])))
    states,edges,levels=graph.build(data['base'],depth=6)
    assert levels[:6]==data['levels']
    t5,i5,l5=prev.ratio_graph(states,edges,levels,5,data['size'])
    c5,s5,parts5,bad5=prev.scales_for(t5,l5,h)
    assert not bad5
    hm={x:(s5[i],((c5[i],1),)) for i,x in enumerate(t5)}
    t6,i6,l6=prev.ratio_graph(states,edges,levels,6,data['size'])
    c6,s6,parts6,bad6=alg.symbolic_scales(t6,l6,hm)
    assert not bad6
    rows=[]
    for p in levels[4]:
        row=defaultdict(Q); row[-1]=-h[p]
        for _,x in edges[p]:
            row[c5[i5[x]]]+=s5[i5[x]]
        rows.append(dict(row))
    reducers,echelon,provenance=alg.affine_reducers(rows)
    return locals()


def normalized_sum(d,pi,component):
    row=defaultdict(Q); parent=d['t5'][pi]
    for _,x in d['edges'][parent]:
        if d['c6'][d['i6'][x]]==component:
            c,exp=alg.div(d['s6'][d['i6'][x]],d['hm'][parent])
            row[exp]+=c
    return alg.clean(row)


def fast_reducer(reducers):
    replacements=dict(reducers)
    @lru_cache(None)
    def variable(j):
        if j not in replacements:
            return {((j,1),):Q(1)}
        return reduce(replacements[j])
    @lru_cache(None)
    def term(exp):
        p={():Q(1)}
        for j,power in exp:
            assert power>=0
            for _ in range(power):
                p=alg.multiply_polynomial(p,variable(j))
        return p
    def reduce(p):
        out=defaultdict(Q)
        for exp,c in p.items():
            for e,v in term(exp).items():
                out[e]+=c*v
        return alg.clean(out)
    return reduce


def census(d):
    reduce=fast_reducer(d['reducers'])
    incidence=defaultdict(set)
    parent_components=[]
    for pi,p in enumerate(d['t5']):
        cs={d['c6'][d['i6'][x]] for _,x in d['edges'][p]}
        parent_components.append(cs)
        for ci in cs:
            incidence[ci].add(pi)
    private_parents={next(iter(ps)) for ps in incidence.values() if len(ps)==1}
    core=[pi for pi in range(len(d['t5'])) if pi not in private_parents]
    fixed={}; core_proofs=[]
    for pi in core:
        assert len(parent_components[pi])==1
        ci=next(iter(parent_components[pi]))
        norm=normalized_sum(d,pi,ci)
        if ci not in fixed:
            numerator,denominator=alg.clear_denominator(norm)
            reduced=reduce(numerator)
            fixed[ci]=(reduced,denominator,pi,norm)
            print('FIXED CORE',ci,pi,reduced,denominator,flush=True)
        core_numerator,den,_,_=fixed[ci]
        difference=defaultdict(Q,{alg.add_exp(exp,den):v for exp,v in norm.items()})
        for exp,v in core_numerator.items():
            difference[exp]-=v
        numerator,mult=alg.clear_denominator(alg.clean(difference))
        assert not reduce(numerator),('core clash',pi)
        proof=alg.linear_certificate(numerator,d['reducers'],d['echelon'],d['provenance'],d['rows'])
        core_proofs.append({'parent':pi,'component':ci,'clearing_monomial':mult,'row_identity':proof})
    records=[]; stats=Counter()
    for pi,cs in enumerate(parent_components):
        if pi not in private_parents or not cs.intersection(fixed):
            continue
        involved=sorted(cs.intersection(fixed))
        product={():Q(1)}
        for ci in involved:
            product=alg.multiply_polynomial(product,fixed[ci][0])
        slack=defaultdict(Q,product)
        for ci in involved:
            _,den,_,_=fixed[ci]
            other={():Q(1)}
            for cj in involved:
                if cj!=ci:
                    other=alg.multiply_polynomial(other,fixed[cj][0])
            for exp,v in normalized_sum(d,pi,ci).items():
                for e,c in other.items():
                    slack[alg.add_exp(alg.add_exp(exp,den),e)]-=v*c
        numerator,denominator=alg.clear_denominator(alg.clean(slack))
        reduced=reduce(numerator)
        degree=max((sum(v for _,v in e) for e in reduced),default=0)
        stats[degree]+=1
        records.append({'parent':pi,'denominator':denominator,
                        'core_denominator_factors':involved,
                        'polynomial':[[str(v),exp] for exp,v in reduced.items()]})
    print('BUDGET DEGREES',dict(stats),'CORE',len(core),'AFFECTED',len(records),flush=True)
    return {'core_rows':len(core),'fixed_components':len(fixed),'core_proofs':core_proofs,
            'budget_degree_counts':dict(stats),'budgets':records,
            'fixed_normalizers':{str(ci):{'numerator':[[str(c),e] for e,c in v[0].items()],
                                        'denominator':v[1],'parent':v[2]} for ci,v in fixed.items()}}


def construct(d,report):
    """Solve the common-shared-amplitude line exactly before using a general search."""
    first=dict(zip(d['t5'],map(Q,d['saved']['candidate_continuation_test']['fifth_H'])))
    second,second_report=reserved.extend(d['states'],d['edges'],d['levels'],5,d['data']['size'],d['h'],Q(1,4))
    assert second is not None
    def coordinates(h5):
        y=[None]*len(d['parts5'])
        for i,x in enumerate(d['t5']):
            value=h5[x]/d['s5'][i]; ci=d['c5'][i]
            assert y[ci] is None or y[ci]==value
            y[ci]=value
        return y
    y0,y1=coordinates(first),coordinates(second)
    delta=[b-a for a,b in zip(y0,y1)]
    constraints=[]
    for ci,(a,b) in enumerate(zip(y0,delta)):
        constraints.append((f'positive_coordinate_{ci}',{0:a,1:b}))
    for rec in report['budgets']:
        uni=defaultdict(Q)
        for c,exp in rec['polynomial']:
            term={0:Q(c)}
            for j,power in exp:
                for _ in range(power):
                    result=defaultdict(Q)
                    for degree,v in term.items():
                        result[degree]+=v*y0[j]; result[degree+1]+=v*delta[j]
                    term=alg.clean(result)
            for degree,v in term.items():
                uni[degree]+=v
        uni=alg.clean(uni)
        if any(k>1 for k in uni):
            return {'status':'nonlinear_line_constraints','parent':rec['parent'],'degree':max(uni)}
        constraints.append((f"budget_parent_{rec['parent']}",uni))
    lo,hi=Q(0),Q(2); lower,upper='reserve_half','reserve_zero'
    for name,p in constraints:
        a,b=p.get(0,Q(0)),p.get(1,Q(0))
        if b>0 and -a/b>lo:
            lo,lower=-a/b,name
        elif b<0 and -a/b<hi:
            hi,upper=-a/b,name
        elif not b and a<=0:
            return {'status':'line_infeasible','constant_constraint':name,'constant':str(a)}
    summary={'parameter_definition':'H5(lambda) = H5(reserve=1/2) + lambda*(H5(reserve=1/4)-H5(reserve=1/2))',
             'strict_interval':[str(lo),str(hi)],'lower_constraint':lower,'upper_constraint':upper,
             'constraint_count':len(constraints)}
    if lo>=hi:
        return dict(summary,status='line_infeasible')
    lam=(lo+hi)/2
    assert all(p.get(0,Q(0))+p.get(1,Q(0))*lam>0 for _,p in constraints)
    y=[a+lam*b for a,b in zip(y0,delta)]
    assert all(sum(c*(Q(1) if j==-1 else y[j]) for j,c in row.items())==0 for row in d['rows'])
    h5={x:d['s5'][i]*y[d['c5'][i]] for i,x in enumerate(d['t5'])}
    h=dict(d['h']);h.update(h5)
    assert min(h.values())>0
    assert all(h[p]==sum(h[x] for _,x in d['edges'][p]) for level in d['levels'][:5] for p in level)
    assert all(h[d['t5'][v]]*h[xa]==h[d['t5'][u]]*h[xb] for u,v,xa,xb in d['l5'])
    h6,sixth=reserved.extend(d['states'],d['edges'],d['levels'],6,d['data']['size'],h)
    print('LINE INTERVAL',summary,'CHOSEN',lam,'SIXTH',sixth,flush=True)
    summary.update(status='positive_sixth_extension' if h6 is not None else 'candidate_failed',
                   chosen_lambda=str(lam),equivalent_fifth_reserve=str(Q(1,2)-lam/4),
                   fifth_H=[str(h5[x]) for x in d['t5']],minimum_fifth_H=str(min(h5.values())),sixth=sixth)
    if h6 is not None:
        summary['sixth_H']=[str(h6[x]) for x in d['t6']]
    return summary


def pack(p):
    return [[str(c),exp] for exp,c in p.items()]


def unpack(p):
    return {tuple(tuple(t) for t in exp):Q(c) for c,exp in p}


def obstruction(d,report):
    """A constant negative budget excludes the entire positive fifth family."""
    negative=[r for r in report['budgets'] if set(unpack(r['polynomial']))=={()}
              and unpack(r['polynomial'])[()]<0]
    assert negative
    rec=min(negative,key=lambda r:r['parent']); pi=rec['parent']
    assert not rec['denominator'] and len(rec['core_denominator_factors'])==1
    ci=rec['core_denominator_factors'][0]
    fixed=report['fixed_normalizers'][str(ci)]
    constant=unpack(fixed['numerator'])[()]
    assert unpack(fixed['numerator'])=={():constant} and constant>0
    den=tuple(tuple(t) for t in fixed['denominator'])
    core=fixed['parent']
    e=normalized_sum(d,core,ci); local=normalized_sum(d,pi,ci)
    core_poly={alg.add_exp(exp,den):v for exp,v in e.items()}
    assert all(all(power>=0 for _,power in exp) for exp in core_poly)
    budget_poly=defaultdict(Q,{():constant})
    for exp,v in local.items():
        budget_poly[alg.add_exp(exp,den)]-=v
    budget_poly=alg.clean(budget_poly)
    negative_constant=unpack(rec['polynomial'])[()]
    identities=[]
    for name,poly,remainder in [('core',core_poly,constant),('budget',budget_poly,negative_constant)]:
        residual=defaultdict(Q,poly);residual[()]-=remainder
        proof=alg.linear_certificate(alg.clean(residual),d['reducers'],d['echelon'],d['provenance'],d['rows'])
        identities.append({'name':name,'polynomial':pack(poly),'constant':str(remainder),'row_multipliers':proof})
    mass=1-negative_constant/constant
    result={'parent':pi,'core_parent':core,'component':ci,'positive_monomial':den,
            'core_constant':str(constant),'budget_constant':str(negative_constant),
            'universal_forced_probability_mass':str(mass),
            'universal_remaining_probability_mass':str(1-mass),
            'identities':identities,'negative_constant_rows':[r['parent'] for r in negative],
            'distinct_negative_constants':sorted({str(unpack(r['polynomial'])[()]) for r in negative}),
            'fifth_ratio_components':len(d['parts5']),'fifth_normalization_rank':len(d['reducers']),
            'fifth_positive_affine_dimension':len(d['parts5'])-len(d['reducers']),
            'all_positive_fifth_boundaries_over_repaired_fourth_excluded':True,
            'parent_marks':d['states'][d['t5'][pi]][1],
            'parent_live_entries':d['states'][d['t5'][pi]][0][1]}
    print('UNIVERSAL OBSTRUCTION',pi,'FORCED MASS',mass,'NEGATIVE ROWS',len(negative),
          'IDENTITY ROW COUNTS',[len(i['row_multipliers']) for i in identities],flush=True)
    return result


def verify(d,out):
    proof=out['obstruction']
    # Reconstruct identities directly from original equations, without reducers.
    for identity in proof['identities']:
        reconstructed=defaultdict(Q,{():Q(identity['constant'])})
        for row_index,c in identity['row_multipliers'].items():
            for j,v in d['rows'][int(row_index)].items():
                reconstructed[() if j==-1 else ((j,1),)]+=Q(c)*v
        assert alg.clean(reconstructed)==unpack(identity['polynomial'])
    ci,pi,core=proof['component'],proof['parent'],proof['core_parent']
    den=tuple(tuple(t) for t in proof['positive_monomial'])
    c=Q(proof['core_constant'])
    core_poly={alg.add_exp(exp,den):v for exp,v in normalized_sum(d,core,ci).items()}
    budget_poly=defaultdict(Q,{():c})
    for exp,v in normalized_sum(d,pi,ci).items():
        budget_poly[alg.add_exp(exp,den)]-=v
    assert core_poly==unpack(proof['identities'][0]['polynomial'])
    assert alg.clean(budget_poly)==unpack(proof['identities'][1]['polynomial'])
    # Replay each of the 440 stored core identities independently as well.
    for record in out['census']['core_proofs']:
        fixed=out['census']['fixed_normalizers'][str(record['component'])]
        denom=tuple(tuple(t) for t in fixed['denominator'])
        p=defaultdict(Q,{alg.add_exp(exp,denom):v
                         for exp,v in normalized_sum(d,record['parent'],record['component']).items()})
        for exp,v in unpack(fixed['numerator']).items():
            p[exp]-=v
        p,mult=alg.clear_denominator(alg.clean(p))
        assert mult==tuple(tuple(t) for t in record['clearing_monomial'])
        reconstructed=defaultdict(Q)
        for row_index,c0 in record['row_identity'].items():
            for j,v in d['rows'][int(row_index)].items():
                reconstructed[() if j==-1 else ((j,1),)]+=Q(c0)*v
        assert alg.clean(reconstructed)==p
    first=dict(zip(d['t5'],map(Q,d['saved']['candidate_continuation_test']['fifth_H'])))
    alternate,report=reserved.extend(d['states'],d['edges'],d['levels'],5,d['data']['size'],d['h'],Q(1,4))
    assert alternate is not None and alternate!=first
    controls=[]
    for label,h5 in [('saved_reserve_half',first),('independent_reserve_quarter',alternate)]:
        h=dict(d['h']);h.update(h5)
        assert min(h.values())>0
        assert all(h[p]==sum(h[x] for _,x in d['edges'][p]) for level in d['levels'][:5] for p in level)
        # A spectator square needs two births; grade one has none. The shared
        # ratio_graph API starts at grade two (grade-2 indexes its source level).
        for grade in range(2,6):
            terminal,_,links=prev.ratio_graph(d['states'],d['edges'],d['levels'],grade,d['data']['size'])
            assert all(h[terminal[v]]*h[xa]==h[terminal[u]]*h[xb] for u,v,xa,xb in links)
        comp,scales,_,conflicts=prev.scales_for(d['t6'],d['l6'],h)
        assert not conflicts and comp==d['c6']
        assert {comp[d['i6'][x]] for _,x in d['edges'][d['t5'][core]]}=={ci}
        amplitude=h[d['t5'][core]]/sum(scales[d['i6'][x]] for _,x in d['edges'][d['t5'][core]])
        demand=amplitude*sum(scales[d['i6'][x]] for _,x in d['edges'][d['t5'][pi]] if comp[d['i6'][x]]==ci)
        mass=demand/h[d['t5'][pi]]
        assert mass==Q(proof['universal_forced_probability_mass'])>1
        controls.append({'label':label,'minimum_H5':str(min(h5.values())),
                         'forced_probability_mass':str(mass),'all_previous_rows_and_ratios_exact':True})
        print('INDEPENDENT NUMERIC CONTROL',label,mass,flush=True)
    return {'row_identities_directly_reconstructed':True,'all_440_core_identities_reconstructed':True,
            'witness_polynomials_rebuilt_from_graph':True,'numeric_controls':controls,
            'no_optimizer_used':True,'source_unchanged':d['source'].read_bytes()==d['raw'],
            'earlier_source_unchanged':d['data']['source'].read_bytes()==d['data']['raw']}


def main():
    d=setup()
    destination=HERE/'support_frontier_sixth_budget_freedom_gate.json'
    if '--certify' in sys.argv or '--verify' in sys.argv:
        out=json.loads(destination.read_bytes())
        assert out['source_sha256']==hashlib.sha256(d['raw']).hexdigest()
        if '--certify' in sys.argv:
            out['obstruction']=obstruction(d,out['census'])
        out['verification']=verify(d,out)
        out['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        out['fifth_index_sha256']=hashlib.sha256(repr(d['t5']).encode()).hexdigest()
        out['sixth_index_sha256']=hashlib.sha256(repr(d['t6']).encode()).hexdigest()
        destination.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        print('VERIFIED',out['verification'],flush=True)
        return
    if '--construct' in sys.argv:
        out=json.loads(destination.read_bytes())
        assert out['source_sha256']==hashlib.sha256(d['raw']).hexdigest()
        out['construction']=construct(d,out['census'])
        destination.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        print('CONSTRUCTION',out['construction']['status'],flush=True)
        return
    w=d['saved']['candidate_continuation_test']['sixth']['witness']
    core=w['fixed_component_demands'][0]['core_parent_index']
    component=w['fixed_component_demands'][0]['component']
    e=normalized_sum(d,core,component)
    numerator,denominator=alg.clear_denominator(e)
    print('CORE NORMALIZATION',core,'denominator',denominator,'reduced',alg.reduce_polynomial(numerator,d['reducers']),flush=True)
    local=normalized_sum(d,w['parent_index'],component)
    diff=defaultdict(Q,e)
    for exp,c in local.items():
        diff[exp]-=c
    num,den=alg.clear_denominator(alg.clean(diff))
    reduced=alg.reduce_polynomial(num,d['reducers'])
    print('WORST ROW',w['parent_index'],'denominator',den,'reduced',reduced,flush=True)
    out={'source_sha256':hashlib.sha256(d['raw']).hexdigest(), 'parent':w['parent_index'],
         'denominator':den,'reduced_budget':[[str(c),exp] for exp,c in reduced.items()]}
    out['census']=census(d)
    destination.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
