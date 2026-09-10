"""Switch-off analysis. Numerical paths are diagnostic until certified."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
from scipy.optimize import root
import support_joint_regenerative_exchange_interval as prior

HERE=Path(__file__).resolve().parent
model=prior.model


def setup():
    reps,edges,eq,selected,logs=prior.equations()
    def evaluate(p,theta):
        f=[]; J=np.zeros((185,185))
        for n,(kind,ind) in enumerate(eq):
            if kind=='row':
                f.append(sum(p[i] for i in ind)-1)
                for i in ind:J[n,i]+=1
            elif kind=='balance':
                a,b=ind;f.append(p[a]-2*p[b]);J[n,a]+=1;J[n,b]-=2
            else:
                a,b,c,d=ind;f.append(p[a]*p[b]-p[c]*p[d])
                for i,v in ((a,p[b]),(b,p[a]),(c,-p[d]),(d,-p[c])):J[n,i]+=v
        for n,(i,v) in enumerate(zip((130,166,24),theta),182):
            f.append(p[i]-v);J[n,i]=1
        return np.array(f),J
    return reps,edges,evaluate


def endpoint_analysis():
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    reps,edges,eq,_,_=prior.equations()
    p=[]
    for i,j,a,nr in edges:
        st,r=reps[i];core=set(a[1])<=set(r[0])
        p.append(Q(0) if a==model.ex.exchange(st,r) else
                 Q(model.base.component_row(st,r[0 if core else 1],core)[a])/2)
    from math import lcm
    D=lcm(*(x.denominator for x in p))
    F,J,_=prior.eval_integer([int(x*D) for x in p],D,eq,{'130':'1/2','166':'0','24':'0'})
    assert all(v==0 for v in F)
    A=sp.Matrix(J.tolist())/D
    b=sp.zeros(185,1);b[182]=sp.Rational(1,16);b[183]=sp.Rational(3,11);b[184]=sp.Rational(1,7)
    rr,piv=DomainMatrix.from_Matrix(A.row_join(b)).to_field().rref()
    R=rr.to_Matrix();free=[i for i in range(185) if i not in piv]
    assert len(piv)==184 and len(free)==1
    s=sp.Symbol('s');z=sp.zeros(185,1);z[free[0]]=s
    for n,i in enumerate(piv):z[i]=R[n,185]-R[n,free[0]]*s
    left=DomainMatrix.from_Matrix(A.T).to_field().nullspace().to_Matrix()[0,:].T
    assert A*z==b and left.T*A==sp.zeros(1,185) and left.dot(b)==0
    q=0
    for k,(kind,ind) in enumerate(eq):
        if kind=='square' and left[k]:
            a,b,c,d=ind;q+=left[k]*(z[a]*z[b]-z[c]*z[d])
    print('left',[(i,str(x)) for i,x in enumerate(left) if x],flush=True)
    print('free',free,'reduced',sp.factor(q),'roots',sp.solve(q,s),flush=True)
    return p,A,z,left,q,s,eq


def trace(a=Q(1,2)):
    reps,edges,evaluate=setup()
    c=json.loads(prior.CERT.read_text());p=np.array(c['center_numerators'],float)/c['center_denominator']
    X=[n for n,(i,j,act,nr) in enumerate(edges) if act==model.ex.exchange(*reps[i])]
    nonX=[n for n in range(185) if n not in X]
    baseline=[]
    for i,j,act,nr in edges:
        state,roles=reps[i]
        if act==model.ex.exchange(state,roles): baseline.append(0);continue
        core=set(act[1])<=set(roles[0]);ci=0 if core else 1
        w=model.base.component_row(state,roles[ci],core)[act]
        baseline.append(float(w*(a if core else 1-a)))
    levels=[Q(1)]+[Q(4,5)**i for i in range(1,51)]
    results=[]
    for t in levels:
        theta=[float(a+(Q(9,16)-a)*t),float(Q(3,11)*t),float(Q(1,7)*t)]
        fit=root(lambda p:evaluate(p,theta)[0],p,jac=lambda p:evaluate(p,theta)[1],
                 method='hybr',options={'xtol':1e-10,'maxfev':600})
        p=fit.x;res=float(max(abs(evaluate(p,theta)[0])))
        entry={'t':float(t),'residual':res,'min_weight':float(min(p)),
               'max_exchange':float(max(p[X])),'min_exchange_over_t':float(min(p[X])/float(t)),
               'nonexchange_min':float(min(p[nonX])),
               'max_difference_from_uniform_share_endpoint':float(max(abs(p-np.array(baseline)))),
               'alpha':float(1.5*p[0]),'chi':float(p[3]),'zeta':float(p[24])}
        results.append(entry);print(json.dumps(entry),flush=True)
        if res>1e-8 or min(p)<=0:break
    out={'status':'numerical diagnostic only; no connecting path certified','endpoint_share':str(a),
         'trace':results,'last_weights':p.tolist()}
    (HERE/'support_regenerative_exchange_switch_off_probe.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    import sys
    if '--endpoint' in sys.argv:endpoint_analysis()
    else:trace()
