# Minimal holonomy-controlled geometry-amplitude classification

## Status

`C52 conditional_extension` with an exact symmetry classification.

The result establishes that a non-fibre-blind local geometry-amplitude
instrument is compatible with the programme's present conservation,
covariance, locality, and refoliation contracts. The instrument itself is new
conditional dynamics. Its parameters are not selected, and it is not yet a
global all-child growth law.

No CSG assumption is used.

## 1. The local geometry decision

Take the completed four-event causal diamond

`0<1<3`, `0<2<3`.

Two legal precursors for a fifth maximal event are

- the open lower diamond `{0,1,2}`;
- the full diamond `{0,1,2,3}`.

They produce nonisomorphic children, adding respectively three and four
causal relations. Call the corresponding geometry outcomes `open` and
`full`. Their binary competition is a declared local decision cell. It is not
claimed to include all possible fifth-event precursors.

The parent carries the rank-one conserved holonomy

`h=a01-a02+a13-a23 in F3^2`.

Under a vertex gauge transformation `a_ij -> a_ij+phi_i-phi_j`, all potential
terms cancel. Thus `h` is a physical gauge-invariant control available in the
completed parent region.

## 2. Equivariant nondemolition classification

Restrict first to the smallest sharp/nondemolition class: the control `h` is
retained and the geometry outcome is written to an orthogonal two-state
register. An isometry has the form

`|h> -> |h>[u_open(h)|open>+u_full(h)|full>]`,

with

`|u_open(h)|^2+|u_full(h)|^2=1`.

The natural linear relabelling group `GL(2,3)` has order 48 and exactly two
orbits on `F3^2`:

- `{0}`;
- the eight nonzero holonomies.

Consequently every `GL(2,3)`-equivariant amplitude function is specified by
two unit vectors in `C^2`, one for each orbit. In a positive canonical phase
convention,

`P(open|h=0)=p_zero`,

`P(open|h!=0)=p_nonzero`.

The admissible probability family is therefore the square
`[0,1]^2`. Relative open/full phases on the two orbits remain additional
coherent data. The lift is genuinely non-fibre-blind precisely when the two
orbit amplitude vectors do not coincide up to the allowed phase conventions.

## 3. Exact witness

Choose

`p_zero=4/5`, `p_nonzero=1/5`,

with relative nonzero-orbit phase `2*pi/3`. The two Kraus operators are
diagonal functions of the gauge-invariant `h`. The gate finds:

- completeness residual `2.221e-16`;
- `GL(2,3)` covariance residual `0`;
- distance from the closest fibre-blind scalar open operator
  `0.397523195999963`;
- disjoint-refoliation residual `0`;
- shared-control commutator residual `0`;
- spectator probability and conditional-state residuals below numerical
  tolerance.

Locality holds because the instrument is `K_x tensor I` on every disjoint
spectator. Independent cells commute because their controls occupy different
factors. Repeated nondemolition controls on the same `h` commute because all
Kraus operators are diagonal functions of `h`.

## 4. Genuine state-to-geometry response

On the D45 Haar holonomy state,

`P(h=0)=1/9`,

but after observing the open geometry branch,

`P(h=0|open)=1/3`.

The open-branch probability is `4/15`, the zero-versus-nonzero response
contrast is `3/5`, and the mutual information between the invariant holonomy
orbit and geometry outcome is `0.114712647054` bits. Thus this is not an
overall scalar reweighting: the geometry amplitude is genuinely controlled by
conserved quantum data.

## 5. The symmetry fork

Full holonomy translations

`h -> h+g`

act transitively on `F3^2`. Requiring them as exact law symmetries forces
`p_zero=p_nonzero` and equal orbit amplitude vectors, recovering the
fibre-blind family.

This is not a gauge argument. Vertex gauge transformations leave `h`
unchanged, whereas holonomy translations change the physical flux. A law that
distinguishes zero from nonzero holonomy is gauge invariant but breaks this
additional global translation symmetry, much as an energy depending on field
strength distinguishes zero field from nonzero field. The programme must not
silently promote holonomy translation to a gauge redundancy.

## 6. What this resolves

The D47 spectator-lift result did not imply a no-coupling theorem. It said
only that the existing factorized D45 lift does not couple geometry to the
fibre. C52 now proves that the smallest operator-valued replacement can do so
without violating the tested contracts.

Hence:

- conserved decoration can control amplitudes for genuinely different new
  causal events;
- the resulting branch can be recorded and later support “was selected” or
  boundary-conditioned “will-have-been selected” readings;
- covariance, locality, and refoliation reduce the coupling to invariant
  orbit data but do not choose its values;
- the mechanism is admissible new dynamics, not a theorem deriving the law.

## 7. Remaining gate

The binary cell is not globally normalized over every child of every causet.
The next question is whether these local orbit-controlled amplitude vectors
can be assembled into one projective all-child append instrument without
context-dependent normalization or Bell-causality failure.

That global-extension gate is the point at which the local mechanism can
either become a genuine candidate growth law or fail cleanly.

## Reproducibility

Run:

`python working/support_minimal_holonomy_controlled_geometry_amplitude_gate.py`

Machine-readable output:
`support_minimal_holonomy_controlled_geometry_amplitude_gate.json`.

Human-readable certificate:
`support_minimal_holonomy_controlled_geometry_amplitude_gate_result.md`.
