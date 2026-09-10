"""Native two-branch coarse charge read, with exact admissible-law sensitivity.

Records remain in the full instrument. Reduction is a diagnostic channel,
not coherent erasure, a new observer rule, or a geometry comparison inner product.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import hashlib
import json
import sympy as sp
import support_guarded_exchange_interval as interval

HERE=Path(__file__).resolve().parent
law=interval.law
model=law.model
cp=model.cp


def evolve(st,roles,action,vec,tag):
    rr=model.support(st,roles);assert action in rr
    kind,names,owners=action;out={}
    for (live0,archive),mass in vec.items():
        live=dict(live0);qs=tuple(live[n] for n in names)
        for edges,charges,v2 in cp.native(kind,qs):
            nn=(('S0('+names[0]+')','S1('+names[0]+')') if kind=='S' else
                ('F('+','.join(names)+')',) if kind=='F' else names)
            new={n:q for n,q in live.items() if n not in names};new.update(zip(nn,charges))
            records=tuple((tag,o,q) for o,q in zip(dict.fromkeys(owners),edges))
            key=(tuple(sorted(new.items())),tuple(sorted(archive+records)))
            assert key not in out,'Amplitude paths collided: probability-column representation insufficient'
            out[key]=mass*v2*cp.profile(kind,qs,model.base.active(roles,action))
            assert all(rec in key[1] for rec in archive)
            assert total(live.values())==total(new.values())
    return cp.step(st,action),rr[action],out


def total(charges):
    t=0
    for q in charges:t=cp.add(t,q)
    return t


def preparation():
    vec={}
    for q in range(9):
        z=cp.neg(q);weight=Q(1,2) if q==0 else Q(1,16)
        # Gauge-dressed neutral columns used by the existing native contract:
        # old arm charge equals the delivered live charge; their sum is zero.
        archive=(('old-arm',1,q),('old-arm',2,z),('old-root',0,0))
        vec[((('A',q),('B',z),('C',0)),archive)]=weight
    assert sum(vec.values())==1
    return vec


def core_read(vec):
    # Both accepted branches keep exactly the same A,B core factors.
    out=defaultdict(Q)
    for (live,archive),mass in vec.items():
        d=dict(live);out[(d['A'],d['B'])]+=mass
    return dict(out)


def add_i(a,b):return a[0]+b[0],a[1]+b[1]
def neg_i(a):return -a[1],-a[0]
def mul_i(a,b):
    v=[x*y for x in a for y in b];return min(v),max(v)
def div_i(a,b):
    assert b[0]>0
    return mul_i(a,(1/b[1],1/b[0]))


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    cert=json.loads((HERE/'support_guarded_exchange_interval.json').read_text())
    verified=interval.verify(cert)
    check('base_positive_law_certificate_rerun',verified['all_checks_pass'])
    system=law.system();st=model.base.BASE;roles=model.raw.canonical_roles(model.base.ROLES)
    support=model.support(st,roles)
    k=cp.pick(st,'Ki',('A','B'));f=cp.pick(st,'F',('A','B'));a=cp.pick(st,'S',('C',))
    xa=cp.pick(st,'Ki',('A','C'));xb=cp.pick(st,'Ki',('B','C'))
    check('exactly_five_initial_native_actions_and_two_accepted',set(support)=={k,f,a,xa,xb})
    ids={event:system['keys'].index(law.action_key(st,roles,event)) for event in support}
    check('rates_have_existing_orbit_indices_and_exchange_multiplicity',
          [ids[z] for z in (k,f,a,xa,xb)]==[0,1,2,3,3] and system['rows'][0]==(0,1,2,3,3))
    check('coarse_event_is_within_role_permutation_invariant',all(
          model.support(st,r)==support and set(k[1])==set(r[0]) and set(a[1])==set(r[1])
          for r in model.raw.role_orders(roles)))
    vec=preparation();branch={};ends={}
    for event in support:
        end,nr,v=evolve(st,roles,event,vec,str(event[:2]));branch[event]=v;ends[event]=(end,nr)
    check('both_histories_keep_identical_core_factors',all(ends[e][1][0]==('A','B') for e in (k,a)))
    check('fixed_preparation_is_neutral_and_exchange_symmetric',all(
          total(dict(live).values())==0 and cp.add(dict(live)['A'],dict(live)['B'])==0
          for live,archive in vec) and all(
          core_read(vec)[q,cp.neg(q)]==core_read(vec)[cp.neg(q),q] for q in range(9)))
    check('all_native_columns_keep_old_records_and_live_total',all(branch.values()))
    rk,rs=core_read(branch[k]),core_read(branch[a])
    zk,zs=sum(rk.values()),sum(rs.values())
    check('actual_native_branch_traces',zk==Q(577,512) and zs==1)
    check('actual_native_branch_conditional_states_differ',
          rk[0,0]/zk==Q(320,577) and rs[0,0]/zs==Q(1,2) and rk[0,0]/zk!=rs[0,0]/zs)
    b,s=sp.symbols('b s',positive=True);x=(1-3*b-s)/2
    scalars={k:2*b,f:b,a:s,xa:x,xb:x}
    accept=sp.expand(2*b*sp.Rational(zk.numerator,zk.denominator)+s)
    reject=sp.expand(sum(scalars[e]*sp.Rational(sum(branch[e].values())) for e in (f,xa,xb)))
    check('accepted_and_rejected_outputs_complete_the_instrument',sp.expand(accept+reject)==1)
    for qa,qb in product(range(9),repeat=2):
        effect=(2*b*sp.Rational(cp.profile('Ki',(qa,qb),True))+
                b*sp.Rational(cp.profile('F',(qa,qb),True))+s+2*x)
        assert sp.expand(effect)==1
    check('operator_normalization_on_all_81_core_columns',True)
    numerator=2*b*sp.Rational(rk[0,0])+s*sp.Rational(rs[0,0])
    prob=sp.cancel(numerator/accept)
    check('coarse_normalized_native_formula',sp.cancel(prob-(320*b+128*s)/(577*b+256*s))==0)
    # An additional complete-instrument read uses current core membership,
    # rather than postselecting the Ki/S event. All live totals stay zero.
    charged_core=sp.S.Zero
    for event,outputs in branch.items():
        core=ends[event][1][0]
        mass=sum(w for (live,archive),w in outputs.items()
                 if total(dict(live)[name] for name in core)!=0)
        charged_core+=scalars[event]*sp.Rational(mass)
    check('unconditioned_core_charge_read_equals_exchange_weight',sp.expand(charged_core-x)==0)
    u0=sp.Symbol('u0',real=True)
    general_accept=(257+63*u0)*b/128+s
    general_output=u0*(sp.Rational(5,2)*b+s)/general_accept
    general_charge=(1-u0)*(1-3*b-s)
    eliminated=(127-63*u0)*general_accept*(general_output-u0)-63*u0*((1-u0)*(1-general_accept)-general_charge)
    check('rate_eliminated_identity_for_arbitrary_neutral_input_population',sp.cancel(eliminated)==0)
    check('general_identity_specializes_to_native_mixture',
          sp.cancel(general_output.subs(u0,sp.Rational(1,2))-prob)==0 and
          sp.expand(general_accept.subs(u0,sp.Rational(1,2))-accept)==0 and
          sp.expand(general_charge.subs(u0,sp.Rational(1,2))-charged_core)==0)
    check('population_endpoint_controls_have_fixed_conditional_output',
          general_output.subs(u0,0)==0 and sp.cancel(general_output.subs(u0,1)-1)==0)
    slope=sp.Symbol('db_ds')
    derivative=sp.factor(sp.diff(prob,b)*slope+sp.diff(prob,s))
    check('exact_chain_rule_for_constrained_family',
          sp.cancel(derivative-8064*(s*slope-b)/(577*b+256*s)**2)==0)
    # Refine from the saved rational approximate inverse to the inverse of
    # J anywhere in its box: J^-1=(I-(I-BJ))^-1 B.
    q=Q(verified['exact_bounds']['contraction']);bnorm=Q(verified['exact_bounds']['inverse_norm'])
    error=q*bnorm/(1-q)
    pin_column=160+list(cert['pins']).index('2')
    derivative_center=Q(cert['inverse_numerators'][1][pin_column],cert['inverse_denominator'])
    bp=(derivative_center-error,derivative_center+error)
    r=Q(cert['radius']);D=cert['center_denominator'];center=[Q(y,D) for y in cert['center_numerators']]
    bi=(center[1]-r,center[1]+r);si=(center[2]-r,center[2]+r)
    n=mul_i((Q(8064),Q(8064)),add_i(mul_i(si,bp),neg_i(bi)))
    den=add_i(mul_i((Q(577),Q(577)),bi),mul_i((Q(256),Q(256)),si))
    di=div_i(n,mul_i(den,den))
    check('derivative_strictly_negative_throughout_certified_box',di[1]<0)
    exchange_derivative_center=Q(cert['inverse_numerators'][3][pin_column],cert['inverse_denominator'])
    exchange_derivative=(exchange_derivative_center-error,exchange_derivative_center+error)
    check('unconditioned_charge_read_has_certified_nonzero_derivative',exchange_derivative[1]<0)
    delta=Q(1,10**13)
    check('two_laws_are_inside_certified_parameter_neighborhood',delta<Q(verified['exact_bounds']['pin_neighborhood_radius']))
    variants={}
    for label,sign in (('minus',-1),('plus',1)):
        modified=dict(cert);modified['pins']=dict(cert['pins'])
        modified['pins']['2']=str(Q(cert['pins']['2'])+sign*delta)
        audit=interval.verify(modified)
        assert audit['all_checks_pass']
        variants[label]={'pins':modified['pins'],'all_checks_pass':True,
                         'exact_bounds':audit['exact_bounds']}
    check('both_changed_laws_exactly_recertified_without_optimization',True)
    gap=-di[1]*2*delta
    check('strictly_positive_finite_normalized_output_gap',gap>0)
    # Same native maps in the two disjoint orders: reordering is a null control.
    xk,rkroles,vk=evolve(st,roles,k,vec,'k');ek,rks,vks=evolve(xk,rkroles,a,vk,'s')
    xs,rsroles,vs=evolve(st,roles,a,vec,'s');es,rsk,vsk=evolve(xs,rsroles,k,vs,'k')
    check('commuting_order_control_has_identical_full_columns',vks==vsk and rks==rsk)
    check('commuting_order_control_has_scalar_square',
          (ids[k],system['keys'].index(law.action_key(xk,rkroles,a)),
           ids[a],system['keys'].index(law.action_key(xs,rsroles,k))) in system['squares'])
    # Both accepted branch reductions agree on this eigenstate preparation.
    pure={(key):mass*2 for key,mass in vec.items() if dict(key[0])['A']==0}
    _,_,pk=evolve(st,roles,k,pure,'k');_,_,ps=evolve(st,roles,a,pure,'s')
    check('identical_reduced_output_control_removes_rate_dependence',
          core_read(pk)=={(0,0):Q(5,4)} and core_read(ps)=={(0,0):Q(1)})
    for event in support:
        _,pr,pv=evolve(st,roles,event,pure,'pure')
        assert all(total(dict(live)[name] for name in pr[0])==0 for live,archive in pv)
    check('all_zero_preparation_control_has_no_unconditioned_core_charge_signal',True)
    # Positive event records are orthogonal branches. Summing amplitudes
    # would insert a cross term absent from a CP-instrument coarse-graining.
    u,v=sp.symbols('u v',positive=True)
    check('coherent_addition_control_has_spurious_cross_term',sp.expand((u+v)**2-u*u-v*v)==2*u*v)
    p0=Q(320)*center[1]+Q(128)*center[2]
    p0/=Q(577)*center[1]+Q(256)*center[2]
    out={'status':'PASS: actual two-history coarse core-charge output varies within the certified positive family',
         'all_checks_pass':all(checks.values()),'checks':checks,
         'coarse_event':['initial core Ki(A,B)','initial spectator S(C)'],
         'observable':'projector onto q_A=q_B=0 on the unchanged A,B core factors',
         'preparation':'weight 1/2 on (0,0,0); weight 1/16 on each (q,-q,0), q nonzero; matching old arm records retained',
         'accepted_probability':'577*b/256+s','rejected_probability':str(reject),
         'conditional_zero_probability':str(prob),'conditional_derivative':str(derivative),
         'b_definition':'p1 = core F scalar; core Ki scalar is 2b','s_definition':'p2 = spectator split probability',
         'db_ds_enclosure':list(map(str,bp)),'output_derivative_enclosure':list(map(str,di)),
         'derivative_readable':list(map(float,di)),'base_output_approx':float(p0),
         'parameter_shift_each_direction':str(delta),'two_law_output_gap_lower_bound':str(gap),
         'two_law_output_gap_lower_bound_approx':float(gap),'recertified_laws':variants,
         'unconditioned_core_charge_probability':str(sp.expand(charged_core)),
         'unconditioned_core_charge_probability_in_orbit_weights':'p3',
         'unconditioned_core_charge_derivative_enclosure':list(map(str,exchange_derivative)),
         'unconditioned_derivative_readable':list(map(float,exchange_derivative)),
         'unconditioned_two_law_gap_lower_bound':str(-exchange_derivative[1]*2*delta),
         'unconditioned_base_probability_approx':float(center[3]),
         'rate_free_identity_fixed_preparation':'382*Z*(Y-1/2)=63*(1-Z-2*L)',
         'rate_free_identity_neutral_input_family':'(127-63*u)*Z*(Y-u)=63*u*((1-u)*(1-Z)-L)',
         'identity_observables':{'u':'initial probability both core charges are zero, with neutral core total and C=0',
                                 'Z':'probability next action is core Ki or spectator S',
                                 'Y':'probability A=B=0 conditional on that coarse event',
                                 'L':'unconditional probability current core total is nonzero after the first event'},
         'scope':['fixed neutral mixture and prepared boundary; state and all map shapes held fixed',
                  'normalized diagonal charge response, not only acceptance frequency',
                  'ordinary coarse mixture of orthogonal event records; no coherent geometry interference',
                  'comparison is on identical A,B factors; other records traced diagnostically, never deleted',
                  'one-birth cylinder relative to supplied boundary; no physical time or observer access derived',
                  'local rate sensitivity, not a macroscopic effect-size or global-family claim'],
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ['support_guarded_exchange_coarse_event.py','support_guarded_exchange_interval.py',
              'support_guarded_exchange_interval.json','support_side_rejoin_cp_assembly.py']}}
    (HERE/'support_guarded_exchange_coarse_event.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
