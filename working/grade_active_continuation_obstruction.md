# Birth grade does not repair anonymous-active continuation weights

## Result and precise scope

There is an analytic obstruction, stronger than the preceding stationary
one. **Arbitrary birth-grade dependence is insufficient** for a strictly
positive continuation family that depends only on the anonymous live
ownership pattern, with the unrestricted T/S/K/F menu and fixed positive
operation-type weights.

The [script](support_grade_active_continuation_gate.py) passes **12 diagnostics**
checking the finite ingredients, including rejection controls. These checks
are not a formal verification of an infinite theorem. The all-depth argument
is supplied below, using a finite-variance identity and an explicit family
of split/transport/fusion excursions.

This does not exclude genealogy-dependent, archive-dependent or
quantum-state-dependent laws, different primitive weights, zero-support
restrictions, or a different occurrence formalism. It is not a no-go for
decorated growth or quantum gravity. It rejects a specific information-poor
continuation ansatz.

## Assumptions being tested

Start with one regular live carrier and allow the existing uncapped menu:
transport T, split S, co-located retention Kc, incomparable retention Ki, and
incomparable compact fusion F. Each birth outputs at most two carriers.
Fixed weights w(a) are strictly positive by operation type; write tau for T,
sigma for S, kappa_c for Kc, and phi_F for F.

An anonymous active pattern x records:

- which live carriers are co-located;
- causal comparability between their owners;
- their common regular carrier type;
- no carrier genealogy, archived edges, birth ages, or quantum density state.

Carrier permutations act as relabelings, not physical distinctions. The
actual script preserves identities during operations; only this proposed
continuation function forgets them. A return to a one-carrier pattern is
therefore not an identity of physical states.

Suppose finite, strictly positive numbers H_n(x) exist at all reachable grades
and obey

```text
H_n(x) = sum_a w(a) H_(n+1)(x_a) = (L H_(n+1))(x).
```

The proposed transition probability is w(a)H_(n+1)(x_a)/H_n(x). No separable
form, fixed eigenvector or fixed eigenvalue is assumed. The dependence on n
may be arbitrary. It is the structural birth grade, not physical time.

The typed menu and weights descend to the anonymous active pattern: prior
archive details do not affect enabling in this particular menu. L includes
the multiplicity of distinct enabled operations, even when they share an
anonymous successor pattern.

## Step 1: an existing birth preserves every active pattern

Every occupied owner has one or two live carriers: this is true initially
and every birth creates at most two outputs at a fresh owner. Choose a
maximal occupied owner. If it holds one carrier, transport it. If it holds
two, retain both together using Kc.

In each case the new owner has exactly the old owner's relations to every
other occupied owner. The active pattern and live identities are unchanged,
although a real birth and a real archived edge have been added.

Set delta=min(tau,kappa_c)>0. On functions of anonymous active patterns,

```text
L = delta I + B,     B >= 0.
```

This is an algebraic subtraction of part of an already enabled self-pattern
transition. It does not introduce a new idle event or a physical coin flip.
When the chosen operation has weight larger than delta, its remaining weight
is included in B.

## Step 2: cut consistency bounds how fast H_n can decrease

Fix a reachable pattern x at grade n. For any length m, expand

```text
H_n = (delta I + B)^m H_(n+m).
```

All terms are nonnegative. Dividing their values at x by H_n(x) defines a
probability distribution on auxiliary binary words: each letter chooses
delta I or B. Since I commutes with B, words with the same letter counts
have the same weight. The binary distribution is exchangeable.

Cut consistency makes its first and second identity-letter probabilities
independent of how far the expansion is extended:

```text
p  = delta H_(n+1)(x) / H_n(x),
p2 = delta^2 H_(n+2)(x) / H_n(x).
```

Let X_i indicate an identity letter. Direct expansion of the variance gives

```text
Var[(X_1+...+X_m)/m]
  = p(1-p)/m + (m-1)(p2-p^2)/m >= 0.
```

Because the SAME p,p2 admit extensions to arbitrarily large m, p2>=p^2.
Consequently

```text
H_(n+1)(x)^2 <= H_n(x) H_(n+2)(x).
```

This step needs arbitrary extension with fixed earlier marginals. A finite
exchangeable distribution can have negative covariance: the uniform pair
IB/BI has p=1/2 and p2=0. The script includes that counterexample to prevent
inferring the infinite statement from finite exchangeability alone.

For the one-carrier pattern o, define R=H_0(o)/H_1(o), which is finite and
positive. The displayed inequality says H_n(o)/H_(n+1)(o) is nonincreasing.
The self-pattern transport makes o reachable at every grade. Hence

```text
H_k(o) >= H_0(o) / R^k     for every k >= 0.
```

Arbitrary grade dependence cannot make this sequence decay faster than every
exponential while retaining the assumed cut consistency and positivity.

## Step 3: grow, dwell, and return

For any N, construct a prescribed excursion:

1. Split N-1 times to obtain N carriers.
2. Transport each of the N carriers to a fresh event. These N new owners are
   pairwise incomparable, even if the earlier owners were comparable.
3. Perform m arbitrary single-carrier transports. At each step there are N
   choices, each preserving the antichain active pattern, with weight tau.
4. Fuse incomparable pairs N-1 times, returning to one live carrier.

Repeated fusion preserves incomparability with the remaining owners. Without
the dwell, the excursion has length ell_N=3N-2 and weight

```text
W_N = sigma^(N-1) tau^N phi_F^(N-1) > 0.
```

All N^m dwell schedules are included in the nonnegative continuation sum.
The final physical archives and genealogy differ from the initial state,
but the proposed H sees the same one-carrier pattern o. Therefore

```text
H_0(o) >= W_N (N tau)^m H_(ell_N+m)(o)
        >= W_N (N tau)^m H_0(o) / R^(ell_N+m).
```

Cancel H_0(o)>0:

```text
1 >= [W_N / R^ell_N] (N tau / R)^m.
```

If N tau>R, the right side exceeds one for sufficiently large finite m.
Since N is unrestricted and R is finite, such an N exists. This contradicts
the assumed positive all-depth family H_n.

This closes the argument without fitting a horizon limit or assuming a
stationary eigenfunction. Full Bell causality is not needed for the
contradiction; the continuation ansatz already fails its normalization and
cut-consistency requirements under the stated quotient assumptions.

## What the machine checks establish

The finite checks reuse the actual uncapped menu and step implementation:

- 293 ordered-history contexts through four births confirm the owner-block
  bound, the selected T/Kc self-pattern birth, preserved live names, and
  unchanged two-step continuation counts.
- Uniform and nonuniform positive weights test the binomial decomposition,
  exchangeable auxiliary words and exact frequency-variance identity at
  lengths two through four.
- Excursions for N=1 through 8 reach the antichain, verify all N self-pattern
  transports, and return to the one-carrier anonymous pattern.
- The return controls explicitly show changed genealogy and a larger archive
  whenever N>1. No physical reset is claimed.
- Exact rational amplification controls reject hypothetical initial ratios
  R=2,3,5,10 using N=R+1 and sufficiently long finite dwell periods. These
  are examples of the final inequality, not measured ratios of an existing H.

The script's active signature is not a general canonicalizer under arbitrary
multi-carrier permutations. It suffices for the tested unchanged-token moves
and one-token returns. The analytic quotient in the proof is explicitly
anonymous and permutation invariant.

## Why this does not contradict the earlier positive control

The [two-carrier control](cut_spectator_continuation_audit.md) has an exact
positive eigenvector and cut-consistent probabilities because it forbids
excursions to arbitrarily large N. Its cap is essential to avoiding this
argument. The earlier flat-terminal uncapped constructions evade the
all-depth reasoning only because their earlier marginals change with the
horizon; they do not supply one extendible H_n family.

The present proof does not say that all memoryless descriptions fail. It
requires fixed positive type weights, this uncapped split/transport/retention/
fusion menu, strict positivity at all reachable states, and the anonymous
active-pattern continuation ansatz. In particular:

- Removing or suppressing fusion can remove the return path.
- Changing weights with configuration can remove uniform dwell amplification.
- Zero probabilities or a capacity restriction can remove required paths.
- Retaining genealogy, archive information or a quantum state can distinguish
  the final one-carrier interface from the initial one.

These are changes of assumptions, not certified solutions. The proof does
not determine which change is physically appropriate.

## Premortem and next step

| Check, in order | Status | Note |
|---|---|---|
| 1. Analytic first | CLEAN | The contradiction follows from variance and explicit excursion inequalities. |
| 2. Observable | CLEAN | Exact continuation identities and cut marginals are the target; no geometric observable is inferred. |
| 3. Assumptions | CLEAN for the scoped result | Anonymity, fixed positive weights, full support and unbounded capacity are stated explicitly. |
| 4. Algorithm artifact | CLEAN | Finite counts verify ingredients; the conclusion does not extrapolate a simulation. |
| 5. Scale | CLEAN | N and dwell length supply an all-depth contradiction, not a small numerical residual. |
| 6. Alternative explanation | CLEAN | Forgetting return-distinguishing information is part of this ansatz, not a physical erasure process. |
| 7. Falsifier | CLEAN | A failed self-pattern lemma, cut-independent variance bound or return construction would break the argument. |

All seven are clean for the stated claim. The result blocks another grade-only
fit on the same anonymous-active quotient. It does not justify inventing a
new clock, source state or conservation rule.

The next useful step is an information audit: which already retained lineage
or archive distinctions separate these excursions, and which of them can be
delivered to a later event under the existing access rules? Do that before
postulating a new memory register or claiming that history dependence repairs
the occurrence law. Breaking this obstruction is necessary for that route,
not sufficient for a normalized local dynamics.

## Reproduction

Run `python working/support_grade_active_continuation_gate.py`.
[Certificate](support_grade_active_continuation_gate.json).
The script uses integer/rational arithmetic and checks/hashes upstream
sources. No occurrence law, new memory, live cap, clock, cosmological state
or geometry prediction is adopted.

Follow-up: [return-memory access](return_memory_access_audit.md) checks
same-grade zero/one/two-cycle histories. Global archive distinctions survive,
but all nine supplied late-interface channels coincide. Bookkeeping genealogy
is not an encoded record; retained pairs and old pointers provide positive
controls only under their explicit output/access contracts.
