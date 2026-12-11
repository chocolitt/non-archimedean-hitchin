# First-order holomorphic quantization already forces zero Chern classes

## Scope and status

This note proves a sufficient condition for a quantization with integral
normal finite spectral support to produce the desired Higgs bundle.
The main point is that a first-order holomorphic quantization suffices;
one does not need an all-orders formal quantization or a separate
singular Riemann--Roch calculation.

It does **not** construct such a holomorphic realization from the real
constructible sheaf \(F\) on \(X_{\mathbf R}\times S^1\), or from the
arithmetic lattice sheaf \(\mathcal P\). That remains the comparison
problem. A characteristic-\(p\) microline is not itself a complex
algebraic line bundle.

## 1. An elementary Chern-class lemma

Let \(X\) be a compact Kähler manifold, and let \((E,\theta)\) be a
holomorphic Higgs bundle. Thus
\[
\theta:E\to E\otimes\Omega_X^1,\qquad \theta\wedge\theta=0.
\]
Put \(A=\mathbf C[\varepsilon]/(\varepsilon^2)\).

**Lemma.** Suppose there is a holomorphic vector bundle \(E_A\) on
\(X\times\operatorname{Spec}A\), reducing to \(E\), and a holomorphic
\(\varepsilon\)-connection
\[
\nabla_\varepsilon:E_A\to E_A\otimes\Omega_X^1,
\qquad
\nabla_\varepsilon(fs)
=f\nabla_\varepsilon(s)+\varepsilon\,df\otimes s,
\qquad
\nabla_\varepsilon\bmod\varepsilon=\theta.
\]
Then all positive-degree rational Chern classes of \(E\) vanish.
Integrability of the lifted operator is not needed: integrability of
its special Higgs field is enough.

**Proof.** Smoothly trivialize the first-order deformation of \(E\).
This is possible because the sheaf of smooth endomorphisms is fine.
The holomorphic structure and the lifted operator have the form
\[
\bar\partial_A=\bar\partial_E+\varepsilon a,\qquad
\nabla_\varepsilon=\theta+\varepsilon D,
\]
where \(a\) is an endomorphism-valued \((0,1)\)-form and \(D\) is a
smooth \((1,0)\)-connection. We use the total degree on differential
forms and extend these operators to forms with the usual graded
Leibniz rule.

The holomorphicity equation is
\[
[\bar\partial_A,\nabla_\varepsilon]=0.
\]
Its coefficient of \(\varepsilon\) gives
\[
B:=[\bar\partial_E,D]=-(a\theta+\theta a).
\tag{1}
\]
Here \(B\) is the \((1,1)\)-curvature of
\(\bar\partial_E+D\), and represents the Atiyah class of \(E\), up to
the harmless sign/normalization convention.
There is no missing derivative of \(\theta\) in (1): that derivative
occurs in the separate \((2,0)\) integrability equation for the lifted
operator, which is not being used.

In the graded algebra of endomorphism-valued forms put
\[
\delta=[\theta,-].
\]
Since \(\theta^2=0\), one has
\[
\delta^2=0,\qquad \delta a=\theta a+a\theta=-B.
\]
As \(\delta\) is an odd derivation and \(\delta(\delta a)=0\),
\[
(\delta a)^n
=\delta\!\left(a(\delta a)^{n-1}\right)
\qquad(n\ge1).
\]
The graded trace annihilates graded commutators. Hence
\[
\operatorname{Tr}(B^n)=0\qquad(n\ge1).
\tag{2}
\]

Traces of powers of the Atiyah class give the Hodge Chern-character
classes. Thus (2) gives \(\operatorname{ch}_n(E)=0\) in
\(H^n(X,\Omega_X^n)\) for \(n>0\). On a compact Kähler manifold,
Hodge decomposition identifies these with the usual complex Chern
classes, and rational cohomology injects into complex cohomology.
Therefore all positive rational Chern classes vanish.
For the underlying characteristic-class construction, see
[Atiyah, *Complex analytic connections in fibre bundles*](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf).
\(\square\)

Equivalently, a useful sufficient obstruction criterion is
\[
\operatorname{At}(E)\in
\operatorname{im}\!\left(
[\theta,-]:H^1(X,\operatorname{End}E)
\longrightarrow H^1(X,\operatorname{End}E\otimes\Omega_X^1)
\right),
\tag{3}
\]
with the usual graded sign conventions. The trace argument above
applies directly to (3). The first-order lift supplies (3); neither
an arbitrary coefficient extension nor an arbitrary self-extension
of a constructible sheaf supplies it automatically.

## 2. The singular spectral consequence

Let \(X\) be a smooth projective complex surface and let
\(Y\subset T^*X\) be integral and normal, finite of degree \(r\) over
\(X\). Put \(U=Y_{\rm reg}\), with inclusion \(j:U\hookrightarrow Y\).
Suppose the quantization has supplied an actual algebraic line bundle
\(L_U\), and put
\[
M=j_*L_U.
\]
The sheaf \(M\) is the unique rank-one reflexive extension. On a normal
surface it is Cohen--Macaulay, so
\[
E=\pi_*M
\]
is locally free on \(X\). The tautological covector gives its Higgs
field \(\theta\).

If this Higgs bundle admits the first-order holomorphic lift of
Section 1, then
\[
\operatorname{ch}(E)=r.
\]
Its generic spectral module is one-dimensional over \(K(Y)\), so
there is no nonzero proper invariant \(K(X)\)-subspace. Consequently
the Higgs bundle is stable for every polarization.

Thus the first-order condition resolves all normal singularities
**conditional on constructing that holomorphic lift of the actual
reflexive spectral module**. No separate local defect computation is
required for this implication, and it does not depend on the residue
characteristic of the original representation.

## 3. Formulation in quantization language

One precise sufficient package is an \(A\)-flat module over
\[
\mathcal D_{X,\varepsilon}
=\mathcal R_\hbar(\mathcal D_X)
 \otimes_{\mathbf C[\hbar]}A,\qquad \hbar\mapsto\varepsilon,
\]
finite over \(\mathcal O_X\otimes A\), whose reduction as a
\(\operatorname{Sym}T_X\)-module is \(\pi_*M\), with \(M\) rank-one
reflexive on the prescribed \(Y\).
This is the **untwisted** first-order Rees algebra of differential
operators. The module need not be graded or fiber-dilation equivariant;
the desired spectral support is generally nonconic.

Flatness over the dual numbers means
\(\ker(\varepsilon)=\operatorname{im}(\varepsilon)\); it should not be
called "\(\varepsilon\)-torsion-freeness." Since the reduction is
locally free over \(\mathcal O_X\), this flat module is locally free
over \(\mathcal O_X\otimes A\). Its operator action gives the
integrable \(\varepsilon\)-connection used above.

The proposed property of \(F\) is to admit such a compatible
holomorphic first-order realization, with its smooth-locus microlocal
datum yielding the specified \(L_U\). Establishing this compatibility
is not part of the elementary lemma.

The [Côté--Kuo--Nadler--Shende microlocal Riemann--Hilbert theorem](https://arxiv.org/html/2406.16222v2#S7.SS4)
provides a related mechanism on complex contact manifolds. It is not
an automatic comparison for our real periodic sheaf. Moreover,
[their Section 8.1, footnote 8](https://arxiv.org/html/2406.16222v2#S8.SS1)
distinguishes the canonical half-form-twisted WKB algebra from the
untwisted algebra needed here. A Laurent WKB module alone does not
specify a lattice at \(\hbar=0\). Neither the holomorphic enhancement,
the correct untwisting, nor the required lattice should be suppressed.

## 4. Why simpler sheaf conditions have not supplied this

Generic rank-one microstalks do not determine the singular coherent
module or its first-order holomorphic quantizability.
Perversity, intermediate extension, and self-duality do not by
themselves provide equation (3) under a comparison established here.

There is also a useful obstruction to obtaining the answer merely
from a self-Ext Euler characteristic. For every rank-\(r\) Higgs
bundle on a surface,
\[
\begin{aligned}
\chi_{\rm Higgs}(E,E)
&=\sum_{q=0}^2(-1)^q
  \chi(X,\operatorname{End}E\otimes\Omega_X^q)\\
&=\int_X\operatorname{ch}(\operatorname{End}E)
  \operatorname{td}(TX)
  \operatorname{ch}(\lambda_{-1}\Omega_X^1)\\
&=r^2\int_X c_2(TX).
\end{aligned}
\]
The last identity follows because
\(\operatorname{ch}(\lambda_{-1}\Omega_X^1)\) has no terms below
degree four and its degree-four term is \(c_2(TX)\).
Thus this Euler number is independent of the Chern classes we need
to control.

## 5. Boundary of the audited first-order statement

For the proof above, the classical spectral sheaf is assumed
reflexive/CM, so its pushforward is a vector bundle.
It is plausible that a merely pure classical sheaf suffices:
the derived Atiyah-class version of (3) would give its vanishing
Chern classes, and Higgs Bogomolov applied to the double dual would
then remove its finite-length defect. The required deformation
identity for a non-locally-free classical sheaf is not proved in
this note and is not included in the stated theorem.

There is a separate, stronger all-orders criterion for a pure
classical fiber: a coherent flat formal family with an integrable
\(\hbar\)-connection has flat generic fiber, so properness and
Riemann--Roch force the classical Chern numbers to vanish; the
double-dual/Bogomolov argument then gives reflexivity. That route
does not justify silently replacing CM by purity in the
first-order lemma.
