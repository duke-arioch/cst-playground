# Global balanced continuation: certified finite feasibility, unresolved non-extinction

## Honest outcome

**Global existence has not been proved or disproved for the proposed
continuation-function family.** This round produces two useful results:

1. A strictly positive solution of a nontrivial finite, free-boundary
   relaxation is certified at the old exact reference root. Normalization,
   active quantum-profile constraints and genuine seed contacts coexist
   in that test. The result is not merely a numerical residual check.
2. There is a precise global existence criterion: no reachable continuation
   coordinate may be forced to vanish as the full constraints are imposed.
   The criterion is proved below; the required model-specific limiting
   bounds are not yet established.

No global growth law, boundary state, physical rate or geometry is selected.
The old branching baseline and the released-activity local patch retain
their previous statuses.

## 1. The problem being tested

Use the sufficient family from the
[coupled-activity report](coupled_activity_obstruction_and_patch.md):

```text
w(s,e) = W(s,e)*h(s_e)/h(s), with h(s)>0.
sum_e W(s,e)*h(s_e) = h(s).
h(s_Ki) = h(s_F) for every active core Ki/F pair.
```

The first identity makes disjoint-order products telescope when h respects
the common structural endpoints. The next two identities give scalar row
normalization and cancellation of the native charge-profile terms.

W uses the old certified exact coefficients for old events and
kappa*mi*mj for native seed contacts. The present diagnostic fixes the
reference kappa to 1. This is an existence probe at one supplied reference
choice, not a derivation or tuning of a physical contact coupling. The
potential parametrization is sufficient; its exhaustiveness is not claimed.

The finite test begins at the actual single-seed-grown, charged-spectator
boundary saved by the preceding round. It contains every supported event
continuation through three additional events, imposes every row through
two events, and includes all profile equalities belonging to those rows.
This is one predeclared finite stress test, not a sequence of depth claims.

Terminal continuation values are **free variables**. They are not fixed to
one, to a presumed vacuum, or to any other evaluation state. The value at
the test source is normalized to one only to remove the overall scale of h.

Actual disjoint-event histories are identified using their event/input-owner
occurrences. No finite owner-interface quotient is imposed on h. Other
relabeling/covariance constraints and histories outside this descendant
cone are not all included, so this is a necessary finite relaxation of the
global problem, not a global sufficiency certificate.

## 2. Exact finite certificate

The generated system contains:

| Item | Count |
| --- | ---: |
| Structural states | 385 |
| Reference edges | 748 |
| Seed-contact edges | 14 |
| Row-normalization equations | 70 |
| Active-profile successor equalities | 51 |
| Variables after imposing profile equalities | 334 |
| Independent equations including source normalization | 71 |
| Merged commuting history paths | 364 |

There is a strictly positive solution. The rational certificate gives a
continuation-value lower bound greater than 0.9905018 in the chosen source
normalization. This is a bound on h, **not on event probabilities**.

The finite affine solution space has dimension 334-71=263. Strict positivity
holds in a neighborhood of the certified solution within that space. These
are finite boundary freedoms, not 263 constants of a physical theory.
The large freedom is one reason not to treat this finite success as selection
of dynamics.

### Why the rounded reference weights are not being mistaken for a law

A linear optimizer at the saved reference center supplies a proposal only.
We then round the proposed h vector and a square right-inverse block to
rational data. Let A(p)h=b be the finite equations, with p the old exact
reference root. The saved reference certificate encloses p in a rational box.

Fix all but 71 pivot coordinates. With rational proposal h0, residual R,
pivot block B and rational approximate inverse N, the verifier bounds:

```text
eta  >= ||I-N*B(p)||_infinity, uniformly over the saved box
beta >= ||N*(A(p)*h0-b)||_infinity, uniformly over the saved box
correction <= beta/(1-eta).
```

It checks eta<1 and that the correction is smaller than every proposed h
coordinate. Thus an exact positive correction exists at the certified p.
The argument also certifies full row rank of the selected block; it does
not rely on a numerical rank threshold for acceptance.

The robustness assertion concerns the displayed linear system over the
reference box. Not every point in that box is a valid physical reference
law. At the actual certified root, the old Ki/F ratios and row identities
hold, making the profile equations the appropriate quantum constraints.

A separate read-only verification mode reconstructs the equations and
checks the saved rational certificate without rerunning the optimizer.
It passes. The old source and certificate hashes are also checked.

## 3. Why finite positivity does not settle the global question

The verifier includes a small independent countercontrol. It is **not**
claimed to occur inside the causet model.

Consider nonnegative continuations on the graded graph:

```text
A_n -> A_(n+1)    weight 1
A_n -> B_(n+1)    weight 1
B_n -> B_(n+1)    weight 1
```

Normalize h(A_0)=1. The equations require:

```text
h(B_n)=b
h(A_n)=1-n*b.
```

At every finite cutoff N, choose b=1/[2(N+1)]. Every retained coordinate is
strictly positive and all retained equations hold. But there is no globally
strictly positive solution: b>0 eventually makes h(A_n) negative.

More precisely, the maximum feasible value of h(B_1) at cutoff N is 1/N.
It tends to zero. A nonnegative global limit exists with all B coordinates
zero, but it deletes the A-to-B branch. It is not a strictly positive
realization of the required support.

This illustrates the gap that a larger finite pass cannot close by itself.
The countercontrol checks exact rational finite examples and the extremal
1/N bound. It is a safeguard against interpreting the present finite
certificate as a global existence theorem.

## 4. An exact global non-extinction criterion

Fix the reference coefficients and the complete intended set of row,
profile and structural-covariance equations. The states reachable from the
initial seed are countable, and each row has finitely many positive
reference coefficients. Normalize h(root)=1.

For each reachable state s, choose one finite positive reference path from
the root to s, and let P_s be its weight product. Nonnegative row solutions
obey:

```text
0 <= h(s) <= U_s, where U_s=1/P_s.
```

This follows by repeatedly retaining just the chosen positive summand of
each row. The bounds may depend strongly on s; no uniform global bound or
preferred terminal state is assumed.

Let C_N be a nested exhaustion by finite constraint sets, with source
normalization and these coordinate bounds, imposing **nonnegativity** so
that the sets are closed. Include all required row, profile and covariance
equations eventually. For every state s present in the exhaustion define:

```text
M_N(s) = max {h(s) : h satisfies C_N}.
```

Once s is included, M_N(s) is nonincreasing as constraints are added.

**Criterion.** A globally strictly positive solution exists if and only if:

1. every finite constraint set is feasible; and
2. for every reachable s, the limit of M_N(s) is strictly positive.

### Proof

Necessity is immediate: any normalized positive global solution is feasible
at every finite stage and supplies a fixed positive lower bound on M_N(s).

For sufficiency, bounded coordinates permit a diagonal convergent
subsequence of solutions to the nested finite problems. Every individual
equation involves finitely many coordinates and is eventually imposed, so
the limit satisfies all equations and is nonnegative.

Now protect one state s. If the limiting M_N(s) is positive, choose finite
solutions attaining those maxima and take a diagonal limit. This gives a
normalized nonnegative global solution h^(s) that is positive at s.

Enumerate the states s_1,s_2,... and form a convex combination of these
solutions with strictly positive summable coefficients, for example
2^(-i), i>=1. Each coordinate is bounded by its U_s, so the series converges
coordinatewise. Finite row/profile/covariance equations are preserved by
the mixture, the root remains one, and every coordinate is strictly
positive because its own protecting solution has positive coefficient.
This proves the criterion.

The criterion does not require a common lower bound for all states or a
single predetermined collection of terminal h values. Conversely, a bound
that deteriorates to zero as N grows is not sufficient. Protecting only
one contact state would also not prove positivity at all reachable states.

## 5. Where that leaves this programme

The finite certificate establishes compatibility in a tested cone; it does
not provide the model-specific non-extinction bounds in section 4. Nor has
this round found a finite infeasibility certificate or an asymptotic
extinction argument for the actual model.

Accordingly, the all-state positive-h problem remains **open**. The next
mathematically decisive work is an all-depth comparison or invariance
argument controlling these coordinate maxima, or a dual bound showing that
a required coordinate is forced to zero. A first protected contact sector
would need an additional argument propagating positivity to all states.
Increasing a depth cutoff without such an argument would not answer the
global question.

This is progress in verification and in identifying the missing theorem,
not completion of the joint law. It would be misleading to promote it as
derived dynamics, a continuum result, or a quantum-gravity construction.

## 6. Reproduction and premortem

[Generator and verifier](support_global_continuation_probe.py),
[saved rational certificate](support_global_continuation_probe.json).

Read-only verification, using existing dependencies and no -O:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_global_continuation_probe.py --verify
```

Without --verify, the script rebuilds the numerical proposal and rational
certificate. Optimization chooses a finite feasibility witness, not physical
parameters or an adopted boundary state.

| Premortem check | Status | Note |
| --- | --- | --- |
| Analytical first | CLEAN | Global compactness/non-extinction argument accompanies the finite probe |
| Observable | CLEAN | Continuation feasibility is not interpreted as an event rate or geometry |
| Hidden assumptions | CLEAN | Free boundary, chosen reference kappa and omitted covariance constraints stated |
| Algorithm artifact | CLEAN | Acceptance uses rational perturbation bounds, with a read-only verifier |
| Effect size | CLEAN | Certified finite positivity is not extrapolated to an all-depth margin |
| Alternative explanation | CLEAN | A large finite feasible set can still lose support in the limit |
| Falsifiability | CLEAN | Exact extinction countercontrol demonstrates the missing global test |

The premortem prevents promotion of a finite pass to a global law. The
documentation skill keeps the certificate, global criterion and unresolved
model-specific existence question separate. No physical assumptions or old
certified baseline files are changed.
