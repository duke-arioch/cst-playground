# Cone completion and internal-state selection gate

## Verdict

**The certified cone completion selects neither `s=1/3` nor `s=1`.**

The reason is exact and structural.  The cross-context cone lives in the
four-dimensional history/shape multiplicity space, while its qutrit boundary
map is

\[
 Q=\langle\Omega_{\rm history}|\otimes I_3.
\]

For every history visibility `t` and every internal density matrix `sigma`,

\[
 Q(K_t\otimes\sigma)Q^*
 =\langle\Omega|K_t|\Omega\rangle\,\sigma.
\]

After normalization the output is exactly `sigma`.  Twelve controls covering
`t=0,1/2,1` and `s=0,1/3,0.71,1` give maximum conditioned-state residual
`5.551e-17`.
The visibility changes only the contraction probability,
`(1-t)/4+t`.

## Where the two familiar states actually come from

There are two natural but additional lifts of the history cone:

| internal record policy | one-qutrit state | `s` | three-top state |
|---|---|---:|---|
| resolved labels retained/dephased | `I3/3` | `1/3` | `I27/27` |
| internal alternatives coherently summed | `|+><+|` | `1` | `|+>^tensor3` |

Their three-top trace distance is exactly `26/27`.  The full 216-carrier
positive cone restricts to the coherent state with residual
`0.000e+00`; the uniform resolved-label mixture restricts
to the recorded state with residual `0.000e+00`.
So both proposals are mathematically natural, but they encode different
internal record policies.

More generally, positive fixed-diagonal internal completions include

\[
 \sigma_v=(1-v){I_3\over3}+v|+\rangle\langle+|,
 \qquad s={1+2v\over3},\quad 0\le v\le1.
\]

Identifying this internal visibility `v` with the independently defined
history visibility `t` would be a new coupling law.  Reflection positivity of
the history kernel does not make that identification and does not select a
point of the internal segment.

## Composition and caps

The inherited cross-context growth square still closes exactly.  The
certified `K_t` and cap operations factor as identity on the internal carrier,
with conditioned-state residual
`3.469e-18`.  Therefore both
`s=1/3`, `s=1`, and every other `sigma` are equally compatible with the
existing append/cap architecture.

## Decision

The constructive cone result must now be stated with its factor labels:

```text
derived: normalized coherent evaluation of history multiplicity
free:    internal qutrit evaluation state / record policy
```

Calling the full positive carrier cone "grown from nothing" chooses `s=1`.
Calling resolved decoration alternatives records chooses `s=1/3`.  Neither
choice follows from the already-certified history cone.  The remaining
Hartle--Hawking-like datum is precisely whether internal alternatives are
summed coherently, recorded, or assigned another positive state.

No new state axiom was installed.
