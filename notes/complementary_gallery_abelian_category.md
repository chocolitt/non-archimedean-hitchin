# Strict morphisms and the abelian category of complementary galleries

5 September 2026.

For a fixed positive block braid containing a full twist, the category
of finite-dimensional complementary galleries is abelian and has
finite length. Every morphism is strict for every flag. This remains
true with repeated primitive packets; the packet dimensions need not
be one.

Two qualifications are essential. The abelian category must allow
varying packet dimensions, including zero dimensions. Furthermore,
semisimplifying a gallery need not make its boundary monodromy
semisimple. Section 6 gives an explicit simple gallery with a
nontrivial unipotent boundary matrix.

## 1. The category and its exact complement condition

Fix a field \(k\), a number \(s\) of strands, and a positive word
\[
                         \beta=\sigma_{i_1}\cdots\sigma_{i_\ell}
 \tag{1}
\]
on those strands. An object of \(\mathcal G_\beta(k)\) is a
finite-dimensional vector space \(V\), together with filtrations
\[
 0=F_{a,0}\subseteq F_{a,1}\subseteq\cdots
                \subseteq F_{a,s}=V
       \qquad(0\leq a\leq\ell),\qquad F_\ell=F_0.
 \tag{2}
\]
At the \(a\)-th crossing, of index \(i=i_a\), all filtration terms
except the \(i\)-th agree. Require
\[
 F_{a-1,i}\cap F_{a,i}=F_{a-1,i-1},\qquad
 F_{a-1,i}+F_{a,i}=F_{a-1,i+1}.
 \tag{3}
\]
Thus the two changing blocks are complementary in their common
quotient. Condition (3), not merely an inequality of two
subspaces, is the adjacency condition.

The block dimensions are allowed to be zero. A crossing of zero
blocks is interpreted by (3); it is not required to be a
nontrivial change of subspaces. The dimensions follow their
strands and, because the gallery closes, are constant around
each cycle of the braid permutation.

A morphism \(f:(V,F)\longrightarrow(V',F')\) is a linear map
satisfying
\[
                             f(F_{a,j})\subseteq F'_{a,j}
                                  \quad\text{for every }a,j.
 \tag{4}
\]
The packet dimensions can vary between objects. Fixing them
numerically gives a moduli problem inside this category, not an
abelian subcategory.

For a pair of filtrations, call (4) **strict** at the term \(j\)
if
\[
                             f(F_j)=\operatorname{im}(f)\cap F'_j.
 \tag{5}
\]

Assume that positive braid relations, possibly together with a
cyclic rotation, transform \(\beta\) into a word containing a
reduced reversal \(\Delta_s\). In particular, this holds for a
positive word divisible by the full twist \(\Delta_s^2\).

## 2. Opposition gives strictness

Let \(E,H\) be opposite block filtrations with reversed ordered
types. Thus
\[
                              E_j\oplus H_{s-j}=V.
 \tag{6}
\]
Allowing zero blocks does not change the formulas. They give
\[
 D_j=E_j\cap H_{s+1-j},\qquad
 V=\bigoplus_{j=1}^sD_j,\qquad
 E_j=\bigoplus_{a\leq j}D_a,\qquad
 H_j=\bigoplus_{a>s-j}D_a.
 \tag{7}
\]

Suppose \(f\) preserves both \(E,H\) and a pair of opposite
target filtrations \(E',H'\). Then \(f(D_j)\subseteq D'_j\).
In these decompositions \(f\) is block diagonal, with rectangular
blocks permitted. Therefore
\[
 \operatorname{im}(f)=\bigoplus_j f(D_j),
 \qquad
 \operatorname{im}(f)\cap E'_j=\bigoplus_{a\leq j}f(D_a)=f(E_j),
 \tag{8}
\]
and similarly for \(H\). Thus every such map is strict for both
opposite filtrations; injectivity or surjectivity is unnecessary.

The reduced reversal segment gives exactly these opposite
endpoint filtrations. The complementary block braid relations
in [positive_braid_flag_gallery_witt_lifts.md, Proposition 4](positive_braid_flag_gallery_witt_lifts.md)
are sums and intersections with inverse constructions of the same
kind. Every linear map preserving the original filtrations
preserves the new sums and intersections; conversely the inverse
construction recovers preservation of every original term.
Thus the rewrites apply to morphisms as well as objects.
These direct-sum formulas remain valid when some blocks are zero.

## 3. Strictness propagates across one complementary swap

Here is the step that cannot be replaced by an assertion about
filtration ranks alone.

Suppose \(F,G\) are two source filtrations differing by the
complementary swap at \(i\), and \(F',G'\) are the corresponding
target filtrations. Let \(f\) preserve all four and be strict
for every term of \(F\). Put
\[
 B=F_{i-1}=G_{i-1},\qquad T=F_{i+1}=G_{i+1},
 \qquad W=T/B,
 \tag{9}
\]
and use primed notation in the target. The common quotient has
the decompositions
\[
 W=A\oplus C,\qquad
       A=F_i/B,\quad C=G_i/B,
 \qquad
 W'=A'\oplus C'.
 \tag{10}
\]
The induced map \(\bar f:W\longrightarrow W'\) preserves both
summands, hence is block diagonal. In particular
\[
                         \bar f(C)=\operatorname{im}(\bar f)\cap C'.
 \tag{11}
\]

Take \(y\in\operatorname{im}(f)\cap G'_i\). Since
\(G'_i\subseteq T'\) and \(f\) is strict for \(T\), choose
\(x\in T\) with \(f(x)=y\). In \(W'\), the class of \(y\)
belongs to \(\operatorname{im}(\bar f)\cap C'\). By (11) it is
the image of a class in \(C\); lift that class to \(z\in G_i\).
Then \(y-f(z)\in B'\cap\operatorname{im}(f)\).
Strictness at \(B\) gives \(b\in B\) with
\(f(b)=y-f(z)\). Consequently \(z+b\in G_i\) maps to \(y\).
This proves strictness at the changed term. All other terms
are common to \(F,G\), so \(f\) is strict for \(G\).

**Strictness theorem.** Every morphism in
\(\mathcal G_\beta(k)\), under the reversal hypothesis of
Section 1, is strict for every filtration.

**Proof.** If a reversal segment is present, Section 2 supplies
strictness at its initial endpoint. Section 3 propagates
strictness successively around the closed gallery. If a rewrite
is needed first, perform it on source and target and on the
morphism. The rewritten gallery is strict. Each elementary
inverse braid move replaces one minimal block-reordering path
by another; its intermediate filtrations are direct sums of
the canonical common blocks determined by its endpoints.
These decompositions are taken in the common quotient for
that move. The morphism is block diagonal there, hence strict
on the intermediate quotient terms as in (8). Strictness
at the common outer terms lifts this back to the ambient
filtration terms by the argument of Section 3. Commuting crossings
have independent blocks and the same conclusion. Reversing
the finite rewrite sequence proves strictness at every
original term. \(\square\)

Equivalently, one may transfer strictness back through a
sum/intersection description after noting that a map strict
for opposite endpoint flags is block diagonal on their
canonical summands. Merely preserving arbitrary sums and
intersections would not itself imply strictness.

## 4. Kernels, cokernels, and finite length

**Theorem.** Under the same reversal hypothesis,
\(\mathcal G_\beta(k)\) is a \(k\)-linear abelian category.
The forgetful functor to finite-dimensional vector spaces is
faithful and exact. Every object has finite length.

**Proof.** Direct sums are termwise and obey (3). For a
morphism \(f\), equip \(K=\ker f\) with the filtrations
\[
                              K_{a,j}=K\cap F_{a,j}.
 \tag{12}
\]
Equip \(Q=\operatorname{coker}f\) with the filtrations
\[
                    Q_{a,j}=(F'_{a,j}+\operatorname{im}f)/
                                             \operatorname{im}f.
 \tag{13}
\]
These inherit the common outer terms at a crossing.

Strictness at all source and target terms makes passing to a
filtration subquotient exact. In the common crossing quotient
the map is the block-diagonal map in (10). Its kernel and
cokernel are respectively
\[
 \ker(\bar f|_A)\oplus\ker(\bar f|_C),\qquad
 \operatorname{coker}(\bar f|_A)\oplus
                       \operatorname{coker}(\bar f|_C).
 \tag{14}
\]
Thus (12)--(13) satisfy the complement condition (3), with
possibly zero blocks. This proves that the ordinary linear
kernel and cokernel are objects of the gallery category and
have the requisite universal properties.

The coimage and image are the same underlying vector space
with the same filtrations, precisely by (5). Hence the
canonical coimage-to-image map is an isomorphism, proving
abelianness and exactness of the forgetful functor.

Any proper subobject has strictly smaller ambient vector-space
dimension. Therefore an increasing or decreasing strict chain
has length at most \(\dim_kV\), and a composition series exists.
The zero vector space is the only object of dimension zero.
\(\square\)

For each strand position at each sector the functor
\[
                            F\longmapsto F_{a,j}/F_{a,j-1}
 \tag{15}
\]
is exact. It follows that every packet dimension is additive
in short exact sequences and is preserved by semisimplifying
the gallery.

## 5. What happens to the boundary representation

Use the canonical block version of the quotient transport (2)
in [closed_gallery_prescribed_monodromy_witt_lifts.md](closed_gallery_prescribed_monodromy_witt_lifts.md):
at a block crossing, the old block maps to the new quotient
and the old quotient maps inversely to the new block.
For a cycle \(C\) of the strand permutation, this gives a
finite-dimensional vector space with an invertible monodromy,
that is, a representation of \(k[t,t^{-1}]\).

Strictness and (15) show that this boundary functor is exact.
For a composition series with simple gallery quotients \(S_j\),
it follows that
\[
 [B_C(F)]=\sum_j[B_C(S_j)]
              =[B_C(F^{\mathrm{ss}})]
             \quad\text{in }K_0(k[t,t^{-1}]\text{-mod}_{\mathrm{fd}}).
 \tag{16}
\]
In particular, \(B_C(F)\) and \(B_C(F^{\mathrm{ss}})\) have
the same characteristic polynomial and determinant. Their
semisimplifications as boundary representations are isomorphic.

It does **not** follow that \(B_C(F^{\mathrm{ss}})\) is itself
semisimple: an exact functor need not take simple objects to
semisimple objects. The following example shows that this is
an actual issue in this particular gallery category.

## 6. A simple full-twist gallery with unipotent boundary

Work over any field \(k\). Let \(A=B=k^2\), let \(V=A\oplus B\),
and consider the two-strand word \(\beta=\sigma_1^6\) with
both packet dimensions equal to two. Put
\[
 X=-\begin{pmatrix}0&0\\0&1\end{pmatrix},
 \qquad
 Y=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
 \tag{17}
\]
Its middle filtration planes, in order, are
\[
 \begin{split}
 L_0&=A,& L_1&=B,&
 L_2&=\{(a,a):a\in k^2\},& L_3&=B,\\
 L_4&=\{(a,Xa):a\in k^2\},&
 L_5&=\{(Yb,b):b\in k^2\},&
 L_6&=A.
 \end{split}
 \tag{18}
\]
Every adjacent pair is complementary. The only nonautomatic
case is \(L_4,L_5\), where complementarity is equivalent to
\[
                            I-YX=I+E_{12}
 \tag{19}
\]
being invertible.

This gallery is simple. To see this, take a subobject with
ambient image \(W\subset V\). Since \(L_0=A,L_1=B\) are
opposite, its complement condition forces
\[
                           W=A'\oplus B',
                    \qquad A'\subset A,\quad B'\subset B.
 \tag{20}
\]
The filtration dimensions of that subobject follow the two
strands. At \(L_2=\operatorname{graph}I\) this requires
\(\dim(W\cap L_2)=\dim A'\), hence \(A'\subseteq B'\)
under the displayed identifications with \(k^2\).
At \(L_5=\operatorname{graph}Y\) it similarly gives
\(YB'\subseteq A'\).
Since \(Y\) is invertible, these two inclusions imply
\(\dim A'=\dim B'\), so \(A'=B'\) and this common subspace
is \(Y\)-invariant. The condition at \(L_4\) says it is
also \(X\)-invariant.

The matrix \(X\) has two distinct eigenvalues \(0,-1\) in
every field. Its one-dimensional invariant subspaces are the
two coordinate axes, which \(Y\) exchanges. Thus \(X,Y\)
have no common nonzero proper invariant subspace. Equation
(20) is therefore either zero or all of \(V\), proving
simplicity.

Nevertheless its boundary monodromy is not semisimple.
Follow the strand starting in \(A\) through the literal
quotient transport. The first four crossings successively
identify its frame with
\[
 A,\qquad \operatorname{graph}I,\qquad A,\qquad
                                    \operatorname{graph}X.
 \tag{21}
\]
At the next crossing identify \(V/\operatorname{graph}Y\)
with \(A\) by
\[
                               (a,b)\longmapsto a-Yb.
 \tag{22}
\]
On \(\operatorname{graph}X\) this map is \(I-YX\).
The final crossing identifies the quotient with \(L_6=A\)
without an additional factor. The raw monodromy is therefore
exactly the nontrivial unipotent Jordan block (19).

The word \(\sigma_1^6\) contains a full twist. Thus the
failure of boundary semisimplicity persists under the full
twist hypothesis and even for a simple gallery.
This is an algebraic gallery example; no occurrence as a
global projective arithmetic norm residue is asserted.

## 7. Finite-field simple objects and Schur coefficients

For a simple object over a finite field \(k\), its
endomorphism ring is a finite division ring and hence a
finite field \(k'\). All its flag terms are \(k'\)-subspaces
of its ambient vector space. Viewed as a \(k'\)-linear
gallery, its endomorphism algebra is exactly \(k'\), so
it is Schur over \(k'\).

Indeed, any \(k'\)-linear endomorphism preserving the flags
is also a \(k\)-linear such endomorphism and therefore lies
in \(k'\); conversely the action of \(k'\) preserves every
flag. Each original packet dimension is divisible by
\([k':k]\). This permits a Schur lifting argument over an
unramified coefficient extension, followed by restriction
of scalars. It does not alter the warning in Section 6:
the boundary matrix of that simple object may still have
a nontrivial unipotent part.

## 8. A finite-order matrix lift with controlled determinant

The preceding warning does not obstruct the following elementary
matrix construction. It is a statement about an individual
boundary representation, not a simultaneous gallery lift.

**Matrix lifting lemma.** Let \(k\) be a finite field of
characteristic \(p\), and let \(M\in\operatorname{GL}_n(k)\).
There is a finite totally ramified extension \(\mathcal O\)
of \(W(k)\), with residue field still \(k\), and a matrix
\(\widehat M\in\operatorname{GL}_n(\mathcal O)\) such that
\[
 \widehat M\bmod\mathfrak m_{\mathcal O}=M,\qquad
 \widehat M\text{ has finite order},\qquad
                     \det\widehat M=[\det M].
 \tag{23}
\]
Here brackets denote Teichmüller lifting from \(k^\times\).
The same coefficient ring can be used for any prescribed
finite collection of matrices.

**Proof.** Write \(M\), over \(k\), as a direct sum of rational
canonical indecomposable blocks, whose characteristic polynomials
are \(f(T)^d\), with \(f\) monic irreducible and \(f(0)\ne0\).
It suffices to treat one such block and then lift the
conjugating matrix.

First choose \(d\) distinct \(p\)-power roots of unity
\(\zeta_1,\ldots,\zeta_d\) with
\[
                              \prod_{j=1}^d\zeta_j=1.
 \tag{24}
\]
For even \(d\), take sufficiently many distinct inverse pairs;
for odd \(d\), add \(1\). All can be chosen among the
\(p^N\)-th roots for sufficiently large \(N\), even for \(p=2\).
They all reduce to one in the residue field. Take
\(\mathcal O=W(k)[\zeta_{p^N}]\). The cyclotomic polynomial
of \(\zeta_{p^N}-1\) is Eisenstein, so this is a complete
totally ramified DVR with residue field \(k\).

Let \(\lambda\) be a root of \(f\), let \(q=|k|\), and put
\(a=\deg f\). In the unramified extension with residue field
\(k(\lambda)\), the conjugate Teichmüller roots are
\[
                        [\lambda],[\lambda]^q,\ldots,
                                         [\lambda]^{q^{a-1}}.
 \tag{25}
\]
Define
\[
 P_f(T)=
     \prod_{b=0}^{a-1}\prod_{j=1}^d
                  \bigl(T-[\lambda]^{q^b}\zeta_j\bigr).
 \tag{26}
\]
Unramified Frobenius permutes the factors indexed by \(b\)
and fixes the cyclotomic roots. Since the unramified and
totally ramified extensions are linearly disjoint, (26)
belongs to \(\mathcal O[T]\). Thus no extension of the
original residue field is necessary.

Modulo the maximal ideal, \(P_f(T)=f(T)^d\). Its
characteristic-zero roots are pairwise distinct: an equality
between two of them would identify a root of unity of
prime-to-\(p\) order with a root of \(p\)-power order, so
both ratios would have to be one. Every root is a root of
unity. Consequently the companion matrix of \(P_f\) has
finite order and reduces to the companion matrix of
\(f^d\).

The determinant of the lifted companion matrix is its
root product. By (24) this equals
\[
             \left(\prod_{b=0}^{a-1}[\lambda]^{q^b}\right)^d
                         =[N_{k(\lambda)/k}(\lambda)]^d,
 \tag{27}
\]
which is exactly the Teichmüller lift of the determinant
of the original companion block. Taking a block direct sum
and using multiplicativity of Teichmüller lifting gives
the desired total determinant.

Finally lift the original rational-canonical change of
basis from \(\operatorname{GL}_n(k)\) to
\(\operatorname{GL}_n(\mathcal O)\), and conjugate. This
recovers the exact original matrix \(M\), rather than just
its characteristic polynomial. Finitely many blocks and
finitely many matrices can use one sufficiently large \(N\).
\(\square\)

The lift in (23) generally has a nontrivial \(p\)-power
part in its finite order. Distinct characteristic-zero
roots coalesce after reduction, allowing a nonsemisimple
Jordan block in characteristic \(p\). Thus (23) neither
claims a prime-to-\(p\) lift nor silently replaces the
original boundary matrix by its semisimplification.
