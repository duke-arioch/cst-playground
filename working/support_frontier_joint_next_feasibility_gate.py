"""Joint exact equalities and certified positive feasibility of next core gate."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

HERE=Path(__file__).resolve().parent


def unpack(row):
    return {int(j):Q(c) for j,c in row if Q(c)}


def evaluate(row,z):
    return sum((c*(Q(1) if j==-1 else z[j]) for j,c in row.items()),Q(0))


def eliminate(rows):
    frequency=Counter(j for row in rows for j in row if j!=-1)
    rank={j:i for i,j in enumerate(sorted(frequency,key=lambda j:(frequency[j],-j)))}
    echelon,provenance={},{}
    for i,original in enumerate(rows):
        row=dict(original);proof={i:Q(1)}
        while any(j!=-1 for j in row):
            pivot=min((j for j in row if j!=-1),key=rank.get)
            factor=row[pivot]
            if pivot not in echelon:
                echelon[pivot]={j:c/factor for j,c in row.items()}
                provenance[pivot]={k:c/factor for k,c in proof.items()}
                break
            for j,c in echelon[pivot].items():
                row[j]=row.get(j,Q(0))-factor*c
                if not row[j]:del row[j]
            for k,c in provenance[pivot].items():
                proof[k]=proof.get(k,Q(0))-factor*c
                if not proof[k]:del proof[k]
        else:
            if row:
                assert set(row)=={-1}
                proof={k:c/row[-1] for k,c in proof.items()}
                reconstructed=defaultdict(Q)
                for k,c in proof.items():
                    for j,v in rows[k].items():reconstructed[j]+=c*v
                assert {j:c for j,c in reconstructed.items() if c}=={-1:Q(1)}
                return None,{'inconsistent_at_row':i,'row_combination':{str(k):str(c) for k,c in proof.items()},
                             'exact_reconstructed_constant':'1'}
    ordered=sorted(echelon,key=rank.get)
    return [(j,echelon[j]) for j in ordered],None


def main():
    source=HERE/'support_frontier_joint_next_core_gate.json'
    raw=source.read_bytes();saved=json.loads(raw)
    assert saved['scope']['complete_seventh_core_equality_compilation']
    assert saved['full_seventh_core_census']['all_conditions_affine']
    normalization=list(map(unpack,saved['fifth_harmonic_rows']))
    future=[unpack(c['affine_row']) for c in saved['conditions']]
    rows=normalization+future
    old_ech,bad=eliminate(normalization);assert bad is None
    echelon,conflict=eliminate(rows)
    result={'source_sha256':hashlib.sha256(raw).hexdigest(),
            'normalization_rows':len(normalization),'next_core_conditions':len(future),
            'normalization_rank':len(old_ech),'joint_equalities_consistent':conflict is None,
            'equality_contradiction':conflict,'joint_rank':len(echelon) if echelon is not None else None}
    print('EQUALITY AUDIT',result,flush=True)
    if conflict is None:
        seed=list(map(Q,saved['fifth_component_seed']));n=len(seed)
        budgets=[unpack(b['row']) for b in saved['sixth_budget_rows']]
        margins=[Q(b['seed_margin']) for b in saved['sixth_budget_rows']]
        assert all(evaluate(b,seed)==m>0 for b,m in zip(budgets,margins))
        rr,cc,vv,bb=[],[],[],[]
        for i,row in enumerate(rows):
            scale=sum(abs(c)*(Q(1) if j==-1 else seed[j]) for j,c in row.items())
            assert scale>0
            for j,c in row.items():
                if j!=-1:rr.append(i);cc.append(j);vv.append(float(c*seed[j]/scale))
            bb.append(float(-row.get(-1,Q(0))/scale))
        Aeq=coo_matrix((vv,(rr,cc)),shape=(len(rows),n+1)).tocsr()
        rr,cc,vv,ub=[],[],[],[]
        for i,(row,margin) in enumerate(zip(budgets,margins)):
            scale=sum(abs(c)*seed[j] for j,c in row.items())
            for j,c in row.items():rr.append(i);cc.append(j);vv.append(float(-c*seed[j]/scale))
            rr.append(i);cc.append(n);vv.append(float(margin/scale));ub.append(0.)
        offset=len(budgets)
        for j in range(n):
            rr.extend((offset+j,offset+j));cc.extend((j,n));vv.extend((-1.,1.));ub.append(0.)
        Aub=coo_matrix((vv,(rr,cc)),shape=(len(ub),n+1)).tocsr()
        objective=np.zeros(n+1);objective[-1]=-1
        lp=linprog(objective,A_ub=Aub,b_ub=ub,A_eq=Aeq,b_eq=bb,
                   bounds=[(0,None)]*n+[(0,1)],method='highs',
                   options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        result['numerical_search']={'success':bool(lp.success),'status':int(lp.status),'message':lp.message,
                                    'relative_margin':float(lp.x[-1]) if lp.success else None}
        print('NUMERICAL SEARCH',result['numerical_search'],flush=True)
        exact=None
        if lp.success and lp.x[-1]>1e-9:
            for bound in (10**7,10**10,10**13):
                z=[Q(float(x)).limit_denominator(bound)*base for x,base in zip(lp.x[:-1],seed)]
                for pivot,row in reversed(echelon):
                    z[pivot]=-sum((c*(Q(1) if j==-1 else z[j]) for j,c in row.items() if j!=pivot),Q(0))
                assert all(evaluate(row,z)==0 for row in rows)
                slack=[evaluate(row,z) for row in budgets]
                if min(z)>0 and min(slack)>0:
                    exact={'rounding_denominator_bound':bound,'all_equalities_exact':True,
                           'minimum_component':str(min(z)),'minimum_relative_coordinate':str(min(a/b for a,b in zip(z,seed))),
                           'minimum_budget_numerator':str(min(slack)),
                           'minimum_relative_budget':str(min(a/b for a,b in zip(slack,margins))),
                           'component_values':list(map(str,z)),
                           'fifth_H':[str(Q(s)*z[c]) for c,s in zip(saved['fifth_endpoint_components'],saved['fifth_endpoint_scales'])]}
                    break
        result['exact_positive_witness']=exact
        result['joint_positive_feasibility_certified']=exact is not None
        if exact:
            print('EXACT WITNESS',{k:v for k,v in exact.items() if k not in ('component_values','fifth_H')},flush=True)
    result['scope']={'fixed_older_H_through_grade':4,'all_seventh_core_conditions':True,
                     'sixth_budgets_included':conflict is None,'seventh_budgets_not_tested':True,
                     'no_seventh_endpoints_created':True}
    result['source_unchanged']=raw==source.read_bytes();assert result['source_unchanged']
    result['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE/'support_frontier_joint_next_feasibility_gate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
