"""Separate Ki-fission candidate: identical contexts, conserved activity budget.

This is NOT a modification/extension of the frozen exchange law. In this
candidate core Ki retires its context and makes two singleton child contexts.
No cross-context live operation is admitted. General claims have analytic
proofs; finite tests enumerate local owner diagrams, not growing time depths.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_regenerative_pair_component as old

HERE=Path(__file__).resolve().parent
cp=old.cp


def canonical(contexts):
    return tuple(sorted((tuple(sorted(names)),Q(m)) for names,m in contexts))


def validate(st,contexts):
    names=[n for group,m in contexts for n in group]
    assert sorted(names)==[n for n,_ in st[1]] and len(set(names))==len(names)
    assert all(1<=len(group)<=2 and m>0 for group,m in contexts)
    assert sum(m for _,m in contexts)==1


def row(st,contexts,uniform=False):
    validate(st,contexts);out={}
    for group,m in contexts:
        for a,p in old.component_row(st,group,True).items():
            rest=[(g,w) for g,w in contexts if g!=group]
            kind,names,_=a
            if kind=='Ki':rest.extend(((n,),m/2) for n in names)
            elif kind=='F':rest.append((('F('+','.join(names)+')',),m))
            elif kind=='S':rest.append((('S0('+names[0]+')','S1('+names[0]+')'),m))
            else:rest.append((group,m))
            nr=canonical(rest)
            out[a]=((Q(1,len(contexts)) if uniform else m)*p,nr)
    return out


def owner_diagrams(n):
    """All finite owner preorders on n labeled carriers, owner multiplicity<=2.

    Cross-context ancestry is unrestricted. Some supplied diagrams need not
    be reachable from the chosen seed; the local theorem does not require it.
    """
    names=tuple('ABCD'[:n])
    for blocks in product(range(n),repeat=n):
        if blocks[0]!=0 or any(blocks[i]>1+max(blocks[:i]) for i in range(1,n)):continue
        k=max(blocks)+1
        if max(Counter(blocks).values())>2:continue
        pairs=list(combinations(range(k),2))
        for rel in product((-1,0,1),repeat=len(pairs)):
            edges={(i,j) if s==1 else (j,i) for (i,j),s in zip(pairs,rel) if s}
            if any((i,j) in edges and (j,h) in edges and (i,h) not in edges
                   for i,j,h in product(range(k),repeat=3)):continue
            order=[]
            while len(order)<k:
                ready=[i for i in range(k) if i not in order and
                       all(u in order for u,v in edges if v==i)]
                assert ready
                order.append(ready[0])
            ids={b:i+1 for i,b in enumerate(order)};past=[0]
            for b in order:past.append(1+sum(1<<ids[u] for u,v in edges if v==b))
            yield tuple(past),tuple(sorted((names[i],ids[blocks[i]]) for i in range(n)))


def audit_state(st,contexts,counts):
    rr=row(st,contexts)
    assert sum(w for w,_ in rr.values())==1
    for group,m in contexts:
        acts={a:w for a,(w,_) in rr.items() if set(a[1])<=set(group)}
        for qs in product(range(9),repeat=len(group)):
            total=sum(w*cp.profile(a[0],qs,a[0] in ('Ki','F')) for a,w in acts.items())
            assert total==m
            counts['local_effect_columns']+=1
    for a,(w,nr) in rr.items():
        ns=cp.step(st,a);validate(ns,nr)
        assert len(nr)-len(contexts)==int(a[0]=='Ki')
        counts['positive_edges']+=1
    for a,b in combinations(cp.menu(st),2):
        if set(a[1])&set(b[1]):continue
        paths=[]
        for x,y in ((a,b),(b,a)):
            sx=cp.step(st,x);end=cp.step(sx,y)
            if x not in rr:paths.append((Q(0),None,end));continue
            px,rx=rr[x];ry=row(sx,rx)
            py,rxy=ry.get(y,(Q(0),None))
            paths.append((px*py,rxy,end))
        assert paths[0][0]==paths[1][0],(st,contexts,a,b,paths)
        if paths[0][0]:assert paths[0][1]==paths[1][1]
        n=len(st[0]);rename=dict(enumerate(range(n+2)));rename[n],rename[n+1]=n+1,n
        assert cp.shape(paths[0][2])==cp.shape(paths[1][2],rename)
        counts['native_squares']+=1
        counts['positive_squares' if paths[0][0] else 'zero_squares']+=1
        if paths[0][0] and set(a[2])&set(b[2]):counts['positive_shared_owner_squares']+=1


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    previous=json.loads((HERE/'support_context_log_reconstruction.json').read_text())
    check('frozen_model_and_previous_reconstruction_sources_unchanged',previous['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in previous['source_sha256'].items()))
    forest=json.loads((HERE/'support_branching_forest_fork.json').read_text())
    check('older_budget_theorem_acknowledged_and_sources_unchanged',forest['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in forest['source_sha256'].items()))
    cp.local_audit()
    check('native_quantum_columns_charge_and_profiles_rerun',all(cp.checks.values()))
    # Signature classification assumes whole input contexts are consumed,
    # outputs alone form nonempty new contexts, and remote contexts unchanged.
    signatures=[]
    for name,nin,nout in [('T',1,1),('S',1,2),('F',2,1),('Ki',2,2),('Kc',2,2)]:
        for kin in range(1,nin+1):
            signatures.append({'signature':name,'input_contexts':kin,
                               'possible_context_deltas':list(range(1-kin,nout+1-kin))})
    check('whole_context_partition_count_classification',len(signatures)==8)
    # Exact normalized-clock square obstruction, independent of the charge map.
    r,t,W,D=sp.symbols('r t W D',positive=True)
    defect=r/W*t/(W+D)-t/W*r/W
    check('normalization_requires_budget_conservation_in_local_score_ansatz',
          sp.factor(defect)==-D*r*t/(W**2*(D+W)))
    a,m=sp.symbols('a m')
    check('equal_child_budget_from_conservation_and_declared_output_symmetry',
          sp.solve([a-(m-a)],a)=={a:m/2})
    counts=Counter();diagrams={}
    for n in (1,2,3,4):
        diagrams[n]=list(owner_diagrams(n))
    check('complete_labeled_owner_diagram_counts',list(map(lambda n:len(diagrams[n]),(1,2,3,4)))==[1,4,28,342])
    for sizes in ((1,),(2,),(1,1),(1,2),(2,1),(2,2)):
        for st in diagrams[sum(sizes)]:
            names=tuple(n for n,_ in st[1])
            contexts=canonical([(names,Q(1))] if len(sizes)==1 else
                [(names[:sizes[0]],Q(2,5)),(names[sizes[0]:],Q(3,5))])
            audit_state(st,contexts,counts);counts['local_context_fixtures']+=1
    check('all_local_owner_context_fixtures_pass',counts['local_context_fixtures']==407)
    check('all_native_zero_positive_and_shared_owner_squares_pass',
          counts['positive_squares']>0 and counts['zero_squares']>0 and counts['positive_shared_owner_squares']>0)
    check('all_successors_preserve_positive_total_activity_and_partition',True)
    check('full_operator_rows_normalize_on_every_local_charge_column',counts['local_effect_columns']>0)
    # Actual new-context witness, with no numerical parameter chosen.
    root=((0,),(('A',0),('B',0)));contexts=canonical([(('A','B'),Q(1))]);st=root;word=[]
    for kind,names in [('T',('A',)),('T',('B',)),('Ki',('A','B'))]:
        event=cp.pick(st,kind,names);weight,nr=row(st,contexts)[event]
        word.append(event);st=cp.step(st,event);contexts=nr
    check('one_context_really_becomes_two_without_a_new_native_signature',
          contexts==canonical([(('A',),Q(1,2)),(('B',),Q(1,2))]))
    first_children={'state':st,'contexts':contexts,'word':word}
    # Both children are active even though they share an old owner. Their
    # disjoint S births have equal positive mass and identical context output.
    sa=cp.pick(st,'S',('A',));sb=cp.pick(st,'S',('B',));rr=row(st,contexts)
    paths=[]
    for x,y in ((sa,sb),(sb,sa)):
        wx,cx=rr[x];sx=cp.step(st,x);wy,cy=row(sx,cx)[y];paths.append((wx*wy,cy))
    check('both_newborn_contexts_have_active_commuting_children',paths[0]==paths[1] and paths[0][0]==Q(1,4))
    # Honest limitation: cross-context Ki/F do not become supported simply
    # because their owner inputs are native-incomparable.
    st2=cp.step(cp.step(st,sa),sb);c2=row(cp.step(st,sa),rr[sa][1])[sb][1]
    cross=cp.pick(st2,'Ki',('S0(A)','S0(B)'))
    check('intercontext_reconnection_remains_a_native_legal_zero',cross not in row(st2,c2))
    # Uniform current-context selection normalizes but fails the same square.
    fixture=((0,1,1,1),(('A',1),('B',2),('C',3),('D',3)))
    cc=canonical([(('A','B'),Q(1,2)),(('C','D'),Q(1,2))])
    ka=cp.pick(fixture,'Ki',('A','B'));tc=cp.pick(fixture,'T',('C',));uniform=[]
    for x,y in ((ka,tc),(tc,ka)):
        wx,cx=row(fixture,cc,True)[x];wy,_=row(cp.step(fixture,x),cx,True)[y]
        uniform.append(wx*wy)
    check('uniform_current_context_countercontrol_rejected',uniform==[Q(1,18),Q(1,12)])
    values=[Q(2,3)*cp.profile('Ki',(q,z),True) for q,z in product(range(9),repeat=2)]
    check('charge_sensitive_context_fission_has_a_uniform_local_lower_bound',
          min(values)==Q(31,48) and max(values)==Q(5,6) and values[0]!=values[1])
    # Labels and context storage order cannot choose a preferred child.
    rr1=row(fixture,cc)
    check('context_order_and_within_context_order_are_storage_only',
          row(fixture,tuple((tuple(reversed(g)),m) for g,m in reversed(cc)))==rr1)
    out={'status':'Conditional generative Ki-fission process passes; identical contexts with inherited scheduling budgets; not adopted as fundamental dynamics',
         'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
         'whole_context_signature_classification':signatures,'first_context_birth':first_children,
         'uniform_context_countercontrol':list(map(str,uniform)),
         'conditional_fission_probability':{'formula':'2/3 + expectation[g(q1)g(q2)]/6',
             'min':str(min(values)),'max':str(max(values))},
         'all_length_argument':{'context_lifetime_selected_event_bound':'E[selections until fission] <= 4*(48/31)',
             'global_event_lifetime_bound':'E[events until fission of a context of fixed budget m] <= 192/(31*m)',
             'conclusion':'Each born context fissions almost surely; every finite address of the prescribed binary genealogy appears almost surely',
             'limitation':'No generation-uniform waiting-time bound; binary genealogy is imposed by the routing, not emergent geometry'},
         'scope':['Separate candidate, not an unchanged extension of the 58-interface exchange law',
                  'Ki partitions its outputs into two contexts; S keeps both outputs together; all contexts use the old core-local instrument',
                  'No new birth-probability parameter is fitted; routing interpretation, charge group, profile and activity-budget ansatz remain supplied',
                  'Scheduling budgets are auxiliary reconstructed weights, not physical charges or a derived clock',
                  'No cross-context live reconnection, context annihilation, continuum geometry or QG is established',
                  'Arbitrary finite populations/history lengths follow from analytic locality and budget proofs, not the local fixture count'],
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_generative_context_fission.py','support_regenerative_pair_component.py',
              'support_side_rejoin_cp_assembly.py','support_split_occurrence_normalization_gate.py',
              'support_context_log_reconstruction.json','support_branching_forest_fork.json')}}
    (HERE/'support_generative_context_fission.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out,indent=2,default=str))


if __name__=='__main__':main()
