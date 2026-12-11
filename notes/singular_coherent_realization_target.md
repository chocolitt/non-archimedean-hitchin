# A precise target for singular coherent realization

## Status

This note formalizes a sufficient target for a proposed comparison from
the full arithmetic microlocal data of the lattice sheaf \(\mathcal P\).
It does not construct such a comparison. In particular, no independently
defined singular microlocal Todd class or coherent-realization functor
is being asserted.

Let \(X\) be a smooth projective complex surface and let
\(i:Y\hookrightarrow T^*X\) be an integral normal Lagrangian surface,
finite of degree \(r\) over \(X\). Put
\[
U=Y_{\mathrm{reg}},\qquad j:U\hookrightarrow Y,\qquad \pi:Y\to X.
\]
The intended input includes the full microlocal object of \(\mathcal P\)
at singular points, with its coefficient/descent data, not merely its
generic microrank or characteristic cycle. If an ambient quantization
\(F\) is used, its existence and its identification with the prescribed
arithmetic microlocal object remain explicit hypotheses.

## 1. A correction about reflexive extensions

Restriction identifies rank-one reflexive algebraic coherent sheaves
on a normal surface with algebraic line bundles on its regular locus.
Consequently, once an actual algebraic line bundle \(L_U\) has been
constructed, its reflexive extension is uniquely
\[
M=j_*L_U.
\]
The pushforward here is coherent. There is no further independent choice
of reflexive extension at a singular point while keeping \(L_U\) fixed.

What the generic microrank and the rational first Chern class fail to
specify is \(L_U\) itself, including its torsion restrictions to punctured
neighborhoods and its algebraic holomorphic structure. In particular,
the three twisted-cubic local module types restrict to different line
bundles on the punctured germ.

## 2. The sufficient numerical construction statement

The proposed arithmetic/Floer construction should produce an algebraic
line bundle \(L_U\) satisfying
\[
\boxed{
c_1(L_U)=\frac12c_1(\omega_U\otimes\pi^*\omega_X^{-1})
\quad\text{in }H^2(U,\mathbf Q),\qquad
\chi(Y,j_*L_U)=r\chi(X,\mathcal O_X).
}
\tag{1}
\]
Here \(\pi^*\) on \(U\) means the restriction of the given projection.

This is a precise sufficient existence target. Saying that the line is
"obtained from the microlocal data" is not itself a construction or a
defined correspondence. A genuine comparison must supply that missing
operation, retain the full punctured-neighborhood information, and
establish the second equality rather than call it automatic.

To check sufficiency, \(M=j_*L_U\) is rank-one reflexive and hence
Cohen--Macaulay. Its finite pushforward \(E=\pi_*M\) is locally free by
the depth criterion over the regular surface \(X\).
Over the complement of the finite image of \(Y_{\rm sing}\), ordinary
GRR and the first equality in (1) give \(c_1(E)=0\). Removing finitely
many points from \(X\) does not change \(H^2(X,\mathbf Q)\), so this
holds globally. Surface Riemann--Roch gives
\[
c_2(E)=r\chi(\mathcal O_X)-\chi(Y,M)=0.
\]
At the generic point, the spectral module is one-dimensional over
\(K(Y)\). Thus the tautological Higgs bundle has no nonzero proper
invariant subspace over \(K(X)\), and is stable for every polarization.

## 3. A single relative Riemann--Roch class equality

Let
\[
\tau_Y:G_0(Y)\longrightarrow H_{\rm even}(Y,\mathbf Q)
\]
be the homological Riemann--Roch transformation. It is covariant for
proper pushforward and on smooth varieties is
\(\tau_Z(E)=\operatorname{ch}(E)\operatorname{td}(TZ)\cap[Z]\).
These are the standard properties of
[Baum--Fulton--MacPherson, *Riemann--Roch for singular varieties*](https://www.numdam.org/article/PMIHES_1975__45__101_0.pdf).

Define, for an actual coherent sheaf \(M\),
\[
v_\pi(M)=\pi^*\operatorname{td}(TX)^{-1}\cap\tau_Y([M]).
\]
An equivalent formulation of the target (1), for rank-one reflexive
\(M\), is
\[
\boxed{v_\pi(M)=[Y]\quad\text{in }H_{\rm even}(Y,\mathbf Q).}
\tag{2}
\]
This uses rational homology, not rational equivalence in a Chow group.
It demands an actual rank-one reflexive sheaf, not a virtual
\(G_0\)-class or an arbitrary complex.

Here is the equivalence. On \(U\), the Lagrangian tangent identity
implies, through degree four,
\[
\frac{\operatorname{td}(TU)}{\pi^*\operatorname{td}(TX)}
=\exp\!\left(-\frac12c_1(\omega_{U/X})\right).
\]
Hence the first condition in (1) says exactly that
\(v_\pi(M)|_U=[U]\). Their difference is then supported on the finite
set \(Y_{\rm sing}\), and lies in \(H_0(Y,\mathbf Q)\). Since \(Y\)
is connected, its vanishing is detected by its degree. That degree is
\(\chi(Y,M)-r\chi(\mathcal O_X)\): equivalently one may multiply the
class by \(\pi^*\operatorname{td}(TX)\), which does not change a
zero-dimensional correction, and use proper Riemann--Roch.
Conversely, restricting (2) to \(U\) and comparing the degree-two
cohomological part gives the first condition in (1); pushing the
unnormalized equality to a point gives the second.

Pushing (2) to \(X\) immediately gives
\[
\operatorname{ch}(\pi_*M)\cap[X]
=\pi_*v_\pi(M)=r[X].
\]

The upstairs equality (2) is a natural sufficient target modeled on the
smooth argument. It is not claimed necessary for every zero-Chern-class
Higgs realization: in general pushforward may kill a nonzero
degree-two class on \(Y\).

## 4. A precise local form of the singular corrections

Choose a resolution \(\mu:Z\to Y\), an isomorphism over \(U\), which
principalizes \(M\), so \(L=\mu^*M/\mathrm{tors}\) is invertible.
Write \(f=\pi\mu\). Over a singular point \(y\), let
\(E_{y,1},\ldots,E_{y,s}\) be the exceptional curves.

The negative definite intersection matrix uniquely determines an
exceptional rational divisor \(A_y\) by
\[
A_y\cdot E_{y,a}
=\deg(L|_{E_{y,a}})-\frac12K_Z\cdot E_{y,a}.
\]
The omitted \(f^*K_X\) term has zero intersection with each exceptional
curve.

Consider the derivative complex
\[
T_Z\longrightarrow(i\mu)^*T(T^*X)\longrightarrow\Omega_Z^1.
\]
Its first map is injective and its remaining cohomology sheaves
\(\mathcal H^1,\mathcal H^2\) are supported on the exceptional locus.
Let \(\mathcal H^a_y\) be the portions supported over \(y\), and set
\[
C_y=\chi(\mathcal H^2_y)-\chi(\mathcal H^1_y),\qquad
\ell_y=\operatorname{length}_yR^1\mu_*L.
\]
The Euler characteristics are finite because the supports are compact
exceptional curves. Define
\[
\boxed{
d_y(M;i)=-\frac12 A_y^2+\frac1{24}C_y-\ell_y.
}
\tag{3}
\]

This is local in the embedding germ and the coherent module germ.
The generic lengths of \(\mathcal H^1_y,\mathcal H^2_y\) along each
exceptional component agree: over its DVR, take a Smith normal form
for the derivative and use its symplectic transpose. Their codimension
one Chern characters therefore cancel. It follows that \(C_y\) is
the localized integral of
\(\operatorname{ch}_2(\mathcal H^2-\mathcal H^1)\), and globally
\[
\sum_y C_y=\int_Z\bigl(p_1(TZ)-f^*p_1(TX)\bigr).
\]

The number (3) is independent of the adapted resolution. For a blowup
\(\beta:Z'\to Z\) at a point over \(y\), with exceptional curve \(B\),
\[
L'=\beta^*L,\qquad A'_y=\beta^*A_y-\frac12B,\qquad
(A'_y)^2=A_y^2-\frac14,\qquad\ell'_y=\ell_y.
\]
The derivative-complex class changes by
\([\mathcal O_B(-2)]-[\mathcal O_B(1)]\), so \(C'_y=C_y-3\).
The change in (3) is \(1/8-3/24=0\). A common adapted resolution
compares any two choices.

If the rational half-Chern condition in (1) holds, the class
\[
c_1(L)-\frac12(K_Z-f^*K_X)
\]
is exceptional and equals \(\sum_yA_y\). GRR on \(Z\) then gives
\[
v_\pi(M)=[Y]-\sum_{y\in Y_{\rm sing}}d_y(M;i)[y],\qquad
c_2(\pi_*M)=\sum_y d_y(M;i).
\tag{4}
\]
Thus the minimal requirement is \(\sum_y d_y(M;i)=0\).
The pointwise assertion \(d_y(M;i)=0\) for every \(y\) is a stronger
local target; no general positivity that would make these equivalent
has been established.

For the twisted-cubic cone, \(A_y\cdot E=j-\frac12\), \(E^2=-3\),
\(C_y=-1\), and \(\ell_y=0\). Formula (3) gives
\[
d_y(M_j;i)=\frac{j(j-1)}6,\qquad j=0,1,2.
\]
This is the table \(0,0,1/3\) from the preceding calculation.

## 5. What is not yet a comparison theorem

There is no nonzero additive functor from an \(\mathbf F_p\)-linear
microlocal category to a \(\mathbf C\)-linear coherent category:
applying such a functor to \(p\,\mathrm{id}=0\) would give
\(p\,\mathrm{id}=0\) in characteristic zero and hence a zero object.
One must use a specified characteristic-zero lift, a non-additive
correspondence on the distinguished arithmetic objects, or a different
construction. Scalar extension from \(\mathbf F_p\) to \(\mathbf C\)
is not available.

Nor does (2) define a microlocal invariant. To turn this target into a
genuine comparison theorem one must construct \(L_U\) from the actual
microlocal data, identify its punctured-neighborhood line bundles, and
prove (4) has zero total defect for that line bundle. Naming the
desired Euler characteristic a "microlocal index" without defining
such an index does not provide this missing input.

The numerical and local statements here are rigorous formulations of
what would suffice, not a proof or a new categorical bridge.

A subsequent
[first-order holomorphic quantization criterion](first_order_holomorphic_quantization_criterion.md)
gives a structural sufficient condition: a flat first-order lift over
the untwisted Rees algebra, with the actual reflexive spectral
specialization, forces all rational Chern classes to vanish by an
Atiyah-class trace calculation. It does not construct that lift from
the real sheaf quantization.
