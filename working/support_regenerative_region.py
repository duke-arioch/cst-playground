"""Admissibility probes and exact boundary controls; solver failure is not a no-go."""
from pathlib import Path
from fractions import Fraction as Q
import json
import hashlib
import numpy as np
from scipy.optimize import least_squares, root
import support_joint_regenerative_exchange_interval as prior

HERE=Path(__file__).resolve().parent
model=prior.model


def numerical(alpha,chi,zeta,start=None,method='root'):
    reps,edges,eq,selected,logs=prior.equations()
    cert=json.loads(prior.CERT.read_text())
    pins={'0':str(Q(2,3)*Q(alpha)),'3':str(Q(chi)),'24':str(Q(zeta))}
    p=np.array(cert['center_numerators'],float)/cert['center_denominator'] if start is None else start
    def f(p):
        out=[]
        for kind,ind in eq:
            if kind=='row': out.append(sum(p[i] for i in ind)-1)
            elif kind=='balance':
                a,b=ind; out.append(p[a]-2*p[b])
            else:
                a,b,c,d=ind; out.append(p[a]*p[b]-p[c]*p[d])
        out.extend(p[int(i)]-float(Q(v)) for i,v in pins.items())
        return np.array(out)
    def jac(p):
        J=np.zeros((len(p),len(p)))
        for n,(kind,ind) in enumerate(eq):
            if kind=='row':
                for i in ind: J[n,i]+=1
            elif kind=='balance':
                a,b=ind; J[n,a]+=1; J[n,b]-=2
            else:
                a,b,c,d=ind
                for i,v in ((a,p[b]),(b,p[a]),(c,-p[d]),(d,-p[c])): J[n,i]+=v
        for n,i in enumerate(pins,len(eq)): J[n,int(i)]=1
        return J
    if method=='least_squares':
        fit=least_squares(f,p,jac=jac,bounds=(0,1),max_nfev=200,
                          ftol=1e-12,xtol=1e-12,gtol=1e-12)
    else:
        fit=root(f,p,jac=jac,method='hybr',options={'xtol':1e-10,'maxfev':1200})
        if max(abs(f(fit.x)))<1e-8 and min(fit.x)>0:
            for _ in range(4):
                candidate=fit.x-np.linalg.solve(jac(fit.x),f(fit.x))
                if min(candidate)<=0: break
                fit.x=candidate
    return fit.x,{'alpha':str(alpha),'chi':str(chi),'zeta':str(zeta),
        'residual':float(max(abs(f(fit.x)))),'min_weight':float(min(fit.x)),
        'nonpositive_or_tiny_edges':[i for i,v in enumerate(fit.x) if v<1e-6],
        'positive_numerical_candidate':bool(min(fit.x)>0 and max(fit.x)<1 and max(abs(f(fit.x)))<1e-10),
        'evaluations':fit.nfev},pins


def build():
    p,diagnostic,pins=numerical('1/2','1/20','1/7')
    assert diagnostic['residual']<1e-10 and min(p)>0
    _,_,eq,selected,_=prior.equations()
    D=2**48; E=2**40
    y=[int(round(v*D)) for v in p]
    F,J,S=prior.eval_integer(y,D,eq,pins)
    B=np.linalg.inv(np.array(J,dtype=float)/D)
    N=[[int(round(v*E)) for v in row] for row in B]
    bnorm=Q(max(sum(abs(v) for v in row) for row in N),E)
    radius=Q(1,2**20)
    while 4*bnorm*radius>Q(1,8): radius/=2
    cert={'center_denominator':D,'center_numerators':y,'inverse_denominator':E,
          'inverse_numerators':N,'radius':str(radius),'pins':pins,
          'selected_log_equations':selected,'coordinates':{'alpha':'1/2','chi':'1/20','zeta':'1/7'}}
    cert.update(prior.verify(cert))
    (HERE/'support_regenerative_region_witness.json').write_text(json.dumps(cert,indent=2)+'\n')
    verify_region(cert,write=True)


def verify_region(cert,write=False):
    checks={}
    def check(name,v): checks[name]=bool(v); assert v,name
    check('point_certificate_source_hashes_match',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h
          for f,h in cert['source_sha256'].items()))
    proof=prior.verify(cert)
    check('rational_operational_center_has_exact_positive_law',proof['all_checks_pass'])
    check('operational_pins_have_correct_scaling',cert['pins']=={'0':'1/3','3':'1/20','24':'1/7'})
    r=Q(cert['radius']); c=Q(proof['exact_bounds']['center_correction_bound'])
    q=Q(proof['exact_bounds']['contraction_bound']); E=cert['inverse_denominator']
    # F's pin perturbations are -(2/3)*delta_alpha, -delta_chi, -delta_zeta.
    sensitivity=max(sum(Q(abs(row[-3+j]),E)*scale for j,scale in enumerate((Q(2,3),Q(1),Q(1))))
                    for row in cert['inverse_numerators'])
    delta=(r-c-q*r)/(2*sensitivity)
    check('whole_operational_box_has_uniform_self_mapping',delta>0 and c+sensitivity*delta+q*r<r)
    centers=[Q(cert['coordinates'][s]) for s in ('alpha','chi','zeta')]
    check('operational_box_within_basic_probability_bounds',all(0<v-delta<v+delta<1 for v in centers)
          and centers[0]+centers[1]+2*delta<1)
    check('all_box_laws_keep_positive_recurrent_support',Q(proof['exact_bounds']['uniform_scalar_lower_bound'])>0
          and proof['core_recurrent_classes'][0]['size']==64 and proof['exchange_recurrent_classes'][0]['active_internal_edges']==25)
    check('oversized_parameter_box_control_rejected',c+sensitivity*(2*r/sensitivity)+q*r>r)
    sources=['support_regenerative_region.py','support_regenerative_region_witness.json',
             'support_joint_regenerative_exchange_interval.py','support_joint_regenerative_exchange_feasibility.py']
    result={'status':'certified positive operational parameter box; global admissible region not classified',
            'all_checks_pass':all(checks.values()),'checks':checks,'center':cert['coordinates'],
            'parameter_half_width':str(delta),'parameter_half_width_approx':float(delta),
            'root_box_radius':str(r),'parameter_sensitivity_bound':str(sensitivity),
            'uniform_contraction_bound':str(q),'uniform_scalar_lower_bound':proof['exact_bounds']['uniform_scalar_lower_bound'],
            'global_region_classified':False,'connection_to_original_witness_component_proved':False,
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
            'scope':['every operational triple in the stated box has a unique root in the specified weight box',
                     'global uniqueness and connection to other certified patches are not proved',
                     'failed or negative numerical roots do not certify infeasibility',
                     'small conservative inner box, not an estimate of physical sensitivity or the full region']}
    if write: (HERE/'support_regenerative_region.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    import sys
    if '--build' in sys.argv: build()
    elif '--probe' in sys.argv:
        results=[]
        for alpha,chi,zeta in [('1/2','1/20','1/7'),('12/25','1/20','1/7'),
                              ('1/2','1/100','3/100'),('1/2','1/100','1/20'),
                              ('2/5','1/20','1/7'),('3/5','1/20','1/7')]:
            _,r,_=numerical(alpha,chi,zeta); results.append(r)
            print(json.dumps(r),flush=True)
        (HERE/'support_regenerative_region_probes.json').write_text(json.dumps({
            'status':'diagnostics only, no infeasible-region certificate','probes':results},indent=2)+'\n')
    else: verify_region(json.loads((HERE/'support_regenerative_region_witness.json').read_text()))
