# Character-twisted propagation on the minimal conserved cycle

## Result

This gate passes, with one important qualification.

A `Z3 x Z3` character-twisted link propagator can distinguish two `K2,2`
decorations that have exactly the same unsigned-incidence vertex charges.  It
does so through a genuine Wilson phase, while passing finite-connection gauge
covariance, antiunitary conjugation, maxima exchange, spacelike Weyl sewing,
and strong positivity.

Moreover, averaging the Wilson response over the six-character orbit `O6`
reproduces the previously classified decorated-diamond overlap function
exactly:

```text
z(0,0) = 1
z(1,1) = z(2,2) = -1/2
z(g) = 0 otherwise.
```

This is a real structural connection between the incidence-cycle and quantum
measure arms.  It is not yet a derivation of their physical identification:
the older kernel's argument is a public final-interface label, whereas the
new argument is a hidden Wilson exponent.  A map between those ledgers remains
the next gate.

## Minimal construction

Use the two-level causet with minima `0,1`, maxima `2,3`, and Hasse graph
`K2,2`.  Compare the zero decoration with the cycle flow

```text
phi_02 =  t,    phi_03 = -t,
phi_12 = -t,    phi_13 =  t,
```

for nonzero `t in Z3 x Z3`.  Every vertex has zero unsigned-incidence charge
in both histories, so the existing charge-state growth description identifies
their terminal interface and gives them the same future incremental law.

The oriented loop `0 -> 2 <- 1 -> 3 <- 0` has relative exponent

```text
h = phi_02 - phi_12 + phi_13 - phi_03 = 4t = t  (mod 3).
```

For a character `chi_c(g)=omega^(c.g)`, the twisted relative propagator is

```text
W_c(t) = chi_c(h) = omega^(c.t).
```

This is why the earlier `1-2-1` diamond was the wrong test: its analogous
charge-preserving cycle shift is oriented-pure-gauge.  `K2,2` is the first
minimal support on which the conserved hidden cycle has nonzero holonomy.

## Exhaustive scan

All eight nonzero flows and all eight nontrivial characters were tested.

```text
flow-character pairs                         64
c.t = 0 / 1 / 2 counts                      16 / 24 / 24
nontrivial phases detected                   48 / 64
blind orthogonal character-flow pairs        16 / 64
maximum Wilson identity residual             7.11e-16
maximum gauge-holonomy residual              0
maximum gauge-operator covariance residual   6.96e-16
maximum conjugation residual                 6.47e-16
maximum maxima-exchange residual             6.47e-16
maximum sibling Weyl pairing                 0
```

The 16 blind pairs are required, not a failure: a character cannot detect a
flow in its kernel.  Maxima exchange reverses the loop and complex-conjugates
the phase.  Character conjugation does the same.  The chronological CCR
pairing of the two spacelike sibling births remains exactly zero, so the new
phase is Wilson/interface interference rather than a spurious noncommuting
spacelike write.

## The `O6` connection

The earlier Bochner classification selected

```text
O6 = {(0,1),(0,2),(1,0),(1,1),(2,0),(2,2)}.
```

The uniform charged-probe response is

```text
z_W(g) = (1/6) sum_(c in O6) chi_c(g).
```

Direct evaluation gives the old kernel with maximum residual `1.67e-16`.
The full translation Gram matrix

```text
K(g,h) = z_W(g-h)
```

has eigenvalues, up to roundoff,

```text
(0,0,0, 3/2,3/2,3/2,3/2,3/2,3/2),
```

so strong positivity is automatic from the positive character mixture and is
also verified numerically.

The useful interpretation is now concrete: the old, apparently abstract
Fourier overlap is exactly what six conjugation/covariance-related charged
probe sectors would report about a finite connection holonomy.  The selection
of `O6` came from the earlier normalization and symmetry classification, not
from fitting this test.

## What this adds—and what it does not

It adds the first nontrivial decoration-sensitive propagator compatible with
the conserved incidence state.  Hidden cycle memory is no longer merely an
unread archive label: it has a gauge-invariant quantum read, and that read has
the same functional form as our parameter-free positive decoherence kernel.

It does **not** yet add geometric backreaction, a full cylinder quantum measure,
or a derivation from causal order alone.  Two assumptions remain exposed:

1. edge decorations are being interpreted as a finite connection;
2. the previous public interface label must be related to this Wilson exponent
   before the algebraic equality becomes a physical intertwiner.

This qualification follows the premortem check: without it, equal group
alphabets and equal Fourier functions could be mistaken for a derived physical
identification.

## Next gate

Do not add another free coupling yet.  The next minimal test should try to
derive—or rule out—the missing ledger map.

Take the two birth orders that define the older decorated-diamond kernel,
reconstruct their edge-incidence histories, and ask whether the difference of
their hidden lifts has Wilson exponent equal (up to an allowed `S3`-covariant
automorphism) to the shared public label `g`.  Require simultaneously:

```text
incidence conservation,
path/order covariance,
compatibility with the existing O6 overlap,
future-extension/spectator locality,
no state-dependent geometry feedback.
```

Pass: the previous decoherence kernel acquires a propagator derivation and we
have a coherent minimal quantum-decoration dynamics.  Fail: the present result
remains a useful new connection observable, but the match to `O6` is only an
algebraic analogy and should not be used to claim CST-to-QG closure.

Reproduction:

```text
python working/twisted_character_interface_gate.py
```
