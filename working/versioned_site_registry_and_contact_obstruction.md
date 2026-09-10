# Explicit site records repair dependency accounting but can block contact

Date: 2026-09-09. A rejected registry design and a bounded redesign probe.

## Result

A conservative exclusive registry makes the earlier wait/arrival conflict
explicit: both events use the same versioned site record, so they are not
independent. Remaining disjoint resource updates pass their comparison tests.

However, this registry also makes every reachable colocated pair of permission
holders causally comparable. The native Ki/F menu requires incomparable
owners; Kc requires a common owner. Neither condition holds. Contact becomes
unavailable exactly when the holders meet, leaving the proposed row incomplete.

This rejects the specified **current-holder-version registry**, not all site
records. A smaller registry that records stable permission identities offers
a concrete redesign lead: a local staying split can preserve that occupancy
while restoring incomparable carrier owners. The probe establishes eligibility
in one case, not a complete normalized process or a liveness theorem.

## 1. Registry contract under test

Retain the two supplied sites, complementary permissions, split routing and
balanced wait/contact weights from the
[rendezvous gate](two_site_rendezvous_consistency_gate.md). Start with A,B at
site 0 and C,D at site 1, custody at A and C, budgets 1/4 each and physical
owners 1,2,3,4 mutually incomparable above boundary root 0.

Each site has one neutral typed record containing:

    site version owner;
    permission identity, current carrier name, current carrier owner
    for each permission at that site.

Unmarked carriers are not listed: this is permission occupancy, not a claim
to track every physical object at a site. The initial site records are
supplied extra neutral outputs at owners 1 and 3. Their origin is not derived.

This candidate uses **exclusive renewal**, including for a guarded wait:

- A marked staying S or T consumes and reissues its current site record.
- A marked crossing S consumes and reissues both source and destination
  records, removing the old holder entry and adding the new one.
- An unmarked S does not access the permission registry.
- The new event has causal parents from both its physical inputs and all
  consumed site records. All these dependencies enter one causal order.

A routing branch is part of the extended event: the branch specifies whether
the permission stays or crosses and therefore which site records it consumes.
The native charge map is the same S in either branch; the routing choice has
the existing charge-independent weight 1/2.

Exclusive renewal and tracking the full current holder version are deliberate
modelling choices. They are stronger than a read-only observation of stable
permission presence. The distinction is essential to the result.

## 2. The old conflict is now a genuine shared-input conflict

At the initial separated boundary, T_A uses site record 0. The crossing branch
of S_C uses records 1 and 0. Their physical carriers and permissions differ,
but their extended resource supports intersect at site 0.

After T_A renews record 0, the previously specified crossing event references
a stale version and cannot fire. A newly specified crossing event must consume
the renewed record. Its causal history now includes T_A. This is a real new
dependency and marked history, not merely an exemption from a failed equation.

Independent resource events still commute at the level of the offered maps,
weights and updated registry states. Examples include separate staying updates
at distinct sites and registry operations with an unmarked remote split.
Site version owners and the holder-owner fields agree after exchanging the
two independent newborn event labels.

These are identities for the offered **subinstruments**: the process will
turn out to lose total probability at some successors. They must not be
reported as a certificate of a complete normalized law.

## 3. Reading the destination serializes the arriving holder

Consider S_C crossing into A's site as the first event. It consumes physical
C, owned by event 3, and the destination record, owned by event 1, alongside
its source record. The new physical split owner is event 5, with predecessors
including 1 and 3. A remains owned by 1, while the C-permission is now carried
by S1(C), owned by 5.

The holders share site 0, but their owners satisfy 1<5. Therefore:

| Native contact type | Requirement | Witness |
| --- | --- | --- |
| Ki or F | Incomparable input owners | Fails: 1<5 |
| Kc | Same input owner | Fails: 1 and 5 differ |

The charge maps themselves have not failed. The native eligibility predicate
does not offer any of these maps on this pair under the extended causal order.
Testing positive or normalized local charge columns cannot override that gate.

### Why repeatedly updating the other holder does not fix this registry

If A next takes a marked staying S while maintaining the full registry, that
event consumes the site record now owned by 5. A's new holder is therefore
later than the C-holder at 5. The direction of precedence changes, but
incomparability does not return.

More generally, maintain these invariants:

1. A site-record owner is equal to or causally later than every current
   permission-holder owner listed in its payload.
2. At a colocated state reached from the separated boundary, the occupied
   record is owned by one current holder and is strictly later than the other.

They hold initially where applicable. Every marked update includes the old
site owner in its past and renews the record at the new physical owner.
An arrival consequently becomes later than the destination's current holder;
a colocated staying update becomes later than its partner. Unmarked events
do not change this property. Departures return to separated states, but the
next arrival again establishes strict comparison. No allowed event jointly
advances both holders to a common owner.

This induction rules out native contact at every colocated state in this
declared reachable class. The finite census below is a regression check of
the invariant, not the source of an all-length extrapolation.

## 4. Normalization is now incomplete

The proposed balanced rule reserves total coefficient p for contact when
holders share a site, and gives separated holders T coefficients p/2 each.
At a colocated state, neither the separated waits nor any native contact is
available. Only split branches remain, with total effect

    (1-p) I.

The missing effect is pI. At p=1/2 the offered row is exactly (1/2)I, not I.
There is no complete process whose contact probability or mean completion
time could legitimately be claimed from this candidate.

Renormalizing those splits recreates an independent-order problem. In the
same p=1/2 witness, crossing S_C and the unmarked S_B have disjoint extended
supports. Normalizing the deficient arrival row gives products 1/64 and
1/128 in the two orders. Explicit site resources do not make that unmarked
split share the encounter dependency. This attempted repair is also rejected.

## 5. Two controls separate possible redesigns

**Ignoring the registry's causal parents is not innocuous.** If S_C is evaluated
using only its charged input's causal past, its output owner 5 is incomparable
with A's owner 1 and Ki/F would be offered. That is a different causal graph.
Retaining registry dependencies in the model while excluding them from the
native eligibility relation would require a declared change of contract.

**A stable-identity registry may avoid compulsory renewal.** After the full
arrival above, test a local staying S_A that does not read or renew the site
record. Its new owner 6 depends on A's owner 1, but not on arrival event 5.
Owners 5 and 6 are now incomparable, and native Ki/F on the new holder pair
is available.

The old full-version payload would be stale: it still names A at owner 1,
not S0(A) at owner 6. But the set of permission identities present at site 0
is unchanged. A registry that recorded only that set would not need a rewrite
for this local step. This is a concrete structural probe, not a completed
alternative process. Crossing updates, read/write dependencies, temporary
comparable-owner states, normalization and eventual contact remain unsolved.

This control also shows why the exclusive-registry invariant cannot be
promoted to a universal impossibility claim about local encounters.

## 6. Verification and adoption decision

[Verifier](support_versioned_site_registry_gate.py) and
[certificate](support_versioned_site_registry_gate.json).

Fifteen diagnostic checks pass. Across 225 fixtures there are 1,986 valid
registry transitions, 5,763 remaining independent subinstrument comparisons
and 1,053 newly explicit registry conflicts. The census has 153 normalized
separated rows and 72 deficient colocated rows. Previous source hashes and
the native local charge audit are preserved. No new full quantum census or
complete stochastic-law certificate is claimed.

Run from the repository root without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_versioned_site_registry_gate.py
```

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | One arrival exposes the menu failure; an invariant explains persistence |
| 2. Defined observable | CLEAN | Extended dependence, native eligibility and complete row effect are distinct |
| 3. Declared assumptions | CLEAN for this test | Full holder-version payload, exclusive renewal and one combined causal order are explicit choices |
| 4. Causal effects | FLAG for adoption | Destination-record consumption makes colocated holder owners comparable |
| 5. Effect size | CLEAN | The missing effect is exactly pI, not a rounding or small-probability issue |
| 6. Simplest explanation | FLAG for generalization | This registry serializes more than stable permission occupancy necessarily requires |
| 7. Falsifiability | CLEAN | A valid reachable colocated incomparable pair would refute the stated invariant |

The premortem rejects this registry as a completed encounter mechanism. The
documentation skill keeps the dependency-accounting success alongside its
eligibility and normalization failures. No runnable baseline is changed.

## 7. Next focused test

Test a registry of **stable permission occupancy**, separating location changes
from local changes of a permission's physical custodian. Only entry and exit
would alter occupancy; staying carrier updates should not be forced to renew
it solely because the carrier version changed.

That next test must specify actual read/write dependencies, handle colocated
but temporarily comparable owners without losing row normalization, and prove
eventual legal contact rather than mere colocation. It is a narrower redesign
than changing the native Ki/F eligibility rule, and the structural probe gives
a reason to investigate it. It is not yet a repair. Initial site data, physical
geometry, permission creation and reusable release/renewal remain unprovided.
