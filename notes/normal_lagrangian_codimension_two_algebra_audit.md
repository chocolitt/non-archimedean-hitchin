# Codimension-two algebra: reductions and the remaining gap

This note records bounded consequences of the normal Lagrangian surface
problem. It does not prove that an arbitrary normal Lagrangian surface
has a reduced ordinary tangent cone.

## 1. The number of equations gives a multiplicity bound

Let `A=S/I` be a normal surface local ring of embedding dimension four,
where `S=C{z_1,z_2,z_3,z_4}`. Normality makes `A` Cohen--Macaulay.
Write `r=mu(I)` for the minimal number of generators of its height-two
ideal. A minimal Hilbert--Burch presentation presents `I` by the maximal
minors of an `r` by `r-1` matrix with entries in the maximal ideal.
Consequently

\[
I\subset\mathfrak m_S^{r-1}.
\]

Choose two sufficiently general linear forms whose images in `A` are
a minimal reduction of its maximal ideal. Cohen--Macaulayness and the
infinitude of the residue field give

\[
e(A)=\operatorname{length}A/(\ell_1,\ell_2).
\]

Modulo these linear forms, the image of `I` in `C{u,v}` still lies in
`(u,v)^{r-1}`. Therefore

\[
e(A)\ge
\operatorname{length}\frac{\mathbf C\{u,v\}}{(u,v)^{r-1}}
=\frac{r(r-1)}2.
\]

For a singular normal Lagrangian surface, the companion note
`normal_lagrangian_complete_intersection_exclusion.md` rules out
`r=2`. Thus `r>=3`; if `r>=4`, its multiplicity is at least six.
In particular, multiplicities three, four, and five require a
three-generator determinantal presentation.

The primitive of the ambient Liouville form gives a torsion class
`lambda-dF` in `Omega_A^1`. Equivalently, its coefficient vector lies
in the saturation of the Jacobian image inside `A^4`. Hilbert--Burch
alone does not give a bound on the initial degree of this saturated
image. The estimate above therefore does not exclude `r>=4`, force
multiplicity three, or force reduction of the tangent cone.

## 2. The toric case has a reduced tangent cone

There is a complete reduction for normal toric surface germs. If a
singular normal toric surface admits a Lagrangian embedding into a
holomorphic symplectic fourfold, the complete-intersection exclusion
first forces embedding dimension four.

Shibata--Tam, *Characterization of 2-dimensional normal
Mather--Jacobian log canonical singularities*, Tohoku Math. J.
**71** (2019), 123--136, Proposition 3.2, give the presentation

\[
A=\frac{\mathbf C\{x,y,z,w\}}
 {(xz-y^{n+2},\;yw-z^{m+2},\;xw-y^{n+1}z^{m+1})},
 \qquad m,n\ge0.
\]

Their Theorem 2.1 also recalls that such a toric surface has
multiplicity three. The primary paper is available
[here](https://www.jstage.jst.go.jp/article/tmj/71/1/71_1552100445/_pdf/-char/ja).

If `m,n>0`, the quadratic initial forms generate the squarefree ideal

\[
J=(xz,yw,xw).
\]

If `n=0,m>0`, they generate

\[
J=(xz-y^2,yw,xw)
 =(w,xz-y^2)\cap(x,y),
\]

an intersection of prime ideals. The other one-zero case is
symmetric. If `m=n=0`, the equations define the ordinary twisted-cubic
cone. In every case `S/J` is a reduced Cohen--Macaulay homogeneous
ring of dimension two and multiplicity three, as can also be read
from its linear Hilbert--Burch presentation.

There is a graded surjection `S/J -> gr_m A`. Both rings have
multiplicity three. Its kernel vanishes at the generic points of all
components: otherwise the leading multiplicity would decrease. A
reduced ring has no nonzero ideal vanishing at every minimal prime,
so the kernel is zero. Hence the ordinary tangent-cone scheme is
reduced.

The theorem in `normal_lagrangian_exactness_and_tangent_cones.md`
therefore applies. **A singular normal toric Lagrangian surface germ
in a holomorphic symplectic fourfold is symplectomorphic to the
twisted-cubic cone.** This conclusion allows an arbitrary holomorphic
symplectic form in the toric coordinates; it does not assume that
the monomial embedding itself is Lagrangian for a constant form.

## 3. Q-Gorensteinness does not by itself imply rationality

Here is a concrete obstruction to an argument using only
Q-Gorensteinness and embedding dimension four. Let `C` be a smooth
genus-two curve, let `T` be a theta characteristic, and put `L=T^5`.
Then

\[
T^2\simeq K_C,\qquad \deg L=5,\qquad h^0(C,L)=4.
\]

A line bundle of degree at least `2g+1` on a smooth curve is very
ample and normally generated. Thus the affine cone for `L` is a
normal surface of embedding dimension four, smooth away from its
vertex. Since

\[
K_C^{\otimes5}\simeq L^{\otimes2},
\]

its canonical class is torsion of order five in the cone divisor
class group `Pic(C)/Z[L]`. The order is exactly five by degrees. Its
canonical class also has a finite-order square root, represented by
`T`. The cone is not rational: on its standard resolution, the
degree-zero summand of `R^1 mu_*O` is `H^1(C,O_C)`, of dimension two.

This cone is not Lagrangian, by the projectively normal Legendrian
curve classification in `normal_legendrian_cone_classification.md`.
It shows exactly what is missing from an abstract classification
argument: a new consequence of the Lagrangian embedding is needed
to deduce rationality or a quotient description. The Q-Gorenstein
index-one cover is not an embedding into the original symplectic
fourfold, so the complete-intersection exclusion cannot be applied
to that cover without additional work.
