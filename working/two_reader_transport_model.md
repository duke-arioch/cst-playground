# Two-reader transport: a working augmentation and its cost

## Verdict

A prescribed two-reader transport protocol can implement the native loop
read labels using independently addressed outputs. But the straightforward
causally routed construction adds four nine-valued carriers and retains more
information than the original native process. It is a conditional model, not
a free implementation of the old maps.

A compressed two-carrier construction has exact local cleanup when **both**
readers publish. It does not yet solve the task: its joint encoder has no
single permitted site in the existing source causet, and its cleanup does
not extend to a reader that declines to publish while leaving that reader's
native output unchanged.

All **14/14 diagnostic checks pass**, including those limitations. The test
recomputes 531,441 native edge assignments. No transport mechanism, extra
decoration, compulsory observation, or growth law is adopted.

The fixed graph is the smallest overlap used in the
[previous native audit](native_instrument_scheduler_audit.md). No optimality
over all quantum communication protocols or resource choices is claimed.

## 1. What must actually reach each reader

Keep the old base with maximum `s`, incomparable arms `u,v`, and incomparable
joins `x,y`. In the active chart let

```text
a = a_su, b = a_sv, d = a-b,
h_x = d + a_ux - a_vx,
h_y = d + a_uy - a_vy.
```

The old arm pair has 81 basis values. Each reader's two new native edges have
dimension 81 and are independently Haar-prepared in the existing append map.
Publication pointers have nine values each. Earlier records remain spectators;
they do not already encode these newly born arm values.

If a reader receives **only** its two new Haar factors and the earlier records,
its input state is identical for different old values of `d`. Yet a faithful
loop read requires different joint edge/pointer outputs: for any fixed pair
of edge labels the pointer must equal `d` plus their difference. The nine
target distributions have disjoint supports in that joint readout, despite
identical uniform pointer marginals. All 36 pairs are checked.

A channel acting on identical local inputs cannot produce those different
outputs. This rules out interpreting mere ownership of fresh Haar edge
factors as delivery of the missing old data. It is not a no-go for different
preparation, coherent routing, or an additional communication resource.

## 2. A working, explicitly augmented arm-by-arm transport

Give each arm two addressed outgoing carriers. At `u`, coherently copy the
orthogonal label `a` into the carriers destined for `x,y`; at `v`, do the
same for `b`. Thus the added encoder is

```text
|a,b> -> |a,b> |a,b>_(messages to x) |a,b>_(messages to y).
```

The four message routes follow `u-x,v-x,u-y,v-y`. They carry information
forward along existing causal relations, with no `x-y` communication. This is
a prescribed graph protocol with known ports, not an autonomous prescription
for creating carriers for arbitrary future births. The added fanout belongs
to the preparation history; it cannot be inserted retroactively while claiming
the earlier coherent state was unchanged.

Each reader now computes its loop value from its two messages and two native
edge labels, optionally copies the result into its pointer, and retains all
messages and outcomes. The two controlled additions act on disjoint addressed
outputs. They commute, and any complete operation on one addressed output
preserves the other output's marginal, even for correlated inputs. This follows
from tensor-factor locality of the **newly specified output registers**, not
from splitting the overlapping past archives into independent laboratories.

All four publication settings reproduce the native pointer labels on every
active edge assignment. The full joint channels need not be equal: equality
of read labels is deliberately not promoted to equality of coherent outputs.

### Resource and covariance costs

There are four additional `l2(F3^2)` factors: ambient dimension `9^4=6561`.
Only 81 combinations of their joint basis labels occur, because the two
destinations receive the same pair. They are not four independent new
holonomies and are not counted as extra native Hasse-edge decorations.

The open-arm values `a,b`, and their difference `d`, are not invariant public
holonomies. The proposed messages carry their source-edge transformation
labels: they are **covariant transport registers**, not newly declared public
facts. Under a vertex gauge change the message labels transform like the
copied old edge labels. Combining them with the reader's new edges cancels
the transformation in `h_x,h_y`; the linear covariance identities are checked.
This does not derive a physical charged carrier or choose a gauge frame for
the universe. Such carriers remain an explicit augmentation.

## 3. Copying basis information has a measurable cost

The encoder is an isometry, not a cloning map for arbitrary quantum states.
A superposition of two old labels becomes an entangled state across the
retained source and messages. Each corresponding individual message is mixed,
with purity `1/2`, rather than an independent copy of the pure superposition.
This is the same distinction established in the earlier
[broadcast audit](internal_observer_broadcast_gate_result.md), now applied to
actual arm routes.

Let `W` denote the original native append/read isometry, including all native
publication pointers. Ignore only the additional transport carriers. The
augmented output is then

```text
W Delta_(a,b)(rho) W*,
```

instead of `W rho W*`, because distinct old arm pairs leave orthogonal message
states. This formula holds for every publication setting. Retaining the
messages keeps the augmented total state pure; ignoring them is a diagnostic
comparison, not deleting records to make the construction valid.

For the coherent product-Haar arm input, the original complete output is pure;
the transport-ignored output has purity `1/81` and trace distance `80/81` from
it. These are exact values; the distance is also checked numerically. The
comparison retains the original publication records and can be made on the
complete incidence-view code as well. It is not a claim that a single local
observer can measure that global distance.

If `rho` is already diagonal in the arm labels, this added dephasing changes
nothing. Thus copying an existing classical record and distributing previously
unpublished coherent data are different tasks. Assuming the arm values were
already public moves the state-preparation cost earlier; it does not remove it
for the original coherent input.

## 4. Compressed transport succeeds at one endpoint—but not for optional reads

At an abstract joint encoder one could instead prepare only two copies of
the difference:

```text
|a,b> -> |a,b>|d>_Mx|d>_My.
```

Each reader uses its packet to produce the usual loop pointer. If it publishes,
it can then uncompute its packet **locally**, since

```text
d = R_x-a_ux+a_vx = R_y-a_uy+a_vy.
```

Subtracting this quantity from the packet resets it to zero without discarding
information. When both readers publish, the augmented endpoint is exactly the
original native isometry with two blank packets. Every basis coefficient and
phase agrees, so this is an all-input identity, not just a probability match.
The script checks both cleanup labels on all native assignments.

There are two separate unresolved requirements:

1. **Encoder placement.** No event in the source `B+{u,v}` contains both arms
   in its inclusive past. The difference encoder is a joint operation on
   that cut, not an operation already assigned to a source event. This does
   not exclude a distributed implementation with additional resources; none
   has been constructed here.
2. **A genuine no-read option.** When a reader declines to publish, its native
   target consists of unchanged new Haar edges and a blank pointer. Those
   outputs contain no `d` with which to perform the above cleanup. A local
   isometry cannot map all orthogonal `|d>` packets to the same blank while
   leaving those other outputs unchanged. Resetting the packet exports `d`
   to an environment instead.

For this reset alternative, ignoring that environment gives `Delta_d` on the
old pair. On the coherent Haar input, purity is `1/9` and trace distance from
the native complete output is `8/9`. Retaining the packet simply retains the
extra correlated record. Sending it elsewhere, changing edge preparation, or
adding communication would be different protocols with their own costs.

The clean both-publication endpoint therefore does not establish the desired
optional-observation process. A message can already carry a record even when
the receiver does not write the named publication pointer. Neither changing
the name of that record nor suppressing the pointer makes it absent.

## 5. Decision and next useful test

| Variant | What works | What remains priced or missing |
|---|---|---|
| Existing independent Haar edges only | Native append isometries | No delivery of old data for faithful addressed reads |
| Four arm-label carriers | Causally routed optional read labels, independent outputs | Extra covariant carriers and extra retained information |
| Two difference carriers with cleanup | Exact native endpoint when both publish | Joint encoder placement and unchanged no-read branch |

This is a constructive result with a clear limit: we have an operationally
addressed augmented protocol, but not an exact, optional implementation of the
original native maps at no additional cost. The earlier conditional shared-
past phase probe is not an independently accessible operator in the addressed
output model; shared historical archive factors have not been granted to both
readers as local controls.

The next assumption worth testing is the supplied **independent Haar append**,
not the nine-valued decoration group. A bounded alternative would route
coherent memory through explicitly identified live edge carriers, while copying
only already-public records. That would change the preparation/transport map
and possibly what the immutable archive represents; it must not be called a
consequence of D45. First test one such route and its preservation of native
support, rather than build another growth-weight family. No such replacement
is installed in this round.

Birth selection, Bell ratios, all-depth fresh-record growth and geometry remain
separate open tasks. Nothing here repairs the failed finite feedback contract.

## Premortem and reproduction

Follow-up: [relative_mode_coherent_routing.md](relative_mode_coherent_routing.md)
constructs a gauge-compatible mode swap without extra records. It transfers
reference entanglement but changes old edge states, and competing consumers
fail endpoint interchange. It is a carrier-algebra target, not a certified
local transport circuit or an adopted departure from D45.

| Check | Status | Finding |
|---|---|---|
| Analytic first | CLEAN | Identical local inputs, isometry overlaps and packet cleanup give the decisive tests |
| Observable | CLEAN | Full edge/pointer correlations and complete-channel comparisons, not pointer histograms alone |
| Assumptions | FLAG for native-model promotion | Addressed covariant carriers are added; joint compressed encoder is unplaced |
| Ordering | CLEAN in prescribed protocol | Local read additions have independent targets |
| Scale | CLEAN | Exact finite costs, explicitly dependent on coherent versus classical input |
| Alternative explanation | CLEAN | Orthogonal records explain all extra dephasing; no new quantum phenomenon claimed |
| Falsifier | CLEAN | Wrong native read labels, non-isometric copying or nonzero advertised cleanup would reject the bounded construction |

The premortem FLAG stops adoption as the unchanged native theory. The
augmentation is tested only as the declared comparison above. Documentation
keeps the positive protocol, endpoint identity and optional-read failure
separate.

Run `python working/support_two_reader_transport_gate.py`.
[Certificate](support_two_reader_transport_gate.json).
The preceding audit certificate is checked and hashed. Read-label counts,
geometry, covariance and coherence costs are recomputed; upstream research is
not comprehensively re-audited.
