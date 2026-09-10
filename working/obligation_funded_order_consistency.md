# All-depth independent-order consistency of the funded encounter

## Result and scope

The [obligation-funded encounter](obligation_funded_recovery.md) is invariant
under independent adjacent event swaps at every finite depth, with native
quantum records and classical routing/read-write records retained. The proof
uses exhaustive event classes, local activity bookkeeping, and tensor-factor
commutation. It does not extrapolate the previous finite census.

Fix r > 0, c > 0, r+c < 1, the supplied prepared boundary, and the existing
positive-root native quantum maps. At any reachable finite cut, for any two
enabled events a and d declared independent by the access rules:

1. Each same versioned event instance remains enabled after the other.
2. Both orders give the same decorated state and per-event classical records,
   up to exchange of the two fresh event labels.
3. Their composed quantum operators agree after the corresponding canonical
   record-factor permutation, including scalar activity factors.

The outcome-resolved instruments therefore agree on arbitrary density
operators, including entanglement with untouched carriers and old records.
Adjacent swaps extend this to finite histories of arbitrary depth within the
same independent-swap equivalence class.

This does not identify arbitrary histories sharing an untyped causal graph,
or assert covariance under spacetime transformations. The history includes
carrier identities, event types, routing, versioned accesses, and dependency
edges. No quantum record is discarded and no event law is changed here.

## Local activity, not a normalization artifact

Write b = 1-r-c. The implementation's normalized carrier budgets m use
different normalization before and after contact. Introduce

`rho_i = b*m_i while permissions are active; rho_i = m_i afterward`.

This is an invertible state-coordinate change because the active flag is
already in the state and b > 0. It preserves every coefficient and transition;
it is not new dynamics or an event-time rescaling. In these coordinates:

- U, an unmarked split, has coefficient rho and gives each child rho/2.
- Each marked routing outcome has coefficient rho/2+r/4. Ordinary activity
  halves; the whole permission and its fixed allowance follow one child.
- A wait has coefficient c/2 and preserves its holder's rho.
- Ready Ki/F have coefficients 2c/3 and c/3. Contact gives its outputs total
  `r+c+rho_A+rho_C`, divided equally for Ki or assigned to F's sole output.
- Every nonparticipant's rho is unchanged by contact.

For example, at b = 1/2 the stored budget of nonparticipant B changes from
1/4 to 1/8 at contact, but its rho remains 1/8. The canonical event record
uses local input/output rho, carrier/site metadata, native input versions,
route, access versions, reader frontiers, write payloads, ancestry, and event
coefficient. It does not record an external scheduler's whole intermediate
cut. A new measurement that records normalized m or the global active flag
at every event would add records not covered by this theorem. No such
measurement is silently identified or erased.

## Exhaustive event-pair classification

Every event consumes its native carrier inputs and accesses its permission
when applicable. Additional accesses are:

| Class | Event | Additional access |
| --- | --- | --- |
| U | Unmarked S; all S after contact | None |
| H | Marked staying S | Write own custody |
| X | Marked crossing S | Write own custody and both occupancy cells |
| W | Separated wait | Write own custody; read own occupancy |
| V | Colocated not-ready wait | Write own custody; read other custody and own occupancy |
| Ki, F | Ready contact | Write both custody records and occupied site |

The unordered independent pair classes are exactly

`U/U, U/H, U/X, U/W, U/V, U/Ki, U/F, H/H, H/X, H/W, W/W`.

Carrier inputs must be distinct, and two-holder pairs use different
permissions. H/W and W/W occur only while separated. The list is exhaustive:
X/X share site writes; X conflicts with every wait's occupancy read; V
conflicts with any update of the other custody record; contact shares a
permission/custody write with every marked event; W and V cannot coexist for
the one active pair. These excluded pairs are not asserted to commute.

This classification does not depend on population, depth, budget magnitude,
or reader-frontier size. Larger finite pasts change payloads, not the classes.

## Enabledness, state and classical-record proof

**Native inputs and guards.** Independent events consume disjoint carriers,
so neither changes the other's names or owner versions. Appending an event
cannot change causal relations among old owners. A contact can only be
independent of U, which changes neither holder owner nor occupancy. H and X
have no readiness guard, and their recovery funding survives readiness
changes. V can only be paired with U, which leaves its guard unchanged. W can
also pair with another W or the other holder's H: these preserve separation,
so its guard and absence of a foreign-custody read remain valid.

**Versioned accesses.** Independence excludes write/read and write/write
overlap. A read sees the same writer and payload in both orders. A write sees
the same prior writer and completed-reader frontier: the independent event
cannot add a reader to that cell. Shared read-only access, where permitted,
adds completions to a set independently of order. No frontier is weakened.

Neither new event becomes a prerequisite of the other. Each new past is the
union of the same old native and registry dependencies in either order, so
the new pasts match under fresh-label exchange. Comparable old owners do not
invalidate this: their ancestry is retained in both new pasts.

**Local updates.** Splits update distinct carrier entries and, where marked,
distinct custody entries. Output sites depend only on each input's site and
route. The access argument yields identical cell payloads and reader sets.
Native names, permission custody, and sites consequently agree. In rho
coordinates, independent events cannot alter each other's input activity.
Contact changes only its own output activity and consumes its two permissions;
an independent U commutes with that reserve release. Mapping back to m gives
the same final stored budget state.

The argument also proves equality of every recorded read value, write
payload, local input/output activity, route, and ancestry. Records are matched
by event identity, not by sequential array position.

## Scalar factors and full quantum maps

Let w_a denote a scalar event coefficient. The previous argument gives

`w_a(after d) = w_a(before d)` and `w_d(after a) = w_d(before a)`.

This includes contact/U because the full reserve is released and U's rho is
unchanged. Thus both orders have the same scalar amplitude product.

For a fixed classical instance, the native retained-record map has the form

`V_kind |q> = sum_j sqrt(k_kind(q,j)) |output(q,j)> |record(q,j)>`,

with the existing positive roots. Ki/F include their existing positive
input-charge profile. The native record contains edge charges; the classical
record supplies parent identities and other event metadata. Neither record
is traced out.

Only five native independent pair types occur: S/S, S/T, S/Ki, S/F, T/T.
Each pair acts on disjoint current carrier tensor factors and appends separate
fresh record factors. Either composition is the same tensor-product linear
map, up to the canonical permutation that orders the new records identically.
Old records and spectator factors carry the identity. A shared old owner is
not a shared current carrier factor: the model's separately labelled carriers
are distinct inputs, with separate new edge records for each event.

Together with scalar and classical-record equality, this proves composed-
operator equality. Hence the maps agree on every matrix unit `|q><q'|`, not
merely on diagonal inputs, and extend to arbitrary coherent or entangled
inputs by linearity and spectator tensoring.

The fixed positive-root convention is essential to the numerical column
check. Equal squared columns alone would not establish equality for
unspecified phases. A negative control changes one column's sign: diagonal
probabilities stay 1, while an off-diagonal coefficient changes from 1 to -1.
This candidate has fixed positive roots; no column-dependent phase freedom
is being assumed away.

## Arbitrary finite depth

Swap an adjacent independent pair in any finite history. The cut after the
pair, appended records, and composed map match under canonical relabelling.
Every subsequent event can continue on the corresponding identical state;
earlier records remain untouched. Repeating this substitution proves
invariance for any finite chain of valid independent swaps, with no depth
bound.

One can equivalently compare linearizations of the same fully specified
resource history, retaining carrier ancestry, read-from versions, writer
chains and completed-reader edges. Conflicting accesses are ordered by these
records, so only independent accesses can exchange places. Removing neutral
edges or comparing bare graph shapes would be an unsupported stronger claim.

The theorem does not choose how to count multiple labelled schedules when
constructing a distribution on unlabelled graphs. It also does not make an
adversarial scheduler fair. The earlier almost-sure contact and mean bound
belong to the stated normalized sampler; finite order consistency does not
authorize arbitrary infinite reorderings that postpone an event forever.

## Executable proof support

From the repository root in PowerShell:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_obligation_order_certificate.py
```

The [script](support_obligation_order_certificate.py) produces the
[certificate](support_obligation_order_certificate.json). Nine checks pass.
At r=c=1/4 it checks 747 rows and 7,638 edges through three successor levels,
including local rho updates and 27,967 full classical-record squares. Every
one of the 11 independent pair classes appears.

The quantum comparison exhausts the fixed native pair input spaces, retaining
both fresh native record blocks:

| Native pair | Input columns | Nonzero output entries |
| --- | ---: | ---: |
| S/S | 81 | 6,561 |
| S/T | 81 | 729 |
| S/Ki | 729 | 6,561 |
| S/F | 729 | 6,561 |
| T/T | 81 | 81 |
| Total | 1,701 | 20,493 |

The code rejects any collision that could silently sum classical probabilities
inside a coherent column, and checks that retained records separate distinct
input columns. Native positive-root/record audits are rerun. Previous recovery
source hashes and its certificate remain unchanged.

The state census is finite regression support. The all-depth result is the
class proof above, not a machine-checked formal theorem or extrapolation from
finite counts. Local quantum enumeration is exhaustive because those spaces
are fixed and finite; arbitrary spectators are covered by the tensor argument.

## Premortem and next gate

| Check | Status | Finding |
| --- | --- | --- |
| 1. Analytical test first | CLEAN | Event classes and tensor identities replace depth extrapolation |
| 2. Observable well-defined | CLEAN | Retained-record instruments are compared up to canonical event relabelling |
| 3. Smuggled assumptions | CLEAN | Phases and access rules are fixed; rho is invertible bookkeeping, not new dynamics |
| 4. Physical versus artifact | CLEAN | Scheduler snapshots and arbitrary bare-graph equivalence are excluded |
| 5. Effect size | CLEAN | Exact map equality, not approximate agreement of probabilities |
| 6. Simplest alternative | CLEAN | Disjoint factors and invariant local coefficients explain the result |
| 7. Falsifiability | CLEAN | A missing class, stale independent read, or unequal coherent column would break the proof |

The premortem required explicit budget-coordinate and phase qualifications
before making the all-depth claim. With these, the gate is positive for the
declared encounter law. Its normalization, finite-mean contact and
independent-swap results now coexist within that same scope.

Next test the **preparation-to-encounter interface**: do the earlier source
decisions produce the required permissions, sites and activity allocations
without changing continuation weights or hiding dependencies? This is a
compatibility test, not an assumption that the terminal law can simply be
attached. No preparation graft or baseline adoption is performed here.
Physical geometry, transport and reusable permissions remain outside the
result.
