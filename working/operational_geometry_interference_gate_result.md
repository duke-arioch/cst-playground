# Operational geometry-interference gate

## Verdict

The calibrated gate resolves the proposed principle asymmetrically:

\[
\boxed{\text{orthogonally recorded difference}\Rightarrow\text{zero interference}}
\]

but

\[
\boxed{\text{unread difference}\not\Rightarrow\text{nonzero interference}.}
\]

An unread difference is merely eligible to interfere. A physical comparison or filling map must also transport the alternatives into nonorthogonal boundary states and fix their relative phase.

For the present append-only retained-record CST architecture, distinct final unlabelled causets do not interfere: the complete stem is itself an orthogonal geometry record. Coherently forgetting that record is possible, but neither metric-adjoint consistency nor boundary unitarity selects the forgetting map. It is additional boundary dynamics.

## Known-answer calibrations

The new target was tested only after four existing cases were rerun.

| case | operational distinction | result |
|---|---|---|
| retained-record CST instrument | every public history outcome is orthogonally recorded | maximum off-diagonal `0` |
| decorated CST diamond | two birth orders share the same final geometry and interface | nonzero overlap in 3 sectors, zero in 6 |
| E1 sphere filling | distinct bulk logs have one coherently identified boundary state | nonzero cross term `47.360680`, filling rank `1` |
| E2 torus filling | topology retains a conserved filling distinction | positive Gram matrix of rank `2` |

The decorated diamond is already an exact counterexample to the naive converse. Its birth-order difference is absent from the final public interface, yet six of nine interface sectors are dynamically orthogonal. Absence of a record removes one obstruction to interference; it does not create an overlap.

The E1/E2 runs are calibration controls, not theorems imported into CST. They demonstrate the two outcomes a genuine filling functor can produce: rank-one filling independence or a higher-rank conserved boundary sector.

## Minimal distinct-geometry target

The analytical target uses two three-event causets:

```text
three-chain:       0 < 1 < 2
two-parent V:      0 < 2, 1 < 2.
```

They are nonisomorphic:

```text
relation counts     3 versus 2
rank profiles        (1,1,1) versus (2,1).
```

Both have the same one-point future boundary `{2}` and the same trivial boundary decoration. Thus a boundary observer restricted to that point cannot distinguish the two fillings.

The full append-only state can. With equal amplitudes and orthogonal stem flags, the branch Gram matrix is

\[
D_{\rm stem}=\begin{pmatrix}1/2&0\\0&1/2\end{pmatrix}.
\]

It is strongly positive, normalized, rank two, and has exactly zero off-diagonal. The growth map satisfies the uniform metric pullback

\[
V^\dagger K_{\rm child}V=K_{\rm parent}
\]

with zero residual.

This is the append-only record theorem applied to geometry itself.

## Metric-compatible erasers do not select interference

One may map both stem flags coherently to their common one-dimensional future boundary. For each cube-root phase, define

\[
R_j=\frac1{\sqrt2}(1,\omega^{-j}),\qquad j=0,1,2.
\]

Every `R_j` is a metric coisometry. Adding its orthogonal complement gives a complete unitary two-outcome boundary measurement. All three choices have:

```text
coisometry residual          below 2.3e-16
completed unitarity residual below 2.3e-16
total outcome probability    1.
```

But the probability of the selected coherent outcome is

```text
j=0      1
j=1      1/4
j=2      1/4.
```

The associated history cross term rotates with `j`. Therefore the uniform metric-adjoint identity validates each candidate but selects none of them.

If the eraser outcome is retained, the complete measurement is normalized and the alternatives remain operationally distinguishable. If one outcome is postselected and called “the boundary,” apparent geometry interference has been inserted through an unselected final effect. This is the same archive-erasure problem previously found for retained qutrit records.

## Correct operational classification

The finite evidence now supports five distinct cases:

1. **Recorded difference:** exact decoherence on the physical history algebra.
2. **Unread, no comparison map:** no physical cross term is selected.
3. **Unread, rank-one filling comparison:** nonzero interference, as in E1.
4. **Unread, conserved boundary sector:** a higher-rank Gram space, as in E2.
5. **Unread but dynamically orthogonal:** zero overlap remains possible, as in six decorated-diamond sectors.

The meaningful criterion is therefore:

> Histories can interfere only after quotienting every record that distinguishes them, and only when a physical comparison map assigns them a gauge-invariant nonzero overlap.

## Consequence for the proposed growth 2-functor

The existing interchangers and associator compare alternative legal birth paths with the **same final object**. They do not provide 2-morphisms between nonisomorphic final causal stems.

Consequently the current package is a quantum process on fixed or shared-interface geometry, not yet a quantum theory in which distinct geometries interfere.

To obtain the latter, the object assigned to a growth stage cannot simply be the complete append-only stem. The theory needs a canonical boundary/coarse-graining functor

\[
Q:\text{causal stems}\longrightarrow\text{physical boundary algebras}
\]

with three properties:

1. it specifies which buried geometric differences cease to be records;
2. it transports one uniform physical metric under growth;
3. it fixes comparison phases between fillings rather than leaving a family of quantum erasers.

This is the precise CST analogue of filling independence in the fusion arm. It is not supplied by incidence conservation, frame coherence, or metric-adjoint consistency alone.

## Dynamics is now the declared target

The missing question is no longer “can quantum information live on a causet?” It can. Nor is it “can legal growth paths have nontrivial coherence?” They can.

The missing question is:

> Which geometric information does growth make into a durable physical record, and which information is canonically screened into a boundary equivalence class?

That is a dynamics-selection problem. A sensible order of attack is:

1. propose a local, register-aware boundary quotient/read functor;
2. use consistency-pinning and the uniform metric-adjoint equation to reject or fix it;
3. verify Bell locality, strong positivity, and multi-horizon persistence;
4. only then test whether an entropic/Bianconi action selects among surviving dynamics.

Using an entropic action before the physical quotient is fixed would optimize a choice of representation rather than a physical law.

## Premortem ledger

| Check | Status | Note |
|---|---|---|
| Analytical test first | FLAG RESOLVED | Two three-event causets decide the record/coarse-graining issue. |
| Observable well-defined | CLEAN | Branch Gram overlap is separated from postselected eraser probability. |
| Smuggled assumptions | CLEAN | No boundary eraser or filling identification is declared physical without selection. |
| Algorithm artifact | CLEAN | Exact two-dimensional algebra plus rerun known-answer engines. |
| Effect size | CLEAN | Record overlap is exactly zero; eraser probability range is exactly `3/4`. |
| Simplest alternative | SURVIVES | Apparent cross-geometry interference is explained by a chosen coherent eraser. |
| Falsifiability | CLEAN | A canonical CST comparison map with a gauge-invariant nonzero overlap would reverse the verdict. |

## Reproduction

```powershell
python working/operational_geometry_interference_gate.py
```

The complete certificate is `working/operational_geometry_interference_gate.json`.
