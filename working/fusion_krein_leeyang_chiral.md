# Lee–Yang chiral span: doubled growth is self-protecting

**Script:** `working/fusion_krein_leeyang_chiral.py` (numpy only, 22 checks, ~1 min).
**Status:** Krein-arm experiment III (E3c-conjugate) — the arm's decisive result.
**Prequels:** `fusion_krein_leeyang.{py,md}`, `fusion_krein_leeyang_torus.{py,md}`,
`krein_jordan_consistency.{py,md}`; trigger Bateman–Turok arXiv:2607.00096.

## The question, and a wrong prediction worth recording

Can the *physical* sector of a growth system be genuinely indefinite? The
Dehn-twist span was the natural candidate: Z(LY) sector dimensions
d_(a,b) = d_a·d_b = (1, φ′, φ′, φ′²) have two negative members, predicting
signature (2,2) for the twist-span Gram by naive sector counting.

**Measured: the prediction is wrong.** Rank 4 = |Z(LY)| (the chiral sector IS
realized by growth at LY — the Galois-rotated spin θ_LY = e^{−2πi/5} is still
complex, so the SL(2,Z) vacuum orbit is still cyclic, span 4), but the Gram is
**positive definite with spectrum {6,2,2,2} — identical to Fibonacci's.**

## The structural theorem behind the "failure"

Every reachable pairing of fillings is the TV invariant of a closed double, and

**TV_C(M) = |RT_C(M)|² for any modularizable C, unitary or not.**

So the growth-native pairing (filling glued to mirror filling) is automatically a
squared modulus: **the doubling C ⊠ C̄ is itself a built-in ghost parity**, playing
exactly the role Bateman–Turok's O(1,1) embedding plays for the four-derivative
scalar (their φ-theory doubles into a two-field model where ghost parity is
manifest; TV doubles the chiral RT theory into a state sum where positivity is
manifest). A growth system in TV/double form is *self-protecting*: the physical
span threads the positive cone of the indefinite ambient Krein space, at every
interface topology we tested (sphere, torus, twisted torus).

Machine facts supporting this reading:
- Gram entries ≥ 0 in both categories, with **both** Galois branches
  (5 ∓ √5)/10 appearing as lens-space TV values in *each* category;
- the Fib and LY Grams are isospectral but not entrywise equal (max diff 0.447):
  **Galois conjugation acts as a slope permutation** — conjugated entry multisets
  and row multisets match exactly;
- rank progression d0:3 → d1:4 at both categories (one layering completes the
  center, as in E3c).

## Where genuine Krein physics must live

Combining the three experiments: indefiniteness in growth systems is confined to
1. the **ambient local metric** diag(∏d) — signatures (5,10), (25,25) — i.e.
   ghost directions that growth never reaches; and
2. **undoubled (chiral, RT-type) growth amplitudes**, which the TV double squares
   away. There, the Lee–Yang Hermitian form is genuinely indefinite, and the model
   pin of check 7 says the sign-of-quantum-dimension operator
   κ = diag(sign d_(a,b)) = (1,−1,−1,1) **commutes with the twist dynamics exactly**
   (conserved by growth) while being mixed by S-regluings: a conserved Z2 charge
   in precisely the conservation-law-theorem sense, standing by to protect
   positivity in a chiral growth system.

**Next programme rung (open): a chiral growth system** — RT-type (undoubled)
amplitudes on framed/oriented data, where the Krein structure reaches the physical
sector and κ = sign(d) is the candidate conserved ghost parity. That would be the
full Bateman–Turok mechanism with nontrivial dynamics, or a no-go proving growth
cannot be chiral — either is a finding.

## Caveats

- "TV = |RT|²" is used here as the structural explanation; the machine checks
  verify its consequences on this family (positivity, isospectrality, branch
  swapping), not the identity itself in generality.
- Positivity statements are about the bilinear TV pairing restricted to
  filling-reachable states; framed/dyonic insertions (E3a/b analogues at LY) were
  not rerun and could in principle behave differently — worth a check if the
  chiral rung is pursued.
- κ-conservation is verified at the level of the doubled modular data (model),
  not yet as a geometric statement about a layering transfer matrix.
