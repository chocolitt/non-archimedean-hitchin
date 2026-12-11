# Conification and the remaining angular descent problem

Research note, September 5, 2026. This audits a proposed replacement for
the support-preserving weight-one action used in
`cubic_real_complex_microlocal_comparison.md`.

The geometric conification works for arbitrary exact complex
Lagrangians. It does not, by itself, construct the global microsheaf
on that conification required by complex microlocal Riemann--Hilbert.
There is, however, a precise sector comparison and an objectwise
descent criterion, described below.

## 1. The geometric construction

Let \(X\) be a complex manifold, \(Y\subset T^*X\) a complex analytic
Lagrangian, and \(\lambda=\sum_i\xi_i\,dx_i\). Assume a holomorphic
primitive \(H\in\mathcal O_Y\) has been specified, with
\(dH=\lambda|_{Y^{\rm reg}}\). This is stronger than specifying only
a primitive on the normalization or on the regular locus; the
Legendrian graph below requires the primitive to descend to \(Y\).

In the complex contact manifold

\[
 P=T^*X\times\mathbf C_t,\qquad \alpha=dt-\lambda,
\]

the graph \(L=\{(y,H(y)):y\in Y\}\) is complex Legendrian.
Its symplectization embeds into \(T^*(X\times\mathbf C)\) by

\[
 (x,\xi,t,\tau)\longmapsto
 (x,t;\Xi=-\tau\xi,\tau),\qquad \tau\ne0.
\]

The conification of \(Y\) is therefore

\[
 \widehat Y=
 \{(x,H(y);-\tau\xi(y),\tau):y=(x,\xi(y))\in Y,
                                      \ \tau\in\mathbf C^*\}.
\]

Pullback of the cotangent primitive is
\(\tau(dH-\lambda)=0\), and the dimension is half the dimension of
the ambient cotangent bundle. Thus \(\widehat Y\) is complex
Lagrangian. Cotangent scaling multiplies \((\Xi,\tau)\) by \(r\),
preserves \(\widehat Y\), and has symplectic weight one.

This verifies the proposed geometric advantage without assuming that
the original \(Y\subset T^*X\) is conic. Work in the open set
\(\tau\ne0\); taking a closure at \(\tau=0\) is a separate operation.

## 2. What the real input supplies

The original real Legendrian is

\[
 L_{\mathbf R}=
 \{(y,s=\operatorname{Re}H(y))\}
 \subset(T^*X\times\mathbf R_s,ds-\operatorname{Re}\lambda).
\]

A real microsheaf on it supplies data at the phase \(\arg\tau=0\).
Real positive conicity gives the positive radial direction in \(\tau\),
not the remaining angular directions.

Locally extend \(H\) holomorphically to the ambient manifold and
translate the contact coordinate so that \(L\) has height zero.
Equivalently, change the Liouville primitive to
\(\lambda_0=\lambda-dH\), with the harmless sign change required by
the convention for \(\alpha\). Then \(\lambda_0|_{Y^{\rm reg}}=0\).
The associated holomorphic Liouville vector field is tangent to
\(Y^{\rm reg}\), and its local flow preserves the reduced analytic
subset \(Y\).

Here and below, flow statements are on open sets where the flows are
defined. Local existence near \(\tau=1\) is enough for the sector
lemma. Statements about a whole turn require continuation around that
turn; for a germ fixed by the Liouville flow, for example an isolated
singular point, this can be done after shrinking the germ.

## 3. Sector comparison and the monodromy criterion

**Sector lemma.** On a sufficiently small simply connected sector
\(U\subset\mathbf C^*\) containing \(1\), a real microsheaf supported
on \(Y\) has a stabilized lift supported on
\(Y\times\{0\}\times U\) in the complex symplectization. Its
restriction at \(\tau=1\), interpreted using the same stabilization,
is the original object.

Indeed choose a logarithm on \(U\), and write \(A_w\) for the
complex Liouville flow normalized by \(A_w^*\lambda_0=w\lambda_0\).
There is a holomorphic exact symplectic change of variables

\[
 (W\times\mathbf C_z\times U,\lambda_0+w\,dz)
 \longrightarrow
 (W\times\mathbf C_z\times U,w(\lambda_0+dz)),
 \qquad (x,z,w)\longmapsto(A_{w^{-1}}x,z,w).
\]

The variable-\(w\) derivative produces no additional term because
\(\lambda_0\) vanishes on its Liouville vector field. Since the flow
preserves \(Y\), this change of variables preserves the indicated
support. On the product side the lift is the exterior product with
the constant local system on \(U\). This is the sector version of
[Côte--Kuo--Nadler--Shende, Perverse microsheaves, equation (21)](https://arxiv.org/pdf/2209.12998v3).

Suppose these sector identifications can be continued around the
angular circle. They give a local system of supported categories over
that circle. Let \(\Phi\) be its monodromy autoequivalence on the
category at phase zero, including the Maslov/orientation transport.

**Objectwise descent criterion.** A given object \(F\) extends to
a global object in this local system of categories if and only if it
can be equipped with an equivalence

\[
 \Phi(F)\simeq F.
\]

This is ordinary descent on a circle: trivialize on an interval and
identify the two endpoint fibers. An equivalence supplies the
required \(\mathbf Z\)-descent; no finite-order relation is imposed
on its chosen generator. This criterion concerns the actual
transported category, not merely the homeomorphism type of the support.

If the complex Liouville flow is defined through a full turn, its
geometric return is the exact holomorphic symplectomorphism
\(A_{e^{-2\pi i}}\), where this notation means flow on the logarithmic
cover, not evaluation of an already single-valued action. It need
not be the identity. The categorical return must also retain the
brane transport along the path. Defining \(\Phi\) by that transport
avoids discarding a potential twist by considering only the endpoint
map.

A genuine support-preserving weight-one \(\mathbf C^*\)-action
provides the global product identification in CKNS equations
(23)--(24). It therefore supplies the descent for every object by
using the constant local system on \(\mathbf C^*\). For a general
Liouville flow, the sector formula does not establish this global
product identification.

## 4. Why conifying again does not discharge the descent condition

The symplectized ambient manifold has its own weight-one scaling
action. But to apply Theorem 5.16 there to the object of interest one
already needs that object on an invariant open set. Such an open
contains the full angular orbit in \(\tau\). The sector lift of
Section 3 has not yet been extended to that open set.

Thus applying Theorem 5.16 to the conification at this stage assumes
the very angular descent it is supposed to construct. Adding another
contactification repeats the same issue in another variable.

There is also a concrete geometric reason the angular direction is
not an ordinary product direction. On the real contact manifold
underlying the complex symplectization, the form is

\[
 \operatorname{Re}\bigl(e^{i\vartheta}(dt-\lambda)\bigr).
\]

Shifting \(\vartheta\) while fixing \((x,\xi,t)\) does not preserve
its contact hyperplanes. For a general shift the real and imaginary
parts of \(dt-\lambda\) are mixed. The Liouville change of variables
corrects this on a sector; its global periodicity is the extra
condition.

## 5. A countertest for naive ordinary-sheaf stabilization

Already take the original symplectic manifold to be a point. Represent
its real microsheaf by \(k_{[0,\infty)}\) on \(\mathbf R_s\),
microlocally at \((s=0,\sigma>0)\). Include the real axis in
\(\mathbf C_t\), and extend this sheaf by zero. The result is the
constant sheaf on the closed real ray.

At the endpoint its microsupport has covectors
\(a\,ds+b\,dv\) with \(a\ge0\), where \(v=\operatorname{Im}t\).
At every interior point of the ray it also has the nonzero conormals
\(b\,dv\). It therefore agrees with the desired stabilization near
the positive \(ds\) direction, but globally has extra support and
does not have the complex cotangent fiber over \(0\) as its sole
nonzero microsupport.

A genuine complex extension exists in this example: use the
skyscraper \(k_{\{0\}}\) on \(\mathbf C\). The example refutes the
proposed *construction by ordinary stabilization*, not existence of
a complex extension. It shows exactly why checking one angular
sector is insufficient.

## 6. Two conditional repairs and their cost

The descent formulation gives a useful finite-orbit repair. If
\(\Phi^m(F)\simeq F\), then

\[
 G=\bigoplus_{j=0}^{m-1}\Phi^j(F)
\]

has descent: rotate the summands and use the specified equivalence
for the last one. If each summand has generic microrank one, the
result has microrank \(m\). Thus this construction preserves the
support but multiplies spectral multiplicity; it does not solve
realization of the originally prescribed spectral cycle when
\(m>1\).

In a category allowing arbitrary sums, one can always use
\(\bigoplus_{j\in\mathbf Z}\Phi^j(F)\), with descent by reindexing.
Its generic microstalk normally has infinite dimension. It therefore
does not meet the finite constructibility or finite-rank requirements
needed here. An induction or averaging argument must address this
rank cost rather than silently discard it.

For a smooth complex Lagrangian with compatible spin/half-form data,
the supported category is a category of twisted local systems. The
conification is \(Y\times\mathbf C^*\), and the half-form obstruction
pulls back from \(Y\), since \(d\tau/\tau\) trivializes the added
canonical factor. In that case the local-system description explicitly
supplies an extension with constant angular factor. The unresolved
part of this argument is at singular support; it is not an obstruction
already exhibited for smooth exact graphs.

## 7. What Riemann--Hilbert provides after descent

Once a finite complex-constructible lift on the full complex
contactification has been obtained and satisfies the perverse
microstalk degree condition,
[CKNS, Theorem 7.15](https://arxiv.org/html/2406.16222v2)
gives a regular holonomic module over the canonical microdifferential
algebroid. Theorem 8.27 concerns the contact-equivariant complex
subcategory and does not add the missing extension of an arbitrary
real object.

This audit proves the geometric conification, the sector lift, and
the stated conditional descent and finite-orbit constructions. It
does not prove that \(\Phi(F)\simeq F\) for every finite real
microsheaf on an arbitrary singular exact complex Lagrangian. No
example of such a real object failing complex extension was verified
in this pass. Untwisting the resulting canonical algebroid and
constructing an appropriate global good lattice are additional
requirements in the spectral-realization problem.
