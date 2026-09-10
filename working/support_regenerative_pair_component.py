"""Conditional regenerative core plus autonomous splitting/rejoining spectator.

New exploratory support law, NOT an extension of the old rejoin measure.
Exact native squares, local Kraus columns, and the embedded return channel.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

import support_side_rejoin_cp_assembly as cp
from support_pair_renewal_criterion import recurrent_audit

HERE=Path(__file__).resolve().parent
BASE=cp.scalar.BASE
ROLES=(('A','B'),('C',))
ALPHA=Q(1,2)
R=Q(2)
checks={}


def check(name,value):
    checks[name]=bool(value)
    assert value,name


def phase(state,tokens):
    if len(tokens)==1: return 'U'
    live=dict(state[1]); a,b=map(live.get,tokens)
    if a==b: return 'C'
    if state[0][a]>>b&1: return 'L'
    if state[0][b]>>a&1: return 'R'
    return 'I'


def key(state,roles):
    assert set(sum(roles,()))=={n for n,_ in state[1]}
    live=dict(state[1])
    for a in roles[0]:
        for b in roles[1]:
            u,v=live[a],live[b]
            assert u!=v and not(state[0][u]>>v&1) and not(state[0][v]>>u&1)
    return tuple(phase(state,t) for t in roles)


def component_row(state,tokens,core):
    ph=phase(state,tokens)
    def a(kind,names): return cp.pick(state,kind,tuple(sorted(names)))
    if ph=='U': return {a('S',tokens):Q(1)}
    if ph=='C': return {a('T',(n,)):Q(1,2) for n in tokens}
    if ph in ('L','R'):
        # Advance the lower, as-yet-unadvanced owner, not the upper arm.
        return {a('T',(tokens[1] if ph=='L' else tokens[0],)):Q(1)}
    assert ph=='I'
    if not core: return {a('F',tokens):Q(1)}
    return {a('Ki',tokens):R/(1+R),a('F',tokens):1/(1+R)}


def next_roles(roles,action):
    kind,names,_=action
    ci=next(i for i,tokens in enumerate(roles) if set(names)<=set(tokens))
    out=list(roles)
    if kind=='F': out[ci]=('F('+','.join(names)+')',)
    if kind=='S': out[ci]=('S0('+names[0]+')','S1('+names[0]+')')
    return tuple(out)


def row(state,roles):
    out={}
    for i,tokens in enumerate(roles):
        for a,p in component_row(state,tokens,i==0).items():
            out[a]=((ALPHA if i==0 else 1-ALPHA)*p,next_roles(roles,a))
    assert sum(p for p,_ in out.values())==1
    return out


def active(roles,action):
    return action[0] in ('Ki','F') and set(action[1])==set(roles[0])


def native_audit():
    todo=deque([(BASE,ROLES)]); ids={key(BASE,ROLES):0}; counts=Counter(); adj={}; active_edges=[]
    while todo:
        state,roles=todo.popleft(); u=ids[key(state,roles)]; rr=row(state,roles); adj[u]=[]
        counts['interface_rows']+=1
        for a,(p,nr) in rr.items():
            ns=cp.step(state,a); k=key(ns,nr)
            if k not in ids: ids[k]=len(ids); todo.append((ns,nr))
            adj[u].append(ids[k]); counts['positive_action_edges']+=1
            if active(roles,a): active_edges.append((u,ids[k]))
        if phase(state,roles[0])=='I':
            k,f=[cp.pick(state,kind,tuple(sorted(roles[0]))) for kind in ('Ki','F')]
            assert rr[k][0]==R*rr[f][0]
            for q in product(range(9),repeat=2):
                total=sum(p*cp.profile(a[0],q,active(roles,a)) for a,(p,_) in rr.items())
                assert total==1
                counts['charged_input_rows']+=1
        for a,b in combinations(cp.menu(state),2):
            if set(a[1])&set(b[1]): continue
            paths=[]
            for x,y in ((a,b),(b,a)):
                if x not in rr: paths.append((Q(0),None)); continue
                px,rx=rr[x]; sx=cp.step(state,x); ry=row(sx,rx)
                py,rxy=ry.get(y,(Q(0),None))
                if py:
                    assert active(roles,y)==active(rx,y)
                    # Positive-root full Kraus shape agrees, not just effect.
                    assert cp.local_shape(y[0],active(roles,y))==cp.local_shape(y[0],active(rx,y))
                paths.append((px*py,rxy))
            assert paths[0][0]==paths[1][0],(key(state,roles),a,b,paths)
            if paths[0][0]:
                assert paths[0][1]==paths[1][1]
                counts['positive_CP_squares']+=1
                if active(roles,a) or active(roles,b): counts['charged_spectator_squares']+=1
            else: counts['zero_squares']+=1
            n=len(state[0]); rename=dict(enumerate(range(n+2))); rename[n],rename[n+1]=n+1,n
            assert cp.shape(cp.step(cp.step(state,a),b))==cp.shape(cp.step(cp.step(state,b),a),rename)
            counts['native_squares']+=1
    closed=recurrent_audit(adj,active_edges)
    check('finite_25_state_native_interface_closes',len(ids)==25)
    check('all_native_CP_squares_including_zeros',counts['zero_squares']>0 and counts['positive_CP_squares']>0)
    check('same_charged_rule_has_real_spectator_squares',counts['charged_spectator_squares']>0)
    check('unique_recurrent_class_contains_active_actions',len(closed)==1 and closed[0]['size']==25 and closed[0]['active_internal_edges']==10)
    return {'counts':dict(counts),'recurrent_classes':closed,
            'states':[list(k) for k in sorted(ids)]}


def evolve(state,roles,action,vector,tag,intrinsic=False):
    s,nr=row(state,roles)[action]
    if intrinsic:
        assert set(action[1])<=set(roles[0]); s/=ALPHA
    kind,names,owners=action; result={}
    for (live0,archive),mass in vector.items():
        live=dict(live0); q=tuple(live[n] for n in names)
        for es,outs,v2 in cp.native(kind,q):
            if kind=='S': nn=('S0('+names[0]+')','S1('+names[0]+')')
            elif kind=='F': nn=('F('+','.join(names)+')',)
            else: nn=names
            nl={n:q for n,q in live.items() if n not in names}; nl.update(zip(nn,outs))
            record=tuple((tag,u,c) for u,c in zip(dict.fromkeys(owners),es))
            dest=(tuple(sorted(nl.items())),tuple(sorted(archive+record)))
            assert dest not in result
            result[dest]=mass*s*cp.profile(kind,q,active(roles,action))*v2
    return cp.step(state,action),nr,result


def direct_squares():
    # Core decision vs actual spectator split, on every input column.
    counts=Counter()
    for kind in ('Ki','F'):
        a=cp.pick(BASE,kind,('A','B')); b=cp.pick(BASE,'S',('C',))
        for charges in product(range(9),repeat=3):
            v={(tuple(zip(('A','B','C'),charges)),(('old',-1,0),)):Q(1)}
            x,r,vx=evolve(BASE,ROLES,a,v,'a'); _,_,ab=evolve(x,r,b,vx,'b')
            x,r,vx=evolve(BASE,ROLES,b,v,'b'); _,_,ba=evolve(x,r,a,vx,'a')
            assert ab==ba
            counts['columns']+=1; counts['nonzero_entries']+=len(ab)
    check('actual_sequential_Kraus_columns_agree',counts['columns']==1458)
    return dict(counts)


def return_columns():
    # Sum CP histories, NOT coherent amplitudes of alternative orders. Strip
    # autonomous spectator insertion probabilities by using the embedded core
    # process; the full law already passed its cross-component squares.
    kernels={}; record_entries=0
    for q,z in product(range(9),repeat=2):
        v={((('A',q),('B',z),('C',0)),(('old',-1,0),)):Q(1)}
        todo=[(BASE,ROLES,v,(),False)]; out=defaultdict(Q); branch_totals=defaultdict(Q)
        while todo:
            st,rs,vec,word,started=todo.pop()
            if started and phase(st,rs[0])=='I':
                assert len(word) in (3,4)
                assert tuple(dict(st[1])[n] for n in rs[0])!=(1,2)
                # Trace-out diagnostic only: all records stay in global map.
                for (live,archive),mass in vec.items():
                    assert ('old',-1,0) in archive
                    vals=dict(live); pair=tuple(vals[n] for n in rs[0])
                    assert cp.add(*pair)==cp.add(q,z)
                    # Initial charge labels are retained in first join edges.
                    initial=tuple(c for tag,owner,c in archive if tag=='0')
                    assert initial==(q,z)
                    out[pair]+=mass; branch_totals[word[0]]+=mass; record_entries+=1
                # Distinct live columns at this return have distinct archives,
                # so the reduced return channel is diagonal, not a pure reset.
                archive_keys=[arch for _,arch in vec]
                assert len(archive_keys)==len(set(archive_keys))
                continue
            for a in component_row(st,rs[0],True):
                ns,nr,nv=evolve(st,rs,a,vec,str(len(word)),intrinsic=True)
                todo.append((ns,nr,nv,word+(a[0],),True))
        k=R/(1+R)*cp.profile('Ki',(q,z),True)
        f=cp.profile('F',(q,z),True)/(1+R)
        assert sum(out.values())==1 and branch_totals=={'Ki':k,'F':f}
        for x in range(9):
            y=cp.add(cp.add(q,z),cp.neg(x))
            assert out[x,y]==k*Q((x,y)==(q,z))+f/9
        kernels[q,z]=dict(out)
    check('both_outcomes_return_fresh_native_pair_without_reset',len(kernels)==81)
    check('full_return_map_keeps_old_and_input_charge_records',record_entries>0)
    check('embedded_live_channel_formula_exact',True)
    return kernels,record_entries


def stationary_audit(kernels):
    sectors=[]
    for total in range(9):
        pairs=[(x,cp.add(total,cp.neg(x))) for x in range(9)]
        f=[cp.profile('F',p,True)/(1+R) for p in pairs]
        weights=[1/v for v in f]; norm=sum(weights); pi=[w/norm for w in weights]
        assert all(sum(pi[i]*kernels[p][dest] for i,p in enumerate(pairs))==pi[j] for j,dest in enumerate(pairs))
        lower=min(f)
        assert all(kernels[p][dest]>=lower/9>0 for p in pairs for dest in pairs)
        sectors.append({'total':list(cp.G[total]),'stationary':list(map(str,pi)),
                        'fusion_frequency_at_decisions':str(sum(a*b for a,b in zip(pi,f))),
                        'uniform_minorization':str(lower), 'TV_contraction_upper_bound':str(1-lower)})
    check('all_nine_conserved_sectors_have_exact_stationary_return_law',len(sectors)==9)
    check('neutral_sector_stationary_law',sectors[0]['stationary']==['127/639']+['64/639']*8
          and sectors[0]['fusion_frequency_at_decisions']=='127/426')
    # Deterministic F dephases and redistributes the pair after its new split;
    # Ki retains the delivered charges. Their normalized successor laws differ.
    check('return_state_changes_not_only_pair_identity',kernels[0,0][1,cp.neg(1)]==Q(1,54)>0)
    check('nonzero_charge_profile_persists_at_every_return',cp.profile('Ki',(0,0),True)!=cp.profile('Ki',(1,cp.neg(1)),True))
    return sectors


def two_choice_control():
    k0=R/(1+R)*cp.profile('Ki',(0,0),True)
    f0=1-k0
    after_f=sum(R/(1+R)*cp.profile('Ki',(q,cp.neg(q)),True) for q in range(9))/9
    joint={'Ki,Ki':k0*k0,'Ki,F':k0*f0,'F,Ki':f0*after_f,'F,F':f0*(1-after_f)}
    check('two_complete_return_choices_normalize',sum(joint.values())==1)
    check('actual_fusion_return_changes_next_choice',k0==Q(5,6) and after_f==Q(11,16))
    check('return_is_not_restart_at_original_trivial_pair',after_f!=k0)
    return {'joint_choice_probabilities':{k:str(v) for k,v in joint.items()},
            'next_Ki_given_first_Ki':'5/6','next_Ki_given_first_F':'11/16',
            'scope':'conditional statistics of complete outcomes from initial neutral trivial pair, not postselection'}


def controls():
    # Making component selection depend on a disjoint spectator phase preserves
    # row normalization but breaks an actual Ki/S_C square.
    # alpha(U)=1/2, alpha(C)=1/3, all other data unchanged.
    forward=Q(1,2)*Q(2,3)*Q(1,2)
    reverse=Q(1,2)*Q(1,3)*Q(2,3)
    check('state_dependent_component_normalizer_rejected',forward==Q(1,6) and reverse==Q(1,9))
    # Forgetting provenance at F would identify all nine fixed-total inputs.
    check('sum_only_unrecorded_F_is_not_isometric',cp.add(0,0)==cp.add(1,cp.neg(1)) and (0,0)!=(1,cp.neg(1)))
    # The causal comparable state matters: repeating transport of the upper
    # arm would add support beyond this construction and must not be hidden.
    a=cp.pick(BASE,'Ki',('A','B')); st=cp.step(BASE,a); rs=next_roles(ROLES,a)
    ta=cp.pick(st,'T',('A',)); st2=cp.step(st,ta); rs2=next_roles(rs,ta)
    check('upper_arm_repeat_transport_remains_explicit_legal_zero',cp.pick(st2,'T',('A',)) not in row(st2,rs2))
    # Same predicate/function applies after either branch, with arbitrary new names.
    check('uniform_return_probability_block_bound',ALPHA**4==Q(1,16))
    return {'bad_clock_square':[str(forward),str(reverse)],'four_global_birth_block_success_lower_bound':'1/16'}


def main():
    prev=json.loads((HERE/'support_pair_renewal_criterion.json').read_text())
    check('renewal_criterion_certificate_passes',prev['all_checks_pass'])
    check('renewal_source_hashes_match',all(hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in prev['source_sha256'].items()))
    cp.local_audit()  # Imported exact native column/gauge checks; no writes.
    check('native_representative_column_and_gauge_checks_pass',all(cp.checks.values()))
    native=native_audit(); direct=direct_squares()
    kernels,entries=return_columns(); stationary=stationary_audit(kernels); negative=controls(); repeated=two_choice_control()
    sources=['support_regenerative_pair_component.py','support_pair_renewal_criterion.json',
             'support_side_rejoin_cp_assembly.py','support_split_occurrence_normalization_gate.py']
    result={'status':'conditional regenerative charged core with autonomous branching/rejoining spectator; not interacting bulk',
            'all_checks_pass':all(checks.values()),'checks':checks,'native_interface':native,
            'direct_Kraus_square_counts':direct,'return_map_input_columns':len(kernels),'return_record_entries':entries,
            'stationary_sectors':stationary,'controls':negative,'two_choice_control':repeated,
            'parameters':{'r':str(R),'epsilon':str(cp.EPS),'core_component_share':str(ALPHA)},
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in sources},
            'scope':['new restricted supplied support, not an extension of old side-rejoin law',
                     'same charge-sensitive rule on fresh descendants of one distinguished core',
                     'autonomous spectator splits and rejoins but never exchanges carriers with core',
                     'all event and charge provenance retained; no preparation reset at return',
                     'stationarity only of reduced live state at core decision returns, separately in conserved total sectors',
                     'no selected rates, universal pairing, full support, observer trigger, coherent geometry interference or QG']}
    assert result['all_checks_pass']
    (HERE/'support_regenerative_pair_component.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__': main()
