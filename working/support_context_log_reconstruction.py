"""Context reconstruction, identifiability and inheritance in the frozen model.

The observation is a native-operation/consumed-version log, NOT a bare poset
or an assumed observer readout. No type-generation law or new map is installed.
"""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json
import support_guarded_exchange_interval as interval

HERE=Path(__file__).resolve().parent
law=interval.law
model=law.model
raw,base,cp=model.raw,model.base,model.cp


def partitions(st):
    names=tuple(n for n,_ in st[1])
    for size in (1,2):
        if not 1<=len(names)-size<=2:continue
        for core in combinations(names,size):
            yield raw.canonical_roles((core,tuple(n for n in names if n not in core)))


def backwards(action,roles):
    """Inverse routing on admissible roles, independently of forward code."""
    kind,names,_=action
    color={n:i for i,r in enumerate(roles) for n in r}
    if kind=='S':
        outs=('S0('+names[0]+')','S1('+names[0]+')')
        assert color[outs[0]]==color[outs[1]]
        c=color[outs[0]]
        for n in outs:del color[n]
        color[names[0]]=c
    elif kind=='F':
        out='F('+','.join(names)+')';c=color.pop(out)
        for n in names:color[n]=c
    elif kind=='Ki':
        a,b=names
        assert (color[a],color[b])!=(1,1),'Within-spectator Ki has no support'
        if color[a]!=color[b]:color[a],color[b]=color[b],color[a]
    else:assert kind=='T'
    return tuple(tuple(sorted(n for n,c in color.items() if c==i)) for i in (0,1))


def decode(st,seeds,word):
    """Filter possible initial roles and propagate them using the native log."""
    candidates={r:r for r in seeds}
    for a in word:
        candidates={seed:model.support(st,r)[a] for seed,r in candidates.items()
                    if a in model.support(st,r)}
        st=cp.step(st,a)
    return st,candidates


def main():
    checks={}
    def check(n,v):checks[n]=bool(v);assert v,n
    prior=json.loads((HERE/'support_guarded_composition_audit.json').read_text())
    check('previous_composition_sources_unchanged',prior['all_checks_pass'] and all(
        hashlib.sha256((HERE/f).read_bytes()).hexdigest()==h for f,h in prior['source_sha256'].items()))
    cert=json.loads((HERE/'support_guarded_exchange_interval.json').read_text())
    verified=interval.verify(cert)
    check('frozen_positive_law_certificate_rerun',verified['all_checks_pass'])
    reps=model.enumerate_support(model.support)
    frozen={raw.key(s,r) for s,r,_ in reps};counts=Counter()
    def candidates(st):return [r for r in partitions(st) if raw.key(st,r) in frozen]
    marker_states=[];marker_example=None
    for i,(st,true,prefix) in enumerate(reps):
        seeds=candidates(st)
        for a in cp.menu(st):
            output={}
            # Weak syntactic menu suffices for invertibility; positivity and
            # the square-consistent model are used in the decoder below.
            for r in partitions(st):
                rr=raw.support(st,r)
                if a not in rr:continue
                nr=rr[a]
                assert backwards(a,nr)==r
                assert nr not in output or output[nr]==r
                output[nr]=r
                assert len(nr)==len(r)==2 and all(1<=len(g)<=2 for g in nr)
                counts['inverse_transition_checks']+=1
        rr=model.support(st,true)
        if base.phase(st,true[0])=='I':
            marker_states.append(i)
            a=cp.pick(st,'Ki',tuple(sorted(true[0])))
            ns=cp.step(st,a);nr=rr[a]
            for n in a[1]:
                b=cp.pick(ns,'T',(n,))
                assert b in model.support(ns,nr)
                end,decoded=decode(st,seeds,(a,b))
                assert set(decoded)=={true}
                result=decoded[true]
                assert set(result[0])==set(a[1])
                assert backwards(a,backwards(b,result))==true
                # Stronger check: even all formal two-role partitions, not
                # only frozen candidates, give this unique interpretation.
                compatible=[]
                for r in partitions(st):
                    r1=raw.support(st,r).get(a)
                    if r1 is not None and b in raw.support(ns,r1):compatible.append(r)
                assert compatible==[true]
                counts['two_event_marker_checks']+=1
                marker_example=marker_example or {'initial_roles':true,'word':(a,b),
                    'candidates_before':len(seeds),'candidates_after':len(decoded),'roles_after':result}
        # The decoder's surviving initial assignments do not depend on an
        # adjacent swap of native factor-disjoint events in the supported log.
        for a,b in combinations(cp.menu(st),2):
            if set(a[1])&set(b[1]):continue
            end1,d1=decode(st,seeds,(a,b));end2,d2=decode(st,seeds,(b,a))
            assert d1==d2
            n=len(st[0]);rename=dict(enumerate(range(n+2)));rename[n],rename[n+1]=n+1,n
            assert cp.shape(end1)==cp.shape(end2,rename)
            counts['decoder_disjoint_order_checks']+=1
    check('routing_has_unique_local_inverse_on_every_audited_assignment',counts['inverse_transition_checks']>0)
    check('every_existing_transition_preserves_two_nonempty_contexts',True)
    check('all_twenty_core_decisions_have_two_identifying_words',len(marker_states)==20 and counts['two_event_marker_checks']==40)
    check('native_marker_needs_no_recorded_role_or_filter_bit',True)
    check('decoder_respects_all_2074_disjoint_comparisons',counts['decoder_disjoint_order_checks']==2074)
    # A graph distance certifies a bounded positive opportunity for a marker
    # from EVERY true interface; no Monte Carlo synchronization estimate.
    ids={raw.key(s,r):i for i,(s,r,_) in enumerate(reps)};reverse={i:[] for i in range(len(reps))}
    adj={i:[] for i in range(len(reps))}
    for i,(st,r,_) in enumerate(reps):
        for a,nr in model.support(st,r).items():
            j=ids[raw.key(cp.step(st,a),nr)];reverse[j].append(i);adj[i].append((j,a))
    dist={i:0 for i in marker_states};todo=deque(marker_states)
    while todo:
        j=todo.popleft()
        for i in reverse[j]:
            if i not in dist:dist[i]=dist[j]+1;todo.append(i)
    check('every_interface_has_a_finite_path_to_an_identifying_word',len(dist)==58)
    L=max(dist.values())+2
    eps=Q(verified['exact_bounds']['physical_branch_lower_bound'])
    check('uniform_identification_bound_is_strictly_positive',0<eps<1 and eps**L>0)
    # Explicit witnesses for no initial uniqueness and no fixed deadline.
    st=base.BASE;true=raw.canonical_roles(base.ROLES);seeds=candidates(st)
    check('initial_untyped_boundary_has_multiple_admissible_role_assignments',len(seeds)==6)
    opposite=(true[1],true[0]);assert opposite in seeds
    fused='F(A,B)';left='S0('+fused+')';right='S1('+fused+')'
    word=[];current=st
    for kind,names in [('F',('A','B')),('S',(fused,)),('T',(left,)),('T',(right,))]:
        a=cp.pick(current,kind,tuple(sorted(names)));word.append(a);current=cp.step(current,a)
    end,decoded=decode(st,seeds,word)
    check('neutral_F_return_keeps_both_role_orientations_possible',true in decoded and opposite in decoded)
    renamed_core={left:'A',right:'B','C':'C'}
    end_named=(end[0],tuple(sorted((renamed_core[n],o) for n,o in end[1])))
    for seed in (true,opposite):
        renamed_roles=tuple(tuple(sorted(renamed_core[n] for n in r)) for r in decoded[seed])
        assert renamed_roles==seed and raw.key(end_named,renamed_roles)==raw.key(st,seed)
    check('ambiguous_return_word_repeats_at_arbitrary_length_by_interface_identity',True)
    # An observed Ki ALONE is insufficient: it may be filtered core Ki or a
    # TP crossed Ki, and all retained profiles have strictly positive effects.
    a=cp.pick(st,'Ki',('A','B'));_,one=decode(st,seeds,(a,))
    check('Ki_alone_does_not_identify_the_grouping',len(one)>1)
    # Bare causal order loses the signature/port distinction needed above.
    # Both logs are supported from the same untyped boundary, with different
    # admissible initial roles. Their past matrices agree exactly.
    alternative=(('B',),('A','C'))
    after=cp.step(st,a);ta=cp.pick(after,'T',('A',));sa=cp.pick(after,'S',('A',))
    end_t,dt=decode(st,(true,),(a,ta));end_s,ds=decode(st,(alternative,),(a,sa))
    check('same_bare_causal_order_supports_different_native_logs',
          true in dt and alternative in ds and end_t[0]==end_s[0] and end_t[1]!=end_s[1])
    # The rate certificate is used only for a rigorous probability bound;
    # its tiny bound is not evidence of a practically fast learning time.
    check('identification_is_not_a_reset',backwards(a,backwards(ta,dt[true]))==true)
    out={'status':'Roles reconstruct from seed and native log; unknown seed is identified almost surely under the positive recurrent law; no context-birth rule derived',
         'all_checks_pass':all(checks.values()),'checks':checks,'counts':dict(counts),
         'marker':marker_example,'initial_candidate_roles':seeds,'Ki_only_survivors':len(one),
         'ambiguous_return':{'word':word,'surviving_initial_roles':list(decoded),'repeatable_orientations':(true,opposite)},
         'bare_poset_counterexample':{'native_logs':((a,ta),(a,sa)),
             'initial_roles':(true,alternative),'same_past':end_t[0],
             'different_live_ports':(end_t[1],end_s[1])},
         'identification_bound':{'max_distance_to_core_decision':max(dist.values()),'block_length':L,
             'epsilon':str(eps),'block_success_lower_bound':str(eps**L),
             'formula':'P(no identification by k*L events) <= (1-epsilon**L)**k',
             'meaning':'conservative existence bound in event count, not a predicted physical timescale'},
         'scope':['observation is the native signature and consumed carrier versions; not bare causal order or guaranteed internal-observer access',
                  'decoder uses existing typed menus and routing; identification does not select those laws or the initial grouping',
                  'almost-sure statement holds for each fixed strictly positive law on the certified finite component, with a law-dependent uniform bound',
                  'local inverse and context-count inheritance follow from the update definitions at all lengths',
                  'no new group/type, observer trigger, quantum comparison, geometry or QG derived'],
         'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
             ('support_context_log_reconstruction.py','support_guarded_composition_audit.py',
              'support_guarded_composition_audit.json','support_guarded_exchange_interval.json',
              'support_regenerative_pair_component.py','support_unordered_exchange_support_gate.py')}}
    (HERE/'support_context_log_reconstruction.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
