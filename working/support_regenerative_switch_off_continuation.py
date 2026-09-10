"""Rational polynomial-tube continuation, not sampled-point certification.

Build uses scipy only to propose centers. Verify uses rational arithmetic.
The path parameter labels laws; it is not a physical clock or a selected rate.
"""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import hashlib
import json
import gzip
import numpy as np
import sympy as sp
from scipy.optimize import root
import support_regenerative_exchange_switch_off as source

HERE=Path(__file__).resolve().parent
CERT=HERE/'support_regenerative_switch_off_continuation_certificate.json.gz'
RESULT=HERE/'support_regenerative_switch_off_continuation.json'


def system():
    p,A,z,left,q,s,eq=source.endpoint_analysis()
    z0=[Q(v) for v in z.subs(s,sp.Rational(25,2288))]
    assert sp.expand(q+sp.Rational(3265,38934896)*(2288*s-25))==0
    lin=[{j:Q(A[i,j]) for j in range(185) if A[i,j]} for i in range(185)]
    const=[Q(0)]*182+[-Q(1,16),-Q(3,11),-Q(1,7)]
    quads=[{} for _ in range(185)]
    def add(n,a,b,c):
        pair=tuple(sorted((a,b)));quads[n][pair]=quads[n].get(pair,Q(0))+c
    for k,(kind,ind) in enumerate(eq):
        if kind=='square':
            a,b,c,d=ind
            if k!=122:add(k,a,b,Q(1));add(k,c,d,Q(-1))
            if left[k]:add(122,a,b,Q(left[k]));add(122,c,d,-Q(left[k]))
    lin[122]={};const[122]=Q(0)
    quads=[{k:v for k,v in row.items() if v} for row in quads]
    def evaluate(z,t):
        f=np.array(const,float);J=np.zeros((185,185))
        for n in range(185):
            for i,v in lin[n].items():f[n]+=float(v)*z[i];J[n,i]+=float(v)
            scale=1 if n==122 else t
            for (a,b),v in quads[n].items():
                c=float(v)*scale;f[n]+=c*z[a]*z[b]
                J[n,a]+=c*z[b];J[n,b]+=c*z[a]
        return f,J
    return p,z0,lin,const,quads,evaluate


def conv(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c


def coefficients(Y,D,lo,hi,lin,const,quads):
    # u in [-1,1]; t = midpoint + halfwidth*u.
    Z=[[Q(v,D) for v in row] for row in Y]
    degree=len(Z[0])-1;size=2*degree+2
    F=[[Q(0)]*size for _ in range(185)]
    J=[{} for _ in range(185)]
    tc=(lo+hi)/2;th=(hi-lo)/2
    for n in range(185):
        F[n][0]=const[n]
        for i,v in lin[n].items():
            for k,x in enumerate(Z[i]):F[n][k]+=v*x
            J[n][i]=[v]+[Q(0)]*(degree+1)
        scale=[Q(1)] if n==122 else [tc,th]
        for (a,b),v in quads[n].items():
            for k,x in enumerate(conv(conv(Z[a],Z[b]),scale)):F[n][k]+=v*x
            for i,j in ((a,b),(b,a)):
                if i not in J[n]:J[n][i]=[Q(0)]*(degree+2)
                for k,x in enumerate(conv(Z[j],scale)):J[n][i][k]+=v*x
    return Z,F,J


def rational_product(N,E,F):
    # Common-denominator integer products avoid millions of Fraction multiplies.
    den=lcm(*(v.denominator for row in F for v in row))
    arr=np.array([[int(v*den) for v in row] for row in F],dtype=object)
    return N@arr,E*den


def tube_bounds(p,lin,const,quads,segment):
    lo=Q(segment['lo']);hi=Q(segment['hi']);D=segment['D'];E=segment['E']
    Y=segment['Y'];NN=[np.array(a,dtype=object) for a in segment['N']];r=Q(segment['radius'])
    assert len(Y)==185 and all(len(row)==6 for row in Y)
    assert len(NN)==6 and all(N.shape==(185,185) for N in NN) and D>0 and E>0 and r>0 and 0<=lo<hi<=1
    assert all(type(v) is int for row in Y for v in row)
    assert all(type(v) is int for mat in segment['N'] for row in mat for v in row)
    Z,F,J=coefficients(Y,D,lo,hi,lin,const,quads)
    fden=lcm(*(v.denominator for row in F for v in row))
    Fi=np.array([[int(v*fden) for v in row] for row in F],dtype=object)
    RF=np.zeros((185,len(F[0])+5),dtype=object);Rden=E*fden
    for k,N in enumerate(NN):RF[:,k:k+len(F[0])]+=N@Fi
    correction=Q(max(sum(abs(int(x)) for x in row) for row in RF),Rden)
    jd=lcm(*(x.denominator for row in J for poly in row.values() for x in poly))
    defect=[np.zeros((185,185),dtype=object) for _ in range(12)]
    for n,row in enumerate(J):
        for j,poly in row.items():
            for k,x in enumerate(poly):
                if x:
                    for m,N in enumerate(NN):defect[k+m][:,j]-=N[:,n]*int(x*jd)
    defect[0]+=np.eye(185,dtype=object)*(E*jd)
    totals=np.zeros(185,dtype=object)
    for mat in defect:totals+=np.sum(np.abs(mat),axis=1)
    eta=Q(int(max(totals)),E*jd)
    # Hessian row absolute-entry sum for c*z_a*z_b is 2*abs(c),
    # also when a=b. Bound t over the full segment before preconditioning.
    h=[2*sum(abs(v) for v in row.values())*(1 if n==122 else hi)
       for n,row in enumerate(quads)]
    H,Hden=rational_product(sum(abs(N) for N in NN),E,[[v] for v in h])
    L=Q(int(max(H[:,0])),Hden)
    contraction=eta+L*r
    zlower=[row[0]-sum(abs(x) for x in row[1:])-r for row in Z]
    lowerX=min(zlower[i] for i,x in enumerate(p) if x==0)
    lowerOther=min(x+min(Q(0),hi*zlower[i]) for i,x in enumerate(p) if x>0)
    return {'correction':correction,'jacobian_defect':eta,'hessian_bound':L,
            'contraction':contraction,'self_mapping':correction+contraction*r,
            'radius':r,'exchange_slope_lower':lowerX,'nonexchange_lower':lowerOther}


def build(parts=32):
    p,z0,lin,const,quads,evaluate=system()
    # Degree-five interpolation, shared rational endpoint centers between tubes.
    nodes=[Q(-1)+Q(2*j,5) for j in range(6)]
    V=sp.Matrix([[sp.Rational(x)**k for k in range(6)] for x in nodes]).inv()
    rawD=2**46;rawE=2**38;r=Q(1,2**18)
    times=sorted({Q(i,parts)+Q(j,5*parts) for i in range(parts) for j in range(6)})
    values={};guess=np.array(z0,float)
    for t in times:
        fit=root(lambda z:evaluate(z,float(t))[0],guess,
                 jac=lambda z:evaluate(z,float(t))[1],tol=1e-11)
        guess=fit.x
        assert max(abs(evaluate(guess,float(t))[0]))<1e-11
        values[t]=[int(round(x*rawD)) for x in guess]
    segments=[]
    for i in range(parts):
        lo=Q(i,parts);hi=Q(i+1,parts)
        samples=sp.Matrix([values[lo+Q(j,5*parts)] for j in range(6)])
        polynomials=(V*samples).T
        mult=lcm(*(int(x.q) for x in polynomials));D=rawD*mult
        Y=[[int(polynomials[n,k]*mult) for k in range(6)] for n in range(185)]
        inverses=[]
        for j in range(6):
            t=lo+Q(j,5*parts);zz=np.array(values[t],float)/rawD
            inv=np.linalg.inv(evaluate(zz,float(t))[1])
            inverses.append(np.array([[int(round(v*rawE)) for v in row] for row in inv],dtype=object))
        vmult=lcm(*(int(x.q) for x in V));E=rawE*vmult
        N=[sum(int(V[k,j]*vmult)*inverses[j] for j in range(6)).tolist() for k in range(6)]
        seg={'lo':str(lo),'hi':str(hi),'D':D,'Y':Y,'E':E,'N':N,'radius':str(r)}
        b=tube_bounds(p,lin,const,quads,seg)
        print(i,{k:float(v) for k,v in b.items()},flush=True)
        assert b['contraction']<1 and b['self_mapping']<r and b['exchange_slope_lower']>0 and b['nonexchange_lower']>0
        segments.append(seg)
    sources=['support_regenerative_switch_off_continuation.py',
             'support_regenerative_exchange_switch_off.py',
             'support_joint_regenerative_exchange_interval.json']
    cert={'segments':segments,'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources}}
    with gzip.open(CERT,'wt',encoding='utf8') as f:json.dump(cert,f)
    verify(cert)


def verify(cert=None):
    if cert is None:
        with gzip.open(CERT,'rt',encoding='utf8') as f:cert=json.load(f)
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    check('certificate_sources_unchanged',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items()))
    old=json.loads(source.prior.CERT.read_text())
    check('original_certificate_sources_unchanged',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in old['source_sha256'].items()))
    check('original_certificate_reruns',source.prior.verify(old)['all_checks_pass'])
    p,z0,lin,const,quads,_=system()
    segs=cert['segments'];bounds=[]
    check('closed_parameter_interval_covered',Q(segs[0]['lo'])==0 and Q(segs[-1]['hi'])==1 and
          all(Q(a['hi'])==Q(b['lo']) for a,b in zip(segs,segs[1:])))
    def endpoint(seg,side):return [sum(Q(v,seg['D'])*side**k for k,v in enumerate(row)) for row in seg['Y']]
    check('adjacent_tubes_have_identical_endpoint_centers',all(endpoint(a,1)==endpoint(b,-1) for a,b in zip(segs,segs[1:])))
    for i,seg in enumerate(segs):
        b=tube_bounds(p,lin,const,quads,seg);bounds.append(b)
        assert b['contraction']<1 and b['self_mapping']<b['radius']
        assert b['exchange_slope_lower']>0 and b['nonexchange_lower']>0
        print('verified tube',i,flush=True)
    check('every_tube_is_strictly_contracting_and_self_mapping',True)
    check('all_exchange_slopes_and_nonexchange_weights_stay_positive',True)
    first=segs[0];last=segs[-1]
    check('exact_regularized_endpoint_inside_first_tube',max(abs(a-b) for a,b in zip(z0,endpoint(first,-1)))<Q(first['radius']))
    oldcenter=[Q(v,old['center_denominator']) for v in old['center_numerators']]
    check('original_exact_root_box_embedded_in_last_tube',max(abs(a-b-c) for a,b,c in zip(oldcenter,p,endpoint(last,1)))+Q(old['radius'])<Q(last['radius']))
    # Direct all-equation check at p0: no log argument is used on the zero face.
    reps,edges,rows,squares,balance=source.model.system(False)
    check('endpoint_all_original_equations_exact',all(sum(p[e] for e in row)==1 for row in rows) and
          all(p[a]*p[b]==p[c]*p[d] for a,b,c,d in squares) and all(p[a]==2*p[b] for a,b in balance))
    check('exact_endpoint_slope_matches_registered_pins',z0[130]==Q(1,16) and z0[166]==Q(3,11) and z0[24]==Q(1,7))
    zero=dict(first);zero['N']=[[[0]*185 for _ in range(185)] for _ in range(6)]
    zb=tube_bounds(p,lin,const,quads,zero)
    check('zero_preconditioner_rejected',zb['contraction']==1 and zb['self_mapping']==zb['radius'])
    bad=dict(first);bad['Y']=[row.copy() for row in first['Y']];bad['Y'][166][0]+=bad['D']
    bb=tube_bounds(p,lin,const,quads,bad)
    check('corrupted_center_negative_control_rejected',bb['self_mapping']>=bb['radius'] or bb['contraction']>=1)
    out={'status':'CERTIFIED continuous exchange switch-off on the component containing the original law',
         'all_checks_pass':all(checks.values()),'checks':checks,'tube_count':len(segs),
         'path_pins':{'130':'1/2+t/16','166':'3t/11','24':'t/7'},
         'endpoint_exchange_slopes_min':str(min(z0[i] for i,x in enumerate(p) if not x)),
         'endpoint_exchange_slopes_max':str(max(z0[i] for i,x in enumerate(p) if not x)),
         'alpha_derivative_at_zero':str(Q(3,2)*z0[0]),'chi_derivative_at_zero':str(z0[3]),
         'zeta_derivative_at_zero':str(z0[24]),
         'bounds':[ {k:str(v) for k,v in b.items()} for b in bounds],
         'worst_bounds_approx':{'contraction':float(max(b['contraction'] for b in bounds)),
                               'self_mapping':float(max(b['self_mapping'] for b in bounds)),
                               'exchange_slope_lower':float(min(b['exchange_slope_lower'] for b in bounds)),
                               'nonexchange_lower':float(min(b['nonexchange_lower'] for b in bounds))},
         'scope':['supplied rational interpolation of laws, not physical time or a selected coupling',
                  'one connected arc, not the complete admissible region or all its components',
                  'positive t uses previously proved log-span and native CP sufficiency; endpoint checked directly',
                  'no continuum scaling, emergent metric, or QG claim']}
    RESULT.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='bounds'},indent=2))


if __name__=='__main__':
    import sys
    if '--build' in sys.argv:build(int(sys.argv[sys.argv.index('--build')+1]))
    else:verify()
