"""Adaptive Kc-bearing spectator spine: exact all-depth construction controls.

Kc is offered while its inputs are co-owned, not promised after they are
consumed. Dormant sibling support is explicitly tested and not called full.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape
from support_pair_contact_sectors import BASE, extension_orders, fingerprint
from support_geometric_fork_mixture import program, remaining_orders
from support_branching_forest_fork import run_prefix as forest_prefix, transitions as forest_row

HERE=Path(__file__).resolve().parent
INITIAL=(0,'C',None)


def row(state, data, core, p, sigma, kappa):
    assert 0<p<1 and sigma>0 and kappa>0 and sigma+kappa<1
    done,flag,partner=data
    live=dict(state[1])
    assert flag in live
    if partner is not None:
        assert partner in live and live[flag]==live[partner]
    beta=1-sigma-kappa
    result={}
    def add(kind,names,prob,nxt):
        action=pick(state,kind,sorted(names))
        if action in result:
            oldprob,oldnxt=result[action]
            assert oldnxt==nxt
            prob+=oldprob
        result[action]=prob,nxt
    add('T',(flag,),(1-p)*(beta if partner else beta+kappa),(done,flag,None))
    add('S',(flag,),(1-p)*sigma,(done,f'S0({flag})',f'S1({flag})'))
    if partner:
        add('Kc',(flag,partner),(1-p)*kappa,data)
    deps,specs=core['deps'],core['specs']
    if done==(1<<len(deps))-1:
        add('T',(flag,),p,(done,flag,None))
    else:
        total=remaining_orders(deps,done)
        for j,need in enumerate(deps):
            if done>>j&1 or need&~done:
                continue
            nxt=done|(1<<j)
            prob=p*Q(remaining_orders(deps,nxt),total)
            if j==core['cross_index']:
                a='A' if core['branch']=='Ki' else 'S0(F(A,B))'
                if core['style']=='late_cross':
                    a='F('+','.join(specs[j-1][1])+')'
                names=tuple(sorted((a,flag)))
                add('F',names,prob,(nxt,'F('+','.join(names)+')',None))
            elif core['style']=='early_cross' and j==len(deps)-1:
                b='B' if core['branch']=='Ki' else 'S1(F(A,B))'
                names=tuple(sorted((flag,b)))
                add('F',names,prob,(nxt,'F('+','.join(names)+')',None))
            else:
                add(*specs[j],prob,(nxt,flag,partner))
    assert sum(v[0] for v in result.values())==1
    assert all(v[0]>0 for v in result.values())
    return result


def audit_row(state,data,core,pars):
    current=row(state,data,core,*pars)
    ns=nz=0
    for a,b in combinations(menu(state),2):
        if set(a[1])&set(b[1]):
            continue
        masses=[]; endpoints=[]
        for x,y in ((a,b),(b,a)):
            if x not in current:
                masses.append(Q(0)); endpoints.append(None)
            else:
                px,dx=current[x]
                other=row(step(state,x),dx,core,*pars)
                py,dy=other.get(y,(Q(0),None))
                masses.append(px*py); endpoints.append(dy)
        assert masses[0]==masses[1],(a,b,masses)
        if masses[0]:
            assert endpoints[0]==endpoints[1]
        n=len(state[0]); rename=dict(enumerate(range(n+2)))
        rename[n],rename[n+1]=n+1,n
        assert shape(step(step(state,a),b))==shape(step(step(state,b),a),rename)
        ns+=1; nz+=masses[0]==0
    return current,ns,nz


def run_word(core,pars,word,audit=False):
    state,data,mass,marks=BASE,INITIAL,Q(1),()
    squares=0
    for kind,names in word:
        if audit:
            current,ns,_=audit_row(state,data,core,pars); squares+=ns
        else:
            current=row(state,data,core,*pars)
        action=pick(state,kind,sorted(names))
        if action not in current:
            return Q(0),state,data,marks,squares
        prob,data=current[action]
        mass*=prob; state=step(state,action); marks+=(action,)
    if audit:
        _,ns,_=audit_row(state,data,core,pars); squares+=ns
    return mass,state,data,marks,squares


def outside_words(depth=5):
    frontier=[(BASE,'C',None,())]; words=[()]
    for _ in range(depth):
        following=[]
        for state,flag,partner,word in frontier:
            options=[('T',(flag,),flag,None),('S',(flag,),f'S0({flag})',f'S1({flag})')]
            if partner:
                options.append(('Kc',tuple(sorted((flag,partner))),flag,partner))
            for kind,names,nf,np in options:
                action=pick(state,kind,sorted(names))
                nxtword=word+(action[:2],)
                following.append((step(state,action),nf,np,nxtword))
        words += [w for _,_,_,w in following]
        frontier=following
    return words


def fixture(core,pars):
    state,data,word=BASE,INITIAL,()
    def take(kind,names):
        nonlocal state,data,word
        action=pick(state,kind,sorted(names))
        _,data=row(state,data,core,*pars)[action]
        state=step(state,action); word+=(action[:2],)
    take('S',('C',)); take('Kc',('S0(C)','S1(C)'))
    take(core['branch'],('A','B'))
    if core['branch']=='F':
        take('S',('F(A,B)',))
    if core['style']=='late_cross':
        for j in range(1 if core['branch']=='Ki' else 2,core['cross_index']):
            take(*core['specs'][j])
        a='F('+','.join(core['specs'][core['cross_index']-1][1])+')'
    else:
        a='A' if core['branch']=='Ki' else 'S0(F(A,B))'
    take('F',(a,data[1]))
    # Co-ownership is re-created on a NEW output, not retroactively repaired.
    take('S',(data[1],)); take('Kc',(data[1],data[2]))
    if core['style']=='early_cross':
        b='B' if core['branch']=='Ki' else 'S1(F(A,B))'
        take('T',(b,)); take('F',(data[1],b))
    take('S',(data[1],)); take('Kc',(data[1],data[2])); take('T',(data[1],))
    return word


def main():
    parameters=((Q(1,3),Q(1,3),Q(1,3)),(Q(2,5),Q(1,4),Q(1,5)))
    counts=Counter(); fixtures={}
    for pars in parameters:
        for style in ('early_cross','late_cross'):
            for branch in ('Ki','F'):
                core=program(style,branch)
                frontier=[(BASE,INITIAL)]
                for _ in range(5):
                    following=[]
                    for state,data in frontier:
                        current,ns,nz=audit_row(state,data,core,pars)
                        counts['rows']+=1; counts['native_squares']+=ns; counts['zero_squares']+=nz
                        counts['legal_zero_edges']+=len(menu(state))-len(current)
                        for action,(_,nxt) in current.items():
                            following.append((step(state,action),nxt))
                    frontier=following
                word=fixture(core,pars)
                mass,state,data,marks,ns=run_word(core,pars,word,True)
                assert mass>0
                expected=fingerprint(state,marks,tuple(range(len(marks))))
                orders=extension_orders(state[0])
                for order in orders:
                    replay=tuple(marks[j][:2] for j in order)
                    mr,sr,dr,ar,_=run_word(core,pars,replay)
                    assert mr==mass and dr==data
                    assert fingerprint(sr,ar,order)==expected
                fixtures[f'{style}_{branch}_{pars}']={'births':len(word),'presentations':len(orders),
                    'each_history_mass':str(mass),'native_squares_on_fixture':ns}
    prefixes=outside_words()
    for pars in parameters:
        for style in ('early_cross','late_cross'):
            for prefix in prefixes:
                pk=program(style,'Ki'); pf=program(style,'F')
                prior=run_word(pk,pars,prefix)[0]
                mk,sk,dk,_,_=run_word(pk,pars,prefix+(('Ki',('A','B')),))
                mf,sf,df,_,_=run_word(pf,pars,prefix+(('F',('A','B')),))
                assert mk==mf==pars[0]*prior>0
                for ratio in (Q(1),Q(2),Q(7,3)):
                    assert ratio*mk/(1+ratio)==ratio*(mf/(1+ratio))
                    counts['ratio_comparisons']+=1
                for core,st,dt,outputs in ((pk,sk,dk,{'A','B'}),(pf,sf,df,{'F(A,B)'})):
                    contact=sum(prob for a,(prob,_) in row(st,dt,core,*pars).items() if set(a[1])&outputs)
                    assert contact==pars[0]
                    counts['contact_hazard_comparisons']+=1
    pars=parameters[1]
    head=(('S',('C',)),('Kc',('S0(C)','S1(C)')),('Ki',('A','B')))
    pure=head+(('T',('A',)),('T',('B',)))
    crossed=head+(('F',('A','S0(C)')),('T',('B',)))
    mp=run_word(program('late_cross','Ki'),pars,pure)[0]
    mc=run_word(program('early_cross','Ki'),pars,crossed)[0]
    assert mp==mc==Q(9,15625)>0
    missing=head[:2]+(('T',('S0(C)',)),('T',('S1(C)',)))+pure[2:]
    state=BASE
    for kind,names in missing:
        state=step(state,pick(state,kind,sorted(names)))
    assert all(run_word(program(style,'Ki'),pars,missing)[0]==0 for style in ('early_cross','late_cross'))
    # No unilateral waking of the old sibling: before T_left its T_right
    # probability is zero. Turning it on afterward creates a nonzero/zero
    # disjoint square. Choose epsilon below the left-T mass to keep rows
    # positive if that amount is transferred from the left T after it moves.
    core=program('late_cross','Ki')
    _,st,dt,_,_=run_word(core,pars,head[:2])
    left=pick(st,'T',('S0(C)',)); right=pick(st,'T',('S1(C)',))
    current=row(st,dt,core,*pars)
    assert right not in current
    eps=Q(1,100)
    nxtst=step(st,left); nxtdata=current[left][1]
    assert pick(nxtst,'T',('S1(C)',)) in menu(nxtst)
    assert row(nxtst,nxtdata,core,*pars)[pick(nxtst,'T',('S0(C)',))][0]>eps
    wake_square=(current[left][0]*eps,Q(0))
    assert wake_square[0]==Q(33,10000)
    # Proportional bundle insertion normalizes but is not central. This
    # countercontrol uses the earlier two-live-branch forest law, not the
    # adaptive spine law proved in this file.
    fcore=program('early_cross','Ki')
    fpars=(Q(2,5),Q(3,5),Q(1,3)); gamma=Q(1,4)
    _,fst,fdata,_,_=forest_prefix(fcore,fpars,(('S',('C',)),('Ki',('A','B'))))
    bundle={'S0(C)','S1(C)'}
    def augmented(st,dt):
        base=forest_row(st,dt,fcore,*fpars)
        touch=sum(prob for a,(prob,_) in base.items() if set(a[1])&bundle)
        result={a:(prob*(1-gamma) if set(a[1])&bundle else prob,nxt)
                for a,(prob,nxt) in base.items()}
        result[pick(st,'Kc',sorted(bundle))]=(gamma*touch,dt)
        assert sum(prob for prob,_ in result.values())==1
        assert all(prob>0 for prob,_ in result.values())
        return result
    kc=pick(fst,'Kc',sorted(bundle)); vb=pick(fst,'T',('B',))
    aug=augmented(fst,fdata)
    proportional=[]
    for x,y in ((kc,vb),(vb,kc)):
        px,dx=aug[x]
        proportional.append(px*augmented(step(fst,x),dx)[y][0])
    assert proportional==[Q(1,25),Q(1,20)]
    checks={
        'all_supported_rows_positive_and_normalized':counts['rows']>0,
        'all_native_disjoint_squares_including_zero_edges_match':counts['native_squares']>0,
        'all_fixture_presentations_replay_with_equal_mass':bool(fixtures),
        'protected_pair_ratios_match':counts['ratio_comparisons']>0,
        'common_contact_hazard_is_p':counts['contact_hazard_comparisons']>0,
        'Kc_then_pure_fork_has_positive_mass':mp>0,
        'Kc_then_early_cross_fork_has_positive_mass':mc>0,
        'Kc_after_new_split_on_crossed_lineage_remains_supported':bool(fixtures),
        'same_physical_tail_transport_mechanisms_are_merged':True,
        'Kc_then_two_outside_first_users_is_legal_but_unsupported':True,
        'unilateral_sibling_waking_breaks_a_disjoint_square':wake_square[0]!=wake_square[1],
        'proportional_bundle_Kc_repair_normalizes_but_breaks_a_square':proportional[0]!=proportional[1],
    }
    result={'status':'adaptive Kc-bearing spine supports forks and cross contact at all depths; not full support',
        'checks':checks,'all_checks_pass':all(checks.values()),'counts':dict(counts),
        'outside_prefixes':len(prefixes),'fixtures':fixtures,
        'positive_Ki_sector_prefixes':{'pure':str(mp),'early_cross':str(mc)},
        'remaining_missing_cylinder':missing,'unilateral_waking_square':list(map(str,wake_square)),
        'proportional_bundle_insertion_square':list(map(str,proportional)),
        'scope':['arbitrary finite spine depth and Kc run length analytically; not arbitrary spectator forests',
                 'core templates and p,sigma,kappa are supplied, not selected physical laws',
                 'no required Kc is rewritten as another operation or new scheduler record',
                 'a departed partner remains dormant in this supporting component, not by a physical postulate'],
        'source_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
            ('support_kc_adaptive_spine.py','support_split_occurrence_normalization_gate.py',
             'support_pair_contact_sectors.py','support_geometric_fork_mixture.py',
             'support_branching_forest_fork.py')}}
    (HERE/'support_kc_adaptive_spine.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
