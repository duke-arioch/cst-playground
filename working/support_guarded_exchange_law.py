"""Joint law on unordered owner-guard support. Fits are proposals, not proofs."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
import json
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from scipy.optimize import least_squares
import support_exchange_owner_guard as model

HERE=Path(__file__).resolve().parent


def action_key(state,roles,a):
    choices=[]
    for order in model.raw.role_orders(roles):
        names=sum(order,());raw=model.raw.old.key(state,order)
        choices.append((raw[1],tuple(sorted(names.index(n) for n in a[1]))))
    rel,inputs=min(choices)
    return tuple(map(len,roles)),rel,a[0],inputs


def system():
    reps=model.enumerate_support(model.support);lookup={};rows=[];edges=[]
    ids={model.raw.key(s,r):i for i,(s,r,_) in enumerate(reps)}
    for i,(s,r,_) in enumerate(reps):
        row=[]
        for a,nr in model.support(s,r).items():
            k=action_key(s,r,a)
            if k not in lookup:lookup[k]=len(lookup)
            v=lookup[k];row.append(v)
            edges.append((i,ids[model.raw.key(model.cp.step(s,a),nr)],a,nr,v))
            for order in model.raw.role_orders(r):assert action_key(s,order,a)==k
        rows.append(tuple(row))
    squares=[];balances=[];square_contexts=[]
    for i,(s,r,_) in enumerate(reps):
        rr=model.support(s,r)
        if model.base.phase(s,r[0])=='I':
            acts=[model.cp.pick(s,k,tuple(sorted(r[0]))) for k in ('Ki','F')]
            balances.append(tuple(lookup[action_key(s,r,a)] for a in acts))
        for a,b in combinations(rr,2):
            if set(a[1])&set(b[1]):continue
            path=[]
            for x,y in ((a,b),(b,a)):
                sx=model.cp.step(s,x);rx=rr[x]
                if y not in model.support(sx,rx):break
                path.extend((lookup[action_key(s,r,x)],lookup[action_key(sx,rx,y)]))
            if len(path)==4:squares.append(tuple(path));square_contexts.append((i,a,b))
    polys=[('square',p) for p in squares]+[('balance',p) for p in balances]
    m=len(lookup);logs=[]
    for kind,ind in polys:
        v=[0]*(m+1)
        if kind=='square':
            for j,sign in zip(ind,(1,1,-1,-1)):v[j]+=sign
        else:
            a,b=ind;v[a]+=1;v[b]-=1;v[-1]=-1
        logs.append(v)
    aug=sp.Matrix(logs);dm=DomainMatrix.from_Matrix(aug).to_field()
    _,piv=dm.transpose().rref();_,pc=DomainMatrix.from_Matrix(aug[:,:-1]).to_field().rref()
    print('inventory',len(reps),len(edges),m,len(squares),len(balances),'log ranks',len(pc),len(piv),flush=True)
    eq=[('row',r) for r in rows]+[polys[i] for i in piv]
    return {'reps':reps,'edges':edges,'rows':rows,'squares':squares,'balances':balances,
            'logs':logs,'polys':polys,'selected':list(piv),'eq':eq,'m':m,
            'rank':len(pc),'aug_rank':len(piv),'keys':list(lookup),'square_contexts':square_contexts}


def numerical(s):
    assert s['rank']==s['aug_rank'],'Log inconsistency: extract exact obstruction, do not fit'
    m=s['m'];eq=s['eq']
    def evaluate(p):
        f=[];J=np.zeros((len(eq),m))
        for n,(kind,ind) in enumerate(eq):
            if kind=='row':
                f.append(sum(p[j] for j in ind)-1)
                for j in ind:J[n,j]+=1
            elif kind=='balance':
                a,b=ind;f.append(p[a]-2*p[b]);J[n,a]+=1;J[n,b]-=2
            else:
                a,b,c,d=ind;f.append(p[a]*p[b]-p[c]*p[d])
                for j,v in ((a,p[b]),(b,p[a]),(c,-p[d]),(d,-p[c])):J[n,j]+=v
        return np.array(f),J
    p=np.full(m,.2)
    fit=least_squares(lambda z:evaluate(z)[0],p,jac=lambda z:evaluate(z)[1],
                      bounds=(1e-5,1),max_nfev=500,ftol=1e-12,xtol=1e-12,gtol=1e-12)
    residual=max(abs(evaluate(fit.x)[0]));rank=np.linalg.matrix_rank(evaluate(fit.x)[1])
    out={'status':'NUMERICAL DIAGNOSTIC ONLY','weights':fit.x.tolist(),'residual':float(residual),
         'min_weight':float(min(fit.x)),'jacobian_rank_diagnostic':int(rank),'nfev':fit.nfev}
    (HERE/'support_guarded_exchange_law_probe.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='weights'},flush=True)
    return out,evaluate


def log_numerical(s,uniform=False):
    from scipy.linalg import null_space
    A=np.array(s['logs'],dtype=float)
    c=np.linalg.lstsq(A[:,:-1],-A[:,-1]*np.log(2),rcond=None)[0]
    Z=null_space(A[:,:-1])
    target=np.log(np.array(json.loads((HERE/'support_guarded_exchange_law_probe.json').read_text())['weights']))
    if uniform:target=np.full(s['m'],np.log(.2))
    start=Z.T@(target-c)
    def fun(z):
        w=c+Z@z
        from scipy.special import logsumexp
        f=[];jac=[]
        for row in s['rows']:
            ids=list(row);v=logsumexp(w[ids]);f.append(v)
            jac.append(np.exp(w[ids]-v)@Z[ids,:])
        return np.array(f),np.array(jac)
    fit=least_squares(lambda z:fun(z)[0],start,jac=lambda z:fun(z)[1],max_nfev=300,
                      ftol=1e-12,xtol=1e-12,gtol=1e-12)
    p=np.exp(c+Z@fit.x)
    out={'status':'NUMERICAL DIAGNOSTIC ONLY','weights':p.tolist(),
         'log_row_residual':float(max(abs(fun(fit.x)[0]))),'min_weight':float(min(p)),
         'nfev':fit.nfev}
    name='support_guarded_exchange_log_uniform_probe.json' if uniform else 'support_guarded_exchange_log_probe.json'
    (HERE/name).write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='weights'},flush=True)


if __name__=='__main__':
    import sys
    s=system()
    if '--log' in sys.argv:log_numerical(s,'--uniform' in sys.argv)
    else:numerical(s)
