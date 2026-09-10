# Joint contact completion: correlated choices solve the triangle

## Result and decision

**The three-context contact problem has a positive joint completion from a
supplied marked boundary.** Every pair of incomparable singleton contexts
can have positive marginal Ki/F probability, together with all three separate
S continuations. The complete process is normalized and obeys the native
factor-disjoint order comparisons, including quantum maps and support zeros.

The construction works for arbitrary finite initial populations and all
subsequent finite history lengths. It is not a fitted table for three inputs.
However, it carries only a finite supply of pending contacts. Those contacts
are eventually resolved, and it then becomes the previous noninteracting
fission process. It does **not** generate continuing contact opportunities.

Thus two questions now have different answers:

| Question | Verdict |
| --- | --- |
| Can all three potential pair contacts coexist in a normalized covariant law? | Yes, with correlated pending choices |
| Can that law be composed with ordinary context growth and disjoint contacts? | Yes, at arbitrary finite population size |
| Does this derive contact choices from growth or replenish them? | No; they are supplied at the boundary |
| Can we just resample choices after every event or activate them at a new cut? | The tested recipes fail native order comparisons |
| Is this a sustained interacting geometry model? | No |

Retain the completion as an existence result and regression benchmark. Do not
expand its finite-depth census or tune its probability. The remaining task
is a **history-consistent source of fresh contact eligibility**, together with
its growth probabilities, not another normalization of this completed triangle.

## 1. What changes relative to the obstruction

The [previous obstruction](context_birth_reunion_and_contact_obstruction.md)
assumed that a contact AB has the same coefficient before and after a disjoint
S_C, while C resumes its original budget after contact. With all three pairs
positive, those assumptions use up the whole row on unary events and leave
no contact probability.

Here the contact alternatives are correlated. An S_C changes the conditional
distribution of the remaining pending choices, and hence the coefficient of
AB. The two complete history weights still agree. **Invariance of one
conditional event coefficient is stronger than equality of the two ordered
history weights.** The construction drops the former assumption, not the
native comparison requirement.

This is not a theorem about Bell causality, no-signalling, observer access,
or spacetime locality. A conditional probability update is not in itself a
physical signal. Whether this predictive dependence obeys additional
register-aware causal requirements remains a separate obligation.

## 2. A component with a pending matching

Use the [generative context candidate](generative_context_fission_model.md):
contexts of one or two live carriers, positive auxiliary budgets summing to
one, and the existing native charge and record maps. This is not a change
to the frozen exchange law.

At a supplied starting boundary choose a matching of some singleton contexts:
disjoint pairs, each with either equal or incomparable owners. Comparable
pairs cannot contact directly under these native signatures. Unmatched
contexts follow the old rule. A pending pair of budgets a,b has the menu

| Alternative | Scalar coefficient | Outcome |
| --- | --- | --- |
| S_A | (1-p)a | Ordinary paired context A; cancel this pending contact |
| S_B | (1-p)b | Ordinary paired context B; cancel this pending contact |
| Kc, if co-owned | p(a+b) | One ordinary paired context of budget a+b |
| Ki, if incomparable | (2/3)p(a+b) | One ordinary paired context of budget a+b |
| F, if incomparable | (1/3)p(a+b) | One ordinary singleton context of budget a+b |

For this construction 0<p<1 is a supplied constant. The p=0 case reduces to
the old process; no value is selected by consistency. The prior over
matchings is also supplied. A symmetric prior avoids choosing a preferred
name, but symmetry does not determine its probabilities in general.

Each pending edge disappears at the first use of either endpoint. If one
endpoint takes S, the other resumes its old singleton coefficient. All
other pending edges are untouched. After contact the new ordinary context
follows the existing generative instrument; a later internal Ki fissions
it. That fission **does not** automatically receive a fresh pending edge.

Cross Ki merges two input contexts; internal Ki fissions one context. This
context-dependent routing is explicitly supplied. The native charge map of
Ki is the same in both cases. Context membership changes are not a new
physical charge law. Every actual event and its old/new records are retained.

## 3. Why a fixed component is a complete process

The matching partitions the relevant population into disjoint blocks: pending
pairs and all remaining ordinary contexts. The total effect of a pending
block is (a+b)I, since S and Kc have identity effects and

```text
(2/3)E_Ki + (1/3)E_F = I.
```

An ordinary context has effect mI. Total effect is I for every input state,
including arbitrary entanglement with remote contexts and retained records.

Events in distinct blocks preserve the other's budgets, inputs, matching
status, scalar coefficients and native map. Inside a pending pair the only
positive disjoint comparison is S_A/S_B, whose scalar product is
(1-p)ab in both orders. Native contact consumes both inputs, so it has no
disjoint partner inside that block. Ordinary contexts retain the old T/T
and quantum-instrument comparisons.

Matching edges are deleted, never inserted or reassigned. No forbidden
contact on untouched input versions can therefore become positive after a
disjoint event. Separate S events are already positive before cancellation
because p<1. The old within-context support-zero argument covers the rest.
The context and matching updates also agree after each permitted swap.

These cases cover arbitrary finite populations, including simultaneous
contacts on disjoint pairs. Complete normalized finite rows define a process
of arbitrary history length without a terminal cap. A larger time-depth
enumeration is not the source of this conclusion.

## 4. Marginalizing the pending choices without making a physical record

Let z denote a pending matching and pi(z) a supplied probability distribution
at the initial boundary. Each component is already a complete consistent law.
Use the **same initial quantum density matrix** in every component. In
particular, this construction does not assume additional quantum correlations
between an independently realized matching register and that matrix.

For each observed structural history h, maintain the exact conditional
weights w_h(z). If a has component scalar coefficient k_z(a) and sends z to
z_a, define

```text
k(a | h) = sum_z w_h(z) k_z(a),
w_(h,a)(z') = sum_{z : z_a=z'} w_h(z) k_z(a) / k(a | h).
```

The physical context update for a is identical in every component supporting
it. The event's native quantum map is also identical: same input/output
charge map, positive-root filter, and record convention. In particular,
active Ki/F have the same effect profiles whether internal or cross-context.
Thus the quantum outcome factor cancels from this matching posterior for a
nonzero observed branch. A scalar update suffices under these assumptions.

For a whole history, write L_z(h) for its product of component scalar
coefficients and V_h for its common native quantum map. Then its CP map is

```text
Phi_h(rho) = [sum_z pi(z)L_z(h)] V_h rho V_h^dagger.
```

This is a positive mixture, not coherent addition of matching amplitudes.
There is no appended physical matching outcome. Nor does forgetting a
matching add a further dephasing channel here: supporting components use
the same V_h. If their physical maps or their initial quantum states differed,
this scalar-posterior argument would not suffice.

Normalization follows by summing normalized component instruments. Each
component assigns the same scalar history weight and updated matching to
the two native orders, or zero to both; summing preserves that equality and
the resulting posterior. Native fixed-phase maps agree as well. The physical
process is therefore defined directly on the marked history with conditional
matching weights as computational data, not a chosen physical pairing label.

This method reuses the project's established positive posterior
marginalization in [reconverging spectator extensions](reconvergence_spectator_extension.md).
Positive mixtures of consistent laws are not a new principle. The useful
application here is a joint contact completion with the active quantum
instrument and generative context updates, exposing exactly which previous
independence assumption was excessive.

## 5. The solved triangle

For three incomparable singleton contexts with equal budgets, assign prior
probability 1/3 to each of the one-edge matchings AB, AC, BC. No empty matching
is initially present. Take p=1/2 as an exact control, not a proposed constant.
The physical row has

```text
each S_i:   2/9,
each Ki_ij: 2/27,
each F_ij:  1/27.
```

All nine events are positive and the total operator effect is I. Conditional
on S_C, the pending AB matching has posterior probability 1/2. The AC and BC
components have both lost their edge; together they yield empty matching
probability 1/2. The subsequent Ki_AB coefficient is 1/9 rather than 2/27.
Consequently

```text
Ki_AB then S_C: (2/27)(1/3) = 2/81,
S_C then Ki_AB: (2/9)(1/9)  = 2/81.
```

The same positive Ki quantum map multiplies each scalar product. Direct
column tests also check F_AB/S_C and S_A/S_B, including retained records.

More generally, if the initial probability of AB is u and the other two
one-edge probabilities sum to 1-u, observing S_C has scalar coefficient
c[1-p(1-u)] and updates the AB weight to u/[1-p(1-u)]. The increased contact
coefficient exactly cancels the lower initial S_C coefficient in the square.
No special numerical p or equal-budget condition is needed.

The prior can instead put positive weight on every matching of any finite
eligible contact graph. Every eligible edge then has positive marginal
contact probability. On four or more inputs, distinct contacts can occur
on disjoint pairs. However, this does not mean every contact sequence is
positive: in each realized history, contacts consume edges of one compatible
initial matching. The correlated alternatives remain a real support restriction.

The verifier additionally uses the previous report's actual developed-leaf
cut, reached by a positive history from one seed with budgets 1/4,1/4,1/2.
At that cut the formerly defective Ki/spectator-S comparison is now 1/36
in both orders. This is a valid **continuation from that cut**, not a claimed
unchanged extension assigning probabilities to its earlier preparation.

## 6. Composition succeeds; replenishment does not follow

### A finite-contact theorem

Start with N singleton contexts and any finite prior over their matchings.
Each actual cross contact deletes one pending edge and no update creates an
edge. Thus at most floor(N/2) cross contacts can occur in the entire subsequent
history. New ordinary contexts may be born forever; they do not increase
that initial contact supply.

Conditioned on a component, a still-pending edge of budgets a,b has total
selection probability a+b at every event until it resolves. Remote growth
preserves this probability and its input owners. The probability that the
edge survives n global events is (1-a-b)^n. Every pending edge therefore
resolves almost surely, and a finite collection resolves in finite event
count almost surely. This reasoning does not assume independence of the
different edge-resolution times.

On the marginal process, all initially live singleton inputs are eventually
used almost surely as well: until first use, an input of budget m has its
own S coefficient at least (1-p)m. Once all have been used, no compatible
pending matching can retain an edge. The posterior is exactly empty, and
the physical row reduces to the original fission rule. Thus the finite
contact supply is not merely inaccessible in some hidden component; it
actually disappears from the predictive process.

This is a finite initial interaction layer followed by branching. It is not
a sustained interacting network, a dynamic geometry, or a QG model. This
limitation is proved rather than inferred from a long run without contacts.

### Countercontrol 1: fresh resampling is not posterior updating

After S_C in the triangle, suppose we forget the posterior and select the
only still-available nonempty matching AB with probability one. The reverse
Ki_AB/S_C history then has scalar mass 4/81 instead of 2/81. Both rows can
be normalized; the history comparison nevertheless fails.

The claim is about this explicit resampling rule, not every way of generating
new choices. It demonstrates that consistency of the mixture cannot be
retained by discarding its correlations at each step.

### Countercontrol 2: activating at a newly reached boundary

Before the third singleton exists, let A and B be ordinary singletons and
let C be an ordinary incomparable pair. All three context budgets are 1/3.
Suppose the old fission law runs until F_C produces the third singleton,
then the fresh symmetric triangle prior is activated. F_C and S_A consume
disjoint inputs. Their proposed scalar history weights are

```text
F_C then S_A: (1/9)(2/9) = 2/81,
S_A then F_C: (1/3)(1/9) = 1/27.
```

The native endpoints agree under birth relabeling and the physical F map is
unchanged. The mismatch is a true defect of this attempted activation, not
illegal inputs. The verifier constructs the native cut and both paths.

One cannot claim to have supplied a seed-to-contact growth law merely by
putting the previously problematic history into a prepared boundary. A
successful activation mechanism must also alter or explain the earlier
probabilities consistently. This is the same distinction emphasized in the
older prepared-cut gluing work, now checked on this candidate.

## 7. What this round contributes to the programme

The previous triangle failure was not a prohibition on having all three
potential contacts. Correlated choices give a concrete counterexample once
partner-local conditional rates are dropped. The original charge maps and
record discipline did not need changing. Joint probability structure mattered.

But it would be premature to identify the matching prior with a derived
cosmological state or claim that it solves the law/state question. It is
supplied boundary data specifying a mixture of restricted continuation laws.
It remains physically unselected and supplies only finite contacts.

The next work should address the **fresh-choice consistency problem** directly:
what data can a native event create that permits later contacts without
arbitrarily resetting choices involving untouched carriers? Its test must
cover the complete earlier/later history comparison, not only a normalized
conditional row. Two routes remain: a persistent interaction structure with
local updates, or a history-wide compatible family of contact priors. Neither
has been established here, and neither should be smuggled in as geometry.

Do not enlarge the matching census, tune p, or repeatedly repair isolated
triangle coefficients. The general finite-prior completion and its finite
contact bound settle those questions. Preserve this as a positive control
and carry the failed resampling/activation comparisons into the next
architectural construction. The result is useful but deliberately not sold
as continuing inter-context dynamics.

## 8. Audit and reproduction

[Verifier](support_joint_pending_contact.py) and
[exact output](support_joint_pending_contact.json).

Sixteen checks pass. There are 2,205 local fixtures and 106,294 native
order comparisons: 22,007 positive and 84,287 zero, including 1,362 positive
comparisons between two disjoint cross contacts. Expected rejection of the
two deliberately inconsistent update recipes is part of the passing audit.

The local audit covers all owner preorders on one through four live carriers,
every eligible deterministic pending matching, a positive nonuniform mixture
at each cut, and mixed cuts containing ordinary paired-context growth. The
developed-leaf witness adds a reachable boundary comparison. These finite
tests check the implementation of the block and mixture proof; they do not
prove the all-length claim by extrapolation. Direct fixed-positive-root
quantum controls check 2,187 columns and 72,171 nonzero entries. No independent
matching record is inserted or traced out.

The matching generator and posterior rule are new in this verifier. Native
append/menu/charge maps and the ordinary fission row are inherited. Native
column, charge and character checks are rerun. The preceding certificate
and its source hashes are verified; old results are not overwritten.

| Premortem check | Status | Reason |
| --- | --- | --- |
| Analytical first | CLEAN | Complete component and mixture identities precede any population simulation |
| Observable defined | CLEAN | Native contact histories and pending-contact capacity, not a geometric metric |
| Hidden assumptions | CLEAN | Starting cut, matching prior, p, common input state and routing are declared |
| Algorithm artifact | CLEAN | Conditional rates may change but complete native maps and posteriors obey swaps |
| Effect size | CLEAN | Exact positive contact weights, exact countercontrols and a finite-contact theorem |
| Simpler explanation | CLEAN | A finite supplied contact layer is not presented as autonomous interaction creation |
| Falsifiability | CLEAN | A failed native square, posterior identity or capacity premise rejects the scoped claim |

The premortem prevents the positive boundary continuation from being promoted
to a growing-universe law. The documentation skill keeps the composition
theorem and the replenishment failures separate. No parameter selection,
literature-novelty, Bell-causality, continuum, dimension, or QG claim is added.

Run without -O, with existing dependencies:

```powershell
& 'C:/Users/matth/AppData/Local/Programs/Python/Python311/python.exe' working/support_joint_pending_contact.py
```
