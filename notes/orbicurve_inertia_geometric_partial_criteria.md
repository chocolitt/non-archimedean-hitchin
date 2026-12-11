# Geometric partial criteria for the orbicurve inertia inequality

Date: 2026-09-05.

We investigate the local inequality left in [the arbitrary-rank orbicurve criterion](arbitrary_rank_orbicurve_local_inertia_criterion.md). Let \(K\) be a characteristic-zero non-Archimedean local field, let \(U\in\mathrm{GL}_r(K)\) satisfy \(U^m=1\), and suppose
\[
 u:\Delta_z\longrightarrow\mathcal B(\mathrm{GL}_r,K),
 \qquad u(\zeta_m z)=Uu(z),
\]
is a harmonic map. Write \(w=z^m\), and write its invariant characteristic differentials downstairs as \(b_k(w)(dw/w)^k\).

If the eigenvalue multiplicities of \(U\) are \(m_j\), define
\[
 \gamma_k=\min\{h:\sum_j\min(h,m_j)\geq k\}.
\]
The desired assertion is
\[
 \operatorname{ord}_w b_k\geq\gamma_k.
 \tag{1}
\]
The following sufficient case uses the actual harmonic map but no arithmetic microsupport assertion.

## 1. An invariant apartment supplies the required holomorphic symbol

**Proposition.** If the image germ of \(u\) is contained in an apartment preserved by \(U\), then (1) holds, in every residue characteristic. More precisely, there is an honest holomorphic equivariant complex Higgs bundle on the uniformizing disk with the same characteristic differentials and the characteristic-zero inertia representation obtained from \(U\).

**Proof.** Choose a basis \(e_1,\ldots,e_r\) defining the apartment. Its stabilizer is the normalizer of the corresponding diagonal torus, so
\[
 Ue_i=d_i e_{\sigma i}
\]
for a permutation \(\sigma\) and scalars \(d_i\in K^\times\). In the additive-norm model write the coordinate functions of \(u\) as \(h_i(z)=u(z)(e_i)\). They are ordinary real harmonic functions. Indeed the map is harmonic with values in this Euclidean apartment; competitors in the apartment are among its building-valued competitors.

Norm equivariance gives
\[
 h_{\sigma i}(\zeta_m z)+\operatorname{val}(d_i)=h_i(z).
\]
Taking the holomorphic derivatives \(\lambda_i(z)\,dz=2\partial h_i\), with the normalization used for the building differential, yields
\[
 \zeta_m\lambda_{\sigma i}(\zeta_m z)=\lambda_i(z).
 \tag{2}
\]
Only the permutation remains after differentiation.

Choose a complex embedding of the finitely generated field containing the entries of \(U\), and let \(U_{\mathbb C}\) be the resulting finite-order monomial matrix. Consider the trivial holomorphic bundle on \(\Delta_z\), with inertia action \(U_{\mathbb C}\), and the diagonal Higgs field
\[
 \Phi=\operatorname{diag}(\lambda_1,\ldots,\lambda_r)\,dz.
\]
Equation (2) is exactly its equivariance:
\[
 \zeta_m\Phi_{\rm mat}(\zeta_m z)
   =U_{\mathbb C}\Phi_{\rm mat}(z)U_{\mathbb C}^{-1}.
\]
Thus this is a holomorphic orbifold Higgs bundle, with the same spectrum as \(u\) and the original characteristic-zero eigenvalue multiplicities. Its associated logarithmic field downstairs is strongly parabolic. The determinant-permutation proof in Section 1 of the earlier note gives (1).

Repeated coordinate functions cause no difficulty. Neither generic distinctness nor smoothness of the resulting spectral curve is used. There is also no reduction-modulo-the-residue-prime step in this proof.

This proposition is deliberately stated for an **invariant apartment**. The weaker assertion that \(u\) is regular at the center means only that some apartment contains the image germ. It does not assert that inertia preserves that apartment. A finite-order elliptic element can fix a vertex outside its invariant apartments, particularly in wild residue characteristic. We therefore do not promote the proposition to all regular germs.

## 2. A scalar-action case and a growth criterion

If \(U\) is scalar, its action on the enlarged building is the identity, since finite order implies zero valuation. Hence \(u\) is invariant under \(z\mapsto\zeta_m z\) and descends to a continuous map \(v\) on the coarse disk. This descended map is harmonic. A competitor for \(v\) lifts to an invariant competitor for \(u\), and the two-dimensional Dirichlet energy upstairs is \(m\) times the energy downstairs. The branch point does not affect that formula: it has zero Sobolev capacity, and the maps have finite energy. Thus the descended building differentials are holomorphic, giving the stronger bound \(\operatorname{ord}_w b_k\geq k\). This is (1) when all inertia eigenvalues coincide.

One can also isolate the exact analytic growth estimate that would suffice, independently of a sheaf construction. Suppose the spectral eigenvalues on a punctured disk satisfy
\[
 |\lambda_i(z)|\leq C|z|^{a-1}
 \tag{3}
\]
for all branches and some \(a\geq1\). Their \(k\)-th elementary symmetric function is \(O(|z|^{k(a-1)})\). Since \(m^k b_k(z^m)=z^k a_k(z)\), holomorphicity gives
\[
 \operatorname{ord}_w b_k\geq \left\lceil ka/m\right\rceil.
 \tag{4}
\]
Consequently (1) follows whenever \(\lceil ka/m\rceil\geq\gamma_k\) for every \(k\) under consideration. This is a sufficient growth test, not a claim that the harmonic-map order automatically supplies the required value of \(a\).

## 3. Why a Puiseux change of variable does not settle the zero cluster

After a finite ramified cover \(z=t^N\), the roots of a holomorphic characteristic polynomial can be written as convergent Puiseux branches. This splits the spectral eigenforms formally or analytically. It does not split the original \(K\)-representation or produce invariant apartments for the actual map.

There is a second, distinct issue with iteratively removing a common vanishing factor. The pulled-back one-form is
\[
 \lambda_i(t^N)\,N t^{N-1}\,dt.
\]
Dividing by a power of \(t\) may expose a nonzero leading spectral cluster, but such division is not a change of the domain coordinate and is not a target-building isometry. No harmonic-map operation realizing that divided differential has been established. Accordingly, the nonzero-fiber freeness lemma from Section 6 of the earlier note cannot simply be reapplied after this formal division.

For an inertia-fixed irreducible normalized spectral branch, one does obtain a useful congruence. Choose its parameter \(t\) so that inertia acts by \(t\mapsto\xi t\). If
\[
 z(t)=c t^e+\cdots,\qquad \lambda(t)=d t^a+\cdots,
 \quad c,d\ne0,
\]
then \(\xi^e=\zeta_m\) and \(\xi^a=\zeta_m^{-1}\). The action on the branch has order \(m\), so \(\xi\) is primitive, \(\gcd(e,m)=1\), and
\[
 a+e\equiv0\pmod m.
\]
Thus its primitive \(\int\lambda\,dz\) starts in an inertia-invariant degree. This follows from the spectral geometry alone and contains no information about the multiplicities \(m_j\) in the original representation. It cannot by itself prove (1).

## 4. What the available regularity results do and do not supply

[Gromov–Schoen, Theorems 6.3–6.4](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf) give intrinsic differentiability, the order gap, local splitting at order-one points, and a singular-set codimension bound. None of these statements identifies the characteristic-zero inertia representation with the successive vanishing spectral clusters.

A more recent primary result, [Breiner–Dees, Theorem 1.1](https://arxiv.org/pdf/2604.16608), proves that the order of a surface-to-building harmonic map is rational with denominator dividing the order of the finite Weyl group. Their Lemma 2.12 also gives finite-apartment containment for a homogeneous tangent map. These facts control the metric homogeneity. They do not produce an inertia-invariant apartment for the original germ, nor retain the eigenvalue multiplicities of \(U\) while passing through a sequence of zero clusters.

The resulting precise gap is an inertia-sensitive description of those clusters. One needs either a geometric operation on actual harmonic maps that exposes each successive leading cluster while preserving its representation data, or an equivariant local sheaf/coherent comparison that retains the same information. Neither follows from Puiseux splitting or the metric order spectrum alone.
