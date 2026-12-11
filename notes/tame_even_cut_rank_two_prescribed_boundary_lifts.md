# Tame even-cut lifts with prescribed rank-two boundary monodromy

5 September 2026.

For an even-length line gallery, tame equivariance by even cyclic
cuts can be lifted simultaneously with any prescribed lift of its
raw boundary unit. In particular both its finite parameter holonomy
and its Teichmuller transverse boundary monodromy can be retained.

## 1. Statement and conventions

Let \(k\) be a finite field of characteristic \(p\), and let
\(N=2n\geq4\). Consider a gallery of lines in \(V=k^2\),
\[
              (L_i)_{i\in\mathbf Z/N},
                  \qquad L_i\oplus L_{i+1}=V.
 \tag{1}
\]
Assume that it does not alternate between just two lines. Suppose
actual equivariance data are given:
\[
 \rho:\Gamma\longrightarrow\operatorname{GL}_2(k),\qquad
 c:\Gamma\longrightarrow\mathbf Z/N,\qquad
                  \rho(\gamma)L_i=L_{i+c(\gamma)}.
 \tag{2}
\]
Assume
\[
               C=\operatorname{im}c\subseteq2\mathbf Z/N,
                              \qquad p\nmid|C|.
 \tag{3}
\]
Thus every cut shift is even, and the actual cut image is tame.
The group \(\Gamma\) itself need not be finite.

Choose nonzero generators \(v_i\in L_i\), read cyclically, and
write
\[
 D_i=\det(v_i,v_{i+1}),\qquad
 T_0=(-1)^n\frac{\prod_{i\text{ even}}D_i}
                         {\prod_{i\text{ odd}}D_i}\in k^\times.
 \tag{4}
\]
This is the raw quotient monodromy on the strand beginning at
\(L_0\); the other strand has monodromy \(T_0^{-1}\).
The convention uses literal inclusion and quotient maps at the
crossings, as in
[the rank-two boundary calculation](rank_two_gallery_fixed_boundary_monodromy.md#2-the-exact-boundary-formula).

**Theorem.** Put \(\mathcal O=W(k)\). For every
\(t\in\mathcal O^\times\) reducing to \(T_0\), there are
free rank-one summands \(\widehat L_i\subset\mathcal O^2\)
and a representation
\[
                \widehat\rho:\Gamma\longrightarrow
                                      \operatorname{GL}_2(\mathcal O)
 \tag{5}
\]
such that all the following hold:

- Their reductions are exactly the lines and matrices in (1)--(2).
- Adjacent summands are complementary, and
  \(\widehat\rho(\gamma)\widehat L_i
                    =\widehat L_{i+c(\gamma)}\).
- The two raw boundary units are exactly \(t,t^{-1}\).
- The representation factors through the original finite matrix
  image \(R=\rho(\Gamma)\). Every original scalar element of
  \(R\) acts by its Teichmuller scalar lift.

In particular, taking \(t=[T_0]\) makes both boundary units
roots of unity, and all parameter holonomy matrices have finite order.

## 2. The finite groups and their integral representation

At least three distinct lines occur in a nonalternating gallery.
An endomorphism of \(k^2\) preserving three distinct lines is
scalar: two of the lines diagonalize it, and the third equates its
two diagonal entries. Hence every element of \(\ker c\)
acts by a scalar.

Let
\[
                 H=\operatorname{im}(\rho,c)
                        \subseteq\operatorname{GL}_2(k)\times C.
 \tag{6}
\]
It is finite, and its projection onto \(C\) has a central
kernel \(Z\subseteq k^\times I\). Thus
\[
                              1\longrightarrow Z
                              \longrightarrow H
                              \longrightarrow C
                              \longrightarrow1.
 \tag{7}
\]
The group \(H\) is abelian because it is a central extension of
a cyclic group: choose one lift of a generator of \(C\), and
write every element as a power of this lift times an element of
\(Z\). It is tame by (3) and \(|Z|\mid|k^\times|\).
Its quotient \(R\), obtained by forgetting the cut coordinate,
is also finite, abelian, and tame.

The representation of \(R\) on \(k^2\) has an integral lift
over \(W(k)\), keeping every scalar element Teichmuller.
Explicitly, the commutative semisimple algebra \(k[R]\) is a
product of finite fields. On each isotypic summand, lift its
character to the unramified Witt extension by Teichmuller
representatives, then restrict scalars to \(W(k)\).
All characters restrict on the scalar subgroup to its original
\(k\)-valued character, so their lifts restrict to the same
\(W(k)\)-valued scalar. Lifting the residual change of basis
gives the exact original matrices. This is the tame case of
[the scalar-preserving representation lemma](cyclic_cut_actions_and_two_packet_equivariant_lifts.md#6-a-scalar-preserving-finite-representation-lift).

Fix this lift \(\widehat r:R\to\operatorname{GL}_2(\mathcal O)\),
and pull it back to \(H\) and \(\Gamma\) as needed.

## 3. The fixed-boundary scheme is smooth at this gallery

Let \(\mathscr G\subset(\mathbf P^1_{\mathcal O})^N\)
be the open scheme of tuples with complementary adjacent lines.
The determinant ratio
\[
                  T=(-1)^n\frac{\prod_{i\text{ even}}D_i}
                                     {\prod_{i\text{ odd}}D_i}
 \tag{8}
\]
defines a global morphism \(\mathscr G\to\mathbf G_m\).
Changing one generator multiplies one numerator and one denominator
factor by the same unit, so it does not change (8). Changing the
ambient frame multiplies all determinants by the same determinant,
which also cancels. Thus \(T\) is invariant under the ambient
\(\operatorname{GL}_2\)-action. A one-step rotation inverts
\(T\), while every even rotation preserves it.

Write \(x_0\) for the residual tuple and
\(\mathscr P_t=T^{-1}(t)\). Nonalternation implies that some
index \(j\) satisfies \(L_{j-1}\ne L_{j+1}\). Keeping all
other occurrences fixed and varying \(L_j\), the function
\(T\) is a nonzero constant times
\[
                 \frac{\det(v_{j-1},v_j)}
                      {\det(v_j,v_{j+1})}
 \tag{9}
\]
or its reciprocal. The two neighbors are distinct, so (9) is a
fractional-linear coordinate on the projective line minus those
neighbors. In particular its derivative is nonzero in every
characteristic. This also works over a residue neighborhood of the
lifted neighbors: one solves the equation \(T=t\) uniquely
for this one coordinate.

It follows that \(\mathscr P_t\) is smooth at \(x_0\)
over \(\mathcal O\). More explicitly, every point modulo
\(p^a\) reducing to \(x_0\) lifts to one modulo
\(p^{a+1}\), and its lifts form a nonempty affine torsor under
\[
                   \ker(dT_{x_0})\otimes_k(p^a/p^{a+1}).
 \tag{10}
\]
There is no division by two or by the gallery length in this step.

## 4. Equivariance inside the prescribed-boundary fiber

Write \(\operatorname{rot}_s(x)_i=x_{i+s}\) for rotation of
the tuple by \(s\). For \(h\in H\), define
\[
                  A_h(x)=\widehat r(h)^{-1}
                                    \operatorname{rot}_{c(h)}(x).
 \tag{11}
\]
These are actual \(\mathcal O\)-automorphisms of
\(\mathscr P_t\): the matrix and even-cut operations preserve
\(T\). They satisfy the group law. Indeed the operations commute,
and \(H\) is abelian, so
\(\widehat r(h)^{-1}\widehat r(g)^{-1}
=\widehat r(hg)^{-1}\). The inverse in (11) is therefore
consistent with a left action. Its fixed-point equation is exactly
\[
                     \widehat r(h)\widehat L_i
                                  =\widehat L_{i+c(h)}.
 \tag{12}
\]
The residual point is fixed by (2).

Suppose an invariant lift has been chosen modulo \(p^a\).
The set of its lifts in \(\mathscr P_t\) modulo \(p^{a+1}\)
is the affine torsor (10), on which \(H\) acts. For one lift
\(u\), put \(b_h=A_h(u)-u\). Then
\[
                        u'=u+\frac1{|H|}\sum_{h\in H}b_h
 \tag{13}
\]
is invariant, by the affine cocycle identity. This is legitimate
because \(p\nmid|H|\). Iterate, retaining the preceding
reduction each time. In affine neighborhoods of the residual lines,
the compatible coordinates converge in \(W(k)\). All incidence,
boundary, and equivariance equations hold in the limit. This proves
the theorem.

One must keep \(H\), not merely the matrix image \(R\), in
the averaging step: an element in \(\ker(H\to R)\) can have
nonzero cut and act by a pure rotation. Its matrix lift is exactly
the identity, and (11)--(13) retain this rotation relation. The
resulting matrix representation nevertheless factors through the
original \(R\), as asserted.

The averaging concerns only square-zero lift torsors, as in
[the tame fixed-gallery argument](tame_equivariant_schur_gallery_lifts.md#2-averaging-in-the-torsor-of-lifts).
The theorem does not assume finite parameter fundamental group, does
not replace the original equivariance, and makes no assertion for
wild cut image or for odd cut shifts.
