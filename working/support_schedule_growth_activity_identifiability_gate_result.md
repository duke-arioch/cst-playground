# Schedule activity under genuine CST growth: identifiability gate

## Verdict

**DYNAMICAL IDENTIFIABILITY FAIL / CONSTRUCTIVE TWO-COMPLETION PASS.**

The present public CST law does not determine

```text
A_N = sum_n D_record,n^2.
```

This is not a failure of the complementarity theorem.  It is a precise gap
between the theorem and the growth model: the existing CSG process evolves a
causet (and, in decorated variants, its ledger), while the colored bridge
code acts on a manually declared completed path or star with a separately
chosen 81-dimensional quantum state.  No frozen rule currently says which
birth closes such a read, which support is used, or how its carrier state is
prepared and transported.

## Constructive non-identifiability

Two normalized extensions were attached to the **same** exact positive CSG
raw-subset transition distribution at stage
`5`.  Summing every quantum record
returns that CSG distribution with maximum residual
`1.110e-16` in both extensions.

| support | dark max D | active min D | active min D^2 | dark state-update distance |
|---|---:|---:|---:|---:|
| path_010 | 5.551e-17 | 0.471404521 | 0.222222222 | 1.454e-15 |
| star_012 | 5.551e-17 | 0.471404521 | 0.222222222 | 1.360e-15 |

The dark completion uses an `S3`-invariant vector in the joint kernel of all
bridge observables.  Every colored Lüders branch preserves it, so it is a
genuine dynamically closed completion rather than a state reinserted after
each read.  It has `D=0` and `A_N=0` forever.

The active comparison attaches a fresh coherent four-qutrit support at each
effective closure.  Every schedule pair then has

```text
D >= sqrt(2)/3,
D^2 >= 2/9.
```

Therefore the already-proved complementarity bound gives

```text
|V_N| <= exp(-A_N/2) <= exp(-N/9).
```

| effective reads N | dark A_N | active A_N lower bound | active |V_N| upper bound |
|---:|---:|---:|---:|
| 1 | 0.000000 | 0.222222 | 8.948e-01 |
| 2 | 0.000000 | 0.444444 | 8.007e-01 |
| 4 | 0.000000 | 0.888889 | 6.412e-01 |
| 8 | 0.000000 | 1.777778 | 4.111e-01 |
| 16 | 0.000000 | 3.555556 | 1.690e-01 |
| 32 | 0.000000 | 7.111111 | 2.857e-02 |
| 64 | 0.000000 | 14.222222 | 8.160e-04 |
| 128 | 0.000000 | 28.444444 | 6.658e-07 |

The two extensions agree on every public causet probability and disagree on
the asymptotic pointer fate.  Consequently no larger simulation of the
present CSG marginal can decide whether bridge activity recurs almost surely.

## Missing interface, exactly

| ingredient | status | evidence |
|---|---|---|
| positive normalized CSG birth kernel | present | exact raw-subset CSG law and existing growth generators |
| append-only support colors and durable schedule register | conditional/present | colored effect net plus register-aware Bell gate |
| normalized bridge instruments on completed supports | present | path/star branch instruments and complementarity theorem |
| intrinsic map from arbitrary births to bridge supports | abstract predecessor present; colored instantiation absent | marked-core/cut-boundary contract is frozen, but current colored path/star supports are declared test contexts |
| intrinsic reconvergence/read-closure predicate | topological predecessor present; general colored trigger absent | common-future and cap censuses locate legal completed boundaries but do not select every bridge publication |
| covariant carrier preparation and CP update across growth | transport templates present; colored assembly absent | retained-record Stinespring and cone-Q transport exist, but do not prepare/select the colored bridge state |

The first three ingredients establish a consistent local instrument family.
The last three have frozen abstract or instrument-specific predecessors, but
their colored-bridge instantiation and composition theorem are still missing.
In particular, a birth index must not be used as a surrogate clock and a fresh
coherent state must not be silently installed as if it were derived.

## What this changes

The honest conditional theorem remains:

```text
if A_N diverges along a history, schedule coherence vanishes along that history.
```

What we cannot yet say is that `A_N` diverges almost surely under CST, because
`A_N` is not measurable from the current public decorated-causet history.
The minimal next construction is therefore an augmented append kernel on

```text
(causet, incidence ledger, permanent support colors,
 schedule register, active completed-read carriers),
```

with two load-bearing definitions: an intrinsic reconvergence/read-closure
predicate and a covariant CP carrier-transport map.  Only after those are
specified does an ergodicity or recurrence census have a well-defined target.

## Gates

| test | status |
|---|---|
| public_CSG_transition_is_normalized | PASS |
| every_conditional_schedule_instrument_is_normalized | PASS |
| both_quantum_completions_recover_exactly_the_same_public_CSG_marginal | PASS |
| label_invariant_dark_completion_is_in_the_joint_bridge_kernel | PASS |
| dark_completion_is_preserved_by_every_schedule_Lueders_branch | PASS |
| dark_completion_has_zero_record_activity | PASS |
| coherent_support_completion_has_uniform_sqrt2_over_3_activity_floor | PASS |
| active_completion_has_linear_cumulative_activity | PASS |
| same_public_CSG_law_admits_opposite_asymptotic_pointer_fates | PASS |

## Premortem ledger

| check | status | note |
|---|---|---|
| Analytical test first | CLEAN | Normalization implies the public CSG marginal is unchanged for any conditional instrument. |
| Observable well-defined | FLAG CAUGHT | `D_record,n` is not a function of the current causet/ledger history. |
| Smuggled assumptions | CAUGHT | Repeated fixed-support use or fresh coherent preparation would add dynamics. |
| Physical vs algorithmic | CLEAN | Effective read count is used only in the comparison completions, never identified with birth label. |
| Simplest alternative | CLEAN | A dark invariant completion and an active fresh-support completion already prove underdetermination. |
| Falsifiability | CLEAN | A derived read-closure predicate plus carrier CP map would make the activity process testable. |

Reproduction:

```text
python working/support_schedule_growth_activity_identifiability_gate.py
```
