# From finite existence to a preservation theorem: the missing contract

## Result and status

The positive sixth-grade witness survives a new exact audit. It defines a
normalized conditional probability measure on the finite growth histories,
not merely a list of positive endpoint weights. Its interpretation and
the remaining all-depth question can now be stated more precisely.

There is **no all-depth positive construction in this document**. The new
work consists of a probability ledger, an exact native nonconvexity control,
and a conditional diagonal-limit argument identifying what a preservation
proof must supply. The limit argument is elementary mathematics specialized
to the existing equations, not a claim of a new general theorem.

[Script](support_frontier_preservation_contract_gate.py),
[compact audit certificate](support_frontier_preservation_contract_gate.json),
and [the constructive sixth-grade result](frontier_joint_earlier_audit.md).
No seventh-grade endpoints are constructed. No rule or saved H table changes.

## 1. What the finite witness actually measures

Retain the native unit-weight T/S/Kc/Ki/F menu, full operation-marked archives
and the fixed four-event prepared boundary B. Grades count births above B.
The saved potential is H(B)=6, not one. The transition probabilities are

```text
p(a | X) = H(X_a)/H(X).
```

Harmonic normalization makes their sum one. Along any particular legal
growth history from B to X the product telescopes to H(X)/H(B). Two different
birth orders reaching the same marked endpoint have the same history
probability, but remain two histories when aggregating probability.

Let m(X) count action histories from B to X, including action multiplicity
when distinct actions have the same canonical endpoint. Then

```text
P(endpoint X | B) = m(X) H(X)/6,
sum_{X at grade n} m(X) H(X)/6 = 1.
```

The last equality follows by induction from m(B)=1 and harmonic normalization;
the script also verifies it exactly at every saved grade.

| Grade | Canonical endpoints | Action histories | Largest history multiplicity | Total endpoint probability |
|---|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 6 | 6 | 1 | 1 |
| 2 | 37 | 41 | 2 | 1 |
| 3 | 238 | 340 | 3 | 1 |
| 4 | 1691 | 3653 | 8 | 1 |
| 5 | 13592 | 50536 | 20 | 1 |
| 6 | 123141 | 873865 | 80 | 1 |

The raw sum of H over canonical endpoints is not a normalized probability.
The H scale is unchanged; dividing by six here only makes the conditional
probability interpretation explicit. These probabilities concern the
declared scalar growth histories, not observer publications or quantum
amplitudes.

The audit rechecks 15565 harmonic rows and all spectator generators through
grade six. The certificate records both minimum H and minimum transition
probability at each grade. Those are different quantities: the smallest
sixth-grade transition probability is
85122009893281/296187964356656076959869632. No physical significance is
assigned to the size of this constructed probability.

## 2. Convex next-layer choices do not imply convex complete histories

With the entire earlier prefix fixed, the next unknown H values obey linear
harmonic equations and linear spectator equations: the earlier factors in
each spectator comparison are fixed coefficients. Strictly positive
solutions in this one-layer space therefore form a convex set.

The exact control averages the final fifth table and its earlier reserve-half
control over their identical fourth table. Both inputs and their midpoint
satisfy every equation through grade five.

For prefixes in which adjacent layers both vary, a spectator condition is
quadratic:

```text
H(X_bc) H(X_a) - H(X_ac) H(X_b) = 0.
```

If A and B each satisfy it, their mixture H_t=(1-t)A+tB has residual

```text
t(1-t) [A_bc B_a + B_bc A_a - A_ac B_b - B_ac A_b].
```

There is no general reason for the bracket to vanish. This is not just a
formal concern: average the final valid fifth prefix and the original saved
valid fifth prefix, both sharing grades zero through three but having
different fourth tables. Their midpoint stays strictly positive and
harmonically normalized, yet fails **3994 fifth-grade spectator generators**.
Every lower-grade generator still passes.

At the first failed comparison the exact midpoint residual is
2003001125/2308875813815592672, and its spectator odds ratio is
828265770578926/475415890598251 rather than one. The certificate stores all
four entries from each input and verifies the cross-term identity directly.

Therefore arbitrary convex mixing cannot be used to repair complete
prefixes while assuming spectator compatibility is preserved. This does not
mean probabilistic mixtures are impossible; it means such mixtures can lie
outside this particular scalar spectator contract. A convexity failure is
not itself a physical impossibility theorem.

This sharpens the earlier warning that central/harmonic mixtures do not
automatically supply spectator odds. It does not propose a new mechanism.

## 3. What can survive a limit without convexity

Normalize the potential mathematically as W(X)=H(X)/H(B); do not change the
stored H values. For a nonnegative harmonic table W(B)=1 and every reachable
coordinate lies in [0,1], because each child weight is at most its parent's.
The native menu is finite at each finite state, so there are finitely many
archives at each grade and countably many in total.

Fix a particular earlier prefix P. This might be only the originally fixed
grades zero through three, or it might be the entire new sixth-grade table.
These are different extension questions and must not be conflated.

Suppose that for every finite horizon N there exists a table extending that
same P, with nonnegative W, harmonic equations, and the cross-multiplied
spectator equations satisfied through N. Then there is an infinite
nonnegative solution to those equations extending P.

### Direct diagonal argument

1. Take solutions at horizons tending to infinity. Every fixed finite
   prefix is a vector in a bounded closed cube.
2. Select a subsequence converging at grade one, then a further subsequence
   converging through grade two, and so on. Take the diagonal subsequence.
3. Every fixed coordinate now has a limit. Each harmonic and spectator
   equation contains finitely many coordinates and is polynomial, so it
   survives that limit. The fixed prefix survives as well.

No averaging and no convexity are used. The finite witness tables need not
have been selected consistently with one another, but they must obey the
same model and extend the same fixed P. This is a conditional implication;
we have not established feasibility at every horizon for either choice of P.

There is an essential scope restriction: at zero weights the
cross-multiplied equations need not express well-defined odds. The result
is a nonnegative solution of the closed algebraic equations, not automatically
a full-support solution of the original positive spectator-odds contract.

## 4. Positivity at every finite horizon is not enough for full support

Strict positivity is not closed under limits. A simple logical control is

```text
0 < x <= 1/N.
```

For each finite N a positive choice exists, for example 1/(2N). But no single
positive x satisfies all horizons. The common nonnegative limit has x=0.
This example is not a native-growth counterexample; it isolates the missing
step in an invalid compactness argument.

A precise full-support criterion is available. For each fixed grade k choose
a positive number delta_k, independent of the eventual horizon N. Require
that for every N a compatible finite table extending P exists with

```text
W(X) >= delta_k  for every X at grade k <= N.
```

Under this condition the same diagonal argument produces an infinite
strictly positive solution. Conversely, any strictly positive infinite
solution supplies such a profile by taking, for example, half its minimum
W at each finite grade. Thus existence of some such fixed positive profile
and all-horizon finite feasibility is equivalent to full-support existence
in this setting.

The profile may fall arbitrarily rapidly with grade. **There is no
requirement for one common positive lower bound at all grades**, or for
the minimum transition probability to stay large. What must not happen is
that the probability of a fixed earlier allowed history is forced toward
zero as the demanded horizon grows.

This distinction matters for the sixth witness. Its small later probabilities
and small positive residual budget neither establish nor refute an infinite
extension. The question is future compatibility while retaining previously
chosen weights, not the raw size of newly appearing coordinates.

An equivalent constructive route avoids prescribing delta in advance:
exhibit nonempty families C_n of positive complete prefixes and prove that
every prefix in C_n has a positive extension in C_(n+1), without changing
its old coordinates. Recursively choosing such lifts gives an infinite
positive process. The difficult work is exhibiting and proving this property
for C_n, not naming it. No such family has been constructed here.

## 5. What the preserved structure must include

Existing work already separates three requirements for a positive next layer:

- the ratio factors must be consistent around loops;
- parents sharing a forced component must demand the same normalization;
- every remaining parent must have sufficient positive residual budget.

The earlier reserved-slack theorem constructs a positive next layer when
these hypotheses and its incidence assumptions hold. It does not prove
that the output satisfies them again one layer later. The earlier repaired
fourth table, whose forced mass is 1241/1206 for every fifth allocation,
is an explicit control against identifying finite positivity with future
admissibility. That exclusion concerns a different earlier table, not the
new sixth witness.

The desired preservation theorem must keep the whole compatibility package,
not just positive slack or a collection of already observed equalities.
Restriction of a valid prefix to a shorter one is automatic; extending it
is not. Nonlinear spectator constraints also prevent replacing that missing
extension argument with arbitrary state averaging.

One concrete next hypothesis to investigate is whether the necessary
cross-context conditions admit a bounded set of elementary overlap identities
whose validity can be propagated under append growth. This would offer a
structural induction target instead of a new numerical horizon. It is a
hypothesis, not an established reduction to local data: the full marked
archive must be retained until such a reduction is proved.

## Claim ledger

| Claim | Status | What would be needed or would falsify it |
|---|---|---|
| Positive sixth-stage scalar process | Exact finite witness, rechecked | A failed harmonic/ratio row or nonpositive weight |
| Correct finite endpoint probability mass | Exact history-multiplicity audit | A weighted mass different from one |
| Fixed-past one-layer solution set is convex | Elementary linear proof and native control | A varying earlier coefficient would invalidate the premise |
| Complete compatible prefix family is convex | Refuted | The exact midpoint counterexample already fails |
| Nonnegative all-depth algebraic solution | Conditional | Finite feasibility at every horizon with the same fixed prefix |
| Full-support all-depth spectator process | Open | A fixed coordinatewise positive profile or a genuine preserved positive family |
| Current sixth table extends to seventh | Untested | No seventh graph was built |
| Geometry, quantum dynamics or a preferred state | Not established here | Additional separately justified constructions |

## Reproduction and assumptions

Run from the project root:

```text
python working/support_frontier_preservation_contract_gate.py
```

The script hashes and preserves the three source certificates, rebuilds only
grades zero through six, verifies all finite equations, computes the history
ledger, and checks both mixture controls with rational arithmetic. It writes
only its own small audit certificate. The original graph/action semantics
and canonicalization are inherited, not independently reimplemented.

## Premortem

| Check | Status | Note |
|---|---|---|
| 1. Analytical first | CLEAN | Linearity, the mixture identity and the diagonal argument precede any new-horizon computation. |
| 2. Observable well-defined | CLEAN | Conditional probabilities include H(B)=6 and history multiplicity. |
| 3. Smuggled assumptions | CLEAN | All-horizon feasibility and a positive profile are stated as missing hypotheses, not supplied results. |
| 4. Physical vs artifact | CLEAN | Exact native controls distinguish fixed-past convexity from varying-past nonconvexity. |
| 5. Effect size | CLEAN | Exact residuals and minimum probabilities are recorded without a scaling claim. |
| 6. Simplest alternative | CLEAN | Vanishing support is explicitly separated from failure of nonnegative compactness. |
| 7. Falsifiability | CLEAN | Every preservation claim has a stated premise and a concrete failing check. |

All checks are clean for these scoped conclusions. The premortem rules out
claiming strict infinite existence from one finite success or from unqualified
compactness. The documentation distinguishes this consolidation and conditional
criterion from a new native all-depth existence result.

## Follow-up: overlap generators

The [square–cube normal form](frontier_overlap_normal_form.md) answers the
ratio-integrability part of this preservation question under the same native
menu and full-archive hypotheses. Positive earlier spectator ratios admit a
positive next ratio layer, parameterized by cube-connected square factors
and private one-maximum terminal values. The maximal-event argument also
supplies the all-size incidence hypotheses for the reserved-slack criterion.
Normalized extension still requires agreement of core demands and positive
outside residuals. Preservation of those two conditions under successive
lifts, and hence strict infinite existence, remains unproved.
