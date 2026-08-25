# Full `Z3 x Z3` Wilson-memory orientation compensator

## Verdict

The compensator survives the stronger full-holonomy audit.

The project had already constructed and Bell-tested the orientation-cycle
observable

```text
A = |+><-| tensor X_cycle
  + |-><+| tensor X_cycle^dagger.
```

The new `K2,2` result raised a legitimate concern: a conserved charge sector
contains nine `Z3 x Z3` Wilson holonomies, while `X_cycle` acts on one qutrit.
Was one component selected by hand?

The answer is no, within the minimal causal-covariant character class.  The
actual causal `S3 x J` action uniquely selects the qutrit character carrier,
and using it retains all nine hidden lifts rather than imposing the rejected
condition `h=g`.

## Symmetry selects the quotient

The 12 causal actions on the full holonomy group induce dual-character orbits
of sizes

```text
1 + 2 + 6.
```

There is exactly one three-character subset that simultaneously

```text
contains the trivial character,
is invariant under all causal actions,
is closed under conjugation,
is closed under character addition.
```

In the explicit project convention it is

```text
C3 = {(0,0),(0,1),(0,2)}.
```

Thus the qutrit consists of the trivial character and one conjugate pair.  The
choice between `(0,1)` and `(0,2)` is orientation reversal, already retained
by the conjugate orientation doublet.  No additional phase direction is
chosen.

This is a minimality result: it selects the unique causal-covariant qutrit
carrier.  It does not exclude larger six- or nine-character carriers.

## What happens to the nine hidden lifts

Let the full Wilson holonomy be `h=(x,y)`.  The selected character reads

```text
r(h)=y in Z3.
```

The orthogonal `x` coordinate is not set to zero and is not correlated with
public charge.  It is simply invisible to this read.

Across all `6561` decorated `K2,2` edge assignments:

```text
complete vertex-charge sectors             729
hidden holonomies per charge sector        9
qutrit residues per charge sector          (3,3,3)
orthogonal-holonomy spectator residual      0
```

Therefore the construction performs a character quotient

```text
Z3 x Z3 -> Z3,
```

not a postselection.  All nine histories remain supported; three are read as
each qutrit value.  This is precisely why it avoids the public/Wilson ledger
no-go.

The associated normalized phase frame has rank three, exactly three distinct
columns, and frame-operator residual `2.96e-16`.  Its covariance residual under
all 12 causal actions is exactly zero.

## Revalidated compensator gates

The existing compensator, affine Bell, and support-census scripts were rerun.

```text
bare orientation exchange residual          1.7320508076
compensated exchange residual                1.29e-15
hexagon residual                             1.92e-15
braid residual                               1.57e-16
antiunitary J residual                       0
disjoint-support residual                    0
full-holonomy spectator residual             0
affine register-aware Bell gate              PASS
cycle-creating births audited                7290 / 7290
```

For

```text
E_+-(eta) = (I +/- eta A)/2,
```

positivity still holds exactly for `|eta|<=1`; `|eta|=1` gives the sharp
projective endpoints.  The stronger test does not select `eta`.

## Why this is not the old `O6` coincidence

The natural compensator uses the unique **small** causal character line

```text
{(0,0),(0,1),(0,2)}.
```

It does not use the six-character `O6` mixture from the decorated-diamond
decoherence kernel.  This separation is conceptually healthy:

- `O6` defines a positive overlap averaged over six probes;
- the compensator needs one conjugate character pair carrying a definite
  exchange charge;
- public charge and Wilson holonomy remain independent.

The new test therefore strengthens the compensator without reviving the
failed identification between the two ledgers.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | All causal actions, character subsets, and `6561` lifts are exhausted. |
| Observable well-defined | CLEAN | It is a supported Wilson character, not a raw-holonomy grouping. |
| Smuggled assumptions | CLEAN for minimal existence | The qutrit carrier is unique; `eta` and preference over larger carriers remain unselected. |
| Physical vs algorithmic | CLEAN | No sampled birth order or fitted phase is used. |
| Effect size | CLEAN | The bare defect is `sqrt(3)` and cancellation is exact. |
| Simplest alternative | CLEAN | The unique invariant carrier excludes an arbitrary character choice. |
| Falsifiability | CLEAN | Nonuniqueness, lost lift support, leakage, or Bell failure would reject it. |

## What this establishes

We now have the exact chain

```text
independent hidden Wilson memory h in Z3^2
    -> unique minimal causal character qutrit
    -> inverse orientation-exchange character
    -> invariant positive orientation-cycle read
    -> exact register-aware Bell locality.
```

This is a genuine quantum kinematic layer derived from decorated incidence and
causal symmetry.  It still does not select the read strength or make the
quantum record alter geometric growth.  Earlier feedback cylinders already
showed that retaining both outcomes leaves the geometry marginal unchanged,
while nontrivial feedback introduces an unfixed positive coefficient.  The
present result repairs the carrier justification, not that dynamical gap.

Reproduction:

```text
python working/full_holonomy_orientation_compensator_gate.py
```
