"""Rebuild a positive H6 and directly check every seventh core load."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import support_frontier_next_overlap_gate as gate
import support_frontier_reserved_slack_gate as reserved

HERE=Path(__file__).resolve().parent


def main():
    source=HERE/'support_frontier_joint_next_feasibility_gate.json'
    raw=source.read_bytes();solution=json.loads(raw)
    compilepath=HERE/'support_frontier_joint_next_core_gate.json'
    compileraw=compilepath.read_bytes();compiled=json.loads(compileraw)
    assert solution['source_sha256']==hashlib.sha256(compileraw).hexdigest()
    assert solution['joint_positive_feasibility_certified']
    oldpath=HERE/'support_frontier_joint_earlier_gate.json'
    oldraw=oldpath.read_bytes();old=json.loads(oldraw)
    assert compiled['source_sha256']==hashlib.sha256(oldraw).hexdigest()
    data=gate.budget.setup()
    states,edges,levels=gate.graph.build(data['base'],depth=6)
    size=data['size']
    h=dict(data['h'])
    h.update(zip(levels[4],map(Q,old['candidate_test']['fourth_H'])))
    h.update(zip(levels[5],map(Q,solution['exact_positive_witness']['fifth_H'])))
    links={n:gate.ratios.ratio_graph(states,edges,levels,n,size)[2] for n in range(2,7)}
    gate.cube.overlap.passport.verify(h,edges,levels,links,5)
    sixth,summary=reserved.extend(states,edges,levels,6,size,h,reserve=Q(1,2))
    assert sixth is not None and summary['status']=='positive_extension'
    h.update(sixth)
    gate.cube.overlap.passport.verify(h,edges,levels,links,6)
    print('POSITIVE SIXTH RECONSTRUCTED',summary,flush=True)
    children={p:{a[:2]:y for a,y in row} for p,row in edges.items()}
    records={r['parent']:r for r in compiled['core_records']}
    assert len(records)==sum(len(gate.graph.maxima(states[p][0],size))>=3 for p in levels[6])
    loads={};counts=defaultdict(int);actions=0
    for pi,record in records.items():
        p=levels[6][pi]
        state,marks=states[p]
        maxima=gate.graph.maxima(state,size)
        contexts={c:gate.deleted_key(p,(c,),states,size) for c in maxima}
        load=Q(0)
        # Direct native menu and transferred probabilities: no polynomial row
        # or symbolic component scale is used to compute the load.
        for a in gate.prior.menu(state):
            c=next(c for c in maxima if c not in a[2])
            x=contexts[c]
            y=children[x][a[:2]]
            load+=h[y]/h[x]
            actions+=1
        d,vertices=gate.coeff(p,states,size,h)
        assert load==3-d*h[p]>0
        group=record['future_component']
        assert group not in loads or loads[group]==load,(pi,group)
        loads[group]=load;counts[group]+=1
        if sum(counts.values())%1000==0:
            print('DIRECT CORE ROWS',sum(counts.values()),flush=True)
    # Preserve a reproducible fingerprint, not a second enormous terminal array.
    digest=hashlib.sha256()
    for x in levels[6]:
        digest.update((str(h[x])+'\n').encode())
    out={'solution_sha256':hashlib.sha256(raw).hexdigest(),
         'compilation_sha256':hashlib.sha256(compileraw).hexdigest(),
         'earlier_source_sha256':hashlib.sha256(oldraw).hexdigest(),
         'sixth_reconstruction':summary,'sixth_values_sha256':digest.hexdigest(),
         'seventh_core_direct_check':{'rows':len(records),'transferred_action_terms':actions,
             'groups':[{'component':c,'rows':counts[c],'load':str(v),'required_chi':str(1/v)} for c,v in sorted(loads.items())],
             'all_direct_load_agreements_exact':True},
         'scope':{'positive_prefix_through_grade':6,'complete_seventh_core_equalities':True,
                  'seventh_budgets_not_tested':True,'no_seventh_states':True,
                  'sixth_table_reconstructible_not_duplicated_in_json':True},
         'checks':{'all_equations_through_six_exact':True,'all_sixth_values_strictly_positive':True,
                   'every_seventh_core_row_checked_from_native_action_probabilities':True,
                   'direct_loads_equal_product_formula':True,'all_six_future_core_groups_agree':len(loads)==6,
                   'sources_unchanged':raw==source.read_bytes() and compileraw==compilepath.read_bytes() and oldraw==oldpath.read_bytes()},
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert all(out['checks'].values())
    (HERE/'support_frontier_joint_next_replay_gate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('DIRECT NEXT CORE PASS',len(records),'ROWS',actions,'ACTIONS',flush=True)


if __name__=='__main__':
    main()
