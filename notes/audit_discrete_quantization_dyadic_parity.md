# Audit of the smooth dyadic spectral argument

August 29, 2026.

**Later correction:** the [KPS localization proof audit](kps_localization_audit.md) supersedes the signoff below. It exhibits a countermodel to the formal inference underlying Proposition 5.12. Our proof of local-system preservation only applies to objects in the image of the localization functor; it does not establish the essential surjectivity required to obtain the desired module. The standalone draft is now conditional on that missing geometric input. No counterexample to the spectral theorem is claimed.

**Scope clarification after a second primary-source audit:** See [the source audit](source_audit_dyadic_quantization.md). The ordinary-disc argument below does not independently establish all quilted/contact comparisons over `F2`. We invoke the KPS comparison itself under its field convention. No explicit spin hypothesis violated by this application was found in KPS, so this observation alone is not a refutation or a new conditional hypothesis. The standalone exposition now also includes the enhanced-descent argument required beyond Guillermou's ordinary stack formulation. The verdict below should not be read as an independent verification of every cited foundation.

## Verdict and scope

The previous write-up omitted a substantial compatibility argument at the quantization step and overstated one categorical equivalence. Those points have been corrected. This audit found no remaining fatal error in the revised main argument, **using the discrete comparison theorem of Kuwagaki–Petr–Shende, arXiv:2406.08852v3, as an input**. It does not independently reprove that paper's entire analytic or categorical machinery.

The conclusion under audit is restricted to a semisimple representation over `Q_2` whose full degree-r spectral cycle is reduced and is a smooth, closed embedded surface in `T*X`, finite over the smooth projective complex surface X. The spectral surface is pure of dimension two, with every component dominating the corresponding base component. A smooth normalization of a singular spectrum does not suffice.

The claimed conclusion remains the full vanishing

\[
\alpha=c_1(\omega_{S/X})\bmod2=0,
\]

not just evenness modulo integral torsion. Neither the ramification divisor nor the branch curve is assumed to have normal crossings.

## 1. The coefficient action is indispensable, and is retained

Write A = Z_2, k = F_2, and Q = P_0/2P_0. The required identity is Q = G_k(k_S) with its **actual** k-action, where G_k is right adjoint to microlocalization. An equivalence after forgetting coefficients would not be enough.

The half-period band gives an actual k-linear map Q -> K whose microlocalization maps to k_S. To check its adjoint, let L_C and L_D be derived coefficient extension in the ambient and microlocal categories, and U_C and U_D their right adjoints. Then

\[
\mu_kL_C\simeq L_D\mu_A
\quad\Longrightarrow\quad
U_CG_k\simeq G_AU_D.
\]

The underlying A-linear adjoint is exactly the equivalence proved by the cone square and the Sato–Sabloff comparison. Restriction is conservative; it is not asserted to be fully faithful. This explicit argument replaces the earlier compressed coefficient-adjunction explanation.

The positive translation also needs a minor geometric qualification: the Hamiltonian tau is positive near the translating Legendrian, not on the whole cosphere bundle. A nonnegative homogeneous extension agreeing with tau near that compact orbit supplies the hypothesis of the continuation theorem.

The presentable-category scope was checked in [Kuo–Li, Propositions 3.10–3.11 and Theorem 3.15](https://arxiv.org/html/2408.04085). The perfect-stalk hypothesis belongs to their different Theorem 3.16. Compactness of X times the circle supplies the support-intersection condition.

## 2. The Postnikov class detects the full mod-two class

The normalized integral microstalk is locally k. Its local degree-one self-extension is

\[
0\longrightarrow k\longrightarrow A/4\longrightarrow k\longrightarrow0.
\]

If the sign-gerbe cocycle is a_ijk, the failure to glue this extension is multiplication by

\[
(-1)^{a_{ijk}}=1+2a_{ijk}\pmod4.
\]

Changing the local extension identifications changes a by a coboundary. Thus the transgression is precisely alpha, including its torsion-sensitive part. Derived coefficient adjunction identifies this with the connecting class in

\[
k_S[1]\longrightarrow\mu_kQ\longrightarrow k_S
\xrightarrow{\alpha}k_S[2].
\]

One must not replace the coefficient-induced action by the other k-action on an underlying integral tensor model. A local splitting of a two-term complex does not imply a global k-linear splitting.

For the conification, the two oriented Lagrangian bundles are pi* T*X_R plus a trivial real line, and TS_R plus a trivial real line. Their relative sign class is consequently w_2(TS_R) + pi* w_2(TX_R) = alpha. This agrees with [Guillermou, Definition 11.8 and Corollary 11.9](https://arxiv.org/abs/1212.5818).

## 3. Harmonic regularity is used pointwise, including at branch singularities

The cited [Gromov–Schoen argument, pp. 221–223 and 229](https://numdam.org/item/PMIHES_1992__76__165_0.pdf), gives containment of the whole nearby image in a product of the derivative flat and a residual building factor. It is not merely a statement about the tangent map. It treats nonvertices, and the residual gradient tends to zero.

At a nonvertex, the minimum cyclic gap in the norm phases fixes intermediate cut lattices on a sufficiently small neighborhood. Opposite derivative flags split the residue pieces. Compatible lattice lifts give the required local blocks; no globally equivariant splitting is being claimed.

The shrinking Lipschitz-cone estimate controls actual microsupport at every point. The revised proof now first identifies the derivative-weight multiset with the limit of the regular spectral weights. Only then does it infer that the etale locus is apartment-regular. This removes a potential circular reading of the old proof.

At ramification, covector and phase limits are taken with the same sheet label. The phase extends by subtracting the real part of a holomorphic primitive on a ball in S. Its complement by the discriminant is connected. Full microsupport containment is established before smooth-Lagrangian propagation is used to conclude that every microstalk is k.

## 4. The no-disc and characteristic-two continuation arguments

The almost-quaternionic formulas, their signs, the radial plurisubharmonic identity, and the conical metric at infinity were checked directly. The rotation changes J, not the fixed symplectic form. Every nonconstant disc at angle theta would have complex symplectic period on the ray exp(i theta) R_{>0}. Countably many relative periods leave a choice of a tame angle with no such discs. The separate radial estimate prevents escape to infinity. The grading agrees with the cotangent grading.

There was an important exposition omission in the continuation step: an ordinary one-parameter cobordism alone does not construct an A-infinity morphism. The revision uses rooted disc trees with componentwise time allocations, as in [FOOO, Section 13.2, Proposition 13.7 and equations (90)–(91), followed by Section 13.3](https://arxiv.org/abs/1105.5124). Tame parameterized charts are supplied by [Fukaya, Remark 2.1 and Lemmas 11.1–11.2](https://arxiv.org/abs/0907.4219).

This is an adaptation of the isotropy-free construction to tame charts, not a literal invocation of a theorem stated for compatible structures. Exactness excludes spheres. Rooting at a boundary output makes all stable disc automorphism groups trivial, including for multiply covered discs. Unmarked disc moduli can have isotropy and are not used. Thus single-valued perturbations and mod-two chains suffice, without a spin hypothesis or characteristic-zero integration. Integral energies keep the transported bounding cochain in t C^1(S;k)[[t]].

## 5. The substantive quantization repair

The raw assertion that an equivalence preserves the local system M was insufficient. Curved equivalence is an associated-graded assertion, and the bounding-cochain/localization passage is Morita. Neither assertion, alone, proves rank one. The precise distinctions are in [KPS, Definition 3.5 and Proposition 5.12](https://arxiv.org/html/2406.08852v3).

The revised argument adds an underlying-local-system functor. Put C = cFuk(S Lambda) and let j: Fuk(S Lambda) -> C^bc be the natural localization functor. The normalized energy-zero/short-Morse-chord construction gives h_C: C^bc -> Loc^fd(S;k), with h_C(Lambda,M,b) = M. On the other side, h_C j is restriction of the CE module to its based-loop coefficients. This equality is checked on morphisms: the relative bar model's length-zero part is exactly the short-chord model, and continuation minima become identities.

The natural j is the functor whose perfect-envelope extension is used by the Morita comparison. The two local-system functors extend across finite cones and retracts. Hence the inverse image of the chosen object has derived CE restriction k_S. Its presentation may be a twisted complex; no lift to a single original, unlocalized object is asserted. This proves the linking-disk value needed in the argument.

Complete filtered **morphism** models are essential when transporting positive bounding cochains. An associated-graded quasi-isomorphism between uncompleted complexes does not suffice: multiplication by 1-t on k[t] is a simple countertest. Energy-completed models are required by KPS Definition 3.1. No derived-completeness assumption is imposed on ambient sheaf stalks.

The coarse phase is retained: integer normalized exponents make the restriction of the fine positive filtration F^{>=1/N} equal to F^{>=1}. Raw perturbed Reeb lengths include small displacements and are not asserted to be integers. There is no passage to an almost category in this step.

There was also a definite overstatement in the displayed chain: finite-valued modules cannot equal the entire presentable microsheaf category, which permits infinite microstalks. The final arrow is now an embedding with finite-microstalk image. This correction does not weaken the required existence assertion.

## 6. Ambient induction and the formal conclusion

For the full inclusion of the linking-disk category into the wrapped category, derived left Kan extension preserves values on linking disks. Under [GPS, Theorem 1.1 and Corollary 4.22](https://arxiv.org/abs/1809.08807), these are sheaf microstalks. Thus the object is a genuine ambient sheaf F, not only a quotient-category object. Its ordinary stalks may be infinite or derived. Over F_2, a graded rank-one micro-local system is necessarily k_S.

The final formal argument is short and does not use any period-parameter enhancement. Let m = k_S. If mu F = m and Gm = Q, the unit gives

\[
s:m\longrightarrow\mu Q,
\qquad \varepsilon_m s=\operatorname{id}_m.
\]

Since H^0(mu Q) = m, the composite with the canonical truncation mu Q -> m is an automorphism. It can be inverted to split the truncation triangle. Therefore alpha = 0. This part is a valid adjunction argument, not a claim that Q itself is microlocally simple.

## 7. The algebraic-geometric tail and test models

Full mod-two vanishing gives R = 2a in integral H^2. The integral (1,1) theorem supplies a line bundle with class a, and divisibility of Pic^0 supplies an actual square root L of omega_{S/X}, including the torsion issue. Purity plus smoothness and finiteness gives finite flatness.

The Lagrangian normal sequence gives p_1(S) = pi* p_1(X). The surface Todd formula therefore gives Td(S)/pi*Td(X) = exp(-R/2). GRR cancels this against ch(L) = exp(R/2), yielding ch(pi_*L) = r. The generic Higgs algebra on a connected component is its function field, so a rank-one spectral module has no proper invariant subspace of intermediate rank. This proves Higgs stability for every polarization; componentwise slope zero gives polystability in the disconnected case.

Three independent sanity checks were used:

- The one-front circle model gives P_0 = A[z]/(z-2), Q = A[z]/(2,z), G_k(k) = Q, and mu_k Q = k[1] plus k. In particular Q is not the desired simple quantization.
- A nontrivial sign gerbe on S^2 obstructs gluing the local A/4 extensions and gives a nonsplit Postnikov class. It is not an actual representation example and does not have the full free ambient lattice input.
- A smooth double spectral curve times a second curve gives E = A plus A^{-1}, pulled back from the first curve for a theta characteristic A. Its zero rational Chern classes and Higgs stability check the half-canonical sign and the stability mechanism.

The four revised TeX files compile without remaining warnings or undefined references. Compilation checks the artifact, not the proof. The user manuscript `esbt2.tex` was not edited.
