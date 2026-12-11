# Cyclic cut actions and equivariant lifts for two packets

5 September 2026.

Positive braid coherence concerns a fixed angular cut. Moving that
cut can act nontrivially even on isomorphism classes. We give finite
examples, followed by a positive theorem: an actual cut-equivariant
two-packet Schur gallery over a finite field has a simultaneous
mixed-characteristic lift of its gallery and its finite holonomy,
in every characteristic.

The positive theorem does not prescribe the lifted transverse
boundary matrices. In particular it cannot simply be combined with
the fixed-boundary lifting theorem without solving their simultaneous
constraints.

## 1. Which cut operation is being discussed?

For a closed gallery of a word \(\beta=uv\), moving the cut past
the prefix \(u\) replaces its flag sequence by the corresponding
cyclic rotation, and its written word by \(vu\).
When these words are equal in the positive braid monoid, the
coherent positive-rewrite maps can identify the new presentation
with the old written word. This does not undo the rotation of
which flag is distinguished as initial.

For two strands there are no braid relations to obscure the issue.
For \(\beta=\sigma_1^L\), write a gallery as
\[
                       (L_0,\ldots,L_{L-1}),\qquad
                       L_i\oplus L_{i+1}=V,
 \tag{1}
\]
with cyclic indices. Its one-crossing cut functor is
\[
 R(L_0,\ldots,L_{L-1})=(L_1,\ldots,L_{L-1},L_0).
 \tag{2}
\]
It keeps the underlying linear map on every morphism.
Thus \(R^L\) is the identity functor. The positive central
full twist is \(\Delta_2^2=\sigma_1^2\), so moving the cut
by one central full-twist block acts by \(R^2\).

There is a dimension issue for packets. Odd shifts exchange the
two ordered packet dimensions. They preserve a fixed dimension
profile only if those dimensions are equal. More generally the
category with varying packet dimensions admits the rotation
functor, but the functor can move between its dimension profiles.

## 2. A single full twist

For \(\beta=\Delta_s^2\), a closed complementary block gallery
is determined by the opposite flags at the beginning and middle.
Their canonical intersections give
\[
                  V=D_1\oplus\cdots\oplus D_s,
 \tag{3}
\]
and both reduced reversal paths merely reorder these blocks.
Morphisms are exactly maps preserving every summand. Consequently
the category is equivalent to
\[
                              \operatorname{Vec}_k^s.
 \tag{4}
\]
This assertion includes zero blocks when the category is enlarged
as in the abelian-gallery note.

Moving a cut past a prefix permutes the ordered summands according
to the strand permutation of that prefix. Thus:

* For full flags with all packet dimensions one, there is only
  one isomorphism class, so every such cut action is trivial on
  isomorphism classes.
* For packets, the isomorphism class is determined by the ordered
  dimensions. It is fixed precisely when those dimensions are
  invariant under the induced permutation.
* Moving the cut past the whole central full twist is literally
  the full rotation of the closed word, hence the identity.

Even in the first case the cut need not be the identity on the
framed gallery scheme. For example, \((A,B)\mapsto(B,A)\)
on the opposite-line scheme changes the two distinguished lines.
The equivalence (4) also shows why isomorphism-class triviality
does not choose descent isomorphisms or impose their group
relations.

## 3. Small counterexamples for powers of the full twist

Let \(k=\mathbf F_2\), and let
\[
 A=k(1,0),\qquad B=k(0,1),\qquad C=k(1,1).
 \tag{5}
\]

For \(\beta=\sigma_1^4=\Delta_2^4\), the gallery
\[
                               (A,B,A,C)
 \tag{6}
\]
is sent by \(R\) to \((B,A,C,A)\). These galleries are not
isomorphic: the original entries at positions \(0,2\) agree,
but the rotated entries at those positions do not. Both
galleries have raw boundary units \((1,1)\), by the determinant
formula in
[rank_two_gallery_fixed_boundary_monodromy.md](rank_two_gallery_fixed_boundary_monodromy.md).
Thus equality of the smooth boundary units does not make the
singular gallery invariant under a cut change.

For four pairwise distinct lines over a larger field, the same
one-crossing rotation sends the raw parameter \(T\) to \(T^{-1}\).
For example, over \(\mathbf F_5\), the ordered lines represented
by
\[
                     (1,0),\ (0,1),\ (1,1),\ (3,1)
 \tag{7}
\]
have \(T=1-3=3\), whereas the rotated tuple has \(T^{-1}=2\).
They again are not isomorphic.

For the **central full-twist shift itself**, use
\(\beta=\sigma_1^6=\Delta_2^6\) and
\[
                               (A,B,A,C,B,C).
 \tag{8}
\]
Its \(R^2\)-image is
\[
                               (A,C,B,C,A,B).
 \tag{9}
\]
The entries at positions \(0,2\) agree in (8) but differ in
(9), so no linear isomorphism identifies them. This proves
that the central full-twist cut action need not be trivial on
isomorphism classes for \(\Delta^{2m}\).

The word in (8) is compatible with the finite-covector analytic
primitives \(H_\pm=\pm z^3\). In the family
\(H_\pm=\pm s z^3\), a loop rotating the nonzero coefficient
\(s\) moves the angular walls by a two-crossing block, in one
of the two directions according to the cut convention. Both
\(R^2\) and \(R^{-2}\) fail to fix (8).
This is a local cut/descent test; it is not an assertion that
this non-invariant choice is the residue of a global arithmetic
family possessing that parameter loop.

## 4. A special central shift which is naturally trivial

For \(\sigma_1^4\), the two-crossing shift \(R^2\) is naturally
isomorphic to the identity, even for packets of unequal dimensions.
Indeed write
\[
 \begin{split}
 V&=A\oplus B,\qquad L_0=A,\quad L_1=B,\\
 L_2&=\operatorname{graph}(P:A\to B),\qquad
 L_3=\operatorname{graph}(Q:B\to A).
 \end{split}
 \tag{10}
\]
Complementarity of \(L_2,L_3\) is equivalent to invertibility
of \(I-QP\), and also of \(I-PQ\). Define
\[
                    g=\begin{pmatrix}-I_A&Q\\-P&I_B\end{pmatrix}.
 \tag{11}
\]
Direct calculation shows
\[
             g(A)=L_2,\quad g(B)=L_3,\quad
             g(L_2)=A,\quad g(L_3)=B,
 \tag{12}
\]
and
\[
                    g^2=\begin{pmatrix}I-QP&0\\0&I-PQ\end{pmatrix}.
 \tag{13}
\]
A gallery morphism is block diagonal for \(A\oplus B\) and
intertwines \(P,Q\). It therefore intertwines (11), proving
naturality.

This natural isomorphism does not automatically satisfy the
cocycle for a \(C_2\)-equivariant object. Since the cut functor
keeps underlying linear maps, that cocycle requires an
isomorphism \(h:G\to R^2G\) with \(h^2=I\). Formula (13)
need not be the identity.

For the four distinct lines (7), the common flag endomorphisms
are scalars, and \(g^2=3I\). Every such \(h\) is a nonzero
scalar multiple of \(g\). Since \(3\) is not a square in
\(\mathbf F_5\), none has square one. The isomorphism class is
fixed by \(R^2\) but has no \(C_2\)-equivariant structure over
that field.

A parameter circle has fundamental group \(\mathbb Z\), not
necessarily \(C_2\). For that group one may use \(g\) without
requiring \(g^2=I\); here its scalar square records genuine
additional holonomy. This distinction is needed when turning
cut actions into a descent problem.

## 5. The finite holonomy group forced by a Schur gallery

Return to a two-packet gallery (1), now with arbitrary packet
dimensions. Let \(\Gamma\) be a group, and suppose actual
equivariance data are given:
\[
 \rho:\Gamma\longrightarrow\operatorname{GL}_k(V),\qquad
 c:\Gamma\longrightarrow\mathbb Z/L,\qquad
                 \rho(\gamma)L_i=L_{i+c(\gamma)}.
 \tag{14}
\]
Assume \(k\) is finite and the common gallery endomorphisms
are scalars:
\[
                 \{f:f(L_i)\subseteq L_i\text{ for every }i\}
                                     =kI_V.
 \tag{15}
\]
For a line gallery, three distinct lines suffice for (15).
The packet version requires (15) explicitly.

Every element of \(\ker c\) acts by a nonzero scalar.
Consequently the projective image of \(\rho\) is a quotient
of the cyclic group \(\operatorname{im}c\), hence is cyclic.
For
\[
                         H=\operatorname{im}(\rho,c),
 \tag{16}
\]
the kernel \(Z\) of its projection to \(\operatorname{im}c\)
is a subgroup of \(k^\times\). It is central and has order
prime to \(p=\operatorname{char}k\).

A central extension of a cyclic group is abelian: choose a
lift \(h_0\) of a generator, and write every element as
\(z h_0^j\). Moreover the \(p\)-Sylow subgroup of \(H\)
injects into \(\operatorname{im}c\), hence is cyclic.

One can alternatively use the original finite matrix image
\(R=\rho(\Gamma)\). Its scalar subgroup
\(R\cap k^\times I_V\) has cyclic quotient, so \(R\) too is
abelian with cyclic \(p\)-Sylow subgroup. The lifting lemma
below therefore permits the stronger choice of retaining this
original finite quotient of \(\Gamma\).

## 6. A scalar-preserving finite representation lift

**Lemma.** Let \(k\) be finite. Let \(H\) be a finite abelian
group with cyclic \(p\)-Sylow subgroup, let
\(\rho:H\to\operatorname{GL}_n(k)\), and let \(Z\subset H\)
act by a scalar character \(Z\to k^\times\). Assume \(Z\)
has order prime to \(p\). There is a finite totally ramified
extension \(\mathcal O\) of \(W(k)\), with residue field
still \(k\), and a representation
\[
                         \widehat\rho:H\longrightarrow
                                      \operatorname{GL}_n(\mathcal O)
 \tag{17}
\]
reducing to the exact original \(\rho\), such that \(Z\)
acts by the Teichmüller lift of its original scalar character.
In particular every matrix in (17) has finite order.
No determinant target is imposed.

**Proof.** Write \(H=T\times P\), with \(T\) of order
prime to \(p\) and \(P=C_{p^a}\) cyclic. The commutative
semisimple algebra \(k[T]\) is a product of finite field
extensions \(k_\chi\). Decompose the representation into
its corresponding tame isotypic summands. A summand is a
\(k_\chi\)-vector space on which \(T\) acts by its
character \(\chi:T\to k_\chi^\times\). The generator of
\(P\) acts \(k_\chi\)-linearly and unipotently.

Its Jordan blocks have sizes \(d\leq p^a\), since
\((M-I)^{p^a}=0\). Put
\[
                    \mathcal O=W(k)[\zeta_{p^a}]
 \tag{18}
\]
when \(a>0\), and \(\mathcal O=W(k)\) when \(a=0\).
For each \(k_\chi\), let
\(\mathcal O_\chi=W(k_\chi)[\zeta_{p^a}]\).
It is the unramified extension of \(\mathcal O\) with
residue field \(k_\chi\).

Replace each size-\(d\) Jordan block by the companion
matrix of
\[
                         \prod_{j=0}^{d-1}
                                     (T-\zeta_{p^a}^{\,j}).
 \tag{19}
\]
Its roots are distinct \(p^a\)-th roots of unity, so
its \(p^a\)-th power is exactly the identity. Its reduction
is the companion matrix of \((T-1)^d\), a single unipotent
Jordan block. Let the tame group act by the Teichmüller
character \([\chi]\), which commutes with that companion
matrix. This defines an actual representation of \(H\)
over \(\mathcal O_\chi\).

Restrict scalars from \(\mathcal O_\chi\) to \(\mathcal O\)
and take the direct sum. Every occurring character \(\chi\)
restricts on \(Z\) to the same original \(k\)-valued
scalar character. Its Teichmüller lift is consequently
the same \(\mathcal O\)-valued scalar on every summand.
The resulting restriction of scalars has residue field \(k\)
and the correct dimension. Finally lift the change of basis
used for the isotypic and Jordan decompositions. This makes
the reduction the exact original matrix representation,
rather than only an isomorphic rational-canonical model.
\(\square\)

When \(a=0\), the Jordan blocks have size one and the
polynomial step simply lifts the identity action of \(P\).
In contrast to the determinant-controlled individual-matrix
lemma, (19) uses roots of order dividing the order of the
specified finite group. This is what preserves its relations.

## 7. Exact equivariant lifting of the two-packet gallery

**Theorem.** Under (14)--(15), the exact gallery and its
equivariance admit a lift over a finite totally ramified
extension \(\mathcal O/W(k)\) with the original residue
field. All lifted holonomy matrices have finite order.
The representation can be chosen to factor through the
original finite matrix image \(\rho(\Gamma)\).

**Proof.** Apply Section 6 to the finite matrix image
\(R=\rho(\Gamma)\), using its full scalar subgroup as
\(Z\). This gives \(\widehat\rho\), preserving the
scalar action of every element which was scalar over \(k\).

Let \(C=\operatorname{im}c\subset\mathbb Z/L\). If \(C\)
is nontrivial, choose \(\gamma_0\) whose cut is a generator
of \(C\), and put \(q=|C|\).
Then \(\rho(\gamma_0)^q\) is scalar, so
\(\widehat\rho(\gamma_0)^q\) is also scalar.

The action of \(C\) on the index occurrences \(\mathbb Z/L\)
by translation is free. Choose one index from each orbit,
and lift its subspace \(L_i\) arbitrarily to a free direct
summand \(\widehat L_i\subset\mathcal O^n\). Its orbit
consists entirely of subspaces of the same dimension, by
(14). Define all the other lifted occurrences by
\[
           \widehat L_{i+jc(\gamma_0)}
                  =\widehat\rho(\gamma_0)^j\widehat L_i.
 \tag{20}
\]
The scalar \(q\)-th power makes (20) independent of the
choice of \(j\) modulo \(q\). For any \(\gamma\in\Gamma\),
choose \(j\) with \(c(\gamma)=jc(\gamma_0)\).
The element \(\gamma\gamma_0^{-j}\) has zero cut and
original scalar image. Its lift is scalar, proving
\[
                 \widehat\rho(\gamma)\widehat L_i
                                      =\widehat L_{i+c(\gamma)}.
 \tag{21}
\]

All reductions are the prescribed original occurrences,
by (14). Adjacent lifted subspaces are complementary:
their ranks sum to \(n\) and their combined determinant
reduces to a nonzero determinant over \(k\).
Thus they are the required closed complementary gallery.
If \(C\) is trivial, every holonomy matrix is scalar and
one may lift each occurrence independently.

Finite order follows because \(\widehat\rho\) is a
representation of the original finite group \(R\).
\(\square\)

If an odd shift occurs and the two packet dimensions are
unequal, (14) is impossible already over \(k\).
No extra condition is needed in the theorem: the supplied
equivariance ensures constancy of dimension on every cut orbit.

Repeated appearances of the same residual subspace are
independent occurrences unless the group action or the
gallery conditions identify them. They need not lift to
identical subspaces. This is why no additional fixed-eigenline
lifting assertion is needed when a characteristic-\(p\)
unipotent element is replaced by a finite-order matrix.

## 8. Exact limits of the conclusion

The theorem begins with actual equivariance data (14).
It does not say that an arbitrary local gallery is fixed
by a proposed parameter loop; (8)--(9) show otherwise.
Nor does invariance of an isomorphism class choose descent
maps satisfying a prescribed finite-group relation.

The theorem simultaneously lifts the finite holonomy
representation and the two-packet gallery. It imposes no
condition on the transverse raw boundary matrices obtained
by quotient transport around the entire gallery. Their
eigenvalues need not be roots of unity merely because the
separate parameter holonomy matrices have finite order.
Prescribing those transverse matrices, or even their finite
order, is a further simultaneous lifting problem.

For three or more packets, independently propagated seed
flags need not satisfy the equality of the unchanged
intermediate filtration terms. The two-packet proof uses
the fact that complementarity of the one changing subspace
is an open condition. It does not prove an arbitrary
multi-packet equivariant lifting theorem.

Finally, these are finite algebraic cut and representation
models. Applying them to a global collision divisor requires
identifying its actual parameter action with (14), and
relating all resulting coefficient conventions. No global
arithmetic occurrence is inferred from the counterexamples.
