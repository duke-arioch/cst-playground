# Three-cylinder triangle x Weyl-transport gate

## Question

Does coupling the intrinsic three-cylinder operator triangle to the independently
derived support-Weyl archive and its projective interchanger exclude the
commuting realization and select the noncommuting `M3` realization?

## Decision rule

The Weyl structure counts as a selector only if the commuting control fails an
already certified archive requirement while the noncommuting triangle passes.
An extra irreducibility or faithful-representation axiom may be reported, but it
may not be relabelled as a consequence of CST geometry.

## Exact identity behind the test

The archive operators obey

```text
W_g W_h = sigma(g,h) W_(g+h),
sigma(g,h) in U(1).
```

Effects and response operators are transported by conjugation.  Therefore

```text
Ad(W_g) Ad(W_h)
  = Ad(sigma(g,h) W_(g+h))
  = Ad(W_(g+h)).
```

The projective phase is visible on transported vectors and history amplitudes,
but cancels identically in adjoint transport.  Consequently *every* operator
triangle remains a functorial triangle under this action, whether its entries
commute or not.

## Machine gate

The script tests all 9 Weyl frames, all 81 ordered frame compositions, all
three cylinder operators, the completion-exchange square, positive effects,
positive-square-root covariance and Lueder completeness.  It also searches all
six permutations of the three public cylinder labels in every frame.

```text
                                      noncommuting M3       commuting control
maximum required transport residual       9.99e-16             8.15e-16
completion-exchange square                 3.00e-16             2.22e-16
minimum test-effect eigenvalue             0.25                 0.25
generated algebra dimension                9                    3
commutant dimension                        1                    3
first/second commutator norm                3                    0
Weyl-adjoint orbit span                     4                    2
```

Both controls pass every archive-required square.

## Fixed-frame alternative

One might instead demand that the cylinder read be invariant under the whole
Weyl group without retaining the transported frame.  This does not select the
quantum triangle.  The Weyl representation on the qutrit is irreducible, so its
full twirl is

```text
(1/9) sum_g Ad(W_g)(K) = Tr(K) I / 3.
```

All three centered response operators are traceless.  Their twirls vanish for
both realizations (norm `1.22e-16`).  Neither set of three public outcomes is
closed under the full Weyl action; even allowing arbitrary outcome
permutations leaves residuals `1.5` and `1.0`, respectively.

Thus the two honest choices are:

```text
retain the frame and transport the read     both models survive
discard the frame by full invariance         both responses disappear.
```

## What would select `M3`?

Requiring the cylinder reads themselves to act irreducibly on the qutrit would
select the noncommuting realization: its algebra is `M3` and its commutant is
scalar, whereas the control algebra is diagonal.  But that is an additional
faithful-read postulate.  It is not implied by the Weyl archive functor,
projective composition, completion exchange, positivity or Bell-local
completeness.

## Verdict

```text
three-cylinder noncommutative archive exists             YES
Weyl/interchanger transport is compatible                YES
commuting control is excluded by that transport           NO
fixed-frame Weyl invariance preserves a nonzero read      NO
irreducibility would select M3                            YES, AS EXTRA AXIOM
quantum noncommutativity derived from current CST data     NO
```

This closes the proposed selector rather than merely failing to find a useful
parameter.  The archive cocycle governs *updates/history transport*; the
cylinder triangle governs *growth reads/effects*.  Ordinary covariance does
not identify a read with an update.  The next principled question is therefore
whether CST supplies two intrinsic, coherently composable **write morphisms**
whose exchange loop carries the Weyl phase and whose phase can later be read by
growth.  Without that amplitude-level bridge, making the growth effects
irreducible would be an unsupported quantum postulate.

Machine artifact:
`completion_location_triangle_weyl_transport_gate.json`.

