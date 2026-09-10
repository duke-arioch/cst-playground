# Fresh-record acquisition and the growth-update boundary

## Verdict

The native process can acquire the new cycle record. The two simple
parameter-substitution methods tested here do **not** consistently turn it
into a new growth controller on the existing open domain.

- Replacing the parameter only on readable branches breaks normalization.
- Normalizing that entire row makes unreadable branches depend on the record.
- Holding outside probabilities fixed and redistributing only the readable
  part restores normalization, but breaks independent-birth consistency.

All **15/15 audit checks pass**, meaning these conclusions and their controls
are reproduced. This is **not a successful fresh-record growth law**. The
[fixed-record construction](located_record_open_growth_assembly.md) remains
valid. No modification of it is adopted, no prediction ID is added, and no
general impossibility theorem for evolving records is claimed.

## 1. The record is genuinely new and natively supported

Start with the existing base `B`, maximum `s`, and two subsequent arms `u,v`
above `B`. Condition on the old record's zero sector, with benchmark parameter
`p=1/3`. Consider the legal branch appending `w` above both arms and publishing
the new loop at `w` through a declared sharp-copy instrument.

Its actual four-edge loop is

```text
ell = a_su - a_sv + a_uw - a_vw in F3^2.
```

This is vertex-gauge invariant. The cap adds two edge factors and one cycle
direction. The nine projector outcomes sum to identity; all outcomes are
retained in a fresh pointer `U` at `w`. Earlier records are not overwritten.
The trigger is supplied for this test, not forced at every closure.

For each of the 81 earlier arm-edge assignments, the 81 cap-edge assignments
give nine assignments per record value. Thus Haar cap preparation gives a
uniform new record even with a non-Haar earlier arm state. The explicit
complex-state copy has norm residual zero and uniformity residual `2.082e-16`.
Given the two-arm parent and old zero sector, the joint mass of this geometry
branch and each new record is `1/81`.

Publication without a parameter update is compatible with an outside birth:
the two orders give the same mass `8/2187` per record in the tested baseline
square. The loop projector uses none of the outside birth's new edge; its
native read is the same under the named-edge identification. Hence the
problem below is not a failed read, erased outcome or conservation defect.

We test the nonzero `U` branch as a proposed switch from `p=1/3` to `p'=2/3`,
reusing the previous benchmark parameter pair. Choosing this response is an
explicit ansatz. The retained nine-valued record prevents discrepancies in
one outcome from being hidden by averaging over different outcomes.

## 2. Readable and unreadable geometry branches

The open domain remains the original `B+P`. An ideal `J` in the future order
can use `U` only when it contains `w`. Write `A` for this readable class and
`O` for its complement. All originally allowed outcomes remain in the menu.

We impose the specific diagnostic contract: a branch in `O` keeps its old
probability independently of `U`. This is a new-record blindness condition,
not a claim that every absolute probability depends only on its precursor.
The previous benchmark already has parent-size dependence. Here the question
is whether a physically inaccessible **new record** enters the coefficient.

The tests below assess this contract together with normalization and the
previous independent-birth requirement. Different locality or joint-process
semantics require a separately stated test; they are not ruled out here.

## 3. Direct substitution fails before any large calculation

Let `K_p(P,J)` be the established scalar benchmark. The direct splice is

```text
K_raw(P,J) = K_p'(P,J)  if w is in J,
             K_p(P,J)  otherwise.
```

Immediately after `w` is born, the future order is `P=(0,0,3)`. Its unique
maximum is `w`, and only the full ideal contains it. That branch changes
from `p` to `p'`; the other branches retain total mass `1-p`. The row sum is

```text
1-p+p' = 4/3.
```

Dividing the whole row by `4/3` changes the base-only branch, which cannot
read `U`, from `8/27` to `2/9`. This installs the new record into an outside
branch through the normalizer. It fails the specified blindness contract.

An elementary budget observation follows: with only one readable outcome,
normalization and fixed outside probabilities leave no freedom to alter
that outcome's geometry probability. This does not exclude a different
conditional internal operation, phase, or later multi-option response.

## 4. A restricted normalization repair, tested rather than adopted

To avoid the unreadable-record dependence, hold the entire old probability
mass of readable outcomes fixed. Define

```text
A_p(P) = sum_(J containing w) K_p(P,J),

K_budget(P,J) = K_p(P,J)                         for J in O,
                A_p(P) K_p'(P,J) / A_p'(P)      for J in A.
```

Every row normalizes and every outside branch is unchanged. In the subset
representation of percolation,

```text
A_p(P) = 1 - (1-p)^f,
f = number of current events in the inclusive future of w.
```

The selected subset must hit this inclusive future for its downward closure
to contain `w`. The formula holds regardless of outside events and is checked
through the finite extension census. This construction preserves a specified
probability budget; it is not derived from conservation.

## 5. The mixed independent square rejects the repair

Again start immediately after the publisher, with `P=(0,0,3)`.
Take two independent births:

- `x` has precursor `B` and cannot read `U`;
- `y` has precursor `B+P` and can read `U`, but does not include `x`.

Both orders produce exactly the same named causet after swapping the two
newborn labels. Each adds the same two native tree edges, `sx` and `wy`.
The final source, published record and geometry are the same objects in the
comparison. Both histories are later than the publication in the enumeration;
no claim of backwards record availability is needed to obtain the failure.

Immediately after `w`, the readable menu is a singleton, so the repaired
probability for `y` is still `p`. If `x` comes first, there are two readable
outcomes: continue above `w` alone, or join `w` and `x`. The repair redistributes
their mass. For the outcome omitting `x`, its new probability is `p(1-p')`.
Consequently

```text
Pr(x then y) = (1-p)^3 p(1-p') = 8/243,
Pr(y then x) = p(1-p)^4        = 16/243.
```

The ratio is exactly

```text
(1-p')/(1-p).
```

For interior parameters, this square passes only if `p'=p`. This proves the
obstruction for this budget-splice family analytically, not by a parameter
scan. Sixteen rational parameter-pair controls corroborate the formula.
Different branch phases cannot repair unequal probabilities for the same
retained outcome. The native Haar edge factors agree and do not explain the
defect.

## 6. Census and what it localizes

From the published parent, enumerate every permitted continuation through
five future events. The diagnostic checks 45 parents, 507 branches and 338
independent-birth squares:

| Diagnostic | Result |
|---|---:|
| Direct-splice non-normalized rows | 45 |
| Budget-splice non-normalized rows | 0 |
| Budget-splice changed outside probabilities | 0 |
| Budget-splice failed mixed squares | 124 |
| Failed squares with both births inside | 0 |
| Failed squares with both births outside | 0 |
| Failed squares when `p'=p` | 0 |

Thus the mismatch is at the boundary between updated and unchanged growth,
not inside the isolated updated class. Every individual normalized row is a
valid conditional probability instrument, but those rows do not form the
required refoliation-consistent process on this open domain.

## 7. Programme interpretation and stopping rule

This is an instance of the already established
[D48 normalization/path-consistency obstruction](global_holonomy_amplitude_doob_boundary_theorem.md),
now exposed in a native fresh-publication interface. It should not be counted
as a new fundamental no-go or used to invalidate the successful fixed-record
assembly. Two compatible scalar laws cannot simply be spliced along a newly
published record's causal future by this recipe.

Do not keep tuning `p'` in this family: the mixed-square formula has already
answered that question. Nor should we silently make `w` the new universal
base and forbid every outside birth. That would remove the witness by
changing the support, not solve the stated open-domain problem.

The genuinely open task is a joint process for growth and evolving records,
including the interface between regions that have and have not received the
new information. It must solve normalization and the mixed squares together.
D48 identifies a positive harmonic endpoint-ratio condition for positive
deformations on a common transition graph; applying that machinery to a
joint record/geometry graph would require explicitly constructing that graph
and its state/read transitions. A terminal payoff or another scalar tilt
must not be called a derived autonomous repair.

No such new joint law is installed here. The useful conclusion is that the
read mechanism works, whereas the proposed change of controller is not an
automatic consequence of that read. The next decision concerns the joint
process architecture, not another benchmark parameter choice.

## Premortem and reproduction

The premortem skill stopped the direct substitution after its analytic
normalization failure. The subsequent budget splice was run only as an
explicitly limited diagnostic and is now also rejected. The documentation
skill keeps that audit status distinct from a successful dynamics gate.

| Check | Status | Finding |
|---|---|---|
| Analytic first | CLEAN | The first row and mixed square determine the proposed ansatzes |
| Observable | CLEAN | Same native endpoint, same retained outcome and gauge-invariant fresh read |
| Added assumptions | FLAG for promotion | The substitution and budget policy are proposed law data, not consequences of publication |
| Ordering diagnostic | FAIL for budget splice | Mixed histories have unequal weights |
| Scale diagnostic | Exact | Factor-two discrepancy, not sampling error |
| Simplest explanation | Identified | Incompatible conditional normalizers, as in D48 |
| Falsifier | Executed | The required mixed-square equality fails |

Run `python working/support_fresh_record_growth_update_audit.py`.
[Machine certificate](support_fresh_record_growth_update_audit.json).
The previous fixed-record certificate is checked and hashed; upstream
simulations are not all rerun. The new four-edge read is explicitly checked
on all 6,561 native assignments and a non-Haar complex input.

The subsequent [joint feasibility test](joint_record_geometry_feasibility.md)
finds a finite positive feedback kernel satisfying normalization, unchanged
outside probabilities and mixed-order consistency simultaneously. It fails
the retained-record Bell spectator condition instead. An explicit induction
shows that those three requirements force trivial feedback within the stated
positive diagonal geometry-kernel class. Thus the splice failure above was
not a general failure of joint normalization. No replacement law is adopted.
