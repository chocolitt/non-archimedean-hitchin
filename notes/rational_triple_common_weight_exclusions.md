# Uniform two-form exclusions for two rational-triple families

This note supplies the unbounded-parameter steps in the rational-triple
calculation. The other cases are handled by the finite-jet certificate
in `rational_triple_two_form_jet_check.py` and its companion note.

The variables are ordered `(x,y,z,w)`. We exclude a holomorphic
two-form `Omega` which vanishes on the smooth locus of the indicated
surface and is nondegenerate at the origin. The argument below does
not even require `d Omega=0`.

## 1. A common restriction formula

Consider the integral surface defined by

\[
xz=yf(y,w),\qquad z^2=wf(y,w),\qquad xw=yz.
\tag{1}
\]

Its function field contains the chart `x=yz/w`, `z^2=wf`. Expressing
each coordinate two-form as a rational multiple of `dy wedge dw` and
multiplying that coefficient by `2zw` gives

\[
\begin{array}{c|c}
\text{two-form}&\text{coefficient after multiplication by }2zw\\ \hline
dx\wedge dy&y(f-wf_w)\\
dx\wedge dz&z\bigl(f+wf_w+yf_y\bigr)\\
dx\wedge dw&w(2f+yf_y)\\
dy\wedge dz&w(f+wf_w)\\
dy\wedge dw&2zw\\
dz\wedge dw&w^2f_y.
\end{array}
\tag{2}
\]

These identities follow by differentiating `z^2=wf` and `x=yz/w`.
They hold in the function field, which suffices to test restriction
to the smooth locus.

For both families below, the nonzero points of the `x`-axis are smooth,
with tangent plane spanned by `partial_x,partial_y`. Indeed, for fixed
`x != 0` the equation `w=y^2 f(y,w)/x^2` solves for `w` by the implicit
function theorem, and then `z=yf/x`; both have zero first derivative
in `y` at the axis. Consequently

\[
\text{the coefficient of }dx\wedge dy\text{ in }\Omega(0)\text{ is zero}.
\tag{3}
\]

If a positive weighted homogeneous surface has such an analytic form,
each weighted component of that form also vanishes on the surface.
This follows by applying the weighted dilation and comparing powers
of its parameter. For a fixed weight, only finitely many coefficient
monomials occur. We use this to isolate the possible constant
coefficients of `Omega(0)`.

## 2. The family C_{m,0}

Take `f=y^2+w^(m-1)`, with `m>=3`. The positive weights are

\[
(\operatorname{wt}x,\operatorname{wt}y,
 \operatorname{wt}z,\operatorname{wt}w)
=(2m-3,m-1,m,2).
\]

The weight-`m+1` component of a two-form can only be a constant
multiple of `dy wedge dw`. Its restriction is nonzero, so that
constant coefficient vanishes. In view of (3), the Pfaffian of
`Omega(0)` can now be nonzero only through the coefficients

\[
A\,dx\wedge dw+B\,dy\wedge dz.
\]

Both have weight `2m-1`. If `m>3`, all the other possible terms of
this weight are

\[
\begin{cases}
Cw^{(m-2)/2}\,dy\wedge dw,&m\text{ even},\\
Dw^{(m-3)/2}\,dz\wedge dw,&m\text{ odd}.
\end{cases}
\]

Formula (2) says that vanishing of this component is equivalent to

\[
(4A+B)y^2+(2A+mB)w^{m-1}
+2Cz w^{(m-2)/2}+2Dyw^{(m-1)/2}=0,
\tag{4}
\]

with only the term of the appropriate parity present. If `m` is
even, `1,z` are independent over `C(y,w)`: the function
`w(y^2+w^(m-1))` is not a square, as its valuation along `w=0` is
one. Thus `C=0`. If `m` is odd, the three displayed monomials in
`y,w` are distinct, so `D=0`. In either case

\[
4A+B=0,\qquad 2A+mB=0
\]

force `A=B=0`.

For `m=3`, the weight-five component instead consists of
`A dx wedge dw+B dy wedge dz+C dx wedge dy+D dz wedge dw`.
Its restriction, multiplied by `2zw`, is

\[
Cy^3+(4A+B)y^2w+(-C+2D)yw^2+(2A+3B)w^3.
\]

The independent monomials give `C=D=A=B=0`. Thus every member of
the family is excluded.

## 3. The family B_{0,2k-1}

Take `f=y^k+yw`, with `k>=2`. The weights are

\[
(3,2,2k-1,2k-2).
\]

First suppose `k>=3`. The weight-`2k` component has precisely the
form

\[
C\,dy\wedge dw+P(x,y)\,dx\wedge dy,
\qquad \operatorname{wt}P=2k-5.
\]

In the rational chart with independent coordinates `x,y`, put

\[
D=x^2-y^3,\qquad
w=\frac{y^{k+2}}D,\qquad
z=\frac{xy^{k+1}}D.
\tag{5}
\]

Formula (2) shows that the restriction vanishes only if

\[
P D^2+2Cxy^{k+2}=0.
\]

Since `D` is relatively prime to `xy`, this forces `C=0` and then
`P=0`. Hence the constant coefficient of `dy wedge dw` is zero.
Together with (3), nondegeneracy again requires the paired constant
coefficients `A dx wedge dw+B dy wedge dz`.

The weight-`2k+1` component containing them has exactly the form

\[
A\,dx\wedge dw+B\,dy\wedge dz
+P(x,y)\,dx\wedge dy,
\qquad \operatorname{wt}P=2k-4.
\]

Differentiating (5) gives its restriction, after multiplication by
`D^2`, as

\[
y^{k+1}\left(
 ((k+2)A+B)x^2+((1-k)A+B)y^3\right)+P D^2.
\]

Relative primeness implies that `D^2` divides the expression in
parentheses. That expression has weight six, whereas `D^2` has
weight twelve. It is therefore zero. Subtracting its two coefficient
equations gives `(2k+1)A=0`, so `A=B=0`.

For `k=2`, the constant `dy wedge dw` component has weight four and
no other terms can cancel it. The weight-five component is
`A dx wedge dw+B dy wedge dz+C dx wedge dy+D dz wedge dw`.
Formula (2) gives the polynomial

\[
Cy^3+(4A+B)y^2w+(3A+2B+2D)yw^2+Dw^3.
\]

Thus `C=D=0`, `4A+B=0`, and `3A+2B=0`, again forcing `A=B=0`.

The Pfaffian vanishes in every case, completing the exclusion.

## Consequence and source of the families

These are two families in Tyurina's list, reproduced in
Shibata--Tam, *Characterization of 2-dimensional normal
Mather--Jacobian log canonical singularities*, Section 2:
<https://www.jstage.jst.go.jp/article/tmj/71/1/71_1552100445/_pdf/-char/ja>.
The exclusions here are direct calculations, not statements
attributed to that source. Combining them with the independently
checked finite-jet cases and the remaining even-B weight argument
is the proposed route to excluding all non-toric rational triple
points. That combined statement is recorded separately with its
complete list of cases.
