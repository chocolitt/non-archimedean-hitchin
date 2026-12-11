# Two-packet semisimplification and cyclic equivariant replacement

5 September 2026.

There are two different conclusions. Equivariant semisimplification
does **not** make every given finite-field descent representation
liftable: a simple multiplicity representation can have no
characteristic-zero lift of the same dimension. An explicit example
appears below.

If the original descent representation may be replaced, however,
the underlying semisimplified two-packet gallery admits a cyclic
cut-equivariant mixed-characteristic lift after a finite extension of
the residue field. All packet dimensions are retained. The new
parameter holonomy is finite cyclic. Its transverse boundary
monodromy is not prescribed by this construction.

## 1. Galleries and actual cut equivariance

Fix a finite field \(k\) of characteristic \(p\), a positive
integer \(L\geq2\), and the two-strand word \(\sigma_1^L\).
A gallery is a finite-dimensional vector space \(V\) with
subspaces
\[
                         (L_i)_{i\in\mathbf Z/L},
                  \qquad L_i\oplus L_{i+1}=V.
 \tag{1}
\]
Zero subspaces and packets are allowed. A morphism preserves every
\(L_i\). The category \(\mathcal A\) of these galleries is
abelian of finite length, and each packet-dimension functor is exact;
see [the strict-gallery argument](complementary_gallery_abelian_category.md).
For two packets a single complementary pair already supplies the
opposition used in that proof.

Let \(R\) be the rotation functor
\(R(L)_i=L_{i+1}\). It keeps the underlying linear map on every
morphism and satisfies \(R^L=\mathrm{id}\) literally.
Suppose a group \(\Gamma\) acts on a gallery \(G\) by actual
data
\[
 \rho:\Gamma\longrightarrow\operatorname{GL}_k(V),\qquad
 c:\Gamma\longrightarrow\mathbf Z/L,\qquad
                    \rho(\gamma)L_i=L_{i+c(\gamma)}.
 \tag{2}
\]
The matrix image together with the cut image is finite. One may thus
discuss equivariance for that finite quotient when keeping the
original data.

The category of galleries with (2), for a fixed group and cut map,
is itself abelian of finite length. Kernels and cokernels carry the
induced action, and the exact forgetful functor to vector spaces
bounds lengths by ambient dimension.

If an equivariant object is simple, its underlying gallery is
semisimple. Indeed, the socle of its underlying gallery is nonzero
and is preserved by every exact rotation and every descent
isomorphism; hence it is an equivariant subobject and must be the
whole object. Its simple gallery types form one orbit under the
cut group: the sum of the isotypic components in any one orbit is
again an equivariant subobject. This is the relevant elementary
part of the Clifford-theory reduction.

The inertia action on the multiplicity space of a simple type can
still be an arbitrary modular representation. That is the obstruction
which the reduction does not remove.

## 2. An equivariantly simple object with no equivariant lift

Take
\[
 k=\mathbf F_7,\qquad H=\operatorname{SL}_2(\mathbf F_7),\qquad
 W=k^2,\qquad \Gamma=H\times C_2.
 \tag{3}
\]
Let \(H\) act on \(W\) through its natural representation.
This representation is simple: the upper unipotents have just the
line \(ke_1\) as a common invariant line, and the lower
unipotents do not preserve it.

Use the length-two gallery
\[
 V=W\oplus W,\qquad L_0=W\oplus0,\qquad L_1=0\oplus W.
 \tag{4}
\]
Let \(H\) act diagonally, and let the generator of \(C_2\)
swap the two summands. The cut map is zero on \(H\) and sends
that generator to \(1\in\mathbf Z/2\). Thus (2) holds.

This object is simple in the equivariant gallery category. A
subgallery has ambient space \(A\oplus B\), with
\(A,B\subseteq W\), because the two subspaces in (4) are
complementary. Equivariance makes \(A,B\) \(H\)-invariant
and identifies them under the swap. Simplicity of \(W\) leaves
only zero and the whole object. In particular equivariant
semisimplification does not change this example.

Suppose an equivariant lift of (4) existed over a mixed-characteristic
DVR, allowing any extension of the residue field and any ramification.
Since \(H\) has zero cut, the lifted \(L_0\) would be an
\(H\)-stable free summand of rank two lifting \(W\). We show
that no such rank-two representation exists.

In \(H\), put
\[
 u=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 t=\begin{pmatrix}2&0\\0&4\end{pmatrix}.
 \tag{5}
\]
Then
\[
                         u^7=1,\qquad tut^{-1}=u^4.
 \tag{6}
\]
Over an algebraic closure of the characteristic-zero fraction field,
a matrix satisfying \(u^7=1\) is diagonalizable. By (6), its
multiset of eigenvalues must be invariant under the fourth-power
map on the seventh roots of unity. Every nontrivial orbit of that
map has three elements:
\[
                         \{1,4,2\},\qquad\{3,5,6\}
                  \quad\text{in }(\mathbf Z/7)^\times.
 \tag{7}
\]
There is no such orbit of size at most two. Both eigenvalues must
therefore be one, so \(u\) acts identically. Its residual action
in (5) is not the identity, a contradiction.

This is a finite equivariant-gallery counterexample, not a claimed
arithmetic spectral counterexample. If an actual parameter group
surjects onto \(\Gamma\), a characteristic-zero representation
of that larger group need not factor through \(\Gamma\); this
argument does not exclude such a lift. It does show that one cannot
retain arbitrary finite inertia representations merely by applying
Clifford theory and equivariant semisimplification.

## 3. Splitting the underlying simple gallery types

For the positive construction we retain the underlying gallery
semisimplification but allow replacement of (2).

Every simple gallery over a finite field becomes a direct sum of
absolutely simple galleries after a finite scalar extension. Here is
a direct verification tailored to two packets.

Let \(e_i\) be the projection onto \(L_i\) along \(L_{i+1}\),
and let \(B\subseteq\operatorname{End}_k(V)\) be the algebra
generated by these projections. A subspace \(U\subseteq V\)
is \(B\)-invariant if and only if it is a subgallery. In one
direction, invariance under \(e_i\) and \(1-e_i\) gives
\[
                    U=(U\cap L_i)\oplus(U\cap L_{i+1})
                         \quad\text{for every }i.
 \tag{8}
\]
In the other direction (8) says that each projection preserves
\(U\). Likewise a linear map is a gallery morphism exactly when
it commutes with all the relevant projections.

For a simple gallery, \(V\) is therefore a faithful simple module
for the finite-dimensional algebra \(B\). Its radical is zero,
and its semisimple algebra has only one simple factor, since the
module is simple and faithful. Thus
\[
                       B\cong M_n(D),\qquad V\cong D^n,
 \tag{9}
\]
where \(D\) is a finite division ring, hence a finite field.
After a finite extension \(K/k\) splitting \(D/k\), the
algebra \(B\otimes_k K\) is a product of matrix algebras over
\(K\). Its simple summands give the asserted absolutely simple
gallery summands. Their projection images are precisely the
corresponding gallery subspaces.

Choose one finite extension \(K\) which splits all simple types
in the underlying semisimplification \(G^{\mathrm{ss}}\).
Further finite scalar extensions keep these summands absolutely
simple. This is scalar extension, not restriction of scalars back
to \(k\): all ambient and packet dimensions over the new field
remain the original dimensions.

## 4. Choosing a new cyclic equivariant structure

Let \(C=\operatorname{im}(c)\), let \(Q=|C|\), and choose
a generator \(a\in\mathbf Z/L\) of \(C\). Write
\(T=R^a\), so \(T^Q=\mathrm{id}\). The given equivariance
of \(G\) implies that the multiset of simple types in
\(G^{\mathrm{ss}}\otimes_k K\) is \(T\)-invariant. Every
type has constant multiplicity along its orbit.

Consider one orbit of length \(d\), choose a representative
absolutely simple gallery \(S\), and put \(m=Q/d\).
There is a gallery isomorphism
\[
                              h:S\longrightarrow T^dS.
 \tag{10}
\]
Rotation keeps the underlying maps, so the composite around the
stabilizer cycle is the ordinary matrix power \(h^m\).
It preserves every subspace of \(S\). Absolute simplicity gives
\[
                                  h^m=bI,\qquad b\in K^\times.
 \tag{11}
\]
After a further finite extension of \(K\), choose
\(v\in K^\times\) with \(v^m=b^{-1}\), and replace
\(h\) by \(vh\). Then
\[
                                      h^m=I.
 \tag{12}
\]
Such a root exists even when \(p\mid m\): the \(p\)-power
map is an automorphism of an algebraic closure in characteristic
\(p\), and the remaining root is algebraic. A finite collection
of orbits needs only one finite extension.

Consequently \(S\) has an honest action of its cyclic stabilizer
\(C_m\), with generator \(h\) and cut shift \(ad\).
Apply the [all-prime Schur cut theorem](cyclic_cut_actions_and_two_packet_equivariant_lifts.md#7-exact-equivariant-lifting-of-the-two-packet-gallery).
It gives a mixed-characteristic lift \(\widehat S\) and a lift
\(\widehat h\) with
\[
                 \widehat h^m=I,\qquad
                 \widehat h\,\widehat L_i=\widehat L_{i+ad}.
 \tag{13}
\]
That theorem allows ranks zero and full rank in its seed-Grassmann
argument. Explicitly, a simple gallery with a zero packet has
ambient dimension one and alternates \(0,V\); its stabilizer
shifts preserve this profile, and it lifts directly using the
corresponding \(0,\mathcal O\) subspaces and Teichmuller scalar
action. Thus no zero strand has to be removed, and the cut period
stays unchanged.

Now form the orbit sum
\[
                  \widehat U=\bigoplus_{j=0}^{d-1}T^j\widehat S.
 \tag{14}
\]
A generator of \(C_Q\) acts from summand \(j\) to summand
\(j-1\) by the identity when \(j>0\), and from summand zero
to summand \(d-1\) by \(\widehat h\). This operator shifts
the gallery index by \(a\): on the exceptional transition it
sends \(\widehat L_i\) to
\(\widehat L_{i+ad}\), which is the subspace at index
\(i+a\) in \(T^{d-1}\widehat S\). Its \(d\)-th power
is \(\widehat h\) on each component, so its \(Q\)-th
power is one by (13).

Take as many copies of (14) as the common multiplicity of this
orbit, letting the new action be trivial on the multiplicity factor.
Repeat for every orbit and pass to one common finite extension of
the coefficient DVR. This proves the following statement.

**Cyclic replacement theorem.** Under (1)--(2), there are a finite
extension \(K/k\), a complete mixed-characteristic DVR
\(\mathcal O\) with residue field \(K\), and a complementary
gallery over \(\mathcal O\) with an actual \(C\)-action by
the prescribed cut shifts, whose reduction as an underlying gallery
is isomorphic to
\[
                              G^{\mathrm{ss}}\otimes_k K.
 \tag{15}
\]
Its ambient and every packet dimension equal those of \(G\).
Pullback through \(c:\Gamma\to C\) gives a new
\(\Gamma\)-equivariant structure; its holonomy has finite cyclic
image. Its restriction to \(\ker c\) is the identity.

When \(C\) is trivial, lift the absolutely simple summands with
trivial parameter action and take their direct sum. This also
proves the theorem in that case.

## 5. What is retained in a local spectral family

Suppose the actual two-packet height family has a geometric
description whose parameter transitions are the cyclic rotations
in (2), with compatible heights and central attachments. The theorem
replaces its gallery coefficients by a new equivariant family.
Its reduction is the underlying gallery semisimplification after
finite scalar extension, so the
[clean replacement estimate](generic_divisorial_finite_order_packet_lifts.md#2-replacement-galleries-are-clean-in-this-cluster)
applies to that residual family. The same free-stalk construction
and derived-reduction microsupport argument then give no additional
microsupport for the lift. All generic microstalk dimensions are
retained. This application still requires the stated geometric
identification of the parameter transitions.

The replacement is allowed to change the original parameter local
systems and their scalar holonomy. It also does not prescribe the
transverse boundary matrices, or establish that those matrices have
finite order. These are distinct from the finite cyclic parameter
action just constructed. Nor does it identify the replacements with
a fixed global smooth microlocal object. The theorem removes the
non-Schur obstruction to **cyclic coefficient existence with free
replacement of equivariance**; it does not remove these additional
global compatibility requirements.
