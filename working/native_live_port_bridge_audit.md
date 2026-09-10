# Native relative modes and live ports: the minimal identification fails

## Verdict

The existing port-consuming rule resolves competition between *its supplied
live carriers*, but the native relative mode cannot simply be substituted for
those carriers at every birth. An ordinary one-parent continuation already
breaks the proposed identification with newly appended Hasse-edge factors.

The obstruction is not raw dimension. A native edge and a pair of old qutrit
ports both have dimension nine. Their gauge transformation laws and available
coherent sectors are different.

All **13/13 diagnostic checks pass**, certifying this scoped rejection and the
unchanged earlier controls. No merged dynamics, carrier, gauge reference,
eligibility restriction, or four-port axiom is installed.

Sources: [relative-mode route](relative_mode_coherent_routing.md),
[the existing marked-port process](support_port_consuming_marked_core_growth_gate_result.md),
and [the earlier endpoint-type bridge audit](support_incidence_endpoint_type_bridge_admissibility_gate_result.md).
The latter already warned against identifying finite carriers by alphabet
size; this round adds an explicit continuation and gauge-capacity test.

## 1. The proposed bridge and its exact scope

Test the following minimal identification, rather than every possible
connection between the models:

- a native nine-valued relative mode supplies a live pair of qutrit ports;
- after a birth, its quantum information resides entirely in that birth's
  **new Hasse-edge factors**;
- vertex gauge transformations remain the ones already used in the native
  archive;
- no independently transforming reference system or older live carrier is
  delivered with the new edges;
- transfer must preserve arbitrary input coherence and reference entanglement,
  not only nine classical labels.

These are the hypotheses tested. In particular, excluding older live carriers
is a restriction on this candidate bridge, not a newly imposed programme axiom.
Keeping an older multi-edge encoding accessible, adding matter degrees of
freedom, or supplying a gauge reference leaves this class.

The native `F3^2` mode is dimension nine, whereas one old port is dimension
three. Even using its coordinate factorization as two qutrits would not derive
two physical port identities or their transformation rules. The old four-port
genesis and selection weights remain declared inputs.

## 2. The actual port update exposes the problem immediately

The script reruns the existing `append_pair` implementation. Begin with two
incomparable owners `u,v`, holding ports `(0,1)` and `(2,3)` respectively.
Choose pair `(0,2)` and append `x`; choose that same pair again and append `y`.

```text
Before x: the two selected tips belong to u,v.
After x: both selected tips belong to x.
At y: both selected tips still belong to the same parent x.
```

The natural presentations of the small underlying causets are

```text
source:       (0,1,1)
after x:      (0,1,1,7)
after y:      (0,1,1,7,15).
```

`x` has two incoming Hasse edges; `y` adds only the edge `x-y`. The selected
pair nevertheless still carries two qutrits, with combined Hilbert dimension
nine, in the original port model. Repeating a pair is a legal positive-weight
transition there, not a zero-probability pathology.

The prior disjoint-operation square passes on rerun. Overlapping port use is
causally serialized because the first operation moves a tip. This replaces
the unmarked incomparable extension `(0,1,1,7,7)` with a different causal
history; it does not repair the unequal quantum maps on that old endpoint.
Importing consumption therefore changes the support/eligibility contract and
must be declared even before attempting a carrier identification.

## 3. Newborn gauge covariance constrains the carrier

Let a newborn have `m` incoming native edges. Changing only its vertex gauge
parameter translates every incoming edge label by the same `g in F3^2`.
That new parameter acts trivially on the earlier input causet.

The simultaneous-translation action on the `9^m` edge basis states is free.
Each orbit has nine elements. Its nine character sectors consequently have
equal multiplicity:

```text
dimension per newborn-gauge character sector = 9^(m-1), for m >= 1.
```

| Incoming edges | Raw dimension | Dimension within each character sector |
|---:|---:|---:|
| 1 | 9 | 1 |
| 2 | 81 | 9 |
| 3 | 729 | 81 |
| 4 | 6561 | 729 |

The exact orbit census reproduces these counts. Explicit group-averaged
projectors for one and two incoming edges have ranks one and nine.

For a strictly intertwining pure-state append, invariance under the new
vertex parameter requires its image to lie in the trivial sector. Allowing
a fixed character instead changes which sector is used, not its dimension.
Thus one edge cannot receive an arbitrary nine-dimensional quantum mode this
way. Two edges have enough multiplicity at this particular gauge gate;
that necessary capacity does not certify a transport circuit or all boundary
covariance conditions.

More generally, a covariant channel into the lone new edge must output a
state invariant under its translations, because the newborn gauge acts
trivially on every input. Such states are diagonal in the character/Fourier
basis. They can distinguish nine classical sectors, but they cannot preserve
arbitrary coherence between those sectors. The same conclusion applies to
the reduced new-edge output if information is allowed to remain elsewhere:
the information has then not been fully transferred into this edge.

This is a statement under the native gauge action. It is **not** a claim that
one causal link can never carry a quantum system, or that a separate matter
port must have this transformation law.

## 4. Reference-entanglement control

The ideal identification of the logical mode with a new nine-dimensional
edge would transmit a maximally entangled mode/reference pair intact. Average
its receiver output over the newborn gauge translations as a diagnostic:

```text
rho -> (1/9) sum_g (I_R tensor X_g) rho (I_R tensor X_g)^*.
```

For this control the reference fidelity and purity both become `1/9`; trace
distance from the desired entangled output is `8/9`. The script also verifies
the resulting state explicitly as a mixture of nine product Fourier states.
Separability is not inferred merely from a positive partial transpose.

The nine distinct Fourier projectors remain invariant and distinguishable.
So the failure is specifically of arbitrary quantum transfer, not of all
information transmission. Gauge averaging is a diagnostic here, not a new
evolution law or the unique way to complete a covariant channel.

## 5. A current tip also loses the boundary representation

The earlier successful relative-mode swap matched

```text
r = a_su-a_sv,    t = a_vx-a_ux.
```

Both transform by `phi_u-phi_v`, even after the mode is represented near `x`.
Merely changing its owner to `x` does not remove those anchors. The new chain
edge instead transforms by `phi_y-phi_x`.

Holding `phi_x` fixed while changing `phi_u` changes the relative mode but not
a purported tip-only representation. Likewise a newborn-only transformation
at `y` changes the new edge while leaving the source mode unchanged. These
give explicit mismatches without choosing a gauge frame.

Retaining the old anchor names could repair the *description* of the first
representation. An unchanged classical anchor tag does not create coherent
multiplicity inside the one-edge character sectors. A physical reference
that transforms with the newborn could change the argument, but it would be
additional structure, not just metadata.

## 6. History and incidence are not silently merged

No historical record is deleted or overwritten in this audit. The existing
port geometry update changes tips and appends an event; the earlier quantum
instrument and record certificates retain their original scope. Only the
geometry composition controls were rerun here, not every old quantum gate.

The previous relative-mode route changed old edge states and exchanged the
middle incidence values while preserving incidence-image support. We do not
retroactively relabel that as immutable-archive transport. Materialized
incidence views remain dependent on the edge archive, not spare independent
quantum carriers available to fill the missing sector dimension.

The bridge fails before a merged update of records and views is supplied.
Accordingly, there is no new certificate that both architectures preserve
their full historical contracts under a common dynamics.

## 7. Programme consequence

There are two separate positive results, and one failed identification:

1. The native archive admits the tested gauge-compatible relative-mode unitary.
2. The declared port architecture gives exclusive live resources consistent
   disjoint and overlapping-operation rules.
3. Identifying those resources with each newborn's fresh native edge factors
   fails on a legal one-parent continuation.

Stop this minimal identification rather than forbid its counterexample or
insert a frame merely to obtain a pass. This does not select a unique repair.
Older multi-edge live encodings, separately specified quantum matter carriers,
and additional reference systems remain distinct possibilities, each requiring
an explicit interface. Requiring every carrier birth to have at least two
incoming edges would instead change the support law.

My recommended comparison, if continued, is an openly **two-layer toy model**:
native historical/gauge data plus separately declared live quantum carriers,
using the existing consuming-port interface as a controlled input. Its purpose
would be to test consistent composition and reveal what the extra carrier
actually contributes, not to claim it was derived from CST or to freeze four
ports as fundamental. This is a proposed next task, not a mechanism added here.

The original geometry, continuum and fresh-record law questions remain open.
The useful outcome is a precise reason that the current native edge variables
and the old live ports cannot yet be treated as the same physical object.

## Premortem and reproduction

| Check | Status | Finding |
|---|---|---|
| Analytic first | CLEAN | Gauge-sector dimension rejects the candidate before a growth simulation |
| Observable | CLEAN | Arbitrary reference-preserving transfer is distinguished from classical-sector transport |
| Assumptions | FLAG for identification | Fresh-edge-only carriers lack the required representation and multiplicity |
| Ordering/support | Explicit price | Consuming a shared port changes the next precursor and causal history |
| Scale | CLEAN | Failure occurs in one legal continuation; no large-size inference needed |
| Alternative explanation | CLEAN | Representation mismatch explains it; it is not failure of ordinary quantum transport |
| Falsifier | Executed | One-edge continuation cannot realize the proposed nine-dimensional coherent receiver |

The premortem stops promotion or repair of this identification. Documentation
preserves the separate successes and the hypotheses of the rejection.

Run `python working/support_native_live_port_bridge_gate.py`.
[Certificate](support_native_live_port_bridge_gate.json).
Both source certificates are checked and hashed. The old tip-update geometry,
orbit counts and reference-state diagnostic are recomputed. No new prediction
ID, physical carrier, or selected law is introduced.

Follow-up: [two-layer composition control](two_layer_archive_carrier_model.md)
implements the proposed comparison with independent, explicitly supplied
singlet carriers. Its conditional pass does not reverse this identification
failure: the live system is retained separately, not encoded in the new edge.
