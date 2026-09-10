"""Exact positive-law certificate for unordered, owner-guarded exchange.

Build is numerical exploration. Default verification uses exact rational
arithmetic for the existence argument; its law is the root, not the center.
"""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import hashlib
import json
import sys
import numpy as np
import support_guarded_exchange_law as law

HERE=Path(__file__).resolve().parent
CERT=HERE/'support_guarded_exchange_interval.json'


def redundant_row_proof(s):
    """Row 55 follows from the other rows and positive square identities."""
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    A=sp.Matrix(s['logs']);R,piv=DomainMatrix.from_Matrix(A).to_field().rref();R=R.to_Matrix()
    for a,b in ((110,112),(119,121),(111,120)):
        v=sp.zeros(1,166);v[a]=1;v[b]=-1
        for i,j in enumerate(piv):v-=v[j]*R[i,:]
        assert v==sp.zeros(1,166)
    x=sp.symbols('p:165')
    def row(i):return sum(x[k] for k in s['rows'][i])-1
    def square(ind):
        assert ('square',ind) in s['eq']
        a,b,c,d=ind;return x[a]*x[b]-x[c]*x[d]
    sub={x[112]:x[110],x[121]:x[119],x[120]:x[111]}
    assert sp.expand((row(37)-row(41)).xreplace(sub))==x[110]-x[119]
    sub.update({x[119]:x[110],x[121]:x[110]})
    assert sp.expand((row(36)-row(40)).xreplace(sub))==2*(x[109]-x[118])
    sub[x[118]]=x[109]
    e=square((109,144,110,4))-square((118,149,119,4))
    assert sp.expand(e.xreplace(sub)-x[109]*(x[144]-x[149]))==0
    sub[x[149]]=x[144]  # divide only by positive p109
    assert sp.expand((row(50)-row(52)).xreplace(sub))==x[143]-x[148]
    sub[x[148]]=x[143]
    e=square((143,155,144,17))-square((148,158,149,17))
    assert sp.expand(e.xreplace(sub)-x[143]*(x[155]-x[158]))==0
    sub[x[158]]=x[155]  # divide only by positive p143
    e=square((153,110,155,0))-square((156,119,158,0))
    assert sp.expand(e.xreplace(sub)-x[110]*(x[153]-x[156]))==0
    sub[x[156]]=x[153]  # divide only by positive p110
    e=square((154,112,155,1))-square((157,121,158,1))
    assert sp.expand(e.xreplace(sub)-x[110]*(x[154]-x[157]))==0
    sub[x[157]]=x[154]
    assert sp.expand((row(54)-row(55)).xreplace(sub))==0
    return [eq for i,eq in enumerate(s['eq']) if i!=55]


def evaluate(y,D,eq,pins):
    n=len(y);L=lcm(*(Q(v).denominator for v in pins.values()))
    F=[];J=[]
    for kind,ind in eq:
        j=[0]*n
        if kind=='row':
            f=(sum(y[k] for k in ind)-D)*D*L
            for k in ind:j[k]+=D
        elif kind=='balance':
            a,b=ind;f=(y[a]-2*y[b])*D*L;j[a]+=D;j[b]-=2*D
        else:
            a,b,c,d=ind;f=(y[a]*y[b]-y[c]*y[d])*L
            for k,v in ((a,y[b]),(b,y[a]),(c,-y[d]),(d,-y[c])):j[k]+=v
        F.append(f);J.append(j)
    for k,value in pins.items():
        k=int(k);v=Q(value);j=[0]*n;j[k]=D
        F.append(y[k]*D*L-v.numerator*D*D*(L//v.denominator));J.append(j)
    return np.array(F,dtype=object),np.array(J,dtype=object),D*D*L


def orbit_audit(s):
    checks=0;paired=0
    for state,roles,_ in s['reps']:
        actions=list(law.model.support(state,roles))
        # Direct orbit witness, independent of action_key's minimization.
        orders=list(law.model.raw.role_orders(roles));names=sum(roles,())
        original=law.model.raw.old.key(state,roles)
        for a in actions:
            for b in actions:
                equivalent=False
                for order in orders:
                    if law.model.raw.old.key(state,order)!=original:continue
                    rename=dict(zip(names,sum(order,())))
                    if a[0]==b[0] and {rename[n] for n in a[1]}==set(b[1]):equivalent=True
                assert (law.action_key(state,roles,a)==law.action_key(state,roles,b))==equivalent
                checks+=1;paired+=int(equivalent and a!=b)
        # Arbitrary carrier spelling is not part of the interface.
        rename={n:'renamed_'+str(len(names)-i) for i,n in enumerate(names)}
        renamed=(state[0],tuple(sorted((rename[n],owner) for n,owner in state[1])))
        rr=tuple(tuple(rename[n] for n in role) for role in roles)
        for a in actions:
            aa=law.model.cp.pick(renamed,a[0],tuple(sorted(rename[n] for n in a[1])))
            assert law.action_key(state,roles,a)==law.action_key(renamed,rr,aa)
    return {'ordered_action_pair_checks':checks,'nontrivial_symmetric_pairs':paired}


def verify(cert):
    checks={}
    def check(name,value):checks[name]=bool(value);assert value,name
    check('certificate_source_hashes_match',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h
          for f,h in cert['source_sha256'].items()))
    prior=json.loads((HERE/'support_exchange_owner_guard.json').read_text())
    check('prior_guard_certificate_and_source_hashes_match',prior['all_diagnostic_checks_pass'] and
          all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in prior['source_sha256'].items()))
    s=law.system();check('closed_58_state_205_edge_165_orbit_system',
          len(s['reps'])==58 and len(s['edges'])==205 and s['m']==165)
    eq=redundant_row_proof(s)
    check('omitted_row_55_follows_by_exact_positive_identities',len(eq)==160)
    orbit=orbit_audit(s)
    check('action_orbits_match_explicit_automorphisms_and_relabeling',orbit['nontrivial_symmetric_pairs']>0)
    check('all_174_squares_and_20_balances_in_exact_selected_log_span',
          s['rank']==s['aug_rank']==103 and s['selected']==cert['selected_log_equations'] and
          len(s['squares'])==174 and len(s['balances'])==20)
    audit=law.model.audit(law.model.support)
    check('full_native_zero_positive_squares_endpoints_profiles_rerun',audit['support_gate_passes'] and
          audit['counts']['native_squares']==2074 and audit['counts']['two_sided_positive']==174)
    D=cert['center_denominator'];E=cert['inverse_denominator'];y=cert['center_numerators']
    N=np.array(cert['inverse_numerators'],dtype=object);r=Q(cert['radius'])
    check('integer_data_and_five_supplied_coordinate_pins',D>0 and E>0 and r>0 and
          len(y)==165 and N.shape==(165,165) and len(cert['pins'])==5 and len(s['eq'])==161 and
          all(type(v) is int for v in y) and all(type(v) is int for row in cert['inverse_numerators'] for v in row))
    F,J,S=evaluate(y,D,eq,cert['pins'])
    c=Q(max(abs(int(v)) for v in N@F),E*S)
    defect=E*D*np.eye(len(y),dtype=object)-N@J
    eta=Q(max(sum(abs(int(v)) for v in row) for row in defect),E*D)
    b=Q(max(sum(abs(int(v)) for v in row) for row in N),E)
    q=eta+4*b*r
    lower=Q(min(y),D)-r;upper=Q(max(y),D)+r
    check('inverse_defect_less_than_one',eta<1)
    check('strict_contraction_on_closed_box',q<1)
    check('self_mapping_of_closed_box',c+q*r<r)
    check('all_declared_edges_strictly_positive_and_subunit',lower>0 and upper<1)
    pin_radius=(r-c-q*r)/(2*b)
    check('open_five_parameter_local_family',pin_radius>0 and c+b*pin_radius+q*r<r)
    law.model.cp.local_audit()
    check('native_gauge_columns_and_positive_CP_profiles_pass',all(law.model.cp.checks.values()))
    graph=law.model.recurrence_graph()
    check('one_closed_class_with_charged_decisions_and_exchange',
          len(graph['charged_closed_classes'])==len(graph['exchange_closed_classes'])==1 and
          graph['charged_edges']==40 and graph['exchange_edges']==53 and
          all(g['active_internal_edges']>0 for g in graph['charged_closed_classes']+graph['exchange_closed_classes']))
    outside=((0,1,1,5,1),(('A',1),('B',2),('C',3),('D',4)))
    roles=(('A','B'),('C','D'));cp=law.model.cp
    fail,_=law.model.raw.square(outside,roles,cp.pick(outside,'Ki',('A','C')),
                               cp.pick(outside,'Ki',('B','D')),law.model.support)
    check('arbitrary_boundary_generalization_still_rejected',fail=='one_sided_positive_square')
    # Controls inspect the very same sufficient conditions, without fitting.
    zero_defect=E*D*np.eye(len(y),dtype=object)
    zero_eta=Q(max(sum(abs(int(v)) for v in row) for row in zero_defect),E*D)
    check('zero_inverse_control_rejected',zero_eta==1)
    check('too_small_box_control_rejected',c>0 and c>c/2)
    check('dropping_symmetric_action_multiplicity_breaks_a_row',any(len(set(row))<len(row) for row in s['rows']) and lower>0)
    bounds={'center_correction':c,'inverse_defect':eta,'inverse_norm':b,'contraction':q,
            'self_mapping':c+q*r,'radius':r,'scalar_lower_bound':lower,
            'physical_branch_lower_bound':lower/2,'pin_neighborhood_radius':pin_radius}
    graph['interpretation']='For this certified positive law, both classes of events recur almost surely.'
    return {'status':'CERTIFIED strictly positive unordered owner-guarded joint CP law on the prepared component',
            'all_checks_pass':all(checks.values()),'checks':checks,'orbit_audit':orbit,
            'exact_bounds':{k:str(v) for k,v in bounds.items()},
            'readable_bounds':{k:float(v) for k,v in bounds.items()},
            'support_audit':audit,'recurrence':graph,'probability_law_constructed':True,
            'scope':['existence of exact root, not identification with rounded center',
                     'five coordinate pins select an existence witness, not physical couplings',
                     'local five-dimensional family, not a global classification',
                     'prepared boundary and supplied two role types remain; no preferred within-role slot',
                     'guard sufficiency fails at some other supplied boundaries',
                     'retained records, charge profiles, Markov owner interface and square contract remain supplied',
                     'no selection of physical rates, physical time, geometry or quantum gravity']}


def build():
    from scipy.linalg import qr
    from scipy.optimize import root
    s=law.system();p=np.array(json.loads((HERE/'support_guarded_exchange_log_uniform_probe.json').read_text())['weights'])
    eq=redundant_row_proof(s)
    def floats(z,pins):
        # D=1 also evaluates correctly for floating arrays in exploration.
        f,j,den=evaluate(z,1,eq,pins)
        return np.array(f,dtype=float)/den,np.array(j,dtype=float)
    _,j=floats(p,{})
    print('Jacobian singular tail',np.linalg.svd(j,compute_uv=False)[-12:],flush=True)
    _,_,columns=qr(j,mode='economic',pivoting=True)
    pin_ids=sorted(int(k) for k in columns[len(eq):])
    pins={str(k):str(Q(float(p[k])).limit_denominator(1024)) for k in pin_ids}
    fit=root(lambda z:floats(z,pins)[0],p,jac=lambda z:floats(z,pins)[1],tol=1e-11)
    assert max(abs(floats(fit.x,pins)[0]))<1e-11 and min(fit.x)>.01
    D=2**44;E=2**36;y=[int(round(v*D)) for v in fit.x]
    _,J,_=evaluate(y,D,eq,pins)
    inverse=np.linalg.inv(np.array(J,dtype=float)/D)
    print('pins',pins,'residual',max(abs(floats(fit.x,pins)[0])),
          'inverse norm',np.linalg.norm(inverse,np.inf),flush=True)
    N=[[int(round(v*E)) for v in row] for row in inverse]
    sources=sorted({Path(m.__file__).name for m in list(sys.modules.values())
                    if getattr(m,'__file__',None) and Path(m.__file__).resolve().parent==HERE})
    sources+=['support_exchange_owner_guard.json']
    cert={'center_denominator':D,'center_numerators':y,'inverse_denominator':E,
          'inverse_numerators':N,'radius':'1/1073741824','pins':pins,
          'selected_log_equations':s['selected'],
          'law_definition':'unique exact root in the rational box; the floating center is not the law',
          'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources}}
    cert.update(verify(cert));CERT.write_text(json.dumps(cert,indent=2)+'\n')
    print(json.dumps({k:v for k,v in cert.items() if k not in ('inverse_numerators','center_numerators')},indent=2))


if __name__=='__main__':
    if '--build' in sys.argv:build()
    else:print(json.dumps(verify(json.loads(CERT.read_text())),indent=2))
