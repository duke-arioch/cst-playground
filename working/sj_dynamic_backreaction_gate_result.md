# Global SJ response cannot drive Bell-causal growth

## Verdict

The dynamically recomputed Sorkin--Johnston completion response fails the
crucial gate.

The exact two-cylinder martingale was modified only by a common state-derived
amplitude `c_X`:

```text
u_X(S_-) = +c_X / q_-,
u_X(S_+) = -c_X / q_+.
```

Here `c_X` is the difference between the completion-odd SJ responses of the
two persistent moves, recomputed on the current spectator-extended parent
`X`.  The paired signs retain exact completeness for every `X`.

However, register-aware Bell causality requires `c_X` to equal its value after
removing any event incomparable with the tested birth.  It does not.

## Spectator census

Every ideal of the `K2,2` root was used to add one common spectator:

```text
0, 1, 2, 3, 7, 11, 15.
```

The subsequent tested births used the persistent old supports `S_-=7` and
`S_+=15` and excluded the spectator vertex.  The spectator and tested newborn
are therefore incomparable, and deleting the spectator recovers the original
transition.

The census covered 162 kernels and 1,134 spectator cases.

```text
maximum disconnected-spectator drift       1.33e-15    PASS
maximum connected-spectator drift          0.248246    FAIL
worst relative drift                       -1.031908
connected cases with a sign flip                    4
```

For the causal-matrix kernel, the root contrast is

```text
c_root = 0.305294079596.
```

After an incomparable spectator is born over support 7, it becomes

```text
c_X = 0.109945433699,
drift = -0.195348645897.
```

That is a 64% change in the intrinsic coefficient of the same subsequent
growth move.

The sharpest counterexample is the path kernel `C+C^2`:

```text
c_root = +0.240570024672,
c_X    = -0.007676204603,
```

so the proposed backreaction reverses sign because a spacelike/common
spectator was added.

## Four requested gates

| Gate | Result | Reason |
|---|---|---|
| Normalization | PASS | The persistent-cylinder CSG ratios make the signed pair cancel exactly for any common `c_X`. |
| Positivity | PASS locally | For a norm-one bounded observable and the uniform baseline, at least `|epsilon| <= 0.414075` works throughout this census. |
| Register-aware Bell causality | **FAIL** | Connected incomparable spectators change, and sometimes reverse, `c_X`. |
| Two-birth sewing | **FAIL** | The active coefficient depends on whether the spectator was born before or after it; the largest amplitude-level first-order mismatch is `0.248246`. |

Positivity is therefore not the obstruction.  The obstruction is the global
spectral nature of the SJ state.

## Frozen-state control

Freezing `c_root` when the cycle is first created makes the coefficient
spectator-independent.  It then inherits the normalization, positivity,
Bell-causality and sewing properties of the already proved two-cylinder law.

But if `c_root` is only a scalar multiplier, this merely replaces

```text
epsilon -> epsilon c_root.
```

It does not create new dynamics or select a numerical coupling.  Calling that
state-derived backreaction would overstate the result.

The earlier zero/nonzero selector remains valid as a diagnostic of completion
geometry.  What fails is continuously feeding its **global state expectation**
back into local growth.

## Premortem audit

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | One spectator is sufficient to falsify invariance. |
| Observable well-defined | CLEAN | The same completion-odd variance contrast is compared before and after spectator removal. |
| Smuggled assumptions | FLAG/EXPOSED | Recomputing a global spectral state was a new nonlocal input. |
| Physical vs algorithmic | CLEAN | No sampler or birth-order coordinate is used. |
| Effect size | CLEAN | The failure is order one and includes sign reversals. |
| Simplest alternative | FLAG/DECISIVE | A frozen coefficient passes only because it is the old free coupling in new notation. |
| Falsifiability | CLEAN | Spectator invariance was the predeclared rejection condition and failed. |

## What this teaches us

The state-first programme needs one correction:

```text
Do not use a global state's expectation value as a local growth coefficient.
```

Algebraic QFT suggests a more local ordering.  Relative causal response is
first an operator or algebra automorphism; a state evaluates that operator
only afterward.  Taking the SJ expectation first erased this distinction and
made the supposed local source depend on the entire causet.

The next defensible gate is therefore **operator-first local response**:

1. construct the change of the local field algebra or causal propagator caused
   by a legal birth;
2. retain it as a bounded local operator, without taking a global vacuum
   expectation;
3. insert the operator into the exact signed cylinder pair;
4. test spectator commutation and two-birth sewing at the algebra level;
5. choose or evaluate a state only after those structural gates pass.

This is a narrower and better-motivated target than searching for another
state-dependent scalar.

Machine-readable output: `sj_dynamic_backreaction_gate.json`.
Implementation: `sj_dynamic_backreaction_gate.py`.
