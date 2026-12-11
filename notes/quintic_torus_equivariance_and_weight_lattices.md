# Torus equivariance and completed weight lattices on the quintic cone

6 September 2026. This supplies categorical and lattice inputs for the
separate proposed weight-recurrence obstruction. It does not assume that
the classical symbol is Cohen--Macaulay, and it does not use
algebraization to an ordinary differential module.

## 1. Setting and statement

Let
\[
 Y=\{(a,b,c,d)=(u^5,u^4v,uv^4,v^5)\}\subset V=\mathbf C^4,
 \qquad
 \Omega=da\wedge dd-\frac53\,db\wedge dc.
\]
Write \(\lambda_{\rm rad}=\iota_{\frac12 E}\Omega\), where \(E\)
is the ordinary radial Euler vector field. The normalization is
\(\mathbf C^2/\mu _5\), with scalar \(\mu _5\)-action; it is an
isomorphism away from the vertex. In particular
\(\pi _1(Y^{\rm reg})=\mathbf Z/5\).

Start with an actual clean, complex-constructible, complex-coefficient
microsheaf germ on \(Y\), with rank-one microstalk in one degree on its
smooth locus and the canonical complex Maslov data. Use the
[weight-one enhancement](quintic_weight_one_microlocal_comparison.md)
with constant extra angular factor. After a uniform shift it is
perverse. Microlocal Riemann--Hilbert gives a regular holonomic
microdifferential object on the contactification, and its canonical
regular lattice gives a good formal \(W\)-lattice \(Q\). Set
\[
 N=Q[\hbar^{-1}],\qquad F=Q/\hbar Q.
\]
Here \(Q\) is coherent and \(\hbar\)-torsion-free, and \(F\) is
torsion-free of rank one over the reduced ring of \(Y\).
These are the canonical-lattice assertions reviewed in
[the regular-lattice audit](regular_holonomic_cm_lattice_audit.md).

The following consequences are sufficient for the algebraic
weight argument.

**Proposition.** The Hamiltonian torus with coordinate weights
\((5,3,-3,-5)\) acts on \(Q\). Put \(Z=ad\), and use Weyl
conventions
\[
 [d,a]=\hbar,\qquad [c,b]=-\frac35\hbar.
\]
If \(D_{\rm tor}\) is the infinitesimal action, there is one scalar
\(\lambda(\hbar)\in\mathbf C[[\hbar]]\) such that
\[
 D_{\rm tor}-\frac{5(ad-bc)}{\hbar}
                  =\lambda(\hbar)\operatorname{id}_N.
\tag{1}
\]
After completion at the vertex and at \(\hbar=0\), each torus
weight space is a free rank-one module:
\[
                 \widehat Q_k\simeq\mathbf C[[Z,\hbar]]
                 \qquad(k\in\mathbf Z).
\tag{2}
\]
An integral shift of the indexing may arise from the choice of
linearization. There are nonzero weight spaces for every integer,
so this shift does not change their range. Consequently
\[
 5(ad-bc)|_{\widehat Q_k}
            =\hbar\bigl(k-\lambda(\hbar)\bigr)\operatorname{id}.
\tag{3}
\]
Changing the convention for \(D_{\rm tor}\) reverses all weight
indices simultaneously. Formula (1) fixes the convention here.

The completion in (2) is deliberate. No assertion that all the
analytic representatives have a common domain of convergence is
needed for this formal consequence.

## 2. Why the torus action descends

The action is
\[
 g_t(a,b,c,d)=(t^5a,t^3b,t^{-3}c,t^{-5}d).
\tag{4}
\]
On the normalization it is induced by
\[
                         (u,v)\longmapsto(tu,t^{-1}v).
\tag{5}
\]
It preserves \(\Omega\), commutes with radial dilation, and therefore
preserves \(\lambda_{\rm rad}\). Its contact lift fixes the additional
contact coordinate. The Hamiltonian is \(5(ad-bc)\), up to the
Hamiltonian sign convention, and vanishes on \(Y\). It also commutes
with the integral weight-one action \((3,2,-1,-2)\) used in the
complex-contact enhancement.

There are two distinct assertions here: transport along the universal
cover of the torus, and descent around its circle. The
contact-isotopy argument of
[Nadler--Shende, Remark 9.23](https://arxiv.org/pdf/2007.10154v4)
gives the former: the transported object's time covectors are zero.
The complex action movie is written explicitly in
[Côté--Kuo--Nadler--Shende, Lemma 7.22](https://arxiv.org/pdf/2406.16222v2).
Thus the family is locally constant in the group parameter. On the
universal cover, transport normalized at the identity is coherent;
the cocycle follows by comparing the resulting locally constant
families on the simply connected two-parameter cover.

For this action the return around the circle is the identity.
Indeed (5), with \(|t|=1\), is a closed loop in
\(\mathbf C^2\setminus\{0\}\), which is simply connected.
Hence its image in \(Y^{\rm reg}\) has trivial fundamental-group
class. The linear symplectic loop (4) is also nullhomotopic in
\(\operatorname{Sp}(4,\mathbf C)\), so the canonical complex Maslov
data introduces no additional return. The constant angular factor
in the chosen enhancement is unchanged by this commuting action.

It remains to check that identity on the smooth microline means
identity on the full object. Under microlocal Riemann--Hilbert,
the image of the difference of these two endomorphisms is coherent.
If nonzero and supported only at the contact vertex, its conification
would have characteristic dimension below the holonomic minimum.
Involutivity therefore forces that image to be zero. Equivalently,
endomorphisms restrict injectively to the smooth characteristic
locus in this situation. This argument concerns maps between
coherent modules; it makes no assertion about coherent images in
arbitrary local-cohomology sheaves.

The universal-cover action consequently descends to a genuine
torus action. It can be retained during the weight-one enhancement:
the two actions commute, and the product construction uses a
constant angular local system. The equivariant Riemann--Hilbert
correspondence, [CKNS, Theorem 7.23](https://arxiv.org/pdf/2406.16222v2),
then gives the corresponding holomorphic action on the regular
microdifferential object. Its canonical regular lattice is invariant
under this filtered contact action. Completion and passage to the
formal \(W\)-lattice retain that action.

This proof does not cancel monodromy by a nonconstant scalar
\(\exp(\alpha\log t)\). Such a twist generally changes strong
equivariance into quasi-equivariance and would not justify the
stated use of equivariant Riemann--Hilbert.

## 3. The scalar in the quantum moment operator

Directly from the Weyl relations,
\[
 \left[\frac{5(ad-bc)}{\hbar},(a,b,c,d)\right]
                            =(5a,3b,-3c,-5d).
\]
The differentiated torus action has the same commutators with
coefficients. Hence their difference is \(W\)-linear.
This is also the general identity for quasi-equivariant modules in
[Kashiwara--Rouquier, equation (2.2), Section 2.4.2](https://www.math.ucla.edu/~rouquier/papers/micro.pdf).

On a sufficiently small smooth characteristic chart, multiplicity
one makes \(N\) a simple rank-one quantization. Its endomorphism
sheaf is the constant field \(\kappa=\mathbf C((\hbar))\). One can
check this in the standard model: after sending the smooth
Lagrangian to a zero section, an endomorphism is multiplication by
an element annihilated by every tangent derivative, hence by a
formal scalar. The same calculation is invariant under quantized
Darboux transformations. Connectedness of \(Y^{\rm reg}\) makes
the scalar one common element of \(\kappa\).

Subtract this scalar from \(D_{\rm tor}-5(ad-bc)/\hbar\).
The resulting coherent endomorphism of \(N\) vanishes on the
smooth locus. Its image, if nonzero, would be supported only at
the vertex; the same dimension argument as above gives zero.
This proves (1) initially with \(\lambda\in\kappa\).

Both operators in (1) preserve \(Q\). This is already known for
\(D_{\rm tor}\). For the other operator, \(ad-bc\) annihilates
the reduced symbol \(F\), so
\[
                  (ad-bc)Q\subset\hbar Q.
\]
Division by \(\hbar\) is unambiguous inside \(N\). A scalar
preserving a nonzero separated good lattice has no negative
\(\hbar\)-valuation: otherwise that lattice would equal a positive
power of \(\hbar\) times itself. Thus
\(\lambda\in\mathbf C[[\hbar]]\).

The scalar is obtained before completing at the vertex.
Completion preserves this equality. There is no need to assume
that all endomorphisms of the fully completed singular module
are themselves scalars.

## 4. The classical weight spaces

Let
\[
 A=\mathbf C[[u^5,u^4v,uv^4,v^5]],\qquad
 B=\mathbf C[[u,v]]^{\mu _5}.
\]
The reflexive extension of \(F|_{Y^{\rm reg}}\) to the
normalization is one of the rank-one modules
\[
 M_j=\{f(u,v): f(\zeta u,\zeta v)=\zeta^j f(u,v)\},
                         \qquad j\in\mathbf Z/5.
\]
This is the formal local classification for the scalar cyclic quotient:
the reflexive pullback to the regular ring \(\mathbf C[[u,v]]\)
is a free rank-one module, and its descent character is a character
of \(\mu _5\). A weight generator on the cover identifies its
equivariant structure. No assertion about arbitrary analytic line
bundles on a punctured neighborhood is needed.
Torsion-freeness gives an injection
\[
                     \widehat F\hookrightarrow M_j
\]
with finite-length quotient. The injection is equivariant after
choosing the induced linearization on \(M_j\). Its ambiguity is
an integral torus character.

For a fixed torus weight \(k\), the monomials in \(M_j\) satisfy
\[
              a-b=k,\qquad a+b\equiv j\pmod5,
              \qquad a,b\ge0.
\]
Here \(a,b\) in this display are exponents, not ambient coordinates.
Two successive solutions differ by \((5,5)\). A solution exists
for every integer \(k\). Therefore
\[
              (M_j)_k=u^{a_k}v^{b_k}\mathbf C[[Z]],
                       \qquad Z=u^5v^5.
\]
The weight space \(\widehat F_k\) is a finite-colength submodule
of this free module over the DVR \(\mathbf C[[Z]]\). It is
nonzero and free of rank one. This is true even when \(F\) has
depth one at the vertex; no Cohen--Macaulay conclusion is used.

## 5. Lifting a weight space through the formal parameter

Choose a finite polarization at the vertex. The good lattice is
finite over the corresponding commutative base with \(\hbar\).
Its completed module is thus Noetherian, separated, and complete;
\(\hbar\)-torsion-freeness is preserved by this completion.
The topology can equivalently be taken from all the ambient
coordinates and \(\hbar\), since the central characteristic support
is finite over the polarization and its chosen fiber is the vertex.
This latter description makes its invariance under (4) transparent.

On each finite jet the torus action is a finite-dimensional
holomorphic representation and has exact integral weight
projections. Taking compatible projections and inverse limits
gives exact weight projections on the completed module and on its
\(\hbar\)-truncations. In particular
\[
       \widehat Q_k/\hbar\widehat Q_k
                            =\widehat F_k.
\tag{6}
\]
The action of the commuting operators \(Z=ad\) and \(\hbar\)
makes this a module over \(\mathbf C[[Z,\hbar]]\).

Choose a generator of the right side of (6), and lift it in
weight \(k\). Successive \(\hbar\)-adic approximation expresses
each element of \(\widehat Q_k\) uniquely as
\[
                    \sum_{n\ge0}\hbar^n f_n(Z)e_k,
                       \qquad f_n(Z)\in\mathbf C[[Z]].
\]
Existence uses completeness and (6). For uniqueness, reduction
modulo \(\hbar\) first gives \(f_0=0\), and
\(\hbar\)-torsion-freeness then permits induction. This proves
(2). Equation (3) follows from the definition of a weight.

## 6. Scope of the input

The proposition applies to the canonical lattice of the stated
actual complex regular microlocal extension, obtained with the
specified equivariant enhancement. It does not assume that an
arbitrary formal \(W\)-module has such an enhancement.
Nor does it change an arithmetic finite-field object into a
complex one.

These inputs allow the
[torus-weight obstruction](quintic_torus_weight_obstruction.md)
to consider *all*
finite-colength canonical symbols inside the modules \(M_j\).
The contradiction itself is the separate recurrence proved in that
note. Combining the two arguments is a complex-category conclusion;
neither note supplies a finite-field to complex coefficient transfer.
