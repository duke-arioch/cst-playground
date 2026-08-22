# Moving ghost parity in quantum sequential growth

## Executive verdict

Allowing an indefinite matching kernel genuinely enlarges the *stationary
algebraic* solution set of

\[
T^\dagger G T=\lambda G:
\]

Jordan partners and reciprocal-modulus eigenvalue pairs, both forbidden by a
positive-semidefinite stationary kernel, return.  But the Bateman--Turok
positivity mechanism supplies more than an indefinite kernel: it supplies a
fundamental ghost parity.  Once that parity is allowed to move compatibly with
growth, it converts the Krein cocycle into an ordinary positive-semidefinite
non-stationary consistency family.

The resulting candidate theorem is:

> **Dynamic Hilbertization.** A Krein-isometric growth cocycle equipped with a
> compatible family of fundamental ghost parities is a non-stationary Hilbert
> isometry chain in disguise.  The genuinely new Krein sectors are detected
> not by negative probabilities but by loss of *uniform equivalence* of the
> induced positive metrics: bounded for elliptic sectors, polynomial for
> Jordan sectors, and exponential for reciprocal-pair sectors.

The finite-dimensional checks are in `working/krein_moving_parity.py`; all
pass.  This result is new to the present CST program.  No claim of priority in
the Krein-space literature is made here.

### Novelty audit

The broad ingredients are established elsewhere: time-dependent metric
operators and the resulting non-stationary Hilbert spaces are part of
pseudo-Hermitian quantum mechanics (Mostafazadeh, arXiv:0706.1872 and
arXiv:2004.05254), and the connection between bounded positive metrics and
diagonalizability is standard in the Krein/PT-symmetric literature
(Mostafazadeh, arXiv:quant-ph/0606173).  The candidate novelty here is narrower:
the identification of moving ghost parity with the *compatible symmetry
cocycle* of quantum sequential growth; its exact conversion into the CST
non-stationary consistency kernel; the bounded/polynomial/exponential
conditioning diagnostic for elliptic/Jordan/reciprocal growth sectors; and the
explicit moving-parity Jordan sector carrying a closed positive
noncommutative process algebra.  A proper literature review would be required
before claiming priority for the trichotomy itself.

## 1. Set-up

Let

\[
V_n:K_n\longrightarrow K_{n+1}
\]

obey the Krein consistency equation

\[
V_n^\dagger G_{n+1}V_n=G_n,
\tag{1}
\]

where each \(G_n\) is nondegenerate Hermitian but need not be positive.  A
fundamental symmetry \(\kappa_n\) satisfies

\[
\kappa_n^2=1,\qquad
G_n\kappa_n=\left(G_n\kappa_n\right)^\dagger>0.
\tag{2}
\]

The appropriate non-stationary notion of conserved ghost parity is not
\([\kappa,V]=0\), but the cocycle intertwining law

\[
\kappa_{n+1}V_n=V_n\kappa_n.
\tag{3}
\]

This is exactly the compatibility condition imposed on stage-dependent
symmetries in the non-stationary CST conservation theorem.  When the step is
square and invertible, any initial parity transports as

\[
\kappa_n=V_{n-1}\cdots V_0\,\kappa_0\,
          (V_{n-1}\cdots V_0)^{-1}.
\tag{4}
\]

## 2. Dynamic Hilbertization theorem

Define

\[
H_n:=G_n\kappa_n>0.
\tag{5}
\]

Then (1) and (3) give

\[
\begin{aligned}
V_n^\dagger H_{n+1}V_n
 &=V_n^\dagger G_{n+1}\kappa_{n+1}V_n\\
 &=V_n^\dagger G_{n+1}V_n\kappa_n\\
 &=G_n\kappa_n=H_n.
\end{aligned}
\tag{6}
\]

Thus \(\{H_n\}\) is a positive-definite solution of the existing
non-stationary consistency equation and \(V_n\) is an isometry from
\((K_n,H_n)\) into \((K_{n+1},H_{n+1})\).  No invertibility is needed for
this implication: invertibility is needed only to construct (4) from one
initial parity.  For tall maps, a compatible family can instead be specified
on the image and extended on its complement.

This changes the interpretation of the first Krein probe.  A *fixed* conserved
parity excludes Jordan dynamics because it supplies one fixed positive metric.
A *moving* parity admits Jordan dynamics, but produces a changing PSD kernel.
That is not outside the CST framework; it lands directly in its
non-stationary branch.

## 3. Positive physical algebra

Let the physical process algebra at stage \(n\) be the ghost-even algebra

\[
\mathcal A_n:=\{A:\kappa_nA\kappa_n=A\}.
\tag{7}
\]

It is closed under sums and products.  Because \(\kappa_n\) is
Krein-self-adjoint, it is also closed under the Krein adjoint

\[
A^\sharp:=G_n^{-1}A^\dagger G_n.
\]

For \(A\in\mathcal A_n\), the Krein and \(H_n\)-Hilbert adjoints agree:

\[
A^\sharp=A^{\dagger_{H_n}},
\]

and therefore

\[
\operatorname{tr}(A^\sharp A)
 =\operatorname{tr}(A^{\dagger_{H_n}}A)\ge0.
\tag{8}
\]

Under the process transport \(A_{n+1}=V_nA_nV_n^{-1}\), equation (3)
preserves ghost evenness, and pseudo-unitarity plus cyclicity preserves (8).
This gives a closed positive algebra at every stage, not merely a positive
list of hand-selected operators.

For a signature-\((1,1)\) ghost doublet the even algebra is abelian.  Tensoring
with a qubit gives

\[
\mathcal A_n\simeq M_2(\mathbb C)\oplus M_2(\mathbb C),
\]

which is genuinely noncommutative.  The script transports this algebra through
a defective Jordan block, verifies closure under products and Krein adjoints,
finds nonzero commutators at every tested stage, and obtains nonnegative,
stage-invariant generalized Born quadratics.  The exhaustive parity
projections \((1\pm\kappa_n)/2\) remain idempotent, Krein-self-adjoint,
orthogonal, complete, and have normalized weights \(1/2,1/2\).

## 4. The Krein growth trichotomy

The canonical two-dimensional representatives make the asymptotics exact.

### Elliptic

For a diagonal unit-modulus \(V\) and a commuting signature matrix \(G\), one
may take \(\kappa_n=G\), so

\[
H_n=1,qquad \operatorname{cond}H_n=1.
\]

This is the ordinary PSD shell of the stationary conservation theorem.

### Parabolic/Jordan

Take

\[
G=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
V=\begin{pmatrix}1&i\\0&1\end{pmatrix},
\qquad V^\dagger GV=G.
\]

Starting from \(\kappa_0=G\), equation (4) gives

\[
H_n=V^{-\dagger n}V^{-n}
=\begin{pmatrix}
1&-in\\ in&n^2+1
\end{pmatrix}.
\tag{9}
\]

It has determinant one and trace \(n^2+2\); hence

\[
\operatorname{cond}H_n\sim n^4.
\tag{10}
\]

This is the finite-dimensional counterpart of the growing dipole modes in
Bateman--Turok.  Probabilities remain constant, but the positive topology
needed to interpret them becomes polynomially distorted.

### Hyperbolic reciprocal pair

With the same \(G\), take

\[
V=\operatorname{diag}(r,r^{-1}),\qquad r>1.
\]

Then

\[
H_n=\operatorname{diag}(r^{-2n},r^{2n}),\qquad
\operatorname{cond}H_n=r^{4n}.
\tag{11}
\]

The reciprocal-pair solutions admitted by indefinite consistency therefore
carry exponentially worsening positive metrics.

The script reproduces the exponents, verifies the exact hyperbolic formula,
and repeats the fits after a fixed non-unitary basis change.  The numerical
condition numbers change by bounded factors, while the bounded/polynomial/
exponential class and its asymptotic exponent survive.

## 5. Uniform-equivalence criterion

Suppose a stationary finite-dimensional \(V\) admits transported positive
metrics satisfying

\[
V^\dagger H_{n+1}V=H_n
\]

and uniform bounds

\[
cI\le H_n\le CI
\quad\text{for all }n.
\tag{12}
\]

Iterating gives

\[
(V^n)^\dagger H_nV^n=H_0.
\]

Equation (12) bounds both \(V^n\) and \(V^{-n}\) uniformly.  In finite
dimension this excludes eigenvalues off the unit circle and excludes all
nontrivial Jordan blocks on it.  Hence \(V\) is diagonalizable with unimodular
spectrum and is similar to a unitary operator.  Conversely, such a \(V\)
admits a fixed positive invariant metric.

Therefore:

> **Uniform moving-parity criterion.** Moving ghost parity enlarges the
> finite-stage solution set, but if the induced Hilbert norms must remain
> uniformly equivalent through indefinite growth, the enlargement collapses
> exactly back to the diagonalizable common-modulus shell of the PSD theory.

This is the cleanest interface with the program's dominated/balanced
non-stationary hypotheses: Jordan and reciprocal-pair sectors fail balance in
quantitatively different ways.

## 6. What appears novel for this program

1. **Bateman--Turok parity is naturally non-stationary CST symmetry.** Their
   time-dependent embedding map has the same structural role as a compatible
   family \(\kappa_{n+1}V_n=V_n\kappa_n\), rather than a single charge in a
   fixed commutant.
2. **Krein positivity dynamically Hilbertizes.** Once the parity required for
   probabilities is included, the positive physical sector satisfies the PSD
   non-stationary consistency equation already developed here.
3. **The new invariant is conditioning class.** Elliptic, parabolic, and
   hyperbolic Krein sectors correspond to bounded, polynomial, and exponential
   loss of uniform metric equivalence.
4. **Jordan dynamics can carry a noncommutative positive process algebra.** A
   ghost doublet tensored with a qubit provides an explicit finite-dimensional
   construction, but its physical algebra is Hilbert theory in a moving norm.

## 7. Hard limitations and next falsifiers

- Bateman--Turok need only *weak* ghost symmetry, \(A=B+C\) with a null,
  orthogonal remainder.  The algebra above uses strict ghost evenness.  The
  next question is whether nonzero null remainders can enlarge the algebra
  while preserving closure under sums, products, adjoints, and coarse
  graining.  If they cannot, dynamic Hilbertization captures the whole
  operational content.
- The transported algebra is chosen from \(\kappa_0\); it has not yet been
  shown to coincide with the cylinder-event algebra of a decorated causal-set
  process.  The decisive CST test is whether its actual rank-one transition
  matrix units generate, preserve, or violate a compatible ghost-even algebra.
- Finite-stage positivity does not settle the infinite event algebra.  The
  polynomial/exponential conditioning suggests that the Hilbert topologies may
  fail to have a uniformly controlled inductive limit.  A boundedness or
  closability theorem is required.
- The trace rule used here is the finite-dimensional generalized Born
  quadratic.  A normalized cylinder-event rule must still be checked for full
  biadditivity, coarse-graining consistency, and extension to the covariant
  sigma algebra.

The immediate high-information test is therefore not a larger random
simulation.  It is an exact small-stage calculation on the decorated
Rideout--Sorkin transfer cocycle: solve for compatible parity families, test
the actual event-generated algebra, and measure whether the induced
\(H_n=G_n\kappa_n\) family is bounded, polynomially distorted, or
exponentially distorted.

That exact test is now carried out in
[`krein_rs_actual.md`](krein_rs_actual.md).  The transfer-level construction
works, while two of the 66 charge-resolved cylinder events expose a positivity
obstruction for the unrestricted event set.
