# The isolated open Whitney umbrella: positive defect and no clean extension

Date: 2026-09-06.

This is a test of the proposed implication from clean microlocal
extension to vanishing local Riemann--Roch correction. It gives a
positive correction, but **not a counterexample**: the same singularity
admits no clean rank-one constructible microsheaf across its vertex.

The exclusion uses the whole germ at the vertex, including the zero
covector after a change of polarization. It is not a statement about
an arbitrary localization away from the zero section.

## 1. The finite Lagrangian surface germ

In \(\mathbb C^4_{x,y,p,q}\), use
\[
 \Omega=dx\wedge dp+dy\wedge dq,\qquad
 g(u,t)=\left(t^2,u,ut,\frac23t^3\right).                \tag{1}
\]
The pullback of \(\Omega\) is zero. The image has local ring
\[
 A=\mathbb C\{u,t^2,ut,t^3\}\subset B=\mathbb C\{u,t\}.
\]
The inclusion is finite and birational. Its quotient has complex
dimension one, represented by \(t\): every monomial other than \(t\)
belongs to \(A\). In particular \(B\) is the normalization.

The map is injective: \(t^2,t^3\) determine \(t\), and \(y=u\).
It is an immersion off the origin, since its derivative columns are
\[
 v_u=(0,1,t,0),\qquad v_t=(2t,0,u,2t^2),                \tag{2}
\]
which are independent except at \((u,t)=(0,0)\).
The normalization is therefore an isomorphism away from the vertex,
and that complement is smooth. At the vertex, the four displayed
generators of \(A\) are independent modulo its squared maximal ideal,
so the vertex is singular.

The original projection \((x,y)\) is finite of degree two:
\[
 \mathbb C\{x,y\}\longrightarrow B,\qquad x=t^2,\ y=u,
 \qquad B=\mathbb C\{x,y\}\oplus t\mathbb C\{x,y\}.       \tag{3}
\]
Thus (1) is a genuine local spectral surface for this cotangent
polarization.

The punctured normalization is simply connected. The unique
finite-order rank-one local system on the smooth locus is therefore
trivial. Its coherent rank-one Cohen--Macaulay extension is \(B\).
Here the coherent extension is essential: its uniqueness follows
from depth-two Hartogs extension, not a claim about arbitrary analytic
line bundles on punctured neighborhoods.

## 2. The derivative complex and correction

Consider on the smooth normalization the complex
\[
 B^2\xrightarrow{dg}B^4\xrightarrow{(dg)^t\Omega}B^2.   \tag{4}
\]
The first arrow is injective as a sheaf map. For
\(w=(a,b,c,d)\), the second arrow, up to an irrelevant overall sign, is
\[
 w\longmapsto(d-ta,\ 2tc-ua-2t^2b).                    \tag{5}
\]
Its cokernel is \(B/(u,t)\): eliminate the first coordinate using \(d\),
and the image ideal in the second coordinate is \((u,t)\).

For its kernel set \(c'=c-tb\). The remaining relation is
\(2tc'=ua\). Since \(u,t\) are coprime in the regular local ring \(B\),
there is an \(h\in B\) such that \(a=2th\) and \(c'=uh\).
The full vector is then \(b v_u+h v_t\). Consequently
\[
 \mathcal H^1=0,\qquad \mathcal H^2=\mathbb C_0,\qquad
 C_0=\chi(\mathcal H^2)-\chi(\mathcal H^1)=1.            \tag{6}
\]

Use the isolated-singularity correction with its specified CM module,
as in [the local correction formula](monomial_cone_local_defects.md#5-the-local-correction).
The finite normalization itself is a smooth resolution. There are no
exceptional curves, its higher direct image vanishes, and
\(M=g_*\mathcal O_{\mathbb C^2}=B\).
The relative half-canonical class is trivial locally. Hence
\[
 \boxed{d_0(B)=\frac1{24}.}                             \tag{7}
\]
This is a local numerical correction, not the Chern number of a
bundle on the noncompact affine base.

The relation to a non-CM symbol is also explicit. If \(G\subset B\)
is a coherent torsion-free rank-one extension of the same punctured
line, with finite-length quotient \(B/G\) of length \(\ell\), then
\[
 [G]=[B]-\ell[\mathbb C_0]\quad\text{in }G_0(Y).
\]
Use the exact sequence with quotient \(B/G\), retaining its specified
identification on the punctured locus. Additivity of the localized
Riemann--Roch correction with this relative normalization gives
\[
 d_0(G)=d_0(B)+\ell=\frac1{24}+\ell.                    \tag{8}
\]
This conclusion does not follow from the displayed equality in absolute
\(G_0(Y)\) alone: forgetting the relative data can kill point classes.
It also does not assert that \(G\) is a quantization symbol. In particular
\(G=A\) has \(\ell=1\).
Replacing the CM hull by a finite-colength submodule increases this
correction.

## 3. A conormal polarization

Set new base coordinates and momenta
\[
 (X,Q)=(x,q),\qquad (P,R)=(p,-y).
\]
Then
\[
 \Omega=dX\wedge dP+dQ\wedge dR.
\]
In these coordinates (1) reads
\[
 (X,Q;P,R)=\left(t^2,\frac23t^3;ut,-u\right).            \tag{9}
\]
Let \(C\subset\mathbb C^2_{X,Q}\) be the cusp
\[
 9Q^2=4X^3.
\]
For \(t\ne0\), its tangent is spanned by \((2t,2t^2)\),
and the covector \((ut,-u)\) annihilates this tangent.
Thus \(Y\) in (9) is exactly the closure of \(T^*_{C^{\rm reg}}\mathbb C^2\).

The canonical cotangent one-form \(P\,dX+R\,dQ\) vanishes on (9).
Changing from any chosen exact primitive to this one is an exact
contact-coordinate change on the local contactification.
The following assertion therefore applies to the actual Legendrian
lift with its primitive, not to a lift with an unrelated contact height.

## 4. No clean constructible extension across the vertex

**Proposition.** Over any field \(k\), there is no bounded
complex-constructible microsheaf germ at the vertex of (9), supported
on \(Y\), whose microstalk has rank one in a single degree on
\(Y^{\rm reg}\).

At a zero covector, the usual cotangent microsheaf germ is an ordinary
sheaf germ on the base. Indeed a cotangent neighborhood of that zero
covector contains a product of a base ball and a fiber ball.
Conicity of the microsupport identifies the germ of the localization
with the germ of ordinary sheaves: an object null there vanishes on
a smaller base ball. Sheafification does not change this local
description. The contactification definition agrees with the usual
cotangent definition, by Nadler--Shende, Remark 9.24.

Let \(K\) be such an ordinary representative near the base origin.
Since
\[
 SS(K)\cap 0_{\mathbb C^2}=\operatorname{Supp}(K),
\]
the support condition forces \(K\) to be supported on \(C\).
On \(C^{\rm reg}\), the rank-one microstalk condition means that
\(K\) is a rank-one local system \(L\), shifted by a fixed degree.
The shift plays no role in the following argument.

Take the function \(f=X\). Over the cusp point,
\[
 Y\cap T^*_0\mathbb C^2=\{(P,R):P=0\},
\]
so \(df_0=dX\) does not lie in \(Y\). Clean microsupport therefore
forces
\[
 (\phi_fK)_0=0.                                        \tag{10}
\]
On the other hand, \(f\) pulls back to \(t^2\) on the normalization.
Its small Milnor fiber has two points. The nearby-cycle fiber is
therefore the direct sum of the two rank-one fibers of \(L\).
If \(T\in k^\times\) is the monodromy of \(L\) on the punctured
normalization, a suitable choice of bases makes the nearby monodromy
\[
 T_f=\begin{pmatrix}0&T\\1&0\end{pmatrix}.               \tag{11}
\]
In particular \(T_f\ne I\), over every field, including characteristic
two.

The specialization triangle
\[
 K_0\longrightarrow(\psi_fK)_0
       \longrightarrow(\phi_fK)_0\longrightarrow K_0[1]
\]
is equivariant for the identity on \(K_0\) and \(T_f\) on the nearby
cycles. If (10) held, its first arrow would be an isomorphism and
would force \(T_f=I\), contradicting (11). This proves the proposition.

This proof does not require perverse semisimplicity. For comparison,
the perverse calculation gives the same obstruction numerically.
The middle extension of \(L[1]\) to the cusp has stalk
\(\ker(T-1)\) in degree \(-1\) and no degree-zero stalk.
Its generic linear vanishing cycle has dimension
\[
 2-\dim\ker(T-1)\ge1.                                  \tag{12}
\]
Thus its characteristic cycle contains the full cotangent fiber at
the cusp with positive multiplicity. A perverse object with the same
generic rank has this IC object as its unique non-point constituent;
point constituents only add positive fiber multiplicity.
After a uniform shift, the microlocal perverse criterion supplies the
same conclusion for a putative clean object.

No local-system summand on the ambient base is silently discarded:
at the zero covector it is visible and violates support on the cusp
unless it is zero. An argument performed only away from the zero
section would not justify this step and is not the assertion proved
here.

The same proof gives a useful special case of the local conjecture.
Let \(C\) be any reduced plane-curve germ, and require a clean object
with generic rank one on the conormal of every branch, at the whole
zero-covector germ. For a generic linear function, a branch of
multiplicity \(m\) contributes \(m\) nearby fibers with cyclic
permutation monodromy. If \(m>1\), that summand's monodromy cannot be
the identity. Thus every branch must be smooth. For a smooth branch,
the same argument forces its puncture monodromy to be trivial.
The normalization of its conormal is then a disjoint union of smooth
immersed Lagrangian surfaces, and the corresponding CM extension is
the sum of the smooth branch extensions. The derivative complexes are
exact and its isolated local correction is zero. Thus, for these
conormal surface germs, clean extension implies the desired vanishing
for the CM hull. This statement uses the conormal polarization and
does not cover an arbitrary Lagrangian surface.

## 5. Sources and scope

- Nadler--Shende, *Sheaf quantization in Weinstein symplectic manifolds*,
  Remark 9.24: equality of the usual cotangent microsheaf category and
  its contactification construction with fiber polarization.
  [Primary preprint](https://arxiv.org/pdf/2007.10154v4).

- Massey, *Notes on Perverse Sheaves and Vanishing Cycles*, the nearby
  and vanishing cycle discussion, Section 3, pp. 27--32 of version 13:
  the specialization
  triangle carries monodromy equal to the identity on the stalk
  term, and the canonical/variation maps factor \(I-T_f\).
  [Author's preprint](https://arxiv.org/abs/math/9908107).

- Hotta--Takeuchi--Tanisaki, *D-modules, Perverse Sheaves, and
  Representation Theory*, Section 8.2: minimal extensions and simple
  perverse constituents. The elementary proof above uses only the
  specialization triangle; the IC calculation is a second check.
  [Text](https://www.math.utah.edu/~ptrapa/math-library/hotta-kashiwara/hotta-kashiwara-book.pdf).

The derivative calculation agrees with
[the earlier geometry note](arbitrary_spectral_geometry_reduction.md).
The additional conclusion here is that this positive-defect surface
cannot carry the clean microlocal extension required by the conjecture.
It therefore supports the conjecture in this test case and supplies
no counterexample or general theorem.
