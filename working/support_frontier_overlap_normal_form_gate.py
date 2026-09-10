"""Two-birth normal form and three-birth overlap audit, no new horizon."""
from collections import defaultdict,Counter
from fractions import Fraction as Q
from itertools import combinations,permutations
from pathlib import Path
import hashlib
import json
import support_frontier_positive_budget_gate as budget
import support_frontier_preservation_contract_gate as passport
graph,prior,ratios=budget.graph,budget.prior,budget.prev
HERE=Path(__file__).resolve().parent


def components(n,pairs):
    adj=[set() for _ in range(n)]
    for i,j in pairs:adj[i].add(j);adj[j].add(i)
    parts=[];seen=set()
    for i in range(n):
        if i in seen:continue
        todo=[i];seen.add(i);part=[]
        while todo:
            u=todo.pop();part.append(u)
            for v in adj[u]-seen:seen.add(v);todo.append(v)
        parts.append(part)
    return parts


def main():
    data=budget.setup();states,edges,levels=graph.build(data['base'],depth=6)
    assert levels[:6]==data['levels']
    source=HERE/'support_frontier_joint_earlier_gate.json';raw=source.read_bytes();saved=json.loads(raw)
    h=dict(data['h'])
    for grade,field in [(4,'fourth_H'),(5,'fifth_H'),(6,'sixth_H')]:
        h.update(zip(levels[grade],map(Q,saved['candidate_test'][field])))
    links={d:ratios.ratio_graph(states,edges,levels,d,data['size'])[2] for d in range(2,7)}
    passport.verify(h,edges,levels,links,6)
    children={p:{a[:2]:x for a,x in row} for p,row in edges.items()}
    assert all(len(children[p])==len(row) for p,row in edges.items())
    menus={p:[a for a,x in row] for p,row in edges.items()}
    location={x:(d,i) for d,level in enumerate(levels) for i,x in enumerate(level)}
    chi={};pair_sets={};stats=[];two_carrier_isolates=Counter();budget_min=None
    for grade in range(5):
        pair_count=0;parents=0
        for p in levels[grade]:
            actions=menus[p];pairs=[(i,j) for i,j in combinations(range(len(actions)),2) if prior.independent(actions[i],actions[j])]
            pair_sets[p]=set(pairs);m=len(states[p][0][1])
            parts=components(len(actions),pairs)
            nontrivial=[part for part in parts if len(part)>1]
            assert len(nontrivial)==(1 if m>=2 else 0)
            if m>=3:assert len(parts)==1
            elif m==2:
                for part in parts:
                    if len(part)==1:
                        a=actions[part[0]];assert len(a[1])==2;two_carrier_isolates[a[0]]+=1
            values=set()
            for i,j in pairs:
                a,c=actions[i],actions[j];xa=children[p][a[:2]];xc=children[p][c[:2]]
                ac=children[xa][c[:2]];ca=children[xc][a[:2]];assert ac==ca
                value=h[p]*h[ac]/(h[xa]*h[xc]);values.add(value)
            if not pairs:continue
            assert len(values)==1,(location[p],values)
            chi[p]=next(iter(values));parents+=1;pair_count+=len(pairs)
            for i,a in enumerate(actions):
                xa=children[p][a[:2]]
                inherited={c[:2] for j,c in enumerate(actions) if i!=j and prior.independent(a,c)}
                S=sum(h[children[p][c]]/h[p] for c in inherited)
                actual=sum(h[x]/h[xa] for action,x in edges[xa] if action[:2] not in inherited)
                assert actual==1-chi[p]*S>0
                # At least one transport on a newborn output is dependent.
                assert any(action[0]=='T' and action[:2] not in inherited for action,x in edges[xa])
                if S:
                    slack=1/ S-chi[p]
                    if budget_min is None or slack<budget_min[0]:budget_min=(slack,location[p],i)
        stats.append({'grade':grade,'parents_with_diamonds':parents,'independent_pairs':pair_count})
    cube_stats=[];wide_rows=0;threshold_control=None;global_cube_edges=defaultdict(set)
    for grade in range(4):
        triples=0
        for p in levels[grade]:
            actions=menus[p];pair=pair_sets[p];cube_edges=set()
            for ids in combinations(range(len(actions)),3):
                if not all(tuple(sorted(ij)) in pair for ij in combinations(ids,2)):continue
                cube_edges.update(combinations(ids,2));triples+=1
                endpoints=[]
                for order in permutations(ids):
                    x=p
                    for i in order:x=children[x][actions[i][:2]]
                    endpoints.append(x)
                assert len(set(endpoints))==1
                successors=[children[p][actions[i][:2]] for i in ids]
                global_cube_edges[grade+1].update(tuple(sorted(pair)) for pair in combinations(successors,2))
                assert len({chi[x] for x in successors})==1
                product=chi[p]**2*chi[successors[0]]
                for x in successors:product*=h[x]/h[p]
                assert h[endpoints[0]]/h[p]==product
            m=len(states[p][0][1]);parts=components(len(actions),cube_edges)
            if m>=4:
                assert len(parts)==1
                assert len({chi[children[p][a[:2]]] for a in actions})==1
                wide_rows+=1
            if m==3:
                unary={i for i,a in enumerate(actions) if len(a[1])==1}
                assert any(set(part)==unary for part in parts)
                assert all(len(part)==1 for part in parts if set(part)!=unary)
                values={chi[children[p][a[:2]]] for a in actions}
                if len(values)>1 and threshold_control is None:
                    threshold_control={'parent':location[p],'marks':states[p][1],
                                       'child_chi':[[a[0],list(a[1]),str(chi[children[p][a[:2]]])] for a in actions]}
        cube_stats.append({'grade':grade,'independent_triples':triples})
    normal_forms=[]
    for terminal_grade in range(2,7):
        base_grade=terminal_grade-2
        nodes=[x for x in levels[base_grade] if x in chi];index={x:i for i,x in enumerate(nodes)}
        pairs=[(index[a],index[b]) for a,b in global_cube_edges[base_grade]]
        parts=components(len(nodes),pairs);component={nodes[i]:j for j,part in enumerate(parts) for i in part}
        tags={};factors={};representations=0
        for x in nodes:
            actions=menus[x]
            for i,j in pair_sets[x]:
                xa=children[x][actions[i][:2]];xb=children[x][actions[j][:2]]
                y=children[xa][actions[j][:2]]
                tag=('shared',component[x]);factor=h[xa]*h[xb]/h[x]
                if y in tags:
                    assert tags[y]==tag and factors[y]==factor
                tags[y]=tag;factors[y]=factor;representations+=1
        private=0
        for i,y in enumerate(levels[terminal_grade]):
            maximal=len(graph.maxima(states[y][0],data['size']))
            if y not in tags:
                assert maximal==1
                tags[y]=('private',i);factors[y]=Q(1);private+=1
            else:assert maximal>=2
        terminal,index_t,links_t=ratios.ratio_graph(states,edges,levels,terminal_grade,data['size'])
        comp,scale,oldparts,conflicts=ratios.scales_for(terminal,links_t,h);assert not conflicts
        forward={};reverse={};scale_factors={}
        for i,y in enumerate(terminal):
            tag=tags[y];ci=comp[i]
            assert tag not in forward or forward[tag]==ci
            assert ci not in reverse or reverse[ci]==tag
            forward[tag]=ci;reverse[ci]=tag
            ratio=factors[y]/scale[i]
            assert ci not in scale_factors or scale_factors[ci]==ratio
            scale_factors[ci]=ratio
        assert len(parts)+private==len(oldparts)==len(forward)
        core=0;forced={};outside=[]
        for p in levels[terminal_grade-1]:
            row=defaultdict(Q)
            for a,x in edges[p]:row[tags[x]]+=factors[x]
            has_private=any(tag[0]=='private' for tag in row)
            assert has_private==(len(graph.maxima(states[p][0],data['size']))<=2)
            if not has_private:
                core+=1;assert len(row)==1
                tag,coefficient=next(iter(row.items()));demand=h[p]/coefficient
                assert tag not in forced or forced[tag]==demand
                forced[tag]=demand
            else:outside.append((p,row))
        assert all(h[p]-sum(c*forced[tag] for tag,c in row.items() if tag in forced)>0 for p,row in outside)
        normal_forms.append({'terminal_grade':terminal_grade,'diamond_base_vertices':len(nodes),
                             'cube_graph_edges':len(pairs),'shared_chi_components':len(parts),
                             'private_single_maximum_endpoints':private,'ratio_components':len(oldparts),
                             'core_parent_rows':core,'forced_shared_components':len(forced),
                             'free_shared_components':len(parts)-len(forced),
                             'private_successor_iff_at_most_two_new_maxima':True,
                             'diamond_representations_checked':representations,
                             'all_pair_deletion_formulas_agree':True,
                             'exact_partition_and_factor_equivalence_to_full_ratio_graph':True})
    # A ratio-only positive control is intentionally NOT a normalized model.
    alternative={y:factors[y]*(Q(tags[y][1]+1,len(parts)+1) if tags[y][0]=='shared'
                              else Q(tags[y][1]%7+1,10**9)) for y in terminal}
    assert min(alternative.values())>0
    assert all(alternative[terminal[v]]*h[xa]==alternative[terminal[u]]*h[xb]
               for u,v,xa,xb in links_t)
    normalization_failures=sum(sum(alternative[x] for a,x in edges[p])!=h[p] for p in levels[5])
    assert normalization_failures>0
    # Deliberately strong local-state equality: exact causet and live registers,
    # but without the operation marks. No graph-isomorphism heuristic is used.
    grouped=defaultdict(list)
    for p,value in chi.items():grouped[(location[p][0],states[p][0])].append((p,value))
    archive_control=None
    for group in grouped.values():
        if len({v for p,v in group})<2:continue
        a,va=group[0];b,vb=next((p,v) for p,v in group if v!=va)
        assert states[a][0]==states[b][0] and states[a][1]!=states[b][1]
        assert set(children[a])==set(children[b])
        archive_control={'parents':[location[a],location[b]],'chi':[str(va),str(vb)],
                         'marks_A':states[a][1],'marks_B':states[b][1],
                         'same_full_causet_and_live_registers':True,'same_enabled_action_signatures':True}
        break
    coarse=defaultdict(set)
    for p,value in chi.items():coarse[(location[p][0],len(states[p][0][1]))].add(value)
    assert threshold_control is not None
    result={'source_sha256':hashlib.sha256(raw).hexdigest(),'two_birth':stats,'three_birth':cube_stats,
            'ratio_normal_form':normal_forms,
            'wide_parent_rows_with_one_child_chi':wide_rows,'two_carrier_isolated_binary_actions':dict(two_carrier_isolates),
            'three_carrier_threshold_counterexample':threshold_control,
            'unmarked_state_counterexample':archive_control,
            'grade_and_live_count_distinct_chi':[{'grade':d,'live_count':m,'distinct':len(v)} for (d,m),v in sorted(coarse.items())],
            'minimum_upper_bound_gap':{'value':str(budget_min[0]),'parent':budget_min[1],'action_index':budget_min[2]},
            'root_chi':str(chi[levels[0][0]]),
            'ratio_only_control':{'all_sixth_ratio_generators_exact':True,'all_terminal_values_positive':True,
                                  'failed_harmonic_rows':normalization_failures,'not_a_normalized_growth_model':True},
            'checks':{'saved_positive_witness_reverified':True,'all_native_independence_graphs_match_proved_structure':True,
                      'one_chi_per_parent_with_independent_pairs':True,'all_dependent_budget_identities_exact_and_positive':True,
                      'every_cube_has_one_full_marked_endpoint':True,'all_cube_chi_equalities_and_triple_weights_exact':True,
                      'four_carrier_successor_chi_rigidity':True,'three_carrier_countercontrol':threshold_control is not None,
                      'square_cube_normal_form_matches_every_ratio_component_through_six':True,
                      'all_core_rows_single_shared_component_and_other_rows_have_private_successors':True,
                      'normal_form_does_not_automatically_normalize':normalization_failures>0,
                      'same_unmarked_state_different_chi_control':archive_control is not None,
                      'no_seventh_grade':len(levels)==7,'source_unchanged':source.read_bytes()==raw}}
    assert all(result['checks'].values())
    result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE/'support_frontier_overlap_normal_form_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('DIAMONDS',stats,'CUBES',cube_stats,'WIDE',wide_rows,flush=True)
    print('THRESHOLD CONTROL',threshold_control,flush=True)
    print('ARCHIVE CONTROL',archive_control,flush=True)
    print('RATIO NORMAL FORM',normal_forms,flush=True)


if __name__=='__main__':main()
