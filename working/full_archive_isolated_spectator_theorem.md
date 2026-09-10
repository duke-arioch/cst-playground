# Full archive: isolated spectator extension and its limit

## Result

The full-history existence theorem extends to any two **explicitly isolated**
sectors with strict full support, projective normalization, weighted centrality,
and unchanged local choice odds. Each sector keeps its entire unrestricted
T/S/Kc/Ki/F menu. There is no live-carrier cap or finite-archive assumption.

This is an elementary product-and-interleaving construction applied to the
previous theorem, not a new general probability theorem. Its relevance here
is that archive dependence is compatible with this specific locality contract.

The restriction to isolation is essential: cross-sector operations are absent
from the product graph. The native menu enables Ki and F even between carriers
in disconnected causal components. Therefore this result does **not** establish
Bell causality for the unrestricted connected growth graph. It also does not
make arbitrary global boundary mixtures spectator independent.

An explicit correlated-state counterexample has full support and centrality
but changes local odds after a spectator observation. For one exact numerical
instance, local split probability changes from 1/2 to 5/8, and split/transport
odds change from 1 to 5/3. Summing over the spectator outcomes restores the
original local marginal. This is conditional correlation, not a signalling
demonstration.

The [certificate](support_full_archive_isolated_spectator_gate.json) passes
16 diagnostics. It uses exact fractions, two scheduling families, and native
finite components; the infinite extension is proved below.

## Assumptions and contract

Let X and Y be full decorated causal states in two declared sectors, with
intrinsic local birth grades n and m. Each has a normalized, strictly positive
weighted central measure supplied by the
[full-archive extension theorem](full_archive_cylinder_extension_theorem.md).
Write its continuation function as H_A(X) or H_B(Y), including its local grade:

```text
H_A(X) = sum_a w_A(a) H_A(X_a),
H_B(Y) = sum_b w_B(b) H_B(Y_b),
H_A(source_A) = H_B(source_B) = 1.
```

Weights are the fixed positive primitive weights for each sector. The product
graph has only internal A or internal B births. No cross interaction is hidden
in a row normalizer. Sector identity is part of the declared preparation; this
does not derive a distinguished decomposition of an arbitrary unmarked causet.

The tested spectator contract is

```text
p(a in A | X,Y) / p(a' in A | X,Y)
    = p_A(a|X) / p_A(a'|X)
```

for any two enabled A actions. It compares local odds with the isolated A law,
and hence with every other Y using the same family. Absolute probabilities of
the next global birth being in A need not stay fixed. Neither those global
probabilities nor the sector scheduling word has been identified with an
internally accessible physical clock.

## Construction and proof

Choose any strictly positive function g(n,m) with

```text
g(0,0)=1,
g(n,m)=g(n+1,m)+g(n,m+1).
```

Define

```text
H_AB(X,Y) = g(n,m) H_A(X) H_B(Y).
```

Summing the successor terms separates into the A and B recursions and gives
H_AB exactly. Thus the forward transitions normalize, remain strictly positive,
and define one projective law. Explicitly,

```text
p(a in A | X,Y) = [g(n+1,m)/g(n,m)] p_A(a|X),
p(b in B | X,Y) = [g(n,m+1)/g(n,m)] p_B(b|Y).
```

The bracket cancels from each within-sector odds ratio. Around an A/B square,
both orders have probability

```text
[g(n+1,m+1)/g(n,m)] p_A(a|X) p_B(b|Y).
```

For a complete ordered history ending at (X,Y), its probability is its
primitive product weight times H_AB(X,Y), with the normalized source value
one. This proves weighted centrality on the product graph, including internal
refoliations inherited from the component measures. Every finite combined
cylinder has positive probability, because its component cylinders and its
specified interleaving all have positive probability.

The local grade n is recovered from the full component, rather than replaced
by the total grade n+m. The proof never identifies different archives that
share a live interface. It therefore does not reinstate the earlier anonymous
active-state assumption.

### Scheduling remains free

Two exact examples tested by the script are

```text
g_fixed(n,m) = (2/5)^n (3/5)^m,
g_beta(n,m)  = 12 (n+1)! (m+2)! / (n+m+4)!.
```

The second equals the integral of p^n(1-p)^m under the normalized density
12p(1-p)^2 on [0,1]. Its recurrence follows by inserting p+(1-p)=1.
The next-sector-A probabilities are respectively 2/5 and (n+2)/(n+m+5).
They agree initially and differ subsequently; both preserve local odds and
centrality. These choices are supplied states of the interleaving process.
No uniqueness or physical time parameter is selected by this contract.

## Centrality and full support alone do not force spectator independence

Use the same primitive graph and weights in two copies. Let nu be any
full-support central measure from the previous theorem and put
q=nu(first birth is S), so 0<q<1.

There are two elementary central boundary phases:

- delta_T: the infinite T chain; its first birth is T with probability one.
- delta_C: S, T_left, T_right, F, followed by an infinite T tail. The two
  orders of the arm transports each have probability 1/2, and the first
  birth is S with probability one.

These are measures on full decorated endpoints. The common cap forces all
tail events after the finite prefix. Both arm orders have the same primitive
weight, and no competing first-event type reaches that finite decorated
prefix. Thus the phases are central, although each alone has restricted
support. Define

```text
mu_0 = (nu + delta_T)/2,
mu_1 = (nu + delta_C)/2.
```

Both are central and have full support. Their source split probabilities are
q_0=q/2 and q_1=(q+1)/2. Form the correlated joint state

```text
M = 1/2 (mu_0 interleaved-product mu_0)
  + 1/2 (mu_1 interleaved-product mu_1),
```

using the SAME fixed interleaving probability in both terms. Linearity of
the centrality identities and positivity give a central full-support measure.
The hidden common mixture index correlates sector contents; it is a boundary
state choice, not an extra event or an accessible new register.

Before any B outcome, A's split probability conditional on an A birth is

```text
q_bar = (q_0+q_1)/2 = (2q+1)/4.
```

After B's first local birth is observed to be S, with A unchanged, it is

```text
q_after = (q_0^2+q_1^2)/(q_0+q_1),
q_after - q_bar = 1/[4(2q+1)] > 0.
```

Consequently local odds depend on Y. Taking q=1/2 gives q_bar=1/2 and
q_after=5/8. A base measure with q=1/2 is available: mix any initial
full-support nu with whichever of delta_T or delta_C moves its first split
probability to 1/2, keeping a positive coefficient on nu.

The contrast is with the product of the marginals,
[(mu_0+mu_1)/2] interleaved-product [(mu_0+mu_1)/2], whose A odds do not
change with B. The difference is joint boundary correlation. The construction
does not prove that all states satisfying spectator odds must factorize.

When B's S and T outcomes are both retained and summed, A's original marginal
is recovered exactly. No permitted remote intervention changing an accessible
A marginal has been exhibited here. The previous distinction between Bell
odds, local instruments and operational signalling remains in force.

## Why the unrestricted Bell question remains open

Take the native state with two disconnected source events and one live
carrier at each. Its enabled cross actions include Ki and F. A graph retaining
these actions is not the isolated product graph used in the proof.

If the internal transitions from the product construction are kept unchanged,
their row already sums to one. Positive cross terms cannot simply be added.
Joint normalization and all probability squares would have to be solved anew.
This arithmetic rejects that particular patch; it is not an impossibility
theorem for a different H on the connected graph.

Furthermore a Bell comparison after deleting outside events requires a
matched resource boundary. Deleting an event that consumed a carrier can
expose an earlier carrier version. Comparing those parents without accounting
for the consumption record would change the local preparation. Full archive
retention by itself does not define that comparison.

The next concrete gate is a **connected, resource-matched spectator square**:
keep a local choice's full causal input and carrier versions fixed, advance
an outside disjoint carrier, and allow all native future joins. For a proposed
positive H the comparison is

```text
H(X_a)/H(X_b) = H((X_c)_a)/H((X_c)_b),
```

where c preserves the inputs of a and b and the primitive a/b weight ratio
is identical in both contexts. Successor H values live on full decorated
archives. This is a necessary odds condition for this comparison, not a full
Bell axiom on its own. Recursion must include cross Ki and F successors.
An exact small witness or a compatible construction would be useful; a
passing disconnected tensor product cannot substitute for it.

Follow-up: [connected spectator extension](connected_spectator_extension_audit.md)
executes this comparison with all joins retained. An analytic two-layer
construction and exact rational extensions through four further births pass
the stated scalar conditions relative to a fixed prepared boundary. Infinite
connected extension and arbitrary-causet Bell locality remain open.

## Verification and premortem

Finite controls use the actual native menu and append functions, primitive
weights (1,1,1,1,1) in A and (2,3,5,7,11) in B, and a fixed terminal grade four
in each component. At each tested global cut the component boundaries stay
fixed. They are not a flat-terminal sequence whose local cutoff changes.

For each scheduling choice the joint ordered-history counts are
1,4,22,152,1336 through total grade four. The script checks 3,700 local odds
comparisons, 266 cross-sector squares and 128 internal squares per schedule,
along with exact rows, positive probabilities, endpoint agreement, telescoping
and earlier marginals. These are finite controls of the algebra. The analytic
theorem transfers the preceding infinite component existence result.

| Premortem check | Problem? | Finding |
|---|---|---|
| Analytical first | No | Product recursion and a correlated-mixture counterexample decide the scoped question. |
| Observable | No | Within-sector odds and conditional versus unconditioned marginals are explicitly distinct. |
| Assumptions | Yes for unrestricted adoption | Isolation excludes native cross Ki/F; the schedule and joint state are supplied. |
| Algorithm | No in the diagnostic | Exact fractions and fixed component boundaries avoid sampling or moving-horizon artifacts. |
| Size | No | The counterexample has an exact positive gap; no continuum scale is inferred. |
| Alternative explanation | No | Ordinary shared boundary correlation fully explains the failed odds contract. |
| Falsifier | No | A failed recursion, square, or odds identity would reject the claimed extension. |

The assumption flag limits the conclusion to the declared product graph.
It prevents promoting this control to a connected local law. The gate neither
selects a boundary state nor changes the programme's primitive operations.

Run `python working/support_full_archive_isolated_spectator_gate.py`.
Upstream module semantics and the analytic full-support extension are inherited;
the stored upstream certificate is checked and its provenance hashed. This
round is not a line-by-line reaudit of the entire programme.
