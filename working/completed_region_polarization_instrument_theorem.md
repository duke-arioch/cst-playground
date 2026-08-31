# Completed-region polarization-instrument theorem

## Verdict

The operational retirement channel and coherent polarization cap fit inside
one normalized, strongly positive, outcome-complete completed-region
instrument.

No bulk or local-retirement probability is changed.  The coherent cap appears
only when the completed boundary reports the invariant polarization outcome;
forgetting that outcome recovers ordinary sink trace-out and the previously
certified completed-region geometry functional.

The remaining freedom is selection of the completed-boundary outcome or the
incoming polarization state—not consistency of the instrument.

## Product boundary instrument

The existing completed-region geometry/provenance instrument has effects

\[
G_{\rm yes}=E_{\rm geom},
\qquad
G_{\rm no}=I-E_{\rm geom}.
\]

The four-line polarization carrier has the invariant projector

\[
P_u=\lvert u\rangle\langle u\rvert,
\qquad
\lvert u\rangle=\frac12\sum_L\lvert L\rangle,
\]

and its complement

\[
P_\perp=I-P_u.
\]

At a completed boundary, form the four product effects

\[
P_u\otimes G_{\rm yes},\quad
P_u\otimes G_{\rm no},\quad
P_\perp\otimes G_{\rm yes},\quad
P_\perp\otimes G_{\rm no}.
\]

They obey

\[
(P_u+P_\perp)\otimes(G_{\rm yes}+G_{\rm no})=I.
\]

Each effect is positive.  For any normalized line amplitude \(\lambda\) and
the existing record-dependent provenance amplitude \(c_h\), every joint
decoherence kernel

\[
D_{r,g}(h)
=\operatorname{diag}(\lambda\otimes c_h)^*
(P_r\otimes G_g)
\operatorname{diag}(\lambda\otimes c_h)
\]

is therefore strongly positive, and the four kernels sum to the fine
classical diagonal.

## Exact recovery identities

Let \(C\) coarse-grain the four line-labelled history copies to the original
two geometry/provenance alternatives.  Summing the line outcome gives

\[
C\bigl(D_{u,g}+D_{\perp,g}\bigr)C^\dagger
=D_g^{\rm old}.
\]

Thus the geometry `yes/no` probabilities, conditioned interference, and
record dependence are unchanged.  Summing both geometry outcomes as well
gives

\[
C\sum_{r,g}D_{r,g}C^\dagger
=\operatorname{diag}(|c_h|^2),
\]

the old classical decorated-CSG provenance diagonal.

For the uniform line state,

\[
C D_{u,g} C^\dagger=D_g^{\rm old},
\qquad
\mu(P_\perp)=0.
\]

Hence the retained invariant outcome reproduces the coherent
\(E=\langle u\rvert\otimes I\) cap exactly.

The complement kernel is not the zero matrix on fine line histories.  Its
largest entrywise norm in the census is \(0.140625\), but its quantum measure
and coarse geometry kernel are exactly zero for the uniform state.  It is a
nontrivial **null event** produced by destructive interference.  Keeping it in
the outcome-complete functional is necessary; simply deleting it would hide
the normalization mechanism.

## Channel form

Choose any orthonormal completion

\[
\{\lvert u\rangle,\lvert v_1\rangle,
\lvert v_2\rangle,\lvert v_3\rangle\}
\]

of the line carrier.  The fine line Kraus maps are

\[
K_u=\langle u\rvert\otimes I_W,
\qquad
K_i=\langle v_i\rvert\otimes I_W.
\]

Their sum is complete.  Coarsening the last three as one complement outcome
is basis-independent:

\[
\Phi_u(\rho)=K_u\rho K_u^\dagger,
\qquad
\Phi_\perp(\rho)=\sum_{i=1}^3K_i\rho K_i^\dagger.
\]

The unread channel is

\[
\Phi_u+\Phi_\perp=\operatorname{Tr}_{\rm line},
\]

while \(\Phi_u=E\rho E^\dagger\).  Therefore one instrument contains both the
deterministic operational retirement channel and the coherent cap as a
selected outcome.

The fine choice of \(v_i\) is not physical.  Only the rank-three complement
effect and aggregated complement channel are canonical.

## Exhaustive certificate

The gate evaluates:

```text
completed cap/coupling instances             60
F3^2 durable records                           9
polarization-state controls                    9
four-outcome state instances               4,860
```

The controls include the uniform state, all four fixed temporal lines, three
orthogonal complement directions, and a generic complex coherent state.

```text
minimum joint-outcome eigenvalue          -8.82e-17
outcome normalization residual             6.66e-16
unread line -> old geometry residual        3.33e-16
all unread -> classical CSG residual        4.44e-16
uniform invariant -> coherent cap residual          0
invariant SL2 covariance residual           6.95e-18
complement SL2 covariance residual          1.39e-17
Q_f Kraus squares / failures                  244 / 0
spectator pullback residual                 6.94e-18
```

The negative eigenvalue is numerical roundoff.  Conditioned geometry
interference remains at least \(0.3946\), exactly matching the old completed
functional.  DGC, cap-shape covariance, and neutral region enlargement are
inherited unchanged because the line instrument is a fixed boundary tensor
factor.

## Law/state interpretation

The integrated architecture now has three levels:

```text
bulk and retirement law
    append-only causal growth; line context moves to sink

unread completed boundary
    deterministic sink trace-out; operational modular covariance

retained invariant boundary outcome
    coherent modular/TQFT evaluation E
```

The first two are compatible with the existing causal process once the
temporal line is declared a retireable context handle.  The third is a valid
outcome of an outcome-complete instrument, but neither current dynamics nor
covariance chooses that outcome.  Equivalently, it is deterministic if the
incoming cosmological boundary state already lies in the uniform line sector.

This is exactly the laws-plus-state architecture repeatedly found elsewhere
in the programme.  The coherent modular sector is no longer an algebraic
postulate or an inconsistent erasure; it is a well-defined boundary branch.
What remains free is which branch/state describes the universe.

## Scope and stopping rule

This theorem is exact on the finite completed-region support and analytically
extends wherever the old geometry effect and four-line polarization carrier
are defined.  It does not derive:

- the physical trigger for the completed polarization measurement;
- selection of the invariant outcome;
- the uniform-line cosmological state;
- continuum modular invariance;
- ribbon framing or continuum gravity.

The modular-instrument construction is now closed.  Adding further finite
instruments will not select its state.  The next genuinely different physics
question is whether a continuum/critical regime makes polarization retirement
inevitable or renders the sink record operationally unrecoverable.

## Reproduction

```powershell
python working/support_completed_region_polarization_instrument_gate.py
```

Machine certificate:
`working/support_completed_region_polarization_instrument_gate.json`.

