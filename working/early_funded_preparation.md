# Early-funded preparation with immutable completion certificates

## Result

A revised source-to-contact law passes the bounded end-to-end consistency
gate. Each family receives recovery funding at its own source decision, so
the final source no longer increases another holder's split activity. An
immutable preparation certificate makes the wait-enabling dependency explicit.

At r=c=1/4, the formerly failing source/staying-split comparison now has
coefficient **5/128 in both orders**. The finite regression checks 6,675 rows
and 172,959 independent-order squares, including movement while a source is
pending. The law has complete rows and an analytical finite-mean completion
bound from the original supplied source boundary:

`E[events through contact] <= 1 + 2/(1+c) + 48/(c r^2)`.

At the illustrative allocation this is 15,373/5 = **3,074.6 events**. This is
a conservative upper bound on a mean, not a deadline or a simulated average.

This is a new preparation/protocol, not an exact native-history refinement
of the old preparation. The source kind/charge-record marginals described
below are preserved, while event timing, custody posteriors, and some causal
histories change. No runnable-baseline adoption is performed here.

## State, funding and phase rules

The original supplied boundary remains two native source pairs (A0,A1) and
(C0,C1), each with total nominal budget 1/2. Their unique complementary
permissions begin at A0 and C0, and the two family sites are supplied as 0
and 1. Pending source carriers do not split or wait. Their native input
owners stay unchanged until their source decision, so their own Ki/F remains
legal even if another family moves nearby.

Use r > 0, c > 0, r+c < 1 and b=1-r-c. A source Ki produces two budget-1/4
outputs and routes its permission uniformly to one; F produces a single
budget-1/2 output with that permission. Both retain their real native source
owner and charge records. No fresh independent-owner reset is used.

From its own source decision onward, a prepared family's ordinary splits
have coefficient b m; each routed holder split has coefficient b m/2+r/4.
Thus that family has total split activity

`h = b/2+r/2 = (1-c)/2`,

regardless of source outcome, descendant count, current holder, or movement.
Recovery funding is not delayed until the other source finishes.

| Phase | Offered events and total scalar activity |
| --- | --- |
| Both sources pending | Each source pair has combined coefficient 1/2 |
| One source pending | Prepared-family splits total h; remaining source totals u=(1+c)/2 |
| Both prepared | Funded encounter splits total b+r; waits or legal contact total c |
| Contact consumed | Ordinary splitting with the full reserve released locally |

Within each source decision the Ki/F scalar split remains 2:1. Those
coefficients multiply the existing charge-dependent profiles; they are not
being identified with charge-independent Born probabilities.

Since h+u=1, every preparation row is complete. The inherited weighted Ki/F
effect identity makes each combined source coefficient scalar times I.
Terminal and post-contact rows are complete by the
[funded encounter rule](obligation_funded_recovery.md). Pending source activity
does not depend on the evolving prepared-family partition.

## Why preparation certificates are needed

Early funding alone removes the late top-up but leaves another phase guard:
a prepared holder's T wait is offered only after the other family prepares.
A separated wait that reads only its own site/custody would not declare that
dependency on the other source.

At r=c=1/4, after A's first F, the last source F has coefficient 5/24 and
the newly enabled A wait has coefficient 1/8. Source-then-wait has coefficient
5/192; wait-then-source is forbidden. Omitting a completion dependency would
misclassify this as a positive/zero independent comparison.

The revised law gives each family an immutable preparation certificate,
initially absent, written by its own source event. Every T wait reads the
other family's certificate, including separated waits. The certificate's
source owner is included in the wait's full causal past. A source write and
the wait that needs it now have explicit write/read dependence. This is
creation-before-use, not a relabelling of the failed comparison.

The certificate is distinct from current custody. Ordinary splits and waits
do not renew it, and contact does not erase it. It records that the source
decision happened, not where the permission currently lives. Because it is
never rewritten after creation, readers do not require a frontier for a
future certificate writer. The existing mutable custody and occupancy
records still use their full reader-frontier rules.

Certificate reads may add ancestry not present in the previous terminal
fixture. Those edges are retained; this is not an exact native-causal-history
projection onto the earlier encounter. The activity formulas and local native
maps are inherited, while eligibility is evaluated on the actual augmented
causal order.

## Movement near a pending source

A marked crossing split writes both site cells. A source decision writes
its own site's occupancy record and its own custody record, alongside its
new certificate. Thus a crossing and the remaining source genuinely conflict
on the destination site.

If the crossing happens first, the old source event instance is stale. The
source must be rebound to the new site writer/frontier, and its resulting
causal past includes that arrival. Its original native input owners have
not changed, so native Ki/F is still legal. The code checks both the stale
instance and the rebound source, retaining the new causal edge.

No boundary adapter relocates carriers after a split. Unmarked carrier sites
and marked routes are carried through the actual updates. Movement can order
source-related events that were unrelated in the old nonspatial family law;
that difference is an explicit property of this new protocol.

## Repaired order comparisons and normalization coordinates

After A's source F, its staying holder split has coefficient 3/16 both before
and after C's source. The C source F has coefficient 5/24 in either position.
Their disjoint source/staying-split square is therefore

`(5/24)(3/16) = (3/16)(5/24) = 5/128`.

The two original source decisions also retain equal two-order products:
their combined coefficients are 1/2 for the first and u for the second,
independently of which family acts first. The route factors multiply, and
their initial site/custody/certificate writes are disjoint.

A useful raw-weight representation keeps each pending source pair's combined
weight fixed at 1/2. Set z=1/(1+c). Once a family prepares, give its ordinary
carrier raw activity z b m and its permission raw recovery allowance z r/2.
The usable encounter reserve after both prepare is z c. The total available
raw effect is I at the root and z I after the first source, since

`1/2 + z(1-c)/2 = z`.

It stays z I through the encounter and reserve release. This explains why a
source's normalized coefficient can change from 1/2 to u without a change
to that pending pair's raw candidate weight. The root source/source square
has denominator product 1 times z in both orders. There is no new physical
clock implied by these raw weights.

The finite checker compares complete resulting state data and exact scalar
products. A full all-depth record proof for the extended preparation law,
including the choice of intrinsic raw-weight records rather than normalized
scheduler diagnostics, remains the next gate.

## What is preserved, and what changes

The original source Ki/F maps and their native input-charge records are
unchanged. After the first source, summing all waiting lengths gives

`u * sum(k>=0) h^k = u/(1-h) = 1`.

Each summed waiting step is a trace-preserving channel on the already
prepared family and its extra records after division by h. It does not act
on the other source's charged input carriers. Neutral occupancy dependencies
do not introduce an additional charged input into that source map. Tracing
out the evolved live carriers and the new waiting/routing records therefore
leaves the original source archives unchanged. The two disjoint source maps
commute on their charged factors.

Consequently the joint marginal of original source kinds and native charge
records, indexed by source family rather than scheduler birth index, agrees
with the old preparation after summing all intervening activity. This claim
does not include the new certificates, causal ancestry records, event counts,
or the full post-preparation live state. It assumes no postselection on later
outcomes. Later trace-preserving evolution cannot bias these stored marginals.

At r=c=1/4, the remaining source coefficient is now 5/8 rather than 3/4 under
the previous p_old=1/2 preparation. Event-word probabilities and custody
posteriors differ as diagnosed in the
[interface report](preparation_encounter_interface.md). Matching the old
aggregate hazard by retuning p_old=c still does not recover its full native
continuation. The present law does not claim such equivalence.

## Almost-sure preparation and contact

The first event is a source decision. Thereafter the remaining source has
constant combined hazard u=(1+c)/2. Pending native inputs remain legal under
all allowed movements, so this is a geometric completion argument, not an
assumed fairness rule. Preparation finishes almost surely with

`E[events through second source] = 1+1/u = 1+2/(1+c)`.

Afterward the fixed recovery allowance is still present at every active
cut. The existing two-split recovery construction reads no preparation
certificates: if separated, A crosses and C stays; if colocated, both stay.
These two new owners are incomparable because the first split does not read
the second holder's custody and the second staying split does not read
occupancy. Earlier certificate edges are included in their old pasts and do
not create an edge between the two new split events. Legal contact then has
combined coefficient c.

Thus the previous uniform bound epsilon=c r^2/16 still applies after the
second source, giving expected additional count at most 48/(c r^2). Adding
the preparation expectation gives the bound stated at the top. The argument
counts native events, not physical time. It concerns the normalized sampler,
not an adversarial scheduler choosing never to complete a source.

## Verification and limitations

Run from the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_early_funded_preparation.py
```

The [script](support_early_funded_preparation.py) writes the
[certificate](support_early_funded_preparation.json). Fifteen checks pass.
The finite regression covers the root and four successor levels at three
allocations: (r,c)=(1/4,1/4), (1/2,1/4), and (1/8,1/2).

| Check coverage | Count |
| --- | ---: |
| Normalized rows | 6,675 |
| Successor edges | 59,400 |
| Independent-order squares | 172,959 |
| Source/source squares | 27 |
| Source/split squares | 15,066 |
| Source/movement conflicts | 3,330 |
| Post-preparation recovery probes | 5,562 |
| Native source-pair quantum input columns | 19,683 |

The quantum check exhausts Ki/Ki, Ki/F, and F/F on the four original charge
inputs, retaining both source record blocks and the fixed positive-root
amplitude convention. The existing native map audit is rerun. These checks
support the implementation and local quantum identities; they are not a new
all-depth full-record certificate for the revised process. Normalization and
finite-mean completion are supported by the separate analytical identities
above. Earlier certified sources are preserved by hashes.

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | The split/source repair and missing-certificate negative control precede the census |
| 2. Defined observable | CLEAN | Source archive marginals, native words, causal histories and event-count means are distinct |
| 3. Explicit assumptions | CLEAN | Early funding, source pairs, sites, permissions and immutable certificates are supplied |
| 4. Physical versus artifact | CLEAN | Certificate and movement edges are retained rather than erased to recover an old graph |
| 5. Magnitude | CLEAN | Equal 5/128 coefficients and the conservative 3,074.6 mean bound are exact |
| 6. Simplest explanation | CLEAN | Local funding plus evidence of preparation accounts for the repaired interface |
| 7. Falsifiability | CLEAN | A deficient row, unequal independent square or failed recovery path would reject the candidate |

The premortem required the extra certificate dependency; the documentation
separates this protocol change from the preserved source marginals. The next
gate is the extended all-depth record argument for source creation,
certificate reads, movement and terminal events together. No autonomous
permission birth, repeated obligation network, physical geometry or runnable
baseline adoption is established here.
