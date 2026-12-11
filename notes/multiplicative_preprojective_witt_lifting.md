# Witt lifting for multiplicative preprojective representations

Date: 2026-09-05.

This note proves an all-prime coefficient-lifting theorem in a specified matrix model. It also gives a countertest to identifying a Verdier-dual-unit trace with an ordinary determinant trace on a singular surface. Neither statement identifies the general arithmetic spectral category with the matrix model.

## 1. The ordered multiplicative relations

Let \(Q\) be a finite quiver, with vertex set \(I\). For each arrow \(a\), let \(t(a)\) and \(h(a)\) be its tail and head. Its double \(\overline Q\) contains a reverse arrow \(a^*\), with \((a^*)^*=a\). Set
\[
\epsilon(a)=1\quad(a\in Q),\qquad
\epsilon(a^*)=-1\quad(a\in Q),
\]
and fix a total order on \(\overline Q\).

For a commutative ring \(R\), take free vertex modules \(V_i=R^{d_i}\), and arrow matrices
\[
X_a:V_{t(a)}\longrightarrow V_{h(a)}.
\]
Require all matrices
\[
G_a=I_{V_{h(a)}}+X_aX_{a^*}
\]
to be invertible. Define the ordered moment map
\[
\Phi_i(X)=
\prod_{\substack{a\in\overline Q\\h(a)=i}}^{\text{fixed order}}
G_a^{\epsilon(a)}.
\tag{1}
\]
For prescribed units \(q_i\in R^\times\), the multiplicative preprojective relations are
\[
\Phi_i(X)=q_iI_{V_i}\qquad(i\in I).
\tag{2}
\]
Loops cause no exception: both ordered factors at the same vertex remain in (1). Zero-dimensional vertices can be omitted.

These are the matrix relations of [Crawley-Boevey–Shaw, Definition 1.2](https://arxiv.org/pdf/math/0404186). We use this explicit presentation over general rings, without assuming an unspecified coefficient extension of a geometric category.

## 2. An integral determinant identity

For rectangular matrices \(A,B\) of complementary sizes,
\[
\det(I+AB)=\det(I+BA)
\]
over every commutative ring. Apply this to \(X_a,X_{a^*}\). Taking determinants removes the ordering issue, and the contributions from \(a\) and \(a^*\) cancel. Thus identically on the open matrix space where the factors are invertible,
\[
\prod_{i\in I}\det\Phi_i(X)=1.
\tag{3}
\]
Every solution of (2) consequently satisfies
\[
q^d:=\prod_i q_i^{d_i}=1.
\tag{4}
\]
No characteristic restriction or division by a dimension appears.

## 3. The differential at a Schur representation

Let \(k\) be a field and let \(X\) solve (2). Call \(X\) **Schur** if its endomorphisms as a representation of the algebra (2) are exactly \(k\). Schur is the hypothesis; simplicity is sufficient over an algebraically closed field but is not required.

Normalize the derivative of (1) at \(X\) by
\[
D_X(Y)_i=q_i^{-1}(d\Phi_i)_X(Y).
\]
It is a linear map from the direct sum of all arrow-matrix spaces to
\[
\mathfrak g=\bigoplus_i\operatorname{End}_k(V_i).
\]
Differentiating (3) gives
\[
\operatorname{im}D_X
\subseteq\ker\!\left(\mathfrak g
\xrightarrow{\operatorname{Tr}}k\right),
\qquad
\operatorname{Tr}((B_i))=\sum_i\operatorname{tr}(B_i).
\tag{5}
\]

**Differential lemma.** If \(X\) is Schur and has nonzero dimension vector, equality holds in (5).

The proof of [Crawley-Boevey–Shaw, Theorem 1.10, Section 6](https://arxiv.org/pdf/math/0404186) computes the dual of the moment-map derivative by matrix trace pairings. Its kernel identifies, after invertible changes of coordinates and the factors \(q_i\), with the representation endomorphisms. At a Schur point the derivative therefore has cokernel dimension one. The trace functional in (5) is nonzero: a single matrix unit at any nonzero vertex has trace one. The inclusion in (5) is consequently equality.

This calculation works in every characteristic. The source uses an algebraically closed field in stating its variety theorem; its characteristic-zero restriction begins only in Section 7. For a Schur representation over a nonclosed field, endomorphisms are the kernel of a finite matrix and commute with field extension. It remains Schur after algebraic closure, so the differential assertion descends to the original field. In particular no condition such as \(p\nmid\sum_i d_i\) is needed.

## 4. The lifting theorem

**Theorem.** Let \(k\) be a finite field of characteristic \(p\), let \(q_i\in k^\times\), and let \(X\) be a Schur representation of (2). Let \(\mathcal O=W(k)\) and let \(\widetilde q_i\in\mathcal O^\times\) be the Teichmüller lifts. Then there are matrices over \(\mathcal O\), on vertex modules \(\mathcal O^{d_i}\), reducing to the prescribed \(X\) and satisfying
\[
\Phi_i(\widetilde X)=\widetilde q_iI_{V_i}.
\tag{6}
\]

More generally, the same proof works over a complete DVR with residue field \(k\) for any chosen lifts of the parameters satisfying the exact identity \(\prod_i\widetilde q_i^{d_i}=1\).

**Proof.** Identity (4) holds for the original representation. Teichmüller lifting is multiplicative, so
\[
\prod_i\widetilde q_i^{d_i}=1
\tag{7}
\]
holds exactly in \(\mathcal O\).

Suppose compatible arrow matrices have been chosen modulo \(\pi^n\), satisfying (6), where \(\pi\) is the uniformizer. Lift them arbitrarily modulo \(\pi^{n+1}\). All required inverses still exist, because their reductions are invertible. Write their relation defects as
\[
\Phi_i(\widehat X)
=\widetilde q_i(I+\pi^nB_i)\pmod{\pi^{n+1}},
\qquad B_i\in\operatorname{End}_k(k^{d_i}).
\tag{8}
\]
Since \(2n\ge n+1\), equations (3), (7), and (8) imply
\[
1=\prod_i\det\Phi_i(\widehat X)
=1+\pi^n\sum_i\operatorname{tr}(B_i)
\pmod{\pi^{n+1}}.
\]
Thus \(\operatorname{Tr}(B)=0\). By the differential lemma there are arrow matrices \(Y_a\) over \(k\) with
\[
D_X(Y)=-B.
\]
Replacing \(\widehat X_a\) by \(\widehat X_a+\pi^nY_a\) kills every defect in (8). The derivative used at every stage is the same derivative at the original residue representation. This constructs a lift modulo \(\pi^{n+1}\) of the previously chosen lift modulo \(\pi^n\).

Starting with \(X\), induction and completeness give (6) over \(\mathcal O\). There are finitely many matrices; their compatible entries converge, and the relations, including invertibility, hold in the limit. \(\square\)

The nonzero scalar obstruction **space** has not vanished. Instead, the exact determinant identity forces the actual defects into the image of the linearized relation map. This is the precise positive mechanism that a trace argument would need.

## 5. A positive dimension-vector transfer for arbitrary representations

**Corollary.** Every finite-dimensional representation of (2) over finite \(k\) has a characteristic-zero representation with the same dimension vector and Teichmüller-lifted parameters. More precisely, its semisimplification admits a vertexwise free lift over \(W(k)\).

To prove this, decompose the semisimplification into simple \(k\)-representations. The endomorphism division ring of a simple finite-dimensional representation over finite \(k\) is a finite field \(k'\). Its action makes every vertex space a \(k'\)-vector space and all arrow maps \(k'\)-linear. The representation is Schur over \(k'\).

Apply the theorem over \(W(k')\). The Teichmüller parameters there are the images of those in \(W(k)\). Restriction of scalars along the finite unramified extension \(W(k')/W(k)\) gives free vertex modules whose reduction is the original simple \(k\)-representation. Direct sums give the claimed lift of the semisimplification. Passing to the fraction field, the finitely many matrix entries lie in a finitely generated characteristic-zero subfield, which embeds in \(\mathbb C\).

This corollary preserves vertex dimensions. It does not assert that an arbitrary nonsimple representation itself lifts, or that its semisimplification preserves additional fixed boundary data or arbitrary microlocal tests.

## 6. What this would give in a verified microlocal model

[Bezrukavnikov–Kapranov, Theorem 4.3](https://arxiv.org/pdf/1506.07050) identify suitable categories of twisted microlocal sheaves on compact nodal curves with multiplicative preprojective representation categories when all component normalizations are \(\mathbb P^1\). This makes (1) a meaningful geometric model, rather than an arbitrary matrix construction. Their curve setting is not automatically a model for an arbitrary singular Lagrangian surface, or for its arithmetic norm-filtration object.

For a **specified Schur object** in a verified integral finite microlocal model, the theorem provides the actual fixed-rank matrix lift. If all required support and microstalk tests are perfect integral tests whose reduced results are concentrated in one degree, their generic results have exactly the same ranks and degrees: evaluate the tests on the free lift and use the minimal-complex argument in [the mixed-characteristic diagram criterion](mixed_characteristic_diagram_lifting_criterion.md#1-flat-diagram-lifts-preserve-pure-microlocal-tests-automatically).

For the dimension-vector corollary, one needs a model in which these dimensions really encode the desired microranks and the category itself enforces the permitted microsupport. Alternatively, semisimplification inside the verified perverse microlocal category preserves its characteristic cycle by exactness and positivity. Semisimplifying an arbitrary ordinary diagram need not preserve a microsupport constraint.

The theorem does not lift unspecified extra framings or boundary monodromy matrices. Such conditions are additional relations in a relative deformation problem and can shrink the available correction space \(D_X\). The parameters \(q_i\) in (2) are fixed; all other arrow data are allowed to deform.

## 7. The Verdier-dual-unit trace need not be an ordinary trace

Here is a separate countertest concerning the scalar quotient in [the stratified obstruction note](stratified_microlocal_deformation_obstructions.md).

Assume \(K[2]\) has a specified Verdier self-duality and \(u:k_Y\to K\) is its unit. Dualizing \(u\) yields a map
\[
\operatorname{tr}_D:K\longrightarrow\omega_Y[-4],
\tag{9}
\]
where \(\omega_Y=D_Yk_Y\) is the topological dualizing complex. Applying \(i^!\) along a smooth singular curve \(C\), and using \(i^!\omega_Y=\omega_C=k_C[2]\), gives the degree-two scalar quotient
\[
\mathcal H^2(i^!K)|_C\longrightarrow k_C.
\]
Thus the natural target before taking the relative residue is the dualizing complex. It need not be the constant sheaf.

For an explicit example take
\[
Y=\{xy=0\}\subset\mathbb C^3_{x,y,z},\qquad
C=\{x=y=0\},
\]
and let \(\nu:\widetilde Y=Y_1\sqcup Y_2\to Y\) be the normalization. Put \(K=\nu_*k_{\widetilde Y}\), with its coordinatewise algebra structure and diagonal unit.

The surface can also be viewed as the reduced Lagrangian union \(\{xy=0,w=0\}\) in \((\mathbb C^4,dx\wedge dy+dz\wedge dw)\).

This is a constructible unital algebra complex satisfying the sheaf hypotheses of the stratified note: \(K[2]\) is perverse and Verdier self-dual, \(K\) is concentrated in degree zero, and its restriction to each smooth branch is \(k\). At a point of \(C\),
\[
\mathcal A^0=k^2,\qquad
\mathcal Q^2=k^2,\qquad
\mathcal Q^2\longrightarrow k,\quad(s,t)\longmapsto s+t
\]
for the natural normalization self-duality.

There is nevertheless no morphism \(K\to k_Y\) restricting to the ordinary rank-one trace on both smooth branches. Such a morphism at \(C\) would be a linear functional \(k^2\to k\). Compatibility with generization to branch one forces it to be the first coordinate projection, while compatibility with branch two forces it to be the second. These requirements are incompatible. Both objects are ordinary sheaves, so there are no additional degree-zero derived morphisms that evade this argument.

This example is not asserted to be the internal endomorphism complex of an actual arithmetic microsheaf. It proves that the stated sheaf-theoretic self-duality and unit hypotheses alone do not identify (9) with an ordinary determinant trace. Such an identification requires an additional categorical or matrix-model theorem.

Finally, finite-order monodromy by itself is not enough if its order has a \(p\)-part: the relative local-system example with monodromy \(1+p\) over \(\mathbb Z/p^2\) in the stratified note already fails to extend over a deleted smooth divisor. Teichmüller monodromy avoids that particular issue, and in (1) its multiplicativity gives the exact identity (7). No corresponding scalar-obstruction vanishing for the actual arithmetic object on a general singular curve has been established here.
