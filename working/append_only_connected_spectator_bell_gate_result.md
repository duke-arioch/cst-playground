# Connected-spectator Bell gate for delayed publication

## Verdict

The delayed-publication architecture passes its first genuinely connected
register-aware Bell test.

The spectator is not an abstract tensor qubit. It is the smallest causal set
that is simultaneously:

- connected to the three-top core;
- capable of carrying a nontrivial cycle register; and
- boundary-neutral at the shared event.

It is a causal diamond

```text
        s
       / \
      x   y
       \ /
        a0
```

attached at the single core minimum `a0` of the `K3,3` triple-cover Hasse
graph. Exact incidence algebra gives

\[
H_1(K_{3,3}\vee\Diamond;\mathbb F_3)
\cong
H_1(K_{3,3};\mathbb F_3)
\oplus
H_1(\Diamond;\mathbb F_3),
\]

with ranks

\[
4+1=5.
\]

Thus the connected final ledger has the intrinsic factorization

\[
\mathbb C^{243}\cong\mathbb C^{81}\otimes\mathbb C^3.
\]

All 81 core histories and all 243 joint histories were enumerated and equal the
complete respective cycle spaces.

## Bell instrument

For each of the ten publication choices in the delayed-publication model, let
\(\mathcal D_f\) be its pinching channel and let \(E_H\) be the terminal Hesse
effect. The two competing decorated continuations have effects

\[
A_f=\mathcal D_f^*(E_H),
\qquad
B_f=\mathcal D_f^*(I-E_H)=I-A_f.
\]

An orthogonal selected/rejected record is appended, so this is a normalized
binary CP instrument rather than a pair of unnormalized amplitudes.

On the connected ledger the effects derived from incidence factorization are

\[
A_f^{\rm joint}=A_f\otimes I_3,
\qquad
B_f^{\rm joint}=B_f\otimes I_3.
\]

Consequently, for every joint ledger state \(\rho\),

\[
p_i^{\rm joint}(\rho)
=p_i^{\rm core}(\operatorname{Tr}_{\Diamond}\rho),
\]

and hence every defined Bell ratio is unchanged. The cross-multiplied identity
also covers states for which one denominator vanishes.

## Exact gates

All gates pass:

- core/spectator/final cycle ranks are `4/1/5`;
- the embedded homology images intersect only at zero and span final `H1`;
- all 81 core and 243 joint cycles close exactly;
- core-first and spectator-first append orders produce the same edge records;
- every publication-conditioned instrument is positive, CP, and normalized;
- selected and rejected effects are exactly spectator-local;
- publishing the spectator's complete cycle log cannot change the core weights;
- both append orders sew for every publication;
- all register-matched Bell cross-ratios and direct ratios agree.

The largest CP residual is \(3.22\times10^{-15}\). The spectator-factorization,
spectator-publication, and append-order residuals are exactly zero. The largest
Bell-ratio residual is \(2.78\times10^{-17}\).

## Publication controls the available backreaction

The spectral response

\[
\Delta_f=\lambda_{\max}(A_f)-\lambda_{\min}(A_f)
\]

measures how strongly the next continuation probability can depend on the
coherent core state.

| Published information | Response \(\Delta_f\) |
|---|---:|
| none / final aggregate only | \(1\) |
| one event record | \(1/9\) |
| alternating quotient `d` | \(1/3\) |
| any two event records | \(0\) |
| complete append log | \(0\) |

For any two event records and for the full log,

\[
A_f=\frac1{27}I_{81}.
\]

The growth branch remains a valid classical random continuation, but it has no
state-dependent Hesse backreaction left. This strengthens the earlier
complementarity result: sufficiently complete publication does not merely
reduce a particular interference witness; it scalarizes the entire candidate
growth effect.

## Sensitivity control

A deliberately forbidden spectator coupling of strength

\[
\epsilon=\frac1{54}
\]

was added to the otherwise scalar full-log effect. Both branches remain
positive and normalized, but two states with the same core ledger and different
spectator cycles give ratios

\[
\frac1{53}
\quad\hbox{and}\quad
\frac1{17}.
\]

The ratio shift is approximately `0.03996`, and the nonfactorization residual
is exactly `1/54`. The gate therefore detects a small unread-spectator coupling;
the positive result is not a normalization tautology.

## Interpretation

This is the cleanest dynamical statement yet for the append-only line:

```text
connected but boundary-neutral durable memory
    -> transported identically
    -> cannot affect a local continuation ratio

records in the continuation's causal read
    -> may affect its local effect

history-complete publication
    -> scalarizes this Hesse backreaction
```

The relevant locality boundary is therefore not graph disconnection. It is the
public incidence/read boundary. A causally connected record can still be a
true spectator when its cycle has zero boundary at the interface.

## Scope

This proves existence of a connected-spectator-local delayed-publication
instrument. It does not derive the binary Hesse selected/complement branch as
the scalar CST law. Treating its retained outcome as a decorated continuation
tag is an explicit model choice. Nor is this yet an arbitrary-causet Bell
theorem.

## Next gate

Replace the one-vertex wedge by the smallest two-vertex overlap. Such an
attachment carries nonzero reduced-\(H_0\) cut flux and is therefore
register-adjacent rather than unread. The sharp prediction is:

1. erasing that cut-flux register must fail the Bell comparison;
2. conditioning the read class on the cut flux must restore it; and
3. no additional spectator information should be required.

That test will decide whether the boundary register already derived from
Mayer--Vietoris is exactly the locality interface, rather than merely useful
bookkeeping.

## Reproduction

```powershell
python working/append_only_connected_spectator_bell_gate.py
```

Machine-readable output is in
`working/append_only_connected_spectator_bell_gate.json`.
