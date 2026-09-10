"""Consolidation audit, not a new law or a replay of every upstream proof.

Check provenance, current support, native charge/column identities, and the
distinction between zero exchange and zero charge-sensitive selection.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import support_joint_regenerative_exchange_feasibility as model

HERE=Path(__file__).resolve().parent


def main():
    checks={}
    def check(name,condition):
        checks[name]=bool(condition)
        assert condition,name
    files=['support_regenerative_pair_component.json',
           'support_joint_regenerative_exchange_interval.json',
           'support_regenerative_operational_coordinates.json',
           'support_regenerative_boundary_classification.json',
           'support_regenerative_switch_off_continuation.json']
    provenance={}
    for name in files:
        data=json.loads((HERE/name).read_text())
        assert data['all_checks_pass']
        hashes=data.get('source_sha256',{})
        assert all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in hashes.items())
        provenance[name]={'recorded_checks_pass':True,'source_hashes_checked':len(hashes),
                          'sha256':hashlib.sha256((HERE/name).read_bytes()).hexdigest()}
    check('cited_results_pass_and_recorded_source_hashes_match',True)
    # The continuation result has no embedded source map; load the actual
    # certificate too, without claiming its tube inequalities were replayed.
    import gzip
    certname='support_regenerative_switch_off_continuation_certificate.json.gz'
    with gzip.open(HERE/certname,'rt',encoding='utf8') as f:cert=json.load(f)
    check('continuation_certificate_source_hashes_match',all(
          hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items()))
    provenance[certname]={'sha256':hashlib.sha256((HERE/certname).read_bytes()).hexdigest()}
    native=model.cp.local_audit()
    check('native_column_gauge_and_effect_audit_reruns',all(model.cp.checks.values()))
    census=model.census(False)
    check('current_support_and_marked_disjoint_squares_rerun',not census['witnesses'] and
          not census['counts'].get('role_endpoint_mismatches',0) and census['counts']['states']==64)
    reps,edges,rows,squares,balance=model.system(False)
    check('model_inventory_matches_current_law',len(edges)==185 and len(squares)==135 and len(balance)==16)
    endpoint=[];exchange=[]
    for e,(i,j,a,nr) in enumerate(edges):
        st,roles=reps[i]
        if a==model.ex.exchange(st,roles):endpoint.append(Q(0));exchange.append(e)
        else:
            core=set(a[1])<=set(roles[0])
            endpoint.append(model.base.component_row(st,roles[0 if core else 1],core)[a]/2)
    check('zero_exchange_endpoint_satisfies_all_scalar_equations',
          all(sum(endpoint[e] for e in row)==1 for row in rows) and
          all(endpoint[a]*endpoint[b]==endpoint[c]*endpoint[d] for a,b,c,d in squares) and
          all(endpoint[a]==2*endpoint[b] for a,b in balance))
    check('all_25_exchange_edges_zero_at_endpoint',len(exchange)==25 and all(endpoint[e]==0 for e in exchange))
    st,roles=reps[0]
    k=next(e for e in rows[0] if edges[e][2][0]=='Ki' and model.base.active(roles,edges[e][2]))
    f=next(e for e in rows[0] if edges[e][2][0]=='F' and model.base.active(roles,edges[e][2]))
    qa=(0,0);qb=(1,model.cp.neg(1))
    pa=endpoint[k]*model.cp.profile('Ki',qa,True)
    pb=endpoint[k]*model.cp.profile('Ki',qb,True)
    check('equal_total_charge_preparations_have_nonzero_endpoint_selection_contrast',
          model.cp.add(*qa)==model.cp.add(*qb)==0 and pa==Q(5,12) and pb==Q(257,768) and pa-pb==Q(21,256))
    for q in range(9):
        for z in range(9):
            assert endpoint[k]*model.cp.profile('Ki',(q,z),True)+endpoint[f]*model.cp.profile('F',(q,z),True)==Q(1,2)
    check('endpoint_core_aggregate_remains_state_independent',True)
    check('zero_profile_strength_control_erases_this_selection_contrast',
          endpoint[k]*model.cp.profile('Ki',qa,True,eps=Q(0))==
          endpoint[k]*model.cp.profile('Ki',qb,True,eps=Q(0)))
    # Every Ki column preserves the ordered live charges. The native gate
    # writes records; the distinct exchange routing changes future role use.
    check('unfiltered_Ki_preserves_each_live_charge_not_just_the_sum',all(
          model.cp.native('Ki',(q,z))==(((q,z),(q,z),Q(1)),) for q in range(9) for z in range(9)))
    out={'status':'mechanism consolidation audit; no new routing law installed',
         'all_checks_pass':all(checks.values()),'checks':checks,
         'endpoint_Ki_probabilities':{'zero_pair':str(pa),'nonzero_opposite_pair':str(pb),'difference':str(pa-pb)},
         'support_counts':census['counts'],'native_counts':dict(native),'provenance':provenance,
         'scope':['finite support/native identities rerun; full historical proofs not independently re-audited',
                  'continuation source hashes checked; rational tube verification was completed in preceding round, not repeated here',
                  'contrast uses full-input-domain matched-total charge states; no internal observer access or late-time contrast theorem',
                  'zero-profile-strength control is algebraic, not a newly certified two-parameter family',
                  'the proposed port-unbiased support test is specified in the report and has not been run'],
         'source_sha256':{'support_regenerative_mechanism_audit.py':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}}
    (HERE/'support_regenerative_mechanism_audit.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('provenance','source_sha256')},indent=2))


if __name__=='__main__':main()
