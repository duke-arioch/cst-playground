# Restricted baseline integration: first executable milestone

## Delivered

[Run instructions and frozen contract](../tiny_universe/README.md),
[runtime](../tiny_universe/run.py),
[viewer](../tiny_universe/viewer.html),
[integration tests](../tiny_universe/test_runtime.py).

The default guided example appends nine events after the initial root. It
contains genuine within-unit cross-context exchange, fusion, a whole-front
fork and a child's preparation. It ends with two units, three live carriers,
14 retained edge-register slots and 6,561 nonzero full-vector basis terms.
Its event selection is explicitly guided, not representative sampling.

A separate default eight-event run uses seed 7 and interval-certified
inverse-CDF choices from the native quantum-profile-weighted menu. It ends
with one unit, three live carriers and 729 full-vector terms. Changing the
seed is not used to select a visually preferred trajectory.

Both modes preserve exact conditional normalization and total live charge
(0,0). The state stores phases and exact rational squared amplitudes. No
archive is reset, measured or erased. A numerical partial trace is used only
for the viewer's live-purity diagnostic, not as the state propagated onward.

The old root coefficients cancel from conditional state normalization, but
remain in the probabilities of choosing events. Those choices use the old
certified intervals rather than a normalized rounded root. The finite 64-bit
PRNG grid is explicit, and an ambiguous comparison stops without redrawing.
Resource caps also stop before the selected event without trimming its
support or redistributing probabilities. These are computational stops,
not new physical transition rules.

## Checks and corrections

All ten integration tests pass, including comparison with the existing
native evolution, phase retention, a disjoint active-event comparison with
full records, a nontrivial quantum-profile input-column control, repeatable
sampling, and explicit ambiguity/resource-stop controls. Startup reruns the
old exact-root certificate and checks source provenance.

Two initial test assumptions were corrected rather than altering the model:

- Fresh event tags cannot be reused across operations; the runtime now
  rejects reuse explicitly. Test comparisons supply genuinely fresh tags.
- A nonidentity quantum filter need not change the average event probability
  in the neutral guided ensemble. Its mean factor can equal one while the
  state components are reweighted. The input-column control and reference-map
  comparison check the actual quantum behavior without inventing a signal.

Browser inspection confirmed initial rendering, range/keyboard stepping to
the final guided and sampled cuts, correct mode labels, causal-node updates,
displayed exact norm/charge, and no browser errors at the time inspected.
The default desktop viewport has no horizontal page overflow. This is not
a claim of exhaustive cross-browser or mobile QA.

## What this does not establish

The chosen charge group, instruments, roles, owner guard, unit grouping,
five pinned law coordinates, half-budget branching and initial state remain
supplied. The programme has not selected them as laws of nature. Units do
not contact other units. An internal observer access/publication mechanism
is not implemented. The viewer is an external diagnostic view.

The simulator conditions on one event history. It does not implement coherent
superposition of distinct geometries. Causal-depth layout is not physical
metric, dimension, proper time, continuum or QG. Finite integration tests do
not replace the inherited all-length restricted composition argument.

This completes a first executable baseline, not the entire research roadmap.
The next integration decision should use what can now be inspected directly:
which missing mechanism is necessary for the next substantive capability,
and which proposed change is only a convenience of the current architecture?
The global positive-extension problem remains open and is not silently
made a prerequisite for every other development task.

The premortem and documentation skills kept the model assumptions and the
display's interpretation explicit; debugging isolated test errors from
changes to the law. Old certified research sources were not edited.
