# Chart-transported coherent read gate

## Question

The fixed coherent orientation effect failed exchange covariance. Can it be
made physical by treating it as a chart-dependent section transported by the
certified incidence interchanger—and if so, does incidence select the section?

## Flat transport succeeds

Natural orders of the same incomparable births form a chart groupoid.
Adjacent swaps carry the conjugate-orientation interchanger, and the effect is
transported with the amplitude:

```text
A_chart = U_chart A_base,
E_chart = U_chart E_base U_chart^dagger.
```

All six charts were audited for every one of the `9^3=729` public-label
triples. A representative four-event cylinder used all 24 charts.

```text
worst three-event path-independence residual    7.95e-16
worst amplitude-transport residual              2.54e-15
worst transported-probability residual          1.17e-15
four-event transported-probability residual     7.22e-16
```

Thus the incidence bicharacter defines a flat effect bundle, and an
off-diagonal coherent read can be generally covariant when transported as
part of the cylinder data. The fixed-matrix control still varies by as much as
`0.75` across natural birth orders.

Changing the base chart while transporting the base effect reconstructs the
same section to `6.66e-16`. That is ordinary gauge freedom.

## What incidence does not select

Flatness makes the space of parallel sections isomorphic to the effect fibre
at any one chart. The normalized positive orientation effects invariant under
antiunitary `J` are

```text
E(c,theta)
 = [[1/2, c exp(-i theta)],
    [c exp(i theta), 1/2]],
0 <= c <= 1/2.
```

This is a two-real-parameter disk. Its pure boundary is the full phase circle
`c=1/2`; `J` leaves every phase on that circle invariant to `1.12e-16` and
therefore selects none.

Varying the relative past/future boundary phase changes the exact-action line
event factor through

```text
0 <= line factor <= 1,
transverse factor = 1/2,
```

so changing the base effect is physical, not a chart gauge. The intrinsic
archive channel does not resolve the freedom: it contracts the off-diagonal
mode with spectral radius `0.8954748`, leaving only the incoherent fixed
effect.

## Verdict

```text
incidence-defined relative chart connection       YES
flat coherent effect section                       YES
general covariance after effect transport          YES
unique base effect from incidence                   NO
phase selection from J                             NO
coherent Perron/fixed effect                        NO
derived local bulk dynamics                         NO
consistent cosmological boundary-bundle data        YES.
```

This corrects the strongest reading of the preceding result. Coherence is not
intrinsically noncovariant; a transported coherent section is valid. What
fails is fundamental selection: the section requires a freely chosen
cosmological phase frame and visibility.

## Structural next step

The off-diagonal orientation operator carries a nontrivial exchange character.
Instead of choosing its phase at the boundary, the minimal genuinely local
possibility is to tensor it with an incidence/cycle observable carrying the
inverse character. Their composite could be exchange-invariant while retaining
coherence. This gives a sharply defined compensator gate connecting the
orientation doublet back to decorated CST cycle memory.

Reproduce with:

```text
python working/chart_transported_orientation_read_gate.py
```

