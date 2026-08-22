# Event-conditioned incidence generator result

## Model and caveat

For each legal incidence shift `q -> q'` on a Hasse edge, only next-growth
events whose maximal support overlaps that edge were admitted to the generator.
The symmetric adjacency was converted to a positive combinatorial graph
Laplacian.  Unlike the earlier normalized free heat kernel, raw event
multiplicity was allowed to accelerate the dynamics with causal growth; no
stage label or fitted stage multiplier entered.

Growth amplitudes do not uniquely define classical hazards.  The fusion-side
hazard audit already proves this selection gap, so four inequivalent positive
prescriptions were tested separately:

```text
count          number of overlapping events
affinity       sum |w(q,E)| |w(q',E)|
defect         sum |w(q,E)-w(q',E)|^2
mean affinity  affinity divided by event count per local move
```

The count prescription is therefore an equal-raw-event benchmark, not a
theorem-selected law.

## Results

Only recursion through stage 3 and stage-2 coherence anatomy were fit.  Stage-3
anatomy and stage-4 recursion remained sealed.

| generator | trained stage-3 error | held-out stage-4 error | same-geometry retention | cross ratio |
|---|---:|---:|---:|---:|
| free combinatorial heat | `25.825%` | `78.744%` | `0.3%` | `3.01e-7` |
| overlap count | `21.488%` | `83.144%` | `7.3%` | `7.16e-6` |
| Born affinity | `25.825%` | `78.744%` | `0.3%` | `3.01e-7` |
| amplitude defect | `22.665%` | `81.310%` | `6.9%` | `7.04e-6` |
| mean affinity | `25.825%` | `78.744%` | `0.3%` | `3.01e-7` |

Count and defect rates activate the intended mechanism: they improve the
training recursion and increase held-out same-geometry coherence by more than
an order of magnitude over free combinatorial heat.  But they propagate the
wrong modes, worsen the sealed recursion, remain below the `10%` retention gate,
and generate essentially no cross-geometry content.  The affinity variants are
driven back to the free baseline.  All kernels remain positive, full rank,
well-conditioned and `J`-closed, so those are not the source of failure.

Raw overlap-event totals grow

```text
stage 2       1,296
stage 3     178,848
stage 4  22,975,488.
```

This supplies real dynamical acceleration, but a scalar classical hazard turns
the entire event record into one diffusion rate.  It discards which event
amplitude produced the overlap and therefore cannot retain interference between
alternative completions.

## Exact phase obstruction

Every classical continuous-time graph heat kernel is entrywise nonnegative and
real.  The exact distance of the future Gram's same-geometry off-diagonal sector
to the full cone of nonnegative real matrices is

| stage | cone distance | imaginary norm fraction | negative-real norm fraction |
|---:|---:|---:|---:|
| 2 | `0.866025` | `0.5625` | `0.1875` |
| 3 | `0.206295` | `0.0319` | `0.0107` |

The stage-2 target is therefore intrinsically interference-dominated: no
classical hazard tuning can reproduce it.  By stage 3 most same-geometry weight
has become positive-real, consistent with screening of one-point phase data into
a large correlational record, but the event identity that created that record
still matters dynamically.

## Narrowed conclusion

The tests now separate three layers:

```text
incidence image       selects the reachable conserved sector
support overlap       selects where propagation may occur
coherent event record selects how alternative completions interfere
```

The first two are necessary but insufficient.  The next minimal channel should
retain the overlapping event label as a Kraus/control index and apply incidence
translations coherently before that record is buried.  Tracing the event label
at the outset gives exactly the rejected classical hazard family.  The model
must still use a sensitivity family for inequivalent closure hazards; incidence
alone does not select their ratio.

## Reproduction

```powershell
python working/incidence_overlap_generator.py
python working/incidence_coherence_phase.py
```
