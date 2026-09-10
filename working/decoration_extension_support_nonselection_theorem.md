# Decoration-extension support nonselection theorem

## Status

`D50 derived_contract`, with an all-finite proof and an exact census of 5,231
maximal appends through six-event children.

The theorem concerns the established D45 immutable Hasse-edge archive with
decoration group `G=F3^2`. It assumes no CSG probability law.

## 1. Every undecorated append has a decorated lift

Let `C -> D` add one new maximal event `v` with precursor ideal `I`. A new
maximal event cannot lie between two old events, so every old Hasse edge
persists. The new Hasse edges are precisely

`E_new = {(u,v): u is maximal in I}`.

Consequently

`E(D)=E(C) disjoint-union E_new`.

Write `k=|E_new|`. Restriction of a child edge assignment to the old archive
is the coordinate projection

`G^E(D) -> G^E(C)`.

For every parent assignment `a`, its fibre is canonically

`res^(-1)(a) = {a} x G^E_new`,

so

`|res^(-1)(a)| = |G|^k = 9^k`.

In particular the map is surjective. The all-zero new-edge assignment is a
canonical section, so no legal undecorated append has an empty decorated
fibre.

This is an all-finite statement. The machine census is corroboration, not an
extrapolation.

## 2. Incidence conservation does not hide an obstruction

Let `A` be the unsigned incidence matrix of the new-edge star. Each new edge
has a distinct old source, so the restriction of `A` to those source rows is
the identity matrix `I_k`. Hence

`rank_F3(A)=k`.

The map from new-edge labels `b` to the public incidence increment

`delta q = A b`

is injective. Thus the nonempty fibre is not produced by quotienting away a
constraint violation: every new assignment gives a distinct incidence
increment, and every such increment satisfies the edge-first law by
construction.

If the parent Hasse graph components touched by the new star number `c`, the
fresh graph-cycle rank is

`Delta beta_1 = k-c`.

Both cycle-closing and non-cycle-closing appends have nonempty fibres. Merely
creating or not creating a cycle therefore cannot remove a geometry child.

## 3. Normalized Haar erases multiplicity from geometry probabilities

The D45 append isometry prepares one normalized Haar factor for each new
edge. Therefore the total conditional decoration mass over a `k`-edge fibre
is

`sum_(b in G^k) 9^(-k) = 1`.

This holds separately for every geometry child. Unequal fibre dimensions do
not change a pre-existing geometry marginal.

Raw cardinality would give the factor

`9^k = F(D)/F(C)`,  with  `F(C)=9^|E(C)|`.

On the four-event diamond, applying this raw factor to a uniform child prior
changes the geometry distribution by exact total variation `92/177`. That is
a sensitive positive control, but it is the choice of counting measure rather
than normalized conditional Haar. Its unnormalized path factor telescopes and
is refoliation independent; turning it into a normalized global growth law is
again subject to the D48 harmonic/Doob condition.

## 4. Stronger conservation readings still do not select support

Two plausible but non-core readings also fail to eliminate a geometry child.

### Fixed old public incidence

Demanding `q_D|_C=q_C` makes the old-source rows of `A b` vanish. Since they
contain `I_k`, this forces `b=0`. There is exactly one extension for every
geometry child.

This condition is stronger than the established edge-first law, because in
the actual materialized incidence view old endpoint values update when a new
edge is appended. Even so, it does not select geometry.

### Fixed naive total unsigned charge

For one `F3` coordinate,

`sum_v delta q_v = 2 sum_e b_e`.

Because `2` is invertible in `F3`, preserving the naive total imposes one
linear equation when `k>0`. For `F3^2` it leaves `9^(k-1)` assignments; for
`k=0` it leaves the unique empty assignment. Again every geometry child
survives.

This does not reinstate the naive total as the programme's true conserved
object; it is only a deliberately stronger control.

## 5. What can make a fibre empty

An independently supplied target can couple decoration support to geometry.
For example, requiring a fixed nonzero newborn charge has no solution for an
isolated birth (`k=0`) and has `9^(k-1)` solutions for `k>0`. The census finds
408 such excluded isolated births.

But the nonzero target is additional state or law data. The same is true of a
nonzero-flux requirement, bounded-resource rule, or other exclusion
principle. Conservation can propagate and test such a condition once it is
declared; it does not derive the condition.

## 6. Consequence

The core decorated model is a surjective lift of vanilla CST kinematics:

- decoration adds a finite fibre above every legal undecorated append;
- incidence conservation organizes that fibre but never makes it empty;
- normalized Haar makes the fibre's total conditional mass one;
- raw multiplicity or a selected charge sector can bias support or weight,
  but each is additional measure/state data.

Therefore the most direct support-level route to parameter-free geometric
backreaction is closed. To affect geometry, the programme needs a genuine
compatibility relation between geometry and a physical state/resource—not
merely the existence of the incidence archive.

## 7. Falsifiers and scope

The theorem would be false if a maximal append removed an old Hasse edge, if
the new edges were not a disjoint star, if the restriction projection failed
to be surjective, or if normalized Haar gave a branch mass other than one.

It does not exclude:

- a justified nonzero charge or flux sector;
- a bounded resource whose exhaustion forbids some appends;
- evolving or nonergodic state constraints;
- amplitudes that couple geometry to inherited relational observables;
- boundary or infinite-tail conditions.

It says those mechanisms are extra physical structure and must be named.

## Reproducibility

Run:

`python working/support_decoration_extension_fiber_gate.py`

Machine-readable output:
`support_decoration_extension_fiber_gate.json`.

Human-readable certificate:
`support_decoration_extension_fiber_gate_result.md`.
