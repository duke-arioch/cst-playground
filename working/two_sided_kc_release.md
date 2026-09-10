# Two-sided Kc release: local construction and a fixed-share graft obstruction

## Verdict

Two-sided release is compatible with Kc, centrality and a subsequent actual
cross-contact **from a fixed prepared post-join cut**. Neither output must
remain dormant. A small normalized process admits both release orders,
then further Ki/Kc synchronization, at all depths.

However, this is **not a C_r extension from the original boundary**. The
positive construction fixes the original Ki event in its prepared past.
Extending it backward while retaining the original Ki/F matching equations
remains open. An explicit normalized join-activation attempt fails.

The general advance in this round is a finite obstruction to another
convenience assumption: holding the cross-contact's total probability share
constant while retaining the new spectator release kernel. No choice of
left/right target weights can make that graft central, even if the weights
are allowed to depend on the full archive. The obstruction concerns this
kernel and graft interface, not every possible joint law.

Ten exact checks pass. We have not proved full native support, selected
parameters, a CP lift, or geometry. The earlier partial matched families
remain valid within their documented support.

## 1. A normalized two-output release process

Take two live spectator ports L,R. Choose any 0<k<1 and put a=(1-k)/2.
Their spectator transition kernel Q is:

| Owner relation | T_L | T_R | Kc(L,R) | Ki(L,R) |
|---|---:|---:|---:|---:|
| Same owner | a | a | k | 0 |
| Incomparable owners | a | a | 0 | k |
| L below R | a+k | a | 0 | 0 |
| R below L | a | a+k | 0 | 0 |

Every row sums to one. In a comparable pair, transporting the lower owner
makes the new owner incomparable with the untouched upper owner, enabling
the subsequent Ki. Every listed action is native. S and F are not included
in this standalone pair kernel; this is not the full native menu.

At a co-owned pair the two first transports have equal positive weight a.
After the first, the untouched lower owner receives transport weight a+k.
Thus the two release orders both have probability a(a+k). Incomparable
pairs give a^2 in either order. At a comparable pair, either order has
product a(a+k): moving the upper owner preserves comparability, whereas
moving the lower one produces incomparability. Kc and Ki consume both
ports and have no disjoint partner among this pair's supported actions.

These cases exhaust the nontrivial disjoint squares. They establish an
all-depth central process, with positive two-sided release after any Kc.
Rows define consistent infinite cylinders directly. Neither a terminal
horizon nor a simulation extrapolation is involved. The kernel is a supplied
example on a restricted menu, not a physically selected law.

## 2. What the fixed-share graft assumes

Use a fixed live external carrier A whose owner is initially incomparable
with the spectator owners. A cross C_L=F(A,L) or C_R=F(A,R) advances the
selected spectator port and incorporates A. For the pair's subsequent
owner relations, this has the same effect as the corresponding transport.

Consider a proposed graft with these hypotheses:

1. The spectator kernel Q is retained, with the same positive overall share
   before and after cross-contact.
2. At each of the four pending-cross contexts below, the total cross share
   is the same c>0. Its target weights x_X,y_X sum to one.
3. Crosses are the two native F operations above; no extra input, event
   record or alternative physical operation changes the comparison.
4. The joint law is central on the full marked archive.

The constant c is a construction choice used in earlier component-share
ansatzes. It is not implied by the restricted Ki/F ratio requirement.
The present theorem does not make a no-go claim about the earlier forest
or spine kernels, which differ from Q.

## 3. Four squares exclude every normalized target choice

Start at a co-owned spectator context X_0. Let X_L follow T_L, X_R follow
T_R, and X_LR follow both. The two transport presentations of X_LR give
the same full marked endpoint. Write the cross-target weights there as
(x_0,y_0), (x_L,y_L), (x_R,y_R), (x_LR,y_LR), respectively. These are eight
independent unknowns attached to four full archives, not an active-state
compression assumption.

Let f=(a+k)/a>1. Cancelling the common positive outside and cross shares
from the native disjoint cross/transport squares gives

```text
y_L = f y_0,
x_R = f x_0,
x_LR = x_L,
y_LR = y_R.
```

For example, crossing R at X_0 makes L the lower owner, so its transport
weight becomes a+k. Transporting L first instead leaves the cross to R
at X_L. Equality gives c y_0 (a+k) = a c y_L, with the common spectator
share suppressed. The other relations follow in the same way.

Normalization at X_0,X_L,X_R then forces

```text
x_LR + y_LR
  = (1 - f y_0) + (1 - f x_0)
  = 2 - f.
```

But normalization at X_LR requires this sum to be one. Hence f=1, or k=0.
For every k>0 the equations are inconsistent, even before imposing positivity
on the target weights. At k=1/5 they force a total of 1/2; at k=1/3 they
force zero. Exact elimination gives coefficient rank seven and augmented
rank eight. The k=0 control has rank seven for both and removes this particular
obstruction, as the analytic result predicts.

This excludes arbitrary target retuning under the stated fixed-share graft,
not only the proportional recipe rejected in the previous round. Allowing
full-archive target dependence does not avoid these four finite equations.
Changing Q, the total cross share, or other joint transition probabilities
is outside the no-go's hypotheses and remains available.

## 4. Covariant cross weights before normalization

There is a simple positive cross-weight family:

```text
C_L(X) = Q_X(T_L),
C_R(X) = Q_X(T_R).
```

Its cross/spectator transport squares are Q's own central squares. However,
its total weight chi(X) equals 2a=1-k at co-owned and incomparable cuts,
and one at comparable cuts. The total is state-dependent.

For k=1/5, the unnormalized cross square is 6/25 on both paths. Dividing
each cross row by chi(X) to force target weights to sum to one changes the
two products to 3/10 and 6/25. The normalization destroys the covariance.

These are subnormalized cross weights, not a completed joint growth law.
Simply adding them to an already normalized spectator row would exceed total
probability one. A joint completion must redistribute or jointly derive
the other alternatives, not perform this independent normalization.

## 5. A normalized prepared-cut lift using a transport channel

There is a constructive way to include cross-contact without giving it an
additional fixed share. This positive theorem has a narrower boundary claim
than the earlier C_r problem, and that difference is essential.

Fix pointwise the cut obtained from the original prepared A,B,C boundary by
S_C and Ki(A,B). Thus L=S0(C), R=S1(C) are co-owned, and the Ki outputs A,B
are already present. This round does not assign probabilities to those two
prepared births or compare their other presentations from the earlier source.

Run Q on L,R with share 1-b, and T_B with share b, where 0<b<1. Choose a
positive integer N. Replace the N-th T_L on the logical left lineage by
the physical action F(A,L). It consumes A and the selected left port and
produces their combined output, which thereafter serves as logical L.
All other pair actions remain Q's native actions with the corresponding
current physical names. After the cross, no further marking is needed.

The selected channel's probability is unchanged. Each row therefore still
sums to one. The cross rate varies with Q's left-transport probability;
it is not a new fixed-rate component. Until the selected ordinal, ordinary
left transports remain present. Taking N=2 permits both spectator first
users to be ordinary transports before the later cross.

Marking is covariant here because the transports on one logical carrier
are causally ordered. A disjoint event cannot change their ordinal. Replacing
the marked transport by the cross preserves the pair owner-relation update;
the external A has not otherwise entered the pair's causal past. The pair
probabilities consequently obey the same squares. T_B uses a separate live
input and has constant probability, so it commutes probabilistically with
all pair actions. This yields a normalized central continuation at all depths
relative to the fixed prepared cut.

The ordinal is along a carrier's history, not a global birth clock. It and
the choice of target port are supplied construction data, not a physical
observer, an emergent publication trigger, or derived dynamics. There is no
extra scheduler outcome: the marked event is the native F itself, not a T
plus an unobserved physical label. This is an explicit new interaction rule
for the supporting example, not an assertion that T and F are equivalent.

For k=1/5, b=1/4, N=2 the cylinder after this prepared cut

```text
Kc(L,R), T_L, T_R, F(A,L), T_B
```

has probability 243/160000. Swapping the two spectator release transports
gives exactly the same positive probability. A longer fixture continues
through Ki, further independent transports, another Ki, and Kc. The two
spectator outputs are not frozen or discarded, and the core's original A,B
outputs have genuinely separate first users, the cross and T_B.

## 6. Why this is not yet the requested global gluing

The positive lift fixes Ki in its past. It neither supplies an F-sector
partner with the required earlier-boundary history weights nor proves that
its conditional law can be inserted unchanged into a C_r measure.

The obvious attempted activation fails. Before Ki, assign it a positive
share j and allow the spectator Q with share 1-j. Just after Ki, activate
the N=1 marking rule, making the next logical T_L a cross instead. Then
the physical T_L has positive probability before Ki but zero probability
just after it. Ki and T_L consume disjoint inputs. Their square gives

```text
P(Ki then T_L) = 0,
P(T_L then Ki) = (1-j) a j > 0.
```

The control j=1/3,k=1/5 gives zero versus 4/45. Both the pre-join row and
the post-join continuation are normalized. This is another instance of
the already established fact that normalized conditional pieces do not
automatically glue centrally. It refutes that activation recipe, not every
possible extension of the prepared-cut lift.

Thus the original global C_r requirement has not been met in this round.
We have not filled the earlier missing cylinder from its original source
merely by moving that source into the prepared past.

## 7. Controls, assumptions and next direction

Run `python working/support_two_sided_kc_release.py`.
[Script](support_two_sided_kc_release.py),
[certificate and hashes](support_two_sided_kc_release.json).

Ten checks pass. Pair-kernel controls verify 392 two-sided release squares.
For k=1/5,1/3, N=1,2,3 and b=1/4, the prepared-cut lifts check 1,410 rows
and 75,236 native disjoint squares through five births, including 70,208
zero-mass squares. All 60 presentations of a ten-birth post-cut endpoint
replay with the same probability and recovered logical state. Its prepared
past is held fixed; these are not earlier-source presentation tests.

The constant-share obstruction has exact rank controls at k=0,1/5,1/3,3/5,
alongside the analytic argument for all 0<k<1. The failed row normalization
and failed join activation are explicit countercontrols. Native menu/append
and fingerprint utilities are inherited; the pair kernel, marked lift,
four-context equations and exact rank elimination are new here.

The premortem identified fixed total cross share as a construction assumption
and required the prepared-cut qualification and backward-activation test.
The documentation skill records both the positive continuation and the
unresolved original-boundary obligation together.

| Check | Status | Finding |
|---|---|---|
| 1. Analytical test first | CLEAN | Pair squares and four-context elimination precede numerical controls |
| 2. Observable well-defined | CLEAN | Native post-cut cylinder probabilities; prepared past and marked lineage are explicit |
| 3. Smuggled assumptions | CLEAN for scoped claims | Fixed-share graft hypotheses and the narrower boundary of the lift are declared |
| 4. Physical versus artifact | CLEAN | All physical presentations are compared; no global clock or hidden physical record is inferred |
| 5. Effect size | CLEAN | Exact positive two-sided/cross cylinder and exact nonzero graft defects |
| 6. Simplest alternative | CLEAN | A construction-level normalization obstruction, not forbidden Kc physics |
| 7. Falsifiability | CLEAN | A pair square defect, consistent positive-k fixed-share system, or failed marked replay refutes the corresponding claim |

**Global matching gate: STILL OPEN.** The prepared-cut result is not promoted
to a new full-support C_r theorem. No physical law, parameter selection,
CP lift, geometry or QG claim is made.

The next general target should be a joint positive completion in which
outside growth, cross-contact, and the initial Ki/F alternatives are solved
together. Do not independently normalize a cross channel or activate it at
the join while holding disjoint transport weights fixed. The state-dependent
transport-derived cross weights provide a concrete candidate ingredient,
but their global normalized completion and initial matching still need a
proof. Returning to fixed-share target tuning or a larger release-depth scan
would repeat a now-proved obstruction rather than address that question.

### Follow-up: joint original-boundary normalization

[The joint resolvent construction](joint_release_resolvent.md) removes the
prepared-cut restriction for a normalized central supporting example, with
both releases, cross-contact and reconvergence. It does not satisfy C_r.
The F-then-S identical-continuation partner gives an exact eigenvector
matching criterion, and a common-eigenvector obstruction excludes constant
retuning throughout the positive-synchronization conversion family. The
next matching question must allow genuinely different branch continuations.
