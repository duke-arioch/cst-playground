# Gauss quotient versus cap/refoliation covariance

## Verdict

**Existing cap/refoliation naturality does not demand a singlet Hilbert-space
quotient and does not derive `s=1`.**

The current boundary map has shape `3 x 12`:

\[
 Q=\langle\Omega_4|\otimes I_3:
 \mathcal H_{\rm history}\otimes\mathbb C^3\longrightarrow\mathbb C^3.
\]

It is an equivariant transport map, not a cap from the qutrit to the empty
boundary.  Its `S3` naturality residual is `0.000e+00`, and
it intertwines both `P_+` and `P_perp` exactly.  A state wholly in the standard
sector passes conditioning with residual `5.551e-17`.

Thus the most economical explanation wins: naturality follows because the
map is identity on the internal representation.  No Gauss law is needed.

## What a true scalar cap would do

A scalar amplitude cap

\[
 \epsilon:\mathbb C^3\to\mathbb C,
 \qquad \epsilon U_g=\epsilon,
\]

is unique up to scale at one top:

\[
 \epsilon=\langle+|.
\]

It annihilates the standard sector and gives cap probability `s` on
`sigma_s`.  Requiring this cap to occur deterministically would indeed force
`s=1`.  But no existing `Q`, `K_t`, or cap has scalar output on the internal
qutrit.  Adding `epsilon` is precisely the extra final-closure/Gauss input the
gate was supposed to test, not something naturality has already supplied.

Positive evaluation states on the invariant algebra are different.  Every

\[
 \omega_s(aP_+ + bP_\perp)=sa+(1-s)b,
 \qquad 0\le s\le1,
\]

is normalized and positive.  Algebraic covariance therefore leaves `s` free.

## Refoliation symmetry does not restore uniqueness

The dimensions of scalar invariant-cap spaces are

| tops `n` | label-singlet dimension | label + top-refoliation invariant dimension |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 5 | 3 |
| 4 | 14 | 4 |

At three tops the three refoliation-invariant cap rays are the normalized
sums over the all-equal, exactly-two-equal, and all-distinct basis states.
The coherent product cap `|+>^tensor3` is one particular superposition of
these rays, with squared orbit weights `[0.11111111111111124, 0.6666666666666674, 0.22222222222222254]`.  Every orbit
ray is separately invariant to residual `0.000e+00`.

Strict monoidality,

```text
epsilon_n = <+|^tensor n,
```

would select the coherent product family.  It is not implied by the present
caps, especially because the tops share a causal base rather than forming
independent disconnected components.

## Decision

The proposed last route to deriving `s=1` fails under the frozen axioms:

```text
existing cap naturality      -> equivariant transport of every irrep
new scalar one-top cap       -> singlet projection
symmetry at multiple tops    -> several invariant scalar cap rays
strict monoidal scalar caps  -> coherent product, but new factorization law
```

The internal phase is therefore genuine global state data in the current
theory.  Further attempts to select it by renaming an existing cap would be
circular.  The scientifically honest next step is to package the model with
`[sigma] in D3/S3` as its boundary-state input and turn to predictions that
vary across that phase space.

No scalar cap, Gauss constraint, or monoidal factorization axiom was added.
