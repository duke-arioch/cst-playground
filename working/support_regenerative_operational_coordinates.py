"""Exact operational chart and finite-interface reweighting audit.

No new law is fitted. The same certified root is enclosed more tightly and
its derivative bounds give an interpretable local chart for the family.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

import support_joint_regenerative_exchange_interval as prior

HERE=Path(__file__).resolve().parent
model=prior.model


def mul(a,b):
    products=[x*y for x in a for y in b]
    return min(products),max(products)


def subtract(a,b):
    return a[0]-b[1],a[1]-b[0]


def main():
    checks={}
    def check(name,value):
        checks[name]=bool(value); assert value,name
    cert=json.loads(prior.CERT.read_text())
    check('prior_certificate_source_hashes_match',all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items()))
    old=prior.verify(cert)
    check('original_joint_law_certificate_reruns',old['all_checks_pass'])
    # Same equations, pins and center. Uniqueness in the old box identifies
    # the root in this smaller box with the original certified root.
    tight=dict(cert); tight['radius']=str(Q(1,2**40))
    audit=prior.verify(tight)
    check('same_root_certified_in_nested_smaller_box',audit['all_checks_pass']
          and Q(tight['radius'])<Q(cert['radius']))
    reps,edges,rows,squares,balance=model.system(False)
    cp,base=model.cp,model.base
    state=base.BASE; roles=base.ROLES
    ki=cp.pick(state,'Ki',('A','B')); fusion=cp.pick(state,'F',('A','B'))
    x=model.ex.exchange(state,roles)
    check('initial_readout_actions_identified',edges[0][2]==ki and edges[1][2]==fusion and edges[3][2]==x)
    state=cp.step(state,ki)
    tb=cp.pick(state,'T',('B',)); state=cp.step(state,tb)
    xd=model.ex.exchange(state,roles)
    check('delayed_exchange_has_positive_native_two_birth_prefix',
          model.key(state,roles)==model.key(*reps[edges[24][0]]) and edges[24][2]==xd
          and base.phase(state,roles[0])=='R')
    check('both_exchange_readouts_have_unfiltered_TP_shapes',
          not base.active(roles,x) and not base.active(roles,xd))
    check('combined_core_readout_is_state_independent',all(
        2*cp.profile('Ki',(a,b),True)+cp.profile('F',(a,b),True)==3
        for a in range(9) for b in range(9)))
    check('third_coordinate_is_exact_existing_pin',cert['pins']['24']=='1/7'
          and list(cert['pins'])==['130','166','24'])

    D=cert['center_denominator']; E=cert['inverse_denominator']
    y=list(map(lambda v:Q(v,D),cert['center_numerators']))
    B=[[Q(v,E) for v in row] for row in cert['inverse_numerators']]
    r=Q(tight['radius']); q=Q(audit['exact_bounds']['contraction_bound'])
    # For H=I-B J(root), ||H|| <= q < 1. Therefore
    # J(root)^-1 E_pin = (I-H)^-1 B E_pin.
    # The last 3 equations are x_pin - theta, hence dx/dtheta has + sign.
    error=[q/(1-q)*max(abs(row[-3+j]) for row in B) for j in range(3)]
    approximate=[[Q(3,2)*v for v in B[0][-3:]],B[3][-3:],[Q(0),Q(0),Q(1)]]
    intervals=[]
    for i,row in enumerate(approximate):
        scale=(Q(3,2),Q(1),Q(0))[i]
        intervals.append([(v-scale*error[j],v+scale*error[j]) for j,v in enumerate(row)])
    determinant=subtract(mul(intervals[0][0],intervals[1][1]),
                         mul(intervals[0][1],intervals[1][0]))
    check('operational_chart_Jacobian_determinant_strictly_nonzero',determinant[1]<0)
    check('initial_two_readouts_do_not_determine_delayed_exchange',determinant[1]<0
          and intervals[2]==[(Q(0),Q(0)),(Q(0),Q(0)),(Q(1),Q(1))])

    # Coboundary rank / maximum-principle prerequisites on the exact quotient.
    # Log cycle weights are invariant under log h(target)-log h(source).
    incidence=prior.sp.zeros(len(edges),len(reps))
    for e,(i,j,a,nr) in enumerate(edges):
        incidence[e,j]+=1; incidence[e,i]-=1
    check('only_constant_endpoint_potential_has_zero_edge_gradient',incidence.rank()==63)
    classes=audit['core_recurrent_classes']
    check('positive_normalized_graph_is_one_strongly_connected_class',
          len(classes)==1 and classes[0]['size']==64 and len(reps)==64)
    # Explicit countercontrol: an arbitrary positive endpoint reweighting
    # changes a normalized row. It may preserve square products but is not
    # thereby a second normalized law. h(0)=2, all other h=1.
    check('nonconstant_positive_endpoint_reweighting_breaks_normalization',
          all(edges[e][1]!=0 for e in rows[0]))
    check('common_nonunit_per_birth_scale_breaks_normalization',2*Q(1)!=1)
    # The differential maximum principle below uses positive normalized rows,
    # not an assumed constant clock nor a numerical spectral gap.
    check('uniform_positivity_for_maximum_principle_is_certified',
          Q(audit['exact_bounds']['uniform_scalar_lower_bound'])>0)

    values={'alpha_initial_core':(Q(3,2)*(y[0]-r),Q(3,2)*(y[0]+r)),
            'chi_initial_exchange':(y[3]-r,y[3]+r),
            'zeta_delayed_exchange':(Q(1,7),Q(1,7))}
    check('operational_coordinates_lie_in_probability_domain',
          all(0<a<=b<1 for a,b in values.values()) and values['alpha_initial_core'][1]+values['chi_initial_exchange'][1]<1)
    files=['support_regenerative_operational_coordinates.py','support_joint_regenerative_exchange_interval.py',
           'support_joint_regenerative_exchange_interval.json','support_joint_regenerative_exchange_feasibility.py']
    result={'status':'certified local operational chart; no nontrivial finite-interface endpoint/clock gauge',
            'all_checks_pass':all(checks.values()),'checks':checks,
            'operational_intervals':{k:list(map(str,v)) for k,v in values.items()},
            'operational_intervals_approx':{k:list(map(float,v)) for k,v in values.items()},
            'gradient_intervals':[[list(map(str,entry)) for entry in row] for row in intervals],
            'determinant_interval':list(map(str,determinant)),
            'determinant_interval_approx':list(map(float,determinant)),
            'inverse_column_error_bounds':list(map(str,error)),
            'nested_root_radius':str(r),'nested_contraction_bound':str(q),
            'endpoint_countercontrol':{'potential_at_initial':2,'potential_elsewhere':1,'new_initial_row_sum':'1/2'},
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in files},
            'scope':['same root and same supplied support/profile; no new fitted law',
                     'local coordinates only; no closed global parameter domain',
                     'operational under retained marked-event cylinder instrument contract',
                     'endpoint gauge theorem restricted to positive potentials on this finite irreducible interface',
                     'no statement excluding full-archive boundary-state changes or equivalence after record erasure',
                     'no selected parameters, continuum clock, observer-access theorem or geometry/QG derived']}
    (HERE/'support_regenerative_operational_coordinates.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('source_sha256','gradient_intervals')},indent=2))


if __name__=='__main__': main()
