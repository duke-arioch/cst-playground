# Stable occupancy and the causal-readiness gap

## Result

The leaner registry removes the previous permanent contact obstruction:
permission custody can advance without renewing site occupancy, and a local
staying split can restore native Ki/F eligibility after an arrival. Explicit
read/write dependencies also account for wait/arrival conflicts while allowing
readers to share a registry version.

This is not yet a complete encounter law. The first candidate leaves missing
probability while colocated holders are causally comparable. A second candidate
fills that gap with waits, but its readiness guard introduces an undeclared
dependency: one supposedly independent event order has scalar weight 1/64 and
the reverse is forbidden. Neither candidate is adopted.

The new distinction is between **authorization**, **occupancy**, and **causal
readiness**. Two complementary permissions can authorize an encounter and be
present at the same supplied site without their current owners satisfying the
native contact rule. These are formal conditions, not mechanical pressure or
a derived spatial geometry.

## Construction and assumptions

This gate starts at the prepared terminal boundary used in the
[exclusive registry test](versioned_site_registry_and_contact_obstruction.md):
four carriers A, B, C, D, each with budget 1/4; distinct incomparable owners
1, 2, 3, 4 above boundary owner 0; permission holders A and C at opposite
sites. The two site labels and split routing are supplied. S0 stays at its
parent's site, S1 goes to the other site, and a marked split routes its unique
permission to either child with equal classical weight. This routing does not
replace the native coherent charge-splitting map.

Each site cell now stores only its writer event and the set of stable
permission identities present there. It does not store the current holder's
name or physical owner version. Custody is tracked separately. A reader
frontier records completed reads of the current cell version.

The access rules are:

| Event | Occupancy access | Causal consequences |
| --- | --- | --- |
| Unmarked split or marked staying split | None | Native input ancestry only |
| Marked crossing split | Write both sites | Depends on both current writers and their reader frontiers |
| Guarded holder T wait | Read own site | Depends on current writer; records a reader completion |
| Legal contact | Write occupied site | Depends on its writer and reader frontier; consumes both permissions |

A read leaves the cell version unchanged. Two reads can share a version
without depending on each other. A subsequent write must incorporate both
reader completions. Its old event instance is stale after a new read, even
when the cell's writer has not changed: the write must be rebound to the
updated frontier. A write resets the frontier for the new version, but does
not erase any event or ancestry from the log.

Independence requires disjoint carrier and permission inputs, and no
write/read or write/write conflict. Read/read sharing is allowed. All registry
dependencies enter the same full causal order used for native eligibility;
none are discarded to obtain a positive result. This is a supplied abstract
coordination protocol, not an implementation of physical message transport.

## The gap candidate

Let p be the reserved contact activity, with 0 < p < 1, and let m denote a
carrier's budget. While permissions remain active, unmarked S has coefficient
(1-p)m. Each marked S routing branch has coefficient (1-p)m/2. Thus all
splits together contribute (1-p)I to the row effect.

When holders are separated, each holder has a T wait of coefficient p/2.
When colocated holders have incomparable owners, Ki and F receive coefficients
2p/3 and p/3. Their existing charge profiles satisfy the weighted identity
needed to contribute pI. When colocated owners are comparable, neither these
contacts nor the separated-only waits are offered. The row is then (1-p)I,
with deficit pI. This is an incomplete subinstrument, not a normalized
stochastic process.

The important positive witness at p = 1/2 is:

1. C splits and its permission follows S1(C) into A's site. The arrival is
   event 5 and depends on A's site writer, owner 1. The holders are now
   comparable, A1 < C5, and the row effect is I/2.
2. A splits and its permission follows the staying child S0(A). Event 6 has
   no registry access. Its owner and C5 are incomparable. Occupancy cells and
   reader frontiers are unchanged, but native Ki/F is now legal and the row
   effect is I.
3. Ki consumes both complementary permissions and clears occupied permission
   identities. The existing reserve-release budget update leaves an ordinary
   normalized split row afterward.

The product of scalar coefficients on this path is
(1/16)(1/16)(1/3) = 1/768. This is **not an unconditional history probability**:
the intervening row is deficient, and quantum record/profile factors are
separate. It demonstrates legal contact reachability, not almost-sure contact
or a finite expected completion time.

## The normalized fill candidate fails

The negative control offers the two p/2 waits whenever contact is not ready,
including when holders are colocated but comparable. This restores row
normalization, but changes the guard from occupancy alone to causal readiness.

At the first arrival above, consider T on the later holder S1(C), and the
staying split of A. The T event reads occupancy; the split accesses no
registry. They have disjoint native and permission inputs and are independent
under the declared resource support.

T followed by the staying split is allowed, with coefficient product
(1/4)(1/16) = 1/64. The staying split first restores incomparable owners, so
the T wait is no longer offered: the reverse order has weight zero. This is
a support failure, not a small numerical normalization error. The wait's
causal-readiness guard depends on something outside its declared read set.

Two colocated waits do provide a positive read/read control: both can read
the same version, with both completions retained in the frontier. That local
success does not rescue the fill candidate's other failed comparisons.

## Executable evidence and limits

Run from the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_stable_occupancy_readiness_gate.py
```

The [script](support_stable_occupancy_readiness_gate.py) writes the
[diagnostic certificate](support_stable_occupancy_readiness_gate.json).
All 15 diagnostic assertions pass, including assertions that the proposed
completions fail. This is not a certificate accepting either law.

The finite census uses p = 1/3, 1/2, 3/4 and examines the initial boundary
and three successor levels:

| Candidate | Rows | Deficient rows | Edges | Positive independent squares | Support failures |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gap | 2,013 | 516 | 19,662 | 72,189 | 0 |
| Fill | 2,241 | 0 | 22,914 | 85,023 | 948 |

The square checks compare exact rational coefficients and complete decorated
successor states up to exchange of the two event labels. They are finite
regressions, not an all-depth proof. Native S/T/Ki/F charge and record maps
remain unchanged, and their existing local audit is rerun; this gate does
not claim a new exhaustive quantum-column census. The certificate records
SHA-256 hashes of this script, the previous registry script and certificate,
and the native assembly source. The previous certificate's source hashes are
also checked before the new audit proceeds.

## Premortem

| Check | Status | Finding |
| --- | --- | --- |
| Analytical obstruction before promotion | FLAG | Missing pI at the first comparable meeting; explicit positive/zero fill witness |
| Observable and criterion | CLEAN | Row effect, legal contact, support persistence, and decorated two-order equality are distinct checks |
| Assumptions exposed | CLEAN | Two sites, routing, supplied permissions, and reader-frontier coordination are declared |
| Algorithm versus physical interpretation | CLEAN | Registry protocol and layout are not derived geometry or transport |
| Magnitude and limiting claims | FLAG | Exact 1/64 versus zero; no liveness probability or mean is inferred from a positive path |
| Simpler explanation | CLEAN | The remaining failure is an undeclared causal-readiness dependency, not failure of permission conservation |
| Falsifiability | CLEAN | Completion must fill every row and preserve all genuinely independent comparisons with truthful support |

## Next bounded gate

Construct or rule out a completion for the **colocated-but-comparable
interval**, with causal readiness represented explicitly in the resource
support. Check first whether adding that support itself orders the owners
and recreates the contact obstruction. A successful candidate must supply
the missing activity without ignoring causal edges, silently changing native
Ki/F eligibility, or merely renormalizing an incomplete row.

Only after normalization and independent-order consistency pass should the
candidate be tested for eventual contact. Occupancy-only fields cannot certify
a guard that also consults causal readiness. No reusable semaphore, permission
renewal, earlier preparation graft, or adoption into the runnable baseline is
established here.
