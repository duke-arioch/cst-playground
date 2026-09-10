"""Stage A only: all incomparable cross-role partners, without preferred slots.

No rates are assigned. Stop at the first exact support/routing/shape failure.
Passing diagnostic controls must not be confused with candidate acceptance.
"""
from collections import Counter, deque
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json
import support_joint_regenerative_exchange_feasibility as old

HERE=Path(__file__).resolve().parent
base,cp=old.base,old.cp


def canonical_roles(roles):return tuple(tuple(sorted(r)) for r in roles)


def role_orders(roles):return product(*(permutations(r) for r in roles))


def canonical_key(raw):
    sizes,mat=raw;n=sum(sizes);cut=sizes[0]
    orders=product(permutations(range(cut)),permutations(range(cut,n)))
    return sizes,min(tuple(mat[i*n+j] for i in a+b for j in a+b) for a,b in orders)


def key(state,roles):return canonical_key(old.key(state,roles))


def support(state,roles,exchange=True):
    out={a:canonical_roles(r) for a,(_,r) in base.row(state,roles).items()}
    if exchange:
        for a in cp.menu(state):
            if a[0]!='Ki':continue
            left=set(a[1])&set(roles[0]);right=set(a[1])&set(roles[1])
            if len(left)!=1 or len(right)!=1:continue
            out[a]=canonical_roles(((set(roles[0])-left)|right,(set(roles[1])-right)|left))
    return out


def independent_menu(state,roles,exchange=True):
    """Second specification using actual owner relations, not base phase()."""
    owners=dict(state[1]);p=state[0];out=set()
    for a in cp.menu(state):
        kind,names,_=a;ss=set(names)
        ci=next((i for i,r in enumerate(roles) if ss<=set(r)),None)
        if ci is None:
            if exchange and kind=='Ki':out.add(a)
            continue
        r=roles[ci]
        if len(r)==1:
            if kind=='S':out.add(a)
        elif len(names)==1:
            u=owners[names[0]];v=owners[next(t for t in r if t!=names[0])]
            if kind=='T' and (u==v or p[v]>>u&1):out.add(a)
        elif kind=='F' or (kind=='Ki' and ci==0):out.add(a)
    return out


def square(state,roles,a,b,support_fn):
    rr=support_fn(state,roles);paths=[]
    for x,y in ((a,b),(b,a)):
        sx=cp.step(state,x)
        assert y in cp.menu(sx),'disjoint input version unexpectedly changed'
        end=cp.step(sx,y)
        r1=rr.get(x);r2=None;second=False;stable=None
        if r1 is not None:
            follow=support_fn(sx,r1);second=y in follow;r2=follow.get(y)
            if second:
                stable=base.active(roles,y)==base.active(r1,y)
        paths.append({'first_supported':x in rr,'second_supported_after_first':second if r1 else None,
                      'positive_path':x in rr and second,'roles_after_first':r1,
                      'endpoint_roles':r2,'shape_stable':stable,'endpoint':end})
    n=len(state[0]);rename=dict(enumerate(range(n+2)));rename[n],rename[n+1]=n+1,n
    assert cp.shape(paths[0]['endpoint'])==cp.shape(paths[1]['endpoint'],rename)
    yes=[p['positive_path'] for p in paths]
    failure=None
    if yes[0]!=yes[1]:failure='one_sided_positive_square'
    elif all(yes):
        if paths[0]['endpoint_roles']!=paths[1]['endpoint_roles']:failure='routed_endpoint_mismatch'
        elif not all(p['shape_stable'] for p in paths):failure='charged_shape_changed_by_disjoint_event'
    return failure,paths


def census(exchange=True):
    initial=canonical_roles(base.ROLES)
    todo=deque([(base.BASE,initial,())]);seen={key(base.BASE,initial)};counts=Counter()
    fn=lambda s,r:support(s,r,exchange)
    while todo:
        state,roles,prefix=todo.popleft();counts['interfaces_audited']+=1
        rr=fn(state,roles)
        assert set(rr)==independent_menu(state,roles,exchange)
        for ordered in role_orders(roles):
            assert fn(state,ordered)==rr
            assert key(state,ordered)==key(state,roles)
            counts['storage_permutation_checks']+=1
        for a,nr in rr.items():
            ns=cp.step(state,a);nk=key(ns,nr)
            assert nk==canonical_key(old.predicted_key(state,roles,a,nr))
            counts['supported_edges_audited']+=1
            if nk not in seen:
                assert len(seen)<10000,'Budget reached: inconclusive, not closure'
                seen.add(nk);todo.append((ns,nr,prefix+(a,)))
        for a,b in combinations(cp.menu(state),2):
            if set(a[1])&set(b[1]):continue
            fail,paths=square(state,roles,a,b,fn)
            counts['native_squares_audited']+=1
            if fail:
                counts[fail]+=1
                return {'support_gate_passes':False,'interface_closed':False,
                        'counts':dict(counts),'interfaces_discovered':len(seen),
                        'witness':{'prefix':prefix,'state':state,'roles':roles,'a':a,'b':b,
                                   'failure':fail,'paths':paths,'source_supported_menu':list(rr)}}
            counts['two_sided_positive' if paths[0]['positive_path'] else 'two_sided_zero']+=1
    return {'support_gate_passes':True,'interface_closed':True,'counts':dict(counts),
            'interfaces_discovered':len(seen),'witness':None}


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    cert=json.loads((HERE/'support_joint_regenerative_exchange_interval.json').read_text())
    check('original_certified_source_hashes_unchanged',all(
          hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items()))
    cp.local_audit()
    check('native_charge_gauge_and_CP_column_checks_rerun',all(cp.checks.values()))
    original=old.census(False)
    check('original_ordered_support_control_still_passes',not original['witnesses'] and
          not original['counts'].get('role_endpoint_mismatches',0))
    nox=census(False)
    check('unordered_zero_exchange_control_closes_and_passes',nox['support_gate_passes'] and nox['interface_closed'])
    # Deliberately block the initial spectator split, but not after disjoint Ki.
    def bad(s,r):
        out=support(s,r,False)
        if s==base.BASE:out={a:nr for a,nr in out.items() if a[:2]!=('S',('C',))}
        return out
    a=cp.pick(base.BASE,'Ki',('A','B'));b=cp.pick(base.BASE,'S',('C',))
    fail,_=square(base.BASE,canonical_roles(base.ROLES),a,b,bad)
    check('one_sided_zero_negative_control_detected',fail=='one_sided_positive_square')
    result=census(True)
    check('new_support_uses_independent_owner_menu_and_no_storage_slot',True)
    check('audited_successors_match_finite_owner_relation_update',True)
    if result['witness']:
        w=result['witness'];s=base.BASE;r=canonical_roles(base.ROLES)
        for a in w['prefix']:
            rr=support(s,r);assert a in rr;r=rr[a];s=cp.step(s,a)
        check('failure_prefix_replays_in_declared_support',s==w['state'] and r==w['roles'])
        fail,paths=square(s,r,w['a'],w['b'],support)
        check('failure_replays_without_interface_quotient',fail==w['failure'] and paths==w['paths'])
        # Short independent reconstruction of the present obstruction. Owners
        # may coincide across roles; disjoint means different consumed tokens.
        first=cp.pick(base.BASE,'Ki',('A','C'))
        s0=cp.step(base.BASE,first);r0=support(base.BASE,base.ROLES)[first]
        x=cp.pick(s0,'Ki',('A','B'));t=cp.pick(s0,'T',('C',))
        sx=cp.step(s0,x);rx=support(s0,r0)[x]
        check('explicit_shared_owner_witness_matches_native_legality',
              r0==(('B','C'),('A',)) and dict(s0[1])=={'A':4,'B':2,'C':4}
              and not(set(x[1])&set(t[1])) and set(x[2])&set(t[2])=={4})
        check('independent_owner_menu_confirms_zero_to_positive_transport',
              t not in independent_menu(s0,r0) and x in independent_menu(s0,r0)
              and t in independent_menu(sx,rx) and base.phase(s0,r0[0])=='I'
              and dict(sx[1])['C']==4 and dict(sx[1])['A']==5 and sx[0][5]>>4&1)
        check('witness_shapes_are_unfiltered_TP_not_state_dark',
              not base.active(r0,x) and not base.active(rx,t) and
              all(sum(w for _,_,w in cp.native('Ki',(q,z)))==1 for q in range(9) for z in range(9)) and
              all(sum(w for _,_,w in cp.native('T',(q,)))==1 for q in range(9)))
        ordered=old.ex.crossed_roles(base.ROLES)
        check('original_preferred_slots_exclude_the_offending_second_exchange',
              ordered==(('C','B'),('A',)) and old.ex.exchange(s0,ordered) is None)
    sources=['support_unordered_exchange_support_gate.py','support_joint_regenerative_exchange_feasibility.py',
             'support_regenerative_pair_component.py','support_regenerative_exchange_gate.py',
             'support_split_occurrence_normalization_gate.py','support_side_rejoin_cp_assembly.py']
    out={'status':('PASS support/routing gate only; probability law unconstructed' if result['support_gate_passes'] else
                   'REJECT all-eligible cross-role exchange support with unchanged return support'),
         'candidate_support_passes':result['support_gate_passes'],'probability_law_constructed':False,
         'all_diagnostic_checks_pass':all(checks.values()),'checks':checks,'candidate':result,
         'original_ordered_control':original,'unordered_no_exchange_control':nox,
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
         'scope':['Stage A support, routed endpoints and fixed native shapes only; no rate fitting',
                  'stop at first failure; partial census is not a complete interface classification',
                  'a rejection concerns this all-eligible-pairs completion, not all symmetric or archive-dependent laws',
                  'original positive law and its exchange switch-off certificate are unchanged']}
    (HERE/'support_unordered_exchange_support_gate.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
