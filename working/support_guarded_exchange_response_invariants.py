"""Exact response identities and operational coordinates of the positive family."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import hashlib
import json
import sympy as sp
import support_guarded_exchange_law as law

HERE=Path(__file__).resolve().parent


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    cert=json.loads((HERE/'support_guarded_exchange_interval.json').read_text())
    check('positive_family_certificate_sources_unchanged',cert['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in cert['source_sha256'].items()))
    s=law.system();cp=law.model.cp
    b,m=sp.symbols('b m',positive=True)
    ki=2*b*(1+m/4);fusion=b*(1-m/2)
    check('decision_effect_scalar_for_all_inputs',sp.expand(ki+fusion)==3*b)
    check('conditional_binary_instrument_weights_fixed',
          sp.cancel(ki/(3*b))==sp.Rational(2,3)+m/6 and
          sp.cancel(fusion/(3*b))==sp.Rational(1,3)-m/6)
    profiles={}
    for q,z in product(range(9),repeat=2):
        k=Q(2,3)*cp.profile('Ki',(q,z),True)
        f=Q(1,3)*cp.profile('F',(q,z),True)
        assert k+f==1
        profiles.setdefault(('zero' if q==0 else 'nonzero')+','+('zero' if z==0 else 'nonzero'),(k,f))
    check('all_81_charge_inputs_match_conditional_response',
          profiles['zero,zero']==(Q(5,6),Q(1,6)) and
          profiles['zero,nonzero']==profiles['nonzero,zero']==(Q(31,48),Q(17,48)) and
          profiles['nonzero,nonzero']==(Q(257,384),Q(127,384)))
    coordinates=[]
    for vid in map(int,cert['pins']):
        i,j,a,nr,_=next(e for e in s['edges'] if e[-1]==vid)
        state,roles,prefix=s['reps'][i]
        assert not law.model.base.active(roles,a)
        arity=len(a[1])
        assert all(cp.profile(a[0],qs,False)==1 for qs in product(range(9),repeat=arity))
        st=law.model.base.BASE;rs=law.model.raw.canonical_roles(law.model.base.ROLES)
        for event in prefix:
            support=law.model.support(st,rs);assert event in support
            rs=support[event];st=cp.step(st,event)
        assert st==state and rs==roles and a in law.model.support(st,rs)
        coordinates.append({'weight_index':vid,'interface_index':i,'kind':a[0],
                            'roles':roles,'prefix':prefix,'action':a,
                            'conditional_probability':'exactly p'+str(vid)+' for every normalized input state'})
    check('five_chart_coordinates_are_reachable_unfiltered_action_probabilities',len(coordinates)==5)
    # A broken Ki/F ratio leaves a non-scalar decision effect; this is a
    # failure of the fixed-profile model's cancellation, not a universal no-go.
    bad=sp.expand(3*b*(1+m/4)+b*(1-m/2))
    check('unbalanced_ratio_control_breaks_state_blind_decision_hazard',sp.diff(bad,m)==b/4)
    # General history identity is by composition of scalar multiples of CP
    # maps. Check a noncommuting linear-map instance symbolically as a control.
    u,v,up,vp=sp.symbols('u v up vp',positive=True)
    A=sp.Matrix([[1,2],[0,1]]);B=sp.Matrix([[1,0],[3,1]])
    check('scalar_history_factorization_does_not_assume_commuting_maps',A*B!=B*A and
          (v*B)*(u*A)==u*v*(B*A) and (vp*B)*(up*A)==up*vp*(B*A))
    check('parameter_dependent_shape_would_break_factorization_control',
          sp.Matrix([[1,u],[0,1]])!=sp.Matrix([[1,up],[0,1]]))
    result={'status':'EXACT family-wide response identities; no global rate parameterization claimed here',
            'all_checks_pass':all(checks.values()),'checks':checks,
            'conditional_response_table':{k:list(map(str,v)) for k,v in profiles.items()},
            'operational_coordinates':coordinates,
            'history_theorem':'For fixed fine event history h, I_h(p)=(product of its scalar edge weights)*K_h. The normalized conditional output is independent of p at fixed initial state.',
            'history_scope':'Fine event history, fixed initial quantum state and supplied operator shapes; coarse mixtures can depend on p.',
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
                              ['support_guarded_exchange_response_invariants.py','support_guarded_exchange_law.py',
                               'support_guarded_exchange_interval.json']}}
    (HERE/'support_guarded_exchange_response_invariants.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
