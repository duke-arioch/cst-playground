"""Derive a necessary slot-free exchange guard; test, do not assume sufficiency.

The syntactic all-partner envelope is used only for finite classification.
No weights, Markov law, or admissible process are inferred from that envelope.
"""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import hashlib
import json
import support_unordered_exchange_support_gate as raw

HERE=Path(__file__).resolve().parent
base,cp=raw.base,raw.cp


def le(state,a,b):
    u,v=dict(state[1])[a],dict(state[1])[b]
    return u==v or bool(state[0][v]>>u&1)


def violations(state,roles,x):
    selected=[next(n for n in x[1] if n in r) for r in roles]
    return [(u,selected[i],selected[1-i]) for i,r in enumerate(roles) for u in r
            if u!=selected[i] and le(state,u,selected[1-i]) and not le(state,u,selected[i])]


def support(state,roles):
    baseline=raw.support(state,roles,False)
    return {a:r for a,r in raw.support(state,roles,True).items()
            if a in baseline or not violations(state,roles,a)}


def enumerate_support(fn):
    initial=raw.canonical_roles(base.ROLES)
    todo=deque([(base.BASE,initial,())]);seen={raw.key(base.BASE,initial)};out=[]
    while todo:
        state,roles,prefix=todo.popleft();out.append((state,roles,prefix))
        for a,nr in fn(state,roles).items():
            ns=cp.step(state,a);nk=raw.key(ns,nr)
            assert nk==raw.canonical_key(raw.old.predicted_key(state,roles,a,nr))
            if nk not in seen:
                assert len(seen)<10000,'Budget reached: do not claim closure'
                seen.add(nk);todo.append((ns,nr,prefix+(a,)))
    return out


def audit(fn):
    # A complete successor enumeration is separate from the first-failure gate.
    reps=enumerate_support(fn);counts=Counter();example=None
    for state,roles,prefix in reps:
        counts['interfaces_audited']+=1;rr=fn(state,roles)
        baseline=raw.support(state,roles,False)
        counts['supported_edges']+=len(rr)
        for perm in raw.role_orders(roles):assert fn(state,perm)==rr
        for a,b in combinations(cp.menu(state),2):
            if set(a[1])&set(b[1]):continue
            failure,paths=raw.square(state,roles,a,b,fn)
            counts['native_squares']+=1
            if failure:
                counts[failure]+=1
                example={'prefix':prefix,'state':state,'roles':roles,'a':a,'b':b,
                         'failure':failure,'paths':paths}
                break
            counts['two_sided_positive' if paths[0]['positive_path'] else 'two_sided_zero']+=1
            if paths[0]['positive_path']:
                nx=int(a not in baseline)+int(b not in baseline)
                counts[f'positive_squares_with_{nx}_exchanges']+=1
                if set(a[2])&set(b[2]):counts['positive_squares_sharing_an_owner']+=1
        if example:break
    return {'support_gate_passes':example is None,'reachable_interfaces':len(reps),
            'successor_enumeration_closed':True,'counts':dict(counts),'witness':example}


def recurrence_graph():
    reps=enumerate_support(support);ids={raw.key(s,r):i for i,(s,r,_) in enumerate(reps)}
    adj={i:[] for i in ids.values()};charged=[];exchange=[]
    for i,(s,r,_) in enumerate(reps):
        baseline=raw.support(s,r,False)
        for a,nr in support(s,r).items():
            j=ids[raw.key(cp.step(s,a),nr)];adj[i].append(j)
            if a not in baseline:exchange.append((i,j))
            if base.active(r,a):charged.append((i,j))
    return {'charged_edges':len(charged),'exchange_edges':len(exchange),
            'charged_closed_classes':base.recurrent_audit(adj,charged),
            'exchange_closed_classes':base.recurrent_audit(adj,exchange),
            'interpretation':'recurrence prerequisites only; no probability law yet'}


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    prior=json.loads((HERE/'support_unordered_exchange_support_gate.json').read_text())
    check('previous_rejection_and_sources_preserved',not prior['candidate_support_passes'] and
          prior['all_diagnostic_checks_pass'] and all(
          hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in prior['source_sha256'].items()))
    cp.local_audit()
    check('native_full_domain_columns_gauge_and_profiles_rerun',all(cp.checks.values()))
    envelope=enumerate_support(lambda s,r:raw.support(s,r,True));counts=Counter();examples={}
    for state,roles,prefix in envelope:
        rr=raw.support(state,roles,True);baseline=raw.support(state,roles,False)
        for x,nr in rr.items():
            if x in baseline:continue
            counts['exchange_candidates']+=1;sx=cp.step(state,x)
            before=raw.independent_menu(state,roles,False);after=raw.independent_menu(sx,nr,False)
            activated=[]
            for u,_ in state[1]:
                if u in x[1]:continue
                t=cp.pick(state,'T',(u,))
                if t not in before and t in after:activated.append(u)
                # Positive transport cannot be turned off by this crossed Ki.
                assert t not in before or t in after
            v=violations(state,roles,x)
            assert sorted(activated)==sorted(a for a,_,_ in v)
            # No other nonexchange action on untouched factors can be activated.
            for a in cp.menu(state):
                if set(a[1])&set(x[1]):continue
                if a in after and a not in before:assert a[0]=='T' and a[1][0] in activated
            kind='forbidden_by_transport_activation' if v else 'passes_local_guard'
            counts[kind]+=1
            examples.setdefault(kind,{'prefix':prefix,'state':state,'roles':roles,'x':x,'violations':v})
            for ordered in raw.role_orders(roles):assert violations(state,ordered,x)==v or sorted(violations(state,ordered,x))==sorted(v)
    check('finite_syntactic_envelope_closed',len(envelope)>0)
    check('owner_formula_exactly_matches_all_disjoint_transport_activations',True)
    check('crossed_exchange_never_deactivates_a_supported_disjoint_transport',True)
    check('no_other_disjoint_nonexchange_action_activated',True)
    check('both_permitted_and_forced_zero_local_cases_exist',all(counts[k]>0 for k in ('forbidden_by_transport_activation','passes_local_guard')))
    # Reproduce the last round's concrete forbidden exchange, without a quotient.
    first=cp.pick(base.BASE,'Ki',('A','C'));s=cp.step(base.BASE,first)
    r=raw.support(base.BASE,base.ROLES)[first];x=cp.pick(s,'Ki',('A','B'))
    check('prior_obstruction_excluded_by_formula',violations(s,r,x)==[('C','B','A')] and x not in support(s,r))
    check('initial_exchange_not_vacuously_removed',first in support(base.BASE,base.ROLES))
    t=cp.pick(s,'T',('C',))
    check('removing_guard_recovers_the_known_one_sided_square',
          raw.square(s,r,t,x,raw.support)[0]=='one_sided_positive_square' and
          raw.square(s,r,t,x,support)[0] is None)
    c=cp.step(base.BASE,cp.pick(base.BASE,'Ki',('A','B')))
    xc=cp.pick(c,'Ki',('A','C'))
    check('safe_exchange_with_coowned_same_role_partner_is_not_overexcluded',
          le(c,'B','A') and xc in support(c,base.ROLES))
    result=audit(support)
    # The old first-slot law uses extra routing data, but its supported native
    # histories project into this guarded menu. This does not fill every new edge.
    oldreps,_,_,_,_=raw.old.system(False)
    check('old_preferred_slot_support_embeds_after_forgetting_storage_order',all(
          a in support(st,rs) and support(st,rs)[a]==raw.canonical_roles(nr)
          for st,rs in oldreps for a,nr in raw.old.support(st,rs,False).items()))
    # Scope control: necessity is general; sufficiency was checked on the
    # prepared-boundary component, not on all conceivable owner diagrams.
    outside=((0,1,1,5,1),(('A',1),('B',2),('C',3),('D',4)))
    outside_roles=(('A','B'),('C','D'))
    ox=cp.pick(outside,'Ki',('A','C'));oy=cp.pick(outside,'Ki',('B','D'))
    ofail,opaths=raw.square(outside,outside_roles,ox,oy,support)
    check('arbitrary_boundary_generalization_rejected_by_control',
          raw.key(outside,outside_roles) not in {raw.key(s,r) for s,r,_ in envelope} and
          ofail=='one_sided_positive_square')
    outside_control={'state':outside,'roles':outside_roles,'a':ox,'b':oy,'failure':ofail,
                     'paths':opaths,'in_prepared_boundary_envelope':False,
                     'scope':'valid native owner diagram as a separately supplied boundary; not a reachable history of this benchmark'}
    graph=recurrence_graph() if result['support_gate_passes'] else None
    if graph:
        check('all_guarded_native_squares_routed_endpoints_and_shapes_pass',
              result['counts']['two_sided_positive']>0 and result['counts']['two_sided_zero']>0)
        check('positive_exchange_exchange_and_shared_owner_controls_nonvacuous',
              result['counts']['positive_squares_with_2_exchanges']>0 and
              result['counts']['positive_squares_sharing_an_owner']>0)
        check('every_closed_support_class_contains_charged_decisions_and_exchange',
              all(x['active_internal_edges']>0 for x in graph['charged_closed_classes']) and
              all(x['active_internal_edges']>0 for x in graph['exchange_closed_classes']))
    if result['witness']:
        w=result['witness'];s=base.BASE;r=raw.canonical_roles(base.ROLES)
        for a in w['prefix']:
            rr=support(s,r);assert a in rr;r=rr[a];s=cp.step(s,a)
        fail,paths=raw.square(s,r,w['a'],w['b'],support)
        check('new_failure_replays_without_interface_quotient',s==w['state'] and r==w['roles'] and fail==w['failure'] and paths==w['paths'])
    out={'status':('PASS slot-free guarded support only; no probability law' if result['support_gate_passes'] else
                   'Necessary owner guard derived; guard alone FAILS full support consistency'),
         'all_diagnostic_checks_pass':all(checks.values()),'checks':checks,
         'guard_formula':'for each unselected partner u: owner(u)<=owner(opposite selected) implies owner(u)<=owner(same-role selected)',
         'syntactic_envelope_interfaces':len(envelope),'local_classification_counts':dict(counts),
         'examples':examples,'guarded_candidate':result,'conditional_recurrence_graph':graph,
         'outside_component_control':outside_control,
         'probability_law_constructed':False,
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
                         ('support_exchange_owner_guard.py','support_unordered_exchange_support_gate.py',
                          'support_unordered_exchange_support_gate.json')},
         'scope':['guard is necessary for a positive exchange with the retained mandatory nonexchange menu',
                  'slot permutations are storage changes; core/spectator distinction remains supplied',
                  'ambient envelope is syntactic, not a valid all-partner process',
                  'guarded support sufficiency is restricted to histories from the supplied prepared boundary; outside-boundary control fails',
                  'full independent-order contract includes distinct carriers sharing an owner',
                  'no rate optimization, physical time, geometry or QG claim']}
    (HERE/'support_exchange_owner_guard.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
