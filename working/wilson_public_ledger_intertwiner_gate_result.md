# Public-interface versus Wilson-ledger gate

## Verdict

The proposed identification fails analytically:

```text
public archive label g  !=  Wilson cycle exponent h.
```

They are independent `Z3 x Z3` ledgers under the existing incidence law.  No
linear automorphism, including any causal-symmetry-compatible one, can turn
one into the other without selecting one hidden lift out of nine by a new
dynamical rule.

This does **not** invalidate either the character-twisted propagator or the
previous `O6` decoherence kernel.  It invalidates the stronger claim that the
latter has already been derived from the former.

## First obstruction: the old order diamond has no cycle

The old decoherence kernel is abstractly indexed by two linear extensions
`AB` and `BA`; it does not supply an edge lift or Wilson loop.  The project's
explicit minimal CST realization of two incomparable child births is the
three-event `V` causet:

```text
vertices = 3, Hasse edges = 2,
cycle rank = E - V + 1 = 0.
```

Changing `AB` to `BA` changes the order in which the same two births are
performed.  It does not create a Hasse cycle.  Therefore a nontrivial relative
phase on this order diamond can come from a birth-order cocycle or
bicharacter—as in the already certified coherent interchanger—but not from a
Wilson loop intrinsic to this graph.

## Stronger test on `K2,2`

Perhaps enlarging the graph to the first cycle-supporting causet could make
the Wilson exponent a function of the old interface data.  All

```text
9^4 = 6561
```

`Z3 x Z3` assignments on the four `K2,2` links were therefore enumerated.

For edge values `(a,b,c,d)` on `(02,03,12,13)`, the two ledgers are

```text
g = a+b+c+d
  = -sum(vertex charges),

h = a-b-c+d.
```

The first equality is the previously certified incidence/archive identity.
The second is the oriented Wilson exponent.

The unsigned incidence map has 729 full vertex-charge sectors.  Every such
sector has nine edge lifts, and their Wilson exponents run over all nine
elements of `Z3 x Z3`:

```text
full charge sectors                         729
edge assignments                           6561
edge lifts per full charge sector          9
distinct h values per full charge sector   9
distinct h values at each public g         9
multiplicity of every pair (g,h)           81
```

Thus even the **entire vector of four vertex charges**, not merely its public
total, fails to determine `h`.

The shortest exact counterexample is the cycle shift

```text
delta(a,b,c,d) = (t,-t,-t,t).
```

For every `t`, this preserves all four vertex charges and preserves `g`, but

```text
delta h = 4t = t.
```

At the zero interface, the nine possible `t` therefore give the same public
state and all nine possible holonomies.

## No covariant relabelling repairs it

All 48 automorphisms in `GL(2,3)` were tested.  A proposed relation

```text
g = A h
```

holds on exactly 729 of 6561 assignments for every invertible `A`: precisely
one of the nine hidden lifts in each conserved sector.

Every nonzero cycle shift moves that selected lift outside the relation.  The
current growth law has positive support on all those decoration histories, so
choosing only `h=A^{-1}g` would be new dynamics or postselection, not a
consequence of incidence conservation.

The contradiction is already present at `g=0`: any additive/covariant map
must send zero to zero, while the same zero public state supports every
nonzero `h`.

## Why the `O6` equality was real but insufficient

The previous test established the exact functional identity

```text
z_O6(x) = (1/6) sum_(c in O6) chi_c(x)
```

whether its argument `x` is called a public label or a Wilson exponent.  That
remains correct.  What was not established was equality of the arguments.

Across the full `K2,2` enumeration,

```text
z_O6(g) = z_O6(h)     on 3321 / 6561 assignments,
z_O6(g) != z_O6(h)    on 3240 / 6561 assignments.
```

The match fraction is exactly

```text
(1^2 + 2^2 + 6^2) / 9^2 = 41/81,
```

because the kernel values have multiplicities `1,2,6` and `g,h` are
independent.  Every `GL(2,3)` relabelling leaves the same mismatch count.  The
most economical explanation therefore wins: we evaluated the same positive
character mixture on two copies of the same finite group.

## Premortem decision

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | Graph homology and the finite `3^8` enumeration decide the premise. |
| Observable well-defined | FLAG | `g` is a retained physical mark; `h` is a cycle-supported observable with different support and transformation properties. |
| Smuggled assumptions | FLAG | Equating them selects one of nine hidden lifts. |
| Physical vs algorithmic | CLEAN | No optimization, sampling, or proposal order is involved. |
| Effect size | CLEAN | The obstruction excludes eight of nine lifts exactly. |
| Simplest alternative | FLAG | The common `O6` formula follows from the shared group alphabet. |
| Falsifiability | CLEAN | A unique `h` in every charge/public fibre would have passed. |

In accordance with the premortem rule, the planned future-extension sewing
test was stopped: there is no derived intertwiner to sew.

## What survives and where to go instead

The clean state space exposed by this failure is

```text
(public incidence state q, independent cycle memory h).
```

The old CST transition state retains `q` and quotients over the nine hidden
`h` lifts.  A decoration-sensitive quantum propagator must therefore enlarge
the state by cycle memory; it cannot reconstruct that memory from public
charge.

There is a better-motivated use for the Wilson character.  The earlier
chart-transported orientation analysis ended with a precise need: an
orientation read carries an exchange character and requires a cycle-supported
observable carrying the inverse character to form an invariant composite.
The new Wilson sector is exactly of that type.

So the next honest candidate is not `h=g`.  It is

```text
orientation exchange character x inverse Wilson character,
```

tested on an actual cycle-supporting patch for exchange invariance, positivity,
and spectator locality.  That uses the Wilson memory according to its natural
support rather than forcing it into the public archive ledger.

Reproduction:

```text
python working/wilson_public_ledger_intertwiner_gate.py
```
