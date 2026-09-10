# Inter-unit exchange: domain closure is not process consistency

## Result and decision

The previous branching construction remains a valid conditional baseline.
Its unit confinement has **not** been removed in this round.

Two direct attempts to reuse its developed-unit laws fail before a fit:

1. Unrestricted cross-unit carrier swaps can leave the certified 58-interface
   domain. The old law then has no certified continuation at that boundary.
2. Restricting swaps to those whose successors remain in that domain produces
   an exact one-sided-positive square on an actual single-seed history.

A whole-front control is importantly different: cross-unit native contacts
between single-carrier seeds preserve support and native-map composition.
However, a normalized uniform contact-pool mixture fails an exact scalar
square for every nontrivial mixture parameter. No normalized inter-unit law
is accepted here, and no universal impossibility theorem is claimed.

The next meaningful target is a joint-law existence question on the safe
seed-contact support, with normalization and independent-order identities
solved together. Do not attach another filter to the old developed-unit
law or fit the rejected contact-pool family. The established birth/exchange
baseline is unchanged; additional population-depth tests are not needed.

## 1. What was varied, and what was retained

The [branching baseline](atomic_exchange_branching.md) supplies the native
maps, old records, owner relations, core/spectator roles, unit budgets,
whole-front branching and strictly positive internal support.

The developed-unit candidate adds a native Ki consuming one carrier from
each of two different exchange units. Its outputs retain their native
charges and records. Their unit/context memberships are swapped; unit
budgets and the remaining carriers are unchanged. This is a supplied
candidate routing, not a consequence of the native map.

The first variant allows every native-legal such swap. The second additionally
requires each successor unit to lie in the old certified component. Neither
assigns a probability to new edges. A support contradiction is decisive for
any intended strictly positive realization of the same declared support.

In particular, the first failure means **outside the certified domain**, not
that the boundary is intrinsically impossible. Enlarging and deriving a law
on that domain is a different task.

## 2. Exact developed-unit obstruction

Both witnesses have positive baseline prefixes from one seed. They are
replayed using full native histories, not only a quotient or an arbitrarily
supplied product boundary. The first encountered witnesses are not claimed
to be globally shortest.

For the successor-filtered variant, a six-carrier boundary has unit
interfaces 9 and 26. Write the singleton unit as core C and spectator D,
and the other unit as core {E,F}, spectator {G,H}. The two candidate events are:

- a: cross-unit Ki(C,G), swapping these carriers' memberships;
- b: the **old supported core-internal** Ki(E,F).

Their consumed carriers are disjoint. G and E can share an owner; the
standing native contract includes this case and does not equate distinct
carriers with the same consumed factor.

| Event path | Certified unit interfaces | Candidate status |
| --- | --- | --- |
| Initial boundary | 9, 26 | Valid |
| a first | 13, outside | Excluded by the successor filter |
| b first | 9, 40 | Old supported internal event |
| b then a | 13, 36 | Both events supported |

Thus the a-then-b path has zero weight, whereas the b-then-a path must have
positive weight in a strictly positive realization of this support. Native
causal endpoints agree under the usual two-birth relabeling. This is not a
geometrical endpoint mismatch or a small numerical residual.

The internal Ki profile is strictly positive and the cross Ki is unfiltered,
so the surviving quantum map is nonzero. Scalar retuning while keeping all
declared positive edges positive cannot equate it with the zero map.

This witness gives a precise local choice. To retain b followed by a, the
reverse path must be supplied, including a's presently uncertified boundary.
Alternatively, some positive path must be removed or the routing/independence
contract changed. The witness does not prove that every possible more
restrictive guard fails; it proves that successor-domain membership alone
is insufficient.

## 3. Whole-front seed-contact control

Construct four seeds by actually branching both children of the first unit.
There are two sibling pairs, with incomparable owners between the pairs.
Every seed has budget 1/4. The four cross-pair Ki contacts are native-legal.

The control adds contacts only between seed units and leaves both outputs
as seed units. It swaps their unit memberships and carries their budgets
with those units. No merger or immediate conversion to an exchange unit is
introduced. With equal budgets and identical seed types, the membership
swap alone is indistinguishable from retaining memberships; the substantive
operation is the recorded native cross-unit Ki. This is a **contact control**,
not a developed-group membership-exchange result.

There is an all-finite support argument for this restricted extension:

1. A seed contact consumes the whole front of each involved unit. No disjoint
   event can change either seed's type, carrier or budget.
2. A disjoint event leaves the contact's input owners and their comparability
   unchanged. Preparing or forking a unit containing a contact input would
   consume that input and is therefore not disjoint.
3. Contact outputs are still single-carrier seeds. Their subsequent native S
   prepares the same valid co-owned interface 9, without resetting the state.
4. Old exchange-unit squares remain inherited. Disjoint seed contacts and
   preparations have commuting routing and matching retained-record maps.
   A previously forbidden contact on unchanged inputs cannot become eligible
   through a disjoint event.

This establishes support/shape compatibility, not normalized event rates.
The explicit controls include two disjoint contacts, a contact against remote
preparation, actual post-contact state, and each initial seed preparation.

The full native-map comparison covers 13,122 input columns and 65,610 output
entries. New actions are given unit coefficients solely for this map-shape
comparison. Those rows are **not** presented as normalized instruments.

## 4. A normalized contact pool still fails

Consider a definite scheduling proposal, not the general rate problem.
When k>0 seed contacts are available, use:

```text
(1-lambda) times the complete old global instrument
plus lambda/k times each unfiltered seed contact.
```

When k=0, use the old instrument alone. This is normalized for 0<=lambda<=1:
the old instrument has total effect I and every unfiltered contact has
effect I. It retains all old probabilities up to a common scale when k>0.

At the actual four-seed boundary, take contact a and disjoint preparation
c. The number of available contacts is initially 4, after a it is 1, and
after c it is 2. The remote seed's preparation budget is 1/4 in both paths.
The scalar products multiplying the same native composite map are:

```text
a then c: lambda*(1-lambda)/16
c then a: lambda*(1-lambda)/8.
```

The ratio is exactly two for every 0<lambda<1. No tuning within this family
repairs the discrepancy. Lambda=0 removes contact; lambda=1 gives zero old
preparation weight at this boundary and is outside the requested positive
joint regime. Those endpoints are not claimed to solve a broader problem.

The failure is a state-dependent normalization of the opportunity list, not
a failure of the native contact maps. The explicit map control above confirms
that both orders have matching retained-record quantum maps before these
unequal scalar factors are attached. Other globally consistent schedules
remain open.

## 5. Verification and scope

[Executable verifier](support_cross_unit_exchange_gate.py) and
[saved output](support_cross_unit_exchange_gate.json).

The completed diagnostic run has:

| Test | Fixtures audited | Cross edges inspected | Relevant disjoint squares | Outcome |
| --- | ---: | ---: | ---: | --- |
| Unrestricted developed-unit swaps | 56 | 175 | 2,168 | Leaves certified domain |
| Certified-successor swaps | 125 | 585 | 10,345 | One-sided-positive square |
| Whole-front seed contact control | 6 | 13 | 251 | Support/shape controls pass |

The counterexample search includes native cross contacts absent initially
but potentially enabled in the other order; testing only pairs initially in
support would have missed the stronger internal-event witness. Future forks
are omitted only from search expansion, not from the rows or comparisons.
Search deduplication is not used as proof of full closure. Concrete failures
are replayed without it, and the general seed-control claim uses the argument
in section 3 rather than a finite-depth extrapolation.

Source hashes for the completed baseline are verified. Its exact positive
root certificate is inherited from the preceding completed run, not freshly
reproved here. No old certified source is changed and no optimizer is run.

| Premortem check | Status | Note |
| --- | --- | --- |
| Analytical test first | CLEAN | Test support before rates; derive pool failure symbolically |
| Observable well-defined | CLEAN | Native cross-unit contact distinguished from developed-group exchange |
| Smuggled assumptions | CLEAN | Swap routing, successor filter and contact pool explicitly supplied |
| Physical versus algorithmic | FLAG: candidates stopped | Domain filtering and pool normalization violate the event-order contract |
| Effect size | CLEAN | Zero versus positive, and exact factor two, not statistical significance |
| Simplest alternative | CLEAN | Existing menus/scheduling restrictions explain the failures; no QG interpretation |
| Falsifiability | CLEAN | Full-history replay, reverse-path checks and native-map controls supplied |

The premortem stops acceptance and fitting of the failed candidates. The
documentation skill keeps the surviving support-level control separate from
a normalized law. This round neither overturns the baseline nor establishes
a geometry, Bell-causality, continuum or literature-novelty claim.

Reproduce with existing dependencies, without -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_cross_unit_exchange_gate.py
```
