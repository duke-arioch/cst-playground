# Provisional marked-core quantum growth framework

## Purpose and status

This freezes the smallest architecture supported by the completed gates.  It is
not yet a complete quantum-gravity model.  Its purpose is to separate three
questions that were becoming entangled:

1. what information a decorated causal-set transition may read;
2. what quantum operation that read core carries; and
3. how frequently different core types occur.

The first two are now constrained substantially.  The third is not selected by
Bell causality alone.

## 1. Decorated growth state

A finite state is

\[
X=(C,\phi,q,\mathcal A),
\]

where:

- \(C\) is a finite causal set;
- \(\phi\in C^1(H(C);G)\) decorates the Hasse links, provisionally with
  \(G=\mathbb Z_3^2\);
- \(q=B_C\phi\) is the public vertex-incidence register; and
- \(\mathcal A\) contains durable outcome or archive records already created.

Legal local changes of the decoration are edge changes.  On their endpoint
registers these induce the same-sign incidence flow.  Hidden cycle information
lies in \(\ker B_C\); conserved public superselection reads are characters of
the appropriate cokernel.  This is why a naive sum of vertex charges is not the
fundamental conservation law.

## 2. Marked read core

For an allowed one-element extension \(e:X\to X'\), its **marked read core**
\(R_X(e)\) is the smallest marked induced subcauset, together with its boundary
register, on which the transition rule depends.

The boundary register includes flux through links cut when the core is
restricted from the ambient causet.  Consequently:

- genuinely neutral external data is a spectator and tensors with the identity;
- nonneutral external cycle flow becomes readable cut-boundary data; and
- changing a boundary chart transports the local operator rather than changing
  the physical transition.

Two occurrences have the same read type when their marked cores and boundary
registers are isomorphic.  Write this class as \(r(e)=[R_X(e)]\).

## 3. Core instrument

Each read type \(r\) is assigned a normalized completely positive instrument
\(\mathcal I_r=\{\mathcal I_{r,a}\}_a\).  An occurrence embeds or chart-transports
that instrument into the ambient history space.  In the tested theta cores,
these are the marked Hesse instruments: the pair core retains visibility
\(1/\sqrt2\) and Bargmann phase \(\pi/3\).

The assignment must satisfy the following axioms.

### A1. Unlabeled covariance

Causal-set isomorphisms transport marked occurrences and their instruments.
Individual marked effects need not be invariant; an automorphism may permute
the marked family.

### A2. Incidence-sector preservation

Core operations respect the public incidence sectors.  Cycle coherence may be
acted on inside a sector, but a local instrument may not silently violate the
incidence constraint.

### A3. Register-aware locality

An unread neutral spectator extends every local effect by the same identity.
Data appearing as cut-boundary flux is part of the read core and must be handled
by chart transport.

### A4. Complete positivity and normalization

Every local outcome map is CP and the sum over the core's outcomes is a channel
(or, equivalently for effects, has a positive complement).

### A5. Durable records

Once an outcome is made public, later growth may append or consistently coarse
grain it but may not depend on an inaccessible rewriting of its past value.

### A6. Overlap sewing

When two growth sequences describe the same labeled-independent extension and
their marked cores overlap, the composed instruments agree after the prescribed
boundary chart transports.  This is the principal unproved arbitrary-causet
axiom.

### A7. Register-aware ratio Bell causality

For two competing occurrences whose read cores are unchanged by adding a
disjoint unread spectator, the ratio of their raw scalar occurrence intensities
is unchanged.

### A8. Stochastic consistency

The total conditional weight from every finite parent is finite and can be
normalized.  A continuum limit would require a further nonexplosion and scaling
condition; none is presently claimed.

## 4. Scalar rate normal-form theorem

Fix the normalized operator instrument \(\mathcal I_r\) for every read type.
Let \(a_e(X)>0\) be the remaining raw scalar intensity of occurrence \(e\) in
parent \(X\).  Assume the spectator-comparison web is connected and that its
Bell comparison rectangles generate its cycle space.  (A complete parent-by-read
table is the simplest sufficient case.)

Then register-aware ratio Bell causality holds if and only if

\[
\boxed{a_e(X)=g(X)f(r(e))}
\]

for a positive parent gauge \(g\) and positive read-type couplings \(f\).

### Proof

Choose a reference occurrence and transport log-rate differences along the
comparison web.  Bell causality makes every generating rectangle have zero
alternating sum.  Because these rectangles generate the cycle space, the
transport is path independent.  The resulting vertex potentials are a parent
potential \(u_X\) and a read-type potential \(v_r\), hence
\(\log a_e(X)=u_X+v_{r(e)}\).  Exponentiation gives the factorization.
Conversely, the factor \(g(X)\) cancels from every within-parent ratio, so the
factorized form satisfies Bell causality.  Disconnected components receive one
such factorization each.  If the available Bell rectangles do not generate the
cycle space, additional untested cycle holonomies may remain; this is part of
the arbitrary-causet sewing problem rather than a consequence of the theorem.

Equivalently, for log intensities \(x_{Xr}=\log a_{Xr}\), Bell causality imposes
vanishing cross differences,

\[
x_{Xr}-x_{Xs}-x_{Yr}+x_{Ys}=0,
\]

whose general connected solution is \(x_{Xr}=u_X+v_r\).

## 5. What the theorem selects—and what it does not

After conditional normalization, \(g(X)\) cancels.  Bell causality therefore
removes illicit spectator dependence but leaves the positive couplings \(f(r)\).
For \(k\) mutually comparable read types, there are generically \(k-1\)
independent relative rates before overlap-sewing equations are imposed.

An independent finite decorated-web control reinforces the scope.  The existing
`bc_normalform.py` census gives exact parent-gauge plus full-read-class freedom.
But `bc_moduli.py` rejects a much smaller product ansatz: the covariant Bell
space has dimension 306 while the proposed stage/topology/link/register-product
span has rank 17.  Thus nothing presently licenses replacing the general
coupling \(f(r)\) by a handful of microscopic constants.

This cleanly explains the Hesse singleton/pair result.  Their normalized CP
instruments can be mixed with every \(0\leq\lambda\leq1\).  The surviving
\(\lambda\) is the single relative read-type rate.  It is not selected by:

- covariance;
- incidence conservation;
- register-aware Bell causality;
- complete positivity; or
- ordinary per-parent normalization.

Bell causality also does not classify the internal CP maps.  It applies here to
their scalar occurrence intensities after the core instruments are fixed.

## 6. Remaining possibility space

There are now only three honest ways for the relative couplings to become less
free:

1. **Overlap sewing:** nontrivial core-changing diamonds impose relations among
   products of \(f(r)\).
2. **A new physical principle:** a stationary state, detailed balance, a
   continuum fixed point, or another explicitly declared dynamical postulate
   selects a point in the allowed cone.
3. **Empirical input:** the couplings remain theory parameters, as in classical
   sequential growth.

The next nonredundant mathematical gate is therefore not another local Hesse
parameter scan.  It is an arbitrary-causet overlap census asking whether A6
collapses the positive rate cone to a ray.  If it does, dynamics is selected.  If
it does not, the residual couplings must be acknowledged rather than hidden.

## 7. Premortem boundary

The framework fails in its present form if any one of the following occurs:

- a neutral unread spectator changes a local instrument or occurrence ratio;
- marked-core assignments cannot be made functorially on arbitrary causal sets;
- overlap sewing is inconsistent rather than merely rate-selecting; or
- the only globally sewable CP assignment is classical or trivial.

Conversely, a successful finite census is not a continuum quantum-gravity
derivation.  It would establish a coherent decorated sequential-growth theory
with local quantum comparison instruments and a classified coupling space.
