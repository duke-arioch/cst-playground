"""Consolidate finite existence and audit preservation without a seventh grade."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import support_frontier_positive_budget_gate as budget
graph,prior=budget.graph,budget.prior
ratios=budget.prev
HERE=Path(__file__).resolve().parent


def read(name):
    path=HERE/name;raw=path.read_bytes()
    return json.loads(raw),{'path':name,'sha256':hashlib.sha256(raw).hexdigest()}


def verify(h,edges,levels,links,depth):
    assert all(h[x]>0 for level in levels[:depth+1] for x in level)
    assert all(sum(h[x] for _,x in edges[p])==h[p] for level in levels[:depth] for p in level)
    assert all(h[levels[d][v]]*h[xa]==h[levels[d][u]]*h[xb]
               for d in range(2,depth+1) for u,v,xa,xb in links[d])


def main():
    data=budget.setup()
    states,edges,levels=graph.build(data['base'],depth=6)
    assert levels[:6]==data['levels']
    joint,joint_source=read('support_frontier_joint_earlier_gate.json')
    assert joint['verification']['all_harmonic_rows_and_spectator_ratios_exact_through_grade']==6
    links={d:ratios.ratio_graph(states,edges,levels,d,data['size'])[2] for d in range(2,7)}
    h=dict(data['h'])
    candidate=joint['candidate_test']
    for d,field in [(4,'fourth_H'),(5,'fifth_H'),(6,'sixth_H')]:
        values=list(map(Q,candidate[field]));assert len(values)==len(levels[d])
        h.update(zip(levels[d],values))
    verify(h,edges,levels,links,6)
    root_H=h[levels[0][0]];assert root_H>0
    assert all(h[x]==data['h'][x] for level in levels[:4] for x in level)
    ledger=[];multiplicity={levels[0][0]:1}
    for d in range(7):
        item={'grade':d,'endpoints':len(levels[d]),'minimum_endpoint_H':str(min(h[x] for x in levels[d])),
              'maximum_endpoint_H':str(max(h[x] for x in levels[d]))}
        if d:
            fresh=defaultdict(int)
            for p in levels[d-1]:
                for _,x in edges[p]:fresh[x]+=multiplicity[p]
            multiplicity=dict(fresh)
            transitions=[(h[x]/h[p],p,x) for p in levels[d-1] for _,x in edges[p]]
            pmin,p,x=min(transitions,key=lambda a:a[0])
            item.update(transitions=len(transitions),minimum_conditional_probability=str(pmin),
                        minimum_probability_parent=levels[d-1].index(p),
                        minimum_probability_child=levels[d].index(x))
        endpoint_mass=sum(multiplicity[x]*h[x] for x in levels[d])
        assert endpoint_mass==root_H
        item.update(history_count=sum(multiplicity.values()),maximum_history_multiplicity=max(multiplicity.values()),
                    raw_sum_of_H=str(sum(h[x] for x in levels[d])),
                    normalized_endpoint_mass=str(endpoint_mass/root_H))
        ledger.append(item)
    print('FINITE PASSPORT',ledger,flush=True)

    # Convexity control: both fifth tables share all data through grade four.
    same=dict(h)
    same.update(zip(levels[5],map(Q,joint['pre_fifth_reallocation_candidate']['fifth_H'])))
    verify(same,edges,levels,links,5)
    midpoint_same={x:(h[x]+same[x])/2 for level in levels[:6] for x in level}
    verify(midpoint_same,edges,levels,links,5)
    assert any(h[x]!=same[x] for x in levels[5])

    # Nonconvexity control: two complete valid fifth prefixes with different H4.
    old,old_source=read('support_three_front_extension_gate.json')
    witness=old['exact_witness']
    assert witness['terminal_index_sha256']==hashlib.sha256(repr(levels[5]).encode()).hexdigest()
    other=dict(data['h']);other.update(zip(levels[5],map(Q,witness['terminal_H'])))
    verify(other,edges,levels,links,5)
    mid={x:(h[x]+other[x])/2 for level in levels[:6] for x in level}
    assert min(mid.values())>0
    assert all(sum(mid[x] for _,x in edges[p])==mid[p] for level in levels[:5] for p in level)
    failures=defaultdict(int);first=None
    for d in range(2,6):
        for u,v,xa,xb in links[d]:
            ac,bc=levels[d][u],levels[d][v]
            residual=mid[bc]*mid[xa]-mid[ac]*mid[xb]
            if not residual:continue
            failures[d]+=1
            if first is None:
                cross=h[bc]*other[xa]+other[bc]*h[xa]-h[ac]*other[xb]-other[ac]*h[xb]
                assert residual==cross/4
                first={'grade':d,'indices':{'ac':u,'bc':v,'a':levels[d-1].index(xa),'b':levels[d-1].index(xb)},
                       'witness_A':{k:str(h[x]) for k,x in [('ac',ac),('bc',bc),('a',xa),('b',xb)]},
                       'witness_B':{k:str(other[x]) for k,x in [('ac',ac),('bc',bc),('a',xa),('b',xb)]},
                       'midpoint_polynomial_residual':str(residual),
                       'mixture_cross_coefficient':str(cross),
                       'midpoint_spectator_odds_ratio':str((mid[bc]/mid[ac])/(mid[xb]/mid[xa]))}
    assert first is not None and set(failures)=={5}
    print('MIXTURE FAILURE',dict(failures),first,flush=True)

    # This is a transparent logical control, not another native growth model:
    # finite strict solutions to 0<x<=1/N have only x=0 as a common limit.
    collapse=[{'N':n,'positive_choice':str(Q(1,2*n)),'allowed_upper_bound':str(Q(1,n))}
              for n in (1,2,10,100,1000)]
    assert all(0<Q(r['positive_choice'])<=Q(r['allowed_upper_bound']) for r in collapse)
    excluded,excluded_source=read('support_frontier_sixth_budget_freedom_gate.json')
    assert Q(excluded['obstruction']['universal_forced_probability_mass'])>1
    result={'sources':[joint_source,old_source,excluded_source],
            'scope':'unit-weight scalar marked native growth above the fixed four-event prepared boundary',
            'finite_witness':{'maximum_grade':6,'prepared_boundary_H':str(root_H),'ledger':ledger,'all_harmonic_rows':sum(len(l) for l in levels[:6]),
                              'ratio_generators_by_grade':{str(d):len(links[d]) for d in links}},
            'fixed_past_midpoint':{'two_distinct_fifth_tables':True,'all_equations_preserved':True},
            'varying_past_midpoint':{'both_endpoints_valid_through_grade':5,'harmonic_and_positive':True,
                                    'failed_ratio_generators_by_grade':dict(failures),'exact_counterexample':first},
            'strict_limit_logical_control':{'synthetic_not_native':True,'finite_examples':collapse,
                                            'constraint_family':'0 < x <= 1/N for all N; no positive common solution'},
            'existing_nonextendable_control':{'scope':'previous repaired fourth table, not current sixth witness',
                                             'universal_forced_probability_mass':excluded['obstruction']['universal_forced_probability_mass']},
            'claims':{'finite_positive_sixth_witness':'verified',
                      'fixed_past_one_layer_convexity':'elementary linear-algebra proof plus exact control',
                      'full_prefix_family_convex':'refuted by exact native counterexample',
                      'all_depth_nonnegative_existence':'conditional on compatible finite feasibility at every horizon',
                      'all_depth_full_support_existence':'open; requires a horizon-independent positive floor for each fixed finite coordinate or another extension argument',
                      'seventh_grade_extension_of_this_witness':'untested'},
            'checks':{'all_saved_sixth_rows_and_ratios_exact':True,'conditional_root_probability_one':root_H/root_H==1,
                      'saved_earliest_grades_unchanged':True,'fixed_past_convexity_control':True,
                      'varying_past_nonconvexity_control':True,'mixture_residual_identity_exact':True,
                      'history_multiplicity_weighted_endpoint_mass_one_at_every_grade':True,
                      'no_seventh_grade_built':len(levels)==7,
                      'source_files_unchanged':all(hashlib.sha256((HERE/s['path']).read_bytes()).hexdigest()==s['sha256'] for s in [joint_source,old_source,excluded_source])}}
    assert all(result['checks'].values())
    result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE/'support_frontier_preservation_contract_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':main()
