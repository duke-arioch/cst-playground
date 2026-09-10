"""Joint earlier-state equality and budget gate at the fixed sixth horizon."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import sys
import sympy as sy
import support_frontier_sixth_budget_freedom_gate as freedom
budget,alg,prev,graph=freedom.budget,freedom.alg,freedom.prev,freedom.graph
HERE=Path(__file__).resolve().parent
DEST=HERE/'support_frontier_joint_earlier_gate.json'


def setup():
    data=budget.setup()
    states,edges,levels=graph.build(data['base'],depth=6)
    assert levels[:6]==data['levels']
    source=HERE/'support_frontier_sixth_budget_freedom_gate.json'
    raw=source.read_bytes(); old=json.loads(raw)
    repaired_source=HERE/'support_frontier_backward_compatibility_gate.json'
    repaired_raw=repaired_source.read_bytes(); repaired=json.loads(repaired_raw)
    assert old['source_sha256']==hashlib.sha256(repaired_raw).hexdigest()
    h4=dict(zip(data['fourth'],map(Q,repaired['candidate']['fourth_H'])))
    zpoint=[h4[data['fourth'][p[0]]]/data['s4'][p[0]] for p in data['parts4']]
    n4=len(data['parts4'])
    t5,i5,c5,s5=(data[k] for k in ('fifth','i5','c5','s5'))
    hm5={x:alg.mul(s5[i],(Q(1),((n4+c5[i],1),))) for i,x in enumerate(t5)}
    t6,i6,l6=prev.ratio_graph(states,edges,levels,6,data['size'])
    c6,s6,parts6,bad6=alg.symbolic_scales(t6,l6,hm5)
    assert not bad6
    numeric_rows=[]
    for p in data['fourth']:
        row=defaultdict(Q,{-1:-h4[p]})
        for _,x in edges[p]:
            row[c5[i5[x]]]+=alg.evaluate(s5[i5[x]],zpoint)
        numeric_rows.append(dict(row))
    nr,ne,np=alg.affine_reducers(numeric_rows)
    reduce_numeric=freedom.fast_reducer(nr)
    equality_rows=[{16:Q(4),41:Q(-9)},{16:Q(4),203:Q(-9)}]
    joint_rows=data['earlier_rows']+equality_rows
    jr,je,jp=alg.affine_reducers(joint_rows)
    return locals()


def split_y(poly,n4):
    out=defaultdict(lambda:defaultdict(Q))
    for exp,c in poly.items():
        ye=tuple((j-n4,v) for j,v in exp if j>=n4)
        assert not ye or (len(ye)==1 and ye[0][1]==1),ye
        ze=tuple((j,v) for j,v in exp if j<n4)
        out[-1 if not ye else ye[0][0]][ze]+=c
    return {j:alg.clean(p) for j,p in out.items()}


def normalized_difference(d,pi,core=311,ci=43):
    n4=d['n4']
    diff=defaultdict(Q)
    for parent,sign in [(core,Q(1)),(pi,Q(-1))]:
        for _,x in d['edges'][d['t5'][parent]]:
            if d['c6'][d['i6'][x]]!=ci:
                continue
            c,exp=alg.div(d['s6'][d['i6'][x]],d['hm5'][d['t5'][parent]])
            diff[exp]+=sign*c
    diff=alg.clean(diff)
    _,den=alg.clear_denominator(diff)
    yden=tuple((j,v) for j,v in den if j>=n4)
    numerator={alg.add_exp(exp,yden):c for exp,c in diff.items()}
    return numerator,yden


def trace(d,pi,equality=False,core=311,ci=43):
    n4=d['n4']
    numerator,yden=normalized_difference(d,pi,core,ci)
    n=split_y(numerator,n4)
    numeric={(() if j==-1 else ((j,1),)):alg.polynomial_value(p,d['zpoint']) for j,p in n.items()}
    reduced=d['reduce_numeric'](numeric)
    assert (set(reduced)<={()} if equality else set(reduced)=={()} and reduced[()]<0),(pi,reduced)
    residual=defaultdict(Q,numeric);residual[()]-=reduced.get((),Q(0))
    proof=alg.linear_certificate(alg.clean(residual),d['nr'],d['ne'],d['np'],d['numeric_rows'])
    rows={}
    for key in proof:
        row=defaultdict(Q); p=d['data']['fourth'][int(key)]
        for _,x in d['edges'][p]:
            c,exp=d['hm5'][x];row[exp]+=c
        c,exp=d['data']['hm'][p];row[exp]-=c
        rows[int(key)]=split_y(alg.clean(row),n4)
    variables=sorted({j for row in [n]+list(rows.values()) for p in row.values() for exp in p for j,_ in exp})
    symbols={j:sy.Symbol('z'+str(j),positive=True) for j in variables}
    def expr(poly):
        return sy.Add(*(sy.Rational(c)*sy.Mul(*(symbols[j]**v for j,v in exp)) for exp,c in poly.items()))
    rows={i:{j:expr(p) for j,p in row.items()} for i,row in rows.items()}
    original={j:expr(p) for j,p in n.items()}; remainder=dict(original)
    multipliers={}; remaining=dict(rows)
    while remaining:
        candidates=[(j,pi0) for pi0,row in remaining.items() for j in row if j!=-1
                    and sum(j in r for r in remaining.values())==1]
        assert candidates
        j,pi0=min(candidates);row=remaining.pop(pi0)
        coefficient=sy.cancel(remainder.get(j,sy.S.Zero)/row[j]);multipliers[pi0]=coefficient
        for k,v in row.items():
            remainder[k]=sy.cancel(remainder.get(k,sy.S.Zero)-coefficient*v)
        remainder={k:v for k,v in remainder.items() if v!=0}
    if set(remainder)-{-1}:
        print('CHECKING EARLIER IDENTITIES IN RESIDUAL COEFFICIENTS',pi,flush=True)
        reduce_z=freedom.fast_reducer(d['jr'])
        leftovers={}
        for j,value in remainder.items():
            if j==-1:continue
            numerator0,denominator0=sy.fraction(value)
            poly0=sy.Poly(numerator0,*symbols.values())
            native0={tuple((k,exp[i]) for i,k in enumerate(symbols) if exp[i]):Q(c) for exp,c in poly0.terms()}
            reduced0=reduce_z(native0)
            if reduced0:leftovers[j]=reduced0
        if leftovers:
            print('UNRESOLVED EARLIER COEFFICIENTS',pi,leftovers,flush=True)
        assert not leftovers,('residual fifth freedom',pi)
        # The coefficients vanish on the named earlier affine slice. Keep
        # their raw values for exact replay of this conditional identity.
        vanished={str(j):str(v) for j,v in remainder.items() if j!=-1}
        remainder={j:v for j,v in remainder.items() if j==-1}
    else:vanished={}
    remainder.setdefault(-1,sy.S.Zero)
    # Independently reconstruct every coefficient from the original rows.
    for j in set(original).union(*(set(row) for row in rows.values())):
        assert sy.cancel(original.get(j,0)-sum(multipliers[i]*row.get(j,0) for i,row in rows.items())
                         -(remainder[-1] if j==-1 else sy.sympify(vanished.get(str(j),'0'),locals={str(s):s for s in symbols.values()})))==0
    # The cancelled rational expression already suffices. Multivariate
    # factorization in dozens of z symbols is unnecessary for the sign proof.
    expression=remainder[-1]
    if expression==0:
        print('IDENTICAL CORE REQUIREMENT',pi,flush=True)
        return {'parent':pi,'core_parent':core,'component':ci,'y_denominator':yden,
                'fourth_variables':variables,'fifth_row_multipliers':{str(i):str(v) for i,v in multipliers.items()},
                'fifth_identity_reconstructed':True,'vanished_on_joint_slice':vanished,'remainder':'0','positive_denominator':'1',
                'positive_monomial_removed':[],'unreduced_affine_numerator':[],
                'earlier_reduced':[],'joint_reduced':[],'joint_row_multipliers':{}}
    num,denominator=sy.fraction(expression)
    assert all(c>0 for c in sy.Poly(denominator,*symbols.values()).coeffs())
    poly=sy.Poly(num,*symbols.values())
    common=[min(exp[k] for exp,c in poly.terms()) for k in range(len(symbols))]
    native={tuple((j,exp[k]-common[k]) for k,j in enumerate(symbols) if exp[k]!=common[k]):Q(c)
            for exp,c in poly.terms()}
    assert all(sum(v for _,v in exp)<=1 for exp in native),('nonaffine earlier condition',pi,expression)
    earlier=alg.reduce_polynomial(native,d['data']['reducers'])
    joint=alg.reduce_polynomial(native,d['jr'])
    residual=defaultdict(Q,native)
    for exp,c in joint.items():residual[exp]-=c
    joint_proof=alg.linear_certificate(alg.clean(residual),d['jr'],d['je'],d['jp'],d['joint_rows'])
    print('TRACED',pi,'rows',len(rows),'joint',joint,flush=True)
    return {'parent':pi,'core_parent':core,'component':ci,'y_denominator':yden,
            'fourth_variables':variables,'fifth_row_multipliers':{str(i):str(v) for i,v in multipliers.items()},
            'fifth_identity_reconstructed':True,'vanished_on_joint_slice':vanished,'remainder':str(expression),'positive_denominator':str(denominator),
            'positive_monomial_removed':[(j,p) for j,p in zip(symbols,common) if p],
            'unreduced_affine_numerator':freedom.pack(native),'earlier_reduced':freedom.pack(earlier),
            'joint_reduced':freedom.pack(joint),'joint_row_multipliers':joint_proof}


def earlier_line(d,a):
    """Equality-preserving diagnostic line, not a postulated state law."""
    data=d['data']; old=[data['h'][data['fourth'][p[0]]]/data['s4'][p[0]] for p in data['parts4']]
    z=list(old);z[16]=a*old[16];z[41]=z[203]=Q(4,9)*z[16]
    targets={16,41,203}
    if d.get('include_third_equality'):
        z[188]=z[16];targets.add(188)
    for j in d.get('equality_targets',[]):
        z[j]=z[16];targets.add(j)
    for j,ratio in d.get('equality_ratios',{}).items():
        z[j]=ratio*z[16];targets.add(j)
    incidence=defaultdict(list)
    for pi,row in enumerate(data['earlier_rows']):
        for j in row:
            if j>=0:incidence[j].append(pi)
    for pi in sorted({pi for j in targets for pi in incidence[j]}):
        row=data['earlier_rows'][pi]
        freed=sum(row.get(j,Q(0))*(old[j]-z[j]) for j in targets)
        private=[j for j in row if j>=0 and j not in targets and len(incidence[j])==1]
        assert private
        total=sum(row[j]*old[j] for j in private)
        for j in private:z[j]+=freed*old[j]/total
    assert all(sum(c*(Q(1) if j==-1 else z[j]) for j,c in row.items())==0 for row in d['joint_rows'])
    return z


def constraints(d,out):
    source=HERE/'support_frontier_positive_budget_gate.json'
    saved=json.loads(source.read_bytes())
    assert saved['source_sha256']==hashlib.sha256(d['data']['raw']).hexdigest()
    old=[('fifth_budget_'+str(r['id']),freedom.unpack(r['coefficients']))
         for r in saved['full_affine_admissibility_census']['inequalities']]
    new=[('sixth_parent_'+str(r['parent']),freedom.unpack(r['joint_reduced'])) for r in out['traces']]
    return old+new


def solve_line(d,out):
    z0,z1=earlier_line(d,Q(0)),earlier_line(d,Q(1))
    assert z1==d['zpoint']
    delta=[b-a for a,b in zip(z0,z1)]
    conditions=constraints(d,out)+[('positive_'+str(j),{((j,1),):Q(1)}) for j in range(d['n4'])]
    lo,hi=Q(0),Q(1);lower,upper='a>0','a<1'
    for name,p in conditions:
        intercept=alg.polynomial_value(p,z0)
        slope=alg.polynomial_value(p,z1)-intercept
        if slope>0 and -intercept/slope>lo:lo,lower=-intercept/slope,name
        elif slope<0 and -intercept/slope<hi:hi,upper=-intercept/slope,name
        elif slope==0 and intercept<=0:
            return {'status':'line_infeasible','constant_constraint':name,'value':str(intercept)}
    report={'strict_interval':[str(lo),str(hi)],'lower_constraint':lower,'upper_constraint':upper,
            'inequalities_checked':len(conditions),'parameter_definition':'z16=a/23760; z41=z203=(4/9)z16; freed mass redistributed proportionally among private components'}
    if d.get('include_third_equality'):report['additional_equality']='z188=z16'
    if d.get('equality_targets'):report['equality_targets']=d['equality_targets']
    if d.get('equality_ratios'):report['equality_ratios']={str(j):str(v) for j,v in d['equality_ratios'].items()}
    if lo>=hi:return dict(report,status='line_infeasible')
    a=(lo+hi)/2;z=[x+a*dx for x,dx in zip(z0,delta)]
    assert all(alg.polynomial_value(p,z)>0 for _,p in conditions)
    print('JOINT LINE FEASIBLE',report,'CHOSEN',a,flush=True)
    return dict(report,status='strictly_feasible_necessary_conditions',chosen_a=str(a),fourth_coordinates=list(map(str,z)))


def test_candidate(d,solution):
    z=list(map(Q,solution['fourth_coordinates']));h=dict(d['data']['h'])
    h.update({x:alg.evaluate(d['data']['hm'][x],z) for x in d['data']['fourth']})
    assert min(h.values())>0
    assert all(h[p]==sum(h[x] for _,x in d['edges'][p]) for level in d['levels'][:4] for p in level)
    h5,r5=freedom.reserved.extend(d['states'],d['edges'],d['levels'],5,d['data']['size'],h)
    assert h5 is not None
    h.update(h5)
    h6,r6=freedom.reserved.extend(d['states'],d['edges'],d['levels'],6,d['data']['size'],h)
    print('FULL SIXTH TEST',r6,flush=True)
    report={'fifth':r5,'sixth':r6,'fourth_H':[str(h[x]) for x in d['data']['fourth']],
            'fifth_H':[str(h5[x]) for x in d['t5']]}
    if h6 is not None:report['sixth_H']=[str(h6[x]) for x in d['t6']]
    return report


def verify(d,out):
    """Replay certificates against original symbolic equations, no optimization."""
    records=out['traces']+out.get('core_traces',[])+out.get('clash_traces',[])
    if 'additional_core_witness' in out:records=records+[out['additional_core_witness']]
    for record in records:
        symbols={j:sy.Symbol('z'+str(j),positive=True) for j in record['fourth_variables']}
        def expr(p):
            return sy.Add(*(sy.Rational(c)*sy.Mul(*(symbols[j]**v for j,v in exp)) for exp,c in p.items()))
        local={str(v):v for v in symbols.values()}
        expression=sy.sympify(record['remainder'],locals=local)
        denominator=sy.sympify(record['positive_denominator'],locals=local)
        assert (all(c>0 for c in sy.Poly(denominator,*symbols.values()).coeffs()) if symbols else denominator>0)
        native=freedom.unpack(record['unreduced_affine_numerator'])
        positive_monomial=sy.Mul(*(symbols[j]**power for j,power in record['positive_monomial_removed']))
        assert sy.cancel(expression-expr(native)*positive_monomial/denominator)==0
        # Direct reconstruction of the fourth-grade row identity, including
        # the two explicitly appended equality constraints.
        reconstructed=defaultdict(Q,freedom.unpack(record['joint_reduced']))
        for index,c in record['joint_row_multipliers'].items():
            for j,v in d['joint_rows'][int(index)].items():
                reconstructed[() if j==-1 else ((j,1),)]+=Q(c)*v
        assert alg.clean(reconstructed)==native
        numerator,yden=normalized_difference(d,record['parent'],record['core_parent'],record['component'])
        assert yden==tuple(tuple(v) for v in record['y_denominator'])
        original={j:expr(p) for j,p in split_y(numerator,d['n4']).items()}
        reconstruction=defaultdict(lambda:sy.S.Zero,{-1:expression})
        for j,value in record.get('vanished_on_joint_slice',{}).items():
            value=sy.sympify(value,locals=local)
            numerator0,_=sy.fraction(value)
            poly0=sy.Poly(numerator0,*symbols.values())
            native0={tuple((k,exp[i]) for i,k in enumerate(symbols) if exp[i]):Q(c) for exp,c in poly0.terms()}
            assert not freedom.fast_reducer(d['jr'])(native0)
            reconstruction[int(j)]+=value
        for index,coefficient in record['fifth_row_multipliers'].items():
            p=d['data']['fourth'][int(index)]; row=defaultdict(Q)
            for _,x in d['edges'][p]:
                c,exp=d['hm5'][x];row[exp]+=c
            c,exp=d['data']['hm'][p];row[exp]-=c
            coefficient=sy.sympify(coefficient,locals=local)
            for j,poly in split_y(alg.clean(row),d['n4']).items():
                reconstruction[j]+=coefficient*expr(poly)
        assert all(sy.cancel(original.get(j,0)-reconstruction.get(j,0))==0 for j in set(original)|set(reconstruction))
    print('ALL BACKWARD CERTIFICATES RECONSTRUCTED',flush=True)
    z=list(map(Q,out['joint_solution']['fourth_coordinates']))
    assert min(z)>0
    assert all(sum(c*(Q(1) if j==-1 else z[j]) for j,c in row.items())==0 for row in d['joint_rows'])
    assert all(alg.polynomial_value(p,z)>0 for _,p in constraints(d,out))
    assert earlier_line(d,Q(out['joint_solution']['chosen_a']))==z
    candidate=out['candidate_test'];h=dict(d['data']['h'])
    h.update(zip(d['data']['fourth'],map(Q,candidate['fourth_H'])))
    assert all(h[x]==alg.evaluate(d['data']['hm'][x],z) for x in d['data']['fourth'])
    h.update(zip(d['t5'],map(Q,candidate['fifth_H'])))
    if 'sixth_H' in candidate:h.update(zip(d['t6'],map(Q,candidate['sixth_H'])))
    depth=6 if 'sixth_H' in candidate else 5
    assert min(h.values())>0
    assert all(h[p]==sum(h[x] for _,x in d['edges'][p]) for level in d['levels'][:depth] for p in level)
    assert all(h[x]==d['data']['h'][x] for level in d['levels'][:4] for x in level)
    ratios=[]
    for grade in range(2,depth+1):
        terminal,_,links=prev.ratio_graph(d['states'],d['edges'],d['levels'],grade,d['data']['size'])
        assert all(h[terminal[v]]*h[xa]==h[terminal[u]]*h[xb] for u,v,xa,xb in links)
        ratios.append({'grade':grade,'generators':len(links)})
    if depth==5:
        _,r6=freedom.reserved.extend(d['states'],d['edges'],d['levels'],6,d['data']['size'],h)
        assert json.loads(json.dumps(r6))==candidate['sixth']
    result={'all_32_symbolic_fifth_row_identities_reconstructed':True,
            'all_32_fourth_row_identities_reconstructed':True,'positive_cleared_denominators':True,
            'all_joint_necessary_conditions_strict':True,'saved_grades_zero_through_three_unchanged':True,
            'all_harmonic_rows_and_spectator_ratios_exact_through_grade':depth,'ratio_counts':ratios,
            'minimum_H4':str(min(h[x] for x in d['data']['fourth'])),
            'minimum_H5':str(min(h[x] for x in d['t5'])),
            'backward_certificate_count':len(records),
            'third_equality_witness_reconstructed':'additional_core_witness' in out,
            'core_symbolic_census_complete':len(out.get('core_traces',[]))==440,
            'distinct_joint_affine_forms':len({tuple(sorted(freedom.unpack(r['joint_reduced']).items())) for r in out['traces']}),
            'sources_unchanged':d['source'].read_bytes()==d['raw'] and d['repaired_source'].read_bytes()==d['repaired_raw'] and d['data']['source'].read_bytes()==d['data']['raw']}
    if depth==6:result['minimum_H6']=str(min(h[x] for x in d['t6']))
    print('VERIFIED',result,flush=True)
    return result


def main():
    d=setup()
    if '--fifth-finish' in sys.argv:
        out=json.loads(DEST.read_bytes())
        z=list(map(Q,out['joint_solution']['fourth_coordinates']))
        h=dict(d['data']['h']);h.update(zip(d['data']['fourth'],map(Q,out['candidate_test']['fourth_H'])))
        s5=[alg.evaluate(m,z) for m in d['s5']]
        hm={x:(s5[i],((d['c5'][i],1),)) for i,x in enumerate(d['t5'])}
        def fix(m):
            coefficient,exp=m
            coefficient*=alg.evaluate((Q(1),tuple((j,p) for j,p in exp if j<d['n4'])),z)
            return coefficient,tuple((j-d['n4'],p) for j,p in exp if j>=d['n4'])
        s6=[fix(m) for m in d['s6']]
        rows=[]
        for p in d['data']['fourth']:
            row=defaultdict(Q,{-1:-h[p]})
            for _,x in d['edges'][p]:row[d['c5'][d['i5'][x]]]+=s5[d['i5'][x]]
            rows.append(dict(row))
        reducers,echelon,provenance=alg.affine_reducers(rows)
        fd=dict(d,h=h,s5=s5,s6=s6,hm=hm,rows=rows,reducers=reducers,echelon=echelon,provenance=provenance,
                parts5=d['data']['parts5'],l5=d['data']['l5'],saved={'candidate_continuation_test':{'fifth_H':out['candidate_test']['fifth_H']}})
        out['final_fifth_freedom_census']=freedom.census(fd)
        negatives=[r for r in out['final_fifth_freedom_census']['budgets']
                   if set(freedom.unpack(r['polynomial']))=={()} and freedom.unpack(r['polynomial'])[()]<=0]
        assert not negatives,('remaining universal obstruction',len(negatives))
        out['fifth_completion']=freedom.construct(fd,out['final_fifth_freedom_census'])
        if out['fifth_completion']['status']=='positive_sixth_extension':
            out['pre_fifth_reallocation_candidate']=out['candidate_test']
            out['candidate_test']=dict(out['candidate_test'],fifth_H=out['fifth_completion']['fifth_H'],
                                       sixth_H=out['fifth_completion']['sixth_H'],sixth=out['fifth_completion']['sixth'])
            # The old fifth construction report is preserved under its own
            # name; it must not be attached to the newly allocated H5 table.
            out['candidate_test']['prior_fifth_construction']=out['candidate_test'].pop('fifth')
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--joint-all' in sys.argv:
        out=json.loads(DEST.read_bytes())
        assert {r['parent'] for r in out['clash_traces']}=={r['parents'][1] for r in out['two_equality_candidate_test']['sixth']['core_clashes']}
        ratios={}
        for record in out['clash_traces']:
            p=freedom.unpack(record['joint_reduced'])
            assert len(p)==2 and p.get(((16,1),),0)>0
            other=[exp for exp in p if exp!=((16,1),)]
            assert len(other[0])==1 and other[0][0][1]==1 and p[other[0]]<0
            j=other[0][0][0];ratio=-p[((16,1),)]/p[other[0]]
            assert j not in ratios or ratios[j]==ratio
            ratios[j]=ratio
        d['equality_ratios']=ratios
        d['joint_rows']=d['joint_rows']+[{16:v,j:Q(-1)} for j,v in sorted(ratios.items())]
        d['jr'],d['je'],d['jp']=alg.affine_reducers(d['joint_rows'])
        out.setdefault('three_equality_solution',out['joint_solution'])
        out.setdefault('three_equality_candidate_test',out['candidate_test'])
        out['all_known_equality_rank']=len(d['jr']);out['equality_ratios']={str(j):str(v) for j,v in sorted(ratios.items())}
        out['joint_solution']=solve_line(d,out)
        if 'fourth_coordinates' in out['joint_solution']:
            out['candidate_test']=test_candidate(d,out['joint_solution'])
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--clash-family' in sys.argv:
        out=json.loads(DEST.read_bytes())
        z=list(map(Q,out['two_equality_solution']['fourth_coordinates']))
        numeric_rows=[]
        for p in d['data']['fourth']:
            row=defaultdict(Q,{-1:-alg.evaluate(d['data']['hm'][p],z)})
            for _,x in d['edges'][p]:row[d['c5'][d['i5'][x]]]+=alg.evaluate(d['s5'][d['i5'][x]],z)
            numeric_rows.append(dict(row))
        d['zpoint']=z;d['numeric_rows']=numeric_rows
        d['nr'],d['ne'],d['np']=alg.affine_reducers(numeric_rows)
        d['reduce_numeric']=freedom.fast_reducer(d['nr'])
        out.setdefault('clash_traces',[]);done={r['parent'] for r in out['clash_traces']}
        for clash in out['two_equality_candidate_test']['sixth']['core_clashes']:
            pi=clash['parents'][1]
            if pi in done:continue
            out['clash_traces'].append(trace(d,pi,equality=True))
            DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--complete' in sys.argv:
        out=json.loads(DEST.read_bytes())
        witness=freedom.unpack(out['additional_core_witness']['joint_reduced'])
        assert witness=={((16,1),):Q(5400),((188,1),):Q(-5400)}
        out.setdefault('two_equality_solution',out['joint_solution'])
        out.setdefault('two_equality_candidate_test',out['candidate_test'])
        d['joint_rows']=d['joint_rows']+[{16:Q(1),188:Q(-1)}]
        d['jr'],d['je'],d['jp']=alg.affine_reducers(d['joint_rows'])
        d['include_third_equality']=True
        out['all_known_equality_rank']=len(d['jr'])
        out['joint_solution']=solve_line(d,out)
        if 'fourth_coordinates' in out['joint_solution']:
            out['candidate_test']=test_candidate(d,out['joint_solution'])
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--core-witness' in sys.argv:
        out=json.loads(DEST.read_bytes())
        z=list(map(Q,out['joint_solution']['fourth_coordinates']))
        numeric_rows=[]
        for p in d['data']['fourth']:
            row=defaultdict(Q,{-1:-alg.evaluate(d['data']['hm'][p],z)})
            for _,x in d['edges'][p]:row[d['c5'][d['i5'][x]]]+=alg.evaluate(d['s5'][d['i5'][x]],z)
            numeric_rows.append(dict(row))
        d['zpoint']=z;d['numeric_rows']=numeric_rows
        d['nr'],d['ne'],d['np']=alg.affine_reducers(numeric_rows)
        d['reduce_numeric']=freedom.fast_reducer(d['nr'])
        out['additional_core_witness']=trace(d,5690,equality=True)
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--cores' in sys.argv:
        out=json.loads(DEST.read_bytes())
        assert out['source_sha256']==hashlib.sha256(d['raw']).hexdigest()
        core_rows=d['old']['census']['core_proofs']
        # The second forced component is treated against its own representative.
        assert {r['component'] for r in core_rows}=={43,3759}
        out.setdefault('core_traces',[])
        done={r['parent'] for r in out['core_traces']}
        for record in core_rows:
            pi=record['parent']
            if pi in done:continue
            ci=record['component']; core=311 if ci==43 else 8593
            out['core_traces'].append(trace(d,pi,equality=True,core=core,ci=ci))
            DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--verify' in sys.argv:
        out=json.loads(DEST.read_bytes())
        assert out['source_sha256']==hashlib.sha256(d['raw']).hexdigest()
        if 'equality_ratios' in out:
            d['equality_ratios']={int(j):Q(v) for j,v in out['equality_ratios'].items()}
            d['joint_rows']=d['joint_rows']+[{16:v,j:Q(-1)} for j,v in sorted(d['equality_ratios'].items())]
        elif 'equality_targets' in out:
            d['equality_targets']=out['equality_targets']
            d['joint_rows']=d['joint_rows']+[{16:Q(1),j:Q(-1)} for j in out['equality_targets']]
        elif 'all_known_equality_rank' in out:
            d['joint_rows']=d['joint_rows']+[{16:Q(1),188:Q(-1)}]
            # Preserve the original two-equality reducers for replaying the
            # earlier conditional traces; the third row is checked directly.
            d['include_third_equality']=True
        out['verification']=verify(d,out)
        out['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
        out['index_sha256']={str(i):hashlib.sha256(repr(level).encode()).hexdigest() for i,level in enumerate(d['levels'])}
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    if '--solve' in sys.argv:
        out=json.loads(DEST.read_bytes())
        assert out['source_sha256']==hashlib.sha256(d['raw']).hexdigest()
        assert {r['parent'] for r in out['traces']}==set(d['old']['obstruction']['negative_constant_rows'])
        out['joint_solution']=solve_line(d,out)
        if 'fourth_coordinates' in out['joint_solution']:
            out['candidate_test']=test_candidate(d,out['joint_solution'])
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
        return
    parents=d['old']['obstruction']['negative_constant_rows'] if '--all' in sys.argv else [1831]
    out=(json.loads(DEST.read_bytes()) if '--resume' in sys.argv else
         {'source_sha256':hashlib.sha256(d['raw']).hexdigest(),'repaired_source_sha256':hashlib.sha256(d['repaired_raw']).hexdigest(),
          'traces':[],'joint_affine_rank':len(d['jr'])})
    assert out['source_sha256']==hashlib.sha256(d['raw']).hexdigest()
    def stamp(pi):
        numerator,den=normalized_difference(d,pi)
        return tuple(sorted(numerator.items())),den
    cache={stamp(r['parent']):r for r in out['traces']}
    done={r['parent'] for r in out['traces']}
    for pi in parents:
        if pi in done:continue
        key=stamp(pi)
        if key in cache:
            result=dict(cache[key],parent=pi,identical_symbolic_numerator_to=cache[key]['parent'])
            print('EXACT SYMBOLIC DUPLICATE',pi,'OF',cache[key]['parent'],flush=True)
        else:
            result=trace(d,pi);cache[key]=result
        out['traces'].append(result)
        DEST.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':main()
