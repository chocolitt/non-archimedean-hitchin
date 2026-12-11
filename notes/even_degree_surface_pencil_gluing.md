# Even-degree spectral gluing directly on a projective surface

5 September 2026.

The kernel construction for
[two even-degree spectral factors](even_degree_pencil_spectral_gluing.md)
also works directly on a smooth projective surface. Stability survives;
the new condition is the second Chern class. When the line carrying
the spectral direction has square zero, this gives a complex local
system without assuming factorization through a curve.

## 1. Statement

Let \(X\) be a smooth connected projective complex surface, let \(H\)
be an ample divisor, and let
\[
 \iota:L\longrightarrow\Omega_X^1
 \tag{1}
\]
be a nonzero morphism from a line bundle. It is an injection of
sheaves; its image need not be a subbundle everywhere. Fix an even
integer \(d\ge2\), a nonzero section
\[
 q\in H^0(X,L^d),\qquad D=\operatorname{div}(q),
 \tag{2}
\]
and distinct nonzero constants \(\alpha,\beta\). Assume the
polynomials \(\lambda^d-\alpha q\) and
\(\lambda^d-\beta q\) are irreducible over \(\mathbb C(X)\), after
rationally trivializing \(L\).

**Theorem.** There is an integrable Higgs bundle
\((F,\theta)\), with values in \(\Omega_X^1\), whose underlying
vector bundle is
\[
 F=L^{d/2}\oplus L^{-d/2}
       \oplus\bigoplus_{j=1}^{d-1}
                   (L^{d/2-j})^{\oplus2}.
 \tag{3}
\]
Its determinant is trivial and its trace is zero. Its spectral
datum is the image under (1) of the \(L\)-valued polynomial
\[
 (\lambda^d-\alpha q)(\lambda^d-\beta q).
 \tag{4}
\]
If \(L\cdot H>0\), this Higgs bundle is \(H\)-stable. Its rational
Chern classes satisfy
\[
 c_1(F)=0,\qquad
 c_2(F)=-\frac{d(d^2+2)}{12}\,c_1(L)^2.
 \tag{5}
\]
Consequently, if \(L^2=0\), the datum (4) is realized by a complex
\(\mathrm{SL}_{2d}\)-local system on \(X\). This local system is
irreducible when \(L\cdot H>0\).

The remaining possible case \(L\cdot H=0\) also gives realization:
then \(L\) is torsion and the construction is polystable. The
details appear in Section 5.

The polynomial in (4) is an \(L\)-valued polynomial. After applying
\(\iota\), its coefficients lie in
\(H^0(X,\operatorname{Sym}^k\Omega_X^1)\). We assert equality of
these Higgs spectral data, not an isomorphism between the spectral
scheme in \(\operatorname{Tot}(L)\) and its image in \(T^*X\) at
points where (1) vanishes on the fiber.

## 2. Locally free gluing and integrability

For \(c=\alpha,\beta\), form the spectral algebra
\[
 B_c=\bigoplus_{j=0}^{d-1}L^{-j}
 \tag{6}
\]
with its \(L\)-valued companion Higgs operator \(T_c\), given by
multiplication by \(\lambda\) with relation \(\lambda^d=cq\).
Taking the constant coefficient modulo \(q\) gives a surjective
morphism
\[
 \epsilon_c:B_c\longrightarrow\mathcal O_D.
 \tag{7}
\]
This is a morphism of \(L\)-valued Higgs sheaves when
\(\mathcal O_D\) has zero Higgs field: the constant coefficient
of \(T_c(s)\) is divisible by \(q\).

Set
\[
 0\longrightarrow E\longrightarrow B_\alpha\oplus B_\beta
 \xrightarrow{\epsilon_\alpha-\epsilon_\beta}
 \mathcal O_D\longrightarrow0.
 \tag{8}
\]
The divisor \(D\) is Cartier, even if nonreduced. The difference
map on the two constant summands has kernel
\(\mathcal O_X\oplus\mathcal O_X(-D)\). Thus
\[
 E\simeq\mathcal O_X\oplus L^{-d}
          \oplus\bigoplus_{j=1}^{d-1}(L^{-j})^{\oplus2}.
 \tag{9}
\]
In particular \(E\) is locally free on the entire surface; no
double-dual repair or assertion about kernels of arbitrary
torsion quotients is needed. The kernel inherits an \(L\)-valued
operator \(T\). Put \(F=E\otimes L^{d/2}\), with the tensor
factor carrying zero Higgs field. Equations (3) and
\(\det F\simeq\mathcal O_X\) follow immediately.

Compose \(T\) with \(\iota\) to obtain
\(\theta:F\to F\otimes\Omega_X^1\). Locally, after trivializing
\(L\), write \(\iota(1)=\omega\). Then \(\theta=T\otimes\omega\),
and
\[
 \theta\wedge\theta=T^2\otimes(\omega\wedge\omega)=0.
 \tag{10}
\]
This proves integrability, including at zeros of \(\iota\).
No closedness assumption on this locally written \(\omega\)
is required for the algebraic Higgs integrability condition.
The generic polynomial of \(F\) is (4); trace and global
coefficients follow by equality on the generic point.

## 3. Stability and saturation on the surface

Put \(\ell_H=c_1(L)\cdot H\). Since \(\iota\) is nonzero at the
generic point, a generic subspace is \(\theta\)-invariant exactly
when it is \(T\)-invariant. For example, contract with a
\(\mathbb C(X)\)-linear functional on \(\Omega^1_{\mathbb C(X)}\)
which takes the nonzero generic value of \(\iota\) to one.

The characteristic algebra is the product of the two distinct
degree-\(d\) fields in (4). The generic module has rank one over
each field. Its only nonzero proper invariant subspaces are
the two field factors, each of rank \(d\).

The intersection of \(E\) with the first field factor is
\[
 E_\alpha=\ker(B_\alpha\to\mathcal O_D).
 \tag{11}
\]
It is saturated. Indeed, projection to \(B_\beta\) gives an
exact sequence of vector bundles
\[
 0\longrightarrow E_\alpha\longrightarrow E
       \longrightarrow B_\beta\longrightarrow0.
 \tag{12}
\]
Surjectivity follows by matching the constant coefficient
using (7). The same assertion holds with the two indices
interchanged. These exact sequences also rule out a hidden
codimension-two saturation correction.

Since \(\mathcal O_X(-D)\simeq L^{-d}\), (11) has degree
\[
 \deg_H E_c=-\frac{d(d+1)}2\,\ell_H.
 \tag{13}
\]
After tensoring by \(L^{d/2}\), either invariant saturated
rank-\(d\) subbundle has degree
\[
 -\frac{d(d+1)}2\ell_H+\frac{d^2}2\ell_H
       =-\frac d2\ell_H.
 \tag{14}
\]
If \(\ell_H>0\), this is negative, while \(\deg_H F=0\).
Any invariant subsheaf with the same generic subspace is
contained in the indicated saturation and has no greater
degree. Thus (14) proves \(H\)-stability.

## 4. Chern classes and the flat conclusion

Let \(\ell=c_1(L)\in H^2(X,\mathbb Q)\). The exponents of \(L\)
in (3) have sum zero and squared sum
\[
 2(d/2)^2+
       2\sum_{j=1}^{d-1}(d/2-j)^2
       =\frac{d(d^2+2)}6.
 \tag{15}
\]
Consequently
\[
 \operatorname{ch}_2(F)
      =\frac{d(d^2+2)}{12}\ell^2.
 \tag{16}
\]
Since \(c_1(F)=0\), one has \(c_2(F)=-\operatorname{ch}_2(F)\),
which proves (5). The same polynomial identity holds in the
Chow ring, but the vanishing needed below is cohomological.

If the self-intersection number \(L^2\) is zero, then
\(\ell^2=0\) in \(H^4(X,\mathbb Q)\), since \(X\) is a connected
smooth projective surface. Thus every positive rational Chern
class of \(F\) vanishes. The stable Higgs bundle has a harmonic
metric and corresponds to an irreducible complex local system
by [Simpson, *Higgs bundles and local systems*, Section 1,
the nonabelian Hodge theorem](https://www.numdam.org/item/PMIHES_1992__75__5_0/).
Its determinant Higgs bundle is \((\mathcal O_X,0)\), so the
corresponding determinant local system is trivial. This gives
the stated \(\mathrm{SL}_{2d}\)-realization.

The formula also explains the limitation when \(L^2<0\):
the constructed bundle has positive second Chern number.
It therefore cannot underlie the required harmonic flat
bundle. This is a limitation of this particular construction,
not an obstruction to another Higgs bundle with the same
spectral datum. The Higgs Bogomolov inequality is consistent
with this: under the positive-slope hypotheses it forces
\(L^2\le0\), not equality.

## 5. The zero-slope case

The existence of \(q\ne0\) implies \(\ell_H\ge0\):
\(d\ell_H=D\cdot H\), and \(D\) is effective. If \(\ell_H=0\),
ampleness implies \(D=0\). Hence \(q\) trivializes \(L^d\);
in particular \(L\) is torsion and its rational Chern class
vanishes.

Now \(\mathcal O_D=0\), so (8) is simply
\(E=B_\alpha\oplus B_\beta\). Each summand, after the common
torsion-line twist \(L^{d/2}\), is stable of slope zero:
its generic characteristic algebra is a field, so no proper
invariant generic subspace exists. All its rational Chern
classes vanish because its underlying bundle is a direct
sum of powers of the torsion line \(L\).

Thus \(F\) is polystable of slope zero with vanishing rational
Chern classes and trivial determinant. Simpson's theorem
gives a semisimple complex \(\mathrm{SL}_{2d}\)-local system.
No strict stability of the rank-\(2d\) direct sum is asserted.

## 6. Even pencils and scope

Suppose \(L^2=0\) and a fixed nonzero \(q\in H^0(X,L^d)\),
with \(d\) even, has integral binomial spectrum. For any even
number \(e\) of factors, pair the factors of a general
polynomial
\[
 \prod_{i=1}^{e}(\lambda^d-\alpha_i q).
 \tag{17}
\]
The theorem and direct sum give a semisimple complex
\(\mathrm{SL}_{ed}\)-realization after applying \(\iota\).
The ordinary proper Hitchin map on \(X\) includes all
degenerate coefficient limits, allowing zero or repeated
\(\alpha_i\). A scalar trace can be restored with a
topologically trivial Higgs line.

This is a direct surface theorem. It assumes neither a map
to an orbicurve nor an arithmetic local system. Its use for
an arithmetic spectral datum requires checking the displayed
line-bundle, section, irreducibility, and square-zero
hypotheses. It does not prove them for every one-dimensional
spectral direction, and it does not address spectral data
whose generic covectors span a two-dimensional cotangent
space.
