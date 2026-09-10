# Global continuation: two all-depth obstructions and the remaining extension problem

## Decision

The global positive-continuation problem remains open. This bounded
constructive/adversarial investigation nevertheless decides two proposed
routes without another depth scan:

1. No solution can stay uniformly bounded below on all contact successors
   accessible from the old branching process. In particular, a continuation
   uniformly close to the old constant value 1 is impossible for every
   supplied reference kappa > 0.
2. Iterating the natural maximal-row exponential supersolution produces
   zero at every finite state. It cannot construct the desired positive law.

There is also an exact finite warning: scalar continuation does not preserve
the active Ki/F equality subspace. A scalar harmonic function must not be
promoted to a normalized quantum law without those additional equations.

These results exclude specified construction routes, not every positive h,
not every variable-activity law, and not CST. The
[restricted branching baseline](atomic_exchange_branching.md) is unchanged.
No new dynamics or geometry is selected.

## 1. Separate the reference operator from physical trajectories

Use the candidate already declared in
[the coupled-activity report](coupled_activity_obstruction_and_patch.md).
For a structural state s with finitely many units of positive masses m_i,
sum_i m_i=1, define:

```text
(P f)(s) = sum over old events [m_i p_i(event) f(successor)].
(C f)(s) = sum over legal seed contacts [kappa m_i m_j f(successor)].
A = P+C;       c(s) = (C 1)(s).
```

The old scalar rows sum to one, so P is a stochastic kernel. A includes
the extra contacts and is not stochastic. There is one contact per legal
unordered seed pair: the native menu uses combinations, not both input
orientations. The actual four-grandchild witness has four contacts, not
eight. This convention matters to the constants below.

P is an auxiliary structural kernel. Its scalar coefficients are not being
identified with all Born probabilities of a state-dependent quantum
trajectory. A full candidate still needs:

```text
h > 0,     Ah=h,
h(Ki successor)=h(F successor) at every active core pair,
and all required structural covariance identifications.
```

Then, and only with those contracts, w(s,e)=W(s,e)h(next)/h(s) is the proposed
normalized quantum growth instrument. Both all-depth obstructions below
already follow from Ah=h alone.

## 2. Exact contact-flux identity

For any finite-valued nonnegative solution of Ah=h:

```text
h = P h + C h,
h = P^N h + sum_(j=0)^(N-1) P^j C h.
```

The second identity follows by substitution and induction, using only
nonnegative finite rows. Consequently, at an initial state o,

```text
sum_(j>=0) (P^j C h)(o) <= h(o).
```

Thus a solution has finite h-weighted contact exposure. This statement does
not require finite unweighted exposure, nor a uniform lower bound on h.

## 3. The old branching process has infinite expected unweighted exposure

The statement to prove is:

```text
sum_(j>=0) (P^j c)(o) = infinity, for every kappa>0.
```

It is an expectation statement, not an almost-sure divergence claim and not
a rate in physical time.

### An equivalent auxiliary clock representation

Give each live unit an independent exponential clock of rate m_i. On its
ring, choose its old event with the normalized local scalar coefficients.
A fork replaces the parent clock by two independent child clocks of rates
m_i/2. Seeds have their single preparation event.

The minimum waiting time is exponential with rate sum_i m_i=1, and the
chance that unit i rings is m_i. The embedded jump chain therefore has
exactly kernel P. Exponential memorylessness preserves this representation
after every event. The total rate remains 1, so there is no finite-time
explosion. Outside-unit events do not change a unit's projected old
interface or local coefficients in this restricted baseline.

This is a mathematical representation of P, not an extra physical clock
or a change to the discrete law. Conditional on each jump-chain state,
the mean holding time is 1. Summing nonnegative occupation contributions
therefore gives E[integral c(X_t) dt]=sum_j P^j c(o).

### A scale-independent cousin-seed experiment at every parent

Consider a genealogical parent of mass m when it forks. Its two seed
children have masses m/2. Each child can follow the same certified
seed-to-fork word in L=8 local selections, including preparation. Let alpha
be a strictly positive lower bound for the product of that word's local
scalar probabilities. The certificate computes alpha from exact rational
lower enclosures of the old root coefficients; budget factors are accounted
for by the clocks, not included a second time in alpha.

Require both children to finish that word within auxiliary time 1/m, and
all four grandchildren to remain seeds until time 2/m. The completion time
for either prescribed child word is the sum of L independent exponential
waiting times of rate m/2. Hence its completion probability is at least:

```text
alpha * exp(-1/2) * (1/2)^L / L!
  > alpha / (2^(L+1) L!).
```

Given both completion times, the four grandchildren's total seed-clock
exposure before 2/m is at most 2. Their conditional probability of no
preparation is at least exp(-2)>1/8. Thus the whole experiment has probability
at least the positive mass-independent constant:

```text
delta = alpha^2 / (2^(2L+5) (L!)^2).
```

On that event, during [1/m,2/m] choose one grandchild from each child branch.
Their owners are incomparable: the branches share an ancestor, but no event
in either branch consumes carriers from the other. The two selected seed
masses are m/4. They supply one legal hypothetical contact with coefficient
kappa*m^2/16 throughout an interval of length 1/m. Its expected contribution
is therefore at least delta*kappa*m/16.

Siblings within one branch are co-owned and are NOT counted as legal Ki
contacts. The finite witness checks this distinction explicitly.

### Sum over generations, without counting a pair twice

Assign the selected cousin pair to its unique genealogical grandparent.
Different grandparents receive different pairs, even if their time windows
overlap. These marked contributions are therefore bounded above by the
full integral of c. No individual seed pair is counted twice.

Every finite genealogical address appears and forks almost surely under P:
while a unit is alive its clock rate is fixed and positive, and the finite
old interface graph has a uniformly positive finite path to fork. At
generation g, there are 2^g parents of mass 2^(-g), with total mass 1.
Each generation thus contributes at least delta*kappa/16 in expectation.
Summing these nonnegative, pair-distinct contributions proves divergence.

The factor 1/m from the duration is essential. Summing instantaneous
coefficients alone gives a decaying generation contribution and would NOT
prove this result. From any finite starting frontier the same proof can
follow one existing unit's subtree, multiplying the bound by its positive
mass; thus it also applies to the previous charged-spectator test source.

The saved rational witness gives delta/16 approximately 2.0275e-25. This
deliberately conservative constant establishes strict positivity only. It
is not a useful measured rate or a prediction of an observable effect size.

## 4. What the exposure theorem actually excludes

Suppose h(t)>=a>0 at every contact successor t of a P-reachable state.
Then Ch>=a*c on that reachable set, so section 2 would give:

```text
h(o) >= sum_j P^j Ch(o) >= a * sum_j P^j c(o) = infinity.
```

This contradicts finite h(o). Therefore any positive global solution must
have infimum zero on these contact successors. In particular there is no
globally uniform perturbation |h-1|<=epsilon<1. This conclusion holds for
arbitrarily small fixed kappa>0, though kappa=0 admits h=1.

It does NOT forbid small changes in the actual local ratios h(next)/h(s).
A function may decay over long histories while successive ratios remain
close to one. It also gives no deterministic event-cutoff decay rate.

An exact abstract countercontrol prevents the stronger, invalid inference:
on a tree with one old edge of weight 1 and one contact-labelled edge of
weight c>0 at every node, h(s)=(1+c)^(-grade(s)) is positive and Ah=h,
although sum_j P^j c diverges. This is not asserted to be the causet model;
it proves that exposure divergence alone cannot decide global existence.

## 5. The maximal-row exponential construction collapses to zero

Let K(s) be the number of units. The budget identity and the single-edge
unordered-pair convention give:

```text
c(s) <= kappa/2 * (1-sum_i m_i^2)
     <= kappa/2 * (1-1/K(s)).
```

The second inequality follows from (sum_i m_i)^2<=K sum_i m_i^2.
Take r=(1+kappa/2)^(-1), beta=kappa/(kappa+2), and U(s)=r^grade(s).
Every event appends one log event, so:

```text
(AU)(s)/U(s) = r*(1+c(s)) <= 1-beta/K(s) < 1.
```

Thus U is a positive supersolution. One might try to construct a harmonic
function by taking the decreasing limit of A^N U. That limit is zero.

To prove this, normalize the positive A row into transition probabilities
W(s,e)/(1+c(s)). Expanding the N-step product gives:

```text
(A^N U)(s)/U(s)
  = E[ product_(j<N) r*(1+c(X_j)) ]
  <= product_(j<N) (1-beta/(K(s)+j))
  <= (K(s)/(K(s)+N))^beta -> 0.
```

The pathwise bound uses K(X_j)<=K(s)+j: only a fork adds a unit, and it adds
exactly one. Contacts, preparations and ordinary operations preserve K.
The last bound follows from log(1-x)<=-x and the integral lower bound for
the harmonic sum. It is an all-depth inequality, not an extrapolation of
the finite rational product controls.

This rejects this PARTICULAR boundary envelope. In fact, no nonzero
nonnegative harmonic h can obey h<=M U globally for any finite M: iterating
would give h=A^N h<=M A^N U->0. Other envelopes or state-dependent asymptotics
are not excluded. The calculation does not select a physical decay rate.

## 6. Why scalar continuation alone misses the quantum constraint

Reusing the old 385-state finite graph, with no new depth scan, gives an
exact non-invariance witness. Source states 6 and 7 are in the same retained
Ki/F profile class. Their outgoing row forms, after imposing all retained
target profile equalities, differ:

```text
coefficient of target profile class 48 from source 6: p40/4 > 0;
coefficient of that class from source 7: 0.
```

The exact root box gives p40/4 >= 27960521453/549755813888 > 0.
Take the indicator of target class 48. It respects every retained profile
equality, but its two A-images differ. Thus this equality subspace is not
automatically invariant under the scalar operator.

This is a witness for the stated finite profile identifications, not a
claim that all additional global covariance equations have been audited.
It suffices to reject an argument that simply quotients these profiles and
assumes a single well-defined transition row on each quotient class.
It does NOT show no particular harmonic function can satisfy the equalities.

## 7. The precise remaining constructive lemma

Event grade makes the problem acyclic. At grade n, quotient continuation
variables by all intended same-grade profile and covariance equalities.
Let x_n contain those values, J_n duplicate a value for each representative
source row, and B_n map next-grade class values to all those row sums.
Keep the distinct source equations even when their h-values are equal.

The exact target is a positive sequence:

```text
B_n x_(n+1) = J_n x_n,       x_n > 0,       x_root=1.
```

A sufficient structural theorem would supply nonempty positive cones D_n
such that every x in D_n has a y in D_(n+1) with B_n y=J_n x, beginning at
the normalized root. Positivity-preserving right extension at EVERY grade,
not merely algebraic rank or isolated feasibility, is what must be proved.
Any formulation must include the full intended covariance constraints,
not just the partial identifications in the saved finite test.

No such invariant-cone theorem is established here. A converse route would
prove that these equalities force a lower comparison incompatible with
section 4, or furnish another exact finite/asymptotic obstruction. Neither
has been established. The previous compactness/non-extinction criterion
remains valid and unresolved for the actual model.

## 8. Verification, review and programme handoff

The [new verifier](support_continuation_contact_exposure.py) and its
[saved exact ingredients](support_continuation_contact_exposure.json) check
the old exact root, source hashes, actual eight-selection words, cousin
legality, mass factors, rational probability bounds, generation mass
identities, countercontrols and the profile-row witness. There are 21
checks. The infinite exposure and product-limit proofs are the analytic
arguments above, not claims of machine verification at infinitely many
generations.

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_continuation_contact_exposure.py --verify
```

Default execution regenerates only this new gate's JSON. No old certificate
or physical parameter is fitted or rewritten. The prior finite-cone
read-only verifier also passes and retains its finite-only status.

A Sol subagent explored constructive bounds and supplied the layerwise
extension formulation and profile witness. A Luna subagent checked finite
certificates, provenance, clock/accounting caveats and contact multiplicity.
The main agent derived and checked the exposure and envelope-collapse
arguments and integrated the evidence. A proposed orientation factor and
a simplified frozen-cohort recursion were not accepted without checking:
the actual menu has one unordered contact edge, and a contact can change
more than one other pair's eligibility. Agent agreement was not used as a
replacement for either calculation.

| Premortem item | Outcome |
| --- | --- |
| Analytical first | All-depth sums and bounds precede interpretation |
| Observable | Auxiliary structural exposure, not Born rate or geometry |
| Assumptions | Fixed supplied W family, masses and routing retained |
| Algorithm artifact | Clock embedding proved equivalent to P; no physical time added |
| Scale | Tiny lower bound establishes a qualitative obstruction only |
| Alternative explanation | A positive decaying-h control blocks a universal no-go claim |
| Falsifier | Wrong cousin legality, clock scaling, row sum, or profile coefficient would defeat the respective argument |

The premortem stops the constant-comparison and maximal-envelope routes,
not the programme. The documentation skill keeps these scope boundaries
and the missing theorem explicit.

Against the [runnable-universe roadmap](runnable_tiny_universe_roadmap.md),
this completes a bounded investigation of the global-law bottleneck, not
the global-law milestone. The restricted demonstrator remains a separately
justified implementation target. Further coupled-law research should target
the positive right-extension lemma or its dual obstruction, rather than
repeat the two constructions now excluded or increase finite depth alone.
