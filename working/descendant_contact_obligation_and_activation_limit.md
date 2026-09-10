# Descendant-transmitted contact: fair fulfillment, unresolved activation

Date: 2026-09-09. Conditional research construction, not adopted into the
runnable baseline.

## Result

A pending contact can survive splitting by passing to a descendant, without
breaking normalization or independent-event order consistency. Under the
explicit law below, every supplied obligation is fulfilled almost surely.
Every fixed live carrier version also eventually participates.

This solves a different problem from fairly creating those obligations.
Attaching this terminal process to the earlier two-pair Ki/F preparation
still fails: the continuation after Ki differs from that after F in precisely
the prefix sum that determines eventual participation of the other pair.
Additional pre-decision memory alone cannot repair this fixed contract.

The positive result requires a new S routing rule. It is not a consequence
of the old paired-context routing, and does not establish spontaneous link
creation, recurrent interaction supply, physical pressure or geometry.

## 1. Supplied boundary and routing

Each live carrier has its own singleton scheduling context, with positive
budget m. The budgets sum to one. Supply a finite matching of carriers:
each carrier belongs to at most one pending contact. Matched owners must be
causally incomparable. Supply 0<p<1 and uniform child inheritance.

Keep the existing native quantum maps, charge profiles and retained event
records. In particular, S remains the coherent nine-way charge decomposition,
and the active contact effects obey (2/3)E_Ki+(1/3)E_F=I. Scheduling budgets
are auxiliary law data, not charge or a derived physical quantity.

For an edge with endpoint budgets a and b:

| Event | Scalar coefficient multiplying the native map | Scheduling continuation |
| --- | --- | --- |
| S on matched endpoint of budget m | (1-p)m | Two singleton children, each m/2; either child inherits the edge with probability 1/2 |
| Ki on the edge | (2/3)p(a+b) | Delete edge; two unlinked singleton contexts, each (a+b)/2 |
| F on the edge | (1/3)p(a+b) | Delete edge; one unlinked singleton context of budget a+b |
| S on an unmatched carrier of budget m | m | Two unmatched singleton children, each m/2 |

The coefficients are not individual Ki/F outcome probabilities; those also
include the unchanged quantum effects. No other events have positive support
in this law, although the native legal menu is larger.

S previously kept its outputs together in a paired context. Separating them
here is an explicit modelling decision. Inheritance is represented by a
posterior over matchings: it does not measure the children's charges, append
a physical child-choice record, or replace the coherent S map by sampled
charge alternatives. All components offering an event share its physical
map and budget update, so scalar posterior updating is valid.

This construction excludes coowned seed edges. Splitting one endpoint of a
coowned pair makes its descendant comparable with the untouched endpoint,
where the proposed Ki/F contact is illegal. In particular, contact's coowned
outputs cannot simply be linked again under this rule.

## 2. Complete law and independent-event consistency

For each matching component, a linked block contributes total effect

    [(1-p)(a+b) + p(a+b)] I = (a+b) I.

An unmatched singleton contributes mI. Summing the disjoint blocks gives I.
Convex mixtures over matchings inherit this normalization for every input
density matrix, including entangled inputs with old records.

The only disjoint events within one linked block are its two endpoint splits.
Their scalar product is (1-p)^2 ab in either order. The two independent
inheritance choices produce the same four descendant edges, each with weight
1/4. Events in distinct blocks preserve one another's data and coefficients;
their routing updates commute. Contact overlaps both of its own endpoints,
so it has no additional disjoint partner inside that block.

Splitting an endpoint preserves its incomparability with its partner. No
event on disjoint carriers can invent a pending edge between two untouched
carriers. Consequently unsupported disjoint native comparisons remain zero
in both orders. The native causal states agree after exchanging the birth
labels of the two independent events. Their fixed positive-root charge maps
agree as well, with all archive records retained.

These are identities between transition kernels, including the updated
matching posterior, not just row sums or endpoint pictures. Therefore the
joined histories have the same complete continuation. Closure under every
supported update and these local identities give the law at arbitrary finite
history length. The finite regression census below checks the implementation;
it is not the basis of an extrapolation to all lengths.

## 3. Two precise participation guarantees

Fix a live carrier version with budget m>0. Until an event consumes that
version, its budget is unchanged and its S coefficient is at least (1-p)m.
Its probability of surviving n more global event steps without consumption
is thus at most [1-(1-p)m]^n. It participates almost surely. This statement
does not give a uniform lower activity bound across arbitrarily small newborn
budgets.

Now follow one supplied obligation through its inherited endpoints. At any
stage its current block has mass M=a+b>0. Events outside that block leave M
and its total effect MI unchanged, so the next block event occurs almost
surely. Conditional on that event, contact has probability p and transfer
has probability 1-p, independently of the quantum payload. After transfer,
the new block again has strictly positive mass.

Hence

    Pr(no contact in N selections of this obligation's block) = (1-p)^N.

The number of transfers before contact is geometric. Each finite sequence
of stage waits finishes almost surely; therefore contact occurs after a
finite number of global events almost surely. A finite collection of supplied
obligations is all fulfilled almost surely. The matching posterior is a
marginal of this auxiliary construction, so the same fulfillment statement
holds without introducing an observable matching register.

The geometric tail counts block selections, not global events or physical
time. After n transfers, M_n >= M_0/2^n, giving the sufficient bound

    E[global events to contact] <= 1 / [M_0(2p-1)]  for p>1/2.

No divergence claim is made for p<=1/2; the almost-sure proof holds for every
0<p<1. The p=0 regression is only a normalization and ordering control and
has no contact-fulfillment guarantee.

An obligation is transmitted by a matched split and deleted by contact.
None is created. Thus this is fair use of a finite supplied interaction
resource, not an inexhaustible source of newly forming seams.

## 4. The earlier fair-activation gate still fails

Retain the early support and balanced scalar profile contract of the
[previous preparation test](continuation_aware_release_and_fairness.md#6-why-memory-alone-cannot-make-the-fixed-terminal-law-fair),
but replace its post-decision process by this inherited-edge law. After both
decisions, require one cross edge, uniformly selecting a descendant from
each family. Before the remaining original decision, only the already-decided
family may evolve besides that decision itself.

Let A's total family budget be a, the other family's budget b=1-a>0, and its
one matched A carrier have budget m. Define Z(m) as the sum of weights of all
A-only prefixes in the prescribed post-decision law, including the empty
prefix. Prefixes are not mutually exclusive outcomes, so Z may exceed one.

Unmatched A splits have aggregate coefficient a-m and leave m unchanged.
A matched split has coefficient (1-p)m and changes m to m/2. Summing the
complete coherent S instruments reduces these operations to scalar effects:

    Z(m) = 1 + (a-m) Z(m) + (1-p)m Z(m/2),
    Z(m) = [1 + (1-p)m Z(m/2)] / (b+m).

The total probability of an event touching the opposite family is b+pm>=b,
so 0<Z(m)<=1/b. This provides a uniform tail bound without a finite-history
cutoff. The result is unchanged by the uniform choice of which carrier of
the opposite family is matched.

### Strict branch-size dependence

Put x=m/b and D(x)=1-b Z(bx). The recursion becomes

    D(x) = x[p+(1-p)D(x/2)]/(1+x).

The bounded solution is the limit of zero-tail iterations; the recursion
contracts tail differences by at most 1-p. Each iterate is nonnegative and
increasing in x. Comparing the recursions at x and x/2 therefore gives

    D(x)-D(x/2) >= p*x/[(1+x)(2+x)],
    Z(m/2)-Z(m) >= p*m/[(b+m)(2b+m)] > 0.

After F_A the selected endpoint has budget a; after Ki_A it has budget a/2.
The earlier independent-order identities require the same combined remaining
decision coefficient u after both outcomes. Commuting that decision across
every finite A-only prefix, and summing its possible first positions, gives

    Pr(the remaining original decision eventually occurs) = u Z(m).

Fair preparation would thus require both u Z(a)=1 and u Z(a/2)=1. The strict
gap rules this out. This argument allows arbitrary pre-decision memory
subject to the stated support, terminal process and scalar-map comparisons.
It does not exclude different early events or obligation representations.

For a=b=p=1/2, certified rational intervals give

    Z_F  = 1.4078565459079808...,
    Z_Ki = 1.631426183631923... .

Each interval has width below 10^-12, and they are separated by more than
the analytic lower bound 1/6. Twelve recurrence substitutions propagate the
whole admissible tail interval [0,1/b]; these are certified bounds on the
infinite sum, not a twelve-generation simulation approximation.

Fair fulfillment after an obligation exists and fair attachment to the
earlier decisions are therefore genuinely different requirements. The new
law satisfies the former but does not resolve the latter.

## 5. Reproduction and audit

[Verifier](support_descendant_contact_obligation.py) and
[exact certificate](support_descendant_contact_obligation.json).

Fourteen named checks pass. Fifty-three fixtures cover 4,218 native disjoint
comparisons: 598 positive and 3,620 zero, with 60 balanced contact pairs.
Direct positive-root checks cover 7,371 input columns and 19,683 nonzero
entries across two endpoint transfers, contact with a remote split, and two
separate contacts. The fixed positive-root convention and disjoint output
supports permit these exact squared-entry comparisons to certify the maps,
not merely their classical outcome distributions.

An actual neutral-input S_A then Ki(B,S0(A)) history has probability 5/216
for initial budgets 1/3 and 2/3 at p=1/2. It consumes the inherited obligation
and retains the old, split and contact records. Splitting both original
endpoints leaves four possible single-edge matchings, each with posterior
weight 1/4. Previous certificate source hashes remain unchanged.

Run from the repository root without Python -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_descendant_contact_obligation.py
```

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical test first | CLEAN | Block identities, geometric tail and prefix recursion settle the claims without a long simulation |
| 2. Defined observable | CLEAN | Current-carrier participation, obligation fulfillment and original-decision completion are separate event-history properties |
| 3. Declared assumptions | CLEAN for conditional law | Singleton S routing, incomparable seed matching, p and child inheritance are supplied, not derived |
| 4. Order artifact | CLEAN for conditional law | Full posterior joins and native maps agree; no scheduling cutoff establishes fairness |
| 5. Effect size | CLEAN | Exact geometric tail and a strict analytic prefix gap replace empirical trends |
| 6. Simplest explanation | FLAG for fair preparation | Single-endpoint budget halving still changes the continuation needed by the original decision |
| 7. Falsifiability | CLEAN | A failed join, nonvanishing obligation tail or equal prefix sums at p>0 would contradict the corresponding claim |

The premortem stops adoption as a fair preparation mechanism. The separate
conditional terminal law remains a positive result. Following the
documentation skill, both outcomes and the changed routing contract are
recorded together; the runnable baseline is unchanged.

## 6. Next research gate

The remaining issue is not forgetting an obligation on release: this law
does remember it. It is representing the obligation by one carrier whose
budget halves under a branch-changing decision.

The next focused question is whether an obligation can belong to an entire
descendant family, with a conserved aggregate interaction budget, while its
actual contact still consumes only native local inputs. That needs a fresh
normalization, overlap, posterior-join and preparation-prefix analysis.
It is a candidate, not a demonstrated fix. Changing the early event support
is a separate alternative. Neither is selected here, and neither establishes
that events autonomously create their own initial compatibility questions.
