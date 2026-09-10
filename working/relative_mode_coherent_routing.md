# Coherent relative-mode routing without extra copied records

## Verdict

There is a gauge-compatible unitary on the existing native diamond edge
registers that transfers an arbitrary relative quantum mode into the two
cap-edge registers, preserving reference entanglement and adding no record
or carrier. This is a positive **carrier-algebra construction**, not yet a
locally implemented growth mechanism.

Its costs are decisive. It changes old edge states, exchanges two endpoint
incidence values, and cannot simply be granted to both incomparable readers:
the two competing routes fail endpoint interchange. A unitary on a shared
four-edge archive is also not automatically an operation available at a
single event. The previous operational-access problem must not be bypassed.

All **17/17 diagnostic checks pass**, including the rejection controls. No
replacement of the immutable-archive model, new selector, or locality axiom is
adopted. On the existing all-Haar state the route acts trivially; no new
physical effect in that state or emergent geometry is claimed.

## 1. Route matching modes, not arbitrary edge coordinates

Use the previous source `s<u,v` and a cap `x` above both arms, with active
edge labels

```text
(a,b,c,d) = (a_su,a_sv,a_ux,a_vx),   each in F3^2.
```

The prepared older base and its records remain untouched. Write

```text
S = a+b,   r = a-b,
T = c+d,   t = d-c.
```

These are invertible coordinates because two is invertible over `F3`.
The source relative mode `r` and destination relative mode `t` both transform
by `phi_u-phi_v` under a vertex gauge transformation. They are gauge
**covariant** boundary variables, not gauge-invariant public loop values.

Define a permutation unitary by

```text
(S,r,T,t) -> (S,t,T,r).
```

In edge coordinates, using `1/2=2 mod 3`,

```text
a' = (S+t)/2,   b' = (S-t)/2,
c' = (T-r)/2,   d' = (T+r)/2.
```

The script verifies bijectivity and that applying it twice gives identity on
all `9^4=6561` native edge assignments. This is not merely a relabeling used
to hide dynamics: the output values are assigned to the same named physical
edges, and generally differ from their inputs.

If `D` is the vertex-to-edge gauge-gradient matrix and `L` this linear
permutation of edge labels, then `LD=D` exactly modulo three. Thus the unitary
commutes with the full vertex gauge action. A naive swap of `su` and `ux`
fails the same check: those individual coordinates transform differently.
The relative-mode construction fixes that specific mismatch without supplying
a new frame-identification parameter.

## 2. Exact coherent transfer

Begin with an arbitrary old two-edge state `psi(S,r)`, possibly entangled
with a reference. Append the two cap edges in their existing coherent Haar
state. The route yields

```text
psi(S,r) |+>_T |+>_t
    -> psi(S,t) |+>_r |+>_T.
```

The new relative mode carries exactly the original quantum state and its
correlations with `S` and any reference. The old relative mode becomes a
fixed Haar state. This is transfer, not copying: the old location no longer
holds an independent copy of the unknown state.

The coordinate identity proves the statement for all inputs. An explicit
non-Haar input entangled with a three-dimensional reference has zero amplitude
residual. A maximally entangled nine-valued mode/reference control has recovered
entanglement fidelity exactly `1.0` numerically. An unselected second receiver
stays in an input-independent Haar state.

No transport packet or publication pointer is created by this unitary. It
retains the original number and dimension of edge factors. Geometry and Hasse
edges are unchanged. It changes the append **map**, however: the final map is
`U_route V_Haar`, not the D45 map that acts as identity on every old edge.

All-Haar input is fixed by this permutation. Therefore a Haar-only simulation
would show neither useful transport nor the competition defect below. The
non-Haar and entangled-reference inputs are deliberately supplied channel
controls, not a derived cosmological preparation.

## 3. What conservation and history do—and do not—preserve

On the active diamond the unsigned incidence values are

```text
q_s = a+b,   q_u = a+c,   q_v = b+d,   q_x = c+d.
```

The route preserves `q_s,q_x` and exchanges `q_u,q_v`. Extra unchanged older
base contributions, if present, must be retained when interpreting full
vertex values; in the actual fixture `u,v` are the new arms and have precisely
these active incident edges. The full source base is otherwise unchanged.

Every output still has its correctly recomputed view `q=B_+ a`. Because the
map permutes the entire edge basis, it preserves the reachable incidence-image
support. This is **not** conservation of each endpoint charge, and not the
original growth update with every old edge value held fixed. If a derived
incidence view is materialized, it must be updated consistently with the
permutation. A genuine historical publication must remain its historical
value, not be overwritten to match the new view.

The current diamond holonomy is `h=r-t`. The route sends `h` to `-h`; it does
not introduce an independent loop or make its value available from the cap
edges alone. In particular, moving the old `r` into `t` does not solve the
original native loop-read task unchanged: the current old-edge `r` is now a
fresh coherent degree of freedom. Earlier base publications commute with this
active-edge operation and remain intact.

The physical price is therefore more than a different vacuum choice. The
proposal distinguishes a **live quantum carrier** from an immutable historical
edge assignment. The existing D45 carrier interpretation cannot be asserted
unchanged after this route.

## 4. One assigned route versus two competing consumers

Add incomparable caps `x,y` over the same arms. Their relative modes are
`t_x,t_y`. If a supplied protocol address designates only `x` to receive the
source mode, its swap commutes with the passive Haar append at `y`; both birth
orders give the same named endpoint state. The destination is physical
protocol data in this comparison, not a canonical choice between symmetric
unmarked newborns.

If both births instead apply the same “take the source mode” operation, the
two swaps do not commute. With both destination modes initially Haar, the
first birth receives the nontrivial input and the second receives the Haar
state left behind. Reversing the order reverses the recipient. The native
six-edge census finds different output columns in

```text
524880 / 531441 = 80/81
```

of assignments. For a maximally entangled input/reference pair, the two final
pure states have overlap `1/9`, and trace distance `sqrt(80)/9`, about `0.994`.
This is a large defect of the proposed two-consumer map, not numerical noise.
No preferred birth order is chosen to repair it.

The unchanged shared-past read assignment also fails its control. After
routing to `x`, the other loop expression `h_y=r-t_y` uses a changed old `r`.
Its value differs on `472392/531441=8/9` of the native assignments. Thus the
old `y`-read projectors do not commute with the `x` route on arbitrary archive
states. This does not by itself demonstrate an operational signal, because
the availability of both those operations has not been established. It does
prevent claiming that the previous read-locality certificate survives intact.

## 5. The gate is still not a local transport circuit

The four-edge permutation has nonzero cross-arm blocks: an output on the
`su,ux` pair depends on input values from `sv,vx`. It is not a tensor product
of two independent arm operations. Gauge compatibility and a named endpoint
unitary do not establish that the old quantum factors have physically reached
the cap where a joint gate could act.

That is the operational gap identified in the last rounds, not a detail to
erase with notation. The construction supplies a compatible algebraic target
for transport. It does not assume every historical edge in an event's past
remains an independently accessible live input there.

## 6. Connection to existing work and next decision

This points back to the already tested
[port-consuming model](support_port_consuming_marked_core_growth_gate_result.md),
not toward another guessed scalar selector. That conditional model gives a
coherent carrier a current tip. Disjoint port operations commute; operations
sharing a port are causally serialized because the first changes its tip.
Its four physical ports, initial state and selection probabilities were
declared structure, not consequences of CST.

The comparison is useful but **not yet an identification**. The port model has
separate live carrier semantics. Our present route changes native edge states.
The older [retirement/incidence result](support_retirement_incidence_bell_compatibility_gate_result.md)
changed only eligibility and left the archive intact; it cannot be cited as
permission to mutate old edge states. Nor does this round derive four ports,
bounded degree, a geometry distribution, or compulsory serialization for every
possible quantum encoding.

The next bounded task should be an explicit bridge audit: can a native relative
mode supply a live port, with a declared single-use input/output interface,
while retaining the programme's historical records and incidence views
consistently? Require disjoint operations to compose and expose any change to
the support menu for overlapping operations. If the bridge needs a separate
carrier or a reinterpretation of history, report that cost instead of silently
merging the models.

This stops short of another growth-law fit. Exclusive consumption is one
candidate operational design already present in the project, not a theorem
that an arbitrary quantum mode must have only one output: distributed quantum
encodings remain outside this particular swap test.

## Reproduction and premortem

Follow-up: [native_live_port_bridge_audit.md](native_live_port_bridge_audit.md)
checks the proposed identification with consuming ports. The actual old tip
rule permits a one-parent continuation carrying a pair of qutrits, but its
single new native edge has only one-dimensional newborn-gauge character
sectors. The fresh-edge-only identification is rejected; separate live
carriers or a different historical/operational interface are not ruled out.

Run `python working/support_relative_mode_routing_gate.py`.
[Certificate](support_relative_mode_routing_gate.json).
The previous transport certificate is checked and hashed. There are 6561
single-cap and 531441 two-cap exact basis comparisons; complex reference
controls supplement the coordinate proof. No upstream full-programme rerun
or new prediction ID is claimed.

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | Matched gauge transformations and a mode swap determine the map |
| Observable | CLEAN within stated carrier | Reference recovery and named endpoint maps are explicit; no invariant publication of a boundary coordinate claimed |
| Assumptions | FLAG for promotion | Old archive states change; destination/access rules are not derived |
| Ordering | FLAG for two-consumer proposal | Overlapping routes fail interchange; Haar-only input hides the defect |
| Scale | CLEAN | Exact order-one controls, not continuum claims |
| Alternative explanation | CLEAN | Ordinary unitary transfer explains the pass; resource competition explains the failure |
| Falsifier | CLEAN | Gauge mismatch, lost reference entanglement or unequal claimed disjoint maps rejects the bounded target |

The premortem flags stop promotion to a local growth mechanism. Documentation
separates the positive algebraic target from its unimplemented operational
interpretation. A NumPy-boolean JSON serialization error was isolated, fixed
by converting check results to native booleans, and the full gate rerun.
