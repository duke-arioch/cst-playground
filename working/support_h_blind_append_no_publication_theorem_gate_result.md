# All-depth h-blind append no-publication theorem: result

## Decision

**PASS. No deeper scan of the unchanged factorized dynamics can produce
holonomy publication.**

If every append step has channel form

\[
\operatorname{id}_h\otimes\Phi,
\]

then every adaptive finite-depth composition has the same form. Starting from
a cut with no `h` record outside the source, all future disjoint fragments have
identical conditional states for every holonomy. Their Holevo information and
pairwise trace distance remain exactly zero. The reduced `h` state is unchanged
for arbitrary inputs, including entangled source/archive states.

## Certificate

- Six random adaptive instrument trees through depth nine, each with 512 final
  public histories and nine holonomies, retain zero conditional-state defect;
  maximum information residue is `1.78e-15`.
- Thirty-two random local quantum isometries on entangled inputs preserve the
  reduced source below `2.24e-16`.
- Two hundred random pre-existing-record channels obey data processing with
  zero information increase; a zero-record input remains zero.
- Products, convex adaptive mixtures, and disjoint refoliation orders retain
  exact tensor factorization.

## Load-bearing qualification

Equal visible growth probabilities are **not** enough. An explicit controlled
qutrit phase has one coarse geometry outcome of probability one for every
`h`, yet creates orthogonal environment records with

\[
\chi=\ln3=1.098612288668
\]

and completely dephases the source. It evades the theorem because its hidden
channel is `h` dependent.

The present bare architecture passes the stronger condition: both CSG and the
outcome-resolved public-Weyl/archive functor act independently of the Wilson
factor. Consequently the finite trigger failure is promoted to an all-depth
no-go.

## Consequence

There are only three ways for a later region to contain holonomy information:

1. introduce an `h`-dependent transition channel;
2. place an `h`-correlated record in the initial cosmological boundary state;
3. let the alleged reader retain the original source cycle.

Only the first dynamically creates a new record. The second transports a
boundary record; the third is shared access. More computation inside the
unchanged factorized dynamics cannot generate a fourth possibility.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| 1. Analytical test first | CLEAN | Composition and data-processing identities settle all depths. |
| 2. Observable well-defined | CLEAN | The source is excluded from new fragments. |
| 3. Smuggled assumptions | CLEAN | Full channel factorization—not probability independence—is explicit. |
| 4. Physical vs artifact | CLEAN | Adaptive schedules and refoliations are included. |
| 5. Effect size | CLEAN | No-go is exact; counterexample information is `ln 3`. |
| 6. Simplest alternative | CLEAN | Prior records and shared access are separated from genesis. |
| 7. Falsifiability | CLEAN | A factorized channel producing information or dephasing would falsify it. |

## Reproduction

```powershell
python working\support_h_blind_append_no_publication_theorem_gate.py
```

- Proof: `h_blind_append_no_publication_theorem.md`
- Machine ledger: `support_h_blind_append_no_publication_theorem_gate.json`

