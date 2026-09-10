# Two-site rendezvous: permission safety does not settle encounter consistency

Date: 2026-09-09. Negative construction gate; neither mobile candidate adopted.

## Result

The complementary permissions retain their lock-like safety property under
a two-site encounter restriction: neither alone authorizes contact, and
successful contact consumes both. The simplest moving process also reaches
contact almost surely. Nevertheless, it fails independent-event ordering.
A second candidate repairs normalization but fails a support comparison.

Thus three requirements must remain separate: authorization/single use,
event-order consistency, and eventual progress. Meeting the first and third
does not imply the second.

The failure identifies missing shared state. A wait conditioned on another
permission's absence and an event bringing that permission into the site
are not independent operations on that condition. The current input-support
description does not represent this dependency. Adding an explicit site
state is a next candidate, not an implemented repair.

## 1. What the semaphore analogy captures

The [custody construction](factored_permission_custody_and_message_limit.md)
requires two complementary, individually insufficient permissions. Joint
consumption prevents duplicate authorized contact. This resembles an atomic
operation that requires both authorizations.

It is not yet a reusable semaphore: there is no return/release/renewal law.
Nor does a holder immobilize its physical carrier. Carriers may split, with
the permission passing to one child. No multi-step acquire-and-wait protocol
or general deadlock-freedom result has been supplied.

## 2. Supplied encounter model

Start at the ready terminal phase, with four carriers A,B in family A and
C,D in family C. Their nominal budgets are 1/4 each. Fix custody at A and C.
All four physical owners are mutually incomparable. This gate does not
claim a repair of the earlier preparation phase.

Supply two site labels, 0 and 1. In the witness, A and B have label 0 and C
and D label 1. Contact requires both permissions and equal site labels.
For S on a carrier at site x, S0 stays at x and S1 has label 1-x. The uniform
permission choice between children therefore permits the holder to stay or
cross with probability 1/2. Site assignments and this movement rule are new
modelling assumptions, not derived geometry. In particular, assigning two
outputs site labels does not establish a physical propagation speed.

Keep native quantum maps and event records unchanged. Before contact, every
carrier of budget m has raw split weight kappa*m, with

    kappa=(1-p)/(1+p),   rho=p/(1+p),   0<p<1.

The authorized holder pair has combined raw contact weight rho when it shares
a site, and zero otherwise. Ki/F retain their balanced 2:1 scalar ratio.
At contact, use the previous reserve-transfer update and consume both
permissions. Total raw split activity before contact remains kappa.

## 3. Candidate one: remove inaccessible contacts, then normalize

Let g be 1 when the holders share a site and 0 otherwise. The raw row effect
is ZI, with

    Z = kappa + rho*g.

Dividing by Z normalizes every row for all quantum inputs. Every offered
event is native-legal, no cross-site contact is offered, and permission
uniqueness is preserved. These facts do not guarantee order consistency.

Consider a holder split x and a disjoint unmarked split y. Their raw weights
and physical maps commute. But x can change g while y cannot. For a fixed
routing branch of probability pi, the path factors are

    x then y: r_x*r_y*pi / [Z(s)*Z(s_x)],
    y then x: r_x*r_y*pi / [Z(s)*Z(s_y)].

Here Z(s_y)=Z(s), whereas a crossing branch can have Z(s_x) unequal to Z(s).
The future weights differ despite identical marked endpoints.

### Exact witness

Set p=1/2, so kappa=rho=1/3 and each initial raw split weight is 1/12.
Compare S_A and the unmarked S_B, choosing the branch in which the
A-permission passes to S1(A) at site 1. It now shares a site with C.

    S_A then S_B: 1/64,
    S_B then S_A: 1/32.

Even summing over the newly chosen child-permission record gives different
two-event factors, 3/64 versus 1/16, from this fixed initial custody. This
statement does not additionally average over a different initial custody
distribution. The native two-split maps agree and are nonzero: the unequal
weights multiply actual physical maps, not a forbidden charge sector.

Across the 64 tested site/parameter combinations, the holder/remote split
comparison fails in all 48 positive-p cases. The 16 p=0 controls pass.
This is a finite counterexample to the specified law, not a no-go theorem
for every encounter rule or scheduling prescription.

## 4. Candidate two: fill the missing weight with guarded waits

A natural attempt keeps the total raw activity kappa+rho constant. When
separated, give each permission holder a native T event of raw weight rho/2.
When together, remove those T events and offer combined contact weight rho.
T retains its native identity charge action and fresh causal/charge records;
it is not an unrecorded null event.

This repair normalizes the row without the dynamic denominator and fixes
all 64 tested holder/remote split comparisons. But it exposes a stronger
support failure.

Compare T_A with S_C at the separated witness. T_A is allowed because the
C-permission is absent from A's site. S_C may pass that permission to S1(C),
which arrives at A's site and disables T_A. These events have disjoint old
physical inputs and distinct permission inputs.

    T_A then arriving S_C branch: 1/64,
    arriving S_C branch then T_A: 0.

No retuning of two positive factors can equate this positive/zero pair while
retaining that support and the old independence declaration.

The guard is a read of shared encounter state. An arrival changes the state
being read. A putative locally implemented guard would need a representation
of site occupancy, and its read/write dependencies must enter event support.
The candidate tested here supplies no such resource. Calling it a local wait
does not establish that it has only the named carrier as a causal input.

## 5. Eventual contact can hold in a rejected law

The first candidate is a well-defined normalized stochastic process, although
not an accepted order-consistent one. Its two-site contact probability is one.
This illustrates why simulation of successful rendezvous would not validate
the required event-order property.

Before contact, fix a holder version of raw split weight r>0. Until that
holder splits or contact occurs, r is unchanged and the total raw weight is
at most kappa+rho. Hence a next holder split or contact occurs almost surely;
the positive chance of a holder event cannot disappear during remote splits.

Define a trial as waiting for a holder split, unless contact occurs first,
and then observing one further event. On that split, the holder's selected
child is at either site with probability 1/2. Therefore it shares a site
with the other holder with probability 1/2. Conditional on that meeting,
the next event is contact with probability p. Each trial has success
probability at least p/2, and finishes almost surely. Thus

    Pr(no contact after N completed trials) <= (1-p/2)^N -> 0.

This is an all-length argument, not a finite simulation observation. Trials
can have increasingly long waits because holder budgets halve. The bound
counts trials, not global event steps or physical time; no finite mean global
waiting time is claimed. No corresponding liveness theorem is asserted for
the second candidate here.

### Static-site control

If both split children instead inherit their parent's site, holders that
start separated remain separated forever. The tested dynamic-denominator
defect disappears, but their contact probability is zero. In this fixed
separated sector the law reduces to ordinary normalized splitting. In the
always-colocated sector it reduces to the prior custody law. This provides
a simple static control, not a useful rendezvous mechanism.

## 6. Verification and scope

[Verifier](support_two_site_rendezvous_gate.py) and
[certificate](support_two_site_rendezvous_gate.json).

Thirteen checks pass **as checks of the reported successes and failures**;
this does not mean either proposed mobile law passed the consistency gate.
The verifier checks 128 source rows and 912 routed successor rows, spanning
all 16 initial site assignments, four p values and both candidate laws.
The explicit charge-map witness covers 81 input columns and 6,561 nonzero
entries, retaining old and new records. Prior certificate hashes are intact.

Run from the repository root without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_two_site_rendezvous_gate.py
```

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | Two-event identities detect both failures before any long simulation |
| 2. Defined observable | CLEAN | Permission safety, normalized rows, order equality and eventual contact are separate |
| 3. Declared assumptions | CLEAN for diagnostics | Two sites, child locations, custody and routing are supplied |
| 4. Order artifact | FLAG | Mobile gating changes disjoint-event products or disables an allegedly independent event |
| 5. Effect size | CLEAN | Exact 1/64 versus 1/32 and 1/64 versus zero defects |
| 6. Simplest explanation | FLAG for adoption | Missing encounter-state dependencies explain the failure without physical-pressure claims |
| 7. Falsifiability | CLEAN | These exact unequal kernels reject the specified candidates |

The premortem stops adoption of both moving candidates. Following the
documentation skill, the successful safety/liveness statements are recorded
beside their consistency failures. The runnable baseline is unchanged.

## 7. Next gate

The permission mechanism supplies authorization; encounter gating additionally
needs a consistent account of shared site state. The next focused candidate
is an explicit encounter-site occupancy resource: a wait reads it, and an
arrival updates it. That would change which events overlap and can introduce
new causal ordering. Both changes must be declared and audited, not hidden
as an innocuous restriction of the old menu.

Neither the existence of that resource, a viable normalization, nor eventual
contact under its dynamics is proved here. Reusable release/renewal remains
another separate requirement before the lock analogy becomes a semaphore
mechanism. No geometry or conceptual-pressure law has been inferred.
