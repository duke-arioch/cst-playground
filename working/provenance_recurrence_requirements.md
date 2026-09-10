# Provenance through repeated joins: requirements before a register

## Outcome

**15 diagnostics pass**, including expected rejection controls. The main
results are conditional requirements, not an adopted memory mechanism:

1. Finite classical tags preserved by transport and pair retention do not
   remove the positive-continuation obstruction when the unrestricted menu
   and fixed positive weights are otherwise unchanged.
2. One unbounded scalar, a merge-depth stamp, avoids the finite-endpoint step
   of that argument on the tested fork/rejoin family. A full event log is not
   necessary merely to break that step.
3. Its naive fusion update is not a closed quantum isometry. Preserving full
   input information requires an additional explicit output recording which
   input pair produced the stamp.

No result here establishes a normalized occurrence law, selects the stamp
update, or derives unlimited physical memory. The task follows the
[return-memory access audit](return_memory_access_audit.md).

## The requirement is not just "remember that a fusion happened"

The preceding obstruction used an anonymous one-carrier return after growing
to N incomparable carriers, dwelling for m transports, and fusing back. A
record proposed to evade it must do more than distinguish the first return
from the original source. It must prevent the same finite collection of
delivered return states from representing excursions of unbounded size,
unless another assumption of the obstruction changes.

For orientation, the script attaches candidate classical stamps to carriers.
T and both retaining joins carry them unchanged; a split copies the incoming
stamp into its two children. Compact fusion updates the stamp as below.
These are explicit diagnostic metadata rules, not physical registers added
to the programme.

| Candidate | Fusion update | Repeated two-child returns from 0 |
|---|---|---|
| Fusion flag | 1 | 0,1,1,1,... |
| Three-state saturated depth | min(2,1+max(a,b)) | 0,1,2,2,... |
| Three-state cyclic stamp | (1+max(a,b)) mod 3 | 0,1,2,0,... |
| Exact merge depth | 1+max(a,b) | 0,1,2,3,... |

The cyclic rule is just that explicit update; it is not asserted to compute
the true merge depth modulo three on arbitrary trees. All four metadata
rules preserve the chosen T/Kc self-pattern birth and commute on disjoint
inputs. The finite census checks 44 contexts and 598 independent squares
for each rule. Those are classical update/endpoint checks, not a full quantum
composition certificate for an implemented memory register.

## Finite-tag extension of the obstruction

Assume a finite classical alphabet on each live carrier, unchanged by T and
K, with deterministic S/F updates. Keep all the previous operations enabled,
fixed positive type weights, and strictly positive finite continuation values
H_n depending only on the anonymous active pattern and delivered tags.
No archived provenance or quantum density state is supplied to H_n.

At a maximal owner, T or Kc still preserves the entire tagged active state.
Therefore L=delta I+B, B>=0, with delta=min(tau,kappa_c)>0. The same
cut-consistent auxiliary-word variance argument from the
[grade-dependent obstruction](grade_active_continuation_obstruction.md)
gives log-convexity of H_n at every reachable tagged one-carrier state.

For each N choose a positive-weight excursion from the initial state to N
incomparable carriers and then back to one carrier. Dwell transports do not
change any stamp. Let its final stamp be j_N. There are finitely many possible
j_N, so some j is the endpoint for an unbounded sequence of N values.

Choose a grade n_j at which that tagged one-carrier state is reachable. Its
positive finite ratio

```text
R_j = H_(n_j)(one,j) / H_(n_j+1)(one,j)
```

and log-convexity imply

```text
H_k(one,j) >= H_(n_j)(one,j) / R_j^(k-n_j),   k >= n_j.
```

For any fixed excursion of length ell_N and weight W_N ending at j, its N^m
dwell schedules give

```text
H_0(initial) >= W_N (N tau)^m H_(ell_N+m)(one,j)
              >= C_N (N tau/R_j)^m,
```

where C_N is strictly positive and independent of m. Choose an N in the
unbounded endpoint-j subsequence with N tau>R_j, then increase m. The right
side exceeds finite H_0(initial), a contradiction.

The final tag need not equal the initial tag. That is why merely avoiding a
literal first return is insufficient. This is an analytic finite-alphabet
argument, not an extrapolation of the three example tags.

Scope matters: this is not a theorem against all finite-dimensional coherent
quantum memory, all transport-changing tags, tag-dependent primitive weights,
changed enabling, or history-dependent laws. A finite quantum Hilbert space
contains continuously many nonorthogonal states; the finite-classical-value
pigeonhole argument alone does not cover it. None of these alternatives is
certified as a solution here.

## A compressed unbounded candidate: merge depth

For delivered integer stamps define

```text
T:       k -> k,
K:       keep both stamps,
S:       k -> (k,k),
F:       (a,b) -> 1+max(a,b).
```

The stamp increases along a chain of fusions, not with every birth. Pure
transport does not advance it. Its update uses only the supplied incoming
stamps; it does not query the global past. This makes it a candidate local
summary, not a derived clock or physical time variable.

Starting from stamp zero, split to N carriers without fusion and then merge
them all. The final stamp is the height of that binary fusion tree. In
particular it is at least ceil(log2 N), hence cannot remain in a fixed finite
alphabet as N grows. Balanced fusion attains that bound; a comb-shaped tree
has depth N-1. The script checks both shapes for N=2 through 16.

Depth is not total fusion count: merging four leaves uses three fusions in
both shapes but produces depth two or three. Different fusion trees are not
asserted to be refoliations of one complete causal history, so no unproved
associativity identification is imposed.

This candidate removes the finite-endpoint premise for these excursions. It
does not prove that every problematic history is distinguished, that the
summary is dynamically sufficient, or that a positive H_n family exists.

## Quantum and resource audit: taking a maximum is not free

Suppose each incoming neutral stamp has basis values 0,...,K-1, while the
outgoing stamp m is required to be 1+max(a,b). For a fixed m, the number of
ordered input pairs giving that value is

```text
|{(a,b): 1+max(a,b)=m}| = m^2-(m-1)^2 = 2m-1.
```

The bare linear map |a,b> -> |m> identifies orthogonal inputs. For example,
the normalized state (|0,1>-|1,0>)/sqrt(2) maps to zero. It is not an
isometry and cannot be the entire deterministic closed evolution.

A channel can compute the classical maximum while discarding information,
but its dilation still has an environment. A full-input information-preserving
map with the prescribed pure output stamp must instead have the form

```text
|a,b> -> |1+max(a,b)> |r_m(a,b)>_E,
```

where the environment states are orthogonal within every fixed-m fiber.
Thus dim(E)>=2K-1. This bound is attained by assigning an index to the input
pairs within each fiber and reusing the indices for different m. The script
checks isometry and complex-reference recovery for K=2,3,4,8, with required
environment dimensions 3,5,7,15.

This is an additional neutral provenance factor. The native incoming edges
already record the incoming charges, not these newly hypothesized neutral
stamps; at fixed charges they do not supply the missing stamp multiplicity.
The finite K values are input windows for a resource calculation, not a
proposed fundamental capacity cap. No placement, retirement or later access
rule for E has been installed.

Stamp copying at a split is different: |k> -> |k,k> is an isometry on a
declared basis. It does not clone arbitrary states. A uniform superposition
becomes an entangled pair, with each child having purity 1/K. Including a
K-dimensional neutral stamp on each regular charged carrier changes live
dimensions from 9K to 81K^2 at a split. The extra capacity factor is 9K,
apart from the fresh native edge. This cost cannot be hidden by calling the
stamp classical.

## Resulting requirements, not a selected design

A provenance-carrying proposal now needs to specify:

1. Which return histories its accessible states must distinguish, and whether
   the required alphabet stays bounded under arbitrarily large excursions.
2. How the stamp is physically encoded and delivered, including its gauge
   representation and the extra live capacity at a split.
3. What retains the input-pair information lost by any many-to-one summary at
   fusion, and where that output remains accessible or inaccessible.
4. Whether the resulting occurrence weights actually normalize and agree
   across cuts and independent orders. Passing the first three is not the
   fourth.

## Premortem and next step

| Check, in order | Status | Note |
|---|---|---|
| 1. Analytic first | CLEAN | Finite-endpoint recurrence and fusion-fiber dimensions are proved before interpreting the numerical controls. |
| 2. Observable | CLEAN | Delivered classical tag values are distinguished from formal handles and inaccessible environments. |
| 3. Assumptions | FLAG for adoption | The max-depth rule, unbounded stamp capacity and new neutral environment are supplied choices. |
| 4. Algorithm artifact | CLEAN | Balanced/comb schedules demonstrate different fusion histories, not a scheduling-derived clock. |
| 5. Scale | CLEAN | The finite-tag proof has an unbounded-N argument; the quantum bound is exact. |
| 6. Alternative explanation | CLEAN | Fibers of a many-to-one summary explain the missing quantum information. |
| 7. Falsifier | CLEAN | A failed tagged self-birth, finite-endpoint argument, fiber count or isometry would invalidate the relevant claim. |

The flag blocks promoting a max-depth counter to a fundamental decoration.
It also blocks treating the metadata census as a complete physical model.
No record, environment, tag-controlled selector or capacity rule is adopted.

If this candidate is pursued, the next bounded test is the full charged
split-and-fusion composition with the neutral stamp and its explicit fusion
environment retained. That would test delivery and information preservation
on one declared signature. It should precede any claim that provenance fixes
the occurrence equations; those remain unsolved.

## Reproduction

Run `python working/support_provenance_recurrence_gate.py`.
[Script](support_provenance_recurrence_gate.py),
[certificate](support_provenance_recurrence_gate.json).

The metadata layer reuses the existing uncapped menu/step functions. The
neutral-register linear maps are new standalone candidate controls, not
changes to the adopted charged maps. Upstream certificates and sources are
checked/hashed. Nothing is deleted, reset or newly published in the model.

Follow-up: [charged provenance composition](charged_provenance_composition.md)
passes 16 diagnostics with all stamp and environment factors retained. A
diagonal-first fiber encoding preserves local stamp coherence on split-copy
inputs; the earlier lexicographic encoding is also globally isometric but
dephases that reduced stamp. Neither encoding selects an occurrence law.
