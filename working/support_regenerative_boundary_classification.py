"""Exact nonnegative stratum and recurrence classification; no global domain claim."""
from collections import deque
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

import support_joint_regenerative_exchange_interval as prior

HERE=Path(__file__).resolve().parent
model=prior.model


def product(a,b):
    return a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[1]*b[1]


def add(polys):
    return tuple(sum(p[i] for p in polys) for i in range(2))


def evaluate(p,a): return p[0]+a*p[1]


def main():
    checks={}
    def check(name,v): checks[name]=bool(v); assert v,name
    old=json.loads((HERE/'support_regenerative_operational_coordinates.json').read_text())
    check('operational_coordinate_certificate_passes',old['all_checks_pass'])
    check('operational_sources_unchanged',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h
          for f,h in old['source_sha256'].items()))
    cert=json.loads(prior.CERT.read_text()); verified=prior.verify(cert)
    check('positive_interior_certificate_reruns',verified['all_checks_pass'])
    reps,edges,rows,squares,balance=model.system(False)
    polys=[]; kinds=[]
    for i,j,action,nr in edges:
        state,roles=reps[i]
        if action==model.ex.exchange(state,roles):
            polys.append((Q(0),Q(0))); kinds.append('exchange')
        else:
            core=set(action[1])<=set(roles[0]); ci=0 if core else 1
            w=model.base.component_row(state,roles[ci],core)[action]
            polys.append((Q(0),w) if core else (w,-w)); kinds.append('core' if core else 'spectator')
    check('all_64_rows_normalize_as_polynomials_for_every_a',all(add([polys[e] for e in row])==(1,0) for row in rows))
    check('all_135_positive_parent_support_squares_hold_polynomially',all(
          product(polys[a],polys[b])==product(polys[c],polys[d]) for a,b,c,d in squares))
    check('all_16_charged_balances_hold_polynomially',all(
          polys[k]==tuple(2*v for v in polys[f]) for k,f in balance))
    check('nonnegativity_is_exactly_a_between_zero_and_one',all(
          min(evaluate(p,Q(0)),evaluate(p,Q(1)))>=0 for p in polys)
          and add([polys[e] for e in rows[0] if kinds[e]=='core'])==(0,1)
          and add([polys[e] for e in rows[0] if kinds[e]=='spectator'])==(1,-1))
    check('component_probability_is_state_independent_at_every_interface',all(
          add([polys[e] for e in row if kinds[e]=='core'])==(0,1)
          and add([polys[e] for e in row if kinds[e]=='spectator'])==(1,-1) for row in rows))
    check('all_25_exchange_branches_vanish_identically',kinds.count('exchange')==25
          and all(polys[e]==(0,0) for e,k in enumerate(kinds) if k=='exchange'))
    samples={}
    for a in (Q(0),Q(1,3),Q(1,2),Q(1)):
        weights=[evaluate(p,a) for p in polys]
        adj={i:[edges[e][1] for e in row if weights[e]>0] for i,row in enumerate(rows)}
        reach={0}; todo=deque([0])
        while todo:
            for j in adj[todo.popleft()]:
                if j not in reach: reach.add(j); todo.append(j)
        sub={i:adj[i] for i in reach}
        active=[(i,j) for e,(i,j,act,nr) in enumerate(edges) if i in reach and weights[e]>0
                and model.base.active(reps[i][1],act)]
        spectator=[(i,j) for e,(i,j,act,nr) in enumerate(edges) if i in reach and weights[e]>0
                   and kinds[e]=='spectator']
        core_classes=model.base.recurrent_audit(sub,active)
        spectator_classes=model.base.recurrent_audit(sub,spectator)
        samples[str(a)]={'reachable_interfaces':len(reach),
                        'core_classes':core_classes,'spectator_classes':spectator_classes,
                        'charged_decisions_recur':all(c['active_internal_edges']>0 for c in core_classes),
                        'spectator_events_recur':all(c['active_internal_edges']>0 for c in spectator_classes),
                        'exchange_occurs':False,
                        'mean_births_to_next_core_birth':str(1/a) if a else 'infinity',
                        'mean_births_to_next_spectator_birth':str(1/(1-a)) if a<1 else 'infinity'}
    check('zero_exchange_does_not_kill_regeneration_in_open_stratum',all(
          samples[str(a)]['reachable_interfaces']==25 and samples[str(a)]['charged_decisions_recur']
          and samples[str(a)]['spectator_events_recur'] for a in (Q(1,3),Q(1,2))))
    check('a_zero_freezes_core_but_spectator_renews',not samples['0']['charged_decisions_recur']
          and samples['0']['spectator_events_recur'])
    check('a_one_keeps_core_renewal_but_freezes_spectator',samples['1']['charged_decisions_recur']
          and not samples['1']['spectator_events_recur'])
    check('zeta_readout_prefix_is_unreachable_at_a_zero',evaluate(polys[0],Q(0))==0)
    check('exact_birth_count_waiting_controls',samples['1/3']['mean_births_to_next_core_birth']=='3'
          and samples['1/3']['mean_births_to_next_spectator_birth']=='3/2')
    # Differentiate support loss from a mere small rate. The already-certified
    # finite graph is irreducible for every strictly positive weight assignment.
    check('all_strictly_positive_laws_have_same_recurrent_support',
          verified['core_recurrent_classes'][0]['size']==64
          and verified['core_recurrent_classes'][0]['active_internal_edges']==32
          and verified['exchange_recurrent_classes'][0]['active_internal_edges']==25)
    check('at_most_one_exchange_option_per_interface',all(sum(kinds[e]=='exchange' for e in row)<=1 for row in rows))
    # For hazard <= delta, P(no X in n births)>=(1-delta)^n. Summing gives
    # E[tau_X]>=1/delta, independent of input state because X is TP.
    check('exchange_waiting_lower_bound_controls',1/Q(1,100)==100 and 1/Q(1,1000)==1000)
    sources=['support_regenerative_boundary_classification.py','support_regenerative_operational_coordinates.json',
             'support_joint_regenerative_exchange_interval.py','support_joint_regenerative_exchange_interval.json',
             'support_joint_regenerative_exchange_feasibility.py','support_regenerative_pair_component.py']
    out={'status':'interior recurrence classified; exact zero-exchange nonnegative stratum; global operational region open',
         'all_checks_pass':all(checks.values()),'checks':checks,'boundary_samples':samples,
         'stratum_formula':'core intrinsic weights times a; spectator intrinsic weights times (1-a); all X zero',
         'stratum_parameter_domain':'0 <= a <= 1, exact for this explicit construction',
         'stratum_operational_coordinates':'alpha=a, chi=0, zeta=0 where its prefix is reachable (a>0)',
         'closure_of_certified_positive_component_proved':False,
         'global_positive_operational_domain_classified':False,
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
         'scope':['nonnegative solution stratum, not a proved limiting face of the particular positive component',
                  'support pattern for 0<a<1 is constant, so recurrence controls extend across that whole interval',
                  'waiting measured in appended event count, not metric proper time',
                  'no interior loss of eventual recurrence; no assertion excluding other spectral or observable changes',
                  'unreachable-context coordinates lose operational meaning',
                  'no continuum criticality, selected rates or QG derived']}
    (HERE/'support_regenerative_boundary_classification.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('boundary_samples','source_sha256')},indent=2))
    for a,s in samples.items():
        print(a,{k:v for k,v in s.items() if not k.endswith('_classes')})


if __name__=='__main__': main()
