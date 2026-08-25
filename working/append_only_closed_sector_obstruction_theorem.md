# Closed-sector regional-operator theorem

## Purpose and verdict

The repeated regional-read failures are instances of one exact constrained-
system theorem.  On a closed append ledger, public coherence cannot be both
strictly regional and physical:

\[
\boxed{
\text{change one public cut}
\;\Longrightarrow\;
\text{leak from closure or change the complementary ledger.}
}
\]

For the canonical compensation rule, changing the complement requires naming
a compensator.  Different compensators define different physical operators
unless the purported regional operator was already diagonal in the public cut.

This is not a no-go for quantum theory on the closed ledger.  It says that its
off-diagonal observables are relational or collective rather than tensor-local
to one region.  The terminal alternating Hesse quotient is an explicit allowed
collective observable.

## Setup

Let \(K\) be a finite abelian group, written additively, and let \(m\geq3\).
The public record of an \(m\)-region cover is

\[
 s=(s_0,\ldots,s_{m-1})\in K^m.
\]

The closed public ledger and its Hilbert space are

\[
 W_m=\left\{s\in K^m:\sum_i s_i=0\right\},
 \qquad
 \mathcal H_0=\ell^2(W_m)\otimes\bigotimes_i\mathcal D_i,
\]

where the finite-dimensional \(\mathcal D_i\) contain any private diamond,
cycle, or outcome records.  Write \(P_0\) for the orthogonal projector from
the unconstrained tensor product onto \(\mathcal H_0\).

A raw operator \(E_i\) is *strictly regional* when it acts only on
\(\ell^2(K)_{s_i}\otimes\mathcal D_i\).  Its public matrix blocks are written

\[
 E_i(s'_i,s_i):\mathcal D_i\longrightarrow\mathcal D_i.
\]

The private fibers are included to make clear that the result is not an
artifact of suppressing the Hesse difference register.

## The theorem

### 1. Strict regional closure

A strictly regional operator preserves the closed space if and only if it is
block diagonal in the public cut:

\[
 E_i\mathcal H_0\subseteq\mathcal H_0
 \quad\Longleftrightarrow\quad
 E_i(s'_i,s_i)=0\quad\text{for all }s'_i\ne s_i.
\]

Equivalently, closure compression removes precisely its public off-diagonal
part:

\[
 P_0E_iP_0
 =\bigoplus_{s_i\in K}E_i(s_i,s_i)
 \quad\text{on }\mathcal H_0.
\]

Thus a private-fiber quantum operation may be regional, and a cut-controlled
operation may be regional, but coherent change of one public cut may not.

### 2. Canonical compensator dressing

For \(j\ne i\), define the closure-preserving dressing \(D_{i|j}(E)\) by

\[
 s_i:x\longmapsto x',
 \qquad
 s_j\longmapsto s_j-(x'-x),
\]

with every other public and private record unchanged.  Then

\[
 D_{i|j}(E)\mathcal H_0\subseteq\mathcal H_0.
\]

In the coordinate chart consisting of \(s_i\) and all public coordinates
except \(s_j\), the missing coordinate \(s_j\) is fixed by closure.  In that
chart

\[
 D_{i|j}(E)\cong E\otimes I.
\]

Consequently dressing preserves adjoints, positivity, complete positivity of
instruments, and the operator norm.  In particular, if \(0\leq E\leq I\),
then \(0\leq D_{i|j}(E)\leq I\).

### 3. Compensator rigidity

Let \(i,j,k\) be distinct.  The two canonical dressings agree exactly when
the raw regional operator is public-block-diagonal:

\[
 D_{i|j}(E)=D_{i|k}(E)
 \quad\Longleftrightarrow\quad
 E(s'_i,s_i)=0\text{ for }s'_i\ne s_i.
\]

Hence no genuinely public-off-diagonal regional effect has a canonical,
partner-independent one-compensator lift.

### 4. Covariance organizes but does not erase the marking

If \(U_\pi\) permutes identical region factors, then

\[
 U_\pi D_{i|j}(E)U_\pi^\dagger
 =D_{\pi(i)|\pi(j)}(E).
\]

The full marked family is therefore permutation covariant.  The unmarked
average

\[
 A_i(E)=\frac1{m-1}\sum_{j\ne i}D_{i|j}(E)
\]

is a positive contraction whenever \(E\) is, and the family \(A_i\) is
permutation covariant.  This constructs a legitimate *global* effect, not a
restored one-region tensor factor.

Neither commutativity nor noncommutativity of different \(A_i\) follows from
closure alone.  The translation-invariant projector \(|+\rangle\langle+|\)
gives commuting averages in the finite audit, whereas the joint Hesse effect
gives a nonzero commutator.  Measurement backreaction is therefore a property
of the chosen effect, not part of the universal obstruction.

### 5. General relational-support corollary

The same conclusion does not depend on canonical dressing.  For any operator
\(O\) on \(\mathcal H_0\), a nonzero matrix element with

\[
 s'_i-s_i=\delta
\]

necessarily has

\[
 \sum_{r\ne i}(s'_r-s_r)=-\delta.
\]

Every physical public-off-diagonal operator therefore changes at least two
sides of the cover, or a coherent superposition of such changes.  The physical
algebra does not factor into full independent public matrix algebras for the
regions.  Its public coherence is intrinsically relational.

## Proof

Choose a closed basis state with public value \(s_i=x\).  If a raw regional
matrix block sends \(x\) to \(x'\ne x\), every other public coordinate is
unchanged, so the new total boundary is \(x'-x\ne0\).  The resulting component
is orthogonal to the closed sector.  Conversely, a block-diagonal operation
does not change the total boundary.  This proves part 1.

For part 2, the compensator changes by the negative of the regional increment,
so the total remains zero.  Deleting coordinate \(s_j\) gives a bijection

\[
 W_m\cong K^{m-1};
\]

closure uniquely reconstructs the deleted coordinate.  In this chart the
dressing acts as \(E\) on \(s_i\otimes\mathcal D_i\) and as the identity on
all remaining coordinates.  Unitary equivalence proves the operator claims.

For part 3, suppose \(E(s'_i,s_i)\ne0\) for some \(s'_i\ne s_i\), and apply
both dressings to a compatible closed basis state and private-fiber vector.
The first output changes coordinates \((i,j)\); the second changes
\((i,k)\).  They are distinct orthogonal public basis states.  Thus the
operators differ.  If all off-diagonal blocks vanish, the compensating
increment is zero and every dressing is identical.

Part 4 follows by transporting the named source and compensator under the
permutation.  Positivity of the average follows from convexity.  Finally, part
5 is obtained by subtracting the closure equations for the input and output
public records.

## Collective quotient observables

The theorem leaves the entire closed-sector operator algebra available.  A
particularly natural physical read is a symmetry-compatible quotient

\[
 q:W_m\longrightarrow Q
\]

followed by an effect or instrument on \(\ell^2(Q)\).  Such an observable is
collective by construction: it reads a relation among regional records rather
than attempting to alter one public cut independently.

For the current \(m=3\), \(K=\mathbb F_3^2\) model, closure implies

\[
 q=s_0-s_1=s_1-s_2=s_2-s_0.
\]

Even permutations leave this quotient unchanged and odd permutations send
\(q\mapsto-q\).  The Hesse parity intertwiner therefore defines a positive,
unlabelled terminal effect.  Its previously measured residuals remain

\[
 \epsilon_{S_3}=2.48\times10^{-17},
 \qquad
 \epsilon_{\rm chart}=0.
\]

This is an existence result, not a uniqueness theorem for the quotient or its
instrument.

## Finite audit

The companion machine gate exhausts

- \(K=\mathbb Z_2,\mathbb Z_3,\mathbb Z_4,\mathbb Z_2^2,\mathbb F_3^2\);
- \(m=3,4,5\); and
- every region permutation in each case.

All 15 cases pass.  For every group and cover size,

\[
 \Pr(\text{undressed transition preserves closure})=\frac1{|K|},
\]

\[
 \Pr(\text{dressed transition preserves closure})=1,
 \qquad
 \Pr(D_{i|j}=D_{i|k}\text{ on a transition})=\frac1{|K|}.
\]

For \(\mathbb F_3^2\) at \(m=5\), the script checks 6,561 closed states,
59,049 public transitions, and 7,085,880 covariance identities with no
failure.  Full positive matrices for \(m=3\) confirm that every dressed
uniform projector and its average has spectrum in \([0,1]\), while distinct
partner dressings have operator-norm gap 1.

The enumeration is regression evidence; the proof above establishes the
general finite result.

## Interpretation for the append-only model

The outcome is a precise three-way choice:

1. **Raw regional coherence:** changes one public cut and leaves the physical
   closed sector.
2. **Dressed regional coherence:** remains physical but includes complementary
   support—a named route, an averaged route, or some other relational routing
   structure.
3. **Collective read:** acts directly on a closed relational or quotient
   variable and never pretends to be one-region-local.

This is the finite-ledger analogue of Gauss-law dressing in gauge theory.  The
abstract mathematics is not itself novel; what is new in this program is that
the public incidence/append ledger supplies the constraint, and the tested
Hesse observable lands naturally on the collective side of the theorem.

It also explains the earlier sequence of failures.  Repeated Hesse-driven
births attempted to treat a relational closed-sector observable as a regional
force.  Bell-spectator, sharpness, gluing, or ordering defects were different
manifestations of the missing complementary support.

## Scope and nonclaims

The theorem does **not** claim that

- every global effect is a quotient effect;
- symmetric averages must fail or must be noncommuting;
- terminal Hesse is uniquely selected;
- the finite group or the closure law follows from bare CST;
- the growth measure, manifoldlike phase, or Einstein dynamics has been
  derived; or
- escaping the Srivastava--Surya hypotheses guarantees a viable quantum
  dynamics.

It does establish that any future proposal for regional quantum backreaction
must expose its compensating relational support.  Calling that support a
spectator or suppressing it from the state space cannot make the operation
local.

