# Six-cycle causal crown and the first mod-3 seam counter

## Verdict

The six-cycle causal crown is the first model in this line whose oriented,
pointwise-marked seam composition contains the required `C3` clock.

```text
intrinsic causal annulus                    PASS
flat Z3 flux transfer                       PASS
causal product seam                         PASS
oriented seam group C3                      PASS
two nontrivial cube-root characters         PASS
reflection-covariant conjugate doublet      PASS
match to existing incidence compensator     PASS
physical Dehn twist                         NOT YET CERTIFIED
```

This is a candidate causal **mod-3 seam counter**, not yet a proof of ribbon
topological spin.

## Why six boundary events are minimal for this mechanism

The four-cycle boundary of the minimal annulus has only the Klein-four seam
group, whose elements have order one or two. It cannot support a nontrivial
cube-root character.

The next bipartite cycle is the six-cycle crown. Its rank-preserving rotations
contain an order-three subgroup. This is the smallest boundary-cycle
enlargement that can possibly carry the required clock.

## Primitive causal construction

The crown uses rank sizes

```text
3,6,3
```

and is the three-cell version of the previously certified `2,4,2` annulus.
Its causal order alone produces

```text
C0,C1,C2                    12,24,12
Betti numbers               (1,1,0)
boundary components         2
boundary lengths            6,6
flat holonomy pairs         (0,0),(1,1),(2,2).
```

Six cross-boundary Hasse covers form a perfect matching. Adjacent matches cut
the annulus into six two-triangle disks, certifying a product seam.

## Composition and the seam groups

There are six order-isomorphisms between the future and past crown boundaries.
With pointwise boundary records, their seam permutations form

```text
D3 = S3
```

with element orders

```text
1,2,2,2,3,3.
```

The orientation-preserving subgroup is

```text
C3 = {1,r,r^2}.
```

Its cube-root characters are exactly

```text
(0,0,0), (0,1,2), (0,2,1)
```

in additive exponent notation. Thus there are precisely two nontrivial,
complex-conjugate choices.

All six composite order complexes again have pure three-dimensional
solid-torus homology `(1,1,0,0)` and torus-boundary homology `(1,2,1)`.

## Why orientation is essential

The full reflection-containing group `D3` has no nontrivial scalar
cube-root-valued character. Reflection conjugates

```text
r -> r^-1,
```

which exchanges the two nontrivial `C3` characters.

The minimal reflection-covariant carrier is therefore the conjugate doublet

```text
R = diag(omega,omega^2),
S = orientation exchange,

R^3 = S^2 = I,
S R S = R^-1.
```

All residuals are zero to floating precision. This is not a newly invented
repair: the project’s existing full-holonomy compensator independently
selected the unique character line

```text
{(0,0),(0,1),(0,2)}
```

and already certified the conjugate orientation pair, exact reflection
compensation, Bell locality and zero disjoint-spectator leakage. The machine
cross-check confirms that carrier matches the crown `C3` doublet.

This provides a new reason why the minimal decoration needed both a three-state
clock and an orientation-conjugate pair.

## The decisive marked/unmarked distinction

If the future crown is unmarked, all six gluings are isomorphic with the past
held fixed. The `C3` counter is then gauge.

If both boundaries are fixed pointwise, all six gluings are mutually distinct
and compose by `D3`; the oriented three are the physical `C3` candidates.

Therefore the mechanism requires durable boundary records. Natural labels do
not qualify. The next test must derive the necessary point records from the
existing incidence archive rather than adding named vertices by hand.

## Why this is not yet a Dehn twist

One crown rotation advances the matched seam endpoints by one of three cells.
That supplies an additive mod-3 counter. It has not yet been shown that

```text
three advances = one closed ribbon winding
```

in a functorial framed cobordism. A finite boundary rotation can otherwise be
only a marked-interface operation, not a Dehn twist fixing the physical
boundary.

The remaining gate is consequently precise:

1. realize the six point records using durable incidence/compensator data;
2. sew three oriented advances while quotienting every natural label;
3. certify a closed noncontractible seam winding on the composite boundary;
4. verify that the existing character cylinder represents it as
   `chi_c(h)`;
5. retain reversal covariance, Bell locality and spectator factorization.

Passing that test would supply the missing causal origin of the candidate
quantum-double `T`. Failure would demote the `C3` seam counter to a useful but
non-ribbon boundary clock.

Reproduction:

```text
python working/crown3_annular_twist_gate.py
```

Machine-readable output is in `crown3_annular_twist_gate.json`.
