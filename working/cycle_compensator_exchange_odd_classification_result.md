# Exchange-odd orientation-cycle classification

## Verdict

The proposed exchange-odd loophole does **not** supply a parameter-free
feedback observable.

There is also an important correction. The certified birth-order interchanger
is an order-three chart transition between two descriptions of the same
geometry. It is not an involution swapping two distinct geometric supports.
Consequently demanding

```text
R^dagger B R = -B
```

was the wrong physical condition for support feedback. Mathematically that
space is exactly zero anyway.

The actual antiunitary causal reflection `J` does have odd operators. After
requiring genuine cycle activity, the space has real dimension three, but it
contains no Hermitian involution. Sharpness therefore cannot select a unique
cycle-active reflection-odd read.

## Order-three chart theorem

For incidence pairing exponent `s=0,1,2`, the compensated chart operator is

```text
R_s = diag(omega^s,omega^-s) tensor Z^s,
R_s^3=I.
```

The nontrivial `R_s` has eigenvalue multiplicities `(2,2,2)`. Its adjoint
action on `M6` decomposes exactly as

```text
character              1     omega     omega^2     -1
complex dimension     12       12         12        0.
```

The missing `-1` sector is forced analytically: an order-three linear map can
have only cube roots of unity as eigenvalues. The direct real-Hermitian solve
also gives dimension zero.

Thus there is no operator odd under the chart connection. More importantly,
there should not be one: chart exchange is gauge transport, not a binary
geometric outcome.

## Antiunitary reflection classification

On the 12-real-dimensional chart-invariant Hermitian algebra, the certified
antiunitary reflection splits the space as

```text
J-even       dimension 7
J-odd        dimension 5.
```

Further restrictions give

```text
J-odd and genuinely cycle-active       dimension 3
J-odd and orientation-offdiagonal      dimension 2.
```

The simplest sharp `J`-odd involution is `sigma_z tensor I3`, but it merely
reads which conjugate orientation sector was retained. It has no cycle content
and does not derive geometry feedback.

Both quadratures of the new compensated coherence,

```text
A = C+C^dagger,
B_phase = -i(C-C^dagger),
C = |+><-| tensor X,
```

are chart invariant, sharp involutions, and `J`-even. The imaginary quadrature
is odd only under the bare unitary part of `J`. Promoting that unitary part to
an independent physical support swap would be a new axiom.

## Exact cycle-active no-sharpness certificate

Every chart-invariant, `J`-odd Hermitian operator with both pure partial traces
removed has the three-real-parameter form

```text
B(t,z) = t diag(1,-1/2,-1/2,-1,1/2,1/2) + O(z),

O_05=z,       O_13=-z,
O_50=conj(z), O_31=-conj(z).
```

No member is an involution. If `B^2=I`, the isolated indices 2 and 4 require
`t^2/4=1`. The offdiagonal entry of the `(0,5)` block of `B^2` is then
`(3t/2)z`, so `z=0`. But the index-0 diagonal square becomes `t^2=4`,
contradicting `B^2=I`.

A numerical global search reproduces the exact obstruction: the best
Frobenius residual is `sqrt(2)`, with two unavoidable zero eigenvalues.
Therefore neither exchange oddness nor sharpness selects a cycle-active
feedback read.

## Correction to the preceding cylinder

The complete-port result remains unchanged and exact:

```text
sum_r K_(s,r)^dagger K_(s,r)=p_s I,
```

so retaining both sharp ports never changes the geometry marginal.

The earlier residual-one calculation for assigning `E_+/-` to two supports
was only a conditional diagnostic: it treated the chart interchanger as if it
also swapped those supports. No such support action had been derived, so that
residual is not an unconditional covariance rejection.

The sound conclusion is narrower but still decisive:

```text
complete-port geometric feedback          exactly inert
nontrivial F_s=p_s I+g_s A family          lawful but unselected
chart-odd rescue                           impossible
J-odd cycle-active sharp rescue            impossible
actual geometric-support representation    not yet classified.
```

## Next justified gate

The next task is geometric rather than another operator guess: enumerate the
stage-four-to-five precursor supports, quotient them by actual causet
automorphisms, and derive their representation on the local register. Only
then can support-indexed positive effects be classified without confusing
natural-order chart transport with physical support exchange.

