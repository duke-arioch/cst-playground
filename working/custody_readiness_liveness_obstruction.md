# Shrinking custody budgets permit endless noncontact

## Result

The [custody-readiness candidate](custody_readiness_completion.md) does not
guarantee eventual contact. From its supplied initial boundary, the probability
of never contacting is strictly positive for every 0 < p < 1. At p = 1/2,
one explicitly defined subset of noncontact histories already has probability
about **1.1448041532%**. Total noncontact probability may be larger.

This is an infinite-history analytical result with certified numerical bounds,
not an inference from a simulation timeout. The earlier finite normalization
and independent-order results remain intact. What fails is liveness: the
process can keep generating events while the desired contact never occurs.
No candidate rates, native eligibility rules, or registry semantics were
changed in this test.

## The event that prevents contact

Call an S event **marked** when it acts on a permission holder. Between two
successive marked splits, consider the condition that both holder wait types,
T_A and T_C, occur before the next marked S. Require this also before the
first marked S. Arbitrarily many unmarked splits and repeated waits are
allowed. Call the infinite conjunction of these conditions E.

E is a sufficient condition for avoiding readiness, not a characterization of
every noncontact history. Its finite intervals do not prescribe an exact wait
order, routing choice, or global event schedule.

### State invariant

Start from a cut that is not ready. Without a marked split, sites do not
change. Unmarked splits do not update holder owners, custody records, or
occupancy records. Waits cannot create readiness: separated holders remain
separated; a colocated wait reads the other current custody version and makes
its new owner later than the other holder.

After both holder wait types have occurred, any next single marked split
leaves the cut not ready:

- **Separated holders:** a staying split preserves separation. A crossing
  split writes both sites and incorporates the other holder's latest T from
  that site's reader frontier. It arrives causally later than the other
  current holder, so the colocated owners are comparable.
- **Colocated holders:** a crossing split separates them. For a staying
  split, the last wait has a current owner later than the other holder. If
  the later holder splits, its ancestry preserves comparability. If the
  earlier holder splits, its custody writer must incorporate that last wait
  as a completed reader, again preserving comparability.

Additional waits do not invalidate these statements. All reader-frontier
edges are retained. This proves by induction that E never reaches a contact-
ready cut. At any finite cut both holder budgets are positive, so the next
marked split occurs in finite event count almost surely while the cut stays
not ready. The construction describes infinite activity, not a stopped state.

Both wait types are important for this sufficient condition. A negative
control with only one wait can reach readiness: from the original separated
boundary, A stays, C waits, then C crosses. A's new custody owner was not
published by a site read, so that crossing need not depend on it.

## Probability reduction without changing the event law

Let a and b be the two current holder budgets and M = a+b. Before readiness,
the total marked-split coefficient is s = (1-p)M, while each holder's wait has
coefficient p/2. All these event effects are proportional to the identity, so
their coarse probabilities are independent of the charge state. Quantum
records remain retained; summing them for this calculation does not alter the
process.

Unmarked splits leave these rates and the relevant state unchanged. They can
therefore be summed out of the race calculation, without deleting them from
histories or claiming an equivalence of physical time scales.

The probability that both wait types occur before the next marked S is

`q(M) = [p/(p+s)] [(p/2)/(p/2+s)] = 1/[(1+s/p)(1+2s/p)]`.

The first factor waits for any T before S; after the first T, repetitions of
that same type can be summed out, leaving the second factor. Once both types
have occurred, further waits cannot create readiness before the next marked
split.

The next marked split selects A with probability a/M and C with probability
b/M, independently of its stay/cross routing. The chosen holder's budget
halves. Define an auxiliary budget chain that makes just those choices, with
no contact or wait conditioning. Then the probability of N successful safe
intervals in the original process is exactly

`P(E_N) = E_aux[ product(n=0..N-1) q(M_n) ]`.

This is a weighted probability calculation, not a replacement dynamics. It
does not assume that budgets under survival conditioning follow the unweighted
auxiliary chain; the product of q factors explicitly supplies that weighting.

## All-depth lower bound

For the auxiliary chain,

`E[M_next | a,b] = M - (a^2+b^2)/(2M) <= 3M/4`,

since `a^2+b^2 >= M^2/2`. Consequently

`E_aux[sum(n>=0) M_n] <= 4M_0`.

In particular the sum is finite almost surely. Both holder budgets tend to
zero along almost every auxiliary history, although neither becomes zero at
a finite step.

Using `log(1+x) <= x`,

`log q(M) >= -3(1-p)M/p`.

The infinite product is therefore positive almost surely in the auxiliary
chain. Continuity of probability for the decreasing events E_N, followed by
Jensen's inequality for the exponential, gives the explicit bound

`P(no contact ever) >= P(E) >= exp[-12(1-p)M_0/p] > 0`.

For the supplied boundary, M_0 = 1/2, so the bound is
`exp[-6(1-p)/p]`. At p = 1/2 this alone gives about 0.247875% noncontact
probability. The sharper calculation below raises the certified lower bound
to more than 1.1448%.

Thus adjusting p within (0,1) cannot give almost-sure contact for this law.
Indeed the lower bound on noncontact tends to one as p tends to one: allocating
nearly all activity to the reserve also suppresses the holder splits needed
for recovery. This does not assert monotonicity of total noncontact probability
at intermediate p. At p = 0 contact has zero weight; at p = 1 the initially
separated holders never split or move.

If the contact time is assigned infinity on noncontact histories, its
unconditional extended expectation is infinite. No claim is made about its
expectation conditional on successful contact or about physical elapsed time.

## Sharper certified bounds

The two split counts (i,j) determine budgets exactly:
`a = 2^(-i)/4`, `b = 2^(-j)/4`. A dynamic program propagates the safe-prefix
weights with transitions `q(M)a/M` and `q(M)b/M`. It uses integer arithmetic
and outward rounding on a 2^-80 grid, not floating-point probabilities.

The tail bound follows from
`1-q(M) <= 3(1-p)M/p` and the contraction above:

`P_aux(at least one future safe-interval failure) <= min(1,12(1-p)M/p)`.

After 80 marked splits, multiply each lower endpoint weight by one minus this
tail bound to obtain a lower bound for P(E). The upper prefix weights bound
P(E) from above. The omitted infinite tail is bounded explicitly; it is not
declared negligible from apparent numerical convergence.

| p | Certified enclosing interval for P(E), rounded outward for display | Approximate percentage |
| --- | --- | ---: |
| 1/3 | [0.00040055516751, 0.00040055516752] | 0.0400555% |
| 1/2 | [0.0114480415319, 0.0114480415321] | 1.1448042% |
| 3/4 | [0.1866994021824, 0.1866994021829] | 18.6699402% |

These are intervals for the particular event E. Their **lower endpoints** also
lower-bound total noncontact probability; their upper endpoints do **not**
upper-bound all noncontact histories. Exact rational endpoints are stored in
the certificate.

Positive successful histories still exist. The previous short path has
probability `p(1-p)^2/64`, or 1/512 at p = 1/2. Positive contact and positive
noncontact probabilities are compatible. Reachability was never a guarantee
of eventual success.

## Reproduce and verification scope

From the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_custody_readiness_liveness.py
```

The [script](support_custody_readiness_liveness.py) produces the
[certificate](support_custody_readiness_liveness.json). Seven checks pass:
prior source preservation; the safe-cycle invariant probes; the one-wait
negative control; rational race/contraction identities; interval rounding
against exact small prefixes; positive infinite-event bounds; and compatible
positive contact/noncontact bounds.

There are 19,800 full-state safe-cycle probes across 225 not-ready fixtures.
They cover the initial boundary and two successor levels at three p values,
then wait words of lengths two through four containing both types, followed
by every marked split choice and route. These finite probes support the
implementation check. The all-depth assertion comes from the invariant and
probability proof above, not from extending the census by assumption. Exact
prefix calculations at depths 1, 4, and 8 independently check the rounding
scheme. Source hashes preserve the previous candidate and its certificate.

## Premortem and next step

| Check | Status | Finding |
| --- | --- | --- |
| 1. Analytical test first | FLAG | A strictly positive infinite noncontact event refutes almost-sure completion |
| 2. Observable well-defined | CLEAN | The event is never reaching legal contact under the stated event law, not a physical-time threshold |
| 3. Smuggled assumptions | CLEAN | The reduced chain computes existing probabilities and adds no transition rule |
| 4. Physical versus artifact | CLEAN | An infinite-tail bound replaces timeout or sampling inference |
| 5. Effect size | CLEAN | More than 1.1448% total failure is certified at p = 1/2; the exact total remains unknown |
| 6. Simplest alternative | CLEAN | Persistent waiting plus shrinking recovery activity explains the result without geometric claims |
| 7. Falsifiability | CLEAN | A safe-cycle counterexample or failure of the exact probability reduction would invalidate the proof |

The flag rejects this candidate as a guaranteed rendezvous mechanism. It does
not undo its row-normalization result or establish a no-go theorem for all
permission-based constructions.

The next bounded repair target is **nonshrinking recovery activity owned by
the outstanding obligation**, rather than only by the progressively smaller
carrier that holds it. Merely increasing wait activity cannot solve the
proved failure. Any such repair is a new law: it must retain truthful custody
read/write support, complete row effects, and independent-order consistency,
and must not make every recovery step causally serialize the two owners.
That repair is not implemented or assumed here. No preparation graft,
all-depth covariance certificate, physical transport, reusable semaphore, or
baseline adoption is established.
