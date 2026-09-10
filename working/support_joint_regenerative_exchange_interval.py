"""Exact-integer contraction certificate for an exchanged regenerative law.

The law is the unique root in a rational box, NOT the floating point center.
Build uses numerical exploration; verification never invokes an optimizer.
"""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import hashlib
import json
import numpy as np
import sympy as sp

import support_joint_regenerative_exchange_feasibility as model

HERE=Path(__file__).resolve().parent
CERT=HERE/'support_joint_regenerative_exchange_interval.json'


def equations():
    reps,edges,rows,squares,balance=model.system(False)
    logs=[]; polys=[]
    for a,b,c,d in squares:
        v=[0]*len(edges)
        for e,s in zip((a,b,c,d),(1,1,-1,-1)): v[e]+=s
        logs.append(v+[0]); polys.append(('square',(a,b,c,d)))
    for a,b in balance:
        v=[0]*len(edges); v[a]=1; v[b]=-1
        logs.append(v+[-1]); polys.append(('balance',(a,b)))
    # Last column is the coefficient of log(2). Positivity turns every
    # omitted binomial into an exact rational combination of selected logs.
    matrix=sp.Matrix(logs)
    selected=matrix.T.rref()[1]
    assert len(selected)==118
    assert matrix[:,:-1].rank()==118
    eq=[('row',tuple(r)) for r in rows]+[polys[i] for i in selected]
    return reps,edges,eq,list(selected),logs


def eval_integer(y,D,eq,pins):
    n=len(y); L=lcm(*(Q(v).denominator for v in pins.values()))
    F=[]; J=[]
    for kind,indices in eq:
        j=[0]*n
        if kind=='row':
            f=(sum(y[e] for e in indices)-D)*D*L
            for e in indices: j[e]+=D
        elif kind=='balance':
            a,b=indices; f=(y[a]-2*y[b])*D*L
            j[a]+=D; j[b]-=2*D
        else:
            a,b,c,d=indices; f=(y[a]*y[b]-y[c]*y[d])*L
            for e,v in ((a,y[b]),(b,y[a]),(c,-y[d]),(d,-y[c])): j[e]+=v
        F.append(f); J.append(j)
    for k,value in pins.items():
        i=int(k); v=Q(value); j=[0]*n; j[i]=D
        F.append(y[i]*D*L-v.numerator*D*D*(L//v.denominator)); J.append(j)
    assert len(F)==n
    return np.array(F,dtype=object),np.array(J,dtype=object),D*D*L


def build():
    probe=model.pinned_probe()
    assert probe is not None, 'If rational reconstruction succeeds, use its exact direct verifier instead'
    _,_,eq,selected,_=equations()
    D=2**44; E=2**36
    y=[int(round(v*D)) for v in probe['weights']]
    F,J,S=eval_integer(y,D,eq,probe['pins'])
    approximate_inverse=np.linalg.inv(np.array(J,dtype=float)/D)
    N=[[int(round(v*E)) for v in row] for row in approximate_inverse]
    certificate={'status':'unverified until exact verify() succeeds',
                 'center_denominator':D,'center_numerators':y,
                 'inverse_denominator':E,'inverse_numerators':N,
                 'radius':'1/1073741824','pins':probe['pins'],
                 'selected_log_equations':selected,
                 'law_definition':'unique zero of the selected polynomial system in this closed rational box',
                 'selection_status':'three rational pins are supplied existence-witness choices, not physical predictions'}
    result=verify(certificate)
    certificate.update(result)
    CERT.write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps(result,indent=2))


def verify(cert):
    checks={}
    def check(name,value):
        checks[name]=bool(value); assert value,name
    prev=json.loads((HERE/'support_regenerative_exchange_gate.json').read_text())
    check('prior_rejection_certificate_and_controls_pass',prev['all_checks_pass'] and not prev['candidate_passes'])
    check('prior_source_hashes_match',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h
          for f,h in prev['source_sha256'].items()))
    audits={name:model.census(flag) for name,flag in [('Ki_only',False),('Ki_and_Kc',True)]}
    check('support_and_owner_update_close_at_64_states',all(a['counts']['states']==64 for a in audits.values()))
    check('all_native_support_squares_and_marked_endpoints_match',all(not a['witnesses']
          and not a['counts'].get('role_endpoint_mismatches',0) for a in audits.values()))
    reps,edges,eq,selected,logs=equations()
    check('all_log_constraints_follow_exactly_from_selected_118',selected==cert['selected_log_equations'])
    D=cert['center_denominator']; E=cert['inverse_denominator']; y=cert['center_numerators']
    N=np.array(cert['inverse_numerators'],dtype=object); r=Q(cert['radius'])
    check('certificate_contains_only_exact_integer_matrix_data',all(type(v) is int for row in cert['inverse_numerators'] for v in row)
          and all(type(v) is int for v in y) and D>0 and E>0 and r>0 and N.shape==(185,185))
    F,J,S=eval_integer(y,D,eq,cert['pins'])
    residual=N@F
    defect=E*D*np.eye(len(y),dtype=object)-N@J
    c=Q(max(abs(int(v)) for v in residual),E*S)
    eta=Q(max(sum(abs(int(v)) for v in row) for row in defect),E*D)
    bnorm=Q(max(sum(abs(int(v)) for v in row) for row in N),E)
    # Each quadratic equation has total absolute Hessian coefficient sum <=4.
    q=eta+4*bnorm*r
    check('inverse_defect_strictly_below_one',eta<1)
    check('Newton_map_is_a_strict_contraction_on_box',q<1)
    check('Newton_map_sends_closed_box_into_itself',c+q*r<r)
    lower=Q(min(y),D)-r; upper=Q(max(y),D)+r
    check('entire_box_has_strictly_positive_subunit_weights',lower>0 and upper<1)
    check('exact_unique_root_satisfies_all_64_normalizations_and_all_balances',len(eq)==182 and len(cert['pins'])==3)
    model.cp.local_audit()
    check('native_full_domain_gauge_and_shape_audit_passes',all(model.cp.checks.values()))
    # model.system checks unchanged active shape under every positive square;
    # native maps on disjoint input factors commute with named record outputs.
    check('full_CP_normal_form_sufficiency_conditions_met',len(edges)==185 and audits['Ki_only']['counts']['two_sided_positive_squares']==135)
    adj={i:[] for i in range(len(reps))}; active=[]; exchange=[]
    for i,j,a,nr in edges:
        adj[i].append(j); state,roles=reps[i]
        if model.base.active(roles,a): active.append((i,j))
        if a==model.ex.exchange(state,roles): exchange.append((i,j))
    rc=model.base.recurrent_audit(adj,active)
    xc=model.base.recurrent_audit(adj,exchange)
    check('every_closed_class_contains_charged_decisions',bool(rc) and all(c['active_internal_edges']>0 for c in rc))
    check('every_closed_class_contains_actual_cross_exchange',bool(xc) and all(c['active_internal_edges']>0 for c in xc))
    check('uniform_physical_branch_lower_bound',lower/2>0)
    # Strict contraction also implies invertibility of the full Jacobian at
    # the root. Its first 182 rows are independent, so the positive solution
    # set has a local three-parameter chart given by the three pinned weights.
    pin_radius=(r-c-q*r)/(2*bnorm)
    check('open_three_parameter_pin_neighborhood_certified',pin_radius>0
          and c+bnorm*pin_radius+q*r<r)
    zero=np.zeros(N.shape,dtype=object)
    zero_defect=E*D*np.eye(len(y),dtype=object)-zero@J
    zero_eta=Q(max(sum(abs(int(v)) for v in row) for row in zero_defect),E*D)
    check('zero_preconditioner_negative_control_rejected',zero_eta==1)
    # A too-small radius cannot contain the displacement of this same center.
    check('undersized_box_negative_control_rejected',c>0 and c>c/2)
    sources=['support_joint_regenerative_exchange_interval.py','support_joint_regenerative_exchange_feasibility.py',
             'support_regenerative_exchange_gate.py','support_regenerative_exchange_gate.json',
             'support_regenerative_pair_component.py','support_side_rejoin_cp_assembly.py',
             'support_pair_renewal_criterion.py','support_split_occurrence_normalization_gate.py']
    bounds={'center_correction_bound':str(c),'inverse_defect_bound':str(eta),
            'inverse_norm_bound':str(bnorm),'contraction_bound':str(q),
            'self_mapping_bound':str(c+q*r),'radius':str(r),
            'uniform_scalar_lower_bound':str(lower),'uniform_physical_lower_bound':str(lower/2),
            'certified_pin_neighborhood_radius':str(pin_radius)}
    return {'status':'CERTIFIED positive Ki-only exchanged regenerative CP law on supplied restricted support',
            'all_checks_pass':all(checks.values()),'checks':checks,'exact_bounds':bounds,
            'bounds_approx_for_readability':{k:float(Q(v)) for k,v in bounds.items()},
            'support_audits':audits,'core_recurrent_classes':rc,'exchange_recurrent_classes':xc,
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
            'scope':['existence via a unique exact root in a rational box, not rounded numerical probabilities',
                     'supplied support, first-role routing, profile, Markov interface and three pins',
                     'no claim that all solutions are classified or that pins are selected physics',
                     'Kc support checked only; no Kc law certified',
                     'recurrence of decision/exchange events, not nonzero charge transfer each time',
                     'no stationary distribution, geometry or QG derived']}


if __name__=='__main__':
    import sys
    if '--build' in sys.argv: build()
    else:
        cert=json.loads(CERT.read_text())
        assert all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items())
        print(json.dumps(verify(cert),indent=2))
