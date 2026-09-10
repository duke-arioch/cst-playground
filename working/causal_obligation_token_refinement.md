# Explicit causal ownership of the one-shot obligation

Date: 2026-09-09. Conditional resource-grammar extension; runnable baseline unchanged.

## Result

The [prepared family-contact law](family_contact_obligation_and_fair_preparation.md)
has an exact representation with one explicitly owned, consumable obligation
token. Contact consumes two physical carriers and this token. Splits and
the original preparation decisions do not consume, move or copy the token.

After removing the added resource annotations, the representation recovers
the previous native event probabilities, charge maps and complete continuation.
Its almost-sure preparation/contact guarantees are therefore unchanged.
No nonparticipating carrier needs a remote annotation rewrite at discharge.

This is an extension, not an embedding in the unchanged binary native menu.
The token is a new neutral resource type with a supplied boundary owner.
It makes shared dependence explicit, but does not establish spatial location,
transport, finite propagation speed or autonomous obligation creation.

## 1. A necessary distinction: weights versus next-event probabilities

The previous law gives the remaining original pair C combined next-decision
coefficient 1/2 initially and (1+p)/2 after A decides. A change in this
normalized coefficient alone is not evidence that C's underlying candidate
weight needs information from A's event: the total weight of all available
events can change.

Define two supplied constants, for 0<p<1:

    kappa = (1-p)/(1+p),
    rho   = p/(1+p).

Give each original pair raw combined decision weight 1/2. Once a family has
decided, its carrier of nominal budget m receives raw split weight kappa*m.
Its splits halve that raw weight. A carrier also carries a family certificate
and its fraction s of that family's original budget. Decisions produce shares
1 or 1/2 for F or Ki; subsequent splits halve the share.

The unique boundary token supplies reserve rho. A candidate contact uses only
its two ready input certificates and the token:

    raw combined contact weight = rho * s_A * s_C.

Ki and F again receive the 2:1 scalar split of each combined weight, with
their unchanged active quantum effects. Only ready carriers from opposite
certified families can contact. No rule needs to update a central list of
all descendants to calculate this candidate's raw weight.

The total raw effect is ZI, where:

| Phase | Total raw weight Z |
| --- | ---: |
| Both original pairs undecided | 1 |
| Exactly one decided | (1+kappa)/2 = 1/(1+p) |
| Both decided, token present | kappa+rho = 1/(1+p) |
| Token consumed | 1/(1+p) |

The armed contact total uses sum(s_A)=sum(s_C)=1, preserved by every split.
The last equality uses the local reserve-transfer rule below. Dividing by Z
gives the previous normalized instrument exactly.

At p=1/2, C's raw combined weight remains 1/2 before and after A decides,
while its next-event coefficient changes from 1/2 to 3/4. C's own annotations
are untouched. This factorization is a supplied representation of the event
law, not a derivation of physical rates or clocks. Enumeration of available
events and normalization are still global operations in this verifier.

## 2. Ownership, single use and local updates

Supply one token Omega anchored to boundary event 0, the common ancestor of
the prepared carriers. A token's presence is a classical resource-sector
label. Its quantum payload in the present or spent sector is one-dimensional
and has trivial charge. Presence and absence are not being encoded as two
distinguishable vectors in a one-dimensional Hilbert space.

The extended resource supports are:

    split:                {physical input carrier},
    original decision:    {its two physical input carriers},
    cross-contact:        {physical carrier i, physical carrier j, Omega}.

A split replaces its input by two children with half its raw weight and
family share. An original decision produces the appropriate ready-family
carriers. Both leave the token at its supplied owner, untouched.

Contact atomically consumes Omega and its two physical inputs. Record the
native contact event as the token's consumer. Give the contact outputs total
raw split weight

    r_i + r_j + rho,

equally divided for Ki, or all assigned to F's one output. These outputs no
longer carry a ready-family permission for this obligation. Every other
carrier retains its complete annotations without modification. Its split
weight stays r, and any existing family certificate can remain as historical
information; it cannot enable contact without the consumed token.

Thus the post-contact global rebudgeting in the previous representation is
unnecessary here. Projecting the unchanged raw weights back to normalized
ordinary budgets yields exactly that old rebudgeting:

    remote normalized budget = r/Z = (1-p)m,
    contact output total      = (r_i+r_j+rho)/Z
                              = (1-p)(m_i+m_j)+p.

There is one reserve, not one copy per carrier. Two candidate contacts on
disjoint physical pairs share Omega, so they overlap in the extended resource
description. One firing makes the other unavailable by consuming a shared
input, rather than by rewriting the other pair's fields.

## 3. What happens to the causal graph

The token remains at owner 0 until consumption; splits do not relocate it
to the newest event. Add a typed resource incidence from owner 0 to the
contact that consumes it. In the tested history F_A, F_C, cross-Ki, that
incidence is (0,7,Omega), with the existing event numbering.

Owner 0 is already an ancestor of the physical contact inputs. Therefore
adding this incidence creates no new relation in the transitive causal
partial order. It is an explicit resource-use edge, generally not a new
Hasse edge. The old native charge graph and the new typed resource incidence
must not be conflated.

The original preparation decisions remain causally incomparable. In
particular, they do not both consume and reissue a common latest-owner token.
Doing that would add A<C in one execution and C<A in the other, changing
their marked causal histories even if scalar probability products matched.

This is causal ownership in the limited sense of provenance and unique
consumption. It does not place Omega at a spatial point or explain how
arbitrary descendant pairs gain physical access to it. The contact rule
still permits any certified incomparable pair to use this supplied resource.

## 4. Exact projection and all-length consistency

Before consumption, recover the prior scheduling data by assigning each
ready carrier nominal budget m=r/kappa, retaining its family certificate,
and reading undecided pairs from their unchanged input types. After
consumption, recover ordinary singleton budgets by dividing raw weights by
their sum. Forget the token record and the extra carrier annotations.

On the declared reachable boundary class, each supported event then has:

- the same native action and normalized scalar coefficient;
- the same projected successor state and scheduling continuation;
- the same native charge map and old records.

These identities are preserved by decisions, splits and consumption. They
prove equality for every finite native history by induction. The previous
all-length participation and contact guarantees carry over, including

    E[event steps through contact] = 1 + 2/(1+p) + 1/p,

which is 13/3 at p=1/2. No new interpretation of event count as physical time
is introduced. The p=0 test is a no-contact normalization control only.

Disjoint extended-resource events preserve one another's raw candidate
weights. Their port updates commute, and their token-consumption owner
records agree after swapping the two independent birth labels. The common
normalizers reproduce the prior probability comparisons. Competing contacts
are now explicitly shared-resource conflicts; both two-contact histories
remain zero in the projection. This reclassification is declared, not used
to erase a previously nonzero failed comparison.

For each native contact map K, the added token operation has the form

    K tensor (|spent> <present|),

between the specified one-dimensional resource sectors. It carries no new
charge dependence. Removing the deterministic consumption record recovers
the old map on its native input and archive. This statement concerns the
supplied classical resource sector and recorded event histories; no new law
for coherent superpositions of differently prepared obligation sectors is
claimed.

## 5. Three preservation failures to avoid

**Treating Omega as an ordinary third charged input.** The existing native
menu has unary and binary operations, not a Ki/F operation on three charged
carriers. A physical extra charge input would also change the map's domain
and charge-record contract. A neutral typed permission with trivial quantum
payload is a new grammar ingredient, not a free consequence of Ki/F.

**Copying the permission into independent local authorizations.** Consuming
one independent copy leaves the other available, allowing two committed
contacts where the old law permits only one. This rejects independent copies,
not every possible correlated or communicating distributed implementation.
Those would require another explicit shared-state or coordination model.

**Passing the token through every preparation decision.** This serializes
the decisions and changes their causal histories. The accepted refinement
avoids that by keeping the token at its boundary owner until contact. A
protocol that deliberately introduces communication or serialization may be
worth studying, but would not preserve this native event-history law exactly.

## 6. Verification and interpretation gate

[Verifier](support_causal_obligation_token.py) and
[certificate](support_causal_obligation_token.json).

Fourteen checks pass. There are 165 fixtures with 1,028 projected event edges,
1,932 positive full-resource order comparisons and 656 reclassified shared-
token conflicts. All 428 checked token-consumption transitions leave every
nonparticipating carrier's full annotation unchanged. These fixture counts
are regression coverage, not an exhaustive all-length enumeration.

The token-factor check covers 162 native contact input columns and retains
the existing local charge/record audit. The prior family-law certificate and
its source hashes are preserved; its full quantum comparison census is not
rerun or claimed as new work. The neutral F_A, F_C, cross-Ki history still
has probability 5/1152, with the additional consumption incidence (0,7,Omega).

Run from the repository root without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_causal_obligation_token.py
```

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | Raw-weight factorization and grammar/serialization tests precede the regression census |
| 2. Defined observable | CLEAN | Projection equality, single consumption and explicit causal incidence are distinct claims |
| 3. Declared assumptions | CLEAN for the extension | New resource type, owner, certificates and constants are supplied, not native deductions |
| 4. Physical versus algorithmic locality | FLAG for a physical-locality claim | Input-local raw weights do not establish transport locality, no-signalling or local next-event normalization |
| 5. Effect size | CLEAN | Native probabilities and maps agree exactly; no small-error approximation is used |
| 6. Simplest explanation | FLAG for autonomous interpretation | One supplied linear permission explains exclusion; the model has not generated it |
| 7. Falsifiability | CLEAN | A changed projected row/future, duplicate consumption or extra preparation order would refute the corresponding preservation claim |

The premortem stops promotion to derived physical locality or to a construction
inside the unchanged native grammar. The positive claim is the exact typed-
resource refinement. The documentation skill keeps that claim beside its
three negative controls and stated projection. No runnable baseline is changed.

## 7. Next question

The distinction in the conceptual picture is now concrete: the unresolved
question can have a persistent provenance record, while an answering event
consumes the associated permission. Its descendants need not each own an
independent copy of the question.

What remains unprovided is access to that shared permission. The next gate
is whether explicit local custody and communication can implement it, and
which exact native history probabilities would have to change if they cannot.
That is a transport/protocol question, not something solved merely by giving
the token a causal owner. Autonomous creation and renewal of obligations
remain separate subsequent questions.
