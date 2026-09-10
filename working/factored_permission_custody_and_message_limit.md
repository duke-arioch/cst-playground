# Complementary custody preserves the native law; added message latency does not

Date: 2026-09-09. Conditional one-shot refinement; not adopted into the baseline.

## Result

Two complementary permissions can replace the shared remote token. Each has
one current physical carrier as custodian. Decisions and splits pass a
permission to exactly one output; contact consumes both permissions together.
Neither permission independently authorizes contact.

After marginalizing the additional custody records, this construction exactly
recovers the prepared family law's native event probabilities, charge maps and
complete continuation. Its almost-sure preparation and contact guarantees
survive. Custody changes use existing native events, not extra message events.

A separate finite-message test gives a different result: if contact must wait
for request/grant progress while the old splitting activity remains available,
even the distribution of the first native event changes. This is a scoped
obstruction to a transparent message add-on, not a universal impossibility
theorem for communication protocols.

The remaining limitation is substantial. The model supplies the initial
permissions and still assumes the native joint operation can act on its two
incomparable physical inputs. It has not derived their spatial rendezvous,
the initial delivery of authority, or a finite-speed transport mechanism.

## 1. Complementary authority, not duplicated authorization

Use the same prepared equal-budget original pairs A=(A0,A1), C=(C0,C1),
native maps and 0<p<1 as in the
[family law](family_contact_obligation_and_fair_preparation.md). Supply one
A-permission at A0 and one C-permission at C0. They certify opposite sides
of the same one-shot obligation. Their association and placement are initial
data, not newly derived dynamics.

An original decision already consumes both carriers of its pair, so it also
has access to that family's permission. If it produces two outputs by Ki,
either output receives the permission with probability 1/2. F gives its one
output the permission. When a permission-carrying carrier splits by S, one
child inherits it with probability 1/2; the other gets none. Unmarked splits
do not create permissions.

At every live stage there is exactly one A-holder and one C-holder. Contact
requires the two current holders and consumes both permissions atomically.
Afterward neither survives. No event on a disjoint unmarked carrier needs to
change its annotation or receive a revocation message.

Permission ownership is colocated with the current carrier's causal owner.
Every handoff occurs at the native event that consumes the previous holder,
along a physical input/output incidence already present in the history.
This introduces no new causal ordering between original preparation decisions.
It is causal custody along existing carrier events, not an established
spatial transport law.

This replaces the previous single-token resource representation. Its full
decorated record history is different; the claimed exact equivalence is to
the native family-law projection, not to the old fixed-owner token incidence.

## 2. Scheduling with known custody

Retain the constants from the
[raw-weight refinement](causal_obligation_token_refinement.md):

    kappa = (1-p)/(1+p),
    rho   = p/(1+p).

All ready-family carriers of nominal budget m split with raw weight kappa*m,
whether or not they carry a permission. Each original pair has combined raw
decision weight 1/2. The sole pair of permission holders has combined raw
contact weight rho, with the unchanged Ki/F ratio 2:1 and charge profiles.
All other cross-pair contact weights are zero at a known-custody state.

After contact, its outputs inherit their input raw weights plus rho, divided
equally for Ki or assigned to F's single output. Nonparticipants retain
their full annotations. The total raw effects and normalization are exactly
those of the preceding refinement: 1 at the initial boundary and 1/(1+p)
after the first decision.

This is not a return to the previously rejected budget-shrinking endpoint
law. The permission holders may have arbitrarily small split budgets, but
their joint contact reserve rho does not shrink. The entire ready family,
including unmarked carriers, keeps the reduced split activity. Both changes
are essential to the family law and its preparation-prefix equality.

Each physical event has the same quantum map in every custody component
that offers it. Only its scalar occurrence weight and classical permission
routing vary. The routing rule is supplied and independent of charge.

## 3. Why the native marginal is exactly the old family law

Let s_i be the fraction of family A's budget belonging to its ready carrier i,
and t_j the corresponding fraction in C. With custody records unread,

    Pr(A-holder=i, C-holder=j | native history) = s_i*t_j.

This is an invariant, not an independently resampled pair at every step:

- Original Ki chooses either output with probability 1/2; F has one output.
- Every split has the same weight whether its input is marked or unmarked,
  so observing S does not preferentially select custody components.
- If the marked input splits, dividing its holder probability between the
  children gives exactly their halved family shares.
- The two families' routing choices are independent, and a contact consumes
  both permissions in every component that could produce that contact.

Consequently the unread raw contact weight of pair i,j is

    rho * Pr(holders=i,j) = rho*s_i*t_j,

precisely the old product-weighted family rule. The normalized split and
decision rows, projected budget updates and complete future custody
posteriors agree as well. Induction over native histories establishes the
equality at all finite lengths, with no finite-depth extrapolation.

For independent resource events, custody routing kernels also commute before
marginalization. Separate handoffs choose different permissions; their branch
probabilities multiply in either order. Contact and an unmarked remote split
have commuting local updates. In a fixed custody component there is only one
candidate contact pair. Marginally positive disjoint candidate contacts are
alternative custody components, not simultaneously available independent
operations; their two-contact histories remain zero.

### Quantum records are not classicalized

Routing a permission after S is an extra charge-independent classical choice.
If K_S is the existing coherent split map, its two routing branches have
physical factors sqrt(1/2) K_S. Ignoring only their added routing record gives

    (1/2) K_S X K_S* + (1/2) K_S X K_S* = K_S X K_S*

for every input operator X, including off-diagonal coherences and extensions
by retained archives. No child's charge is measured to choose its permission.
Native Ki/F profiles and original records are unchanged. Extra custody
records may be retained in the richer model; marginalization is not a demand
to physically erase those records.

## 4. Reading the permissions changes what an observer predicts

The equivalence is not pointwise equality at a known-custody state. After
both original decisions are Ki, each family has two equal-share carriers.
There are four possible holder pairs, each of unread probability 1/4.

At p=1/2, for candidate Ki(A0,C0):

| Information available | Scalar Ki coefficient |
| --- | ---: |
| Native history only; custody unread | 1/12 |
| Known holders A0 and C0 | 1/3 |
| A different holder pair known | 0 |

Each coefficient still multiplies the unchanged quantum profile. Thus
publishing custody reveals additional predictive information. The richer
observable process is not identical to the old process with no such record,
and no equality under arbitrary custody interventions is claimed.

The two original decisions and eventual contact occur almost surely even
conditional on valid custody: their combined phase activities remain u=(1+p)/2
and p. From the prepared starting boundary the same native event-count mean
is 1+2/(1+p)+1/p, or 13/3 at p=1/2. These are not physical elapsed times.

## 5. A finite request/grant delay changes the native word law

Consider a separate diagnostic starting in the terminal ready-family phase.
Require k>=1 communication-progress events before any contact becomes
available. Each progress event has supplied finite positive raw weight gamma.
All native splits remain available throughout, with total raw weight kappa.
After all progress events, restore the original family contact rule.

This is a phase-gate negative control, not a complete implementation of
endpoint transport or request routing. To have contact as the first native
event, all k progress events must precede every split, followed by contact
in the ready rule. Therefore

    Pr(first native event is contact)
      = p * [gamma/(gamma+kappa)]^k < p.

The original probability is p. Deleting the communication events from the
log does not remove the extra opportunities for splits. With p=1/2,
gamma=kappa=1/3 and two progress events, the contact-first probability drops
from 1/2 to 1/8. There are on average k*kappa/gamma extra splits before the
gate finishes: two in this example.

This refutes unchanged native event probabilities for that stated gate with
finite gamma, unchanged splitting and no preexisting grant. It does not
rule out redesigning weights, starting with delivered permissions, adding
different events, or accepting a changed native law. The existing positive
custody construction uses supplied permissions and native-event handoffs;
it does not make this finite-message delay disappear by relabeling it.

Two further controls matter:

- **Stale grants:** a grant tied to input version A cannot enable Ki(A,B)
  after S_A has consumed A. The native menu rejects it. Forwarding to a
  descendant, revalidating or locking inputs requires an explicit rule.
- **Global suspension:** pausing every native event until communication
  finishes can preserve the next visible event distribution after deleting
  progress steps. But during the pause split probability is zero, unlike
  the old law. Such a barrier does not establish equality at extended cuts
  or preserve causal structure automatically, and is not a local solution.

## 6. Verification and adoption gate

[Verifier](support_factored_permission_custody.py) and
[certificate](support_factored_permission_custody.json).

Sixteen checks pass. The 161 fixtures cover 918 native projected edges,
2,836 conditional custody-kernel comparisons, 1,446 positive marginal
posterior comparisons, and 152 zero competing-contact comparisons. There
are 1,280 checked native-event permission handoffs and 344 paired-permission
consumptions, counting branches across fixtures. Twenty-seven exact
finite-message controls test the strict contact-first deficit.

The charge-independent routing identity and existing native charge audit
cover the quantum preservation claim; the previous large quantum census is
not presented as newly rerun. A neutral F_A, F_C, cross-Ki history retains
probability 5/1152 and leaves both permissions consumed. Previous source
hashes are preserved. The finite fixtures test implementations; the all-length
claims use the posterior invariant, transition-kernel identities and phase
normalization proved above.

Run from the repository root without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_factored_permission_custody.py
```

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | Custody-posterior induction and the finite-message deficit precede the regression census |
| 2. Defined observable | CLEAN | Native marginal, known-custody predictions and extended communication cuts are separated |
| 3. Declared assumptions | CLEAN for conditional custody | Initial complementary permissions, uniform routing, family reserve and native contact availability are supplied |
| 4. Physical versus algorithmic locality | FLAG for transport locality | Following existing carrier events does not derive spatial access or finite propagation speed |
| 5. Effect size | CLEAN | Exact native marginal equality for custody; contact-first drops from 1/2 to 1/8 in the two-leg control |
| 6. Simplest explanation | FLAG for autonomous generation | Prepositioned authority and an existing joint contact primitive explain the result |
| 7. Falsifiability | CLEAN | A failed custody kernel, changed unread row, duplicate permission or zero finite-message deficit would refute the associated claim |

The premortem prevents promotion to an autonomous transport theory or an
unchanged observable protocol. The documentation skill records the successful
custody refinement and the failed finite-message add-on together. No runnable
baseline or prior certified source is modified.

## 7. Next research decision

The unresolved interaction can now have two complementary, uniquely held
pieces that follow the participating lineages. It no longer needs a remote
central token to revoke all alternatives. This addresses custody, not the
physical availability of the joint operation itself.

The next focused gate is rendezvous: specify an allowed encounter relation
between actual carriers and test whether the permission holders can meet
under it. Restricting the old all-incomparable-pairs contact menu may change
normalization and destroy the constant contact hazard, so eventual contact
must be checked again. A spatial metric, encounter graph and movement rule
would be additional assumptions, not consequences of the custody result.
Initial permission delivery, autonomous creation and renewal remain separate.
