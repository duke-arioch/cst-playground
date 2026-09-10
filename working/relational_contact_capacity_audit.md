# Relational contact capacity: alternatives versus joint commitments

Date: 2026-09-09. Exact analytic consequence and regression audit of the
[existing pending-contact construction](joint_pending_contact_completion.md).
This is a separate candidate, not a modification of the runnable atomic law.

## Result

The existing construction permits arbitrarily many possible partners at a
supplied finite boundary. What it limits is the joint allocation of pending
contacts, not the size of the population or the degree of its possible-contact
graph. These are different notions of connectivity.

Pairwise admissibility and even a normalized one-step event row do not suffice
to realize such an allocation. A three-carrier counterexample detects a joint
capacity obstruction that individual carrier checks miss. This obstruction
is specific to the matching construction, not a theorem excluding every
possible quantum continuation law.

This sharpens the user's conceptual-pressure analogy: competing relational
possibilities are a meaningful object to study. It does not identify a
mechanical pressure, derive a cohesion threshold, or supply a similarity metric.

## Supplied ingredients and definitions

Start with N singleton contexts with positive budgets m_i summing to one.
Assume their owners are mutually incomparable so every pair is native-legal.
The tested boundary is a supplied antichain; no seed history or probability of
reaching this boundary is asserted here. Let 0 < p < 1 be the supplied contact
parameter. Tests use p=1/2 solely as a diagnostic control.

A matching M is a collection of pairs with no repeated endpoint. The existing
law supplies a probability distribution over such pending matchings. This
is a decomposition of the law, not an extra physical record or coherent
superposition of matchings. Write x_ij = Pr(ij belongs to M).

Three distinct quantities matter:

- Possible partner degree: number of j with x_ij > 0.
- Joint pending capacity: how many pairs can belong to one matching.
- Immediate contact probability: probability that the next event is a
  pending cross-contact, summed over its Ki and F outcomes.

Pending pairs are commitments in this representation, not assertions that
the corresponding physical events happen simultaneously.

## Exact event probabilities

A matched singleton i has release/split coefficient (1-p)m_i; an unmatched
singleton has coefficient m_i. Marginalizing gives

    P(S_i) = m_i [1 - p sum_j x_ij].

The combined Ki/F sector for pair ij has probability

    q_ij = p (m_i + m_j) x_ij.

Its scalar Ki and F coefficients are respectively 2q_ij/3 and q_ij/3.
The native effects satisfy (2/3)E_Ki + (1/3)E_F = I, so their aggregate q_ij
is independent of the quantum payload even though the individual outcomes
need not be. Thus these formulas describe actual aggregate probabilities,
not just a sum of scalar coefficients mistaken for an operator identity.

Normalization follows directly by counting each endpoint contribution once:

    sum_i P(S_i) + sum_{i<j} q_ij = sum_i m_i = 1.

## Joint constraints: the triangle witness

Every pending matching obeys these bounds, hence so does its expectation:

    x_ij >= 0,
    sum_j x_ij <= 1,
    sum_{ij contained in U} x_ij <= floor(|U|/2) for every subset U.

The last bound follows because internal edges use two distinct members of U.
For odd U it can be stronger than adding the individual endpoint bounds.
No sufficiency theorem for these inequalities is needed or claimed here.

For three carriers A, B, C, propose x_AB=x_AC=x_BC=1/2. Each carrier has
incident sum one, so every endpoint check passes. With equal budgets the
formulas above even produce a positive normalized one-step operator row.
But the proposed expected number of pending edges is 3/2, while every
matching on three carriers has at most one edge. No matching prior can
produce those marginals. This is a representation failure, not an example
of the system physically entering an inconsistent state and then repairing it.

By contrast, the uniform prior on the three one-edge matchings has x_ij=1/3
and is already covered by the positive continuation construction.

## Arbitrarily many alternatives, diluted probability

For any finite N>=2, put a uniform prior on the maximum matchings of the
complete graph. Each matching contains nu=floor(N/2) edges. By permutation
symmetry every pair has the same marginal, and summing the marginals gives

    x_ij = floor(N/2) / choose(N,2)
         = 1/(N-1) for even N, or 1/N for odd N.

All pairs are positive: every carrier has N-1 possible partners. With equal
budgets m_i=1/N,

    q_ij = (2p/N) x_ij,
    P(any pending contact next) = 2p floor(N/2)/N.

The total is p for even N and p(N-1)/N for odd N. Each individual pair
receives order N^-2 probability, without any population cutoff. Conditional
on some contact occurring, the complete-graph pairs are equiprobable.
This all-finite-N result follows analytically from symmetry and the inherited
mixture construction; tests through N=8 are regression examples, not its proof.

## Topology and budget allocation both matter

For a candidate graph G and equal budgets,

    P(any pending contact next) = (2p/N) E[|M|] <= (2p/N) nu(G),

where nu(G) is its maximum matching size. The bound is attained by a prior
supported on maximum matchings. Requiring positive weight on every edge may
require other matchings when some edges belong to no maximum matching.

A star with N-1 leaves has nu=1. A uniform prior on its spokes therefore
gives total contact probability 2p/N, despite the center's N-1 possible
partners. This is a shared-endpoint bottleneck. However, assigning budget
1/2 to the center and 1/[2(N-1)] to each leaf changes that total to

    p [1/2 + 1/(2(N-1))],

which tends to p/2. The apparent bottleneck is not solely a population-size
effect: supplied topology and activity budgets matter. These budgets are not
a derived physical resource or a sociological measure of cohesion.

## A precise, limited version of events as questions

An observed event conditions which pending alternatives remain possible.
For N=4, equal budgets and the uniform prior on the three perfect matchings,
observing Ki_AB identifies the component containing AB and CD, consumes AB,
and leaves CD pending. At p=1/2 the CD contact-sector probability changes
from 1/12 to 1/4. The AB/CD independent-order probability products nevertheless
agree, as do the updated contexts and posterior.

This gives a mathematical reading of 'an answer changes the next available
questions': conditioning changes the operative continuation. It is not
literal questioning, an observer measurement protocol, a signal across a
derived distance, or creation of a previously impossible contact. CD already
had positive probability. Posterior change alone is not a physical message.

## Verification and scope

Run `python working/support_relational_contact_capacity.py` from the repo root.
The [audit script](support_relational_contact_capacity.py) emits the
[exact certificate](support_relational_contact_capacity.json).

The 36 named checks pass, including prior certificate/direct-source hashes,
the native column audit, all 81 local pair-effect columns, exact complete-graph
formulas and every subset bound for N=2 through 8, the triangle countercontrol,
and equal/unequal-budget stars. Eighteen selected positive disjoint-event
squares compare exact scalar products, contexts, posteriors and causal shapes.
Full native-menu audits on the N=3 and N=4 fixtures check 108 disjoint squares:
51 positive and 57 zero. Full quantum consistency is inherited from the
existing common-map mixture construction, not inferred from scalar tests alone.

This audit does not replace the previous all-length proof or rerun its entire
fixture census. It does not establish a seed-generated prior, recurrent
cross-contacts, accessible observers, emergent geometry, or a preferred p.

## Next research gate: event-generated contact supply

The remaining gap in the seam analogy is generative, not a larger-N census.
This construction only deletes pending edges. Its initial N singletons can
produce at most floor(N/2) pending cross-contacts, regardless of later ordinary
context births. Ordinary internal interactions are not included in that bound.

A proposed seam mechanism must explain how an existing event can create new
cross-contact possibilities while preserving a normalized joint continuation.
Start with the smallest birth/contact overlap, not an imposed group-size
threshold. The existing certificate already rejects naive rematching and
sudden boundary activation by unequal independent-order products.

The next bounded calculation should allow the new contact, its competing
release weights, and its continuation update to be solved together. Require
both event orders to agree at the full-instrument level, with old records
retained. A positive local solution would be only a patch until it extends
consistently to all reachable boundaries; a contradiction must name which
restrictions it actually excludes. Do not modify the runnable baseline until
that extension is established.
