# Relative half-forms and an untwisted simple quantization

5 September 2026.

Let \(U\) be a smooth complex surface and let
\(i:\Sigma\hookrightarrow T^*U\) be a closed smooth embedded
Lagrangian submanifold. Write \(p:T^*U\to U\) for projection
and assume \(\pi=p\circ i:\Sigma\to U\) is finite.
This note concerns the fixed cotangent
quantization of differential operators acting on functions on \(U\).
It does not identify that algebra with the canonical half-form
algebroid without accounting for the ambient correction.

## 1. The square root provided by a normalized primitive

Suppose \(E\subset\Sigma\) is a smooth reduced divisor and the
ramification divisor of \(\pi\) on the chosen neighborhood is
\((e-1)E\), for one integer \(e\geq2\). Suppose also that
a holomorphic function \(H\) has
\[
                              \operatorname{div}(H)=(e+1)E.
 \tag{1}
\]
Finite-map duality, or the Jacobian determinant between the two
smooth surfaces, gives
\[
                 K_{\Sigma/U}:=K_\Sigma\otimes\pi^*K_U^{-1}
                              \simeq\mathcal O_\Sigma((e-1)E).
 \tag{2}
\]
Since (1) trivializes \(\mathcal O_\Sigma((e+1)E)\), the
ordinary holomorphic line bundle
\[
                      S=\mathcal O_\Sigma(-E)
                    \quad\text{satisfies}\quad S^{\otimes2}
                                                   \simeq K_{\Sigma/U}.
 \tag{3}
\]
Only (3) is used in the quantization argument below. It must be an
actual line-bundle square root with an isomorphism, not only an
equality of rational Chern classes. No flat connection on \(S\)
is required.

## 2. The two half-form twists cancel relatively

Write \(\mathcal W_U\) for the ordinary cotangent WKB algebra
and \(\mathcal W_U^{\sqrt v}\) for its half-form version.
Locally their relation is
\[
 \mathcal W_U^{\sqrt v}
   =p^{-1}\sqrt{K_U}\otimes\mathcal W_U
                                   \otimes p^{-1}\sqrt{K_U}^{\,-1}.
 \tag{4}
\]
The symbols \(\sqrt{K_U}\) in (4) are twisted half-form sheaves;
they do not assume a chosen global square root of \(K_U\).
Conjugation makes (4) an ordinary sheaf of algebras, but the
equivalence with ordinary \(\mathcal W_U\)-modules retains the
half-form gerbe.

The canonical symplectic algebroid on \(T^*U\) is represented by
\(\mathcal W_U^{\sqrt v}\). D'Agnolo--Schapira construct a
good simple module on a smooth Lagrangian, with the additional
\(\sqrt{K_\Sigma}\) twist. Their half-form cocycle is a
locally constant sign cocycle; an ordinary holomorphic square root
neutralizes it. These are
[Example 3.5, Section 7, and Theorem 9.1](https://arxiv.org/pdf/math/0506064).

Untwisting (4) therefore leaves the relative half-form gerbe
\[
                               \sqrt{K_\Sigma\otimes\pi^*K_U^{-1}}.
 \tag{5}
\]
One can verify this cancellation directly. On a cover of \(\Sigma\),
choose a frame \(s_a\) of \(S\), a base canonical frame
\(\eta_a\) on \(U\), and use (3) to set
\[
                             \omega_a=s_a^2\pi^*\eta_a
                                          \quad\text{in }K_\Sigma.
 \tag{6}
\]
Write \(s_b=t_{ab}s_a\), \(\eta_b=r_{ab}\eta_a\),
and choose local square roots \(q_{ab}^2=r_{ab}\).
Then the half-form transitions on \(\Sigma\) may be chosen as
\(t_{ab}\pi^*q_{ab}\). Their sign cocycle is exactly the
pullback of the base sign cocycle, because
\(t_{ab}t_{bc}=t_{ac}\). Tensoring with the inverse base
half-form transition cancels it, leaving \(t_{ab}\).

Thus (3) gives a global simple module over the **ordinary**
cotangent algebra, with relative symbol line \(S\). There is
no remaining requirement to choose a square root of \(K_U\).
This is a filtered Morita untwisting, not an equality between the
canonical and ordinary algebras.

## 3. Why the construction retains an integral lattice

Abstract goodness alone only supplies lattices on relatively compact
opens. It would not, by itself, supply one on an arbitrary noncompact
divisor tube. Here the half-form construction has stronger filtered
descent data.

In the proof of D'Agnolo--Schapira Theorem 6.1, the local simple
generators are chosen of order zero. The transition operators have
nonvanishing order-zero symbol equal to the half-form transition
(their equation (6.1)). Consequently they identify the corresponding
cyclic order-zero lattices; their inverses do likewise. There is no
power of the central parameter in these transitions. The local
contact-to-WKB comparison used in Proposition 7.4 and Theorem 9.1
preserves the order filtration. Thus the same assertion holds for
the simple WKB lattices.

The ambient correction in (4) and the cancellation in (6) use
holomorphic invertible functions, also of order zero. Therefore the
untwisted local lattices glue to a global coherent module
\(\mathcal M^0\) over \(\mathcal W_U(0)\), with
\[
             \mathcal M^0/\mathcal W_U(-1)\mathcal M^0
                                        \simeq i_*S.
 \tag{7}
\]
The lattice is a submodule of the Laurent simple module, so it has
no torsion in \(h=\tau^{-1}\). Its localization is simple
along \(\Sigma\), and its support is exactly \(\Sigma\).

Equivalently, local pure rank-one lattices in the same simple
Laurent module differ by locally constant powers of \(h\).
The order-zero symbol normalization above sets every such overlap
power to zero. This is the additional verification which avoids
misusing goodness on a noncompact set.

Completing the lattice in \(h\) gives the corresponding formal
cotangent lattice. The construction uses the same order-zero
cotangent algebra on all overlaps; an unspecified Laurent Morita
equivalence would not be enough for this conclusion.

For the normalized-primitive application, an explicit version of
the filtered comparison uses the global Legendrian lift \(t=-H\)
of the centered spectral component. The order-zero lattice is the
standard cyclic lattice in parameter-preserving contact charts;
filtered changes of those charts preserve it. This independent
check is given in
[the primitive quantization audit, Section 5](smooth_normalization_primitive_halfcanonical_quantization.md#5-why-a-global-integral-lattice-is-available).

## 4. Consequence and scope

Since the support is finite over \(U\), pushing the completed
lattice forward gives a coherent \(\mathcal O_U[[h]]\)-module
with an integrable \(h\)-connection. Its central symbol is
\(\pi_*S\). This is locally free on \(U\): a finite map
from a smooth surface to a smooth surface is flat here, and finite
flat pushforward of a line bundle is locally free. The generic
spectral multiplicity is one on \(\Sigma\).

The finite-projection comparison with the ordinary Rees algebra is
the one recorded in
[the global lattice bridge, Section 3](global_dq_lattice_higgs_bridge.md#3-the-exact-finite-projection-theorem-for-dq-modules).
Direct sums can provide any fixed multiplicity on this embedded
component.

The hypotheses concern the smooth embedded normalization component
and its ramification on the chosen neighborhood. They do not prove
that an arbitrary normalization is immersed or embedded, that a
normalized primitive has divisor (1), or that locally constructed
modules match an already fixed module on the complement of that
neighborhood. Those are separate geometric or gluing questions.
