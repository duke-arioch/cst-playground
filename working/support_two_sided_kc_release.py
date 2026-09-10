"""Two-sided Kc release, a constant-cross-share obstruction, and a local lift.

The lifted process starts at a fixed prepared post-join cut. It does not
claim a matched C_r measure from the earlier three-carrier boundary.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape, incomparable
from support_pair_contact_sectors import BASE, NB, fingerprint

HERE=Path(__file__).resolve().parent
LEFT,RIGHT='S0(C)','S1(C)'
PREP=step(BASE,pick(BASE,'S',('C',)))
PREP=step(PREP,pick(PREP,'Ki',('A','B')))
START=len(PREP[0])


def pair_row(state,left,right,k):
    assert 0<k<1
    a=(1-k)/2
    owners=dict(state[1]); u,v=owners[left],owners[right]
    result={pick(state,'T',(left,)):a,pick(state,'T',(right,)):a}
    if u==v:
        result[pick(state,'Kc',sorted((left,right)))]=k
    elif incomparable(state[0],u,v):
        result[pick(state,'Ki',sorted((left,right)))]=k
    else:
        lower=left if state[0][v]>>u&1 else right
        result[pick(state,'T',(lower,))]+=k
    assert sum(result.values())==1 and all(p>0 for p in result.values())
    return result


def lift_row(state,data,k,b):
    """Mark the nth transport on the logical left wire as F(A,left)."""
    left,remaining=data
    base=pair_row(state,left,RIGHT,k)
    out={pick(state,'T',('B',)):(b,data)}
    for action,prob in base.items():
        nxt=data
        if action[:2]==('T',(left,)) and remaining:
            if remaining==1:
                names=tuple(sorted(('A',left)))
                physical=pick(state,'F',names)
                nxt=('F('+','.join(names)+')',0)
                action=physical
            else:
                nxt=(left,remaining-1)
        assert action not in out
        out[action]=((1-b)*prob,nxt)
    assert sum(p for p,_ in out.values())==1
    assert all(p>0 for p,_ in out.values())
    return out


def audit_row(state,data,k,b):
    row=lift_row(state,data,k,b); ns=nz=0
    for x,y in combinations(menu(state),2):
        if set(x[1])&set(y[1]):
            continue
        vals=[]; datas=[]
        for a,c in ((x,y),(y,x)):
            if a not in row:
                vals.append(Q(0)); datas.append(None)
                continue
            pa,da=row[a]
            pc,dc=lift_row(step(state,a),da,k,b).get(c,(Q(0),None))
            vals.append(pa*pc); datas.append(dc)
        assert vals[0]==vals[1],(x,y,vals)
        if vals[0]:
            assert datas[0]==datas[1]
        n=len(state[0]); rename=dict(enumerate(range(n+2)))
        rename[n],rename[n+1]=n+1,n
        assert shape(step(step(state,x),y))==shape(step(step(state,y),x),rename)
        ns+=1; nz+=vals[0]==0
    return row,ns,nz


def run_word(word,k,b,nth):
    state,data,mass,marks=PREP,(LEFT,nth),Q(1),()
    for kind,names in word:
        action=pick(state,kind,sorted(names))
        row=lift_row(state,data,k,b)
        if action not in row:
            return Q(0),state,data,marks
        prob,data=row[action]
        mass*=prob; state=step(state,action); marks+=(action,)
    return mass,state,data,marks


def orders_after_cut(past):
    deps=tuple(x>>START for x in past[START:]); n=len(deps)
    def visit(done,order):
        if len(order)==n:
            yield order; return
        for j,need in enumerate(deps):
            if not done>>j&1 and need&~done==0:
                yield from visit(done|(1<<j),order+(j,))
    return list(visit(0,()))


def fp_after_cut(state,marks,order):
    # Existing fingerprint fixes the four original prepared nodes; include
    # the two additional cut events explicitly and hold them fixed as well.
    prefix=(pick(BASE,'S',('C',)),)
    s=step(BASE,prefix[0])
    prefix+=(pick(s,'Ki',('A','B')),)
    return fingerprint(state,prefix+marks,(0,1)+tuple(j+2 for j in order))


def rank(matrix):
    m=[list(map(Q,row)) for row in matrix]; pivot=0
    for col in range(len(m[0])):
        found=next((i for i in range(pivot,len(m)) if m[i][col]),None)
        if found is None:
            continue
        m[pivot],m[found]=m[found],m[pivot]
        scale=m[pivot][col]; m[pivot]=[x/scale for x in m[pivot]]
        for i in range(len(m)):
            if i!=pivot and m[i][col]:
                scale=m[i][col]; m[i]=[x-scale*y for x,y in zip(m[i],m[pivot])]
        pivot+=1
        if pivot==len(m):
            break
    return pivot


def fixed_share_system(k):
    a=(1-k)/2; f=(a+k)/a
    # (x0,y0,xL,yL,xR,yR,xLR,yLR); arbitrary values at the four
    # full archives, not an active-state assumption on target choices.
    rows=[([1,1,0,0,0,0,0,0],1),([0,0,1,1,0,0,0,0],1),
          ([0,0,0,0,1,1,0,0],1),([0,0,0,0,0,0,1,1],1),
          ([0,f,0,-1,0,0,0,0],0),([f,0,0,0,-1,0,0,0],0),
          ([0,0,1,0,0,0,-1,0],0),([0,0,0,0,0,1,0,-1],0)]
    A=[r for r,_ in rows]; aug=[r+[v] for r,v in rows]
    return {'k':str(k),'factor':str(f),'coefficient_rank':rank(A),
            'augmented_rank':rank(aug),'forced_final_target_sum':str(2-f)}


def main():
    counts=Counter(); fixtures={}
    for k in (Q(1,5),Q(1,3)):
        for nth in (1,2,3):
            b=Q(1,4)
            frontier=[(PREP,(LEFT,nth))]
            for _ in range(5):
                following=[]
                for state,data in frontier:
                    row,ns,nz=audit_row(state,data,k,b)
                    counts['normalized_rows']+=1; counts['native_squares']+=ns; counts['zero_squares']+=nz
                    for action,(_,nxt) in row.items():
                        following.append((step(state,action),nxt))
                frontier=following
    # Pair law alone: all supported disjoint transports commute. All other
    # native pair operations in its support consume both ports.
    for k in (Q(1,5),Q(1,3)):
        frontier=[PREP]
        for _ in range(6):
            following=[]
            for state in frontier:
                row=pair_row(state,LEFT,RIGHT,k)
                l=pick(state,'T',(LEFT,)); r=pick(state,'T',(RIGHT,))
                lr=row[l]*pair_row(step(state,l),LEFT,RIGHT,k)[r]
                rl=row[r]*pair_row(step(state,r),LEFT,RIGHT,k)[l]
                assert lr==rl>0
                counts['pair_release_squares']+=1
                following += [step(state,a) for a in row]
            frontier=following
    k=Q(1,5); b=Q(1,4)
    cross=('F',tuple(sorted(('A',LEFT))))
    merged='F('+','.join(cross[1])+')'
    word=(('Kc',(LEFT,RIGHT)),('T',(LEFT,)),('T',(RIGHT,)),cross,('T',('B',)),
          ('Ki',tuple(sorted((merged,RIGHT)))),('T',(merged,)),('T',(RIGHT,)),
          ('Ki',tuple(sorted((merged,RIGHT)))),('Kc',tuple(sorted((merged,RIGHT)))))
    mass,state,data,marks=run_word(word,k,b,2)
    assert mass>0
    expected=fp_after_cut(state,marks,tuple(range(len(marks))))
    orders=orders_after_cut(state[0])
    for order in orders:
        replay=tuple(marks[j][:2] for j in order)
        mr,sr,dr,ar=run_word(replay,k,b,2)
        assert mr==mass and dr==data
        assert fp_after_cut(sr,ar,order)==expected
    fixtures['release_cross_rejoin']={'births_after_fixed_cut':len(word),
        'presentations':len(orders),'each_history_mass':str(mass)}
    prefix=word[:5]
    pm=run_word(prefix,k,b,2)[0]
    assert pm==Q(243,160000)
    reversed_prefix=(prefix[0],prefix[2],prefix[1])+prefix[3:]
    assert run_word(reversed_prefix,k,b,2)[0]==pm
    systems=[fixed_share_system(v) for v in (Q(0),Q(1,5),Q(1,3),Q(3,5))]
    assert systems[0]['coefficient_rank']==systems[0]['augmented_rank']
    assert all(s['coefficient_rank']<s['augmented_rank'] for s in systems[1:])
    # Unnormalized target weights equal native transport weights. Their
    # cross/spectator squares work; normalizing them to total one breaks it.
    base=pair_row(PREP,LEFT,RIGHT,k)
    l=pick(PREP,'T',(LEFT,)); r=pick(PREP,'T',(RIGHT,))
    xl=step(PREP,l); xr=step(PREP,r)
    bl=pair_row(xl,LEFT,RIGHT,k); br=pair_row(xr,LEFT,RIGHT,k)
    chi0=base[l]+base[r]; chil=bl[pick(xl,'T',(LEFT,))]+bl[r]
    chir=br[l]+br[pick(xr,'T',(RIGHT,))]
    raw=[base[l]*bl[r],base[r]*br[l]]
    normalized=[base[l]/chi0*bl[r],base[r]*br[l]/chir]
    assert raw==[Q(6,25)]*2 and normalized==[Q(3,10),Q(6,25)]
    # A normalized prepared-cut continuation cannot simply be activated at
    # the earlier Ki birth. With first-left-transport marking, T_left is
    # absent just after Ki, but is positive immediately before it. Those
    # two native actions are disjoint and lead to a nonzero/zero square.
    earlier=step(BASE,pick(BASE,'S',('C',)))
    join=pick(earlier,'Ki',('A','B')); tl=pick(earlier,'T',(LEFT,))
    assert not set(join[1])&set(tl[1])
    before=pair_row(earlier,LEFT,RIGHT,k); join_share=Q(1,3)
    after=lift_row(step(earlier,join),(LEFT,1),k,b)
    naive_glue=[join_share*after.get(tl,(Q(0),None))[0],
                (1-join_share)*before[tl]*join_share]
    assert naive_glue==[Q(0),Q(4,45)]
    checks={
        'standalone_pair_law_has_normalized_two_sided_central_release':counts['pair_release_squares']>0,
        'marked_transport_lift_rows_and_native_squares_pass':counts['native_squares']>0,
        'both_release_orders_have_positive_equal_probability':pm>0,
        'cross_and_repeated_Ki_Kc_are_native_in_lift':mass>0,
        'all_fixture_presentations_have_equal_physical_mass':len(orders)>1,
        'constant_cross_share_system_inconsistent_for_positive_k':all(s['coefficient_rank']<s['augmented_rank'] for s in systems[1:]),
        'zero_k_removes_that_rank_obstruction':systems[0]['coefficient_rank']==systems[0]['augmented_rank'],
        'unnormalized_transport_cross_weights_obey_square':raw[0]==raw[1],
        'normalizing_cross_targets_breaks_square':normalized[0]!=normalized[1],
        'naive_join_activated_prepared_cut_lift_breaks_square':naive_glue[0]!=naive_glue[1],
    }
    result={'status':'two-sided Kc release and a prepared-cut cross lift pass; fixed-cross-share graft fails; global C_r extension open',
        'checks':checks,'all_checks_pass':all(checks.values()),'counts':dict(counts),'fixtures':fixtures,
        'positive_fixed_cut_prefix_mass':str(pm),'fixed_share_linear_systems':systems,
        'raw_cross_square':list(map(str,raw)),'normalized_cross_square':list(map(str,normalized)),
        'cross_weight_sums_at_coowned_and_comparable':[str(chi0),str(chil)],
        'naive_join_activation_square':list(map(str,naive_glue)),
        'scope':['prepared cut fixes S_C and Ki(A,B) pointwise; no earlier-boundary C_r extension certified',
                 'transport ordinal is local to one carrier lineage, not global time or a physical scheduler record',
                 'finite rank obstruction permits independent cross weights at distinct full archives',
                 'graft no-go holds for unchanged pair kernel and unchanged outside share, not all possible laws',
                 'parameters, marked ordinal and target port are supplied choices; no CP or geometry claim'],
        'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
            ('support_two_sided_kc_release.py','support_split_occurrence_normalization_gate.py','support_pair_contact_sectors.py')}}
    (HERE/'support_two_sided_kc_release.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
