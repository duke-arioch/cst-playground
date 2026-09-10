# Structural frontier rigidity with state-dependent probabilities

## Result

The successor connectivity behind the preceding sixteen rigid rows is
structural. In the native unary/binary menu, any reachable state with at least
three maximal events beyond the fixed prepared boundary has all next-birth
options connected by spectator comparisons. Any pair needs at most three
comparisons. No numerical continuation weights enter this construction.

Consequently, **if a positive spectator-consistent extension exists**, its
next-birth distribution there is uniquely determined by the earlier
continuation table and normalization. Existence and the numerical distribution
remain separate, state-dependent questions.

An exact second boundary demonstrates the distinction. Altering two
fourth-level entries preserves its normalization and spectator equations,
admits a complete positive fifth-level extension, and changes two of the
later rigid distributions. Thus conditional rigidity does not select a
unique cosmological state or unique numerical growth law.

[Certificate](support_frontier_rigidity_structure_gate.json) and
[script](support_frontier_rigidity_structure_gate.py).

## Hypotheses and postponement lemma

Fix the prepared operation-marked boundary B. Let Y extend B and let M be
its maximal events outside B. The native operations consume one or two live
carrier versions, produce at least one live output at a fresh event, and
allow transport T on every live carrier. Disjoint births commute as complete
marked diagrams. The stated scalar spectator-odds contract is assumed.

For c in M, every output of c is still live: consuming it would produce a
descendant. Replaying all other births gives another legal state X=Y\c above
the same B. Its live interface replaces c's outputs by its original inputs.
This is a comparison of histories, not a new physical undo operation.

If alternatives a,b at Y consume no outputs owned by c, they remain enabled
at X with the same designated versions and restricted causal inputs. Their
primitive weight ratio is unchanged. Re-appending c gives

```text
Y = X_c,
Y_a = X_ca = X_ac,
Y_b = X_cb = X_bc
```

up to relabeling the new events. Thus the spectator equation connects them:

```text
H(Y_a)/H(Y_b) = H(X_a)/H(X_b).
```

The right-hand side belongs to the already supplied boundary-table level.
X_a and X_b are alternative histories; they need not be states previously
visited along the realized history ending at Y. This is a cross-context
condition and supplies no observer access to other histories.

## The structural three-comparison path

Take arbitrary enabled a,b. Choose input carrier u of a and input carrier v
of b. Let T_u,T_v transport those carriers. The path is

```text
a  --  T_u  --  T_v  --  b.
```

The union of the inputs of a and T_u touches at most two maximal events,
since u already belongs to a. If |M|>=3, some c is untouched, and the lemma
gives that edge. Two unary transports also touch at most two maximal events,
so a spectator supplies the middle edge. The last edge follows identically.
Repeated options can be omitted. Different edges may use different spectators.

This proves connectivity at arbitrary finite depth and frontier size under
the declared menu assumptions. More generally, input arity at most r>=2,
ubiquitous unary transport, and at least r+1 removable maxima give the same
sufficient path. No broader menu is adopted here.

The threshold cannot simply be omitted from this argument. With two maximal
owners, F can consume inputs at both; no maximal event remains untouched.
The script checks that countercontrol. It does not claim that every narrower
front lacks all other forms of rigidity. Nor does “three” refer to event
species, decoration-group order, or spatial dimension.

## Conditional uniqueness and its limits

If the numerical ratios are consistent around loops, write
H(Y_a)=f_a z with f_a>0 fixed by the earlier table. Normalization gives

```text
z = H(Y) / sum_a w(a) f_a,
p(a|Y) = w(a) f_a / sum_b w(b) f_b.
```

There is no new probability choice in that row once the earlier table is
fixed. That is the structural explanation of the preceding finite result;
the connectivity does not depend on equal weights or an optimizer.

Connectivity alone does not establish consistent loop ratios, agreement of
the amplitude required by different parents in the same ratio component,
or positivity of the complete extension. An unconstrained positive boundary
control produces 5,498 inconsistent directed ratio edges. It is not a valid
earlier central boundary, so it is not a counterexample to extension of valid
data. It only separates graph connectivity from numerical consistency.

## Exact numerical state dependence

Some fourth-level terminal entries appear in one normalization row and in
singleton spectator components. Exchanging positive mass between two of
them in the same unit-weight row leaves every earlier row and spectator
equation unchanged. The script keeps fixed spread controls, then traces
which such entries occur in comparisons between the rigid-row successors.

One targeted change is

```text
H_Ki: 1/23760 -> 1/19008,
H_F:  1/23760 -> 1/31680.
```

The increments are +1/95040 and -1/95040. All earlier levels remain unchanged;
all fourth-level rows and odds remain exact. At one later three-maximal-event
parent, a particular retention/fusion pair changes as follows:

| Option | Original boundary | Altered boundary |
|---|---:|---:|
| Ki | 1/282 | 5/1128 |
| F | 1/282 | 1/376 |

The sum stays 1/141 while the odds change from 1 to 5/3. These are two
different supplied boundary states, not a spectator violation within either
state. Two of the sixteen rigid rows change; their new probabilities are
again uniquely fixed once the altered boundary is supplied.

A complete positive fifth-level table for this altered boundary is stored
in the certificate. Every normalization row and spectator ratio is verified
over the rationals, and all native joins remain enabled. The probability
change therefore does not arise merely from an inconsistent partial
assignment. Neither fifth-level witness has an infinite connected-extension
certificate.

## Verification and next question

The constructive paths are tested on all sixteen original frontiers and on
reachable frontiers with 3, 4 and 6 maximal new events, with either one or two
carriers per maximal owner. The largest has twelve live carriers, 150 enabled
actions and 11,175 pairs. Every pair has the asserted path; replay checks
exact endpoints and preserved inputs on each distinct edge. The all-size
claim follows from the arity argument, not this census.

The certificate retains perturbations that leave the selected rigid rows
unchanged as well as the dependency-targeted perturbations that alter them.
Their finite success does not prove that every valid perturbation extends.
Only one altered boundary is claimed to have a complete verified fifth-level
extension. The original certificates are preserved and hashed.

The missing theorem is now more precise: do valid prior harmonic and
spectator conditions force ratio-loop consistency and shared-parent
normalization, or do these impose additional compatibility restrictions on
earlier data? This should be analyzed before extending the numerical horizon.
The current theorem does not imply that narrow-front data alone determine
every wider frontier, or that the resulting scalar selector is operationally
accessible to an internal observer.

## Premortem

| Check | Status | Finding |
|---|---|---|
| Analytical first | CLEAN | The three-edge path is independent of numerical state data. |
| Observable | CLEAN within scope | Full marked successor histories and preserved live versions define the comparison. |
| Assumptions | FLAG for broader adoption | Binary arity, unary transport, marked preparation and the scalar spectator contract are explicit. |
| Algorithm | CLEAN | Replay tests actual enabling; the second boundary has a full exact rational extension. |
| Size | CLEAN | The structural theorem is all-size; numerical state dependence is certified only at finite depth. |
| Alternative explanation | CLEAN | A second valid boundary changes the probabilities, excluding state selection as an interpretation. |
| Falsifier | CLEAN | Failed postponement, a missing unary bridge, inconsistent ratios or negative completion reject the relevant claim. |

The assumption flag limits promotion to broader physics; it does not prevent
the scoped theorem. No event type, decoration, register, physical clock or
geometry prediction is added. Run
`python working/support_frontier_rigidity_structure_gate.py` to reproduce.

## Follow-up

[The exact integrability audit](frontier_integrability_audit.md) answers the
two equality questions for the existing fifth-grade graph with grades zero
through three fixed: earlier odds imply every new ratio-loop identity, and
earlier normalization implies all sixteen rigid-core requirements agree.
The entire 872-dimensional positive fourth-grade boundary slice passes both
tests symbolically. Universal positive completion and all-depth propagation
remain open; the next finite test is strict residual-budget positivity.
