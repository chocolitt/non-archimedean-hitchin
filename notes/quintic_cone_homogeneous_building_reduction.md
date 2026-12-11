# The quintic cone and degree-two harmonic norm maps

6 September 2026.

This note records a reduction of the arithmetic exclusion problem for
the isolated quintic cone. It does not prove the exclusion or construct
a harmonic map having that spectrum. The reduction concerns the whole
reduced multiplicity-one cone at one norm phase, rather than a component
coupled to other spectral components at the same phase-space point.

## 1. The exact homogeneous model

Let
\[
 Y_5=\{(a,b,c,d)=(u^5,u^4v,uv^4,v^5)\}\subset\mathbf C^4,
 \qquad
 \Omega=da\wedge dd-\frac53db\wedge dc.
\tag{1}
\]
Use the finite cotangent polarization
\[
 x=a+d,\qquad y=b+2c,\qquad
 p=\frac{d-a}{2},\qquad q=\frac5{12}(b-2c).
\tag{2}
\]
Then \(\Omega=dx\wedge dp+dy\wedge dq\), and the projection
to \((x,y)\) has degree five. The normalization is
\(\mathbf C^2/\mu_5\), with the scalar action on \((u,v)\).
These facts are checked in
[the monomial-cone geometry note](monomial_cone_local_defects.md).

The primitive of \(p\,dx+q\,dy\), vanishing at the vertex, is
\[
                 H=\frac12(xp+yq)
                   =-\frac14u^{10}+\frac5{24}u^8v^2
                              -\frac56u^2v^8+\frac14v^{10}.
\tag{3}
\]
One can obtain the first equality without expanding: the Liouville
form restricted to a Lagrangian cone is closed and has weight two
under simultaneous dilation of base and cotangent coordinates.
Cartan's formula therefore gives (3).

Thus the five local primitive branches over the base satisfy
\[
                       H_i(tx,ty)=t^2H_i(x,y)
\tag{4}
\]
under radial continuation, for positive real \(t\). The same
statement holds in any finite linear cotangent polarization of the
cone. A linear symplectic change commutes with dilation.

## 2. An actual norm map would itself be homogeneous

Let \(k\) be the finite residue field of a nonarchimedean local
field. Suppose that an actual locally minimizing pluriharmonic norm
map has the exact spectral germ (1), with generic multiplicity one
and with no other component in the active block. Isolate that block
at its central phase. Its residue space \(W\) has dimension five.

The phase-continuation statement in
[the actual norm-sheaf theorem](clean_harmonic_norm_microsupport_arbitrary_spectra.md#1-hypotheses-and-statement)
has only one phase constant here, since the spectral germ is
irreducible and has multiplicity one. Subtract this constant. The
central norm in this block is a lattice vertex. On a small building
neighborhood, the norm is described by a weighted flag in \(W\).
The weights are precisely the five numbers
\(\operatorname{Re}H_i(x,y)\).

**Proposition.** In the tangent cone at this lattice vertex, the
actual norm map \(f\) satisfies
\[
                            f(tx,ty)=t^2f(x,y).
\tag{5}
\]
Here the right side denotes metric-cone dilation, and both base
points are initially taken in a sufficiently small ball.

**Proof.** Take a base point where the projection is etale and the
five real heights are pairwise distinct. The discriminant is conical,
and (4) preserves strict ordering along its positive radial ray.
The full flag in \(W\) is locally constant wherever the weights
are strictly ordered: these flag labels form the discrete chamber
set of the spherical building. Continuity of the norm map therefore
makes the flag constant along this radial ray. Its weights scale
by \(t^2\), proving (5) there.

Such points form a dense open subset. Distinct primitive branches
cannot have identically equal real parts: their difference is
holomorphic and would be an imaginary constant, hence zero by its
value at the cone vertex. Continuity of the norm map and of cone
dilation now extends (5) across the height walls and discriminant.
\(\square\)

Consequently the building exclusion problem for this exact model
can be posed as the nonexistence of a degree-two homogeneous map
from \(\mathbf C^2\) to the enlarged tangent cone
\(\mathbf R\times C(\mathscr B(\mathrm{GL}_5(k)))\), with the
specific primitive heights (3). The extra real factor is the common
scalar norm coordinate. Subtracting the mean of the five primitive
heights removes that factor; their mean is a single-valued
holomorphic quadratic function on the base.
The original minimizing property supplies its harmonic tangent map
for the frozen metric at the base point. In this case radial
rescaling leaves the weighted-flag map itself unchanged, up to a
constant normalization, so no unknown tangent-map attachment data
have to replace its actual flags.

This proposition assumes an exact conical germ in the original
linear cotangent coordinates. Passing from a germ with higher-order
terms to its spectral tangent cone requires an additional convergence
argument; an abstract analytic or nonlinear symplectic equivalence
does not by itself provide (5) for the original norm map.

## 3. What the order theorems do and do not imply

[Gromov--Schoen, Proposition 3.3](https://numdam.org/item/PMIHES_1992__76__165_0.pdf)
produces homogeneous minimizing tangent maps. Their Proposition 3.1
proves apartment regularity for maps of degree one. It does not
classify degree-two homogeneous maps. The derivative-flat splitting
of their Theorem 6.3 also leaves the higher-order residual map to be
analyzed; at this vertex the first derivative vanishes.

The recent discreteness theorem of
[Breiner--Dees, Theorem 1.1](https://arxiv.org/pdf/2604.16608)
has a real two-dimensional domain. Its allowed orders include two.
Section 5 explicitly discusses the additional difficulties for
higher-dimensional domains. It does not classify degree-two
pluriharmonic maps from \(\mathbf C^2\) or prohibit (1).

Order two is compatible even with nonregular building maps. For
example, map the four sectors cut out by
\(\operatorname{Re}(z^2)=0\) to four different rays of a tree,
at distance \(|\operatorname{Re}(z^2)|\) from the vertex. Across
each noncentral sector wall, the two rays form a geodesic and the
map is the harmonic coordinate \(\operatorname{Re}(z^2)\).
It has finite energy at the center and is the usual four-prong
harmonic tree model. This is also consistent with the tree-order
statement in Breiner--Dees. The example has two unramified spectral
branches, not the quintic spectrum. It illustrates why the integer
order alone cannot supply the desired exclusion.

## 4. The missing flag problem

In rank five the remaining data are actual subspaces of the single
space \(W\), indexed by the angular regions where the five heights
have strict order. At a simple height crossing, the two chamber
flags must change to a distinct complementary line in the relevant
two-dimensional quotient. At multiple crossings their surviving
partial flags must agree, and all continuation and attachment maps
must be coherent. These are global conditions on the angular
three-sphere; solving galleries on individual transverse disks
does not solve them.

There is a simple incorrect candidate worth excluding. Sorting the
five heights and assigning the same standard flag in every region
does define a map to one closed Weyl chamber. Near a simple crossing,
however, its normal coordinate is a nonzero multiple of
\(|\operatorname{Re}(H_i-H_j)|\). This folds both sides onto the
same ray. Such an absolute-value coordinate is not harmonic across
its regular zero hypersurface. It therefore does not construct a
harmonic norm map with the desired spectrum. A genuine candidate
must supply the complementary chamber changes.

The [gamma-sheaf automaticity lemma](gamma_sheaf_filtration_automaticity.md)
can recover ordinary subspace filtrations from an already existing
whole-front representative with the specified boundary map. It
does not construct that representative, the boundary map, or the
coherent angular flag assignment. Nor does the cone's degree-two
homogeneity force these data to lie in a single apartment.

At present this arithmetic route gives the precise homogeneous
rank-five realization problem above. It gives neither a flag
assignment producing the quintic cone nor a contradiction ruling
out every such assignment. A local building candidate, were one
constructed, would still require separate globalization to arise
from a representation on a smooth projective variety.
