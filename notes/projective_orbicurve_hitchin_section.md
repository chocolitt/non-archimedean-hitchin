# Exact projective realization on an orbicurve

5 September 2026.

Every holomorphic trace-free orbifold Hitchin datum has an exact
complex projective realization. This uses the projective Hitchin
section and requires neither an arithmetic linear lift nor preservation
of a reference central class. It is stronger than a generic projective
approximation statement.

## 1. The projective theorem

Let \(\mathcal C\) be a smooth connected proper effective complex
orbicurve, put \(K=K_{\mathcal C}\), and let \(m\ge2\). Given
\[
 q_k\in H^0(\mathcal C,K^k),\qquad 2\le k\le m,
 \tag{1}
\]
there is a reductive complex \(\mathrm{PGL}_m\)-local system whose
Higgs characteristic polynomial is
\[
                    \lambda^m+q_2\lambda^{m-2}+\cdots+q_m.
 \tag{2}
\]
No spectral smoothness, irreducibility, or multiplicity assumption is
made. The theorem prescribes the trace-free polynomial, not an
orbifold inertia conjugacy class or a central lifting class.

First suppose \(\deg K>0\). On the orbicurve itself form
\[
                      H=\bigoplus_{j=0}^{m-1}K^{-j}
 \tag{3}
\]
and give it the usual companion Higgs field \(\theta(q)\): the
subdiagonal entries are the identity maps, and the last column is
\((-q_m,-q_{m-1},\ldots,-q_2,0)^t\). All entries are intrinsic
maps \(H\to H\otimes K\). The trace is zero and the polynomial
is exactly (2).

At \(q=0\), the generic Higgs operator is one regular nilpotent
Jordan block. Its only invariant generic subspace of rank \(k\) is
the terminal block
\(\bigoplus_{j=m-k}^{m-1}K^{-j}\). The saturation is that terminal
subbundle, and
\[
 \mu\left(\bigoplus_{j=m-k}^{m-1}K^{-j}\right)-\mu(H)
                       =-\frac{m-k}{2}\deg K<0.
 \tag{4}
\]
Thus the vector Higgs bundle is stable in the slope sense, although
its degree need not be zero. It follows that its projectivization is
stable as a \(\mathrm{PGL}_m\)-Higgs bundle.

Let \(g_t\) act on the \(j\)-th summand by \(t^{-j}\). Then
\[
 g_t\bigl(t\theta(q)\bigr)g_t^{-1}
                   =\theta(t^2q_2,\ldots,t^mq_m).
 \tag{5}
\]
Stability is open near the stable zero point. For any fixed \(q\),
the right side of (5) is stable for some sufficiently small nonzero
\(t\). Gauge equivalence and multiplication of a Higgs field by a
nonzero scalar preserve stability, proving stability for every \(q\).
The same proof works after a finite smooth orbifold cover.

Projective orbifold nonabelian Hodge theory gives the claimed flat
projective connection. There is no degree obstruction for this
projective bundle: its adjoint bundle has the required vanishing
rational characteristic classes on the curve. Equivalently, on a
finite smooth cover choose a square root of its canonical line and
twist (3) to a stable degree-zero determinant-trivial Higgs bundle;
the resulting projective harmonic metric descends. It is the
projective metric, not a chosen square root, that descends.

The primary orbifold formulation is
[Alessandrini--Lee--Schaffhauser, Theorem 1.7, Section 4, Lemma 4.3 and Corollary 4.4](https://arxiv.org/pdf/1811.05366).
Their equivariant Hitchin section for the adjoint split group supplies
the projective descent directly. In particular one may obtain the
projective realization in the split real Hitchin component and then
regard it as complex.

## 2. The nonhyperbolic cases

If \(\deg K<0\), all the spaces in (1) vanish, and the trivial
projective local system realizes the zero datum. No finite smooth
orbifold cover is needed for this case.

If \(\deg K=0\), take a finite elliptic orbifold cover. With a
nonzero form \(dz\) on that cover, the coefficients are constant
multiples of \((dz)^k\). The deck derivative character has finite
cyclic image \(\mu_e\), and invariance makes the multiset of roots
of (2) stable under that cyclic action. The diagonal Higgs field
whose entries are those constant roots times \(dz\), with constant
metric, has an honest unitary deck linearization by permutations of
the root eigenspaces. Repeated roots are handled by repeated copies.
Translations act trivially on the fibers.

This descends a flat \(\mathrm{GL}_m\)-bundle, hence a projective
one, with the required trace-free spectrum. There is no need to
make the permutation matrices have determinant one. The details of
the elliptic cover and the root permutation construction are the
ones in
[the odd-rank note, Section 4](odd_rank_orbicurve_hitchin_section.md);
the projective conclusion works in every rank without its final
determinant-one correction.

## 3. Applying algebraic representations

Let \(f:X\to\mathcal C\) be holomorphic, with \(X\) smooth
projective, and suppose a projective arithmetic factor has standard
trace-free building datum \(f^*q\). Apply the theorem on
\(\mathcal C\), pull back, and apply any algebraic representation
\[
                  R:\mathrm{PGL}_m(\mathbf C)
                                      \longrightarrow\mathrm{GL}_N(\mathbf C).
 \tag{6}
\]
Principal/tensor functoriality of nonabelian Hodge theory gives a
semisimple complex rank-\(N\) local system. On the generic spectral
cover, if \(a\) is the trace-free diagonal form with elementary
invariants \(q\), its eigenforms are
\[
                              \{\nu(a)\}_{\nu},
 \tag{7}
\]
where the weights of \(R\) are listed with multiplicity. Thus the
result has precisely the spectrum prescribed by applying \(R\) to
the original projective factor's Cartan differential. Weyl
invariance makes (7) independent of its diagonalization.

This is an exact conclusion, including singular or repeated spectral
values; no limiting argument or fixed-class approximation is needed.
If the factorization is obtained after a smooth projective
modification of \(X\), the resulting linear local system descends
because the modification induces an isomorphism on fundamental
groups, and spectral equality descends over its dense isomorphism
locus.

An arbitrary irreducible representation of \(\mathrm{SL}_m\) need
not descend to (6). Nor does the projective theorem manufacture a
rank-\(m\) linear lift of an arbitrary arithmetic projective factor.
Those are separate central-lifting questions.

## 4. A useful intermediate quotient when the rank is even

On a hyperbolic orbicurve, the projective bundle (3) has central class
\[
 w(H)=-\frac{m(m-1)}2c_1(K)\pmod m.
 \tag{8}
\]
For odd \(m\), this is zero, and the same construction has an
\(\mathrm{SL}_m\)-lift, as proved directly by the odd-rank Hitchin
construction. For even \(m\), (8) is
\((m/2)c_1(K)\pmod m\). Its image under
\(\mu_m\twoheadrightarrow\mu_m/\{\pm I\}\) is zero. Therefore
the canonical projective bundle has a topological lift to
\[
                               \mathrm{SL}_m/\{\pm I\}.
 \tag{9}
\]
The flat connection lifts through this finite covering by pulling
back its horizontal distribution. Reductivity is preserved by a
finite kernel. Its Lie-algebra-valued Higgs field is unchanged.

Consequently (7) also applies, for even \(m\), to every algebraic
representation of \(\mathrm{SL}_m\) on which \(-I\) acts trivially,
even if it does not descend to \(\mathrm{PGL}_m\). In highest-weight
partition notation this is the condition that the total number of
boxes is even. For odd \(m\), all irreducible
\(\mathrm{SL}_m\)-representations are allowed.

This lifting statement concerns the canonical projective section,
whose class is explicitly (8). It makes no assertion about the
central class of the original arithmetic projective representation.

## 5. The same exact section for every adjoint simple group

Let \(G_{\mathbf C}\) be an adjoint complex simple group, with
Cartan algebra \(\mathfrak t\), Weyl group \(W_G\), and homogeneous
basic invariant degrees \(d_1,\ldots,d_\ell\). On a compact
effective hyperbolic complex orbicurve \(\mathcal C\), every point
\[
 q\in\mathcal B_{G_{\mathbf C}}(\mathcal C)
       :=\bigoplus_{j=1}^{\ell}H^0(\mathcal C,K^{d_j})
 \tag{10}
\]
is realized by a reductive \(G_{\mathbf C}\)-local system. Its
principal Higgs bundle has precisely the invariant polynomials
\(q\). This statement includes every simple type and every point
of the base, including the discriminant.

Indeed, choose a finite smooth orbifold cover \(C\to\mathcal C\)
with deck group \(\Sigma\). The pullback of (10) is a
\(\Sigma\)-invariant point of the ordinary Hitchin base. The
Hitchin section for the split real form of \(G_{\mathbf C}\) is
\(\Sigma\)-equivariant and gives an actual equivariant Higgs
bundle, hence an orbifold representation. This is the construction
in [Alessandrini--Lee--Schaffhauser, Theorem 1.7, Lemma 4.3 and
Corollaries 1.8 and 4.4](https://arxiv.org/pdf/1811.05366). Their
group is the real-point group of the adjoint complex group.
Complexifying its representation gives the assertion above. Its
canonical bundle uses the integral principal grading of the
adjoint Lie algebra; no orbifold square root of \(K\) is required.

For an algebraic representation \(R:G_{\mathbf C}\to
\mathrm{GL}_N\), the characteristic coefficients of \(dR(x)\)
are invariant polynomials in \(x\in\mathfrak g\). They therefore
factor through \(\mathfrak g\!\sslash G_{\mathbf C}\simeq
\mathfrak t/W_G\). Consequently the associated complex local
system has the prescribed weight spectrum
\(\{\nu(a)\}_{\nu\in\operatorname{Wt}(R)}\), with
multiplicities, whenever \(a\) is the original Cartan
differential with invariant tuple \(q\). This invariant-polynomial
argument also covers nonregular values: nilpotent parts do not
change characteristic polynomials. As before, no reference
topological type or central lift is prescribed.

## 6. Comparing the intrinsic arithmetic datum after factorization

Suppose an unbounded Zariski-dense representation into an adjoint
simple local-field group has an actual factorization
\[
 \rho=\psi\circ f_*:\pi_1(X')\longrightarrow G_K(K),
 \qquad f:X'\longrightarrow\mathcal C,
 \tag{11}
\]
where \(X'\) is smooth projective and \(\mathcal C\) is a
compact effective hyperbolic orbicurve. Fix the identification
with the complex root datum and the valuation normalization;
one may first make the usual finite scalar extension to a split
group. Let \(u\) be the original pluriharmonic map into the
building \(\Delta(G_K)\).

Construct a \(\psi\)-equivariant harmonic map \(v\) from the
orbifold universal cover by equivariant energy minimization on
the compact orbicurve. Equivalently, minimize in the equivariant
class on a finite smooth orbifold cover, retaining the finite deck
action. On a curve this map is pluriharmonic. Holomorphic
pullback gives the \(\rho\)-equivariant pluriharmonic map
\(v\circ\widetilde f\). These statements can also be checked
on the finite smooth covers of \(\mathcal C\) and \(X'\).

The comparison is made in \(\Delta(G_K)\) itself.
[Deng--Mese, Theorems A(iii) and B](https://ydeng.perso.math.cnrs.fr/harmonic2.pdf)
apply to reductive local-field groups. Theorem B puts the two maps,
locally almost everywhere, in one apartment, where they differ by
a translation. Thus their Cartan differentials agree in that
apartment. Chart changes have Weyl linear part, so all the
intrinsic \(W_G\)-invariant tensors agree. Holomorphic extension
gives equality everywhere. Compactness eliminates the extra
growth conditions in that theorem.

In particular the original invariant datum is \(f^*q\), where
\(q\) is the holomorphic orbifold invariant datum of \(v\).
Apply Section 5, pull the resulting complex principal local system
back to \(X'\), and apply any algebraic representation of
\(G_{\mathbf C}\). The resulting linear spectrum equals that
of the original arithmetic Cartan differential in that
representation. If \(X'\to X\) is a smooth projective
modification, the linear local system and spectral equality
descend as in Section 3.

This comparison does not reconstruct intrinsic invariants from
the characteristic polynomial of one chosen matrix embedding.
Such a reconstruction could forget information, for example
through an outer automorphism. The common-apartment statement
inside the intrinsic \(G_K\)-building avoids that issue. The
factorization (11) remains a hypothesis here; a sufficient
rank-one-differential criterion is proved separately in
[the factorization note](rank_one_building_differential_orbicurve_factorization.md).
