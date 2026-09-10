# Runnable source-to-contact replay demonstrator

## Start here

The bounded demonstrator is implemented and its eight-event trace replays
exactly. It follows the [certified early-funded law](early_funded_order_consistency.md)
at r=c=1/4, retaining a pure coherent quantum state and every native charge
record. Both complementary permissions are consumed at contact. Earlier
certified law and certificate files are unchanged.

Open the generated [step-through viewer](early_funded_demo_run/index.html) in
your browser. Previous, Next, the cut selector and event-prefix buttons show
the materialized carriers, permission custody, preparation certificates,
resource versions and selected event record at each reconstructed cut.
The viewer is a read-only display of Python-verified replay data, not an
independent JavaScript implementation of the model.

Run these commands from the repository root in PowerShell:

```powershell
# Verify the saved example against current runtime source hashes.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_demo.py replay working/early_funded_demo_run/events.jsonl

# Inspect a particular reconstructed cut, including its legal alternatives.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_demo.py replay working/early_funded_demo_run/events.jsonl --step 5

# Produce another example. The output directory must not already exist.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_demo.py run --output working/my_early_funded_run

# Run all end-to-end and negative-control regressions.
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' -m unittest discover -s working -p test_early_funded_demo.py -v
```

Only the Python standard library and the existing repository modules are
required. No network, service, installation, stochastic seed or background
process is needed. There is no randomness: this first example conditions on
an explicitly chosen sequence of classical event outcomes.

## What the example does

| Cut | Event | What changes |
| --- | --- | --- |
| 0 | Supplied boundary | Two source pairs, two sites, two permissions; certificates absent |
| 1 | A source Ki, holder output 0 | A prepares and publishes its immutable certificate |
| 2 | C source Ki, holder output 0 | C prepares and publishes its certificate |
| 3 | A separated T | A reads C's certificate and its own occupancy; ancestry is retained |
| 4 | A crossing S | A's permission moves to site 1; both occupancy versions update |
| 5 | C colocated T | C reads A's custody and certificate; A's custody records C as a completed reader |
| 6 | A staying S | A's new owner incorporates that completed reader dependency |
| 7 | C staying S | The two fresh holder owners are now incomparable; contact becomes legal |
| 8 | Contact F | Both permissions are consumed and the full reserve is released locally |

The S route selects the permission-carrying child, not a sampled charge
decomposition. Every S places child 0 at the parent's site and child 1 at
the opposite site, including unmarked S. A staying permission does not mean
both children stay. The two sites are supplied labels, not emergent geometry.

The initial quantum input is the pure state

`(|0,0,0,0> + |1,0,2,0>)/sqrt(2)`

in carrier order A0,A1,C0,C1, using the existing Z3 x Z3 charge indexing.
Both components have total charge zero. This choice is supplied test data,
not a derivation of an initial quantum state. It also exercises coherence
between the two families rather than using only a single basis input.

## Exact quantum semantics

The first selected source Ki has scalar coefficient 1/6 but Born probability
71/384 for this input. Its two conditional squared amplitudes become 40/71
and 31/71. These values encode **one coherent state with positive square-root
amplitudes**, not a two-component classical mixture. The off-diagonal magnitude
squared is 1240/5041, not zero.

Every S retains all nine native charge alternatives. After three S events
the state has 2 times 9 cubed = **1,458 coherent terms**, each with all eight
native event record blocks. Each term stores its live charge assignment,
retained archive and exact rational amplitude squared. The amplitudes are
the declared positive square roots. There are no colliding paths in this
representation; the runtime rejects a collision instead of probability-summing
coherent paths. Arbitrary phases or mixed inputs are not implemented by this
first demonstrator.

For every menu, the runtime computes Born probabilities from the current
conditional coherent state and verifies their sum is exactly one. The selected
classical outcome is then applied and the resulting state is conditionally
normalized. No native charge record is measured, sampled or traced out.

The complete chosen trace has exact Born probability
`12805/154618822656`. It is an illustrative conditioned history, **not** a
typical random run, a liveness simulation, or evidence for emergent behavior.
Its eight-event length does not replace the previously proved mean bound.

## Log, materialization and replay

The [runtime](early_funded_demo.py) generates three files in a new directory:

- [events.jsonl](early_funded_demo_run/events.jsonl): an append-only header,
  eight event rows, and a completion footer, linked by SHA-256 hashes.
- [index.html](early_funded_demo_run/index.html): the self-contained viewer,
  generated from replayed data; no external scripts or requests.
- [final_quantum.json](early_funded_demo_run/final_quantum.json): all 1,458
  final pure-state terms, including the retained native archives.

The header records the schema, explicit input/configuration, exact-state
limit, source hashes and initial-state digest. Each event contains a fully
versioned event descriptor and two separate namespaces:

**Intrinsic:** native inputs and owner versions, routing, raw input/output
ports, occupancy and custody read/write payloads and reader frontiers,
certificate reads/publication, full causal past and raw coefficient.

**Diagnostics:** normalized scalar coefficient, conditional Born probability,
all legal alternatives, before/after materialized snapshots, quantum digests
and the probability of the selected prefix. These scheduler records are
deliberately not covered by intrinsic independent-swap invariance.

Replay starts from the declared boundary and coherent input, validates each
event against the current menu, reapplies the certified classical and quantum
updates, and compares the recomputed record and materialization with the log.
Snapshots are checked outputs, never trusted inputs to the next transition.
Quantum state is reconstructed from the initial input and native operations;
its full expansion need not be copied into every JSONL row.

The hash chain detects ordinary corruption and binds the stored sequence;
it is not a signature or protection against an author rewriting an entire
valid log. A resealed false materialization is still rejected by semantic
replay. Runtime source changes cause replay to fail closed, not silently
reinterpret an old trace. Preserve the sources alongside a trace you intend
to archive.

## Safe stopping and failure handling

The default exact-state limit is 4,096 terms. Expansion, legality and record
construction are provisional until successful; a size-limit or stale-event
failure leaves the current engine state unchanged. No low-weight branch is
dropped and no renormalization of a truncated state is performed.

To exercise the stop path, choose another new output directory:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_demo.py run --output working/my_early_funded_limit_test --max-terms 2
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/early_funded_demo.py replay working/my_early_funded_limit_test/events.jsonl --prefix
```

The run stops before the first S, leaving a valid three-event prefix without
a completion footer or viewer. Default replay rejects unfinished traces;
`--prefix` explicitly permits inspection and reports an unfinished prefix.
A partially written JSONL line is rejected even with this option. Existing
output directories are never overwritten. Writes are flushed line by line;
this is not a transactional database or a power-loss durability guarantee.

## Verification and premortem

All **16 tests** in [the regression suite](test_early_funded_demo.py) pass:
exact source-to-contact replay; conditional norms and conserved total charge;
Born/coefficient distinction; full coherent export; stale source and missing
certificate rejection; atomic size limits and valid prefix recovery; hash
corruption, resealed snapshot corruption and source-manifest rejection;
truncated/post-footer data rejection; no overwriting; and full quantum,
intrinsic-record and state equality for four independent-swap fixtures.
The fixtures cover source/source, source/staying-S, two staying-S events,
and contact/unmarked-S, including an initially entangled input.

The generated HTML embeds all nine replayed cuts. Browser rendering and
interactive controls were **not visually verified**: the browser tool's
security policy blocked opening the local file, and no workaround was used.
This is a remaining UI-verification limit, not a failed semantic replay.

| Premortem check | Status | Finding |
| --- | --- | --- |
| 1. Analytical first | CLEAN | Small exact source effects distinguish 1/6 from 71/384 before any statistical claim |
| 2. Observable defined | CLEAN | The output is a chosen retained-record history and its conditional pure state, not an emergent physical observable |
| 3. Assumptions explicit | CLEAN | Input superposition, scripted choices, allocation, supplied sites and one-shot permissions are declared |
| 4. Physical versus artifact | CLEAN | Replay position and normalized diagnostics are not represented as intrinsic time or invariant records |
| 5. Scale | CLEAN | Exact rational probabilities and all 1,458 terms are retained; no sampling error or hidden pruning |
| 6. Simplest explanation | CLEAN | The displayed contact is the result of the selected legal path, not discovered self-organization |
| 7. Falsifiability | CLEAN | Corrupted state, stale accesses, lost coherence or unequal independent replays fail explicit tests |

The premortem kept this first implementation an exact conditioned trace,
not a statistical simulator. The documentation separates reconstructed
intrinsic records, scheduler diagnostics and the unverified browser display.

## Next bounded step

The runnable replay gate is now implemented. Next verify the viewer locally,
then add a user-driven event chooser that executes the same Python engine
and reports exact outcome probabilities and size-limit stops. Only afterward
add seeded Born sampling and bounded statistical experiments. The current
demo does not adopt a general universe baseline, create permissions
autonomously, renew consumed permissions, or infer physical geometry.
