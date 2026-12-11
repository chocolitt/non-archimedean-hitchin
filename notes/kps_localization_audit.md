# Audit of the KPS input: an unresolved localization step

August 29, 2026. This supersedes the earlier signoffs. The standalone TeX now states the general dyadic conclusion conditionally and includes the algebraic countermodel in Appendix B.

## Verdict

The proposed application matches the geometric hypotheses of the stated discrete comparison. The completion and ambient-sheaf constructions also pass concrete tests. However, **I cannot certify the required KPS input from its written proof**: the proof of Proposition 5.12 uses an invalid formal passage from curved equivalence to strictly uncurved objects.

The counterexample below concerns that formal passage, even with the displayed minimum-morphism identities. It is not an example arising from a Legendrian, so it does not refute Proposition 5.12 in its geometric setting or Theorem 7.18. A specific additional geometric argument could repair the application; it has not been established here.

## 1. What does match the stated hypotheses

Write `M = X_R` and regard the smooth spectral surface as an embedded real Lagrangian `L` in `T*M`. Its integral phase gives the Legendrian lift in `T*M × S¹`.

- `T*M` is exact and Weinstein; its first Chern class vanishes because `M` is oriented. The monotonicity equality is therefore `0 = τ·0`.
- Projection of the Legendrian to `L` is embedded, so there are no transverse-double-point conditions to check. Its nonzero unperturbed Reeb-chord lengths are positive integers.
- The product filling has `π₁(T*M × S¹) → π₁(T*M × T*S¹)` an isomorphism.
- The coefficient field is `F₂`, and the chosen bounding cochain is strictly positive with integral energies.

These match [KPS v3, Definition 4.3, Proposition 4.7, and the proof of Theorem 9.1](https://arxiv.org/html/2406.08852v3). Theorem 7.18 includes the discrete group `G = Z`; no almost-category passage is needed for the proposed argument.

## 2. The exact problematic inference

KPS uses `U(C)` for the full category of objects whose curvature is **exactly zero**. It uses `C^bc` for objects equipped with a positive bounding cochain canceling their curvature. These are different operations.

The proof of Proposition 5.12 passes from the curved equivalence in Lemma 3.17 to a statement after applying `U`. The claimed comparison is

\[
\operatorname{Tw}\bigl((\mathcal O[M^{-1}])^{bc}\bigr)
\simeq
\operatorname{Tw}\bigl(\mathcal O^{bc}[N^{-1}]\bigr).
\]

But an equivalence on associated graded curved categories does not preserve the subcategory of strictly zero-curvature objects. The definitions of the bar quotient retain the original curvature as its length-zero term; localization can introduce new positive degree-one homotopies that cancel it only after one allows new bounding cochains.

Here is the simplest warning. Over `k = F₂`, put

\[
R=k[[t]],\qquad C=R\otimes k[v]\otimes\bigwedge(u),
\quad |u|=1,\ |v|=2,\quad du=v,\quad h=tv.
\]

Complete in the `t`-adic filtration degree by degree. The strict projection `C → R` killing `u,v` is a quasi-isomorphism on associated graded complexes. Nevertheless, `U(C)` has no objects, while `U(R)` has a nonzero object. The element `tu` cancels the curvature only after passing to bounding cochains.

## 3. Countermodel retaining the displayed minimum identities

The preceding observation is not merely a warning about an unrelated functor. Consider the complete curved dg category with objects `n ≥ 0` and

\[
\mathcal O(n,n)=k[w_n]/(w_n^2),\qquad |w_n|=2,
\qquad \mathcal O(m,n)=k\gamma_{mn}\quad(m<n).
\]

All other morphism spaces are zero. Cross morphisms have degree zero, with

\[
\gamma_{np}\gamma_{mn}=\gamma_{mp}.
\]

The endomorphism algebras act on cross morphisms by their augmentations to `k`. Set the differential to zero, the curvature at `n` to `w_n`, and

\[
F^1\mathcal O(n,n)=kw_n,\quad F^2\mathcal O(n,n)=0,
\qquad F^1\mathcal O(m,n)=0\quad(m<n).
\]

The curved dg identities hold: curvature is central on self-morphisms and annihilates cross morphisms. Let `M` consist of the maps `γ_n = γ_(n,n+1)`. Forward composition on a cross-morphism complex is the identity; successive endomorphism algebras are literally identified; the two compositions with `γ_n` agree; higher operations vanish. Thus all the displayed identities of KPS Lemma 5.4 hold.

Before localization there are no bounding-cochain objects: self-endomorphism spaces have no degree-one elements and curvature is nonzero. Strictly triangular twisted complexes cannot cancel diagonal curvature either.

After completed localization a nonzero bounding-cochain object exists. To check this without Proposition 5.12, work first in the associated graded category. Write `y_n = Hom(-,n)` and

\[
T=\operatorname*{hocolim}_n y_n.
\]

At each fixed object `m`, this sequence is eventually `k` with identity maps: the self-class `w_m` is killed by the next transition. Thus `T(m)=k`, in filtration degree zero. All the `γ_n` act invertibly on `T`. The cone of `y_0 → T` is generated under colimits by the cones of the forward maps, so `T` is the localized representable. Consequently

\[
R\operatorname{End}(T)
\simeq\operatorname*{holim}_n R\operatorname{Hom}(y_n,T)
\simeq\operatorname*{holim}_n T(n)
\simeq k.
\]

This calculation respects filtration degree. The associated graded of the localized endomorphism algebra therefore has no positive-filtration cohomology.

Cancel its curvature recursively. At each positive filtration degree the remaining curvature is a closed degree-two element, hence exact; choose a degree-one correction. Completeness gives a convergent bounding cochain. The resulting object is nonzero because its identity survives in filtration-zero cohomology.

Therefore

\[
\operatorname{Perf}\bigl((\mathcal O[M^{-1}])^{bc}\bigr)\ne0,
\qquad
\operatorname{Perf}\bigl(\mathcal O^{bc}[N^{-1}]\bigr)=0.
\]

This refutes the formal derivation from the stated algebraic properties. It does not assert that this category is realized by contact geometry.

## 4. What remains correct in our earlier argument

The short-chord quotient provides the required coefficient-local-system functor **on the image** of the natural localization functor. Its compatibility with restriction of CE modules to based-loop coefficients is not enough to prove that the desired object lies in that image.

Once an appropriate ordinary CE module exists, full induction into the ambient wrapped category preserves its linking-disc values, and the GPS comparison identifies those values with actual microstalks. The defect comes before this induction.

The one-front circle calculation confirms that completion itself is not a contradiction. With `A = k[z]`, the normalized microstalk functor is `V ↦ V ⊗^L_A k`. Its corepresentative is `k[-1]`, with end algebra

\[
E=k[\epsilon]/(\epsilon^2),\qquad |\epsilon|=1.
\]

The finite-value `E`-module `k` induces the ambient object

\[
F=\bigl(k[z,z^{-1}]/k[z]\bigr)[-1].
\]

Multiplication by `z` on the quotient is surjective with kernel `k`, so `μF=k`. The quotient is injective over `k[z]`, and its endomorphisms are `k[[z]]`. Thus ordinary finite microrank and completed endomorphism rings are fully compatible, though ordinary stalks are infinite.

## 5. A precise sufficient repair

For the actual contact category, prove that

\[
\mathcal O(n,n)\longrightarrow\mathcal O[M^{-1}](n,n)
\]

is a quasi-isomorphism on every **positive** associated-graded piece, compatibly with all energy truncations and coefficient actions. Then the filtered obstruction argument supplies a positive bounding cochain on the same original object whose image is isomorphic to the chosen target object. The lift is up to filtered gauge equivalence, not necessarily literal equality. No equivalence on the filtration-zero piece is needed. This would bypass the problematic Morita argument.

The expected reason is that short continuation identifies long chords, while localization adds zero-energy Morse data. But Lemma 5.4(1) assumes `m<n`, not the self-to-forward map required here. The two-copy result in [Ekholm–Etnyre–Sabloff, Theorem 3.6](https://arxiv.org/pdf/0803.2455) supports the leading term in a finite-chord setting. The periodic setting still requires compatible construction through arbitrarily large action cutoffs. Neither action spacing nor a statement about a sufficiently small perturbation alone supplies that construction.

## 6. Coefficients and final scope

There is no discovered spin obstruction to using `F₂`. Rootedness and exactness address several isotropy and bubbling issues. They do not by themselves construct all compatible virtual chains for the quilted/cascade comparisons. That analytic issue is separate from the concrete algebraic gap above.

The correct current conclusion is therefore: **the formal parity deduction survives, but the asserted source of its ambient simple sheaf is not verified.** The smooth dyadic theorem in these notes is conditional on the missing contact-geometric localization assertion. No counterexample to the original arithmetic question has been produced.
