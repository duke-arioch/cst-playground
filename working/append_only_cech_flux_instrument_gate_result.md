# Čech composition of simultaneous cut-flux instruments

## Verdict

Pairwise cut-flux instruments compose associatively and remain Bell-local—but
only after the Čech redundancy is removed.

The correct rule is now sharper:

```text
form the event-boundary / Čech-invariant ledger first
    -> apply the quantum read there
    -> publish only functions that descend to that ledger

do not instrument or publish independent pair-chart representatives
```

## Raw and physical ledgers

For the common three-component cut, let

\[
z_{01},z_{12},z_{20}\in K=\mathbb F_3^2
\]

be the three oriented pairwise cut registers. They contribute to the three
event boundaries as

\[
\begin{aligned}
k_0&=z_{01}-z_{20},\\
k_1&=-z_{01}+z_{12},\\
k_2&=-z_{12}+z_{20}.
\end{aligned}
\]

The map has rank four and exact kernel

\[
(z_{01},z_{12},z_{20})
\sim
(z_{01}+t,z_{12}+t,z_{20}+t),
\qquad t\in K.
\]

Thus:

```text
raw pair-chart states             9^3 = 729
Čech representatives per history       9
physical closed histories          729/9 = 81
```

The normalized nine-to-one Čech fold is a coisometry with residual
\(1.11\times10^{-16}\). Every fiber is exactly one diagonal-relation orbit;
there are no extra identifications and no missing relations.

## Hesse read descends exactly

The physical terminal label is

\[
d=k_0-k_1.
\]

In raw pair coordinates, characteristic three gives

\[
d=-(z_{01}+z_{12}+z_{20}).
\]

This formula is simultaneously:

- invariant under the diagonal Čech shift;
- symmetric in the three pair interfaces;
- independent of pair append order; and
- independent of binary parenthesization.

The direct raw-pair Hesse map equals

\[
Q_{\rm raw}=Q_{\rm physical}A_{\rm Cech}
\]

with residual \(3.47\times10^{-18}\). Its effect is invariant under all nine
Čech shifts, and pulling it back to the physical ledger recovers the existing
81-state effect with residual \(1.39\times10^{-17}\).

All six pair orders and both parenthesizations have exact zero residual. This
is the desired compositional result: the delayed-publication Hesse read is not
merely pairwise local; it is coherent under the first nontrivial Čech relation.

## Why two independent pair registers fail

Three controls omitted one of the raw pair registers and applied an otherwise
valid Hesse fold to the remaining two. Every control is a normalized
coisometry, so CP normalization cannot detect the mistake.

Nevertheless, every one fails identically:

```text
relative Čech-gauge defect             0.866025 = sqrt(3)/2
labels encountered around one orbit          9 / 9
physical-effect mismatch                  1/27
compressed physical response                  0
```

The apparent two-register Hesse response is entirely a choice of redundant
pair chart. Averaging it over the Čech orbit removes the response exactly.

This is the dynamical version of the earlier memory overcount: independent
pairwise registers do not merely store too many states; they can manufacture a
spurious quantum observable on the redundant directions.

## Publication distinguishes quotient from representative

Starting with a normalized physical orbit state:

| Published datum | Support remaining in physical quotient |
|---|---:|
| nothing | 1 |
| one raw pair register | \(1/9\) |
| complete raw pair triple | \(1/9\) |
| a Čech-invariant pair difference | 1 |
| terminal label `d` | 1 |

Publishing one raw representative therefore ejects exactly

\[
1-\frac19=\frac89
\]

of the state from the physical quotient subspace. Publishing all three raw
registers does no further damage: one register already determines the diagonal
Čech representative within an orbit.

This does not mean information has literally disappeared. It means that
making a redundant coordinate into a public fact enlarges the physical theory;
the 81-state quotient is no longer its state space. Such a publication is not
an allowed operation in the present architecture.

## CP and Bell gates after descent

All ten delayed-publication choices were applied on the physical 81-state
ledger and lifted through the Čech embedding. Every selected/complement
instrument is positive and CP normalized.

```text
worst CP residual                    3.22e-15
worst Čech pullback residual         1.39e-17
worst neutral-spectator Bell residual 2.78e-17
```

The publication-response hierarchy is unchanged:

| Publication | State-dependent response |
|---|---:|
| none / final aggregate | 1 |
| one event | \(1/9\) |
| quotient `d` | \(1/3\) |
| any two events / full log | 0 |

Thus Čech descent does not weaken the earlier instrument. It removes only
redundant pair-chart information.

## Characteristic-three role

The general relation-invariant expression

\[
d=2z_{01}-z_{12}-z_{20}
\]

exists before specializing the field. What is characteristic-three-specific
is its fully pair-symmetric form

\[
d=-(z_{01}+z_{12}+z_{20}).
\]

Under a common diagonal shift, the symmetric sum changes by \(3t\). The tested
prime scan gives:

| field | symmetric sum descends? |
|---:|:---:|
| \(\mathbb F_2\) | no |
| \(\mathbb F_3\) | yes |
| \(\mathbb F_5\) | no |
| \(\mathbb F_7\) | no |

So characteristic three again converts an otherwise marked construction into
one symmetric under all three causal interfaces.

## What this changes in the architecture

The viable fundamental record is not:

```text
a bag of independently measurable pairwise fluxes.
```

It is:

```text
event-indexed relative chains and public boundaries
    -> quotient by higher-overlap Čech relations
    -> closed physical ledger
    -> quantum comparison / publication instrument
```

This ordering matters. Applying an instrument before the relation quotient can
turn representation redundancy into apparent physics.

## Scope and next step

This proves composition on the first nontrivial symmetric triple interface. It
does not prove descent for arbitrary covers or arbitrary quantum reads.

The next useful step is no longer another isolated census. It is to formulate
and prove the emerging chain-complex statement:

> Any read that factors through the total boundary kernel and is constant on
> Čech-relation orbits inherits append-order associativity; if its effect acts
> only on the resulting register-aware read factor, it also inherits Bell
> locality under boundary-neutral refinement.

That theorem would turn the successful finite gates into a reusable toy-model
foundation rather than a growing list of examples.

## Reproduction

```powershell
python working/append_only_cech_flux_instrument_gate.py
```

Machine-readable output is in
`working/append_only_cech_flux_instrument_gate.json`.
