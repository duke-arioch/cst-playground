# Exact compression of the one-shot retained-record state

## Result

The separate [compressed backend](early_funded_compressed.py) passes the
equivalence gate against the [explicit coherent engine](early_funded_demo.md).
All **54 regressions** pass: 16 new compression tests plus the 38 previous
engine and sampler tests. The new backend reproduces the full decoded
conditional pure state, not merely the next-event probabilities, on bounded
fixtures. Old source files, certificates and saved traces are unchanged.

The same eight seeds now extend beyond the former fourth-split storage stop.
With a predeclared 24-event horizon, four reach contact and four remain
event-limit censored. Every run is retained and replay-verified. The
[gate and batch certificate](early_funded_compressed_batch/summary.json)
contains the full test output, source hashes and per-seed summaries.

The largest pilot state represents **3,706,040,377,703,682 coherent terms**
with a 1,780-byte quantum descriptor. This is the descriptor's serialized
size only: it excludes the classical event log, implementation and runtime
memory. It is not a general-purpose compression claim for arbitrary quantum
states or interactions.

## Run it

From the repository root in PowerShell:

```powershell
# A fresh directory is required. The existing examples are never overwritten.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_compressed.py sample --seed 0 --max-events 24 --output working/my_compressed_seed0

# Recompute the saved seed, random choices, symbolic state and stop condition.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_compressed.py replay working/early_funded_compressed_batch/seed-0/events.jsonl

# Compression tests only, or all three suites.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' -m unittest discover -s working -p test_early_funded_compressed.py -v
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' -m unittest discover -s working -p 'test_early_funded*.py' -v
```

Each run creates `events.jsonl`, `quantum_circuit.json` and `summary.json`.
The event log contains the same intrinsic record fields and exact Born-menu
diagnostics, plus the existing seeded random-draw audit. Its quantum digest
is explicitly called `circuit_descriptor_sha256`: it hashes this symbolic
representation, not a canonical expanded quantum vector.

The implementation uses only the standard library. It supports the fixed
supplied input, r=c=1/4, the existing one-shot law, and at most 128 events per
CLI run. It stops at contact or the declared event horizon. There is no
explicit-vector term cap in the compressed sampler. A query exceeding the
supported contraction rank is rejected without a factorization approximation;
that case is structurally absent from the stated law, as shown below.

This turn implements the backend and replay, not a new browser viewer. The
old viewers remain untouched. To inspect the symbolic state programmatically,
`replay()` returns an engine whose `quantum.descriptor()` exposes the stored
expressions and whose `quantum.expand(max_terms=...)` decodes small states.
Expansion refuses an inadequate cap without changing the symbolic state.

## Representation: a coherent sum, not a marginal-state replacement

Let z take the two coherent initial values 0 and 1 with base squared amplitude
1/2 each. Here 1 denotes charge (0,1) in the existing F3 x F3 indexing, not
the scalar field's multiplicative identity acting as a group element. The
initial live charges are `(z, 0, 2z, 0)` on A0,A1,C0,C1, so both components
have total charge zero.

Each S introduces a new formal group variable x_j ranging over all nine
charges with base squared amplitude 1/9. A live charge or retained edge
charge is stored as a linear expression

`q = a_0*z + a_1*x_1 + ... + a_s*x_s`, with coefficients in F3.

The variables are not sampled. They index a symbolic coherent superposition.
For each classical history, the descriptor stores:

- A linear expression for every current live carrier.
- Every native event's ID, kind and retained input-charge expressions.
- Every Ki/F positive charge-profile factor, with its input expressions.
- The exact normalization of the product of those factors.
- The declared initial two-component amplitudes and positive-root convention.

For an assignment `(z,x_1,...,x_s)`, let W be the product of the stored Ki/F
profiles and let N be its mean under the base two-component/uniform-variable
measure. The decoded normalized squared amplitude is

`W / (2 * 9^s * N)`.

Its amplitude is the positive square root. The basis label includes **both**
the resulting live charges and all retained native record blocks. This
defines one pure state with all cross terms, not a mixture of assignments.
The scalar classical-event coefficients cancel out of the normalized
conditional state; their effects remain in the recorded history probability.

## Native update identities and full-state equivalence

The symbolic update follows the existing native maps exactly:

| Native kind | Live update | Retained record and weighting |
| --- | --- | --- |
| S on q | New x; outputs x and q−x | Record q; new base factor 1/9 |
| T on q | q unchanged | Record q; no charge-profile filter |
| Ki on q,r | q,r unchanged | Record both; multiply by the existing Ki profile |
| F on q,r | q+r | Record both; multiply by the existing F profile |

At the supplied initial cut, decoding gives the exact two-term input vector.
Assume decoding agrees before an event. Each symbolic rule then produces
the same output labels, native records, positive amplitude factors and
normalization as applying the explicit native map. S adds the same nine
alternatives; T adds the same record; Ki/F add the same positive filter.
Thus equality extends by induction over every finite legal history of this
fixed model, including ordinary S after contact.

There is no collision hidden by the decoder. Each native map's retained
record/output labels distinguish its different input basis columns, and S's
nine output pairs are distinct. Their composition remains injective on the
initial branch and split assignments. The decoder explicitly rejects a
collision rather than summing squared amplitudes. Equal positive-root
amplitudes on equal full basis labels imply equality of the complete pure
state, including its off-diagonal matrix elements.

This is a structural argument for the specified input and maps, not a
machine-formal proof or a result for arbitrary initial phases, mixed states,
new measurements or recurrent interactions. The numerical full-vector
comparisons below support the implementation of those identities.

## Exact Born queries preserve joint correlations

S and T have identity quantum effect. For Ki/F, the engine needs the
expectation of the candidate profile under the current conditional state.
It computes the mean of `W * candidate_profile` under the base measure and
divides by N. Native records are not discarded from the represented state;
this is a diagonal-effect expectation query on that retained pure state.

All factors depend on a small list of linear charge expressions. For each
initial z, form the F3 matrix mapping the independent split variables to
those expressions. Gaussian elimination selects a basis of its **joint
image**. If that matrix has rank k, its image is uniform over 9^k group-valued
coordinates, because the same F3 map acts on both coordinates of F3 x F3.
Every image point has the same number of preimages. Summing the product of
all factors over that joint image is therefore exactly the original sum,
with no independence approximation among queried charges.

The distinction is measurable in the smallest control. For a uniform charge
x and its opposite −x, each marginal is uniform, but the charges are correlated.
The correct mean profiles are

`E[Ki profile(x,−x)] = 33/32`,
`E[F profile(x,−x)] = 15/16`.

Replacing their joint distribution by independent uniform marginals would
incorrectly give 1 for both. The new test suite includes this negative
control and compares joint contractions with direct enumeration for 36
two-filter fixtures.

## Why contraction stays small here

Each family's original source inputs are frozen until its source decision,
so both source filters depend only on z, never on split variables. Before
contact, a candidate contact contributes only its two input-charge expressions.
After the single contact, there is one stored two-input contact filter and
the offered operations are ordinary S. There are no further contact filters.

Consequently every actual normalization or Born query has split-variable
rank at most two. The sum visits at most `2 * 9^2 = 162` charge configurations,
however many S variables the full coherent state contains. Source decisions,
movement and waits do not invalidate this argument: they change the neutral
classical dependencies, not the frozen source charge inputs or the number
of permitted contacts.

The descriptor grows with live/record expressions rather than with 9^s.
The current dense coefficient tuples can still have quadratic storage growth
in event count, and the inherited classical menu/causal-state machinery has
its own costs. This is not a constant-memory simulator. Recurrent contacts,
more general filters or different initial states could raise contraction
rank and require another method. Such extensions are not assumed efficient.

## Verification gate

The [16 compression regressions](test_early_funded_compressed.py) include:

- Full decoded-state and all-menu Born equality at every cut of the original
  eight-event scripted trace, including its 1,458-term final state.
- All nine source/holder combinations, with both final contact kinds: 18
  fixtures including source F, routed source Ki, movement and contact.
- Exact joint contraction versus direct finite enumeration, the correlated
  sibling control, and unchanged contractions with 100 unused split variables.
- Every committed event and overflow draw from all eight archived seeded
  prefixes, matching intrinsic records, Born menus and expanded quantum digests.
- Explicit equality after the previously blocked fourth S, at 13,122 terms.
- Four independent-swap fixtures, comparing decoded states after canonical
  fresh-event/record relabelling rather than comparing descriptor hashes.
- Stale/unsupported event rejection, decoder-cap and rank-limit rejection
  without mutation, same-seed determinism, replay tampering and stop rules.

The [gate runner](support_early_funded_compression_gate.py) ran all three suites
before extending the eight seeds. The saved result records **54 passing tests**.
Earlier sources and the original scripted replay still verify. Gate output
directories are created exclusively; the runner will not overwrite the
shipped batch. Use the sample CLI with another directory for fresh runs.

## Same-seed 24-event extension

| Seed | Result | Events | Represented terms | Quantum descriptor bytes |
| --- | --- | ---: | ---: | ---: |
| [0](early_funded_compressed_batch/seed-0/summary.json) | Event-limit censored | 24 | 5,083,731,656,658 | 1,596 |
| [1](early_funded_compressed_batch/seed-1/summary.json) | Contact | 13 | 6,973,568,802 | 1,182 |
| [2](early_funded_compressed_batch/seed-2/summary.json) | Contact | 9 | 1,062,882 | 858 |
| [3](early_funded_compressed_batch/seed-3/summary.json) | Contact | 19 | 5,083,731,656,658 | 1,612 |
| [4](early_funded_compressed_batch/seed-4/summary.json) | Event-limit censored | 24 | 45,753,584,909,922 | 1,693 |
| [5](early_funded_compressed_batch/seed-5/summary.json) | Contact | 16 | 5,083,731,656,658 | 1,439 |
| [6](early_funded_compressed_batch/seed-6/summary.json) | Event-limit censored | 24 | 411,782,264,189,298 | 1,783 |
| [7](early_funded_compressed_batch/seed-7/summary.json) | Event-limit censored | 24 | 3,706,040,377,703,682 | 1,780 |

Every sample is generated anew from its original seed and passes through
the same archived prefix and formerly uncommitted draw. No new seed was
chosen to obtain a contact. Source-to-contact laws and RNG allocation are
unchanged; only the representation-specific stopping rule is removed.

Four observed contacts do not establish an eventual contact probability or
completion-time mean. The other four outcomes remain unknown after the
finite horizon. The descriptor hashes also need not agree after independent
swaps: latent variable numbering and filter-list order can differ while
decoding to the same quantum state. Same-history replay hashes and
independent-order state equality are different checks.

## Premortem and next gate

| Ordered check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | Linear charge updates and a rank-two joint-image contraction are established before longer sampling |
| 2. Observable defined | CLEAN | The descriptor decodes a complete retained-record pure state; expectation queries do not replace it by marginals |
| 3. Assumptions explicit | CLEAN | Fixed input, positive phases, linear native maps and one-shot contact are essential |
| 4. Physical versus artifact | CLEAN | Latent labels and descriptor hashes are bookkeeping; same-seed Born menus remain unchanged |
| 5. Scale | CLEAN | Serialized descriptor sizes are measured separately from event-log/runtime costs; no universal efficiency claim |
| 6. Simplest explanation | CLEAN | Low joint filter rank explains the savings, not a new physical mechanism |
| 7. Falsifiability | CLEAN | Unequal decoded amplitudes, incorrect correlated queries or divergent archived seed prefixes would reject the backend |

The premortem required full decoded-state comparison and the correlation
negative control before using the backend for longer runs. The documentation
keeps its one-shot efficiency assumption and remaining event-limit censoring
explicit. All seven checks are clean within that scope.

Next integrate this backend into the step-through viewer and declare a longer
sampling horizon before examining more results. The useful empirical target
is an explicitly censored distribution of event counts to contact, not a
mean computed only from completed runs. Generalizing to recurrent obligations
would be a separate mathematical and implementation gate; this turn does
not renew permissions, select physical time or derive geometry.
