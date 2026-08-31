# Polarization-retirement operational-modularity theorem

## Verdict

The existing archive/sink retirement architecture can realize deterministic
**operational** polarization forgetting without deleting the causal record.
It cannot realize the coherent polarization cap as a deterministic channel.

The exact law/state split is:

```text
retirement law       -> move temporal-line context into immutable sink
accessible IR read   -> trace over the retired line, retaining modular covariance
coherent cap E       -> conditional invariant-sector outcome or boundary state
```

Thus modular covariance can be emergent for active observers while the global
append-only universe remains causally polarized and fully unitary.

## No-deletion Stinespring realization

Let \(P\cong\mathbb C^4\) carry the four temporal lines and let \(W\) be the
unpolarized two-holonomy boundary carrier.  The retirement isometry is

\[
V_{\rm ret}:\lvert L\rangle_P\lvert z\rangle_W
\longmapsto
\lvert z\rangle_W\lvert L\rangle_{\rm sink}.
\]

It is simply a reordering of tensor factors.  Therefore

\[
V_{\rm ret}^\dagger V_{\rm ret}=I,
\qquad
V_{\rm ret}V_{\rm ret}^\dagger=I,
\]

and applying its inverse recovers every input density matrix exactly.  The
machine residuals for isometry, surjectivity, and recovery are zero.

Four mutually orthogonal temporal records require a sink of dimension at
least four if the accessible boundary is to lose the label while global
evolution remains reversible.  The construction saturates that bound.  This
is precisely the role of the already certified immutable archive: retirement
changes read eligibility, not microscopic existence.

## Accessible retirement channel

When the sink is outside the active read, the operational channel is

\[
\Phi_{\rm ret}(\rho)=\operatorname{Tr}_P\rho
=\sum_{L=1}^{4}K_L\rho K_L^\dagger,
\qquad
K_L=\langle L\rvert\otimes I_W.
\]

The Kraus completeness equation is exact.  This is a deterministic CPTP
channel on the accessible algebra, while the global state remains pure when
the input is pure.

Let \(R_A\) permute temporal lines and \(U_A\) act on the two holonomies for
\(A\in SL(2,3)\).  The global and accessible covariance identities are

\[
V_{\rm ret}(R_A\otimes U_A)
=(U_A\otimes R_A)V_{\rm ret},
\]

\[
\Phi_{\rm ret}\big[(R_A\otimes U_A)\rho
(R_A\otimes U_A)^\dagger\big]
=U_A\Phi_{\rm ret}(\rho)U_A^\dagger.
\]

Maximum residuals are zero globally and \(1.11\times10^{-16}\) on the
accessible channel.

The scalar pointed-double restriction maps remain natural at channel level.
For every line-resolved Kraus operator and every tested restriction,

\[
K_L^{(p)}(I_P\otimes\widetilde Q_f)
=\widetilde Q_fK_L^{(c)}.
\]

All 244 line-resolved squares from the 61 surjections through rank two pass
with zero residual.  An arbitrary qutrit spectator retains its marginal to
\(1.11\times10^{-16}\).

Consequently the active boundary supports the nontrivial modular action found
in the polarization-descent theorem even though the global sink continues to
carry the causal line.

## Why retirement is not the coherent cap

The coherent contraction is

\[
E=\langle u\rvert\otimes I_W,
\qquad
\lvert u\rangle=\frac12\sum_L\lvert L\rangle.
\]

Although \(EE^\dagger=I_W\),

\[
E^\dagger E=\lvert u\rangle\langle u\rvert\otimes I_W\ne I_{P\otimes W}.
\]

Its trace-preservation defect has spectral norm one.  Therefore
\(\rho\mapsto E\rho E^\dagger\) is one trace-decreasing outcome, not a
deterministic channel on arbitrary polarized inputs.

The phase witness is exact.  For the same boundary vector \(\lvert z\rangle\),
compare

\[
\lvert u\rangle\lvert z\rangle
\quad\text{with}\quad
\frac{\lvert L_0\rangle-\lvert L_1\rangle}{\sqrt2}
\lvert z\rangle.
\]

Partial trace sends both to the same accessible state
\(\lvert z\rangle\langle z\rvert\).  The coherent-cap probabilities are,
respectively,

\[
1\quad\text{and}\quad0.
\]

The distinction is therefore order one and cannot be hidden in numerical
precision or coarse normalization.

The projector \(\lvert u\rangle\langle u\rvert\) and its three-dimensional
complement form a covariant two-outcome measurement.  Hence \(E\) is available
as the invariant-sector branch of a new completed-boundary instrument.  It is
deterministic only when the incoming boundary state is already supported on
the uniform line sector.

## Bell/read-locality classification

The existing retirement instrument has branch effects proportional to the
identity on every unread archive register:

\[
F_{\rm retire}=\rho\,I_P\otimes I_W.
\]

It consequently gives identical retirement probability to the two phase
witnesses.  This is exactly the identity-on-neutral-cycle condition already
required by the register-aware Bell gate.

The coherent-cap effect is

\[
F_u=\lvert u\rangle\langle u\rvert\otimes I_W.
\]

It shifts the two witness probabilities by one.  If the temporal-line register
is unread and outside the cap boundary, using \(F_u\) as a retirement trigger
violates the established factorization rule.  It is allowed only when the
line context is explicitly included in a completed-region boundary read.

Therefore the existing local retirement law cannot silently select the
coherent cap.  Doing so would add a new cycle/context-supported measurement.

## Physical interpretation

This supplies a precise version of emergent modular symmetry:

- The **global universe** remains append-only, causally polarized, and
  reversible.  The line record is stored in the sink.
- The **active observer algebra** no longer contains the retired line.  Its
  reduced boundary state carries the nontrivial \(SL(2,3)\) action and the
  modular-natural \(Q_f\) maps.
- The **coherent TQFT amplitude** needs the uniform invariant-sector boundary
  outcome or an incoming uniform-line state.  That is state/evaluation data,
  not the ordinary retirement law.

The modular symmetry is consequently operational rather than fundamental:
it holds for the accessible infrared algebra because causal context has moved
into inaccessible durable memory.  Reactivating the sink restores the exact
polarized state and removes the apparent forgetting.

## Scope

The theorem is exact for the four-line \(\mathbb F_3\) context, the scalar
\(SL(2,3)\) action, every pointed-double restriction through rank two, and
arbitrary disjoint spectators.  The channel and \(Q_f\) identities extend
analytically to every finite holonomy rank.

It remains conditional that temporal polarization is an independently
retireable context handle.  The result does not select the retirement time or
hazard, the uniform-line cosmological state, a continuum limit, or ribbon
dynamics.

## Next gate

The remaining coherent question belongs at the completed-region boundary, not
in local retirement.  Add the covariant two-outcome line-sector measurement
to the existing completed-region decoherence functional and require:

1. strong positivity and total normalization with both outcomes retained;
2. exact recovery of the ordinary sink-trace channel when the line outcome is
   unread;
3. cap/refoliation covariance and disjoint-spectator locality;
4. the coherent \(E\) amplitude only in the invariant outcome;
5. no change to bulk CSG or retirement probabilities.

A pass would integrate the operational causal channel and coherent
Hartle--Hawking/TQFT boundary evaluation in one instrument.  A failure would
leave the latter as a separately imposed final-boundary state.

## Reproduction

```powershell
python working/support_polarization_retirement_sink_channel_gate.py
```

Machine certificate:
`working/support_polarization_retirement_sink_channel_gate.json`.

