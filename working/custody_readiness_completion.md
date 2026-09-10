# Explicit custody reads complete the readiness interval

## Outcome

A candidate now fills the colocated-but-comparable probability gap without
reintroducing the exclusive registry's permanent contact obstruction. The
change is to make a readiness wait read the **other permission's current
custody version**, while ordinary holder updates write only their own custody
record. Occupancy and custody remain separate.

All 17 diagnostic checks pass. The finite census contains 2,241 normalized
rows and 83,901 exact independent-order comparisons with no failures. Legal
contact remains reachable, including after a readiness wait has created real
cross-holder causal dependencies. This passes the present bounded gate; it
does not establish almost-sure contact or justify adoption into the runnable
baseline.

The [previous readiness gate](stable_occupancy_and_causal_readiness_gate.md)
found a hidden dependency: a waiting event checked causal readiness but read
only site occupancy. Its declared independent orders had weights 1/64 and
zero. Here those two events genuinely conflict on a versioned custody record.
This changes their actual causal dependencies and stale-event validation, not
just a label on the independence test.

## Records and access rules

The boundary, four initial carrier budgets of 1/4, two supplied sites, split
routing, native quantum maps, and two complementary unique permissions are
unchanged. New neutral custody records are keyed separately by permission A
and permission C. Each contains its current holder name and owner event,
together with a frontier of completed readers of that version.

| Event | Occupancy access | Custody access |
| --- | --- | --- |
| Unmarked S | None | None |
| Marked staying S | None | Write own permission's record |
| Marked crossing S | Write both sites | Write own permission's record |
| Separated-holder T wait | Read own site | Write own permission's record |
| Colocated, not-ready T wait | Read own site | Read other permission's record; write own |
| Legal Ki/F contact | Write occupied site | Write both records and consume both permissions |

At separated cuts, a change to the other holder's causal owner cannot alone
make contact ready: site separation still forbids it. The occupancy guard and
its write conflicts therefore suffice for that wait. At colocated cuts, the
other holder's current owner matters, so the extra custody read is required.

A custody read depends on the current writer but does not renew that record.
A custody write depends on the current writer and every completed reader in
its frontier. A stale write must be rebound after a read. As with occupancy,
resetting a frontier starts the next version; it does not delete historical
events. All these dependencies enter the full causal order used to decide
native Ki/F eligibility.

Two colocated readiness waits are no longer independent merely because their
occupancy reads can coexist: each writes the custody record the other reads.
This is a read/write synchronization mechanism, not a universal mutex. Two
ordinary staying splits on different permissions need not conflict.

The protocol is supplied modelling structure. It assumes versioned records,
atomic access validation, and complete reader frontiers. It is not a derived
physical message protocol, geometry, or replenishment of consumed permissions.

## Normalization

While permissions are active, all S branches contribute (1-p)I, exactly as
before. At a cut without legal contact, two T waits contribute pI. At a ready
cut, Ki and F have scalar coefficients 2p/3 and p/3, and their inherited
charge profiles obey

`(2/3) E_Ki + (1/3) E_F = I`.

Thus the active row effect is I in every case, including the formerly
deficient comparable-owner interval. The identity is checked for all 81
input charge pairs. After contact the existing reserve-release budget rule
gives a normalized ordinary split row. The new neutral records introduce no
extra charge factor or additional probabilistic branch.

This row identity is structural, not an extrapolation from the finite census.
Independent-order consistency is a separate obligation; the census checks
that obligation on the stated finite domain.

## Why explicit reads do not permanently block recovery

At p = 1/2, let C's permission cross into A's site at event 5. Their owners
are comparable, A1 < C5. A readiness T on the later holder now reads A's
custody version and writes C's; its new owner is event 6.

The old staying-S event for A is stale because its custody writer frontier
does not include reader 6. A rebound staying S includes that dependency,
producing A7 above C6. So one stay after this wait does **not** restore
incomparability. The dependency has a real effect.

A subsequent staying S on C writes C's own record. It need not read A7,
because A's staying split did not read C's record. Its new owner C8 and A7
are therefore incomparable. Native Ki/F is legal again, with every registry
edge retained. Occupancy has not been renewed by either staying split.

More generally, take two consecutive staying advances, one for each holder,
at any active colocated cut. The first may depend on old readers from the
other holder's past. But it creates no reader of the other custody record.
The second therefore has no dependency on the first new event. Conversely,
the first cannot depend on the second new event. Their new owners are
incomparable. The script checks this recovery on all 924 colocated fixtures
in the finite census, including fixtures with reader histories.

This demonstrates recovery, not a bound on how often such sequences occur.

## Positive history probabilities

Because rows are now complete, we can state probabilities of particular
coarse event sequences, summing over the retained quantum charge records and
over the final Ki/F alternatives. This summation computes a probability; it
does not erase records from the model.

Starting at the supplied boundary with p = 1/2:

- C crosses, A stays, then either contact: `(1/16)(1/16)(1/2) = 1/512`.
- C crosses, C waits, A stays, C stays, then either contact:
  `(1/16)(1/4)(1/16)(1/32)(1/2) = 1/65536`.

These are probabilities for those particular sequences as the next events,
valid for any normalized initial charge state under the inherited maps.
They are not the total contact probability. The final contact sum is pI;
Ki alone need not have a charge-independent probability.

## Reproduce and audit scope

From the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_custody_readiness_completion.py
```

The [script](support_custody_readiness_completion.py) writes the
[certificate](support_custody_readiness_completion.json), with source hashes
and 17 named assertions. It verifies the prior certificate's source hashes
without modifying prior artifacts.

At p = 1/3, 1/2, and 3/4, the census examines the initial boundary and three
successor levels:

| Quantity | Count |
| --- | ---: |
| Normalized rows | 2,241 |
| Successor edges | 22,914 |
| Exact independent-order squares | 83,901 |
| Newly explicit custody conflicts | 2,160 |
| Comparable colocated rows | 720 |
| Ready rows | 204 |
| Legal contact edges | 408 |
| Two-stay recovery probes | 924 |

Each independent square checks support persistence, rational coefficient
products, and the complete decorated successor state up to exchange of the
two new event labels. A negative control rejects a write that omits a
completed reader. The native charge/record audit is rerun; no new exhaustive
quantum-history census or all-depth covariance certificate is claimed.

## Premortem and next gate

| Check | Status | Finding |
| --- | --- | --- |
| 1. Analytical test first | CLEAN | The small wait/two-stay witness passed before the census |
| 2. Observable well-defined | CLEAN | Normalization, declared independence, and legal reachability are checked separately |
| 3. Smuggled assumptions | CLEAN | Versioned custody and complete reader-frontier coordination are explicitly supplied |
| 4. Physical versus artifact | CLEAN | Results concern this formal protocol, not emergent physical space or time |
| 5. Effect size | FLAG | Positive finite histories do not bound eventual success; holder budgets shrink on splits |
| 6. Simplest alternative | CLEAN | The repair follows from truthful read/write support, not a new physical force |
| 7. Falsifiability | CLEAN | A failed independent square, deficient row, or permanent recovery block would reject the candidate |

The flag stops promotion to a guaranteed rendezvous law. The next bounded
question is **liveness under shrinking holder budgets**: do the chances of
successful recovery remain sufficient over an infinite history, or can the
process wait forever with positive probability? Reachability from every
finite cut does not settle that question. An exact reduced-state analysis or
a justified probability bound should precede a long Monte Carlo run.

Even if liveness succeeds, a preparation graft and a broader all-depth
consistency argument remain separate work. Nothing here establishes physical
transport, derived geometry, or a reusable semaphore.
