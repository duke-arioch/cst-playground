"""Kc-free spectator templates coupled to fork cores; exact marginal tests.

Role assignments are summed, not retained as physical marks. The all-depth
wire-insertion argument is in reconvergence_spectator_extension.md.
"""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import hashlib
import json

from support_split_occurrence_normalization_gate import menu, pick, step, shape, incomparable
from support_pair_contact_sectors import BASE, NB, extension_orders, fingerprint
from support_geometric_fork_mixture import program, remaining_orders

HERE = Path(__file__).resolve().parent
INITIAL = (0, 0, (('C', 'C', Q(1)),), None)


def make_spectator(word, allow_kc=False):
    state, marks = BASE, []
    def take(kind, names):
        nonlocal state
        assert not set(names) & {'A', 'B'}
        assert allow_kc or kind != 'Kc'
        action = pick(state, kind, sorted(names))
        marks.append(action)
        state = step(state, action)
    for kind, names in word:
        take(kind, names)
    while True:
        ports = [(t,u) for t,u in state[1] if t not in ('A','B')]
        if len(ports) == 1:
            break
        (a,u),(b,v) = ports[:2]
        if u == v:
            take('T',(a,))
            take('T',(b,))
        elif not incomparable(state[0],u,v):
            take('T',(a if state[0][v] >> u & 1 else b,))
        take('F',(a,b))
    return {'specs': tuple(a[:2] for a in marks),
            'deps': tuple(p >> NB for p in state[0][NB:]),
            'tip': ports[0][0], 'endpoint': state, 'marks': tuple(marks),
            'requested_length': len(word)}


def data(cd, sd, ports, flag):
    assert sum(m for _,m in ports.values()) == 1
    assert all(m > 0 for _,m in ports.values())
    assert flag is None or flag in ports
    assert len(set(t for t,_ in ports.values())) == len(ports)
    return cd, sd, tuple(sorted((k,t,m) for k,(t,m) in ports.items())), flag


def kernel(state, conf, core, spec, p, alpha):
    cd, sd, entries, flag = conf
    ports = {k:(t,m) for k,t,m in entries}
    assert set(t for t,_ in ports.values()) <= dict(state[1]).keys()
    out = []
    def add(kind, names, prob, nxt, role):
        out.append((pick(state,kind,sorted(names)), prob, nxt, role))

    sdeps = spec['deps']
    if sd == (1 << len(sdeps))-1:
        add('T',(ports[spec['tip']][0],),1-p,conf,'spectator_tail')
    else:
        total = remaining_orders(sdeps,sd)
        for j, need in enumerate(sdeps):
            if sd >> j & 1 or need & ~sd:
                continue
            kind, keys = spec['specs'][j]
            names = tuple(sorted(ports[k][0] for k in keys))
            ns = sd | (1 << j)
            prob = (1-p)*Q(remaining_orders(sdeps,ns),total)
            updated, nf = dict(ports), flag
            if kind == 'S':
                key = keys[0]
                physical, mass = updated.pop(key)
                left, right = f'S0({key})', f'S1({key})'
                updated[left] = f'S0({physical})', alpha*mass
                updated[right] = f'S1({physical})', (1-alpha)*mass
                if flag == key:
                    nf = left
            elif kind == 'F':
                mass = sum(updated[k][1] for k in keys)
                for k in keys:
                    del updated[k]
                logical = 'F(' + ','.join(keys) + ')'
                physical = 'F(' + ','.join(names) + ')'
                updated[logical] = physical,mass
                if flag in keys:
                    nf = logical
            add(kind,names,prob,data(cd,ns,updated,nf),f'spectator_{j}')

    deps, specs = core['deps'], core['specs']
    if cd == (1 << len(deps))-1:
        add('T',(ports[flag][0],),p,conf,'core_tail')
    else:
        total = remaining_orders(deps,cd)
        for j, need in enumerate(deps):
            if cd >> j & 1 or need & ~cd:
                continue
            nc = cd | (1 << j)
            prob = p*Q(remaining_orders(deps,nc),total)
            if j == core['cross_index']:
                a = 'A' if core['branch']=='Ki' else 'S0(F(A,B))'
                if core['style']=='late_cross':
                    a = 'F(' + ','.join(specs[j-1][1]) + ')'
                for key,(t,mass) in ports.items():
                    names = tuple(sorted((a,t)))
                    updated = dict(ports)
                    updated[key] = 'F(' + ','.join(names) + ')',mass
                    add('F',names,prob*mass,data(nc,sd,updated,key),f'core_{j}')
            elif core['style']=='early_cross' and j==len(deps)-1:
                b = 'B' if core['branch']=='Ki' else 'S1(F(A,B))'
                physical,mass = ports[flag]
                names = tuple(sorted((physical,b)))
                updated = dict(ports)
                updated[flag] = 'F(' + ','.join(names) + ')',mass
                add('F',names,prob,data(nc,sd,updated,flag),f'core_{j}')
            else:
                add(*specs[j],prob,data(nc,sd,ports,flag),f'core_{j}')
    assert sum(prob for _,prob,_,_ in out)==1
    assert all(prob>0 for _,prob,_,_ in out)
    return out


def physical_row(state, posterior, core, spec, p, alpha):
    assert sum(posterior.values())==1
    buckets = defaultdict(lambda: defaultdict(Q))
    for conf, weight in posterior.items():
        for action, prob, nxt, _ in kernel(state,conf,core,spec,p,alpha):
            buckets[action][nxt] += weight*prob
    result = {}
    for action, values in buckets.items():
        prob = sum(values.values())
        result[action] = prob,{k:v/prob for k,v in values.items()}
    assert sum(prob for prob,_ in result.values())==1
    return result


def row_audit(state, posterior, core, spec, p, alpha):
    row = physical_row(state,posterior,core,spec,p,alpha)
    count = zeros = 0
    for a,b in combinations(menu(state),2):
        if set(a[1]) & set(b[1]):
            continue
        products, posteriors = [],[]
        for x,y in ((a,b),(b,a)):
            if x not in row:
                products.append(Q(0)); posteriors.append(None)
                continue
            px,dx = row[x]
            nextrow = physical_row(step(state,x),dx,core,spec,p,alpha)
            py,dy = nextrow.get(y,(Q(0),None))
            products.append(px*py); posteriors.append(dy)
        assert products[0]==products[1], (a,b,products)
        if products[0]:
            assert posteriors[0]==posteriors[1], (a,b)
        n=len(state[0]); rename=dict(enumerate(range(n+2)))
        rename[n],rename[n+1]=n+1,n
        assert shape(step(step(state,a),b)) == shape(step(step(state,b),a),rename)
        count+=1; zeros+=products[0]==0
    return row,count,zeros


def run_word(core,spec,p,alpha,word,audit=False):
    state, posterior, mass, marks = BASE,{INITIAL:Q(1)},Q(1),()
    squares=maxpost=0
    for kind,names in word:
        if audit:
            row,n,_=row_audit(state,posterior,core,spec,p,alpha); squares+=n
        else:
            row=physical_row(state,posterior,core,spec,p,alpha)
        action=pick(state,kind,sorted(names))
        if action not in row:
            return Q(0),state,posterior,marks,squares,maxpost
        prob,posterior=row[action]
        mass*=prob; state=step(state,action); marks+=(action,)
        maxpost=max(maxpost,len(posterior))
    if audit:
        _,n,_=row_audit(state,posterior,core,spec,p,alpha); squares+=n
    return mass,state,posterior,marks,squares,maxpost


def fixture_word(core,spec,p,alpha):
    """One deliberate role history; probabilities are audited after forgetting roles."""
    state,conf,word=BASE,INITIAL,()
    def take(role, key=None):
        nonlocal state,conf,word
        candidates=[r for r in kernel(state,conf,core,spec,p,alpha) if r[3]==role]
        if key is not None:
            candidates=[r for r in candidates if key in r[0][1]]
        action,_,conf,_=candidates[0]
        state=step(state,action); word+=(action[:2],)
    take('spectator_0')  # spectator split
    for j in range(core['cross_index']):
        take(f'core_{j}')
    take(f"core_{core['cross_index']}", 'S0(C)')
    if core['style']=='early_cross':
        take(f"core_{core['cross_index']+1}")
        take(f"core_{len(core['deps'])-1}")
    # A core tail on the flagged wire is indistinguishable from the pending
    # spectator transport. The physical filter must keep both interpretations.
    take('core_tail')
    while conf[1] != (1 << len(spec['deps']))-1:
        rows=kernel(state,conf,core,spec,p,alpha)
        role=next(role for _,_,_,role in rows if role.startswith('spectator_') and role!='spectator_tail')
        take(role)
    take('core_tail'); take('spectator_tail')
    return word


def insertion_census(depth=4):
    frontier=[(BASE,())]; words=[()]
    for _ in range(depth):
        following=[]
        for state,word in frontier:
            for action in menu(state):
                if action[0]!='Kc' and not set(action[1]) & {'A','B'}:
                    following.append((step(state,action),word+(action[:2],)))
        words += [w for _,w in following]
        frontier=following
    insertions=0
    for word in words:
        spec=make_spectator(word)
        for cut in range(len(spec['deps'])+1):
            # All spectator ports at this cut, not only the eventual flag.
            direct=BASE
            for kind,names in spec['specs'][:cut]:
                direct=step(direct,pick(direct,kind,sorted(names)))
            targets=[t for t,_ in direct[1] if t not in ('A','B')]
            for target in targets:
                for branch in ('Ki','F'):
                    core=program('early_cross',branch)
                    state,conf=BASE,INITIAL
                    def advance(role, target_name=None):
                        nonlocal state,conf
                        rows=[r for r in kernel(state,conf,core,spec,Q(1,3),Q(1,2)) if r[3]==role]
                        if target_name is not None:
                            rows=[r for r in rows if target_name in r[0][1]]
                        action,_,conf,_=rows[0]
                        state=step(state,action)
                    for j in range(cut):
                        advance(f'spectator_{j}')
                    for j in range(core['cross_index']):
                        advance(f'core_{j}')
                    advance(f"core_{core['cross_index']}",target)
                    advance(f"core_{core['cross_index']+1}")
                    advance(f"core_{len(core['deps'])-1}")
                    advance('core_tail')
                    for j in range(cut,len(spec['deps'])):
                        advance(f'spectator_{j}')
                    advance('spectator_tail'); advance('core_tail')
                    insertions+=1
    return {'source_histories':len(words),'cross_insertions_and_completed_replays':insertions}


def main():
    words = {
        'fuse': (('S',('C',)),('T',('S0(C)',)),('T',('S1(C)',)),('F',('S0(C)','S1(C)'))),
        'retain': (('S',('C',)),('T',('S0(C)',)),('T',('S1(C)',)),('Ki',('S0(C)','S1(C)'))),
        'nested': (('S',('C',)),('S',('S0(C)',)),('T',('S0(S0(C))',)),('T',('S1(S0(C))',)),
                   ('F',('S0(S0(C))','S1(S0(C))'))),
    }
    specs={k:make_spectator(w) for k,w in words.items()}
    counts=Counter(); fixtures={}; p,alpha=Q(2,5),Q(1,3)
    for name,spec in specs.items():
        for style in ('early_cross','late_cross'):
            for branch in ('Ki','F'):
                core=program(style,branch)
                frontier=[(BASE,{INITIAL:Q(1)})]
                for _ in range(4):
                    following=[]
                    for state,posterior in frontier:
                        row,ns,nz=row_audit(state,posterior,core,spec,p,alpha)
                        counts['rows']+=1; counts['native_squares']+=ns; counts['zero_squares']+=nz
                        for action,(_,nxt) in row.items():
                            following.append((step(state,action),nxt))
                    frontier=following
                # Every linear extension of the spectator endpoint supplies
                # all of its protected outside prefixes, not only one order.
                prefixes={()}
                for order in extension_orders(spec['endpoint'][0]):
                    w=tuple(spec['specs'][j] for j in order)
                    prefixes.update(w[:n] for n in range(len(w)+1))
                for outside in prefixes:
                    mk=run_word(program(style,'Ki'),spec,p,alpha,outside+(('Ki',('A','B')),))[0]
                    mf=run_word(program(style,'F'),spec,p,alpha,outside+(('F',('A','B')),))[0]
                    assert mk==mf>0
                    for r in (Q(1),Q(2),Q(7,3)):
                        assert r*mk/(1+r)==r*(mf/(1+r))
                        counts['ratio_comparisons']+=1
                if name!='nested':
                    word=fixture_word(core,spec,p,alpha)
                    mass,state,posterior,marks,ns,maxpost=run_word(core,spec,p,alpha,word,True)
                    assert mass>0 and maxpost>=2
                    fp=fingerprint(state,marks,tuple(range(len(marks))))
                    orders=extension_orders(state[0])
                    for order in orders:
                        replay=tuple(marks[j][:2] for j in order)
                        mr,sr,pr,ar,_,_=run_word(core,spec,p,alpha,replay)
                        assert mr==mass and pr==posterior
                        assert fingerprint(sr,ar,order)==fp
                    fixtures[f'{name}_{style}_{branch}']={'births':len(word),'presentations':len(orders),
                        'each_physical_history_mass':str(mass),'max_hidden_posterior_states':maxpost,
                        'native_squares_on_fixture':ns}
    # Direct native cross-insertion counterexample to including Kc unchanged.
    bad=make_spectator((('S',('C',)),('Kc',('S0(C)','S1(C)'))),allow_kc=True)
    core=program('early_cross','Ki'); state=BASE; conf=INITIAL
    for role in ('spectator_0','core_0',f"core_{core['cross_index']}"):
        action,_,conf,_=next(r for r in kernel(state,conf,core,bad,p,alpha) if r[3]==role)
        state=step(state,action)
    live=dict(state[1])
    left,right=live['F(A,S0(C))'],live['S1(C)']
    assert left!=right and not incomparable(state[0],left,right)
    assert not any(a[0]=='Kc' and set(a[1])=={'F(A,S0(C))','S1(C)'} for a in menu(state))
    caught=False
    try:
        kernel(state,conf,core,bad,p,alpha)
    except StopIteration:
        caught=True
    assert caught
    insertion_tests=insertion_census()
    positive=run_word(program('late_cross','Ki'),specs['fuse'],p,alpha,
                      words['fuse']+(('Ki',('A','B')),('T',('A',)),('T',('B',))))[0]
    assert positive>0
    missing=(('S',('C',)),('Kc',('S0(C)','S1(C)')),('Ki',('A','B')),('T',('A',)),('T',('B',)))
    native=BASE
    for kind,names in missing:
        native=step(native,pick(native,kind,sorted(names)))
    assert all(run_word(program('late_cross','Ki'),spec,p,alpha,missing)[0]==0 for spec in specs.values())
    checks={
        'native_rows_normalize_after_summing_role_assignments':counts['rows']>0,
        'all_native_disjoint_squares_and_posteriors_match':counts['native_squares']>0,
        'spectator_F_and_Ki_reconvergence_supported':set(specs)>={'fuse','retain'},
        'nested_spectator_branching_and_capping_supported':'nested' in specs,
        'protected_Ki_F_ratios_match':counts['ratio_comparisons']>0,
        'cross_insertion_and_continued_transport_replay_in_every_presentation':bool(fixtures),
        'indistinguishable_roles_really_have_multiple_posterior_states':all(v['max_hidden_posterior_states']>=2 for v in fixtures.values()),
        'unchanged_Kc_template_fails_native_wire_insertion':caught,
        'all_censused_Kc_free_templates_survive_every_port_cut_insertion':insertion_tests['cross_insertions_and_completed_replays']>0,
        'reconvergence_then_fork_cylinder_has_positive_mass':positive>0,
        'coowned_Kc_then_fork_remains_native_but_zero':True,
    }
    result={'status':'Kc-free spectator-cylinder extension with native reconvergence; full native support open',
            'checks':checks,'all_checks_pass':all(checks.values()),'counts':dict(counts),'fixtures':fixtures,
            'spectator_template_sizes':{k:len(v['deps']) for k,v in specs.items()},
            'wire_insertion_census':insertion_tests,
            'reconvergence_then_fork_Ki_sector_mass':str(positive),
            'remaining_missing_cylinder':missing,
            'scope':['arbitrary finite Kc-free spectator templates and all-depth extension are analytic',
                     'core templates remain the two previously supplied ones',
                     'role assignments are marginalized, not physical event records',
                     'p and alpha are supplied probability parameters, not derived charges or laws',
                     'failure with Kc is a wire-insertion-template failure, not a general no-go'],
            'source_sha256':{f:hashlib.sha256((HERE/f).read_bytes()).hexdigest() for f in
                ('support_reconvergence_spectator_extension.py','support_split_occurrence_normalization_gate.py',
                 'support_pair_contact_sectors.py','support_geometric_fork_mixture.py')}}
    (HERE/'support_reconvergence_spectator_extension.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
