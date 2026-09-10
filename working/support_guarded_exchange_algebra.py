"""Exact exploratory elimination; no numerical conclusion is promoted."""
import sympy as sp
import support_guarded_exchange_law as law


def reduce_system():
    s=law.system(); x=sp.symbols('p:'+str(s['m']))
    eq=[]
    for row in s['rows']:eq.append(sum(x[j] for j in row)-1)
    for a,b in s['balances']:eq.append(x[a]-2*x[b])
    for a,b,c,d in s['squares']:eq.append(x[a]*x[b]-x[c]*x[d])
    subs={}; zeros=[]
    while True:
        eq=list(dict.fromkeys(sp.expand(e) for e in eq if e!=0))
        linear=[]; other=[]
        for e in eq:
            # Original variables must be strictly positive. Discard only
            # monomial factors in those variables, never general factors.
            _,factors=sp.factor_list(e)
            remain=[]
            for f,n in factors:
                if f in x: zeros.append(str(f))
                else:remain.append(f**n)
            e=sp.expand(sp.prod(remain))
            if not e.free_symbols:
                print('CONTRADICTION',e,'original',eq,flush=True)
                return s,x,eq,subs
            (linear if sp.Poly(e).total_degree()==1 else other).append(e)
        print('elimination',len(subs),'linear',len(linear),'other',len(other),flush=True)
        if not linear:break
        variables=sorted(set().union(*(e.free_symbols for e in linear)),key=lambda a:int(str(a)[1:]))
        A,b=sp.linear_eq_to_matrix(linear,variables)
        from sympy.polys.matrices import DomainMatrix
        red,piv=DomainMatrix.from_Matrix(A.row_join(b)).to_field().rref();red=red.to_Matrix()
        if len(variables) in piv:
            print('LINEAR CONTRADICTION',flush=True);return s,x,eq,subs
        new={variables[j]:red[i,-1]-sum(red[i,k]*variables[k] for k in range(j+1,len(variables))) for i,j in enumerate(piv)}
        subs={v:sp.expand(e.xreplace(new)) for v,e in subs.items()};subs.update(new)
        eq=[sp.expand(e.xreplace(new)) for e in other]
    print('remaining equations',*[sp.factor(e) for e in eq],sep='\n',flush=True)
    print('substitutions',subs,flush=True)
    return s,x,eq,subs


if __name__=='__main__':reduce_system()
