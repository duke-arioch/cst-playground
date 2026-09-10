"""Unfinished rational elimination exploration, NOT an existence certificate.

The exploratory run was stopped after step 39 as expression size grew.
No closed rational parameterization or obstruction was obtained. This file
is not required to verify the operational normal form or response identities.
"""
from pathlib import Path
import contextlib
import io
import json
from functools import lru_cache
import sympy as sp
from sympy.polys.matrices import DomainMatrix
import support_guarded_exchange_log_reduction as start

HERE=Path(__file__).resolve().parent


def interval_evaluator(x):
    cert=json.loads((HERE/'support_guarded_exchange_interval.json').read_text())
    r=sp.Rational(cert['radius']);D=cert['center_denominator']
    box={v:(sp.Rational(y,D)-r,sp.Rational(y,D)+r) for v,y in zip(x,cert['center_numerators'])}
    @lru_cache(None)
    def bound(e):
        if e.is_Number:return e,e
        if e.is_Symbol:return box[e]
        if e.is_Add:
            bb=[bound(a) for a in e.args];return sum(a for a,b in bb),sum(b for a,b in bb)
        if e.is_Mul:
            lo=hi=sp.S.One
            for a in e.args:
                l,h=bound(a);z=(lo*l,lo*h,hi*l,hi*h);lo,hi=min(z),max(z)
            return lo,hi
        if e.is_Pow:
            a,n=e.args;assert n.is_Integer and n>=0
            l,h=bound(a);n=int(n)
            if n%2:return l**n,h**n
            return (0 if l<=0<=h else min(l**n,h**n)),max(l**n,h**n)
        raise ValueError(e)
    return bound


def row_span(eq):
    variables=sorted(set().union(*(e.free_symbols for e in eq)),key=str)
    pp=[sp.Poly(e,*variables) for e in eq]
    monomials=sorted(set().union(*(set(p.monoms()) for p in pp)),key=lambda a:(sum(a),a),reverse=True)
    column={m:i for i,m in enumerate(monomials)}
    entries={(i,column[m]):c for i,p in enumerate(pp) for m,c in p.terms()}
    M=sp.MutableSparseMatrix(len(eq),len(monomials),entries)
    R,piv=DomainMatrix.from_Matrix(M).to_field().rref();R=R.to_Matrix()
    terms=[sp.prod(v**k for v,k in zip(variables,m)) for m in monomials]
    return [sum(R[i,j]*terms[j] for j in range(len(terms)) if R[i,j]) for i in range(len(piv))]


def explore():
    with contextlib.redirect_stdout(io.StringIO()):s,x,initial,eq=start.reduce_logs()
    eq=[sp.factor(e) for e in eq if e!=0]
    steps=[];discarded=[];bound=interval_evaluator(x)
    while eq:
        eq=row_span([sp.cancel(e).as_numer_denom()[0] for e in eq if e!=0])
        normalized=[]
        for e in eq:
            n,d=sp.cancel(e).as_numer_denom()
            if n==0:continue
            _,ff=sp.factor_list(n)
            remaining=[]
            for f,k in ff:
                lo,hi=bound(f)
                if lo>0 or hi<0:discarded.append(f)
                else:remaining.append(f)
            n=sp.prod(remaining)
            assert remaining, 'Nonzero residual throughout certified box'
            n=sp.Poly(n).monic().as_expr() if n.free_symbols else n
            if n!=0 and n not in normalized:normalized.append(n)
        eq=normalized
        if not eq:break
        choices=[]
        for i,e in enumerate(eq):
            for v in e.free_symbols:
                if v==x[77]:continue
                p=sp.Poly(e,v)
                if p.degree()!=1:continue
                a,b=p.all_coeffs()
                lo,hi=bound(a)
                if not (lo>0 or hi<0):continue
                score=(int(bool(a.free_symbols)),sp.count_ops(a)*5+sp.count_ops(b),sp.count_ops(a),int(str(v)[1:]),i)
                choices.append((score,i,v,a,b))
        if not choices:break
        _,i,v,a,b=min(choices,key=lambda z:z[0])
        value=sp.cancel(-b/a)
        steps.append((v,value,a))
        eq=[sp.cancel(e.subs(v,value)) for j,e in enumerate(eq) if j!=i]
        print('step',len(steps),v,'=',value,'remaining',len(eq),flush=True)
        if len(steps)>=90:break
    out={'initial':{str(k):str(v) for k,v in initial.items()},
         'steps':[(str(v),str(value),str(a)) for v,value,a in steps],
         'discarded_nonzero_factors':list(map(str,dict.fromkeys(discarded))),
         'remaining':[str(e) for e in eq]}
    (HERE/'support_guarded_exchange_normal_form_exploration.json').write_text(json.dumps(out,indent=2)+'\n')
    print('residuals',eq,flush=True)
    return s,x,initial,steps,eq


if __name__=='__main__':explore()
