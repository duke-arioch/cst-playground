# Continuous exchange switch-off on the certified component

## Outcome

**The original interacting law is continuously connected to the equal-share,
zero-exchange regenerative law.** This is now a computer-assisted mathematical
certificate, not an inference from a sequence of numerical roots.

The path stays strictly positive for every positive path parameter. At its
zero endpoint, all 25 exchange branches vanish, but both components continue
regenerating. Thus this component has no strictly positive minimum exchange
scale imposed by the current constraints.

The qualification matters: the restricted support, distinguished component
roles, first-slot partner routing, charged profile and finite-interface law
remain supplied. The path parameter is a label for different laws, **not time,
an evolution of the coupling, or a selected physical constant**. No decoration,
conservation rule, native operation or record policy was changed.

This resolves the connection question left open in
[the region/boundary audit](regenerative_region_and_boundaries.md). It does not
classify the full admissible region or connect the separate operational-box
witness to this component.

## 1. The precise statement

On the existing 64-interface, 185-edge Ki-only support, there is an analytic
curve of scalar weights p(t), for 0 <= t <= 1, satisfying the supplied native
CP compatibility conditions and every normalization, square and Ki/F balance.
It has the following endpoints and pins:

| Item | Exact specification |
|---|---|
| t=1 | The original root certified in `support_joint_regenerative_exchange_interval.json` |
| t=0 | Core intrinsic weights times 1/2, spectator intrinsic weights times 1/2, all X weights zero |
| Pin 130 | p130(t) = 1/2 + t/16 |
| Pin 166 | p166(t) = 3t/11 |
| Pin 24 | p24(t) = t/7 |

For 0 < t <= 1, every exchange weight is greater than `0.03*t` and less than
`t/3`; every other weight is greater than `0.15`. These are conservative rational
bounds from the certificate, not fitted rates. Normalization supplies the
remaining upper probability bounds.

The three pins specify this existence witness. Neither this particular path
nor its parametrization is claimed to be canonical. In particular, we prove
continuous switch-off, not monotonicity of every individual branch weight.

## 2. Resolving the apparent endpoint singularity

Let p* denote the exact zero-exchange endpoint, and write

```text
p(t) = p* + t z(t).
```

The selected original equations are quadratic. After substitution and division
by t, the 185 equations, including the three pins, become

```text
G(z,t) = A z - b + t Q(z) = 0.
```

Here A is the exact endpoint Jacobian, b has final entries
`(1/16, 3/11, 1/7)`, and Q consists of the quadratic square terms. Exact rational
row reduction gives rank(A)=184. Its one-dimensional left nullspace is spanned
by a vector with nonzero entries

```text
ell86=-2, ell88=2, ell117=-1, ell122=1.
```

The linear equation `Az=b` is consistent. Parameterize its one-dimensional
solution by `s=z75`. The missing compatibility condition is particularly simple:

```text
ell . Q(z(s)) = -3265*(2288*s - 25)/38934896.
```

It has the unique simple root `s=25/2288`. Consequently the leading vector z(0)
is rational. Among the exchange components its exact extrema are

```text
min zX(0) = 131/3094 > 0,
max zX(0) = 3/11.
```

Replace equation G122 by `ell.Q(z)=0`, retaining the other 184 equations. Call
the resulting polynomial system H(z,t)=0. Since `ell.A=0`, `ell.b=0` and
`ell122=1`, this replacement is equivalent to the original system for t>0.
At t=0 it retains the missing limiting compatibility condition. The certificate
below establishes nonsingularity there and along the entire path.

The original endpoint singularity therefore does **not** obstruct this
connection. It is resolved by keeping the leading information lost when all
exchange weights are set to zero at once. This is not a new dynamical axiom.

For reference, the operational coordinates have endpoint derivatives

```text
alpha'(0) = -6277/194480,
chi'(0)   = 1863/34034,
zeta'(0)  = 1/7,
```

with `(alpha,chi,zeta)(0)=(1/2,0,0)`. They describe this chosen arc only.

## 3. Certification of the entire interval

The numerical proposer supplies degree-five rational polynomial centers zc(u)
and degree-five rational approximate inverses B(u), with u in [-1,1], on 32
adjacent subintervals of [0,1]. The verifier never invokes the numerical solver.
It expands polynomial products and evaluates coefficient bounds using integer
and rational arithmetic.

For each subinterval, uniformly in u, it bounds

```text
c   >= || B(u) H(zc(u),t(u)) ||_infinity,
eta >= || I - B(u) DzH(zc(u),t(u)) ||_infinity,
L   >= the preconditioned Hessian bound on that interval,
q   = eta + L*r,
r   = 2^(-18).
```

It checks `q<1` and `c+q*r<r`. These establish a unique exact root in each
closed radius-r tube. The Hessian bound is derived for the desingularized
system; it is not copied unchanged from the original quadratic certificate.
The dependence of B on u is allowed: contraction is in z for each fixed u,
with uniform bounds and continuous parameter dependence.

Across all 32 tubes, the worst contraction bound is approximately 0.124883,
and the worst self-mapping bound is approximately 4.764e-7, below the radius
3.815e-6. All exchange components of z remain above 0.0302322; all nonexchange
components of p remain above 0.153525. Positivity is thus checked over intervals,
not just at interpolation nodes.

Three checks turn local certificates into a connecting curve:

1. Adjacent tubes have exactly identical rational centers at their shared
   endpoint. Their unique roots must coincide there.
2. The exact rational z(0) belongs to the first tube.
3. The original certified root box, translated by p*, is contained in the
   final tube. Thus the t=1 root is the original exact law, not merely a nearby
   numerical lookalike.

Uniform contraction gives a continuous root curve. The certified nonsingular
Jacobian and the polynomial equations give local analyticity, including the
regularized endpoint, and these local curves agree at every join.

For t>0, strict positivity licenses the inherited exact log-span argument:
the selected 118 square/balance constraints imply all the omitted ones. At
t=0, no logarithms or division by zero are used; all original equations are
checked directly. The original support, native-shape and CP audits are rerun.

All 13 named verification checks pass, including a zero-preconditioner control
and a corrupted-center control. An additional exact arithmetic check compared
H with the original equations at three perturbed rational vectors. That check
is a coding diagnostic; the equivalence proof is the algebra above.

## 4. The discontinuity is in infinite observation time, not finite dynamics

For each fixed t>0, all 185 supported branches are positive. The inherited
finite-support recurrence theorem therefore guarantees recurrent charged
decisions and exchange almost surely, even with history-dependent quantum
inputs. At t=0, exchange never occurs, while both components regenerate on the
25 reachable zero-exchange interfaces.

There is no contradiction with continuity. Fix an initial quantum state and
retained-record convention across the comparison. Every finite event-cylinder
probability is continuous in these finite collections of branch maps. Moreover,
each interface has at most one TP exchange option and its probability is below
t/3. Hence, for N appended events,

```text
P_t(at least one exchange by N) <= min(1, N*t/3),
E_t[first-exchange waiting count] >= 3/t.
```

The waiting expectation is finite at each fixed positive t by the recurrence
argument, but diverges as t tends to zero. In particular,

```text
lim[t -> 0+] lim[N -> infinity] P_t(exchange by N) = 1,
lim[N -> infinity] lim[t -> 0+] P_t(exchange by N) = 0.
```

This is an order-of-limits distinction between absent and arbitrarily rare
transitions. It is not evidence for metric criticality, continuum dimension,
or quantum gravity. The growing archive is never reset; an interface return
is not a causal loop or deletion of records.

## 5. Programme implications and next decision

| Claim | Status |
|---|---|
| Original interacting component reaches a regenerative zero-exchange endpoint | Certified on the supplied support |
| A strictly positive cross-component exchange floor is forced on this component | Ruled out by this arc; the core charge-sensitive profile remains active |
| Regeneration requires exchange | Ruled out by the endpoint |
| The three local scheduling freedoms collapse to a selected law | Not shown; this arc exhibits continuing freedom |
| All admissible components and boundary mechanisms are classified | Open |
| Distinguished roles and partner routing are fundamental necessities | Open; still supplied structure |
| Geometry or QG has been derived from the waiting divergence | No |

The useful next move is a structural regroup, not another rate scan: write the
minimal regenerative-plus-exchange mechanism in one place, separating what
normalization/coherence/conservation enforce from what role assignment and
partner routing supply. Then identify one necessity test for that supplied
structure. This result closes the present connection question; it does not
justify promoting the toy's support choices into fundamental laws.

## Premortem and reproduction

| Check | Status | Reason |
|---|---|---|
| Analytical test first | CLEAN | Exact endpoint reduction precedes whole-interval certification |
| Observable well-defined | CLEAN | Scalar TP exchange probabilities and event-count waits, not metric time |
| Smuggled assumptions | CLEAN | Support/profile/routing and the interpolation are explicitly supplied |
| Physical versus algorithmic effect | CLEAN | Rational interval inequalities, not optimizer success, establish the curve |
| Scale | CLEAN | Explicit bounds and one connected arc, not a complete phase diagram |
| Simplest explanation | CLEAN | Rare-transition waiting explains the infinite-time discontinuity |
| Falsifiability | CLEAN | Failed identities, tube bounds, joins or original-box inclusion invalidate the certificate |

The premortem discipline led to desingularizing and certifying the path instead
of treating the initial 51 numerical samples as proof. A fixed-preconditioner
tube attempt failed its conservative bounds; that failure was not interpreted
as a physical obstruction. Polynomial preconditioning passes without changing
the law equations.

Artifacts:

- [Verifier and optional builder](support_regenerative_switch_off_continuation.py).
- [Exact results and bounds](support_regenerative_switch_off_continuation.json).
- [Compressed integer certificate](support_regenerative_switch_off_continuation_certificate.json.gz).
- [Endpoint algebra and numerical diagnostic](support_regenerative_exchange_switch_off.py).
- [Initial diagnostic samples, not a certificate](support_regenerative_exchange_switch_off_probe.json).

From the project root, run:

```text
python working/support_regenerative_switch_off_continuation.py
```

This replays the saved certificate without optimization, checks source hashes
and reruns the inherited original certificate. Use ordinary Python, not `-O`
(assertions are part of these project verifiers). Optional `--build 32` proposes
and rebuilds the certificate. No previously certified source was edited.

The simple upper bound t/3 is reproducible directly from each saved center:
for every exchange coordinate take its constant coefficient plus the absolute
sum of the other five coefficients, divided by D, then add the tube radius.
The maximum over all coordinates and tubes is below 0.272732, hence below 1/3.
The saved exact lower bounds likewise exceed 3/100 and 3/20 respectively.
