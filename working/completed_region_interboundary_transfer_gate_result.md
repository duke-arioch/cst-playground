# Non-neutral completed-region transfer gate

## Verdict

The gate gives a precise mixed result:

```text
compatible inter-boundary transport          PASS
nontrivial carrier dynamics from standard CSG FAIL
unique coherent lift from CSG + DGC           FAIL
```

Ordinary CSG transports the completed-region provenance/record carrier
consistently through every tested legal birth, but the induced positive-lift
channel is exactly the identity.  Non-neutral growth changes the classical
distribution of future causal structures and can create new cycle rank; it
does not rotate, mix, or decohere the retained two-state carrier.

This is not a numerical accident.  It follows from the Markov premise.

## Analytical result

Let the chain and V histories have reconverged to the same completed causet
$X$, while their incoming provenance remains a two-state fibre.  A standard
CSG birth is specified by an intrinsic order ideal $P\subseteq X$ and has
probability $p(P\mid X)$.  The transition law reads $X$ and $P$, not which
provenance arm reached $X$.  Under the minimal positive square-root lift,

\[
K_P=\sqrt{p(P\mid X)}\,I_2.
\]

Therefore

\[
\sum_P K_P^*K_P=I_2,
\qquad
\sum_P K_P\rho K_P^*=\rho.
\]

The precursor-outcome instrument is CPTP, but its unread action on the carrier
is the identity.  A sequence of legal births remains a scalar multiple of
$I_2$.  No amount of ordinary causet-only Markov growth can generate a
relative rotation between already-reconverged provenance arms.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Markovity predicts the scalar carrier map before the census. |
| Observable well-defined | CLEAN | The observable is the precursor-outcome CPTP instrument on the marked carrier, not birth index as a clock. |
| Smuggled assumption | **FLAG** | CSG supplies probabilities, not coherent phases; the positive square-root lift is a declared minimal choice. |
| Physical versus algorithmic | CLEAN | Every legal ideal and every two-birth cylinder is included; endpoint comparisons preserve the marked old region. |
| Effect size | CLEAN | Carrier anisotropy and mixing are measured directly and equal zero. |
| Simplest alternative | CLEAN | Scalar identity transport is the direct consequence of causet-only Markovity. |
| Falsifiability | CLEAN | Arm-dependent Kraus data, cap drift, failed DGC, or failed staged composition would reject the result. |

The flag is decisive for interpretation: identity is the minimal lift, not a
uniquely derived quantum dynamics.

## Census

The parent is the minimal five-event completed chain/V common future.  It has
11 legal birth ideals:

- one isolated-spectator control;
- one universal-top control;
- nine genuinely non-neutral births.

All four positive CSG families were used, giving 44 one-step instances, 36
non-neutral family instances, and 700 legal two-birth paths.

| Gate | Worst result |
|---|---:|
| Instrument normalization residual | $2.22\times10^{-16}$ |
| Minimum Choi eigenvalue | $0$ |
| Unread identity-channel residual | $1.11\times10^{-16}$ |
| One-step direct/staged residual | $5.55\times10^{-17}$ |
| Two-step long/staged residual | $2.78\times10^{-17}$ |
| One/two-step cap-effect drift | $2.22\times10^{-16}$ |
| Completion DGC residual | $1.39\times10^{-17}$ |
| Marked-endpoint DGC residual | $2.78\times10^{-17}$ |
| Two-step probability normalization | $2.00\times10^{-15}$ |
| One/two-step non-scalar carrier component | exactly $0$ |

The parent Hasse graph has cycle rank zero.  Its legal children range from
cycle rank zero to one, while every old Hasse edge is retained.  Thus append
growth can create new topological memory without changing the already retained
carrier or its nine record blocks.

## Phase-freedom control

To test whether probability normalization plus DGC secretly selects the
positive lift, use the deliberately unselected intrinsic control

\[
\widetilde K_P=sqrt{p(P\mid X)}
\operatorname{diag}\!\left(1,
\omega^{|P|+2m(P)}\right),
\qquad \omega^3=1,
\]

where $m(P)$ is the number of maximal elements in the precursor.  This is not
proposed physics; it is an underdetermination witness.

It preserves every CSG birth effect to $5.55\times10^{-17}$, respects marked
one/two-step DGC to $3.10\times10^{-17}$, and composes.  Nevertheless its
unread channel differs from identity by at least 0.1167 and retains only
0.266--0.433 of the test-state coherence, depending on the CSG family.

Consequently:

\[
\boxed{\text{CSG probabilities + DGC do not determine quantum transport.}}
\]

Any nontrivial phase, rotation, or record-dependent channel needs an additional
physical law.  The earlier Bell/locality results still apply: an arm-dependent
law cannot simply read a hidden provenance name when the physical local
registers are identical.

## Consequence for the programme

The finite architecture is internally consistent but has reached the limit of
standard CSG:

```text
classical causal growth             nontrivial and normalized
durable incidence/provenance memory transported exactly
completed-boundary interference     nontrivial
bulk carrier evolution              identity in the minimal lift
quantum phase/update law             underdetermined
```

This means the existing construction is a quantum boundary theory over a
classical stochastic bulk, not yet a theory with derived quantum bulk
dynamics.  The result does not invalidate the completed-region functional; it
locates the missing postulate.

## Recommended next step

Do not choose another phase ansatz.  Classify the allowed **read-local
decorated transfer laws** on the first six-event Wilson parent.  Write the most
general finite Kraus family whose coefficients may depend only on the actual
precursor register, Wilson record, and immutable activation archive, then
impose simultaneously:

- the already proved constant-total normalization theorem;
- register-aware Bell naturality;
- every independent-birth diamond/cocycle equation;
- $GL(2,3)$ record covariance and cycle reversal;
- cap compatibility and strong positivity;
- quotient by carrier-basis coboundaries/gauge phases.

The output should be a dimension count and explicit basis of the surviving
physical tangent space.  Zero dimension would be a finite no-go for local
quantum bulk dynamics in the present architecture.  A nonzero direction would
be the first non-ad-hoc candidate quantum transfer law and could then be sewn
between completed boundaries.

## Reproducibility

- Script: `completed_region_interboundary_transfer_gate.py`
- Machine ledger: `completed_region_interboundary_transfer_gate.json`

