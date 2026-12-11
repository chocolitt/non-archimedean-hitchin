# Witt lifting with handle commutators

Date: 2026-09-05.

The all-prime matrix lifting theorem in [the multiplicative-preprojective note](multiplicative_preprojective_witt_lifting.md) extends to arbitrary normalization genera. The reason is an integral change of coordinates: a handle commutator is an ordinary multiplicative-preprojective loop factor on an open matrix locus. This note proves the reduction, including the full differential-cokernel statement, and specifies its geometric scope.

## 1. The relations and the integral change of coordinates

Fix a finite quiver \(Q\), free vertex modules \(V_i=R^{d_i}\) over a commutative ring \(R\), and the doubled-arrow matrices \(X_a\). Write
\[
G_a=I+X_aX_{a^*},\qquad
\epsilon(a)=1,\quad\epsilon(a^*)=-1
\]
for an original arrow \(a\). Require all \(G_a\) to be invertible. At each vertex choose \(g_i\) pairs of invertible matrices
\[
A_{i\ell},B_{i\ell}\in\operatorname{GL}(V_i),
\qquad 1\leq\ell\leq g_i.
\]
For a specified order of the factors, impose
\[
\Psi_i=
\left(\prod_{h(a)=i}G_a^{\epsilon(a)}\right)
\prod_{\ell=1}^{g_i}[A_{i\ell},B_{i\ell}]
=q_i I_{V_i},
\qquad [A,B]=ABA^{-1}B^{-1}.
\tag{1}
\]
The handle factors may instead occur in any specified positions among the other factors; the argument preserves their order.

For one handle define two new loop matrices by
\[
x=A,\qquad y=(B-I)A^{-1}.
\tag{2}
\]
Then
\[
I+yx=B,\qquad I+xy=ABA^{-1},
\]
and therefore
\[
(I+xy)(I+yx)^{-1}=[A,B].
\tag{3}
\]
Conversely, given an ordinary doubled loop \((x,y)\) with \(x\) and \(I+yx\) invertible, set
\[
A=x,\qquad B=I+yx.
\tag{4}
\]
Equations (2) and (4) are mutually inverse over every commutative ring.

Add one original loop \(x\), with reverse \(y=x^*\), for each handle. In the ordinary multiplicative-preprojective ordering, place \(x\) immediately before \(x^*\) in the position occupied by its handle. A global order inducing the desired vertex orders exists: each headed arrow contributes a factor at just one vertex, so orders at distinct vertices impose disjoint constraints.

Consequently the representation scheme of (1), over \(\mathbb Z\) with invertible parameters \(q_i\), is isomorphic to the open subscheme of the ordinary multiplicative-preprojective representation scheme for this enlarged quiver on which every added \(x\) is invertible. This is an equality of explicit matrix functors, not just a bijection on field-valued points.

The change of coordinates preserves morphisms. Indeed an intertwiner for \(A,B\) intertwines \(A^{-1}\) and \((B-I)A^{-1}\); conversely an intertwiner for \(x,y\) intertwines \(x,I+yx\). It therefore preserves endomorphism algebras and the Schur condition.

## 2. The differential in every characteristic

Let \(k\) be any field and let \(P\) be a solution of (1). Normalize the relation derivative by
\[
D_P(\dot P)_i=q_i^{-1}(d\Psi_i)_P(\dot P).
\]
Its target is \(\mathfrak g=\bigoplus_i\operatorname{End}_k(V_i)\). Use the nondegenerate pairing
\[
\langle F,H\rangle=\sum_i\operatorname{tr}(F_iH_i).
\]
This pairing is nondegenerate in every characteristic, irrespective of the vertex dimensions.

**Differential lemma.** Under this pairing,
\[
\operatorname{Ann}(\operatorname{im}D_P)
=\operatorname{End}(P)\subseteq\mathfrak g.
\tag{5}
\]
In particular \((\operatorname{coker}D_P)^*\cong\operatorname{End}(P)\). It is the dual of the cokernel that is identified naturally with the endomorphisms; no nondegeneracy of the trace restricted to \(\operatorname{End}(P)\) is asserted.

**Proof.** By the open change of coordinates it suffices to consider the ordinary multiplicative moment map \(\Phi\) on the enlarged quiver. Its ambient tangent space is unchanged by imposing the open invertibility conditions.

The trace calculation in [Crawley-Boevey–Shaw, Section 6, with Lemma 3.3](https://arxiv.org/pdf/math/0404186) proves that an element \(\theta\) annihilating \(d\Phi\) satisfies
\[
(q_i\theta_i)_i\in\operatorname{End}(P).
\]
For clarity, their derivative kernel first gives intertwining for the transformed arrows \(\ell_aX_ar_{a^*}\), where \(\ell_a,r_a\) are the products before and after the factor indexed by \(a\). Lemma 3.3 proves that these transformed arrows, with the required inverses, generate the same represented algebra. Thus they give actual endomorphisms of \(P\).

Conversely, if \(F\in\operatorname{End}(P)\), it commutes with all vertex factors and their prefixes. Pairing \(F\) with the normalized product derivative consequently removes the prefix conjugations. The two contributions from an original arrow and its reverse cancel. This uses only
\[
G_a^{-1}X_a=X_aG_{a^*}^{-1},
\qquad F_{h(a)}X_a=X_aF_{t(a)},
\]
and cyclicity of the rectangular trace. Thus \(F\) annihilates \(D_P\). The normalization sends \(F\) to \(\theta_i=q_i^{-1}F_i\) for the unnormalized derivative, proving (5).

The cited matrix argument has no characteristic-zero hypothesis. Its statement over algebraically closed fields descends to any field, since the derivative and endomorphism spaces are kernels and cokernels of finite matrices and commute with field extension. \(\square\)

If \(P\) is Schur, meaning \(\operatorname{End}(P)=k\), and the dimension vector is nonzero, (5) becomes
\[
\operatorname{im}D_P
=\left\{(H_i):\sum_i\operatorname{tr}(H_i)=0\right\}.
\tag{6}
\]
The trace functional is nonzero even when \(p\) divides every nonzero vertex dimension: a matrix unit still has trace one.

## 3. Actual Witt lifts and positive dimension-vector transfer

**Theorem.** Let \(k\) be a finite field of any characteristic \(p\), and choose \(q_i\in k^\times\).

1. Every Schur representation \(P\) of (1) lifts to a representation on free vertex modules over \(W(k)\), reducing to the prescribed \(P\), with parameters the Teichmüller lifts \([q_i]\).
2. The semisimplification of every finite-dimensional representation of (1) has such a free lift. In particular there is a complex representation with the same vertex dimension vector and the corresponding characteristic-zero parameters.

**Proof of the first assertion.** Either apply the ordinary lifting theorem through (2), observing that an added loop matrix remains invertible whenever its reduction is invertible, or argue directly as follows.

The identity
\[
\prod_i\det\Psi_i=1
\tag{7}
\]
holds over every commutative ring. Opposite edge factors cancel after taking determinants, and every commutator has determinant one. A solution therefore implies \(\prod_iq_i^{d_i}=1\); multiplicativity of Teichmüller lifting gives the exact identity \(\prod_i[q_i]^{d_i}=1\).

Suppose a lift has been constructed modulo \(p^n\), and lift its matrices arbitrarily modulo \(p^{n+1}\). Write the relation defects as
\[
\Psi_i=[q_i](I+p^nH_i)\pmod{p^{n+1}}.
\]
Equation (7) forces \(\sum_i\operatorname{tr}H_i=0\). By (6) a correction of the matrices by \(p^n\dot P\) kills all defects. All handle matrices and required factors remain invertible. Iteration and completeness give the prescribed lift over \(W(k)\). No division by a dimension or by \(p\) occurs.

For the second assertion, let \(S\) be a simple constituent over \(k\). Its finite endomorphism division ring is a finite field \(k'\). Regard its vertex spaces and arrows as \(k'\)-linear. It is then Schur over \(k'\), so the first assertion lifts it over \(W(k')\). Restriction of scalars gives a free lift over \(W(k)\) reducing to \(S\). The Teichmüller parameters are compatible with this unramified extension.

Taking direct sums lifts the semisimplification. The invertible handle operators remain invertible on simple subquotients; equivalently, the inverses are included in the represented algebra. Finally the finitely many matrix entries in the fraction field generate a finitely generated characteristic-zero field, which embeds in \(\mathbb C\). \(\square\)

The second assertion preserves the dimension vector, not an arbitrary specified nonsimple extension or fixed handle monodromy matrices. The first assertion allows all handles to deform while fixing their reductions and the scalar parameters.

## 4. The verified geometric model, and its limit

[Bezrukavnikov–Kapranov, Definition 5.1 and Theorem 5.3](https://arxiv.org/pdf/1506.07050), give precisely relations of the form (1) for twisted microlocal sheaves on a compact nodal complex curve. The vertex genera are the genera of the normalization components. For a twisting line bundle of component degrees \(e_i\), their parameters are \(q_i=q^{e_i}\). Their coefficient field \(k\) is arbitrary.

Thus the matrix theorem applies to their general compact nodal-curve model, including positive-genus normalization components. It removes the rational-normalization restriction from the application discussed in Section 6 of the earlier note.

To use the prescribed-object lifting assertion in a separate microlocal problem, one still needs a verified integral realization of this matrix model and its support tests. If those tests are perfect integral complexes, with reduced microstalks concentrated in their specified degrees, a free lift preserves their ranks and vanishing by the minimal-complex argument in [the mixed-characteristic diagram criterion](mixed_characteristic_diagram_lifting_criterion.md). For semisimplification one additionally needs vertex dimensions to encode the desired microranks in the allowed category, or a verified perverse-category argument preserving the characteristic cycle.

Nothing here identifies an arbitrary singular spectral surface, its arithmetic norm-filtration object, or its characteristic-zero quantization category with this nodal-curve model. Those comparisons remain separate geometric assertions.
