# Three operational coordinates for the exchanged regenerative family

## Result

The certified family has a clearer local description. Its three scheduling
freedoms can be replaced by three state-independent native readouts:

1. The probability of a core-only decision at the initial boundary.
2. The probability of cross-component exchange at that boundary.
3. The probability of exchange after a core join and one specified arm advance.

These coordinates are locally independent and determine all 185 occurrence
weights through the existing joint equations. The third is not determined by
the initial menu probabilities: it measures an independently variable response
to changed causal context. No new memory register, decoration, or rule is added.

Under the retained marked-event instrument contract, the freedoms are
operationally distinguishable. A positive normalized law on this finite
strongly connected interface has no nontrivial positive endpoint-potential
reweighting, even with a common per-birth multiplier. This does **not** rule
out full-archive boundary-state descriptions or equivalences after record
erasure.

Sixteen exact controls pass. The original certified law is unchanged; no new
optimizer run or physical parameter fit is used. We enclose the same root
more tightly and certify a change of coordinates.

[Script](support_regenerative_operational_coordinates.py),
[certificate](support_regenerative_operational_coordinates.json),
[previous joint construction](joint_regenerative_exchange_law.md).

## The coordinates and their native meaning

At the original boundary, A and B form the incomparable core and C is the
singleton spectator. The four supported branches have scalar weights
`p0 = s_Ki(A,B)`, `p1 = s_F(A,B)`, `p2 = s_S(C)`,
and `p3 = s_X(A,C)`. Define

```text
alpha = p0 + p1 = (3/2)*p0
chi   = p3.
```

The balance equation `p0=2*p1` makes the initial scalar row

```text
core Ki:       2*alpha/3
core F:          alpha/3
spectator S:   1-alpha-chi
exchange X:    chi.
```

These individual scalar Ki/F weights are not their physical probabilities on
arbitrary charge states. However, the combined core-only event IS a
state-independent readout. With the retained profiles,

`2*F_Ki + F_F = 3*I`,

so the sum of the two actual core effects is exactly `alpha*I`. Exchange is
unfiltered and TP, so its actual probability is chi for every input state.
The spectator split then has probability `1-alpha-chi`. These identities
hold on the full input space, including correlations with retained records;
they do not require preparing a maximally mixed state.

For the third coordinate, follow the actual positive native prefix

```text
Ki(A,B), then T_B.
```

A remains at the core join owner, while B has advanced above it. A and C are
still incomparable, and X=`Ki(A,C)` is allowed. Define

`zeta = probability of X at this reached boundary = p24`.

X again has a TP shape, so this conditional branch probability is independent
of the quantum state delivered by the prefix. The prefix has positive
probability for every admissible normalized input state because its branch
effects are strictly positive. No intervention or reset is inserted to reach it.

| Coordinate | Native readout | Existing witness, approximately |
|---|---|---:|
| alpha | Initial core-only decision, Ki or F | 0.478064766508 |
| chi | Initial cross exchange | 0.046538190560 |
| zeta | Exchange after core Ki and T_B | 1/7 |

These numbers describe the previously supplied witness. They are not selected
physical predictions. The positivity conditions imply `alpha>0`, `chi>0`,
`alpha+chi<1`, and `0<zeta<1`, but these simple inequalities have **not** been
proved sufficient for a global law.

## Exact local independence

The old certificate parameterized a local family by the three branch weights
`theta=(p130,p166,p24)`. We retain its center, equations, and pins, and verify
a nested box with radius `2^-40` rather than `2^-30`. Existence in the new box
and uniqueness in the old box identify the root as exactly the same law.

Let J be the full pinned Jacobian at that root and B the certificate's dyadic
approximate inverse. The new exact contraction bound is
`q = ||I-B*J||_infinity < 3.66e-8` throughout the nested box. The derivative
with respect to a pin is the corresponding final column of `J^-1`, because
the pin equations have the form `p_pin-theta=0`.

The identity

`J^-1 = (I-H)^-1 B`, with `H=I-B*J`,

gives the exact columnwise error bound

`||(J^-1-B)_column||_infinity <= q/(1-q) * ||B_column||_infinity`.

Applying it to the alpha and chi rows, and using the exact identity
`d zeta/d theta=(0,0,1)`, encloses the determinant of the operational change
of coordinates in

```text
[-0.009176362476, -0.009176261302].
```

The stored interval has exact rational endpoints and excludes zero. The
inverse-function theorem therefore makes `(alpha,chi,zeta)` a valid local
coordinate chart for the existing family. In particular, zeta can vary
locally while alpha and chi remain fixed; compensating changes elsewhere in
the law maintain all normalization, square, and charge-balance equations.

This is a compact **implicit** description: three readouts plus the existing
joint constraints and the specified local branch determine the law. It is
not yet a closed elementary formula for all 185 weights, a global parameter
domain, or a classification of all components of the solution set.

## Why this is not a removable finite-interface clock

Let p and p' be positive normalized laws on the same finite, strongly connected
support graph. Suppose their difference could be written as

`p'_e = c * p_e * h(target(e))/h(source(e))`,

with `c>0` and `h>0`. Here c is a common per-birth scalar multiplier; this is
not a newly introduced physical continuous-time clock. Normalization gives

`P h = h/c`,

where `P(i,j)` sums the p weights of edges from i to j. At a maximum of h,
this implies `c>=1`; at a minimum, it implies `c<=1`. Thus c=1. The maximum
principle then forces h to be constant on the whole strongly connected graph,
so p'=p.

The graph prerequisites are certified: all 64 interface states form one
strongly connected class and every supported branch weight has a positive
uniform bound. Its incidence matrix has rank 63, consistent with constants
being the only zero-gradient potentials.

There is a direct negative control. Put h=2 at the initial interface and h=1
elsewhere. No initial edge returns immediately to that interface, so the
reweighted initial row sums to one-half, not one. Endpoint factors can telescope
along paths without producing a normalized law.

### Return-record likelihoods also distinguish the freedoms

If every directed closed-walk product were the same under p and p', the
edge log-ratio would have zero sum on every directed closed walk. Strong
connectivity then makes that log-ratio a vertex-potential difference. The
normalization argument above forces p'=p. Even allowing every product to pick
up a common factor `c^(walk length)` gives only the trivial solution.

The differential version is equally useful. A tangent change with zero change
in every log cycle product has `delta log p_e = u(target)-u(source)`.
Differentiating normalization gives `P u=u`; the same maximum principle forces
u constant and hence `delta p=0`. Thus none of the three independent tangent
directions is invisible to all return-walk products. This is an analytic
consequence of the certified finite graph, not a fitted cycle statistic.

These are return walks of the **interface**, not closed causal loops or a
reset of the universe. Their full native archives contain additional events
and records. A scalar path product multiplies a fixed, nonzero composed CP
shape. Its variation therefore changes the corresponding fixed-record branch
probability for a fixed input state. Disjoint reordering preserves that
likelihood by the already-certified square equations. We do not interpret
the scalar product alone as a state-independent physical probability.

## Scope: distinguishability is not an origin theorem

The operational statement uses the programme's retained marked-event cylinder
contract. It compares event/readout probabilities at specified reachable native
boundaries. It does not prove that a particular internal observer has access
to every one of these records, or that the distinction survives an unspecified
coarse-graining that discards them.

Most importantly, the endpoint-potential argument applies to h on the **finite
interface**. It does not apply to arbitrary functions of the unbounded archive.
Nontrivial full-history reweightings or boundary-state descriptions are not
excluded. We have not resolved the programme's broader law/state distinction
by renaming these coordinates as fundamental couplings.

The third freedom is a response to a different owner-relation context, already
present in the model. It is not evidence of an additional hidden memory
register, a newly derived observer trigger, or a universal relationship between
exchange and emergent geometry.

## Premortem and next step

| Check | Status | Reason |
|---|---|---|
| Analytic first | CLEAN | Inverse bounds and a maximum principle replace a parameter scan |
| Observable | CLEAN within named contract | All three coordinates are native, state-independent aggregate/TP readouts |
| Assumptions | CLEAN | Same support, profiles, roles and root; observation and gauge scope explicit |
| Algorithm artifact | CLEAN | Rational interval determinant, no new numerical fit |
| Scale | CLEAN | Local independence, not a global parameter-range or physical-sensitivity claim |
| Simpler explanation | CLEAN | A changed scheduler context explains zeta; no new mechanism claimed |
| Falsifier | CLEAN | A zero-containing determinant interval or failed native/readout identity defeats the corresponding claim |

The next useful target is the admissible region and boundary behavior in these
operational coordinates: where can exchange or renewal disappear, and which
constraints delimit the family? This should be a classification problem, not
choosing a preferred point by tuning, and not a larger-depth simulation.

Reproduce with `python working/support_regenerative_operational_coordinates.py`.
The script verifies the prior certificate, checks the nested box and coordinate
bounds, and writes only its new result JSON. Earlier source laws and certificates
are unchanged.
