# Retained-record Hesse sewing gate

## Verdict

The minimal retained-record completion also fails:

\[
\boxed{\text{no unitary acting only on the two outcome records sews the
singleton/pair square}.}
\]

This is exhaustive within the passive-record class.  Each Hesse read is given
its canonical binary pure Stinespring dilation,

\[
V_E|\psi\rangle=
\sqrt E|\psi\rangle|0\rangle+
\sqrt{I-E}|\psi\rangle|1\rangle,
\]

and both records are retained.  After the two births, the joint record has
dimension four.  Every possible \(4\times4\) record unitary is included through
the exact unitary-Procrustes solution.

The optimum is essentially the identity and leaves relative isometry residual

\[
\boxed{0.135290}.
\]

A diagonal phase or bicharacter correction gives the same residual.  Thus the
kind of record phase that repaired the earlier newborn-factor diamond cannot
repair this overlapping ancestral read.

## Why the test is decisive in its class

Let \(A_i\) and \(B_i\), \(i=1,\ldots,4\), be the joint-outcome Kraus operators
along the two orders, and collect their vectorizations as columns of \(A\) and
\(B\).  A passive retained-record interchanger exists exactly when

\[
A=B U
\]

for some \(U\in U(4)\).  Equivalently the nonselective Choi matrices agree,

\[
AA^\dagger=BB^\dagger.
\]

The optimal \(U\) is therefore obtained by one \(4\times4\) singular-value
decomposition.  There is no local optimizer or sampling uncertainty.

For the marked top-4 singleton against the pair effect:

| diagnostic | result |
|---|---:|
| first path TP residual | \(1.55\times10^{-15}\) |
| second path TP residual | \(1.78\times10^{-15}\) |
| relative Choi-channel mismatch | **0.069373** |
| best diagonal-record-phase residual | **0.135290** |
| best arbitrary-record-unitary residual | **0.135290** |
| record-unitary unitarity residual | \(4.57\times10^{-16}\) |

The selected/selected branch reproduces the preceding Choi-ray failure
\(0.257113\) exactly.

The two Choi matrices have equal nonzero spectra to
\(2.84\times10^{-14}\), despite being different matrices.  The obstruction is
therefore their orientation in operator space, not unequal total noise or an
incorrect normalization.

## Covariance and spectator controls

Repeating the calculation for the top-related singleton gives the same results;
the largest diagnostic difference is \(4.52\times10^{-10}\), caused by numerical
square roots across degenerate eigenspaces and below the declared tolerance.

Tensoring a neutral two-dimensional identity spectator changes the normalized
Choi and Procrustes diagnostics by only \(3.82\times10^{-15}\).  The obstruction
is again local to the overlapping marked cores.

## Interpretation

The earlier coherent interchanger succeeded because each birth created and
measured only its own new memory factor.  The two factors were independent, so
their retained records could be exchanged coherently.

Here both instruments read and disturb the same ancestral \(\mathbb Z_3^2\)
cycle memory.  Retaining the records does not undo that order dependence.

This rules out:

- scalar-rate repair;
- a Perron selector for those rates;
- record swaps;
- diagonal record phases, including bicharacter phases; and
- every other passive unitary on the joint record.

It does not rule out an interchanger that acts on the cycle system itself.  But
such an operator is new physical interaction data.  Allowing an arbitrary unitary
on the full final system would be vacuous: any two isometries with the same input
dimension can be related by some output unitary.

The remaining meaningful alternatives are therefore sharply separated:

1. derive a particular system-acting braided interchanger from the existing
   \(\mathbb Z_3^2\) incidence/Weyl action; or
2. abandon overlapping measurement of ancestral cycle memory and reformulate
   the Hesse content as newborn-only durable memory.

We should not search arbitrary full-space unitaries.  The next calculation is
worth doing only if the incidence and Weyl symmetries specify a small candidate
interchanger family before fitting.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Existence reduces exactly to Choi equality and a \(4\times4\) Procrustes problem. |
| observable well-defined | CLEAN | Complete Stinespring isometries are compared on the full ancestral core. |
| smuggled assumption | CAUGHT AND SCOPED | Binary Lüders dilation is a model choice; all passive record interchangers are nevertheless exhausted. |
| algorithm artifact | CLEAN | Top exchange and a neutral identity spectator preserve the diagnostic. |
| effect size | CLEAN | Record-unitary residual 0.135 and Choi mismatch 0.069. |
| simplest alternative | CLEAN | Shared-memory disturbance explains the failure. |
| falsifiability | CLEAN | A zero Procrustes residual would have supplied the exact interchanger; it does not. |

## Reproduction

```powershell
python working/hesse_marked_core_stinespring_gate.py
```

The full certificate is `working/hesse_marked_core_stinespring_gate.json`.
