# Comparing real and complex microlocal objects on the cubic cone

This note records a cubic-specific way around the general comparison
problem between microsheaves on a real contactification and those on a
complex contactification. It should be read together with
`cubic_regular_microlocal_vanishing.md`.

## 1. What the general Riemann--Hilbert theorem does not say

The current version of Cote--Kuo--Nadler--Shende,
[The microlocal Riemann--Hilbert correspondence for complex contact
manifolds, arXiv:2406.16222v2](https://arxiv.org/pdf/2406.16222v2),
Theorem 8.27, allows a symplectic scaling action of any nonzero integral
weight. But its right-hand category is the contact-equivariant category
`mu_C sh`, embedded in the real microsheaf category. That theorem alone
does not identify an arbitrary real microsheaf with a complex regular
microdifferential module.

The more recent
[Perverse microsheaves, arXiv:2209.12998v3](https://arxiv.org/pdf/2209.12998v3)
still states the general contactification comparison as unknown in the
introduction. Its Theorem 5.16 proves the needed comparison when the
Liouville flow integrates to a weight-one complex multiplicative action.
The theorem is stated on invariant open sets. Both these distinctions
matter for applying it to a local cone germ.

## 2. A weight-one action preserving the cubic

Let

\[
Y=\{(a,b,c,d)=(u^3,u^2v,uv^2,v^3)\}\subset V=\mathbf C^4,
\qquad \Omega=da\wedge dd-3\,db\wedge dc.
\]

Put

\[
Z_{\rm rad}=\tfrac12(a\partial_a+b\partial_b+c\partial_c+d\partial_d),
\qquad \lambda_{\rm rad}=\iota_{Z_{\rm rad}}\Omega.
\]

Although ordinary scalar multiplication has symplectic weight two,
there is another integral action

\[
f_r(a,b,c,d)=(r^2a,rb,c,r^{-1}d),\qquad r\in\mathbf C^*.
\tag{1}
\]

It preserves the ideal of the cubic, and `f_r^* Omega=r Omega`.
Its infinitesimal generator and Liouville form are

\[
Z_1=2a\partial_a+b\partial_b-d\partial_d,
\qquad
\lambda_1=\iota_{Z_1}\Omega=2a\,dd+d\,da-3b\,dc.
\]

A direct calculation gives

\[
\lambda_1-\lambda_{\rm rad}=dH,
\qquad H=\tfrac32(ad-bc),\qquad H|_Y=0.
\tag{2}
\]

Both Liouville forms vanish on the smooth locus of `Y`, and hence the
zero-height copy of `Y` is Legendrian in either real contactification.

## 3. The supported real categories are identified

By Definition 4.25 of *Perverse microsheaves*, the real microsheaf
category associated with an exact symplectic manifold `(V,lambda)` is
defined using the embedding

\[
V\times\{0\}\subset(V\times\mathbf R_t,dt+\operatorname{Re}\lambda).
\]

Equation (2) gives a real contactomorphism

\[
\begin{aligned}
T:(V\times\mathbf R,dt+\operatorname{Re}\lambda_1)
&\longrightarrow
(V\times\mathbf R,dt+\operatorname{Re}\lambda_{\rm rad}),\\
(z,t)&\longmapsto(z,t+\operatorname{Re}H(z)).
\end{aligned}
\tag{3}
\]

It fixes `Y x {0}` pointwise. It also preserves the canonical Maslov
datum: identify each contact distribution with the symplectic tangent
bundle of `V` by projection; the map induced by `dT` is the identity.
Contact invariance of microsheaves therefore identifies the categories
supported on `Y` for `lambda_rad` and `lambda_1`. This uses the actual
supported contact categories, not a claim that all exact symplectic
microsheaf categories are independent of the primitive.

For the sign convention `d lambda=Omega`, the cotangent primitive in
positions `(a,b)` is

\[
\lambda_{\rm cot}=-d\,da+3c\,db,
\qquad
\lambda_{\rm cot}-\lambda_{\rm rad}
=d\bigl(-\tfrac12ad+\tfrac32bc\bigr).
\]

Thus `dt+lambda_cot` is the usual contact form
`dt-(d da-3c db)`. Its Legendrian graph is carried to `Y x {0}` by
the corresponding quadratic contact translation. Writing the signed
primitive explicitly avoids reversing the convention for `Omega`.

## 4. Passing from a cone germ to the whole affine cone

The mixed action (1) has a negative weight. Thus a sufficiently small
ball is not an invariant open set, and one cannot apply Theorem 5.16
directly to an arbitrary object on that ball.

Instead, first use the positive radial action for `lambda_rad`.
Nadler--Shende,
[Sheaf quantization in Weinstein symplectic manifolds,
arXiv:2007.10154v4](https://arxiv.org/pdf/2007.10154v4),
Remark 9.23, proves that every microsheaf with conic microsupport is
Liouville-equivariant. Its proof quantizes the contact isotopy and
observes that the extra cotangent coordinate in the time direction is
zero; the resulting family is locally constant in time.

Apply this argument locally to an object supported on the radial cubic
near the vertex. Transport it to increasing radial dilates of its
neighborhood. On overlaps the Liouville-equivariance identifications
agree coherently, because the positive radial flow parameter is
contractible. Descent on this increasing open cover yields a global
object on `V` supported on `Y`, with the same original germ.

There is also a direct version for an ordinary sheaf representative in
the finite real front model. The front has base dilation

\[
\delta_r(x,y,t)=(rx,ry,r^2t).
\]

If its full microsupport in an open germ is contained in the zero
section together with the positive Legendrian cone, every covector in
that microsupport annihilates the weighted Euler vector field. Pullback
along `(r,z) -> delta_r(z)` then has zero cotangent component in the
`r` direction, so it is locally constant along the radial fibers.
Descent along those contractible fibers extends the sheaf to the whole
base. Retain the original sheaf on a neighborhood of the origin and
glue on the punctured overlap. No extension by zero across an artificial
boundary is involved, and no boundary conormal is introduced.

After this globalization, (3) gives a global object in the real
microsheaf category for `lambda_1`. The entire affine space `V` is
invariant under (1), so the invariant-open requirement has now been met.

## 5. The complex-contact lift and Riemann--Hilbert

Apply *Perverse microsheaves*, Theorem 5.16, to `(V,lambda_1)` and (1).
Its proof gives the comparison especially concretely: the global
holomorphic change of variables in its equation (23) identifies the
symplectization of the complex contactification with

\[
(V\times\mathbf C_s\times\mathbf C_w^*,
\lambda_1+w\,ds).
\]

The microsheaf category supported on `Y x {0} x C*` becomes the product
of the real category supported on `Y` with local systems on `C*`, as
in its equation (24). Tensoring an object with the constant rank-one
local system on `C*` therefore constructs a complex-contact microsheaf
whose restriction at `w=1` recovers the original object. The support is
the complex symplectization of the Legendrian `Y x {0}`. The action (1)
preserves `Y`, so the change of variables does not alter this support
condition. Remark 5.17 gives the equivalent description by invariants.

For finite constructible complex coefficients and a generic microstalk
of rank one in one degree, a uniform shift makes this lift perverse.
The relevant criterion is Definition 6.12 and Theorem 6.13 of
*Perverse microsheaves*: perversity is tested by the microstalks on the
smooth locus of the complex Lagrangian support. The support here is
irreducible, with connected smooth locus. There is no additional
nonzero microsheaf supported only at the vertex, by coisotropicity.

Now apply the complex contact Riemann--Hilbert equivalence,
arXiv:2406.16222v2, Theorem 7.15. It produces a regular holonomic
microdifferential module supported on the complex Legendrian lift of
the cubic, with generic multiplicity one. At `w=1` the comparison uses
the original canonical Maslov datum and microline; the product with
the constant local system adds no flat twist on `Y_reg`.

Consequently, the normalized trivial microline, whose half-form symbol
is `M2|Y_reg`, cannot occur as the restriction of a finite constructible
complex real microsheaf germ supported on the full cubic: it would
contradict `cubic_regular_microlocal_vanishing.md`.

## Scope

The argument is specific to this homogeneous embedded cone. It uses a
weight-one action obtained by modifying the primitive by a quadratic
that vanishes on the support, and the positive original radial action
to globalize a germ. It makes no blanket identification of the two
microlocal categories on an arbitrary exact complex symplectic
manifold. It does not change coefficients from a finite field to the
complex numbers; any such transfer requires a separate construction.
