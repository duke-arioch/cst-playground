# Three-carrier rejoining: a closed twelve-state causal interface

## Outcome

For the specified single-side-carrier model, the readiness-switch defect is
removed. Fusion is given positive raw weight whenever its two input owners
are natively incomparable; no condition on a disjoint third carrier is used.
The resulting continuation has an exact finite causal interface and a
positive, normalized all-depth law on its reachable domain.

The complete interface has **12 states**, not just the four primary-pair
states. Its extra information is whether each child has advanced from the
shared birth owner of the side-producing split. This is recoverable causal
information, not an added decoration, observer, clock or random trigger.

The old entry weights do not extend unchanged. Two actual native entries
with the same primary-pair relation can have different continuation weights
because one side child is still ancestral to the primary child. A global
rescaling cannot remove that distinction. This remains a supplied scalar
continuation, **not an original-BASE C_r growth construction**.

Sources: [preceding joint gate](joint_rejoin_interface_gate.md),
[original live branch](live_spectator_branch.md),
[script](support_three_carrier_rejoin.py),
[exact certificate](support_three_carrier_rejoin.json).

## 1. Scope and native transition rule

There are primary carriers L,R, one side carrier D, and a remaining core
carrier B that only transports. Before side fusion use the preceding family:

```text
Lambda = 19/4; delta = 1/4; beta = 3/4; 0 < j < delta;
T_L = 7/4; T_R = 1; T_D = delta-j; T_B = beta;
Kc(L,R) = k(j); Ki(L,R) = 3/2;
F(L,D) = j whenever L,D are incomparable;
k(j) = 261/176 + j/4 - 3j/[2(11/4)(11/4+j)].
```

Kc and Ki also require their respective native co-owned/incomparable inputs.
Comparable-owner fusion is forbidden by the existing menu, not by a new
readiness rule. After fusion the output is primary L, D disappears, and the
previous base X continuation applies: T_L=2,T_R=1,T_B=beta, primary
synchronization=3/2, harmonic vector (2/3,1,1/2,2/3).

This model has one transport-only side carrier. No side S, further primary
graft, or other side interaction is introduced. In particular it does not
inherit the earlier arbitrary unary side forest. The raw weights are supplied
probability-law data, not the physical decoration conservation law.

## 2. Complete causal classification, without a depth cutoff

For three live carriers record the reflexive relation q_ab meaning that
owner a equals or precedes owner b. Equivalence represents co-ownership.
Testing all 64 choices of six off-diagonal bits gives 29 transitive owner
preorders. Each is independently realized as a native finite causet with
live carriers, and each supported abstract transition is checked against
the native append operation.

For an event consuming a set U of carriers, its new owner has exactly the
union of the input owners' inclusive pasts. Thus an unchanged owner a
precedes the new owner iff q_au holds for some u in U; the fresh owner
precedes no unchanged owner. Consumed outputs are co-owned. This proves
that these owner relations close under the named transitions at all depths.
It does not quotient or erase the full marked history: the finite relation
is a sufficient summary for this particular kernel and its potential.

The side-producing S_L has only two possible output owner types:
L,D co-owned and either above R or incomparable to R. Closing both types
under all three transports and primary synchronization gives 15 owner types.
Actual original-BASE words realize both seeds and every type used for entry
tests. Advancing L via a subsequent core cross reduces the closed domain
to 11 types, but that is only one placement of the graft. A graft can also
occur after the core cross. Omitting that entry would falsely call the
smaller interface complete.

On all 15 types the exact labeled transition quotient has 12 states:

| Children advanced from their shared birth | Relation between L and D | Possible L/R relations | State count |
|---|---|---|---|
| Neither | Co-owned | I,L | 2 |
| D only | D later than L | I,L | 2 |
| L only | L later than D | C,I,L,R | 4 |
| Both | Incomparable | C,I,L,R | 4 |

Here C=co-owned, I=incomparable, L=L later than R, R=R later than L.
An L transport or primary synchronization advances the L child; a D
transport advances the D child. These release statuses do not reverse in
this menu. Fusion is legal precisely in the both-advanced sector. The
status can be read directly from the current L/D owner relation within
this family; no extra hidden state is required.

The code checks equality of every named transition on each quotient fiber,
not just equality of a fitted potential. Label-preserving partition refinement
retains all 12 classes when the post-fusion primary relation is retained at
the exit. This is minimality for that specified transition representation,
not a universal minimal state space for decorated growth. The 11-type
post-cross subdomain reduces to its L-only/both eight-state sector.

## 3. Positive all-rate completion on the reachable twelve states

Let M be the primary four-state raw matrix, with k(j) in its C,C entry,
and put d=delta-j. Define the both-advanced block

```text
A = M + (beta+d) I,
g = (1/2,1,1/2,1),
v = (2/3,1,1/2,(7/4+j)/(11/4+j)).
```

The preceding gate established A v + j g = Lambda v and v>0.
For the L-only sector, D transport is an exit into the both-advanced sector,
not a diagonal action. Its potential is therefore

```text
z = [Lambda I - (A-d I)]^(-1) d v.
```

The combined L-only/both block is

```text
G8 = [ A-d I    d I ]
     [   0      A  ].
```

The positive test vector W=(2v,v) has weighted row bound
max_i (G8 W)_i/(Lambda W_i) = 1-3j/19 < 1. Hence its resolvent
converges, both potentials are strictly positive, and the continuation
leaves this pre-fusion component almost surely.

The remaining two sectors feed these eight states in one direction:
neither feeds L-only or D-only; D-only feeds both. Their internal raw
row bounds are beta+1=7/4 and beta+d+1<2, respectively, both strictly
below Lambda. Their sources are positive, through L transport and/or
D transport. Block-triangular elimination therefore proves positive
completion and eventual fusion for the **whole reachable twelve-state
family at every 0<j<1/4**, without a rate scan or depth extrapolation.

The larger 29-state solver is a cross-check, not the basis of that all-rate
claim. At j=1/8 it supplies positive vectors h and w with
A29 h + source = Lambda h and A29 w = Lambda w - 1. Its strict
weighted bound is 1229/1254. Four rational controls verify the same
29-state construction; they alone would not prove an interval theorem.

## 4. Native covariance: the old failed square now passes

Raw weights depend only on the action and the consumed primary pair's
relation. A disjoint event does not change those inputs. Fusion with D
changes the subsequent L and primary-sync coefficients, but those actions
share L with fusion. The disjoint R and B transports keep their weights.
Native input legality, including zero-supported alternatives, is respected.
The finite owner-transition closure and the usual endpoint h telescoping
then give all-depth equality on disjoint presentations of a fixed marked
endpoint within this continuation.

In the previous readiness counterexample L,D were already incomparable,
but both lay above R. The new rule permits fusion immediately, so at
j=1/8 the two orders F(L,D);T_R and T_R;F(L,D) have raw products
1/8,1/8 and normalized conditional masses **4/361,4/361**. A disjoint
R transport no longer enables the process by an artificial switch.

The native certificate checks all 29 pre-fusion owner representatives and
four post-fusion primary representatives: 33 normalized rows, 87 transport
updates, 13 synchronization updates, nine fusion output maps, and 1,874
disjoint squares including 1,642 zero-weight squares. These are exhaustive
representatives for the declared owner interface, not a deep prefix census
and not a full Bell-causality/quantum-locality certificate.

## 5. Why the old entry summary fails

The original cross into L advances that carrier while the independent core
input contributes no additional relations to R,D. Its actual native output
agrees with the abstract advance-L map at all 15 pre-cross types. However,
that map can enter either the L-only or both-advanced sector.

At j=1/8, the potentials in primary order C,I,L,R are

```text
both:   (2/3,          1,            1/2,          15/23)
L-only: (9778/29019,   9757/19346,   29243/116076, 428993/1334874).
```

Two explicit entries have the same incomparable primary pair but different
cross pullbacks: 1 when D has advanced, versus 9757/19346 when D remains
ancestral to L. These are distinct causal configurations, not two
presentations of one geometry. Native entry words and normalized next-action
probabilities are retained in the certificate. The approximately one-half
ratio here is a ratio of harmonic entry weights, not a 50% observable
spacetime effect or a probability by itself.

The discrepancy is structural throughout the rate interval. Since

```text
[Lambda I-(A-d I)] v = d v + j g,
v-z = [Lambda I-(A-d I)]^(-1) j g > 0,
```

every L-only entry has smaller potential than its both-advanced counterpart.
Active entries already fix the old scale, so no common positive rescaling
can make both sectors reproduce the pair-only entry values. The two direct
graft-after-cross entries also differ from the old values: they enter the
neither-advanced sector, not either of these eight states.

This rejects unchanged pair-only entry matching for the named continuation.
It does not reject the original protected C_r condition with redesigned
earlier kernels and a matched F partner. Earlier potentials and raw budgets
have not been solved anew here, and native reachability words are not
probability-weighted histories of a newly joined original-BASE law.

## 6. Premortem and next decision

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Finite closure and block resolvents replace another depth scan |
| 2. Observable well-defined | CLEAN | Labeled native transitions, conditional probabilities and harmonic entry data are distinguished |
| 3. Smuggled assumptions | CLEAN for scoped continuation | Both graft placements included; restricted menu and supplied rates remain explicit |
| 4. Physical vs artifact | CLEAN locally; FLAG for unchanged splice | Readiness square repaired, but old entry fibers identify distinct causal states |
| 5. Effect size | CLEAN | Harmonic ratios are not misidentified as physical probability changes |
| 6. Simplest alternative | CLEAN | Native comparable-owner exclusion explains the release information; no new trigger physics |
| 7. Falsifiability | CLEAN | Exact quotient updates, squares, positivity and entry collisions are separately checked |

The premortem blocks promotion to an original-BASE C_r construction. The
documentation pass records the complete 12-state interface and identifies
the eight-state sector as a subcase, rather than omitting grafts born after
the cross. Eleven certificate checks pass, including expected-negative
controls; that count does not turn the failed entry splice into a pass.

The next bounded problem is joint matching on this complete interface:
construct the K/F continuations and their graft/cross entry maps on the
causal-release states, retaining the original protected boundary equation.
Do not add a new readiness postulate or retune a pair-only rate. The side
birth, transports and rejoin now have a closed finite description for this
restricted model. The unresolved issue is joining that description to the
rest of the growth law, not finding another depth at which it appears stable.

Reproduce from the project root:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_three_carrier_rejoin.py
```

The JSON certificate includes eight source hashes. No full native support,
arbitrary side forest, selected physical dynamics, CP lift, geometry or QG
claim is made.

Follow-up: [original-boundary joint matching](rejoin_original_boundary_matching.md)
constructs a release-aware F partner and recomputes the earlier entries.
It gives a positive C_r supporting law from unchanged BASE with one
transport-only side graft and rejoin, including both graft placements and
both orders relative to the F branch's delayed split. The former unchanged-
entry obstruction stands; the new construction changes those weights
jointly and does not restore arbitrary side forests or select physical rates.
