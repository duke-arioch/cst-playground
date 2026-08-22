# Exact CST × Fibonacci-tube diamond

## Question and frozen gate

The minimal causet is the three-element `V`: one parent and two incomparable
children. Its Hasse edges carry `g,h in Z3 x Z3`. The two linear extensions
grow the children in opposite orders. Each child also carries one of the two
adjacent marked Fibonacci braid moves

```text
B1 = R,                 B2 = F R F.
```

They act by left multiplication in the regular Fibonacci tube space

```text
Tube(Fib) = C + C + C + M2,
H_tube = C + C + C + (C2_left tensor C2_right).
```

The gate was fixed before calculation:

1. incidence charges must be identical in both growth orders;
2. the overlapping raw tube histories must genuinely differ;
3. the same universal CPTP expectation must close the two paths on a complete
   tube-operator basis;
4. its range must be exactly `C^3 + M2_right`;
5. disjoint patches must commute;
6. coherent incidence memory and the full right `M2` must both survive;
7. the incidence and topological clocks must form a conjugation-closed product;
8. controls that omit left erasure or contaminate the right action must fail.

The Fibonacci `F,R` data are imported from the marked-incidence derivation in
`fusion_defect_embedded.py`; no matrices or parameters were fitted here.

## Premortem

| Check | Status | Note |
|---|---|---|
| Analytical test first | CLEAN | The two-event diamond and all 49 tube matrix units are finite and exact. |
| Observable well-defined | CLEAN | The comparison is between the two linear extensions after one fixed conditional expectation. |
| Smuggled assumptions | CLEAN | Fibonacci tube data are an explicit enlargement, not claimed to follow from abelian CST. |
| Physical vs algorithmic | CLEAN | Both growth orders are computed; no sampling or proposal order is used. |
| Effect size | CLEAN | Acceptance is an exact residual gate, with raw noncommutativity required to be order one. |
| Simplest alternative | CLEAN | Complete-basis and deliberately failing controls exclude accidental scalar equality. |
| Falsifiability | CLEAN | Any residual above `2e-11`, loss of range rank seven, or lost right noncommutativity rejects the model. |

## Result

The direct-product event passes every positive gate.

| Measurement | Result |
|---|---:|
| edge-decoration / reachable incidence sectors | `81 / 81` |
| incidence order and conservation residual | `0` |
| `F` unitarity residual | `1.11e-16` |
| Yang--Baxter residual | `3.55e-16` |
| raw overlapping path defect | `1.272020` |
| post-expectation, complete-basis path residual | `2.67e-16` |
| expectation range rank | `7` |
| retained right-`M2` commutator | `2.000000` |
| retained-algebra fixed residual | `3.25e-16` |
| disjoint-event commutator | `1.11e-16` |
| coherent charge × right-`M2` residual | `2.15e-16` |

Thus this is not a flat or commuting microscopic diamond. The two overlapping
histories differ by order one before coarse-graining. Nevertheless, all of
that path dependence is confined to the tube-left index. The fixed tube
expectation removes it while preserving all three scalar tube sectors and all
four matrix units of `M2_right`.

The construction also has the correct next coherence relation: although the
two-event words do not commute, the three-event completion obeys

```text
B1 B2 B1 = B2 B1 B2
```

to `3.55e-16`. Independent patches commute literally instead.

## The combined clock

Let `omega = exp(2 pi i/3)` be the incidence character and
`theta = exp(4 pi i/5)` the Fibonacci topological spin. The smallest
factorized conjugate clock has roots

```text
{ omega^s theta^t : s,t in {+1,-1} }.
```

They are four distinct conjugation-closed roots, have Hankel rank four, and
have exact period `lcm(3,5) = 15`. Both growth orders give the same phase
`omega^(g_y+h_y) theta^2`; the factorization residual is `6.50e-16` and the
two-history clock residual is `8.08e-16`.

This period-15 clock is new but should be interpreted modestly: it is the
product clock of the first compatible model, not yet an interacting clock.

## Exact coupling obstruction

The most informative result is analytic. Suppose the conserved charge is
kept coherently and charge `g` controls a unitary `L_g` on the tube-left index,
which the expectation subsequently erases. On an off-diagonal retained
observable one obtains

```text
|g><h| tensor I_left tensor A_right
    -> kappa(g,h) |g><h| tensor I_left tensor A_right,

kappa(g,h) = Tr(L_g^dagger L_h) / dim(H_left).
```

For unitaries, Hilbert--Schmidt Cauchy--Schwarz gives `|kappa| <= 1`. Equality
for every pair, required to retain the full coherent charge algebra without
attenuation, holds iff

```text
L_h = exp(i(phi_h-phi_g)) L_g.
```

Therefore charge dependence on the **erased left tube index can only be a
central phase**. Any noncentral charge-controlled left transport decoheres
the incidence clock. This is a theorem for this noiseless-subsystem
architecture, not a numerical feature of the selected diamond.

The controls see exactly this:

| Deliberately wrong model | Failure signal |
|---|---:|
| do not erase tube-left | path residual `1.272020` |
| put noncommuting event rotations on retained right | path residual `0.121916` |
| identify a `Z3` charge directly with Fibonacci `R` | period defect `1.175571` |
| proper but noncentral `Z3` action on erased left | charge-coherence modulus `0.500000` |
| central `Z3` character | charge-coherence modulus `1.000000` |

The direct `Z3 -> R` idea is additionally ill-defined as a group coupling:
the `Z3` identity `y=3` would be sent to `R^3`, not the identity. This is the
period-3 versus period-5/10 mismatch that the premortem caught before it was
built into the positive model.

## Verdict and narrowed next model

We now have an exact compatible toy layer:

```text
CST incidence conservation
    × coherent Z3 clock
    × Fibonacci recoupling on tube-left
    × protected (C^3 + M2) on tube-right.
```

It demonstrates that decorated CST growth and a genuine quantum retained
algebra can coexist through nontrivial overlapping events. It does **not**
yet derive Fibonacci data from CST, and it does **not** yet provide dynamical
backreaction: the passing model factorizes.

The next coupling search is now small. There are two honest possibilities:

1. central character phases coupling incidence charge to the tube event;
   these preserve the entire coherent algebra but can only change the clock;
2. a path-covariant action *inside the retained right algebra*; this can be
   noncentral, but its overlapping event words must themselves satisfy the
   diamond/Yang--Baxter relations.

Any proposal that makes charge control a noncentral operation on the erased
left index is ruled out already.

Reproduction:

```text
python working/cst_fibonacci_diamond.py
```

Machine-readable output is in `cst_fibonacci_diamond.json`.
