# Completion-read / Weyl-support classification

## Question

Does register-aware locality permit the diagonal Weyl modes carried by the
decorated-diamond state to enter a complete three-cylinder response?  If so,
does the resulting read force noncommutativity?

## Premortem correction

The raw statements

```text
7   reads completion 2 only
11  reads completion 3 only
15  reads both
```

do **not** themselves identify the completion records with the two Weyl
coordinates.  Earlier work deliberately kept the public completion-location
record separate from the qutrit archive.  The classification therefore has
two layers:

1. an unconditional operator-completeness theorem;
2. a conditional minimal model assigning Weyl subalgebras to the reads.

## Unconditional completeness theorem

Write the centered, probability-weighted cylinder effects as

```text
A_7 + A_11 + A_15 = 0.
```

Then

```text
A_15 = -(A_7+A_11).
```

Consequently a Weyl mode invisible to both single-completion reads cannot
appear only in the both-completion cylinder.  The diagonal diamond mode can
backreact only if support `7` or support `11` already has access to its Weyl
line.  Joint access at `15` alone is insufficient.

This conclusion uses only completeness and is independent of how the qutrit
is coordinatized.

## Minimal closed-read classification

Conditionally impose the natural operational closure rule that each
nontrivial single-completion read is a minimal subgroup-spanned Weyl
`*`-subalgebra.  `Z3^2` has four such lines, each giving a three-dimensional
qutrit MASA:

```text
first axis       <(1,0)>
second axis      <(0,1)>
diamond line     <(1,1)>
anti-diagonal    <(1,2)>.
```

All 16 ordered assignments were classified:

```text
same-line assignments                           4
distinct-line assignments                      12

distinct, includes diamond line                 6
distinct, excludes diamond line                 6.
```

If both reads use the same line, their algebra is one MASA and is commuting.
If they use distinct lines, the two MASAs generate all of `M3`.  Moreover any
two nonzero centered Hermitian elements from distinct Weyl lines fail to
commute.  This follows by Clifford conjugating the pair to clock and shift: a
nonzero shift-line matrix connects every pair of clock eigenvectors, so
commutation forces the clock observable to be scalar.

Therefore the six responding distinct-line assignments would simultaneously
produce diamond backreaction and force qutrit noncommutativity.  But six
equally admissible distinct-line assignments are quantum and inert.  The raw
read lattice does not choose between them.

## Actual causal-exchange test

The finite census contains

```text
|GL(2,3)|                              48
involutions                            14.
```

The completion swap acts as

```text
C = [[0,1],[1,0]],
```

while the certified theta-support reflection acts as

```text
s = [[0,2],[2,0]] = -C.
```

Every invertible linear candidate for the missing incidence bridge was tested
against

```text
T C = s T.
```

There are exactly four intertwiners.  All four send the two completion basis
lines to the two theta clock/shift axes.  None sends either completion line to
the diamond line.

Thus the minimal linear, exchange-equivariant identification gives

```text
two distinct read MASAs       -> M3 forced
diamond Fourier response      -> excluded
geometric backreaction        -> zero.
```

The previously used inversion `P`, by contrast, fixes every Weyl line; it
cannot by itself represent two distinct completion reads as complementary
MASAs.  This confirms that the earlier triangle was a compatible realization,
not the missing incidence functor.

## Verdict

```text
both-only diamond response allowed                         NO
raw CST access selects Weyl alignment                      NO
distinct minimal reads force M3                            YES
responding noncommutative alignments exist                 YES
inert noncommutative alignments exist                      YES
linear exchange-equivariant completion/theta bridge responds NO
general theorem from current postulates                    NOT QUITE
```

This is a strong narrowing.  A responding triangle is mathematically
possible, but it lies outside the minimal bridge respecting the already-known
completion exchange and theta reflection.  It would require a nonlinear or
non-equivariant identification, a different interface carrier, or an explicit
new boundary/alignment datum.

The natural conclusion is that the current CST structure robustly selects
noncommutative qutrit **kinematics** while its minimal symmetric coupling to
geometry is Fourier-orthogonal and inert.  Continued attempts to obtain
backreaction merely by rotating the existing triangle would now be ad hoc.

Machine artifact:
`completion_location_weyl_read_support_classification.json`.

