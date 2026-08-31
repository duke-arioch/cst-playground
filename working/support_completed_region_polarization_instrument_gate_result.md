# Completed-region polarization instrument gate

## Result: outcome-complete integration passes

The completed boundary now carries four joint outcomes:

```text
polarization invariant  x geometry yes
polarization invariant  x geometry no
polarization complement x geometry yes
polarization complement x geometry no
```

All four are retained.  Their effects sum to the identity, so the construction
does not obtain the coherent cap by hidden postselection.

## Certificate

```text
cap/coupling instances                         60
durable records                                 9
polarization-state controls                     9
four-outcome state instances                4,860

minimum outcome eigenvalue               -8.82e-17
normalization residual                     6.66e-16
unread polarization -> old geometry        3.33e-16
all unread -> classical decorated CSG       4.44e-16
uniform invariant -> coherent E                    0
SL2 invariant-outcome covariance            6.95e-18
SL2 complement-outcome covariance           1.39e-17
Q_f Kraus squares / residual                  244 / 0
spectator pullback residual                 6.94e-18
```

The small negative eigenvalue is roundoff.

Summing the polarization outcome gives exactly the previously certified
sink-trace channel and completed-region geometry functional.  Summing every
outcome gives the old classical provenance diagonal.  Conditioning on the
invariant outcome for the uniform line state gives the coherent cap exactly.

## Null-event control

For the uniform line state, the complement outcome has zero probability and
zero coarse geometry kernel, but its fine-history decoherence block is not the
zero matrix; its largest entrywise norm is `0.140625`.  It is a strongly
positive null event whose internal alternatives cancel destructively.

This is a useful control.  Deleting the complement block because its total
probability vanishes would obscure why the complete instrument normalizes.

## Interpretation

The model now supports both readings without contradiction:

```text
outcome unread
  -> causal sink trace-out
  -> operational infrared modular covariance

invariant outcome retained
  -> coherent polarization cap E
  -> modular/TQFT boundary evaluation
```

Bulk CSG, local retirement probabilities, DGC, cap covariance, and spectators
are unchanged.  The coherent branch is therefore consistently embedded, not
inserted into growth dynamics.

What is still not selected is the invariant outcome or uniform-line boundary
state.  The modular construction has reached the same endpoint as the wider
programme: fixed laws and one free cosmological evaluation state.

## Next step

Stop adding finite measurement machinery.  Update the prediction passport to
classify operational modularity as a retirement/read-algebra result and the
coherent cap as a state-dependent completed-boundary outcome.  The next new
physics target is continuum/critical scaling and whether it makes causal
polarization retirement inevitable.

## Reproduction

```powershell
python working/support_completed_region_polarization_instrument_gate.py
```

Machine-readable certificate:
`working/support_completed_region_polarization_instrument_gate.json`.

