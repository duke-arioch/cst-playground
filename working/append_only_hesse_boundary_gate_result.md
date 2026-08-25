# Append-only growth with a terminal Hesse boundary read

## Verdict

The minimal append-like architecture passes:

\[
\boxed{\text{immutable }\mathbb Z_3^2\text{ event log}
\;\longrightarrow\;
\text{permutation-invariant boundary fold}
\;\longrightarrow\;
Q_{\rm Hesse}.}
\]

No Hesse instrument acts during growth.  Each event writes a durable group
record into its own tensor factor.  At a terminal boundary, the records are
first combined by the abelian group law and the Hesse quotient is applied once.

The construction is exactly independent of the order of incomparable appends,
is projectively natural under further appends, and retains the full Hesse
\(\pi/3\) phase on the coherent aggregate sector.

## The boundary fold

For \(n\) durable records \(g_i\in G=\mathbb Z_3^2\), define

\[
A_n|g_1,\ldots,g_n\rangle
=\frac{1}{\sqrt{9^{n-1}}}
\left|\sum_i g_i\right\rangle.
\]

Every total group value has \(9^{n-1}\) preimages, so

\[
A_nA_n^\dagger=I_9.
\]

The map is invariant under every permutation of the event records.  Composing
it with the Hesse coisometry \(R:\mathbb C^9\to\mathbb C^3\) gives

\[
Q_n=R A_n,
\qquad
Q_nQ_n^\dagger=I_3.
\]

Thus \(E_n=Q_n^\dagger Q_n\) is a projector and \(I-E_n\) supplies a positive
complementary boundary outcome.

## Exact finite checks

| records | log dimension | fold residual | permutation residual | Hesse coisometry residual |
|---:|---:|---:|---:|---:|
| 1 | 9 | 0 | 0 | \(6.09\times10^{-17}\) |
| 2 | 81 | \(3.33\times10^{-16}\) | 0 | \(4.44\times10^{-16}\) |
| 3 | 729 | \(2.22\times10^{-16}\) | 0 | \(7.77\times10^{-16}\) |

All record permutations through \(n=3\) were exhausted.

For two arbitrary coherent append amplitudes, exchanging the birth order and
canonically swapping the event-indexed record factors gives residual

```text
1.39e-17.
```

After the boundary fold, the two orders agree to

```text
2.80e-17.
```

This is the append-only analogue of a CRDT merge: the immutable records remain
distinct, while their boundary summary uses an associative and commutative law.

## Naturality under further growth

Appending a definite record \(h\) translates the folded total:

\[
F_{n+1}J_h=T_hF_n
\]

for the unnormalized fold \(F_n\).  For normalized coisometries,

\[
A_{n+1}J_h=\frac13T_hA_n.
\]

The factor \(1/3\) is a common stage normalization, not history dependence.
Both identities hold with zero residual for all nine \(h\) from stages
\(1\to2\) and \(2\to3\).

The Hesse magnetic-translation phase section then transports \(T_h\) to the
boundary qutrit with maximum residual

```text
2.83e-16.
```

## Survival of the Hesse phase

Let \(|G;n\rangle\) be the normalized coherent sum of every \(n\)-record log
whose total is \(G\).  These nine fiber states satisfy

\[
A_n|G;n\rangle=|G\rangle.
\]

Consequently the terminal effect pulled back to their span is exactly the
original Hesse effect:

| records | pulled-effect residual | Bargmann phase | Bargmann magnitude |
|---:|---:|---:|---:|
| 1 | 0 | \(\pi/3\) | \(1/216\) |
| 2 | \(6.76\times10^{-17}\) | \(\pi/3\) | \(1/216\) |
| 3 | \(2.83\times10^{-16}\) | \(\pi/3\) | \(1/216\) |

Individual microhistory matrix elements dilute as the fiber multiplicity grows;
their three-point Bargmann magnitude falls by \(9^{-3}\) for each additional
record.  The full effect survives only on coherent aggregate fibers.  The model
therefore preserves the possibility of quantum comparison; it does not prove
that the growth state dynamically prepares the required coherence.

## What this changes

The Hesse phase no longer needs to be a force acting back on every birth.  It
can instead be an observable of the accumulated decorated history:

```text
growth:     append immutable causal and decoration records
boundary:   functorially aggregate the relevant homology data
observer:   apply the Hesse comparison quotient once
```

This is consistent with the successful parts of the program:

- incidence conservation determines which decorations are legal;
- Bell causality constrains scalar occurrence rates;
- durable records make incomparable births commute up to canonical swap; and
- quantum geometry lives in a later comparison algebra rather than in
  noncommuting repeated measurements of the past.

## Remaining assumption and next gate

The toy model assumes all event records already live in one canonical
\(\mathbb Z_3^2\) chart and may simply be added.  Real causal sets have changing
cycle spaces.  Their local homology coordinates are not automatically elements
of one fixed group.

The next decisive gate is therefore concrete:

1. take the smallest legal growth diamond whose cycle rank changes;
2. derive the incidence-induced maps from each local cycle space into the final
   boundary cycle space;
3. append records locally and push them forward along both growth orders; and
4. test whether the two accumulated boundary records agree without choosing a
   basis by hand.

Failure would confine this result to a shared-chart toy.  Success would supply
the missing functor that turns append-only decorated logs into a genuine CST
boundary observable.

## Premortem ledger

| check | status | note |
|---|---|---|
| analytical test first | CLEAN | Group-fold and tight-frame identities decide the test. |
| observable well-defined | CLEAN | Hesse is applied only to the permutation-invariant aggregate fiber. |
| smuggled assumption | **FLAG** | A common additive \(\mathbb Z_3^2\) chart is assumed, not derived. |
| algorithm artifact | CLEAN | Every record permutation through three appends is exhausted. |
| effect size | CLEAN WITH SCOPE | Aggregate phase remains full; individual microhistory entries dilute. |
| simplest alternative | CLEAN | This is a boundary coarse graining, not a derived growth force. |
| falsifiability | CLEAN | Explicit changing-core homology pushforwards must exist and commute. |

## Reproduction

```powershell
python working/append_only_hesse_boundary_gate.py
```

The complete certificate is `working/append_only_hesse_boundary_gate.json`.
