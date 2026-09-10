"""Support-first joint occurrence-law feasibility, without fixed rate assumptions."""
from collections import Counter, deque
from itertools import combinations
from pathlib import Path
import hashlib
import json

import support_regenerative_exchange_gate as ex

base, cp = ex.base, ex.cp
HERE = Path(__file__).resolve().parent


def key(state, roles):
    names = sum(roles, ())
    assert set(names) == set(dict(state[1])) and len(names) <= 4
    owners = [dict(state[1])[n] for n in names]
    def rel(u,v):
        if u == v: return 0
        if state[0][v] >> u & 1: return 1
        if state[0][u] >> v & 1: return -1
        return 2
    return (tuple(map(len, roles)), tuple(rel(u,v) for u in owners for v in owners))


def support(state, roles, coowned):
    out = {a:r for a,(_,r) in base.row(state,roles).items()}
    x = ex.exchange(state,roles,coowned)
    if x is not None: out[x] = ex.crossed_roles(roles)
    return out


def short(a):
    return a[0]+'('+','.join(a[1])+')'


def predicted_key(state, roles, a, nr):
    # Independent finite-interface update. The new owner lies above precisely
    # the old live owners <= a consumed owner. The rest of the archive is inert
    # for this SUPPORT rule; this is not an assumption about scalar weights.
    k = key(state,roles)
    old = sum(roles,()); n = len(old)
    mat = k[1]
    consumed = [old.index(t) for t in a[1]]
    targets = sum(nr,())
    fresh = set(a[1]) if a[0] not in ('S','F') else set(targets)-set(old)
    def rel(x,y):
        xf,yf = x in fresh,y in fresh
        if xf and yf: return 0
        if not xf and not yf: return mat[old.index(x)*n+old.index(y)]
        survivor = y if xf else x
        i = old.index(survivor)
        below = any(mat[i*n+j] in (0,1) for j in consumed)
        return (-1 if xf else 1) if below else 2
    return (tuple(map(len,nr)),tuple(rel(x,y) for x in targets for y in targets))


def census(coowned):
    initial = (base.BASE,base.ROLES,())
    todo = deque([initial]); ids = {key(*initial[:2]):0}
    counts = Counter(); witnesses = []
    while todo:
        state,roles,path = todo.popleft()
        rr = support(state,roles,coowned)
        counts['states'] += 1
        for a,nr in rr.items():
            ns = cp.step(state,a); nk = key(ns,nr)
            assert nk == predicted_key(state,roles,a,nr)
            counts['positive_edges'] += 1
            if nk not in ids:
                assert len(ids) < 10000, 'Interface budget reached; do not claim closure'
                ids[nk] = len(ids); todo.append((ns,nr,path+(short(a),)))
        for a,b in combinations(cp.menu(state),2):
            if set(a[1]) & set(b[1]): continue
            allowed=[]; endpoints=[]
            for x,y in ((a,b),(b,a)):
                if x not in rr:
                    allowed.append(False); endpoints.append(None); continue
                sx=cp.step(state,x); rx=rr[x]
                follow=support(sx,rx,coowned)
                yes=y in follow
                allowed.append(yes)
                endpoints.append(follow.get(y))
            counts['native_squares'] += 1
            n=len(state[0]); rename=dict(enumerate(range(n+2)))
            rename[n],rename[n+1]=n+1,n
            assert cp.shape(cp.step(cp.step(state,a),b)) == cp.shape(cp.step(cp.step(state,b),a),rename)
            if allowed[0] != allowed[1]:
                counts['one_sided_positive_squares'] += 1
                if len(witnesses)<3:
                    witnesses.append({'prefix':path,'roles':roles,'past':state[0],
                                      'live':state[1], 'a':short(a),'b':short(b),
                                      'ab_allowed':allowed[0],'ba_allowed':allowed[1]})
            elif all(allowed):
                counts['two_sided_positive_squares'] += 1
                if endpoints[0] != endpoints[1]: counts['role_endpoint_mismatches'] += 1
            else: counts['two_sided_zero_squares'] += 1
    return {'counts':dict(counts),'witnesses':witnesses}


def system(coowned):
    def aid(roles,a):
        return a[0],tuple(sorted(sum(roles,()).index(t) for t in a[1]))
    todo=deque([(base.BASE,base.ROLES)])
    ids={key(base.BASE,base.ROLES):0}; reps=[]; edges=[]; lookup={}; rows=[]
    while todo:
        state,roles=todo.popleft(); i=ids[key(state,roles)]
        assert i == len(reps)
        reps.append((state,roles)); rr=[]
        for a,nr in support(state,roles,coowned).items():
            ns=cp.step(state,a); nk=key(ns,nr)
            if nk not in ids:
                ids[nk]=len(ids); todo.append((ns,nr))
            e=len(edges); lookup[i,aid(roles,a)]=e; rr.append(e)
            edges.append((i,ids[nk],a,nr))
        rows.append(rr)
    squares=[]; balance=[]
    for i,(state,roles) in enumerate(reps):
        rr=support(state,roles,coowned)
        if base.phase(state,roles[0]) == 'I':
            actions=[cp.pick(state,k,tuple(sorted(roles[0]))) for k in ('Ki','F')]
            balance.append(tuple(lookup[i,aid(roles,a)] for a in actions))
        for a,b in combinations(rr,2):
            if set(a[1]) & set(b[1]): continue
            quad=[]
            for x,y in ((a,b),(b,a)):
                e=lookup[i,aid(roles,x)]; j=edges[e][1]; r1=rr[x]
                sx=cp.step(state,x)
                if y not in support(sx,r1,coowned): break
                assert base.active(roles,y)==base.active(r1,y)
                quad.extend((e,lookup[j,aid(r1,y)]))
            if len(quad)==4: squares.append(tuple(quad))
    return reps,edges,rows,squares,balance


def exploratory_solve(coowned):
    import numpy as np
    from scipy.optimize import least_squares
    reps,edges,rows,squares,balance=system(coowned)
    # Log square and log balance equations are exactly linear. A bounded
    # numerical solve is diagnostic only, never a certificate of infeasibility.
    m=len(edges)
    a=np.zeros((len(squares)+len(balance),m)); b=np.zeros(len(a))
    for i,q in enumerate(squares):
        for e,sign in zip(q,(1,1,-1,-1)): a[i,e]+=sign
    for i,(k,f) in enumerate(balance,len(squares)):
        a[i,k]=1; a[i,f]=-1; b[i]=np.log(2)
    initial=np.zeros(m)
    for i,(st,rs) in enumerate(reps):
        rr=ex.row(st,rs,ex.Q(1,8),coowned)
        for e in rows[i]: initial[e]=np.log(float(rr[edges[e][2]][0]))
    def fun(z):
        p=np.exp(z)
        return np.r_[a@z-b,[sum(p[r])-1 for r in rows]]
    def jac(z):
        p=np.exp(z); j=np.zeros((len(rows),m))
        for i,r in enumerate(rows): j[i,r]=p[r]
        return np.vstack((a,j))
    fit=least_squares(fun,initial,jac=jac,bounds=(-20,0),max_nfev=500,
                      ftol=1e-12,xtol=1e-12,gtol=1e-12)
    p=np.exp(fit.x)
    return {'coowned':coowned,'edges':m,'squares':len(squares),'balance':len(balance),
            'log_constraint_rank':int(np.linalg.matrix_rank(a)),
            'residual':float(max(abs(fun(fit.x)))),'min_weight':float(min(p)),
            'nfev':fit.nfev,'weights':p.tolist()}


def pinned_probe():
    import numpy as np
    from scipy.optimize import least_squares
    from scipy.linalg import qr
    from fractions import Fraction as Q
    trial=exploratory_solve(False)
    _,edges,rows,squares,balance=system(False)
    p=np.array(trial['weights']); m=len(p)
    def fun(p):
        return np.array([sum(p[r])-1 for r in rows]+[p[a]*p[b]-p[c]*p[d] for a,b,c,d in squares]
                        +[p[a]-2*p[b] for a,b in balance])
    def jac(p):
        out=np.zeros((len(rows)+len(squares)+len(balance),m)); n=0
        for r in rows: out[n,r]=1; n+=1
        for a,b,c,d in squares:
            out[n,a]+=p[b]; out[n,b]+=p[a]; out[n,c]-=p[d]; out[n,d]-=p[c]; n+=1
        for a,b in balance: out[n,a]=1; out[n,b]=-2; n+=1
        return out
    j=jac(p); rank=np.linalg.matrix_rank(j)
    _,_,order=qr(j,pivoting=True,mode='economic'); free=order[rank:]
    fixed=[Q(float(p[i])).limit_denominator(16) for i in free]
    print('pin',list(zip(map(int,free),map(str,fixed))),flush=True)
    def f2(p): return np.r_[fun(p),p[free]-np.array(list(map(float,fixed)))]
    def j2(p): return np.vstack((jac(p),np.eye(m)[free]))
    fit=least_squares(f2,p,jac=j2,bounds=(1e-6,1),max_nfev=1000,ftol=1e-14,xtol=1e-14,gtol=1e-14)
    print('pinned residual',max(abs(f2(fit.x))),flush=True)
    for bound in (64,256,1024,10000,100000,1000000,10000000):
        q=[Q(float(v)).limit_denominator(bound) for v in fit.x]
        passes=[all(sum(q[e] for e in r)==1 for r in rows),
                all(q[a]*q[b]==q[c]*q[d] for a,b,c,d in squares),
                all(q[a]==2*q[b] for a,b in balance)]
        print('reconstruct',bound,passes,flush=True)
        if all(passes) and all(0<v<1 for v in q):
            out={'weights':list(map(str,q)),'pins':{str(i):str(v) for i,v in zip(free,fixed)},
                 'denominator_bound':bound,'numerical_rank_diagnostic':int(rank),
                 'status':'exact witness verified; pins supplied, not selected physics'}
            (HERE/'support_joint_regenerative_exchange_rational_witness.json').write_text(json.dumps(out,indent=2)+'\n')
            return
    print('No exact reconstruction; do not promote fit')
    return {'weights':fit.x.tolist(),'pins':{str(i):str(v) for i,v in zip(free,fixed)},
            'numerical_rank_diagnostic':int(rank)}


if __name__ == '__main__':
    import sys
    if '--explore' in sys.argv:
        print(json.dumps(exploratory_solve(False),indent=2))
    elif '--pin-probe' in sys.argv:
        pinned_probe()
    else:
        print(json.dumps({name:census(flag) for name,flag in [('Ki_only',False),('Ki_and_Kc',True)]},indent=2))
