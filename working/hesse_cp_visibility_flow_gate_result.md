# CP visibility flow: valid decoherence, illegal global backreaction

## Verdict

The scale-dependent law

\[
\eta_m=m^{-1/2}
\]

does define an exact completely positive decoherence flow. It composes, preserves incidence sectors and history diagonals, and transports the Hesse (pi/3) phase correctly.

It fails as a spectator-independent coherent growth law:

\[
\boxed{\text{CP readout/decoherence: PASS}}
\]

\[
\boxed{\text{coherent Bell-local backreaction: FAIL}.}
\]

The added third top is outside both tested precursor ideals, yet changes a coherent Born-weight ratio from (8.24264) to (5.09808). No common normalization can repair a ratio change.

## Exact channel

Because every Hesse effect (A_m) has the same diagonal (I/3), define

\[
\Phi_r(X)=rX+(1-r)\operatorname{Diag}(X).
\]

This is a convex combination of the identity channel and complete history-basis dephasing. A Kraus representation is

\[
K_0=\sqrt r,I,
\qquad
K_j=\sqrt{1-r},|j\rangle\langle j|,
\]

with

\[
\sum_jK_j^\dagger K_j=I.
\]

For one additional identical top, choose

\[
r_m=\sqrt{\frac{m}{m+1}}.
\]

Then

\[
\Phi_{r_m}(A_m)=A_{m+1}
\]

exactly. Both the selected comparison effect and its complement are transported correctly.

The audit through (m=16) gives

```text
maximum effect-map residual          5.55e-17
maximum Kraus residual               5.55e-17
maximum Kraus-completeness residual  2.22e-16
maximum complement residual          1.11e-16
maximum diagonal residual            5.55e-17
```

## Exact composition

Sequential retentions telescope:

\[
\prod_{k=m}^{n-1}\sqrt{\frac{k}{k+1}}
=\sqrt{\frac mn}.
\]

Therefore

\[
\Phi_{m\to n}=\Phi_{\sqrt{m/n}}
\]

depends only on its endpoints, not on how the intermediate tops were added. The maximum tested composition residual is (4.44\times10^{-16}).

Writing

\[
t=\frac12\log m
\]

turns this into the ordinary dephasing semigroup

\[
\eta=e^{-t}.
\]

So the (m^{-1/2}) law is not just a fitted sequence: it has a clean CP composition structure.

## Phase and conservation

The channel acts only on coherences inside one cycle-history sector. Direct sums over the public incidence charges commute with it exactly:

```text
public incidence-sector commutator    0
```

For the Hesse triangle,

\[
\mathcal B_m=\eta_m^3\mathcal B_1.
\]

The numerical audit gives

```text
maximum Bargmann-phase residual       2.22e-16
maximum m^(-3/2) magnitude residual   1.11e-16
```

Thus the channel damps the interference magnitude without rotating or randomizing its gauge-invariant phase.

## The Bell-ratio failure

Let (ho_R) lie in the range of the sharp Hesse projector and (ho_K) in its kernel. Their comparison weights are

\[
w_R(m)=\frac{1+2\eta_m}{3},
\qquad
w_K(m)=\frac{1-\eta_m}{3}.
\]

Hence

\[
\frac{w_R(m)}{w_K(m)}
=\frac{1+2\eta_m}{1-\eta_m}.
\]

For the first three finite cylinders:

| identical tops | (eta_m) | range/kernel ratio | comparison odds on a range state |
|---:|---:|---:|---:|
| 2 | `0.707107` | `8.242641` | `4.121320` |
| 3 | `0.577350` | `5.098076` | `2.549038` |
| 4 | `0.500000` | `4.000000` | `2.000000` |

In the explicit three-top causet, the third top is absent from both later precursor ideals but shares their complete middle past. It is therefore the connected-spectator witness used in the preceding gate. Adding it changes the coherent ratio by

\[
3.144564.
\]

If these weights drive the relative probabilities of the two later births, the direct quantum Bell-spectator criterion fails.

## Why normalization does not help

Multiplying all weights at stage (m) by a scalar cannot change their ratios.

More generally, if two positive linear functionals have identical ratios on every pair of states, their effects are proportional. Since all (A_m) have the same trace, proportionality would require

\[
A_m=A_n.
\]

But

```text
Tr(A2-A3)                  0
spectral norm |A2-A3|      0.086504
```

so they are not proportional.

One can divide the centered response by (eta_m):

\[
\frac{A_m-I/3}{\eta_m}=E-I/3.
\]

That removes the running exactly, but the resulting score has minimum eigenvalue (-1/3). It is not a positive growth weight. Adding a positive baseline restores the original (eta_m)-dependent ratios.

## Why classical Bell tests still pass

Every diagonal history state has

\[
\operatorname{tr}(A_m\rho_{\rm diag})=\frac13
\]

at every (m). The channel fixes the complete diagonal algebra.

Therefore a classical growth rule using only retained records is spectator-safe—but completely blind to the Hesse phase. The violation occurs precisely when coherent comparison probabilities are allowed to backreact on growth.

This cleanly separates two claims that had been in danger of being conflated:

1. quantum coherence can exist and decohere consistently on the causet;
2. that coherence can alter Bell-local sequential-growth probabilities.

The first passes. This global (m)-dependent realization of the second fails.

## Scope of the locality conclusion

The test applies the direct spectator-ratio principle to coherent Born weights. A complete axiomatization of quantum Bell causality for history effects has not been established in the project. Thus the result should be stated operationally:

> Any growth rule whose relative weights are the displayed coherent Born probabilities is changed by a connected top outside both precursors.

Calling that legal would require a new axiom allowing common-past environmental decoherence to affect spacelike growth odds. It does not follow from the existing register-aware Bell law.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Channel composition and the ratio witness are exact identities. |
| observable well-defined | CLEAN | Diagonal growth probabilities are separated from coherent comparison probabilities. |
| smuggled assumption | **CAUGHT** | Global top multiplicity is not a legal local input for spectator-independent backreaction. |
| algorithm artifact | CLEAN | The flow depends on causal orbit multiplicity, not birth labels or update order. |
| effect size | CLEAN | The first connected-spectator ratio change is (3.14). |
| simplest alternative | CLEAN | Exact diagonal preservation explains the classical pass/coherent fail split. |
| falsifiability | **TRIGGERED** | One connected spectator changes the proposed coherent growth ratios. |

## Consequence and next gate

The CP flow is worth retaining as a physical decoherence/readout mechanism. It should not be fed globally back into growth.

The remaining non-ad-hoc possibility is a bounded **local comparison support**:

1. define (m_{\rm local}) only from the precursor/read core of the tested transition;
2. use
   
   \[
   \eta=1/\sqrt{m_{\rm local}}
   \]
   
   for alternatives inside that core;
3. make every top outside both precursor/read cores tensor out exactly; and
4. retest incidence conservation, CP composition and register-aware Bell ratios.

Pass: quantum geometry can backreact locally while global branch multiplicity produces only readout decoherence. Fail: the Hesse phase is observational quantum information without a Bell-local influence on fundamental growth.

## Reproduction

```powershell
python working/hesse_cp_visibility_flow_gate.py
```

The full certificate is `working/hesse_cp_visibility_flow_gate.json`.
