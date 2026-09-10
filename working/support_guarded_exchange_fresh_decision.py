"""Fresh-decision scope gate and conditional response identity; no new dynamics."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_guarded_exchange_coarse_event as prior

HERE=Path(__file__).resolve().parent
law,model,cp=prior.law,prior.model,prior.cp


def parts(st,roles):
    rr=model.support(st,roles)
    core={a for a in rr if set(a[1])<=set(roles[0])}
    spectator={a for a in rr if set(a[1])<=set(roles[1])}
    cross=set(rr)-core-spectator
    assert {a[0] for a in core}=={'Ki','F'} and len(core)==2 and spectator
    return rr,core,spectator,cross


def moments(roles,vec):
    z=sum(vec.values());out=dict.fromkeys(('u','m','t','ell','spectator_zero'),Q(0))
    for (live,archive),mass in vec.items():
        d=dict(live);a,b=[d[n] for n in roles[0]];w=mass/z
        out['u']+=w*int(a==b==0)
        out['m']+=w*cp.g[a]*cp.g[b]
        out['t']+=w*int((a==0)!=(b==0))
        out['ell']+=w*int(cp.add(a,b)!=0)
        out['spectator_zero']+=w*int(prior.total(d[n] for n in roles[1])==0)
    assert out['m']==(1+63*out['u']-9*out['t'])/64
    return out


def statistics(st,roles,vec,b,s,x):
    rr,core,spectator,cross=parts(st,roles)
    assert len(spectator)==1  # singleton spectator in this helper
    accept=signal=leak=normalization=sp.S.Zero
    norm=sum(vec.values())
    for a in rr:
        weight=(2*b if a[0]=='Ki' else b) if a in core else s if a in spectator else x
        ns,nr,v=prior.evolve(st,roles,a,vec,str(a[:2]))
        mass=sp.Rational(sum(v.values())/norm)
        normalization+=weight*mass
        leak+=weight*sp.Rational(sum(w for (live,arch),w in v.items()
                                   if prior.total(dict(live)[n] for n in nr[0])!=0)/norm)
        if a in spectator or (a in core and a[0]=='Ki'):
            assert nr[0]==roles[0]
            accept+=weight*mass
            signal+=weight*sp.Rational(sum(w for (live,arch),w in v.items()
                                         if all(dict(live)[n]==0 for n in roles[0]))/norm)
    return tuple(sp.expand(z) for z in (accept,signal,leak,normalization))


def replay(word):
    st=model.base.BASE;roles=model.raw.canonical_roles(model.base.ROLES);vec=prior.preparation()
    events=[]
    for kind,names in word:
        a=cp.pick(st,kind,tuple(sorted(names)))
        st,roles,vec=prior.evolve(st,roles,a,vec,str(len(events)))
        events.append(a)
    return st,roles,vec,events


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    previous=json.loads((HERE/'support_guarded_exchange_coarse_event.json').read_text())
    check('previous_coarse_gate_and_sources_unchanged',previous['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in previous['source_sha256'].items()))
    cert=json.loads((HERE/'support_guarded_exchange_interval.json').read_text())
    check('positive_law_certificate_rerun',prior.interval.verify(cert)['all_checks_pass'])
    system=law.system();b,s,x,u,m,t,ell=sp.symbols('b s x u m t ell',real=True)
    Z=(2+m/2)*b+s;N=u*(sp.Rational(5,2)*b+s);H=3*b
    check('general_fresh_decision_identity',sp.expand(6*(N-u*Z)-u*(1-m)*H)==0)
    d=1-u-t/2-ell;mm=(1+63*u-9*t)/64
    X=1-3*b-s;L=ell+d*X
    check('singleton_corrected_charge_identity',
          sp.expand((2-mm)*d*(N-u*Z).subs(m,mm)-u*(1-mm)*(d*(1-Z.subs(m,mm))-(L-ell)))==0)
    zz,yy,ll=sp.symbols('Z Y L')
    corrected=(2-mm)*d*zz*(yy-u)-u*(1-mm)*(d*(1-zz)-(ll-ell))
    old=(127-63*u)*zz*(yy-u)-63*u*((1-u)*(1-zz)-ll)
    check('neutral_slice_reduces_to_previous_identity_without_illicit_division',
          sp.expand(corrected.subs({t:0,ell:0})-(1-u)*old/64)==0)
    old_residual=(127-63*u)*(N-u*Z).subs(m,mm)-63*u*((1-u)*(1-Z.subs(m,mm))-L)
    check('exact_defect_of_old_identity_outside_neutral_sector',
          sp.expand(old_residual-u*(63*ell*(1-X)+sp.Rational(9,2)*t*b-sp.Rational(63,2)*t*X))==0)
    counts=Counter();singleton=[];census=[]
    for i,(st,roles,prefix) in enumerate(system['reps']):
        if model.base.phase(st,roles[0])!='I':continue
        rr,core,spectator,cross=parts(st,roles)
        counts['core_decision_interfaces']+=1
        counts['spectator_phase_'+model.base.phase(st,roles[1])]+=1
        for a in spectator:
            assert not model.base.active(roles,a)
            assert not set(a[1])&set(roles[0])
            for qs in product(range(9),repeat=len(a[1])):
                assert cp.profile(a[0],qs,False)==1 and sum(w for _,_,w in cp.native(a[0],qs))==1
                counts['spectator_TP_input_columns']+=1
        # Full core effect matrix is diagonal by the native orthogonal records.
        for qa,qb in product(range(9),repeat=2):
            uk=int(qa==qb==0);mk=cp.g[qa]*cp.g[qb]
            zk=2*b*sp.Rational(cp.profile('Ki',(qa,qb),True))+s
            nk=(2*b*sp.Rational(cp.profile('Ki',(qa,qb),True))+s)*uk
            assert sp.expand(6*(nk-uk*zk)-uk*(1-sp.Rational(mk))*3*b)==0
            assert sp.Rational(mk)==(1+63*uk-9*int((qa==0)!=(qb==0)))/sp.Integer(64)
            counts['core_effect_columns']+=1
        if len(roles[1])==1:
            singleton.append(i)
            assert len(cross) in (0,2)
            if cross:assert len({law.action_key(st,roles,a) for a in cross})==1
            for qa,qb in product(range(9),repeat=2):
                qc=cp.neg(cp.add(qa,qb))
                names=roles[0]+roles[1]
                vec={(tuple(sorted(zip(names,(qa,qb,qc)))),(('boundary-column',-1,0),)):Q(1)}
                mo=moments(roles,vec)
                za,na,la,norm=statistics(st,roles,vec,b,s,x)
                substitution={s:1-3*b-len(cross)*x}
                expected_ell=sp.Rational(mo['ell'])
                expected_d=1-sp.Rational(mo['u'])-sp.Rational(mo['t'])/2-expected_ell
                assert sp.expand((za-((2+sp.Rational(mo['m'])/2)*b+s)))==0
                assert sp.expand(na-sp.Rational(mo['u'])*(sp.Rational(5,2)*b+s))==0
                assert sp.expand((la-expected_ell-expected_d*len(cross)*x).subs(substitution))==0
                assert sp.expand(norm.subs(substitution))==1
                counts['singleton_global_neutral_native_columns']+=1
        census.append({'interface':i,'roles_size':list(map(len,roles)),
                       'spectator_actions':len(spectator),'exchange_actions':len(cross)})
    check('all_twenty_decision_interfaces_have_core_preserving_TP_spectator_menu',counts['core_decision_interfaces']==20)
    check('full_core_effect_identity_all_1620_columns',counts['core_effect_columns']==1620)
    check('five_singleton_contexts_classified',singleton==[0,4,38,42,43])
    check('singleton_exchange_rates_paired_equal_or_absent',True)
    check('corrected_charge_law_on_all_405_native_neutral_columns',counts['singleton_global_neutral_native_columns']==405)
    # Actual reachable failure of blindly transporting the old neutral formula.
    st,roles,vec,events=replay([('Ki',('A','C'))])
    mo=moments(roles,vec);rr,core,spec,cross=parts(st,roles)
    check('single_exchange_reaches_a_fresh_core_decision_with_charged_roles',
          mo=={'u':Q(1,2),'m':Q(7,16),'t':Q(1,2),'ell':Q(1,2),'spectator_zero':Q(1,2)} and
          len(roles[1])==1 and not cross)
    za,na,la,norm=statistics(st,roles,vec,b,1-3*b,0)
    check('counterexample_full_instrument_normalizes',norm==1)
    residual=sp.expand((127-63*sp.Rational(mo['u']))*(na-sp.Rational(mo['u'])*za)-
                      63*sp.Rational(mo['u'])*((1-sp.Rational(mo['u']))*(1-za)-la))
    check('old_neutral_identity_fails_exactly_on_reachable_prefix',residual==9*b/8+sp.Rational(63,4))
    check('general_fresh_identity_survives_same_counterexample',
          sp.expand(6*(na-sp.Rational(mo['u'])*za)-sp.Rational(mo['u'])*(1-sp.Rational(mo['m']))*3*b)==0)
    check('corrected_singleton_identity_survives_same_counterexample',sp.cancel(corrected.subs(
        {u:sp.Rational(mo['u']),t:sp.Rational(mo['t']),ell:sp.Rational(mo['ell']),
         zz:za,yy:na/za,ll:la}))==0)
    counter={'prefix':events,'roles':roles,'moments':{k:str(v) for k,v in mo.items()},
             'Z':str(za),'ZY':str(na),'L':str(la),'old_identity_residual':str(residual)}
    st,roles,vec,events=replay([('Ki',('A','C')),('Ki',('B','C')),
                               ('T',('B',)),('T',('C',))])
    mo=moments(roles,vec);rr,core,spec,cross=parts(st,roles)
    check('charged_counterexample_persists_after_both_core_owners_are_refreshed',
          mo['u']==Q(40,71) and mo['ell']==mo['t']==Q(31,71) and not cross and
          all(dict(st[1])[n]>=len(model.base.BASE[0])+2 for n in roles[0]))
    za,na,la,norm=statistics(st,roles,vec,b,1-3*b,0);uu=sp.Rational(mo['u'])
    residual=sp.expand((127-63*uu)*(na-uu*za)-63*uu*((1-uu)*(1-za)-la))
    check('old_identity_fails_at_fully_refreshed_decision',
          residual==sp.expand(sp.Rational(1240,5041)*(63+9*b/2)) and norm==1)
    refreshed_counter={'prefix':events,'roles':roles,'moments':{k:str(v) for k,v in mo.items()},
                       'old_identity_residual':str(residual)}
    # Honest renewal controls preserve the required sector but update its state.
    fused='F(A,B)';left='S0('+fused+')';right='S1('+fused+')'
    words={'Ki_return':[('Ki',('A','B')),('T',('A',)),('T',('B',))],
           'F_return':[('F',('A','B')),('S',(fused,)),('T',(left,)),('T',(right,))]}
    renewals={}
    for name,word in words.items():
        st,roles,vec,events=replay(word);mo=moments(roles,vec)
        assert model.raw.key(st,roles)==model.raw.key(model.base.BASE,model.base.ROLES)
        assert mo['ell']==mo['t']==0 and mo['spectator_zero']==1
        assert mo['u']==(Q(320,577) if name=='Ki_return' else Q(1,9))
        za,na,la,norm=statistics(st,roles,vec,b,s,x)
        sub={s:1-3*b-2*x};uu=sp.Rational(mo['u'])
        assert sp.expand(((127-63*uu)*(na-uu*za)-63*uu*((1-uu)*(1-za)-la)).subs(sub))==0
        renewals[name]={'prefix':events,'u':str(mo['u']),'moments':{k:str(v) for k,v in mo.items()}}
    check('both_native_renewals_restore_applicability_without_reset',len(renewals)==2)
    check('renewal_does_not_restore_original_half_zero_population',all(Q(v['u'])!=Q(1,2) for v in renewals.values()))
    # Coherence in the delivered pair is not inferred from its two moments.
    check('moment_identity_does_not_assume_neutral_core',cp.g[0]*cp.g[1]==-Q(1,8) and cp.g[1]*cp.g[1]==Q(1,64))
    out={'status':'Conditional identity extends to all fresh core decisions; old neutral charge identity does not hold at every return',
         'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),'census':census,
         'general_identity':'6*Z*(Y-u)=u*(1-m)*H',
         'definitions':{'G':'next event is core Ki or any supported within-spectator action',
                        'Z':'P(G)','Y':'P(current two core inputs remain both zero at output | G)',
                        'H':'P(next event is core Ki or core F)',
                        'u':'input probability both core charges are zero','m':'input expectation g(qA)g(qB)'},
         'singleton_corrected_identity':'(2-m)*d*Z*(Y-u)=u*(1-m)*(d*(1-Z)-(L-ell))',
         'old_identity_defect':'u*(63*ell*(1-X)+(9/2)*t*b-(63/2)*t*X), X=1-3*b-s',
         'singleton_extra_data':{'t':'input probability exactly one core charge is zero',
                                  'ell':'input probability core total charge is nonzero',
                                  'd':'1-u-t/2-ell','m':'(1+63*u-9*t)/64'},
         'counterexample':counter,'fully_refreshed_counterexample':refreshed_counter,'native_renewals':renewals,
         'scope':['fixed current core-decision interface and conditioned delivered state; no claim about pooling unlike contexts',
                  'general response law does not require spectator singleton or neutral charge sector',
                  'corrected L law uses singleton spectator, globally neutral live sector, and paired equal exchanges or no exchanges',
                  'old neutral law applies when the singleton is neutral and the core total is zero; those conditions are not exchange invariant',
                  'u and m suffice for this scalar response identity, not for full quantum-state evolution or moment closure',
                  'no reset, rate selection, stationary state, observer trigger, geometry or QG derived'],
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
              ['support_guarded_exchange_fresh_decision.py','support_guarded_exchange_coarse_event.py',
               'support_guarded_exchange_coarse_event.json','support_guarded_exchange_interval.json']}}
    (HERE/'support_guarded_exchange_fresh_decision.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
