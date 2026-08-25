# Weyl/incidence braided-interchanger gate

## Verdict

The existing \(\mathbb Z_3^2\) Weyl and causal-incidence symmetries do not supply
a braid that repairs the marked singleton/pair Hesse square.

\[
\boxed{\text{exact symmetry-derived braids}=0.}
\]

The search was deliberately finite and non-vacuous.  It included:

- all nine magnetic translations of each \(\mathbb Z_3^2\) cycle coordinate;
- all six certified theta-path basis changes, acting on both coordinates;
- the causal exchange of the two theta tops; and
- every \(4\times4\) unitary mixing the two retained binary outcome records,
  optimized exactly for each system action.

No arbitrary unitary on the full final Hilbert space was fitted.

## Candidate census

The generated family contains

```text
6 path changes x 9 g-translations x 9 h-translations x 2 top exchanges
    = 972 raw parameter tuples
    = 324 distinct monomial system actions modulo global phase.
```

Only two actions stabilize both the marked singleton effect and the pair effect:

| common stabilizer | endpoint residual | best record-unitary residual |
|---|---:|---:|
| identity | 0 | **0.135290** |
| nontrivial theta-path stabilizer | \(3.33\times10^{-16}\) | **1.372454** |

The identity is not merely the best endpoint stabilizer.  It is the best member
of the entire 324-element family, including actions that change the endpoint
effects.  Thus no existing Weyl translation, path change, top exchange, or
combination even reduces the previous record-only defect.

## Construction

Let \(A_i\) and \(B_i\), \(i=1,\ldots,4\), be the retained-record Kraus
operators for the two causal orders.  For each certified monomial system action
\(W\), the test solves

\[
\min_{U\in U(4)}
\left\|A-WBU\right\|_F
\]

by the exact unitary-Procrustes solution.  Endpoint covariance is checked
independently:

\[
W^\dagger S W=S,
\qquad
W^\dagger P W=P.
\]

The magnetic translations include the branch-phase sections required by the
projective Hesse Weyl action.  The path transformations similarly include the
certified Hesse phase sections.  The search therefore does not omit the gauge
phases that made the original covariance tests pass.

## Interpretation

The failure has now survived three increasingly broad levels:

1. selected Lüders maps are not proportional;
2. retaining both outcome records and allowing every record unitary does not
   sew; and
3. adjoining every already-derived Weyl/incidence system symmetry does not sew.

At this point an additional successful full-space interchanger would be new,
unselected dynamics rather than a consequence of decorated CST or the Hesse
geometry.  Searching for one would reverse the logic of the project: we would
be fitting an interaction to save the observable.

The pre-registered conclusion is therefore:

\[
\boxed{Q_{\rm Hesse}\text{ remains a valid local boundary/comparison
observable, but not a repeated overlapping growth update}.}
\]

This does not remove its useful content:

- the rank-three comparison quotient remains CP and covariant;
- its \(\pi/3\) Bargmann phase remains gauge invariant;
- it still detects relational decorated geometry; and
- it can serve as a terminal, boundary, or observer readout.

What is retired is the claim that every growth birth should apply this
comparison instrument back onto shared ancestral cycle memory.

## Consequence for the fundamental architecture

Fundamental growth should remain append-like:

```text
causet birth
    + legal incidence decoration
    + durable newborn record
```

Older protected memory may condition a birth through a nondemolition/classical
read, but it should not be repeatedly measured by overlapping noncommuting
Hesse instruments.  Quantum comparison can occur later at a boundary or
observer algebra assembled from those durable records.

A newborn-only Hesse memory remains logically possible, but it would be a new
construction and must derive its filling-to-cycle association.  It is not a
repair of the failed ancestral-read rule.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Finite group census plus exact \(4\times4\) Procrustes optimization. |
| observable well-defined | CLEAN | Full Stinespring sewing with endpoint covariance checked separately. |
| smuggled assumption | CLEAN WITH SCOPE | Only previously certified Weyl/incidence actions are admitted. |
| algorithm artifact | CLEAN | All 324 distinct actions are exhausted modulo global phase. |
| effect size | CLEAN | Best residual 0.135; the nontrivial stabilizer is much worse at 1.372. |
| simplest alternative | CLEAN | Shared ancestral-memory disturbance remains the sufficient explanation. |
| falsifiability | CLEAN | Any common stabilizer with residual below tolerance would have preserved direct backreaction; none does. |

## Reproduction

```powershell
python working/hesse_weyl_braided_interchanger_gate.py
```

The full certificate is `working/hesse_weyl_braided_interchanger_gate.json`.
