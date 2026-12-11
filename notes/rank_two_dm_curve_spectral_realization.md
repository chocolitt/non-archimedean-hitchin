# Rank-two spectral realization through a DM-curve

Date: 2026-09-05.

This independently verifies the Zariski-dense unbounded step in the September 4 [rank-two argument](rank_two_arbitrary_spectral.md), and closes the caution left in Section 5 of [the boundary audit](global_spectral_boundary_horizontalization_audit.md). The final rank-two theorem was already stated in the earlier note; this is a separate audit and an alternative proof of its stack-sensitive step.

The changes are explicit: use a topological \(\mathrm U(2)\)-lift instead of a holomorphic Brauer/Kummer presentation; preserve the exact inertia representations and determinant; lift the new flat connection after pullback through the finite central group covering; and use properness only on the ordinary projective \(X\) moduli space. The argument does not silently replace a DM-curve by its coarse curve, or assume that an orbifold canonical bundle has a square root.

## 1. Statement and the exact factorization input

**Theorem.** Let \(X\) be a smooth connected projective complex variety, and let
\[
\rho:\pi_1(X)\longrightarrow\mathrm{SL}_2(K)
\]
be Zariski dense and unbounded, where \(K\) is a characteristic-zero non-Archimedean local field with finite residue field. Then its building quadratic differential \(q_\rho\) is the Hitchin quadratic differential of a complex \(\mathrm{SL}_2\)-local system on \(X\). There is no restriction on the residue characteristic.

We use one fixed compatible normalization of the quadratic invariant throughout; equivalently write the spectral equation as \(\lambda^2-q=0\).

[Corlette–Simpson, Theorem 5.13](https://math.univ-cotedazur.fr/~carlos/preprints/classifR2.pdf), gives a factorization through a smooth DM-curve. Its quasi-unipotent-boundary hypothesis is vacuous for projective \(X\). Their Corollary 3.3 identifies this with projective factorization through an effective orbicurve. Their Lemma 3.4 gives hyperbolicity. The factorization is nonconstant, so its target is compact: a nonconstant map from projective \(X\) to the coarse curve cannot have noncompact image.

Write the projective factorization as
\[
f:X\longrightarrow\mathcal C,\qquad
\bar\rho=\psi\circ f_*,
\qquad
\psi:\pi_1^{\mathrm{orb}}(\mathcal C)\longrightarrow\mathrm{PGL}_2(K).
\tag{1}
\]
We may reduce each orbifold index to the actual order of its local projective monodromy. This order divides the original index, so the natural morphism of root stacks preserves the factorization. In particular, points with trivial projective monodromy are removed from the marking. Let \(C\) be the coarse curve, and \(D\) the remaining reduced marked divisor. The orbicurve is still hyperbolic, since it has a Zariski-dense projective representation.

The building map on \(\mathcal C\) gives
\[
q_{\mathcal C}\in H^0(\mathcal C,K_{\mathcal C}^{\,2})
=H^0(C,K_C^{\,2}(D)),
\qquad q_\rho=f^*q_{\mathcal C}.
\tag{2}
\]
The equality of spaces follows locally: with coarse coordinate \(w=z^m\), an invariant holomorphic quadratic differential on the uniformizing disk is a quadratic differential in \(w\) with at most a simple pole at \(w=0\).

The pullback assertion in (2) uses the building differential, not an arbitrary representative harmonic map. Pulling a harmonic map on an orbicurve back along a holomorphic map gives a pluriharmonic map; after passing to a finite orbifold cover by a curve, its quadratic differential agrees with that of \(\rho\) by the uniqueness theorem for the differential. The relevant primary statements are Corlette–Simpson, Theorem 5.6 and Section 5.2. Finite covers here verify naturality; they do not supply a Higgs bundle which is subsequently presumed to descend.

## 2. A reference topological projective bundle

Only finitely many matrix entries are needed to specify \(\psi\), \(\rho\), and (1) on generators. They belong to a finitely generated characteristic-zero field, which admits an embedding in \(\mathbb C\). Choose such an embedding. It gives a complex reference representation
\[
\psi_0:\pi_1^{\mathrm{orb}}(\mathcal C)\to\mathrm{PGL}_2(\mathbb C)
\]
whose pullback to \(X\) is the projectivization of a complex \(\mathrm{SL}_2\)-representation \(\rho_0\). Exact finite inertia orders and the factorization identities are preserved by the embedding.

Let \(P_0\) be its topological orbifold projective bundle. We will construct Higgs bundles with projectivization topologically isomorphic to \(P_0\). This retains the information needed for the eventual linear lift, although the harmonic differential of the reference representation need not be \(q_{\mathcal C}\).

There exists a topological rank-two orbifold vector bundle \(V_0\) with projectivization \(P_0\). Here is a direct justification of this sometimes implicit step.

For the coarse-space map \(\pi:\mathcal C\to C\), the integral cohomology Leray sheaves \(R^1\pi_*\mathbb Z\) and \(R^3\pi_*\mathbb Z\) vanish. The sheaf \(R^2\pi_*\mathbb Z\) is a finite sum of skyscraper sheaves with stalks \(\mathbb Z/m\), since the local stabilizers are cyclic. Therefore
\[
H^3(\mathcal C,\mathbb Z)=0:
\tag{3}
\]
every Leray term of total degree three vanishes. The lifting obstruction for a \(\mathrm{PU}(2)\)-bundle along
\(\mathrm U(2)\to\mathrm{PU}(2)\) lies in this group, and it is the only obstruction, because the fiber of \(B\mathrm U(2)\to B\mathrm{PU}(2)\) is \(B\mathrm U(1)=K(\mathbb Z,2)\). Thus \(P_0\) lifts to \(V_0\).

One can make this a lifting argument for genuine orbifold bundles, without relying on a comparison with all bundles on a homotopy quotient. Locally on an orbifold chart the inertia is cyclic. Lift a generator of its \(\mathrm{PU}(2)\)-representation to \(\mathrm U(2)\), and rescale the lift by a scalar so that its \(m\)-th power is one. Hence local orbifold lifts exist. Their gluing obstruction is a gerbe banded by the sheaf \(C^\infty(\mathrm U(1))\). The smooth exponential sequence and acyclicity of the orbifold sheaf of smooth real functions give
\[
H^2\bigl(\mathcal C,C^\infty(\mathrm U(1))\bigr)
\simeq H^3(\mathcal C,\mathbb Z)=0.
\]
Thus these local lifts glue to an actual rank-two orbifold vector bundle. Acyclicity here follows from invariant partitions of unity and averaging over the finite stabilizers.

Choose any orbifold Dolbeault operator on \(V_0\). Integrability is automatic in complex dimension one. The resulting holomorphic orbifold vector bundle corresponds to a parabolic bundle \(E_0\) on \(C\). At each \(x\in D\), retain its **exact** rational weights
\[
0\leq\alpha_x<\beta_x<1,
\]
including their scalar part, and retain the coarse determinant \(L=\det E_0\). The weights are distinct because the projective inertia is nontrivial.

Two facts about this translation are explicit in [Nasatyr–Steer](https://arxiv.org/pdf/alg-geom/9504015): Proposition 5.2 and Section 5A identify orbifold bundles and Higgs fields with the corresponding rational parabolic data; Proposition 1.1(3) classifies the underlying rank-two orbifold vector bundles by their isotropy representations and determinant line. Consequently any parabolic rank-two bundle with the same weights and coarse determinant as \(E_0\) has projectivization topologically isomorphic to \(P_0\). Fixing the exact weights also fixes the correction between the coarse determinant and the orbifold determinant.

The bundle \(V_0\) need not have degree zero. That causes no problem: the construction below uses a flat projective connection, and only the final \(\mathrm{SL}_2\)-lift must have vanishing Chern classes.

## 3. The generic spectral construction with the prescribed topological type

Put
\[
\mathcal B=H^0(C,K_C^{\,2}(D)),\qquad A=K_C(D).
\]
For a generic \(q\in\mathcal B\), consider the double cover
\[
\varpi:\Sigma_q\longrightarrow C,\qquad
\Sigma_q=\{\lambda^2=q\}\subset\operatorname{Tot}(A).
\tag{4}
\]
Here \(q\) is regarded as a section of \(A^2\), vanishing along \(D\). Except for the low-genus cases treated below, there is a dense open set of \(q\)'s for which \(\Sigma_q\) is smooth and connected. Indeed \(q\) has a genuine simple pole at each marked point and simple zeros elsewhere. For \(D=\varnothing\), this is the usual generic quadratic differential in genus at least two.

Choose a line bundle \(M\) on \(\Sigma_q\) such that
\[
\operatorname{Nm}_{\varpi}(M)=L\otimes A.
\tag{5}
\]
The norm is surjective on all line-bundle degrees. Explicitly, choose a point \(y\in\Sigma_q\), put \(x=\varpi(y)\), and let \(d=\deg(L\otimes A)\). After taking \(M_1=\mathcal O_{\Sigma_q}(dy)\), the remaining norm target has degree zero. It has a square root \(T\in\operatorname{Pic}^0(C)\), and
\(\operatorname{Nm}(\varpi^*T)=T^2\). Thus \(M=M_1\otimes\varpi^*T\) satisfies (5).

Set \(E=\varpi_*M\), and let \(\phi:E\to E\otimes A\) be multiplication by \(\lambda\). Since
\[
\varpi_*\mathcal O_{\Sigma_q}=\mathcal O_C\oplus A^{-1},
\qquad
\det E=\operatorname{Nm}(M)\otimes A^{-1}=L,
\]
the determinant is the required one. The Higgs field is trace free, with quadratic invariant \(q\).

At a marked point the simple ramification in (4) makes the residue of \(\phi\) a nonzero rank-one nilpotent. Give its kernel, which equals its image, the higher weight \(\beta_x\), and give the quotient the lower weight \(\alpha_x\). This makes \(\phi\) strongly parabolic. By the local formulas in Nasatyr–Steer, Section 5A, it corresponds to a holomorphic Higgs field on an orbifold vector bundle \(V\).

The pair is stable for these weights: connectedness of the smooth double cover makes \(\lambda^2-q\) irreducible over \(\mathbb C(C)\), so there is no invariant rank-one subspace at the generic point, hence no Higgs line subbundle to destabilize it. The weights and determinant agree with those of \(V_0\), so
\[
\mathbb P(V)\simeq P_0
\quad\text{as topological orbifold projective bundles}.
\tag{6}
\]

Nasatyr–Steer, Theorem 3.3, supplies a Hermitian–Yang–Mills–Higgs metric on this stable orbifold bundle with fixed determinant. If \(D=\varnothing\), use the ordinary curve theorem of Hitchin, Theorem 4.3, also recalled in Nasatyr–Steer, Section 3D. Their Section 6A shows that the resulting complex connection has scalar curvature; therefore its projectivization is flat. We obtain a reductive orbifold \(\mathrm{PGL}_2(\mathbb C)\)-local system whose Higgs quadratic differential is \(q\), on precisely the topological bundle (6).

This argument uses the general existence theorem for a stable pair. It does **not** invoke Nasatyr–Steer's later smooth-moduli assertions under their additional hypothesis that the topological bundle admits no reducible pairs.

## 4. Pullback and the genuine linear lift

Pull this flat projective bundle back along \(f\). By (6), its underlying topological projective bundle is isomorphic to \(f^*P_0\), which already has an \(\mathrm{SL}_2\)-lift supplied by \(\rho_0\). Therefore the new flat projective bundle has such a topological lift too.

A flat connection on a projective bundle lifts uniquely through any fixed lift of its structure group along the finite central covering
\[
\mathrm{SL}_2(\mathbb C)\longrightarrow\mathrm{PGL}_2(\mathbb C):
\]
the Lie algebras are identical, so local connection forms lift and glue, and their curvature remains zero. Thus we obtain an actual complex \(\mathrm{SL}_2\)-local system on \(X\), not merely a projective representation.

The symmetric spaces for these two groups are the same. Consequently the harmonic map and its invariant quadratic differential are unchanged by this central lift. Holomorphic pullback then gives the quadratic differential \(f^*q\) on \(X\). The associated Higgs bundle has trivial determinant and vanishing rational Chern classes.
More explicitly, the orbifold projective harmonic metric pulls back to a harmonic metric on \(X\); its lift through the central isogeny is a harmonic metric for the new \(\mathrm{SL}_2\)-connection. Thus this local system is semisimple and its Higgs bundle is polystable. No assertion that arbitrary subgroup restrictions preserve semisimplicity is needed.

The same observation also keeps track of a generic stabilizer in the original DM-curve factorization. Before rigidification, the generic stabilizer acts centrally in the original rank-two representation. If desired, the reference representation can be retained on that DM-curve; pulling (6) back there transports its given \(\mathrm{SL}_2\)-lift and produces a linear lift there as well. No splitting of the generic gerbe, and no passage to a coarse curve for a linear representation, has been assumed.

## 5. Nongeneric differentials and the small cases

For the cases where the generic construction applies, choose generic \(q_j\to q_{\mathcal C}\) in \(\mathcal B\). Section 4 constructs complex \(\mathrm{SL}_2\)-local systems on \(X\) with quadratic differentials \(f^*q_j\). The zero-Chern, trivial-determinant Hitchin image on projective \(X\) is closed by properness. Hence it contains
\[
\lim_j f^*q_j=f^*q_{\mathcal C}=q_\rho.
\]
This proves the theorem even when the prescribed spectral curve is singular or reducible. The limit is taken in the actual Dolbeault moduli problem on \(X\), so it introduces no assertion that an arbitrary bundle on a covering curve descends.

For completeness the excluded small cases require no limit argument.

* If \(g(C)=0\) and \(|D|\leq3\), then \(\mathcal B=0\), and its sole differential is realized by the trivial Higgs bundle.
* If \(g(C)=1\) and \(|D|\leq1\), every element of \(\mathcal B\) is a scalar multiple of \(\omega^2\), for a nonzero holomorphic one-form \(\omega\) on \(C\). In the one-marked-point case this follows from \(h^0(\mathcal O_C(D))=1\): the differential has no actual pole. Choose \(\eta\) with \(\eta^2=q_{\mathcal C}\). Then
  \[
  \left(\mathcal O_X\oplus\mathcal O_X,\
  \begin{pmatrix}f^*\eta&0\\0&-f^*\eta\end{pmatrix}\right)
  \]
  is a polystable zero-Chern \(\mathrm{SL}_2\)-Higgs bundle with the required differential. In this display \(f^*\eta\) means pullback along the coarse-curve map, which is legitimate because \(\eta\) is a holomorphic form on that coarse curve.

In all other cases the generic smooth connected double covers used in Section 3 exist: for genus zero there are at least four marked points, for genus one there are at least two, and for genus at least two the usual quadratic system suffices.

## 6. Scope of the conclusion

This establishes the Zariski-dense unbounded rank-two subcase for every residue prime. It does not require the prescribed marked tree-length function to lie in a complex Morgan–Shalen boundary, and does not prove that assertion. It proves the weaker and sufficient statement that the quadratic spectral datum is realized.

The argument retains the original factorization's linear-lifting information through a reference topological projective bundle. A Hitchin section on an unspecified orbifold square-root gerbe would not by itself retain that information.

Independent review checked the genuine orbifold lifting gerbe, the exact
inertia weights and determinant, the nilpotent residue flag, the norm
equation, all generic-cover cases, and the flat central lift on \(X\).
The main task also checked the construction and the cited existence and
classification statements. This is an audit of the rank-two argument;
it supplies no higher-rank curve-factorization theorem or local
\(d_y\)-vanishing theorem.
