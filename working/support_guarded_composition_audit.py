"""Frozen-benchmark boundary-extension audit. No new growth law is installed.

Boolean support squares are necessary before any scalar or CP-law extension.
The syntactic envelope is not itself accepted as a physical process.
"""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import json
import sympy as sp
import support_guarded_exchange_law as law
import support_guarded_exchange_interval as interval

HERE=Path(__file__).resolve().parent
model=law.model
raw,base,cp=model.raw,model.base,model.cp
OUTSIDE=((0,1,1,5,1),(('A',1),('B',2),('C',3),('D',4)))
ROLES=(('A','B'),('C','D'))


def envelope(seeds,fn=raw.support):
    seen={};todo=deque(seeds);reps=[]
    while todo:
        st,roles=todo.popleft();key=raw.key(st,roles)
        if key in seen:continue
        assert len(reps)<2000,'Envelope not closed within budget'
        seen[key]=len(reps);reps.append((st,roles))
        for a,nr in fn(st,roles).items():
            ns=cp.step(st,a)
            assert raw.key(ns,nr)==raw.canonical_key(raw.old.predicted_key(st,roles,a,nr))
            todo.append((ns,nr))
    return reps,seen


def constraints(reps,ids,frozen):
    variables={};info=[];clauses=[];origins=[]
    def var(st,r,a):
        if a not in raw.support(st,r):return False
        k=law.action_key(st,r,a)
        if k not in variables:
            variables[k]=len(info)+1
            info.append({'interface':ids[raw.key(st,r)],'action':a})
        return variables[k]
    def clause(lits,why):
        if True in [x for x in lits if isinstance(x,bool)]:return
        ll=set(x for x in lits if not isinstance(x,bool))
        if any(-x in ll for x in ll):return
        clauses.append(tuple(sorted(ll)));origins.append(why)
    def neg(x):return not x if isinstance(x,bool) else -x
    for i,(st,r) in enumerate(reps):
        baseline=raw.support(st,r,False)
        for a in raw.support(st,r):
            v=var(st,r,a)
            if a in baseline:clause([v],{'kind':'mandatory_return','interface':i,'action':a})
            if raw.key(st,r) in frozen:
                clause([v if a in model.support(st,r) else -v],
                       {'kind':'frozen_benchmark','interface':i,'action':a})
        for a,b in combinations(cp.menu(st),2):
            if set(a[1])&set(b[1]):continue
            paths=[];ends=[];stable=[]
            for x,y in ((a,b),(b,a)):
                nr=raw.support(st,r).get(x)
                if nr is None:paths.append((False,False));ends.append(None);stable.append(False);continue
                ns=cp.step(st,x);r2=raw.support(ns,nr).get(y)
                paths.append((var(st,r,x),var(ns,nr,y)))
                ends.append(r2);stable.append(base.active(r,y)==base.active(nr,y))
            why={'kind':'square','interface':i,'a':a,'b':b}
            for left,right in (paths,paths[::-1]):
                for target in right:clause([neg(left[0]),neg(left[1]),target],why)
            if ends[0]!=ends[1] or not all(stable):
                for p in paths:clause([neg(p[0]),neg(p[1])],dict(why,kind='shape_or_routing'))
    return variables,info,clauses,origins


def propagate(clauses,origins):
    values={};reasons={};order=[]
    while True:
        changed=False
        for index,c in enumerate(clauses):
            if any(abs(l) in values and values[abs(l)]==(l>0) for l in c):continue
            rest=[l for l in c if abs(l) not in values]
            if not rest:return values,reasons,order,index
            if len(rest)==1:
                l=rest[0];v=abs(l);values[v]=l>0;reasons[v]=index;order.append(v);changed=True
        if not changed:return values,reasons,order,None


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    old=json.loads((HERE/'support_exchange_owner_guard.json').read_text())
    check('owner_guard_sources_unchanged',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h
          for f,h in old['source_sha256'].items()))
    frozen={raw.key(s,r) for s,r,_ in model.enumerate_support(model.support)}
    check('frozen_component_has_58_interfaces',len(frozen)==58)
    f,p=raw.square(OUTSIDE,ROLES,cp.pick(OUTSIDE,'Ki',('A','C')),
                   cp.pick(OUTSIDE,'Ki',('B','D')),model.support)
    check('original_outside_failure_reproduced',f=='one_sided_positive_square')
    reps,ids=envelope([(base.BASE,base.ROLES),(OUTSIDE,ROLES)])
    vs,info,clauses,origins=constraints(reps,ids,frozen)
    values,reasons,order,conflict=propagate(clauses,origins)
    check('necessary_support_constraints_have_no_unit_conflict',conflict is None)
    unknown=set(range(1,len(info)+1))-set(values)
    check('one_optional_exchange_in_syntactic_envelope',len(unknown)==1)
    for option in (False,True):
        assignment=values|{v:option for v in unknown}
        check('complete_boolean_support_model_'+str(option),all(
            any(assignment[abs(l)]==(l>0) for l in c) for c in clauses))
    chosen=values|{v:True for v in unknown}
    def extension(st,r):
        return {a:nr for a,nr in raw.support(st,r).items()
                if chosen[vs[law.action_key(st,r,a)]]}
    candidate,cids=envelope([(base.BASE,base.ROLES),(OUTSIDE,ROLES)],extension)
    check('extension_closes_with_exactly_two_new_interfaces',len(candidate)==60)
    counts=Counter()
    for st,r in candidate:
        for ordered in raw.role_orders(r):assert extension(st,ordered)==extension(st,r)
        if raw.key(st,r) in frozen:assert extension(st,r)==model.support(st,r)
        for a,b in combinations(cp.menu(st),2):
            if set(a[1])&set(b[1]):continue
            fail,paths=raw.square(st,r,a,b,extension)
            assert fail is None,(st,r,a,b,fail)
            counts['native_squares']+=1
            counts['positive' if paths[0]['positive_path'] else 'zero']+=1
    check('candidate_complete_native_support_routing_shape_audit',counts['positive']>0 and counts['zero']>0)
    check('benchmark_support_and_within_role_covariance_preserved',True)
    system=law.system();lookup={k:i for i,k in enumerate(system['keys'])}
    boundary_coefficients=[]
    for i in (ids[raw.key(OUTSIDE,ROLES)],):
        st,r=reps[i]
        x=cp.pick(st,'Ki',('A','D'))
        target=ids[raw.key(cp.step(st,x),raw.support(st,r)[x])]
        for j in (i,target):
            st,r=reps[j];spec=cp.pick(st,'F',tuple(sorted(r[1])))
            post_core=[]
            for kind in ('Ki','F'):
                a=cp.pick(st,kind,tuple(sorted(r[0])));ns=cp.step(st,a);nr=raw.support(st,r)[a]
                post_core.append(lookup[law.action_key(ns,nr,spec)])
            ns=cp.step(st,spec);nr=raw.support(st,r)[spec]
            f=cp.pick(st,'F',tuple(sorted(r[0])))
            pc=lookup[law.action_key(ns,nr,f)]
            vec=[0]*(system['m']+1);vec[post_core[0]]=1;vec[post_core[1]]-=1
            aug=sp.Matrix(system['logs'])
            implied=sp.polys.matrices.DomainMatrix.from_Matrix(aug.col_join(sp.Matrix([vec]))).to_field().rref()[1]
            boundary_coefficients.append({'interface':j,'post_core_spectator':post_core,
                                          'post_spectator_core_F':pc,'equality_in_log_span':len(implied)==system['rank']})
    check('both_boundary_matching_equalities_follow_from_old_positive_squares',
          all(x['equality_in_log_span'] for x in boundary_coefficients))
    # Exact coefficient formulas; theta is a free boundary-entry coordinate.
    p=sp.symbols('p0:'+str(system['m']),positive=True);theta=sp.Symbol('theta',real=True)
    new_rows={};formulas=[]
    for j,data in enumerate(boundary_coefficients):
        st,r=reps[data['interface']];h=p[data['post_core_spectator'][0]]
        k=p[data['post_spectator_core_F']];budget=1-theta if j==0 else sp.S.One
        b=budget*k/(3*k+h);s=budget*h/(3*k+h)
        row={}
        for a in extension(st,r):
            row[law.action_key(st,r,a)]=(2*b if a[0]=='Ki' else b) if base.active(r,a) else (
                s if set(a[1])<=set(r[1]) else theta)
        assert sp.cancel(sum(row.values())-1)==0
        new_rows.update(row);formulas.append({'interface':data['interface'],'b':str(b),'s':str(s)})
    def weight(st,r,a):
        k=law.action_key(st,r,a)
        return p[lookup[k]] if k in lookup else new_rows[k]
    rules={p[k]:2*p[f] for k,f in system['balances']}
    rules.update({p[d['post_core_spectator'][1]]:p[d['post_core_spectator'][0]] for d in boundary_coefficients})
    new_squares=0
    for st,r in candidate:
        if raw.key(st,r) in frozen:continue
        rr=extension(st,r)
        for a,b in combinations(cp.menu(st),2):
            if set(a[1])&set(b[1]):continue
            factors=[]
            for x,y in ((a,b),(b,a)):
                if x not in rr:factors.append(sp.S.Zero);continue
                ns=cp.step(st,x);nr=rr[x]
                factors.append(weight(st,r,x)*weight(ns,nr,y) if y in extension(ns,nr) else sp.S.Zero)
            assert sp.cancel((factors[0]-factors[1]).subs(rules,simultaneous=True))==0
            if factors[0]!=0:new_squares+=1
        # New entry states leave for the old component in at most two events.
        for a,nr in rr.items():
            ns=cp.step(st,a)
            if raw.key(ns,nr) not in frozen:
                assert all(raw.key(cp.step(ns,b),br) in frozen for b,br in extension(ns,nr).items())
    check('all_new_rows_normalize_symbolically',True)
    columns=0
    for st,r in candidate:
        if raw.key(st,r) in frozen:continue
        for qa in range(9):
            for qb in range(9):
                total=sum(weight(st,r,a)*sp.Rational(cp.profile(a[0],(qa,qb),base.active(r,a)))
                          for a in extension(st,r))
                assert sp.cancel(total-1)==0
                columns+=1
    check('all_162_new_core_effect_columns_normalize',columns==162)
    check('all_new_scalar_squares_hold_for_every_old_positive_law_and_theta',new_squares==4)
    check('old_component_reached_within_two_events',True)
    # Positivity is analytic: p_h,p_k>0 and 0<theta<1. No fitting is performed.
    cert=json.loads((HERE/'support_guarded_exchange_interval.json').read_text())
    check('original_positive_law_certificate_rerun',interval.verify(cert)['all_checks_pass'])
    cp.local_audit()
    check('native_CP_charge_and_column_contract_rerun',all(cp.checks.values()))
    # Realize the bad owner diagram by native births, without claiming its
    # reassigned partition arises under the benchmark's own routing law.
    native=((0,),(('A',0),('B',0)));word=[]
    for kind,names in [('S',('A',)),('S',('B',)),('T',('S0(A)',)),
                       ('T',('S1(A)',)),('T',('S1(B)',))]:
        a=cp.pick(native,kind,names);word.append(a);native=cp.step(native,a)
    rename={'S0(A)':'A','S1(A)':'D','S0(B)':'B','S1(B)':'C'}
    realized=(native[0],tuple(sorted((rename[n],o) for n,o in native[1])))
    check('outside_owner_diagram_has_an_explicit_native_genealogy',raw.key(realized,ROLES)==raw.key(OUTSIDE,ROLES))
    gene_rr=extension(realized,ROLES)
    for a,b in combinations(cp.menu(realized),2):
        if not set(a[1])&set(b[1]):assert raw.square(realized,ROLES,a,b,extension)[0] is None
    check('extension_replays_on_realized_genealogy_not_only_compressed_owner_fixture',True)
    source_allowed={a[1] for a in gene_rr if a[0]=='Ki' and not base.active(ROLES,a)}
    check('outside_exchange_classification_is_two_forced_zeros_one_optional',source_allowed=={('A','D')})
    # Role-forgetting would have to identify a filtered F with a TP F up to a
    # positive scalar. Their trace-normalized effects are not proportional.
    antichain=next((st,r) for st,r in candidate if tuple(map(len,r))==(2,2) and
                   all(not model.le(st,a,b) and not model.le(st,b,a)
                       for a,b in combinations(sum(r,()),2)))
    st,r=antichain;swapped=(r[1],r[0]);f=cp.pick(st,'F',tuple(sorted(r[0])))
    check('role_swapped_same_owner_boundary_is_also_in_frozen_component',raw.key(st,swapped) in frozen)
    check('same_fusion_changes_from_core_filter_to_spectator_TP_under_role_erasure',
          f in extension(st,r) and f in extension(st,swapped) and
          base.active(r,f) and not base.active(swapped,f))
    effect00=cp.profile('F',(0,0),True)
    effectneutral=cp.profile('F',(1,cp.neg(1)),True)
    check('no_positive_scalar_can_identify_the_two_role_effects_even_on_neutral_inputs',
          effect00==Q(1,2) and effectneutral==Q(127,128) and
          cp.profile('F',(0,0),False)==cp.profile('F',(1,cp.neg(1)),False)==1)
    # Independent module composition: symbolic normalization and both forms
    # of scalar square follow by multiplying old squares by scheduler factors.
    lam,mu=sp.symbols('lambda mu',positive=True)
    a,b,c,d=sp.symbols('a b c d')
    check('independent_module_scheduler_normalization',sp.expand((lam+mu).subs(mu,1-lam))==1)
    check('independent_module_cross_square',sp.expand(lam*a*mu*b-mu*b*lam*a)==0)
    check('independent_module_internal_square_factorization',
          sp.expand((lam*a)*(lam*b)-(lam*c)*(lam*d)-lam**2*(a*b-c*d))==0)
    proof=[]
    if conflict is not None:
        needed=set(abs(l) for l in clauses[conflict]);pending=list(needed)
        while pending:
            v=pending.pop()
            for l in clauses[reasons[v]]:
                if abs(l)!=v and abs(l) not in needed:needed.add(abs(l));pending.append(abs(l))
        proof=[{'variable':v,'value':values[v],'action':info[v-1],
                'clause':clauses[reasons[v]],'origin':origins[reasons[v]]} for v in order if v in needed]
        proof.append({'conflict_clause':clauses[conflict],'origin':origins[conflict]})
    out={'frozen_benchmark_modified':False,'all_checks_pass':all(checks.values()),'checks':checks,
         'interfaces':len(reps),'variables':len(vs),'clauses':len(clauses),
         'unit_assigned':len(values),'unresolved':len(vs)-len(values),
         'unit_propagation_conflict':conflict is not None,'proof':proof,
         'boundary_coefficients':boundary_coefficients,
         'extension':{'interfaces':len(candidate),'square_counts':dict(counts),
                      'new_core_effect_columns':columns,
                      'new_positive_scalar_squares':new_squares,'formulas':formulas,
                      'parameter_domain':'0<theta<1; every old scalar law satisfying the frozen positive-law equations',
                      'old_law_restriction':'exactly unchanged','entry_bound_events':2},
         'native_genealogy':{'word':word,'state_after_renaming':realized,'supplied_roles':ROLES},
         'role_erasure':{'core_F_effect_zero_pair':str(effect00),
                        'core_F_effect_nonzero_neutral_pair':str(effectneutral),
                        'spectator_F_effect_both_inputs':'1',
                        'scope':'no descent to role-blind CURRENT interface for all input states; does not exclude reconstructing roles from history or hidden-label mixtures'},
         'outside':{'state':OUTSIDE,'roles':ROLES,'interface':ids[raw.key(OUTSIDE,ROLES)]},
         'scope':'conditional 60-interface boundary extension, independent-module composition, and role-blind current-interface obstruction; not universal interacting composition',
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_guarded_composition_audit.py','support_exchange_owner_guard.py',
              'support_unordered_exchange_support_gate.py','support_guarded_exchange_law.py',
              'support_guarded_exchange_interval.json')}}
    (HERE/'support_guarded_composition_audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
