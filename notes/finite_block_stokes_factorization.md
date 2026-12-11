# Finite Stokes factorization for ordered Milnor blocks

The following algebraic construction answers the local factorization
question. It applies to any acyclic, transitive pattern of allowed matrix
entries. In particular it applies to the block algebra in the question,
provided that algebra is closed under composition.

## 1. The input and the factorization theorem

Let \(V=\bigoplus_a V_a\), and choose a basis in each block. Number the
resulting basis vectors \(1,\ldots,r\) in a way compatible with the
acyclic order of the blocks. Let \(R\) be a commutative ring, and let
\[
 N=\bigoplus_{(i,j)\in\mathcal R} R E_{ij},\qquad i<j,
\]
where the set of allowed roots \(\mathcal R\) is transitive:
if \((i,k),(k,j)\in\mathcal R\), then \((i,j)\in\mathcal R\).
There are no roots within an individual block. Set \(G=1+N\).

Let \(\sigma\) be any fine total order on the basis vectors. Write
\(i<_\sigma j\) when \(i\) precedes \(j\) in this order, and define
\[
 N_+^\sigma=\bigoplus_{\substack{(i,j)\in\mathcal R\\i<_\sigma j}}RE_{ij},
 \qquad
 N_-^\sigma=\bigoplus_{\substack{(i,j)\in\mathcal R\\j<_\sigma i}}RE_{ij}.
\]
Both are subalgebras. Put \(G_\pm^\sigma=1+N_\pm^\sigma\).

**Theorem.** Multiplication is a polynomial bijection
\[
 G_-^\sigma\times G_+^\sigma\longrightarrow G.
\]
Consequently each \(U\in G\) has a unique factorization
\[
 U=L_\sigma P_\sigma,\qquad
 L_\sigma\in G_-^\sigma,\quad P_\sigma\in G_+^\sigma.
 \tag{1}
\]
No nonconstant scalar needs to be inverted.

**Proof and algorithm.** Work by increasing \(j-i\) in the original
acyclic numbering. The equation \(U=LP\) in position \((i,j)\) is
\[
 U_{ij}=L_{ij}+P_{ij}+\sum_{i<k<j}L_{ik}P_{kj}.
 \tag{2}
\]
All entries in the sum have already been determined. Exactly one of
\(L_{ij},P_{ij}\) is permitted by \(\sigma\), so assign it the value
\[
 U_{ij}-\sum_{i<k<j}L_{ik}P_{kj}
\]
and set the other to zero. At a disallowed root the sum vanishes:
any nonzero term would imply that root is allowed by transitivity.
This proves existence, uniqueness, and polynomial dependence.

For entries \(t^{n_{ab}}\operatorname{Hom}(V_b,V_a)\) with
\(n_{ab}=\nu_a-\nu_b\), first conjugate by
\(D=\bigoplus_a t^{\nu_a}I_{V_a}\). The theorem applies to \(D^{-1}UD\).
Restoring \(D\) replaces elementary shears by
\[
 x_{ij}(c)=I+t^{n_{a(i)a(j)}}cE_{ij}.
 \tag{3}
\]
The identities below are unchanged. Their coefficients mean normalized
coefficients after removing the indicated monomial.

## 2. An adjacent swap gives exactly one root shear

Suppose two adjacent indices exchange positions in \(\sigma\), producing
\(\sigma'\). If there is no allowed root between them, the two
factorizations are identical.

Otherwise write the allowed root as \(\alpha=(i,j)\), with \(i<j\) in
the original acyclic numbering. All other roots retain their signs.

If \(\alpha\) moves from positive to negative, put
\[
 c=(P_\sigma)_{ij}.
\]
Then
\[
 L_{\sigma'}=L_\sigma x_{ij}(c),\qquad
 P_{\sigma'}=x_{ij}(-c)P_\sigma.
 \tag{4}
\]
Indeed, the second expression has its \((i,j)\) entry removed and
belongs to \(G_+^{\sigma'}\); the first belongs to \(G_-^{\sigma'}\).
Their product remains \(U\), so uniqueness proves the formula.

If \(\alpha\) moves from negative to positive, put
\(c=(L_\sigma)_{ij}\). Then
\[
 L_{\sigma'}=L_\sigma x_{ij}(-c),\qquad
 P_{\sigma'}=x_{ij}(c)P_\sigma.
 \tag{5}
\]
Over \(\mathbf F_2\) the two signs coincide.

Thus the frame transition
\[
 T_{\sigma,\sigma'}=L_\sigma^{-1}L_{\sigma'}
 \tag{6}
\]
is a single root shear. If column frames are written
\(e_\sigma=eL_\sigma\), their relation is
\(e_{\sigma'}=e_\sigma T_{\sigma,\sigma'}\); section coordinates transform
by \(T_{\sigma,\sigma'}^{-1}\), also a single root shear.

The opposite expression \(L_{\sigma'}L_\sigma^{-1}\) is a conjugate
of the root shear and can have several nonzero entries. The convention
in (6) is essential.

Equivalently, for chamber gauges acting on the left, choose
\(g_\sigma=L_\sigma^{-1}\). Then
\[
 g_{\sigma'}g_\sigma^{-1}
    =L_{\sigma'}^{-1}L_\sigma
    =T_{\sigma,\sigma'}^{-1}
\]
is a single root shear in the unchanged block-thimble coordinates.

## 3. Rank three and the scattering coefficient

Take
\[
 U=
 \begin{pmatrix}
 1&a&c\\0&1&b\\0&0&1
 \end{pmatrix}.
\]
The two chains of adjacent swaps from \(123\) to \(321\) give
\[
 \begin{aligned}
 123\to213\to231\to321:
 &\quad x_{12}(a)\,x_{13}(c-ab)\,x_{23}(b),\\
 123\to132\to312\to321:
 &\quad x_{23}(b)\,x_{13}(c)\,x_{12}(a).
 \end{aligned}
\]
Both products equal \(U\), so
\[
 x_{12}(a)x_{13}(c-ab)x_{23}(b)
   =x_{23}(b)x_{13}(c)x_{12}(a).
 \tag{7}
\]
Over \(\mathbf F_2\), \(c-ab=c+ab\). In particular, the wall
coefficient is generally an entry of a factor of \(U\), not the
corresponding entry of \(U\) itself.

The convention issue already occurs for \(a=b=c=1\) over
\(\mathbf F_2\). At the last swap \(231\to321\), one has
\[
 L_{231}=x_{12}(1),\qquad L_{321}=U.
\]
Then \(L_{231}^{-1}L_{321}=x_{23}(1)\), whereas
\[
 L_{321}L_{231}^{-1}=x_{13}(1)x_{23}(1).
\]

More generally, for any path of adjacent orders,
\[
 T_{\sigma_0,\sigma_1}\cdots T_{\sigma_{m-1},\sigma_m}
    =L_{\sigma_0}^{-1}L_{\sigma_m}.
 \tag{8}
\]
Thus every loop has identity product. This proves all rank-three and
higher compatibility relations without prescribing extra wall
coefficients.

As a check of the convention, the adjacent-swap formulas were tested for
all 64 upper unipotent \(4\times4\) matrices over \(\mathbf F_2\), all
24 fine orders, and all three adjacent swaps: 4,608 checks passed.
The proof above applies in every rank and over every \(R\).

## 4. Intra-block basis changes

Let \(S=\bigoplus_a S_a\) be a blockwise change of basis. If it preserves
the two selected root subalgebras, uniqueness gives
\[
 \begin{aligned}
 L_\sigma(S^{-1}US)&=S^{-1}L_\sigma(U)S,\\
 P_\sigma(S^{-1}US)&=S^{-1}P_\sigma(U)S.
 \end{aligned}
 \tag{9}
\]
More generally the same assertion holds with \(\sigma'\) on the left
if \(S^{-1}N_\pm^\sigma S=N_\pm^{\sigma'}\).

A sufficient local condition is that \(S_a\) mix only basis vectors
having the same comparisons with every external basis vector.
This holds for a Picard–Lefschetz change between two adjacent
same-block critical values away from an external wall: every external
value lies before both or after both. The two vectors therefore have
the same positive/negative selection relative to all external roots.

The matrix representing the fixed endomorphism \(U\) must also be
changed to \(S^{-1}US\). Holding its numerical entries fixed while
changing the thimble basis would instead change the input endomorphism.
The construction uses the given coherent Picard–Lefschetz basis changes;
it does not independently construct those geometric comparisons.

## 5. The resulting local wall assignment

Given a constant \(U\in G\), assign \(L_\sigma\) to each chamber where
the critical imaginary values have fine order \(\sigma\).
Equation (6) assigns one allowed elementary shear to each adjacent
external wall. Equations (8) and (9) supply, respectively, consistency
around multiple-wall intersections and covariance under the stated
intra-block basis changes.

If every element of \(G\) preserves the local lattice by the strict
positive central-action estimate, every factor and every transition
constructed here preserves that lattice as well. The procedure adds
no roots outside \(N\). In particular, when the allowed roots already
have the required positive real action, the external wall supports
are exactly the corresponding equal-imaginary-value loci.

This is a finite local construction for a prescribed total \(U\).
It does not choose the total comparison matrices between different
global neighborhoods or make a nontrivial global descent defect vanish.
