# Tiny universe: audited restricted baseline

This is a runnable integration of the existing **atomic exchange branching**
model, with an event-log viewer. It is not a new growth law, an unrestricted
interaction network, or a quantum-gravity simulation.

## Run

From the project root, using the existing Python environment:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' tiny_universe/run.py --serve
```

Open **http://127.0.0.1:8765/viewer.html**. Ctrl+C stops the local server.
It binds only to loopback. Alternatively, omit `--serve` and open
`tiny_universe/viewer.html` directly in a browser; no internet is needed.

The default produces two saved runs:

- **Guided witness:** nine supported, conditioned events demonstrating
  within-unit exchange, fusion, a whole-front fork and a child's preparation.
  This is deliberately selected, not claimed typical or randomly sampled.
- **Sampled trajectory:** eight event choices, with PRNG seed 7, from the
  actual quantum-profile-weighted menu and certified probability intervals.

Use the run selector, Back/Next, Play and the event slider to inspect each
cut. The diagram shows causal dependencies. The tables show live carriers,
the legal next-event menu, retained registers and the operations so far.
The viewer replays computed data; it does not invent new quantum events in
JavaScript or let you intervene by clicking a displayed charge.

To regenerate a longer sample:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' tiny_universe/run.py --mode sampled --seed 42 --steps 16 --max-terms 20000
```

Regeneration replaces this demo's `output/traces.json` and `output/traces.js`.
It does not modify old research certificates. Save those outputs elsewhere
first if you wish to retain a previous run. Reload the viewer after regenerating.

Dependencies are inherited from the existing project: Python 3.11, NumPy,
SciPy and SymPy. No new dependency installation was needed. This is a
workspace-local tool: it imports the certified modules under `working/`.

## Frozen executable contract

| Component | Implemented meaning | Status |
| --- | --- | --- |
| Structural state | Marked causal archive, current carrier-owner versions, unit/role partition and budgets | Existing restricted model |
| Charge | Z3 x Z3; total live charge preserved by every native basis column | Existing native-map contract |
| Initial state | One neutral seed R with charge (0,0) | Supplied demonstration state |
| Operations | S, T, Ki, Kc, F as permitted by the old support and owner guard | Supplied menu; reused, not extended |
| Event weights | Old exact positive root, enclosed by its rational certificate | Consistency witness; five supplied pins, not selected physics |
| Branching | Designated whole-front Ki becomes two seed units with half budgets | Supplied routing convention |
| Unit confinement | No operations between different units | Explicit restriction |
| Quantum state | Sparse full live + archive pure vector conditional on the chosen event history | Retained, not replaced by classical populations |
| Records | Fresh edge-charge register slots; old slots remain | Coherent retention, not automatic publication |
| Order contract | Native disjoint-event comparisons with event relabeling | Old certified contract, plus new integration test |
| Display | Causal-depth layout and numerical state diagnostics | Not physical distance, dimension or proper time |

This contract does not assert that all these ingredients follow from CST.
In particular, group choice, native maps, types, grouping, guard, rates,
initial state and branching policy are not newly derived here.

## How the quantum update works

For a selected event e, the old scalar coefficient multiplies the entire
native column map. It cancels from the normalized conditional state. The
runtime therefore maintains, for every full live/archive basis term:

```text
amplitude = phase * sqrt(exact rational weight).
```

The native maps have positive square-root amplitudes and orthogonal output
columns when their records are retained. No paths collide in this adapter;
a collision is an error, not permission to add classical probabilities.
Phases are retained. A regression introduces a relative imaginary phase and
checks that it survives subsequent evolution.

Conditional weights are multiplied by the exact native squared amplitude
and charge-profile factor, then divided by the exact event-effect
expectation. The updated weights sum to one as rational numbers. Every
input/output column is checked for live-charge conservation. The archive
contains records of charge and is NOT counted as additional physical charge.

The default has one total-charge sector. A hypothetical multi-sector input
could have its sector probabilities reweighted by conditioning; conservation
means no transfer between total-charge sectors, not unchanged conditional
sector probabilities. The displayed default needs no such qualification:
its total live charge remains exactly (0,0) with probability one.

## Event selection and numerical limits

For each event, its Born probability is the scalar coefficient times the
exact rational expectation of its native effect. The scalar coefficient
has a certified interval. One seeded 64-bit pseudorandom deviate is compared
to cumulative probability intervals. A choice is made only if every exact
law in the certified enclosure agrees on that choice, using the known exact
row completeness at the final CDF endpoint.

The program **does not normalize the rounded center row** into a new law.
If a draw intersects an unresolved cumulative interval, it stops without
redrawing. Refining the certificate would be required to continue that draw.
The PRNG and finite 64-bit grid are computational randomness choices, not a
derivation of physical randomness or an ideal exact-real sampler.

The basis weights, normalization and conditional updates are exact rational
calculations for the specified inputs. Displayed amplitudes, marginal bars,
center probabilities and reduced-state purity use floating point. Source
hashes, Python version, seed and configuration are included in the outputs.
Same-version deterministic replay is tested; cross-version bitwise identity
is not promised.

## Records, coherence and observers

The full retained vector remains pure on each conditioned history. Tracing
out the archive can make the live state mixed. The viewer computes that
partial trace only as a diagnostic; it does not discard or measure records
in the runtime state. Basis-diagonal purity is shown separately from full
live purity to expose coherence that a population-only model would miss.

An active filter can have average effect factor 1 in the neutral guided
ensemble while still reweighting individual amplitudes. Therefore factor 1
in the menu does not imply an identity instrument. A separate mathematical
input-column control verifies Ki factor 5/4 and F factor 1/2 at a reached
active interface. That control is not added as an event or preparation in
the displayed runs.

The viewer is an external diagnostic view. No internal observer access law,
publication rule, or measurement trigger is implemented. Nor is this a
coherent superposition of different final geometries: it is one conditioned
instrument trajectory at a time. These are open integration tasks, not
features implied by having a quantum vector.

## Resource stops are not physical rules

Each S multiplies sparse support by nine. Before executing a selected event,
the runtime checks `--max-terms`. If exceeded, it stops at the previous cut
and records the pending operation and random draw. It never removes that
event from the legal menu, resamples another event or drops small amplitudes.
Rerunning with the same seed and a larger cap can continue farther.

The live-purity diagnostic has a separate two-million-pair work cap. If
exceeded, purity is explicitly marked not computed; the full state remains
untouched. Outputs contain all event/state summaries, not a serialized full
vector checkpoint. Reproduction uses the saved seed/configuration and source
versions. The six-term amplitude preview does not truncate the runtime.

## Tests

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' tiny_universe/test_runtime.py
```

The ten integration tests cover exact conditional normalization and charge,
live partial trace, relative phase retention, comparison with the original
native evolution, an actual active disjoint-event square including records,
certified sampling/refusal, deterministic replay, resource stops, confinement
and a nontrivial quantum-effect input control. Startup also reruns the
original exact-root verifier and checks baseline source hashes.

Tests are finite implementation checks. The old all-length restricted
composition argument is inherited, not re-proved by these ten tests.

## Research links

- [Established branching model](../working/atomic_exchange_branching.md)
- [Latest coupled-law limits](../working/continuation_contact_exposure_and_extension.md)
- [Runnable-universe roadmap](../working/runnable_tiny_universe_roadmap.md)

The achieved milestone is a faithful executable restricted baseline. The
unrestricted interacting law, derived observer rules and physical geometry
remain separate open milestones.
