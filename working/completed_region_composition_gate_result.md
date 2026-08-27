# Two completed-region composition gate

## Verdict

**PASS for a durable Lüders completion; nonuniqueness remains.**  The certified
rank-two cap effect extends to a consistent two-region operational model.
Causally nested neutral reads are repeatable and agree with direct one-region
reads.  Disjoint completed regions have strongly positive joint functionals,
recover the correct marginals, are order-independent, and do not signal.

The pass is conditional on one new operational axiom: a recorded result is
durable under neutral future extension.  The one-region effects alone do not
determine this update rule.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Completeness fixes first marginals; rank-one neutral repeatability selects Lüders update up to irrelevant phases. |
| Observable well-defined | CLEAN | The observable is the joint outcome decoherence functional and its one-region coarse-grainings. |
| Smuggled assumption | **FLAG** | An effect does not determine state update; durability/nondemolition is an explicit axiom, not yet derived from CST. |
| Physical versus algorithmic | CLEAN | Every cap, coupling family, and record is included; no optimizer or sampling is used. |
| Effect size | CLEAN | Marginal residuals, mismatch probabilities, and mutual information are measured directly. |
| Simplest alternative | CLEAN | Independent tensor composition is only a control; nested reads and a shared record provide the discriminating cases. |
| Falsifiability | CLEAN | Negativity, a failed marginal, spacelike order dependence, or a neutral read flip rejects the candidate. |

The flag limits the result to an existence-and-classification statement.  It is
not a derivation of the measurement update from CST.

## Nested completed regions

For the two effects $E_{\rm yes}=E$ and $E_{\rm no}=I-E$, use the Lüders
operators

\[
K_a=\sqrt{E_a}.
\]

If $C_h=\operatorname{diag}(c_h)$ and two completed regions have outcomes
$a,b$, the sequential kernel is

\[
D_{ab}(h)=C_h^*K_a^*K_b^*K_bK_aC_h.
\]

Every certified $E$ is a rank-one projector to $1.11\times10^{-16}$, and a
neutral universal-top extension returns the same effect to
$2.22\times10^{-16}$.  The two reads are consequently quantum nondemolition:
opposite successive outcomes have total probability at most
$3.28\times10^{-16}$.

Summing over the later result recovers the first direct kernel; summing over
the earlier result recovers the second.  Direct/staged and reversed-order
residuals are at most $5.55\times10^{-16}$.  Forgetting both results recovers
the classical decorated-growth diagonal to $7.77\times10^{-16}$.

## Why the update axiom is real

For a rank-one projector, an efficient instrument can have the same outcome
effects while preparing a different output ray.  The negative control uses
Kraus operators that prepare the opposite ray.  It reproduces the original
one-region effects to $4.44\times10^{-16}$ but makes a neutral repeated read
flip with probability at least

\[
0.9999999999999986.
\]

Its second marginal differs from the direct cap read by as much as 0.4312.
Thus the composition pass is not a disguised consequence of single-region
positivity.  Neutral durability eliminates this reset family and selects the
Lüders instrument, up to outcome phases, in the rank-one sector.

## Disjoint regions and durable common causes

For disjoint carriers the joint kernel is

\[
D_{ab}=D_a\otimes D_b.
\]

The gate pairs every one of the 60 cap instances with its already certified
family representative, includes all 81 record pairs, and checks both spacelike
orders.  This gives 4,860 cap/record-pair cases in addition to 540 nested
record cases.

| Gate | Worst result |
|---|---:|
| Minimum nested joint eigenvalue | $-2.78\times10^{-17}$ |
| Minimum disjoint joint eigenvalue | $-1.29\times10^{-16}$ |
| Nested normalization residual | $9.99\times10^{-16}$ |
| Disjoint normalization residual | $4.44\times10^{-16}$ |
| Disjoint marginal/no-signalling residual | $1.11\times10^{-16}$ |
| Spacelike order residual | exactly $0$ |
| Disjoint unread/classical residual | $1.11\times10^{-16}$ |

The small negative eigenvalues are floating-point roundoff.

When two regions read the same durable $h\in\mathbb Z_3^2$ block, their
outcomes acquire mutual information between $1.25\times10^{-5}$ and
$9.12\times10^{-3}$ bits, depending on the CSG family.  Conditioned on $h$,
factorization holds to $3.33\times10^{-16}$; independently sampled records
have mutual information below $1.27\times10^{-15}$ bits.  These are small
classical common-cause correlations, not Bell entanglement.

## Consequence for the programme

The completed-region proposal now has a consistent finite operational layer:

```text
decorated CSG histories
    -> completed-region cap effect
    -> durable Lüders outcome
    -> nested or disjoint completed-region composition
```

This resolves the first composition question positively.  It also exposes the
new boundary of what has been derived.  Cap effects plus growth probabilities
do not yet specify state update; neutral durability supplies the missing axiom
in the rank-one sector.  Moreover, the nested test is deliberately neutral:
the second boundary measures the same projector.  It does not yet test quantum
propagation through nontrivial intervening growth.

## Next discriminating gate

Construct an **inter-boundary transfer channel**.  Starting at a completed
region, append ordinary non-neutral legal births before the next completed
region and derive the carrier map from fine decorated-CSG histories without an
intermediate Morita quotient.  Require:

- complete positivity and normalization;
- exact recovery of classical CSG when the later outcome is unread;
- DGC and cap/refoliation covariance;
- no dependence on an arbitrary representative history;
- agreement of one long annulus with two composed annuli;
- correct propagation of the durable record and provenance sectors.

That gate asks whether the model has genuine quantum dynamics between
observers, rather than only a consistent static/repeated boundary readout.

## Reproducibility

- Script: `completed_region_composition_gate.py`
- Machine ledger: `completed_region_composition_gate.json`

