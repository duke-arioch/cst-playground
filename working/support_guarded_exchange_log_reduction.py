"""Exact positive-binomial consequence extraction."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix
import support_guarded_exchange_law as law


def reduce_logs():
    s=law.system();m=s['m']
    A=sp.Matrix(s['logs']);R,piv=DomainMatrix.from_Matrix(A).to_field().rref();R=R.to_Matrix()
    free=[i for i in range(m) if i not in piv];basis=sp.symbols('u:'+str(len(free)))
    coords={j:tuple(int(j==k) for k in free)+(sp.S.Zero,) for j in free}
    for i,j in enumerate(piv):coords[j]=tuple(-R[i,k] for k in free)+(-R[i,-1],)
    groups={};replacement={};x=sp.symbols('p:'+str(m))
    for j in range(m):
        c=coords[j];key=c[:-1]
        if key not in groups:groups[key]=j
        leader=groups[key];replacement[x[j]]=2**(c[-1]-coords[leader][-1])*x[leader]
    roweq=[sp.expand(sum(replacement[x[j]] for j in row)-1) for row in s['rows']]
    v=sorted(set().union(*(e.free_symbols for e in roweq)),key=str)
    B,b=sp.linear_eq_to_matrix(roweq,v);red,rp=DomainMatrix.from_Matrix(B.row_join(b)).to_field().rref();red=red.to_Matrix()
    print('ratio classes',len(groups),'rowrank',len(rp),'variables',len(v),flush=True)
    if len(v) in rp:print('ROW CONTRADICTION',flush=True)
    rr={v[j]:sp.expand(red[i,-1]-sum(red[i,k]*v[k] for k in range(j+1,len(v)))) for i,j in enumerate(rp) if j<len(v)}
    print('forced zeros',[str(k) for k in v if rr.get(k,k)==0],flush=True)
    print('ratio replacement',replacement,flush=True)
    print('row solutions',rr,flush=True)
    final={k:sp.expand(e.xreplace(rr)) for k,e in replacement.items()}
    eq=list(dict.fromkeys(sp.expand((x[a]*x[b]-x[c]*x[d]).xreplace(final)) for a,b,c,d in s['squares']))
    print('nonlinear left',*[sp.factor(e) for e in eq if e!=0],sep='\n',flush=True)
    return s,x,final,eq


if __name__=='__main__':reduce_logs()
